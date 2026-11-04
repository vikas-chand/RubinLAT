"""C3 offline real-fit replay. Run only under the live Fermitools lock."""
from pathlib import Path
import json,os,sys,time,shutil,traceback,hashlib
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'RubinLAT_data/test_tmp_phase3/round3_replay'
os.environ.update(RUBINLAT_DATA=str(DATA),RUBINLAT_FSSC_RATE_STATE=str(DATA/'quota/fssc_rate.json'),
                  RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]',PYTHONDONTWRITEBYTECODE='1')
sys.path.insert(0,str(Path(__file__).parent))
import replay_phase3_round2 as core
from replay_phase3_round2_final import append_table
from engine.pipeline_common import file_lock,write_json
from engine.r5_data import Acquisitions,visibility
from engine.r5_runner import R5Runner
from engine.r5_daemon import initialize
from engine.r5_policy import wall_from_met,recipe
from engine.r5_safety import cleanup_runs,retain_acquisitions
from engine.r5_identity import code_stamp
from engine.tests.phase3_archive import MockFSSC
from engine import r5_products as products
from engine.product_store import file_record
from astropy.io import fits
import numpy as np
import socket
socket.create_connection=lambda *a,**k:(_ for _ in ()).throw(RuntimeError('C3 network forbidden'))
AUDIT=Path(__file__).parent
RESULT=dict(schema='phase3-round3-real-replay',measurements=[],products=[],checkpoints=[],archives=[],cleanup=[],
            corrections=[],network_calls=[],status='running')
core.COSTS=RESULT
core.save=lambda:write_json(AUDIT/'phase3_round3_progress.json',RESULT)
T0=813352628.162212


def save():core.save()
def size(root):return sum(p.stat().st_size for p in root.rglob('*') if p.is_file())

def track_cleanup(data,state,oid=None):
    before={str(p):size(p) for p in (Path(data)/'r5_runs').glob('*/*/*') if p.is_dir()}
    manifests=cleanup_runs(data,state,oid=oid)
    for path,n in before.items():
        p=Path(path);after=size(p)
        if n!=after:
            meta=json.loads((p/'prep_meta.json').read_text()) if (p/'prep_meta.json').exists() else {}
            RESULT['cleanup'].append(dict(run_dir=path,before_bytes=n,after_bytes=after,
                recipe=meta.get('recipe',{}).get('name'),manifest=str(p/'run_manifest.json')))
    save();return manifests

import engine.r5_runner as runner_module
runner_module.cleanup_runs=track_cleanup


def run_item(state,runner,item,label):
    start=time.monotonic();runner.one(state.get(item['id']));row=state.get(item['id'])
    RESULT['checkpoints'].append(dict(event=row['orcus_id'],t_k=row['t_k'],pass_name=label,
        state=row['state'],outcome=row['outcome'],finality=row['finality'],wall_seconds=time.monotonic()-start))
    save();print('CHECKPOINT',label,row['orcus_id'],row['t_k'],row['state'],row['finality'],row['outcome'],flush=True)
    if row['state'] in ('held','held_config','parked','failed_infra') or not row['outcome']:
        raise RuntimeError('C3 checkpoint failed: '+str(row))
    return row


def replay(state,target,source,stop):
    t0=target.meta['t0_met'];core.clock[0]=t0+stop+259200+43200+7200
    state.reconcile(state.snapshot(target,{'harness':'C3'},core.clock[0]))
    fetch=MockFSSC(source/'ph_0000.fits',source/'ft2.fits',lambda:core.clock[0])
    runner=R5Runner(ROOT,state,stages=core.RealStages(DATA,acquisitions=Acquisitions(DATA,fetch)),
                    autofix=core.NoAgent(),clock=lambda:wall_from_met(core.clock[0]),lock_held=True)
    items=[i for i in state.items(orcus_id=target.orcus_id) if i['t_k']<=stop]
    for phase in ('PROVISIONAL','FINAL'):
        for item in items:
            run_item(state,runner,item,phase)
    assert all(state.get(i['id'])['finality']=='FINAL' for i in items)
    RESULT.setdefault('events',{})[target.orcus_id]=dict(checkpoints=len(items),submits=len(fetch.calls),
        queries=[dict(query=r['query'],submit_met=r['submit_met'],query_url=r['query_url']) for r in fetch.calls])
    save();return runner,fetch,items


