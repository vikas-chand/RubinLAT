"""C2 real Fermitools replay; never imported by pytest. No network or live data writes."""
from pathlib import Path
import os,sys,json,shutil,time,statistics,traceback
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
DATA=Path(os.environ.get('RUBINLAT_DATA',ROOT/'RubinLAT_data/test_tmp_phase3/round2_replay'))
os.environ['RUBINLAT_DATA']=str(DATA)
os.environ['RUBINLAT_FGL']=str(DATA/'archive/gll_psc_v35.fit')
os.environ['RUBINLAT_OFFLINE']='1'
os.environ['RUBINLAT_AUTOFIX_COMMAND']='["/usr/bin/true"]'
AUDIT=Path(__file__).parent
from engine.pipeline_common import file_lock,write_json
from engine.r5_daemon import initialize
from engine.r5_runner import R5Runner,FollowupStages
from engine.r5_data import Acquisitions
from engine.r5_policy import wall_from_met,ladder
from engine.connector import AlertTarget
from engine.fetch import met_to_mjd
from engine.product_store import file_record,clean
from engine import r5_products as products,prep,product_science
from engine.tests.phase3_archive import MockFSSC
import requests
requests.sessions.Session.request=lambda *a,**k:(_ for _ in ()).throw(RuntimeError('C2 network forbidden'))

COSTS=dict(schema='phase3-round2-real-replay',measurements=[],products=[],checkpoints=[],archives=[],
           note='All measurement preparations execute installed Fermitools. No test doubles for tools or likelihood.')
clock=[0.]


def save():
    write_json(AUDIT/'phase3_round2_progress.json',COSTS)


class NoAgent:
    def tick(self):pass
    def open(self,*a,**k):raise RuntimeError('Harness encountered CODE failure; no agent launched')


class RealStages(FollowupStages):
    def measure(self,event,plan,role,bundle,live,run,*,lock_held):
        commands=[];original=prep.run_gt
        def tool(name,**params):
            start=time.monotonic();original(name,**params)
            commands.append(dict(tool=name,arguments=params,wall_seconds=time.monotonic()-start,exit_status=0))
        prep.run_gt=tool;start=time.monotonic()
        try:numbers=super().measure(event,plan,role,bundle,live,run,lock_held=lock_held)
        finally:prep.run_gt=original
        elapsed=time.monotonic()-start
        receipt=clean(dict(event=event['orcus_id'],t_k=plan['t_k'],role=role,recipe=plan['windows'][role]['recipe']['name'],
                     wall_seconds=elapsed,run_dir=str(run),commands=commands,numbers=numbers,
                     real_fermitools=True,real_likelihood=numbers.get('n_events',0)>0))
        COSTS['measurements'].append(receipt);write_json(run/'real_fit_receipt.json',receipt);save()
        print('FIT',event['orcus_id'],plan['t_k'],role,numbers['outcome'],numbers.get('n_events'),
              numbers.get('TS_g2'),numbers.get('ul95_profile'),'seconds',round(elapsed,3),flush=True)
        return numbers

    def product(self,product,event,run,out,summary,*,lock_held):
        start=time.monotonic();result=super().product(product,event,run,out,summary,lock_held=lock_held)
        COSTS['products'].append(dict(event=event['orcus_id'],product=product,wall_seconds=time.monotonic()-start,out=str(out)))
        save();return result


def archive(name,src):
    dest=DATA/'archive'/name;dest.mkdir(parents=True,exist_ok=True)
    for file in ('ph_0000.fits','ft2.fits'):
        source=Path(src)/file;out=dest/file
        if not out.exists():shutil.copyfile(source,out)
        # Never mutate the source; immutable copied archive is the mock's only input.
        COSTS['archives'].append(dict(source=file_record(source),copy=file_record(out)))
    return dest


def event(name,t0,ra,dec,kind):
    meta=dict(kind=kind,t0_met=t0,t0_source='instrument trigger' if kind=='gcn' else 'synthetic first detection',
              t0_precision_s=.000001,t0_imprecise=False,t0_status='resolved',trigger_streams=['Swift'])
    if kind=='source':meta['photometry']=[dict(mjd=met_to_mjd(t0-500),mag=None,limiting_mag=20,filter='g'),
                                        dict(mjd=met_to_mjd(t0),mag=18,filter='g')]
    return AlertTarget(name,ra,dec,met_to_mjd(t0),'grb' if kind=='gcn' else 'sn','orcus',
                       'GCN' if kind=='gcn' else 'SN II',orcus_id=name,meta=meta)


