"""Protected R5 stages and runner; no legacy planning, search or result append."""
from contextlib import nullcontext
from pathlib import Path
import json
import os
import time
import uuid
from engine import pipeline_config as config
from engine.autofix import AutoFix
from engine.supervisor import Supervisor
from engine.pipeline_common import file_lock, git, write_json, InfraError
from engine.product_store import clean, file_record, maturity
from engine.r5_identity import code_stamp,same_execution,load_execution
from engine.r5_policy import compute_trigger, deep_due, position_due, wall_from_met, met_from_wall
from engine.r5_data import Acquisitions, visibility, cached_digest, reject_gap, RateLimited, QueryPending
from engine.r5_safety import require_space, disk_status, DiskLow, cleanup_runs, log, disk_exhausted, cleanup_sweep
from engine import r5_products as products


class R5AutoFix(AutoFix):
    """Ownership is selected atomically by R5State.owner."""


class FollowupStages:
    def __init__(self,data,*,acquisitions=None,repo=None):
        self.data = Path(data); self.repo = Path(repo or config.REPO)
        self.acquisitions = acquisitions or Acquisitions(data)

    def fetch(self,item,anchor,snapshot_met,now_met):
        return self.acquisitions.obtain(item,anchor,snapshot_met,now_met)

    def measure(self,event,plan,role,bundle,live,run,*,lock_held):
        from engine.rubinlat_search import fermi_env
        from engine.r5_recipes import prepare,measurement
        require_space(self.data)
        fermi_env(pfiles_dir=run.parent/(role+'_pfiles'))
        prepare(run,event['source_name'],plan,plan['windows'][role],bundle,lock_held=lock_held)
        return measurement(run,event,plan['windows'][role],live)

    def product(self,product,event,run,out,summary,*,lock_held):
        if not lock_held: raise RuntimeError('R5 product requires Fermitools lock')
        from engine import product_science as science
        from engine.product_render import figure
        from engine.r5_recipes import validate_run
        validate_run(run)
        out.mkdir(parents=True,exist_ok=False)
        if product=='IMAGE': numbers,files = science.image_data(run,event,out)
        elif product=='POSITION': numbers,files = science.position(run,event,out)
        elif product=='SPECTRUM': numbers,files = science.spectrum(run,event,out,summary,100.,1e5)
        else: raise ValueError(product)
        from engine.r5_qc import apply_tree
        settings=json.loads((run/'prep_meta.json').read_text())['recipe']['settings']
        apply_tree(numbers,event['source_name'],settings)
        # New product artifacts are still private here; publish consistent QC in
        # the record, per-band JSON and partial-spectrum receipt.
        for path in out.rglob('*.json'):
            value=json.loads(path.read_text());apply_tree(value,event['source_name'],settings);write_json(path,value)
        files=[dict(f,**file_record(f['path'])) if str(f['path']).endswith('.json') else f for f in files]
        files += figure(product,numbers,event,files,out)
        return clean(numbers),files

    def prepare_position(self,event,plan,bundle,run,*,lock_held):
        """A bracket-merged decade map needs preparation, but no flux-bin fit."""
        from engine.rubinlat_search import fermi_env
        from engine.r5_recipes import prepare
        require_space(self.data)
        fermi_env(pfiles_dir=run.parent/(run.name+'_pfiles'))
        prepare(run,event['source_name'],plan,plan['windows']['cum'],bundle,lock_held=lock_held)