def corrected_delivery(state,target,source,runner,fetch,items):
    with fits.open(source/'ft2.fits') as h:
        rows=h['SC_DATA'].data
        choices=np.flatnonzero((rows['START']>T0+4000)&(rows['STOP']<T0+5000)&(rows['DATA_QUAL']>0))
        assert len(choices)
        mid=float((rows['START'][choices[0]]+rows['STOP'][choices[0]])/2)
    fetch.modify_met=mid;core.clock[0]+=30000
    state.snapshot(target,{'harness':'C3'},core.clock[0])
    # The next normal ladder window requires a higher FINAL horizon and therefore
    # a new acquisition. Fetch only: native GRB photons do not support a 90-ks fit.
    later=next(i for i in state.items(orcus_id=target.orcus_id) if i['t_k']==90000)
    later=dict(later,phase='FINAL',result={'provisional_query_url':'later-provisional'})
    before={(i['t_k'],role):(products.current(DATA,target.orcus_id,i['t_k'],role) or {}).get('revision')
            for i in items for role in ('bin','cum')}
    acquisition=runner.stages.fetch(later,state.anchor(target.orcus_id),core.clock[0],core.clock[0])
    runner.propagate_delivery(later,acquisition)
    queued=[i for i in state.items(orcus_id=target.orcus_id) if i.get('rerun_pending')]
    assert {i['t_k'] for i in queued}=={i['t_k'] for i in items if i['t_k']>=5000}
    assert all(i['result']['rerun_reason']=='delivery_changed' for i in queued)
    RESULT['correction_queue']=dict(row_met=mid,column='DATA_QUAL',old=1,new=0,
        acquisition=acquisition['acquisition'],queued=[i['t_k'] for i in queued],
        later_acquisition_checkpoint=90000,note='Acquisition-only 90-ks FINAL request; no measurement beyond native photon coverage.')
    save()
    for item in queued:
        run_item(state,runner,item,'delivery_changed')
        for role in ('bin','cum'):
            r=products.current(DATA,target.orcus_id,item['t_k'],role)
            RESULT['corrections'].append(dict(t_k=item['t_k'],role=role,old_revision=before[item['t_k'],role],
                new_revision=r['revision'] if r else None,record_path=r['record_path'] if r else None,
                carried_from=(state.get(item['id'])['result'] or {}).get('carried_from')))
    assert all(state.get(i['id'])['finality']=='FINAL' and state.get(i['id'])['state']=='done' for i in items)
    RESULT['events'][target.orcus_id]['submits_including_correction']=len(fetch.calls);save()


def gap_stall(sn):
    start=797491944.09;end=start+500
    from engine.r5_policy import anchor_for,checkpoint_plan
    target=core.event('gap_test',end-1000,186.609,8.394,'gcn');anchor=anchor_for(target,'gap')
    item=dict(orcus_id='gap_test',t_k=1000,phase='PROVISIONAL',plan=checkpoint_plan(anchor,1000,0,1))
    clock=[end+43200]
    fetch=MockFSSC(sn/'ph_0000.fits',sn/'ft2.fits',lambda:clock[0]);acq=Acquisitions(DATA,fetch)
    first=acq.obtain(item,anchor,clock[0],clock[0]);clock[0]=start+7427+43200+1000
    second=acq.obtain(item,anchor,clock[0],clock[0]);w=item['plan']['windows']['bin']
    vis=visibility(second['ft2'],w,target.ra,target.dec,second['ph_files'])
    RESULT['gap_stall']=dict(gap_start=start,gap_seconds=7427,window_end=end,queries=[r['query'] for r in fetch.calls],
        initial_horizons=[first['ft1_horizon'],first['ft2_horizon']],final_horizons=[second['ft1_horizon'],second['ft2_horizon']],visibility=vis)
    assert min(first['ft1_horizon'],first['ft2_horizon'])<end
    assert min(second['ft1_horizon'],second['ft2_horizon'])>=end
    assert len(fetch.calls)==2 and fetch.calls[1]['query']['met_stop']>fetch.calls[0]['query']['met_stop']
    save()