def replay(state,target,source,stop):
    t0=target.meta['t0_met'];clock[0]=t0+1000+43200+6001
    state.reconcile(state.snapshot(target,dict(harness='C2',target=vars(target)),clock[0]))
    fetch=MockFSSC(source/'ph_0000.fits',source/'ft2.fits',lambda:clock[0])
    stages=RealStages(DATA,acquisitions=Acquisitions(DATA,fetch))
    runner=R5Runner(ROOT,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(clock[0]),lock_held=True)
    for row in state.items():
        if (DATA/'state/replay_stop_requested').exists(): raise RuntimeError('Replay stop requested between checkpoints')
        if row['orcus_id']!=target.orcus_id or row['t_k']>stop:continue
        # A resumed harness keeps existing receipts and completes remaining work.
        prior=products.current(DATA,target.orcus_id,row['t_k'],'bin')
        if (row['outcome'] and row['state'] in ('done','waiting_data') and row['finality']!='WAITING_DATA'
            and prior and prior['code']['dep_set_sha']==runner.startup_stamp['dep_set_sha']): continue
        if row['phase']=='FINAL' and row['finality']!='FINAL':
            state.update(row['id'],phase='PROVISIONAL');row=state.get(row['id'])
        clock[0]=t0+row['t_k']+43200+6001
        state.snapshot(target,dict(harness='C2',target=vars(target)),clock[0])
        print('CHECKPOINT',target.orcus_id,row['t_k'],flush=True)
        start=time.monotonic();runner.one(row);after=state.get(row['id'])
        COSTS['checkpoints'].append(dict(event=target.orcus_id,t_k=row['t_k'],state=after['state'],
               outcome=after['outcome'],finality=after['finality'],wall_seconds=time.monotonic()-start,
               result=after['result'],attempts=after['attempts']))
        save()
        if after['state'] in ('held_config','parked','held','failed_infra') or not after['outcome']:
            raise RuntimeError('Checkpoint did not complete: '+json.dumps(after,default=str))
    return fetch,runner


def main():
    DATA.mkdir(parents=True,exist_ok=True)
    old=AUDIT/'phase3_round2_progress.json'
    if old.exists():COSTS.update(json.loads(old.read_text()))
    COSTS.pop('error',None)
    from engine.r5_identity import code_stamp
    stamp=code_stamp(ROOT);snapshot=DATA/'execution'/stamp['dep_set_sha']
    snapshot.mkdir(parents=True,exist_ok=True)
    for name,sha in stamp['source_files'].items():
        out=snapshot/name;out.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,out)
        assert file_record(out)['sha256']==sha
    write_json(snapshot/'identity.json',stamp)
    COSTS.setdefault('execution_sets',{})[stamp['dep_set_sha']]=str(snapshot/'identity.json')
    grb=archive('GRB261010A','/Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/lat/fetch')
    sn=archive('SN_field',ROOT/'RubinLAT_data/fetch/2f7f0812261c1232_sn_797139160_814503373')
    cat=DATA/'archive/gll_psc_v35.fit'
    if not cat.exists():shutil.copyfile('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit',cat)
    state=initialize(DATA)
    with file_lock(ROOT/'RubinLAT_data/state/fermitools.lock'):
        print('LIVE FERMITOOLS LOCK ACQUIRED',flush=True)
        replay(state,event('GRB261010A_R5',813352628.162212,248.748,26.582,'gcn'),grb,80000)
        replay(state,event('SN_field_R5',813000000.,186.609,8.394,'source'),sn,864000)
    models={}
    for recipe in ('SHORT','LONG'):
        values=[r['wall_seconds'] for r in COSTS['measurements'] if r['recipe']==recipe]
        if values:models[recipe]=statistics.mean(values)
    image=[r['wall_seconds'] for r in COSTS['products'] if r['product']=='IMAGE']
    if image:models['IMAGE']=statistics.mean(image)
    COSTS['measured_cost_model']=models if len(models)==3 else None
    COSTS['pages']={oid:products.render(DATA,state,oid) for oid in ('GRB261010A_R5','SN_field_R5')}
    COSTS.pop('error',None)
    COSTS['status']='provisional replay complete';save()
    prior=AUDIT/'phase3_costs.json'
    backup=AUDIT/'phase3_round1_costs.json'
    if prior.exists() and not backup.exists():shutil.copyfile(prior,backup)
    write_json(prior,COSTS)


if __name__=='__main__':
    try:main()
    except BaseException as exc:
        COSTS['error']=repr(exc);save();traceback.print_exc();raise
