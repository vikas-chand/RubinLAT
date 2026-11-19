"""Protected R5 polling, scheduling and daemon lifecycle. All I/O is injectable."""
from collections import Counter
from dataclasses import asdict
from pathlib import Path
from urllib.parse import quote
import json
import math
import os
import signal
import time
from engine import pipeline_config as config
from engine.ledger import Ledger
from engine.orcus import OrcusClient,_gcn_target as gcn_target
from engine.pipeline_common import ConfigError,InfraError,file_lock,write_json,utcnow,append_jsonl,redact
from engine.product_store import digest
from engine.trigger_clock import trigger_time,notices,stream_kind
from engine.r5_policy import (POLICIES,POLICY_OPTIONS,anchor_for,class_row,ladder,checkpoint_plan,
                              plan_cost,met_from_wall,cost_model)
from engine.r5_state import R5State,install,readonly
from engine.r5_runner import R5Runner

RESTART_EXIT = 75
CONFIG_EXIT = 78


def guard(data,live=False):
    root=Path(data).resolve(); reference=(config.REPO/'RubinLAT_data').resolve()
    same=(root==reference or (root.exists() and reference.exists() and os.path.samefile(root,reference)))
    if same and not live:
        raise ConfigError('Refusing live data root without --live')


def initialize(data):
    from engine.r5_safety import validate_areas
    validate_areas(data)
    # schedule is the only DDL owner; daemon invokes it before its first cycle.
    with file_lock(Path(data)/'state/supervisor.lock'):
        ledger = Ledger(data); install(ledger)
    return R5State(data)


def resolve_clock(client,event,data):
    """Outside the list hot path. Stable cache per notice set, no TTL eviction."""
    first = trigger_time(event)
    if first.get('status')!='pending': return first
    key = digest([event.get('id',event.get('dateobs')),sorted(str(n.get('ivorn')) for n in notices(event))])
    path = Path(data)/'state/trigger_clocks'/(key+'.json')
    if path.exists(): return json.loads(path.read_text())['clock']
    detail = client._get('/api/gcn_event/'+quote(str(event['dateobs']),safe=''),cache=False)
    clock = trigger_time(detail)
    if clock.get('status')=='pending': return clock
    receipt = dict(clock=clock,response_sha256=digest(detail),event=detail,retrieved_utc=utcnow())
    clock['response_sha256'] = receipt['response_sha256']
    write_json(path,receipt)
    return clock


def poll_registry(state,client,clock=time.time,*,deadline=None,monotonic=time.monotonic,stop=lambda:False):
    client._r5_deadline=deadline;client._r5_monotonic=monotonic;client._r5_stop=stop
    counts = Counter(); errors = []; pending = []
    def failure(kind,exc):
        message = kind+': '+redact(str(exc)); errors.append(message)
        append_jsonl(state.data/'logs/r5_poll.jsonl',dict(utc=utcnow(),kind=kind,error=message))
    try:
        events = client.list_gcn_events(); counts['gcn_polled']=1
    except Exception as exc: failure('Orcus GCN list',exc); events = []
    for event in events:
        try:
            target = gcn_target(event)
            if target:
                pending.append((event,target)); counts['gcn_eligible'] += 1
        except Exception as exc: failure('GCN event '+str(event.get('id') if isinstance(event,dict) else 'malformed'),exc)
    # Detail calls are deliberately outside both list loops and only for
    # supported trigger streams; transient errors retain explicit pending T0.
    for event,target in pending:
        if stop() or (deadline is not None and monotonic()>=deadline): break
        raw = event
        try:
            if target.meta.get('t0_status')=='pending':
                resolved = resolve_clock(client,event,state.data)
                target.meta.update({k:v for k,v in resolved.items() if k!='status'})
                target.meta['t0_status'] = resolved['status']
                target.meta['t0_imprecise']=resolved.get('t0_imprecise',resolved['status']!='resolved')
                if 't0_conflict' not in resolved: target.meta.pop('t0_conflict',None)
                if resolved.get('t0_mjd') is not None: target.t0_mjd = resolved['t0_mjd']
                raw = dict(event=event,resolved_clock=resolved)
        except Exception as exc: failure('trigger detail '+target.orcus_id,exc)
        state.snapshot(target,raw,met_from_wall(clock()))
    try: sources = client.list_sources((13,))
    except Exception as exc: failure('Orcus sources list',exc); sources = []
    cursor_path=state.data/'state/r5_poll_cursor.json'
    cursor=json.loads(cursor_path.read_text()).get('source',0) if cursor_path.exists() else 0
    sources=sorted(sources,key=lambda r:str(r.get('id','')))
    start=cursor%len(sources) if sources else 0
    sources=sources[start:]+sources[:start]
    attempted=0
    for source in sources:
        if stop() or (deadline is not None and monotonic()>=deadline): break
        attempted+=1
        try:
            oid = str(source['id']);raw = client.get_source(oid); phot = client.photometry(oid)
            target = client.source_target(oid,source=raw,photometry=phot)
            target.meta.update(photometry=phot,tags=raw.get('tags',[]))
            state.snapshot(target,dict(source=raw,photometry=phot),met_from_wall(clock())); counts['sources'] += 1
        except Exception as exc: failure('source '+str(source.get('id')),exc)
    if sources: write_json(cursor_path,dict(source=(start+attempted)%len(sources)))
    counts['sources_available']=len(sources)
    return dict(counts=counts,last_error='; '.join(errors) or None)