def disk_demo(state,runner):
    before={i['id']:i['attempts'] for i in state.items()}
    os.environ['RUBINLAT_R5_MIN_FREE_GB']='1e9';low=runner.run(maximum=1)
    os.environ.pop('RUBINLAT_R5_MIN_FREE_GB')
    assert low['claimed']==0 and before=={i['id']:i['attempts'] for i in state.items()}
    # A real FINAL no-exposure checkpoint can be rechecked without an extra fit.
    item=next(i for i in state.items() if i['outcome']=='no_exposure' and i['finality']=='FINAL')
    state.update(item['id'],'waiting_data',rerun_pending=1,retry_at=0)
    resumed=runner.run(maximum=1)
    assert resumed['claimed']==1
    RESULT['disk_guard']=dict(low=low,resumed=resumed);save()


def tree_outside():
    files={str(p.relative_to(DATA)):file_record(p)['sha256'] for p in DATA.rglob('*') if p.is_file()
           and p.relative_to(DATA).parts[0] not in ('r5_data','r5_runs')}
    return dict(files=files,sha256=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest())


def main():
    if DATA.exists(): raise RuntimeError('C3 requires a fresh scratch root')
    DATA.mkdir(parents=True)
    grb=core.archive('GRB261010A','/Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/lat/fetch')
    sn=core.archive('SN_field',ROOT/'RubinLAT_data/fetch/2f7f0812261c1232_sn_797139160_814503373')
    cat=DATA/'archive/gll_psc_v35.fit';shutil.copyfile('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit',cat)
    extension=DATA/'archive/GRB_FINAL_mock_extension';extension.mkdir()
    for name,ext in [('ph_0000.fits','GTI'),('ft2.fits','SC_DATA')]:
        with fits.open(grb/name) as h:stop=float(max(h[ext].data['STOP']))
        out=append_table(grb/name,sn/name,ext,stop,T0+600000);out.writeto(extension/name,checksum=True);out.close()
    RESULT['mock_extension']='Native GRB photons and in-window GTIs/FT2 preserved through 86400 s. Later GTIs and FT2 copied from SN global archive solely to demonstrate FINAL maturity; no added GRB photons or native FINAL coverage claim.'
    write_json(extension/'DISCLOSURE.json',{'description':RESULT['mock_extension']})
    stamp=code_stamp(ROOT);snapshot=DATA/'execution'/stamp['dep_set_sha'];snapshot.mkdir(parents=True)
    for name,sha in stamp['source_files'].items():
        dest=snapshot/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest)
        assert file_record(dest)['sha256']==sha
    write_json(snapshot/'identity.json',stamp);RESULT['execution']=stamp
    state=initialize(DATA)
    with file_lock(ROOT/'RubinLAT_data/state/fermitools.lock'):
        print('LIVE FERMITOOLS LOCK ACQUIRED',flush=True)
        grbtarget=core.event('GRB261010A_C3',T0,248.748,26.582,'gcn')
        runner,fetch,items=replay(state,grbtarget,extension,80000)
        corrected_delivery(state,grbtarget,extension,runner,fetch,items)
        sntarget=core.event('SN_field_C3',813000000.,186.609,8.394,'source')
        snrunner,snfetch,snitems=replay(state,sntarget,sn,300000)
        gap_stall(sn)
        disk_demo(state,runner)
        RESULT['no_exposure_FINAL']=[dict(event=i['orcus_id'],t_k=i['t_k'],finality=i['finality'],state=i['state'])
            for i in state.items() if i['outcome']=='no_exposure']
        RESULT['pages']={oid:products.render(DATA,state,oid) for oid in ('GRB261010A_C3','SN_field_C3')}
        before=tree_outside();retained=retain_acquisitions(DATA,state);runs=cleanup_runs(DATA,state);after=tree_outside()
        RESULT['retention']=dict(before=before,after=after,unchanged_outside=before==after,
            manifests=[str(p) for p in (DATA/'r5_data').rglob('retention_manifest.json')],
            run_manifests=[str(p) for p in (DATA/'r5_runs').rglob('run_manifest.json')])
        assert before==after
    RESULT['status']='complete';save()


if __name__=='__main__':
    try:main()
    except BaseException as exc:
        RESULT['error']=repr(exc);save();traceback.print_exc();raise