class R5Runner(Supervisor):
    def __init__(self,repo,state,*,stages=None,autofix=None,stop=None,clock=time.time,lock_path=None,lock_held=False,policies=None,
                 lock_shared=False):
        super().__init__(repo,state,stages=stages or FollowupStages(state.data,repo=repo),
                         autofix=autofix or R5AutoFix(repo,state))
        self.stop = stop or (lambda:False); self.clock = clock
        self.lock_path = Path(lock_path or state.data/'state/fermitools.lock')
        self.lock_held = lock_held
        # Parallel workers measure under LOCK_SH; the serial runner keeps LOCK_EX.
        self.lock_shared = lock_shared
        self.last_error = None
        self.startup_stamp = load_execution(self.repo)
        self.heartbeat = lambda: None
        self.policy_overrides=policies
        self.effective_policies=None

    def failure(self,item,stage,exc,paths=()):
        # Claiming before coverage does not count; a genuine failed acquisition does.
        from engine.pipeline_common import redact
        self.last_error = redact(type(exc).__name__+': '+str(exc))
        if isinstance(exc,DiskLow) or disk_exhausted(exc):
            self.ledger.update(item['id'],'waiting_data',outcome='disk_low',retry_at=self.clock()+60,
                               attempts=item['attempts'])
            log(self.data,'INFRA',reason='disk_low',error=self.last_error)
            return
        row = self.ledger.get(item['id'])
        if stage=='fetch': self.ledger.update(item['id'],attempts=row['attempts']+1)
        return super().failure(item,stage,exc,paths)

    def one(self,item):
        self.stage(item,'r5_checkpoint',lambda:self._one(item),dict(input_paths=[]))
        # Cleanup is operational work; it cannot reopen or fail a science checkpoint.
        cleanup_sweep(self.data,self.ledger,oid=item['orcus_id'])

    def propagate_delivery(self,item,bundle):
        from engine.r5_daemon import policy_config
        from engine.r5_policy import checkpoint_plan
        policies=(self.effective_policies if self.effective_policies is not None else
                  policy_config(self.data,self.policy_overrides,persist=False))
        for old in self.ledger.items(orcus_id=item['orcus_id']):
            if old['id']==item['id'] or old['state']!='done' or old.get('rerun_pending'): continue
            if old['outcome'] in ('merged','not_applicable'): continue
            anchor=self.ledger.anchor(old['orcus_id'],old['plan']['anchor_revision'])
            baseline=products.current(self.data,old['orcus_id'],old['t_k'],'bin')
            if not products.matches_plan(baseline,old): continue
            # Digest formulas live in the execution set. Compare deliveries only
            # within the same code and recipe; refresh_code owns bounded migration.
            if baseline['code'].get('dep_set_sha')!=self.startup_stamp['dep_set_sha']: continue
            previous=int(round(old['plan']['windows']['bin']['met_start']-old['plan']['t0_met']))
            today=checkpoint_plan(anchor,old['t_k'],previous,old['plan']['anchor_revision'],policies)
            if any(baseline['plan']['windows'][role]['recipe']!=today['windows'][role]['recipe']
                   for role in ('bin','cum')): continue
            for role in ('bin','cum'):
                window=old['plan']['windows'][role]
                record=products.current(self.data,old['orcus_id'],old['t_k'],role)
                result=old.get('result') or {}
                active=products.matches_plan(record,old)
                recorded=(record['science_digest'] if active else result.get('science_digests',{}).get(role))
                if not recorded: continue
                if bundle['evidence']['query'].get('met_start',float('inf'))>window['met_start']: continue
                if min(bundle['evidence']['ft1_horizon'],bundle['evidence']['ft2_horizon'])<window['met_stop']: continue
                old_submit=record['evidence'].get('submit_met',0) if active else result.get('submit_met',0)
                if bundle['evidence']['submit_met']<old_submit: continue
                dep=record['code']['dep_set_sha'] if active else result.get('dep_set_sha',self.startup_stamp['dep_set_sha'])
                if dep!=self.startup_stamp['dep_set_sha']: continue
                key=cached_digest(self.data,bundle,window,anchor,dep)
                if key!=recorded:
                    result=dict(old.get('result') or {},rerun_reason='delivery_changed')
                    self.ledger.update(old['id'],'waiting_data',rerun_pending=1,retry_at=self.clock(),
                                       phase='FINAL' if old['finality']=='FINAL' else old['phase'],result=result)
                    break

    def _one(self,item):
        from engine.rubinlat_run import LATENCY_S
        from engine.r5_daemon import policy_config
        effective=self.effective_policies if self.effective_policies is not None else policy_config(self.data,self.policy_overrides,persist=False)
        item=self.ledger.replan(item,policies=effective)
        anchor = self.ledger.anchor(item['orcus_id'],item['plan']['anchor_revision'])
        snapshot = next(s for s in self.ledger.snapshots() if s['orcus_id']==item['orcus_id'])
        now = self.clock(); now_met = met_from_wall(now)
        end = item['plan']['windows']['cum']['met_stop']
        if item['phase']=='FINAL' and now_met<end+72*3600+LATENCY_S:
            self.ledger.update(item['id'],'waiting_data',retry_at=wall_from_met(end+72*3600+LATENCY_S));return
        ctx = dict(input_paths=[])
        def fetch():
            try:
                require_space(self.data)
                return self.stages.fetch(item,anchor,snapshot['snapshot_met'],now_met)
            except RateLimited as exc: return dict(deferred='rate_limited',retry_at=exc.retry_at)
            except QueryPending as exc: return dict(deferred='query_pending',pending_query=exc.pending,retry_at=self.clock()+45)
            except DiskLow as exc: return dict(deferred='disk_low',retry_at=self.clock()+60,**exc.info)
            except InfraError as exc:
                result=dict(item.get('result') or {})
                if getattr(exc,'pending',None): result['pending_query']=exc.pending
                elif getattr(exc,'abandoned',False): result.pop('pending_query',None)
                self.ledger.update(item['id'],result=result)
                raise
        ok,bundle = self.stage(item,'fetch',fetch,ctx)
        if not ok: return
        def wait(outcome=None):
            if outcome=='ft2_gap': reject_gap(self.data,bundle)
            self.ledger.update(item['id'],'waiting_data',retry_at=self.clock()+min(21600,900*2**min(item.get('data_waits',0),5)),
                               data_waits=item.get('data_waits',0)+1,outcome=outcome)
        if not bundle: wait(); return
        if bundle.get('deferred'):
            result=dict(item.get('result') or {})
            if bundle.get('pending_query'): result['pending_query']=bundle['pending_query']
            self.ledger.update(item['id'],'waiting_data',outcome=bundle['deferred'],retry_at=bundle['retry_at'],result=result)
            return
        if (item.get('result') or {}).get('pending_query'):
            item['result'].pop('pending_query');self.ledger.update(item['id'],result=item['result'])
        if bundle.get('acquisition'):
            result=dict(item.get('result') or {},acquisition=bundle['acquisition'])
            refs=list(dict.fromkeys(result.get('acquisitions',[])+[bundle['acquisition']]))
            result['acquisitions']=refs
            self.ledger.update(item['id'],result=result)
            item['result']=result
        evidence = dict(bundle['evidence'],anchor_t0=anchor['t0_met'])
        finality = maturity(None,end,evidence=evidence)
        if finality=='WAITING_DATA' or (item['phase']=='FINAL' and finality!='FINAL'):
            wait(); return
        stamp = self.startup_stamp
        vis = visibility(bundle['ft2'],item['plan']['windows']['bin'],anchor['ra'],anchor['dec'],bundle.get('ph_files',()))
        if vis['status'] in ('waiting_data','ft2_gap'): wait(vis['status']); return
        event = dict(name=item['payload'].get('meta',{}).get('tns_name') or item['payload']['name'],
                     orcus_id=item['orcus_id'],source_name='R5_'+str(item['id']),ra=anchor['ra'],dec=anchor['dec'],
                     t0_met=anchor['t0_met'],channel=item['channel'],window=item['window_label'])
        cumulative_visibility = visibility(bundle['ft2'],item['plan']['windows']['cum'],anchor['ra'],anchor['dec'],bundle.get('ph_files',()))
        if cumulative_visibility['status'] in ('waiting_data','ft2_gap'):
            wait(cumulative_visibility['status']); return
        self.propagate_delivery(item,bundle)
        try: require_space(self.data)
        except DiskLow as exc:
            self.ledger.update(item['id'],'waiting_data',outcome='disk_low',retry_at=self.clock()+60);return
        self.ledger.update(item['id'],attempts=item['attempts']+int(vis['status']=='ok'))
        runroot = self.data/'r5_runs'/str(item['id'])/uuid.uuid4().hex
        runroot.mkdir(parents=True,exist_ok=False)
        ctx['input_paths'] = [f['path'] for f in bundle.get('files',[])]
        ctx.update(bundle=bundle,evidence=evidence,event=event,stamp=stamp,runroot=runroot,finality=finality,anchor=anchor,snapshot=snapshot)
        with nullcontext() if self.lock_held else file_lock(self.lock_path,shared=self.lock_shared):
            ok,records = self.stage(item,'r5_measurements',lambda:self._measure(item,ctx),ctx)
            if not ok: return
        outcome = records['bin']['outcome']
        from engine.rubinlat_run import LATENCY_S
        self.ledger.update(item['id'],'done' if finality=='FINAL' else 'waiting_data',
                           finality=finality,outcome=outcome,phase='FINAL',data_waits=0,
                           rerun_pending=int(bool(item.get('rerun_pending')) and finality!='FINAL'),
                           retry_at=max(self.clock()+900,wall_from_met(end+72*3600+LATENCY_S)),
                           result=dict(item.get('result') or {},records={k:str(Path(r['record_path']).relative_to(self.data)) for k,r in records.items() if r},
                                       carried_from=ctx.get('carried_from'),required_products=ctx.get('required_products',[]),
                                       science_digests=ctx['science_digests'],submit_met=evidence['submit_met'],dep_set_sha=stamp['dep_set_sha'],
                                       provisional_query_url=(item.get('result') or {}).get('provisional_query_url') or evidence['query_url'],
                                       provisional_submit_met=(item.get('result') or {}).get('provisional_submit_met',evidence['submit_met'])))
        self.ledger.end_if_complete(item['orcus_id'])
        products.safe_render(self.data,self.ledger,item['orcus_id'])

    def _measure(self,item,ctx):
        records = {}; changed = {}
        ctx['science_digests']={role:cached_digest(self.data,ctx['bundle'],window,ctx['anchor'],ctx['stamp']['dep_set_sha'])
                               for role,window in item['plan']['windows'].items()}
        from engine.r5_policy import DECADE_MARKS
        force_cum=item['t_k'] in DECADE_MARKS or item['t_k']==self.ledger.anchor(item['orcus_id'])['t_stop_s']
        with self.ledger.connect() as db:
            e=db.execute('SELECT * FROM r5_events WHERE orcus_id=?',(item['orcus_id'],)).fetchone()
        force_cum |= item['t_k'] in (e['first_trigger_tk'],e['coincidence_trigger_tk'])
        coincidence_info=products.coincidence_info(self.data,item['orcus_id'])
        if coincidence_info and coincidence_info['matched']:
            force_cum |= e['coincidence_fingerprint']!=coincidence_info['fingerprint']
        for role in ('bin','cum'):
            window = item['plan']['windows'][role]
            if role=='cum' and records['bin']['outcome']=='no_exposure' and not force_cum:
                prior=max([r['t_k'] for r in self.ledger.items(orcus_id=item['orcus_id']) if r['t_k']<item['t_k']
                           and products.matches_plan((c:=products.current(self.data,item['orcus_id'],r['t_k'],'cum')),r)
                           and c['outcome']!='no_exposure']+[0])
                products.carry(self.data,item['orcus_id'],item['t_k'],prior or None)
                ctx['carried_from']=prior or None;records['cum']=None;continue
            key = ctx['science_digests'][role]
            prior = products.current(self.data,item['orcus_id'],item['t_k'],role)
            from engine.r5_data import sun_separation
            sun=sun_separation(ctx['bundle']['ft2'],window,ctx['anchor']['ra'],ctx['anchor']['dec'],
                               ctx['bundle'].get('ph_files',()),window['recipe']['settings'].get('sun_flag_deg',25.))
            from engine.r5_moon import moon_separation
            sun.update(moon_separation(ctx['bundle']['ft2'],window,ctx['anchor']['ra'],ctx['anchor']['dec'],
                       ctx['bundle'].get('ph_files',()),window['recipe']['settings'].get('moon_flag_deg',15.)))
            live = visibility(ctx['bundle']['ft2'],window,ctx['anchor']['ra'],ctx['anchor']['dec'],ctx['bundle'].get('ph_files',()))
            sun.update({k:v for k,v in live.items() if k.startswith('sun_cut_') or k=='pre_sun_livetime_s'})
            if prior and prior['science_digest']==key and prior['plan']['fingerprint']==item['plan']['fingerprint']:
                if ctx['finality']=='FINAL':
                    from engine.r5_neighbours import recompute
                    sun.update(recompute(prior['numbers'],window,ctx['event']))
                records[role] = products.promote(self.data,prior,ctx['evidence'],ctx['stamp'],numbers=dict(prior['numbers'],**sun)) if ctx['finality']=='FINAL' else prior
                changed[role] = False
                continue
            run = ctx['runroot']/role
            if live['status'] in ('no_exposure','excluded_sun'):
                numbers=dict(outcome=live['status'],livetime=0.,TS_g2=None,TS_free=None,
                             photon_flux=None,ul95_profile=None,coverage_status=live['status'])
                run=None
            elif live['status']=='ok':
                numbers = self.stages.measure(ctx['event'],item['plan'],role,ctx['bundle'],live['livetime'],run,lock_held=True)
            else: raise ValueError('Inconsistent cumulative coverage: '+live['status'])
            numbers.update(sun)
            records[role] = products.publish(self.data,ctx['event'],item['plan'],role,'SUMMARY',numbers,
                evidence=ctx['evidence'],inputs=ctx['bundle'].get('files',[]),science_digest=key,stamp=ctx['stamp'],
                finality=ctx['finality'],run_dir=run)
            changed[role] = True
        coinc=coincidence_info
        with self.ledger.connect() as db:
            event=db.execute('SELECT * FROM r5_events WHERE orcus_id=?',(item['orcus_id'],)).fetchone()
            if coinc and coinc['fingerprint']!=event['coincidence_fingerprint']:
                old_ids=set(json.loads(event['coincidence_matches'] or '[]'))
                surviving=old_ids.intersection(coinc['identities'])
                tk=item['t_k'] if coinc['matched'] else None
                if surviving and event['coincidence_trigger_tk'] is not None: tk=min(tk,event['coincidence_trigger_tk'])
                db.execute('UPDATE r5_events SET coincidence_fingerprint=?,coincidence_trigger_tk=?,coincidence_matches=? WHERE orcus_id=?',
                           (coinc['fingerprint'],tk,json.dumps(sorted(surviving or coinc['identities'])),item['orcus_id']))
            event=db.execute('SELECT * FROM r5_events WHERE orcus_id=?',(item['orcus_id'],)).fetchone()
            coincidence=event['coincidence_trigger_tk']==item['t_k']
        trigger = compute_trigger([r['numbers'] for r in records.values() if r],coincidence)
        first=products.first_trigger(self.data,self.ledger,item['orcus_id'],item['t_k'],trigger)
        with self.ledger.connect() as db:
            db.execute('UPDATE r5_events SET ever_triggered=?,first_trigger_tk=? WHERE orcus_id=?',
                       (int(first is not None),first,item['orcus_id']))
        stop=self.ledger.anchor(item['orcus_id'])['t_stop_s']
        for old in self.ledger.items(orcus_id=item['orcus_id']):
            spectrum=(first is not None and (old['t_k']==first or deep_due(old['t_k'],stop,False,first)))
            retired=[]
            if not spectrum:
                products.retire(self.data,item['orcus_id'],old['t_k'],'SPECTRUM')
                retired.append('SPECTRUM')
            if not position_due(old['t_k'],stop,'cum',first_trigger_tk=first):
                products.retire(self.data,item['orcus_id'],old['t_k'],'POSITION')
                retired.append('POSITION')
            bin_record=products.current(self.data,item['orcus_id'],old['t_k'],'bin')
            if not products.matches_plan(bin_record,old) or not position_due(old['t_k'],stop,'bin',bin_record['numbers']):
                products.retire(self.data,item['orcus_id'],old['t_k'],'POSITION',role='bin')
                retired.append('bin:POSITION')
            result=dict(old.get('result') or {})
            if any(p in result.get('required_products',[]) for p in retired):
                result['required_products']=[p for p in result['required_products'] if p not in retired]
                self.ledger.update(old['id'],result=result)
        requested=[]
        cumulative=records.get('cum')
        if cumulative and cumulative.get('run_dir') and cumulative['outcome'] not in ('no_exposure','excluded_sun'):
            requested.append(('cum','IMAGE'))
            if position_due(item['t_k'],stop,'cum',first_trigger_tk=first): requested.append(('cum','POSITION'))
            if deep_due(item['t_k'],stop,item['t_k']==first,first): requested.append(('cum','SPECTRUM'))
        elif cumulative:
            for product in ('IMAGE','POSITION','SPECTRUM'):
                if product=='POSITION' and position_due(item['t_k'],stop,'cum',first_trigger_tk=first): continue
                products.retire(self.data,item['orcus_id'],item['t_k'],product)
            if position_due(item['t_k'],stop,'cum',first_trigger_tk=first):
                # No likelihood exists without retained exposure. Record the
                # scheduled window and its disposition instead of a fictitious map.
                products.publish(self.data,cumulative['event'],item['plan'],'cum','POSITION',
                    dict(outcome=cumulative['outcome'],map_status='unavailable: '+cumulative['outcome'],livetime=0.),
                    evidence=ctx['evidence'],inputs=ctx['bundle'].get('files',[]),
                    science_digest=cumulative['science_digest'],stamp=ctx['stamp'],finality=ctx['finality'])
        if position_due(item['t_k'],stop,'bin',records['bin']['numbers']): requested.append(('bin','POSITION'))
        # Keep legacy cumulative keys readable; qualify new per-bin requirements.
        ctx['required_products']=[product if role=='cum' else role+':'+product for role,product in requested]
        if cumulative and cumulative['outcome'] in ('no_exposure','excluded_sun') and position_due(item['t_k'],stop,'cum',first_trigger_tk=first):
            ctx['required_products'].append('POSITION')
        product_runs={}
        for role,product in requested:
            r=records[role]
            prior = products.current(self.data,item['orcus_id'],item['t_k'],role,product)
            if (prior and prior['science_digest']==r['science_digest']
                and prior['plan']['fingerprint']==item['plan']['fingerprint']):
                if ctx['finality']=='FINAL' and prior['finality']!='FINAL': products.promote(self.data,prior,ctx['evidence'],ctx['stamp'])
                continue
            run=product_runs.get(role) or Path(r['run_dir'])
            from engine.r5_recipes import reusable_run
            if role not in product_runs and not reusable_run(run) and isinstance(self.stages,FollowupStages):
                # A later deep build regenerates from immutable acquisition + plan.
                from engine.r5_recipes import prepare
                from engine.rubinlat_search import fermi_env
                run=ctx['runroot']/('reprepare_'+role)
                require_space(self.data);fermi_env(pfiles_dir=ctx['runroot']/(role+'_'+product+'_pfiles'))
                prepare(run,r['event']['source_name'],item['plan'],item['plan']['windows'][role],ctx['bundle'],lock_held=True)
            product_runs[role]=run
            # Both products may be due at one checkpoint, even with identical
            # first-bin bounds. Separate directories and immutable record keys.
            out=ctx['runroot']/(product if role=='cum' else role+'_'+product)
            nums,files = self.stages.product(product,r['event'],run,out,r['numbers'],lock_held=True)
            products.publish(self.data,r['event'],item['plan'],role,product,nums,evidence=ctx['evidence'],
                inputs=ctx['bundle'].get('files',[]),science_digest=r['science_digest'],stamp=ctx['stamp'],
                finality=ctx['finality'],files=files,run_dir=run)
        self._merged_positions(item,ctx)
        products.reconcile_pointers(self.data,self.ledger,item['orcus_id'])
        return records

    def _merged_positions(self,item,ctx):
        """Attach suppressed decade marks to the first retained checkpoint.

        This runs inside its event worker and Fermitools lock. It does not unmerge
        the light curve, change any measurement window, or request a spectrum.
        """
        anchor=ctx['anchor']
        for old in self.ledger.items(orcus_id=item['orcus_id']):
            if (old['outcome']!='merged' or anchor.get('merge_map',{}).get(str(old['t_k']))!=item['t_k']
                or not position_due(old['t_k'],anchor['t_stop_s'],'cum')): continue
            old=self.ledger.replan(old,policies=self.effective_policies or self.policy_overrides)
            plan=old['plan'];window=plan['windows']['cum']
            key=cached_digest(self.data,ctx['bundle'],window,anchor,ctx['stamp']['dep_set_sha'])
            prior=products.current(self.data,item['orcus_id'],old['t_k'],'cum','POSITION')
            if (products.matches_position(prior,old) and prior['science_digest']==key):
                if ctx['finality']=='FINAL' and prior['finality']!='FINAL':
                    products.promote(self.data,prior,ctx['evidence'],ctx['stamp'])
                self.ledger.update(old['id'],result=dict(old.get('result') or {},required_products=['POSITION'],
                                                        position_parent_checkpoint=item['t_k']))
                continue
            live=visibility(ctx['bundle']['ft2'],window,anchor['ra'],anchor['dec'],ctx['bundle'].get('ph_files',()))
            event=dict(ctx['event'],source_name='R5_'+str(old['id']),window=plan['window_label'])
            run=None;files=[]
            if live['status']=='ok':
                run=ctx['runroot']/('merged_'+str(old['t_k']))
                self.stages.prepare_position(event,plan,ctx['bundle'],run,lock_held=True)
                numbers,files=self.stages.product('POSITION',event,run,ctx['runroot']/('POSITION_'+str(old['t_k'])),{},lock_held=True)
            elif live['status'] in ('no_exposure','excluded_sun'):
                numbers=dict(outcome=live['status'],map_status='unavailable: '+live['status'],livetime=0.)
            else: raise ValueError('Merged decade coverage: '+live['status'])
            products.publish(self.data,event,plan,'cum','POSITION',numbers,evidence=ctx['evidence'],
                inputs=ctx['bundle'].get('files',[]),science_digest=key,stamp=ctx['stamp'],
                finality=ctx['finality'],files=files,run_dir=run)
            self.ledger.update(old['id'],result=dict(old.get('result') or {},required_products=['POSITION'],
                                                    position_parent_checkpoint=item['t_k']))

    def run(self,maximum=None,dry_run=False,*,seen=None,deadline=None,monotonic=time.monotonic):
        if dry_run: return self.ledger.items()
        seen=set() if seen is None else seen
        self.last_error=None; processed=0; claimed=0
        with file_lock(self.data/'state/supervisor.lock'):
            from engine.r5_parallel import workers_alive
            if workers_alive(self.data):
                # Their claimed rows are live: no wholesale recovery and no second claimer.
                return dict(processed=0,claimed=0,last_error='Parallel R5 workers are active on this data root; serial run refused')
            self.ledger.recover_running()
            cleanup_sweep(self.data,self.ledger)
            disk=disk_status(self.data)
            if disk['disk_low']:
                log(self.data,'INFRA',reason='disk_low',**disk)
                return dict(processed=0,claimed=0,**disk)
            self.autofix.tick()
            if not same_execution(self.startup_stamp,code_stamp(self.repo)):
                return dict(processed=0,claimed=0,restart_required=True)
            self.ledger.ready(self.clock())
            while not self.stop() and (maximum is None or claimed<maximum):
                if deadline is not None and monotonic()>=deadline: break
                if not same_execution(self.startup_stamp,code_stamp(self.repo)):
                    return dict(processed=processed,claimed=claimed,last_error=self.last_error,restart_required=True)
                disk=disk_status(self.data)
                if disk['disk_low']:
                    log(self.data,'INFRA',reason='disk_low',**disk)
                    return dict(processed=processed,claimed=claimed,**disk)
                fetcher=getattr(getattr(self.stages,'acquisitions',None),'fetcher',None)
                if fetcher is not None:
                    fetcher.deadline=deadline;fetcher.monotonic=monotonic;fetcher.stop=self.stop;fetcher.heartbeat=self.heartbeat
                item=self.ledger.claim(exclude=seen)
                if item is None: break
                seen.add(item['id']);claimed+=1;self.one(item)
                row=self.ledger.get(item['id'])
                waiting=(row['state']=='waiting_data' and (row['data_waits']>item.get('data_waits',0) or row['outcome'] in ('rate_limited','query_pending','disk_low')))
                if not waiting: processed+=1
                if row['outcome']=='disk_low': break
            self.autofix.tick()
            return dict(processed=processed,claimed=claimed,counts=self.ledger.counts(),last_error=self.last_error,
                        restart_required=not same_execution(self.startup_stamp,code_stamp(self.repo)))

    def process(self,item,*,deadline=None,monotonic=time.monotonic):
        """One checkpoint the parallel coordinator already claimed (state 'running'): the
        per-item steps of run(). Claims, recovery, sweeps and autofix ticks stay with the coordinator."""
        self.last_error=None
        fetcher=getattr(getattr(self.stages,'acquisitions',None),'fetcher',None)
        if fetcher is not None:
            fetcher.deadline=deadline;fetcher.monotonic=monotonic;fetcher.stop=self.stop;fetcher.heartbeat=self.heartbeat
        self.one(item)
        row=self.ledger.get(item['id'])
        waiting=(row['state']=='waiting_data' and (row['data_waits']>item.get('data_waits',0) or row['outcome'] in ('rate_limited','query_pending','disk_low')))
        return dict(processed=int(not waiting),claimed=1,state=row['state'],outcome=row['outcome'],
                    disk_low=row['outcome']=='disk_low',last_error=self.last_error,
                    restart_required=not same_execution(self.startup_stamp,code_stamp(self.repo)))