def policy_config(data,policies=None,*,persist=True):
    path=Path(data)/'state/r5_policies.json'
    def validate(values):
        from engine.r5_policy import valid_policies
        if not valid_policies(values):
            raise ConfigError('Invalid R5 policies: known keys and hold/10 d floor/365 d generic ladder required')
        return values
    try:
        saved=validate(json.loads(path.read_text())) if path.exists() else {}
        env=validate(json.loads(os.environ['RUBINLAT_R5_POLICIES'])) if 'RUBINLAT_R5_POLICIES' in os.environ else {}
        explicit=validate(policies) if policies is not None else {}
    except (ValueError,TypeError,OSError) as exc: raise ConfigError('Invalid or unreadable R5 policy JSON') from exc
    values={**POLICIES,**saved,**env,**explicit}
    # Old flat files have no provenance: every saved key remains explicit,
    # including values equal to round-5 defaults. Environment stays cycle-local.
    persisted={**saved,**explicit}
    if persist and (not path.exists() or saved!=persisted): write_json(path,persisted)
    return values


def reconcile_events(state,policies=None,now=None,stamp=None,*,exclude=(),only=None):
    """Reconcile without the status report. The parallel coordinator passes its in-flight
    events as `exclude` and reconciles them with `only` before their next claim."""
    with file_lock(state.data/'state/supervisor.lock'):
        policies=policy_config(state.data,policies)
        for snapshot in state.snapshots():
            if snapshot['orcus_id'] in exclude or (only is not None and snapshot['orcus_id'] not in only): continue
            state.reconcile(snapshot,policies,now)
        refresh_code(state,now,stamp=stamp,policies=policies,exclude=exclude,only=only)


def reconcile(state,policies=None,now=None,stamp=None):
    reconcile_events(state,policies,now,stamp)
    return status(state.data)


def _preview_legacy(row):
    """Read-only forecast only. Never schedules or copies a legacy T0 into R5."""
    t = json.loads(row['payload']) if isinstance(row['payload'],str) else row['payload']
    t = json.loads(json.dumps(t)); meta = t.setdefault('meta',{})
    if meta.get('kind')=='gcn':
        tags = ' '.join(map(str,meta.get('tags',[]))).lower()
        aliases = ' '.join(map(str,meta.get('aliases',[]))).lower()
        if 'einstein' in tags or 'ep#' in aliases: meta['trigger_streams']=['WXT']
        elif 'swift' in tags+aliases: meta['trigger_streams']=['Swift']
        elif 'svom' in tags+aliases: meta['trigger_streams']=['SVOM']
        elif 'fermi' in tags+aliases: meta['trigger_streams']=['GBM']
        meta['t0_status']='pending'
    return t


def preview(data,policies=None):
    model=cost_model()
    policies=policy_config(data,policies,persist=False)
    db = readonly(data); rows = []; snapshots = []
    if db:
        try:
            tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            rows = [dict(r) for r in db.execute('SELECT * FROM items')] if 'items' in tables else []
            if 'r5_snapshots' in tables:
                snapshots = [dict(r) for r in db.execute('SELECT * FROM r5_snapshots s WHERE id=(SELECT id FROM r5_snapshots WHERE orcus_id=s.orcus_id ORDER BY snapshot_met DESC,id DESC LIMIT 1)')]
        finally: db.close()
    old = {r['orcus_id']:json.loads(r['payload']) for r in rows}
    candidates = {r['orcus_id']:(_preview_legacy(r),None) for r in rows}
    candidates.update({s['orcus_id']:(R5State.hydrate(s['payload'],s['raw']),s['sha256']) for s in snapshots})
    classes = Counter(); holds = Counter(); hold_reasons = Counter(); events = []; costs = {}; total = 0.; mapped_upper = 0.
    for oid,(target,sha) in candidates.items():
        a = anchor_for(target,sha or 'NO_FRESH_SNAPSHOT',policies)
        cls = class_row(target); classes[cls.get('family','unmapped')] += 1
        reason = a.get('hold') or (None if sha else 'fresh snapshot required')
        if reason:
            holds[reason] += 1
            hold_reasons.update(reason.split('; '))
        hours = 0.
        if not reason:
            previous = 0
            for tk in a['checkpoints']:
                hours += plan_cost(checkpoint_plan(a,tk,previous,1),model); previous = tk
            total += hours
        # Scenario costs are conditional workloads, never fabricated optical
        # brackets or precise trigger times. All retain the timing-evidence gate.
        for h in a.get('hold_reasons',[]):
            if h not in POLICIES: continue
            group = costs.setdefault(h,dict(count=0,lane_hours={p:0. for p in POLICY_OPTIONS}))
            group['count'] += 1
            for option,stop in (('10 d floor',864000),('365 d generic ladder',31536000)):
                stop=max(stop,cls.get('t_stop_s',0))
                hypothetical = dict(t0_met=0.,ra=target.get('ra',0.),dec=target.get('dec',0.),t_stop_s=stop)
                previous = 0; amount = 0.
                for tk in ladder(stop):
                    amount += plan_cost(checkpoint_plan(hypothetical,tk,previous,1),model); previous = tk
                group['lane_hours'][option] += amount
        if cls.get('family') and not cls.get('pending'):
            hypothetical=dict(t0_met=0.,ra=target.get('ra',0.),dec=target.get('dec',0.),t_stop_s=cls['t_stop_s'])
            previous=0
            for tk in ladder(cls['t_stop_s']):
                mapped_upper+=plan_cost(checkpoint_plan(hypothetical,tk,previous,1),model);previous=tk
        old_t = old.get(oid,{}).get('t0_mjd')
        from engine.fetch import mjd_to_met
        events.append(dict(orcus_id=oid,class_row=cls,hold=reason,old_t0_met=mjd_to_met(old_t) if old_t else None,
                           new_t0_met=a.get('t0_met') if sha else None,t0_source=a.get('t0_source') if sha else 'pending fresh trigger/photometry snapshot',
                           checkpoints=len(a.get('checkpoints',[])) if not reason else 0,lane_hours=hours))
    return dict(dry_run=True,legacy_rows=len(rows),events=events,counts_per_class=dict(classes),
                counts_per_hold=dict(holds),counts_per_hold_reason=dict(hold_reasons),hold_scenarios=costs,lane_hours=total,mapped_unmerged_lane_hours=mapped_upper,cost_model=model,
                note='Read-only. Missing snapshots/clocks stay pending; hold scenario costs assume all bins exposed, before bracket merges; no network or legacy payload scheduling.')


def status(data,db=None):
    """From a private read-only copy, or from `db` (the parallel coordinator's live connection)."""
    own=db is None
    if own: db = readonly(data)
    if db is None: return {}
    try:
        model=cost_model()
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        legacy = dict(db.execute('SELECT state,count(*) FROM items GROUP BY state')) if 'items' in tables else {}
        r5 = dict(db.execute('SELECT state,count(*) FROM r5_items GROUP BY state')) if 'r5_items' in tables else {}
        backlog = sum(plan_cost(json.loads(r[0]),model) for r in db.execute("SELECT plan FROM r5_items WHERE state!='done'")) if 'r5_items' in tables else 0.
        events = dict(db.execute('SELECT status,count(*) FROM r5_events GROUP BY status')) if 'r5_events' in tables else {}
        return dict(legacy=legacy,r5=r5,events=events,backlog_lane_hours=backlog,cost_model=model)
    finally:
        if own: db.close()


def schedule(data,*,dry_run=False,live=False,client=None,policies=None):
    guard(data,live)
    if dry_run: return preview(data,policies)
    if live:
        try: validate_catalog()
        except ConfigError as exc:
            write_json(Path(data)/'state/daemon_heartbeat.json',dict(utc=utcnow(),last_error=str(exc),configuration_error=True))
            raise
    policy_config(data,policies,persist=False)
    client=client or OrcusClient(data=data,cache_ttl=0)  # credentials before any DDL
    from engine.r5_parallel import acquire_daemon_lock
    hold=acquire_daemon_lock(data,exclusive=False)  # a parallel coordinator owns reconcile while it runs
    try:
        state = initialize(data)
        poll = poll_registry(state,client)
        return dict(poll=poll,schedule=reconcile(state,policies))
    finally: hold.close()


def validate_catalog():
    """Fail before polling or schema changes if the resolved catalog is unreadable."""
    from astropy.io import fits
    from engine.r5_identity import catalog_path
    path=catalog_path()
    try:
        with fits.open(path,memmap=False) as hdus:
            hdus.verify('exception')
            for hdu in hdus:
                data=hdu.data
                if data is not None and getattr(data,'names',None):
                    for name in data.names: data.field(name).copy()
    except Exception as exc:
        raise ConfigError(f'Unreadable FITS catalog: {path} ({type(exc).__name__})') from exc


class StopFlag:
    def __init__(self): self.requested = False; self.count = 0
    def __call__(self): return self.requested
    def handle(self,signum,frame): self.requested = True; self.count += 1


def daemon(data,*,interval=600,once=False,max_per_cycle=None,live=False,client=None,
           runner_factory=None,clock=time.time,sleep=time.sleep,stop=None,policies=None,
           max_cycle_seconds=1800,monotonic=time.monotonic,workers=None,worker_factory=None,autofix=None):
    """workers (--workers, RUBINLAT_R5_WORKERS, default 1): 1 is the serial loop below;
    N>1 runs checkpoints in N spawned worker processes (engine/r5_parallel.py)."""
    guard(data,live)
    from engine.r5_safety import disk_status,validate_areas,cleanup_sweep,log
    try:
        if live: validate_catalog()
        if not os.environ.get('RUBINLAT_AUTOFIX_COMMAND'): raise ConfigError('daemon requires RUBINLAT_AUTOFIX_COMMAND JSON argv')
        argv=json.loads(os.environ['RUBINLAT_AUTOFIX_COMMAND'])
        if not isinstance(argv,list) or not argv or not all(isinstance(v,str) and v for v in argv): raise ConfigError('Invalid autofix JSON argv')
        if not math.isfinite(interval) or not math.isfinite(max_cycle_seconds) or interval<=0 or max_cycle_seconds<=0 or (max_per_cycle is not None and max_per_cycle<0):
            raise ConfigError('Invalid daemon interval/count')
        policy_config(data,policies,persist=False)
        workers=config.r5_workers(workers);config.fssc_concurrency()
        disk_status(data);validate_areas(data)
        client=client or OrcusClient(data=data,cache_ttl=0)
    except (ConfigError,ValueError,TypeError,OSError) as exc:
        refusal=dict(utc=utcnow(),pid=os.getpid(),workers=workers,last_error=str(exc),
                     configuration_error=True,exit_code=CONFIG_EXIT)
        append_jsonl(Path(data)/'logs/daemon_refusals.jsonl',refusal)
        # A shared owner may be a serial daemon. Only an exclusive nonblocking
        # lock proves that publishing a configuration heartbeat cannot clobber it.
        from engine.r5_parallel import acquire_daemon_lock
        try: refusal_hold=acquire_daemon_lock(data,exclusive=True)
        except (ConfigError,OSError): pass
        else:
            try: write_json(Path(data)/'state/daemon_heartbeat.json',refusal)
            finally: refusal_hold.close()
        return CONFIG_EXIT
    stop = stop or StopFlag(); old = {}
    from engine.r5_parallel import acquire_daemon_lock,wait_for_workers
    try: hold=acquire_daemon_lock(data,exclusive=workers>1)  # serial daemons share; a coordinator is alone
    except ConfigError as exc:
        append_jsonl(Path(data)/'logs/daemon_refusals.jsonl',dict(utc=utcnow(),pid=os.getpid(),
                     workers=workers,last_error=str(exc),configuration_error=True,exit_code=CONFIG_EXIT))
        return CONFIG_EXIT
    try:
        if isinstance(stop,StopFlag):
            for sig in (signal.SIGINT,signal.SIGTERM): old[sig] = signal.signal(sig,stop.handle)
        state = initialize(data)  # hold daemon lock before waiting on supervisor.lock
        if workers>1:
            return _parallel(data,state,workers=workers,worker_factory=worker_factory,autofix=autofix,client=client,
                             interval=interval,once=once,max_per_cycle=max_per_cycle,clock=clock,sleep=sleep,stop=stop,
                             policies=policies,max_cycle_seconds=max_cycle_seconds,monotonic=monotonic)
        runner = runner_factory(state,stop) if runner_factory else R5Runner(config.REPO,state,stop=stop,clock=clock)
        client = client or OrcusClient(data=data,cache_ttl=0)
        from engine.r5_identity import code_stamp,same_execution
        startup=getattr(runner,'startup_stamp',code_stamp(config.REPO))
        repo=getattr(runner,'repo',config.REPO)
        with file_lock(state.data/'state/supervisor.lock'):
            if not wait_for_workers(state.data,stop=stop): return 0
            state.recover_running()
            cleanup_sweep(data,state)
        cycle = 0
        while not stop():
            cycle+=1;seen=set();processed=0;claimed=0;runner_error=None;effective=None
            cycle_start=monotonic()
            poll_start=monotonic();poll_deadline=poll_start+min(interval,max_cycle_seconds)
            restart=not same_execution(startup,code_stamp(repo))
            poll={'last_error':None}
            if not restart:
                poll=poll_registry(state,client,clock,deadline=poll_deadline,monotonic=monotonic,stop=stop)
                try:
                    effective=policy_config(data,policies,persist=False)
                    reconcile(state,policies,clock(),stamp=startup)
                    runner.effective_policies=dict(effective)
                except ConfigError as exc:
                    write_json(Path(data)/'state/daemon_heartbeat.json',dict(utc=utcnow(),last_error=str(exc),configuration_error=True))
                    return CONFIG_EXIT
            poll_seconds=monotonic()-poll_start
            deadline=monotonic()+min(interval,max_cycle_seconds)
            from engine.r5_safety import disk_status,log
            with file_lock(state.data/'state/supervisor.lock'):
                cleanup_sweep(data,state)
            disk=disk_status(data)
            if disk['disk_low']: log(data,'INFRA',reason='disk_low',**disk)
            def heartbeat():
                write_json(Path(data)/'state/daemon_heartbeat.json',dict(utc=utcnow(),cycle=cycle,
                    processed=processed,claimed=claimed,**status(data),last_error=poll['last_error'] or runner_error,
                    restart_required=restart,execution=startup,poll_seconds=poll_seconds,policies=effective,poll_counts=poll.get('counts',{}),
                    claim_budget_exhausted=monotonic()>=deadline,**disk))
            runner.heartbeat=heartbeat
            heartbeat()
            while (not disk['disk_low'] and not stop() and not restart and monotonic()<deadline and
                   (max_per_cycle is None or claimed<max_per_cycle)):
                if isinstance(runner,R5Runner):
                    result=runner.run(maximum=1,seen=seen,deadline=deadline,monotonic=monotonic)
                else: result=runner.run(maximum=1)
                if 'disk_low' in result: disk={k:result[k] for k in ('disk_low','free_bytes','min_free_bytes')}
                processed+=result.get('processed',0)
                count=result.get('claimed',result.get('processed',0));claimed+=count
                restart=result.get('restart_required',False)
                runner_error=result.get('last_error') or runner_error
                heartbeat()
                if restart or not count: break
            heartbeat()
            if restart: return RESTART_EXIT
            if once: return 0
            wake=cycle_start+interval
            while not stop() and monotonic()<wake: sleep(min(1.,wake-monotonic()))
        return 0
    finally:
        for sig,handler in old.items(): signal.signal(sig,handler)
        hold.close()


def _parallel(data,state,*,workers,worker_factory,autofix,**options):
    from engine.r5_parallel import RunnerFactory,run_parallel
    from engine.r5_identity import load_execution
    factory=worker_factory or RunnerFactory(config.REPO,policies=options['policies'])
    repo=Path(getattr(factory,'repo',None) or config.REPO)
    if autofix is None:
        from engine.r5_runner import R5AutoFix
        autofix=R5AutoFix(repo,state)
    outcome=run_parallel(data,state,workers=workers,factory=factory,autofix=autofix,repo=repo,
                         startup=load_execution(repo),**options)
    return CONFIG_EXIT if outcome=='config' else RESTART_EXIT if outcome=='restart' else 0


def legacy_gcn_poll(ledger,client,events):
    """Timing-only legacy poll hook; existing queued payloads retain their T0."""
    targets=[]
    for event in events:
        try:
            target=gcn_target(event)
            if target: targets.append((event,target))
        except Exception as exc:
            append_jsonl(ledger.data/'logs/gcn_poll.jsonl',dict(utc=utcnow(),orcus_id=event.get('id') if isinstance(event,dict) else 'malformed',error=redact(str(exc))))
    for event,target in targets:
        pending=False
        try:
            if target.meta.get('t0_status')=='pending':
                clock=resolve_clock(client,event,ledger.data)
                target.meta.update({k:v for k,v in clock.items() if k!='status'})
                target.meta['t0_status']=clock['status']
                target.meta['t0_imprecise']=clock.get('t0_imprecise',clock['status']!='resolved')
                if 't0_conflict' not in clock: target.meta.pop('t0_conflict',None)
                target.t0_mjd=clock.get('t0_mjd',target.t0_mjd)
                pending=clock['status']=='pending'
        except Exception as exc:
            pending=True
            append_jsonl(ledger.data/'logs/gcn_poll.jsonl',dict(utc=utcnow(),orcus_id=target.orcus_id,error=redact(str(exc))))
        # Existing legacy rows are immutable to this timing-resolution hook.
        with ledger.connect() as db:
            exists=db.execute('SELECT * FROM items WHERE orcus_id=? AND channel=? AND window_label=?',
                              (target.orcus_id,target.channel,target.channel)).fetchone()
        if exists:
            if (exists['state']=='held_config' and exists['config_message']=='trigger detail pending'
                and exists['attempts']==0 and not pending and not target.meta.get('t0_conflict')):
                ledger.update(exists['id'],'new',payload=asdict(target),config_message=None)
            if target.meta.get('t0_conflict'):
                append_jsonl(ledger.data/'logs/gcn_poll.jsonl',dict(utc=utcnow(),orcus_id=target.orcus_id,
                    error='T0 conflict on existing legacy row; unchanged'))
            continue
        item=ledger.add(target)
        if target.meta.get('t0_conflict'):
            ledger.update(item['id'],'held_config',config_message='Trigger T0 conflicts with dateobs by more than 1 s')
        elif pending:
            ledger.update(item['id'],'held_config',config_message='trigger detail pending')
    return len(targets)


def refresh_code(state,now=None,*,stamp=None,limit=8,policies=None,exclude=(),only=None):
    """Queue a bounded batch of affected P3 reruns without resetting finality."""
    from engine.r5_identity import code_stamp
    from engine.r5_products import current
    stamp=stamp or code_stamp(config.REPO);now=time.time() if now is None else now
    policies=policy_config(state.data,policies,persist=False)
    scheduled=0
    for item in state.items():
        if scheduled>=limit: break
        if item['orcus_id'] in exclude or (only is not None and item['orcus_id'] not in only): continue
        if item['state'] in ('running','held_config') or item.get('rerun_pending') or item['outcome'] in ('merged','not_applicable'):continue
        record=current(state.data,item['orcus_id'],item['t_k'],'bin')
        old=item['plan']
        # Reconcile owns new-anchor scheduling. Its reset still has immutable
        # records from the old anchor, which must not turn the reset into P3.
        if not record or record['plan']['anchor_revision']!=old['anchor_revision']: continue
        anchor=state.anchor(item['orcus_id'],old['anchor_revision'])
        previous=int(round(old['windows']['bin']['met_start']-old['t0_met']))
        plan=checkpoint_plan(anchor,item['t_k'],previous,old['anchor_revision'],policies)
        code_changed=record['code'].get('dep_set_sha')!=stamp['dep_set_sha']
        recipe_changed=any(record['plan']['windows'][role]['recipe']!=plan['windows'][role]['recipe']
                           for role in ('bin','cum'))
        if code_changed or recipe_changed:
            from engine.rubinlat_run import LATENCY_S
            from engine.r5_policy import wall_from_met
            reason='code_changed' if code_changed else 'settings_changed'
            state.replan(item,reason=reason,policies=policies)
            due=now
            if item['phase']=='FINAL' and item['finality']!='FINAL':
                due=max(now,item.get('retry_at') or 0,wall_from_met(item['plan']['windows']['cum']['met_stop']+72*3600+LATENCY_S))
            state.update(item['id'],'waiting_data',retry_at=due,rerun_pending=1,
                         result=dict(item.get('result') or {},rerun_reason=reason))
            scheduled+=1
    return scheduled
