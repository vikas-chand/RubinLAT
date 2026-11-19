"""Round-3 regression proofs. FITS assertions use the real public GRB archive."""
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace
import copy
import json
import os
import shutil
import sqlite3
import sys
import subprocess
import pytest
import numpy as np
from astropy.io import fits
from engine.tests.test_r5 import target,state_target,MockStages,NoAgent,MockOrcus,prepared,bundle,T0,FIX
from engine.tests.test_r5_round2 import REAL,GRB_T0,real_window
from engine.tests.phase3_archive import MockFSSC,select_hdu
from engine import r5_products as products
from engine.r5_data import Acquisitions,FSSC,visibility,window_digest,RateLimited,QueryPending
from engine.r5_safety import retain_acquisitions,cleanup_runs,confined,execute_manifest,relative_receipt,disk_status
from engine.r5_state import readonly
from engine.r5_runner import R5Runner
from engine.r5_daemon import initialize,policy_config,preview,refresh_code,daemon,schedule,CONFIG_EXIT
from engine.r5_policy import anchor_for,checkpoint_plan,wall_from_met,recipe
from engine.pipeline_common import ConfigError,write_json
from engine.product_store import file_record


def make_runner(tmp_path,toy_repo,state,b):
    return R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),
        clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'fermi.lock')


def final_bundle(tmp_path,*,zero=None):
    b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',zero=zero))
    b['evidence'].update(ft2_refetched_met=T0+400000,full_window_refetch=True,provisional_query_url='old')
    return b


def published(state,item,role='cum',product='SUMMARY',files=()):
    return products.publish(state.data,{'orcus_id':item['orcus_id'],'name':'fixture'},item['plan'],role,product,
        dict(outcome='ok',TS_g2=1,livetime=1,fit_qc={'status':'PASS'}),evidence={},inputs=[],
        science_digest='old',stamp={'dep_set_sha':'old'},finality='FINAL',files=files)


def retention_case(tmp_path):
    state=state_target(tmp_path);item=state.items()[0];root=state.data/'r5_data/event';refs=[]
    for n in ('1','2'):
        dest=root/('acq_'+n);dest.mkdir(parents=True)
        f=dest/'ph.fits';f.write_bytes(b'raw');g=dest/'ft2.fits';g.write_bytes(b'sc')
        r=dict(orcus_id=item['orcus_id'],query={},query_url='mock',ph_files=[str(f)],sc_files=[str(g)])
        write_json(dest/'receipt.json',relative_receipt(state.data,r));refs.append(str((dest/'receipt.json').relative_to(state.data)))
    for role,product in [('bin','SUMMARY'),('cum','SUMMARY'),('cum','IMAGE')]: published(state,item,role,product)
    state.update(item['id'],'done',finality='FINAL',result={'acquisitions':[refs[0]]})
    return state,state.get(item['id']),root/'acq_1',refs


@pytest.mark.parametrize('mode',['outside','symlink','open','held_event','missing_summary','bad_bin','bad_deep'])
def test_X1_retention_requires_ownership_closed_users_and_complete_products(tmp_path,mode):
    state,item,dest,refs=retention_case(tmp_path)
    outside=state.data/'legacy.fits';outside.write_bytes(b'legacy')
    if mode in ('outside','symlink'):
        r=json.loads((dest/'receipt.json').read_text())
        if mode=='symlink': (dest/'link.fits').symlink_to(outside);r['ph_files']=[str(dest/'link.fits')]
        else: r['ph_files']=[str(outside)]
        write_json(dest/'receipt.json',r)
    elif mode=='open': state.update(item['id'],'waiting_data',rerun_pending=1)
    elif mode=='held_event':
        with state.connect() as db: db.execute("UPDATE r5_events SET status='held_config'")
    elif mode=='missing_summary': (products.event_root(state.data,item['orcus_id'])/'1000_bin/SUMMARY/current.json').unlink()
    else:
        f=tmp_path/'artifact';f.write_bytes(b'good')
        r=published(state,item,'bin' if mode=='bad_bin' else 'cum','SUMMARY' if mode=='bad_bin' else 'POSITION',[file_record(f)])
        Path(r['files'][0]['path']).write_bytes(b'corrupt')
    assert retain_acquisitions(state.data,state)==[]
    assert (dest/'ph.fits').exists() and outside.read_bytes()==b'legacy'


def test_X9_manifest_restart_finishes_adapter_after_raw_unlink(tmp_path):
    state,item,dest,refs=retention_case(tmp_path)
    adapter=dest/'adapter';adapter.mkdir();extra=adapter/'joined_ft2.fits';extra.write_bytes(b'joined')
    files=[dict(file_record(p),path=str(p.relative_to(state.data))) for p in (dest/'ph.fits',dest/'ft2.fits',extra)]
    write_json(dest/'retention_manifest.json',dict(status='pending',files=files))
    (dest/'ph.fits').unlink();(dest/'ft2.fits').unlink()
    assert len(retain_acquisitions(state.data,state))==1 and not extra.exists()
    assert json.loads((dest/'retention_manifest.json').read_text())['status']=='completed'


def test_W_acquisition_3_receipts_relocate_and_legacy_outside_paths_refetch(tmp_path):
    state,item,dest,refs=retention_case(tmp_path)
    from engine.r5_safety import resolve_receipt
    moved=tmp_path/'moved';shutil.copytree(state.data,moved)
    p=moved/refs[0];r=resolve_receipt(moved,p,json.loads(p.read_text()))
    assert all(Path(f).is_relative_to(moved) for f in r['ph_files']+r['sc_files'])
    r['ph_files']=[str(dest/'ph.fits')]
    with pytest.raises(ValueError): resolve_receipt(moved,p,r)


@pytest.mark.parametrize('outcome',[None,'not_applicable','no_exposure'])
def test_W_acquisition_7_orphans_and_closed_empty_users_reclaimed(tmp_path,outcome):
    state,item,dest,refs=retention_case(tmp_path)
    if outcome is None: state.update(item['id'],result=None)
    else: state.update(item['id'],outcome=outcome)
    assert retain_acquisitions(state.data,state)
    assert not (dest/'ph.fits').exists()


def test_W_acquisition_8_retention_indexes_users_once(tmp_path,monkeypatch):
    state,item,dest,refs=retention_case(tmp_path);original=state.items;calls=[]
    monkeypatch.setattr(state,'items',lambda *a,**k:(calls.append(k) or original(*a,**k)))
    retain_acquisitions(state.data,state)
    assert len(calls)==1


def test_W_acquisition_4_run_cleanup_preserves_diagnostics_and_manifest(tmp_path,monkeypatch):
    state,item,_,_=retention_case(tmp_path)
    run=state.data/'r5_runs'/str(item['id'])/'attempt'/'cum';run.mkdir(parents=True)
    for name in ('srcmaps.fits','ft2.fits','gtmktime.fits','model.xml','prep_meta.json','figure.png','log.txt'): (run/name).write_bytes(name.encode())
    before={p.name:file_record(p) for p in run.iterdir()}
    assert cleanup_runs(state.data,state)
    assert not (run/'srcmaps.fits').exists() and (run/'model.xml').exists()
    manifest=json.loads((run/'run_manifest.json').read_text());assert manifest['status']=='completed'
    assert {Path(f['path']).name:f['sha256'] for f in manifest['files']}=={n:before[n]['sha256'] for n in ('srcmaps.fits','ft2.fits','gtmktime.fits')}
    other=run.parent/'interrupted';other.mkdir();(other/'srcmaps.fits').write_bytes(b'keep')
    monkeypatch.setenv('RUBINLAT_R5_KEEP_RUN_INTERMEDIATES','1');assert cleanup_runs(state.data,state)==[]
    assert (other/'srcmaps.fits').exists()


def test_W_state_7_cleanup_failure_cannot_reclassify_checkpoint(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);r=make_runner(tmp_path,toy_repo,state,final_bundle(tmp_path/'fits'))
    monkeypatch.setattr('engine.r5_data.retain_acquisitions',lambda *a,**k:(_ for _ in ()).throw(OSError('ENOSPC')))
    r.one(state.items()[0]);item=state.items()[0]
    assert (item['state'],item['finality'])==('done','FINAL') and state.incidents()==[]


def test_B2_disk_guard_claims_nothing_then_resumes(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);r=make_runner(tmp_path,toy_repo,state,None)
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB','1e9');out=r.run(1)
    assert out['disk_low'] and out['claimed']==0 and all(x['attempts']==0 for x in state.items())
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB','0');assert r.run(1)['claimed']==1


def test_W_acquisition_0_provisional_stop_advances_across_gap(tmp_path):
    t=target();t.meta['t0_met']=GRB_T0;a=anchor_for(t,'s')
    row=dict(orcus_id='g',plan=checkpoint_plan(a,1000,0,1),t_k=1000,phase='PROVISIONAL')
    fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:GRB_T0+100000)
    acq=Acquisitions(tmp_path,fetch);acq.obtain(row,a,GRB_T0+100000,GRB_T0+100000)
    assert fetch.calls[0]['query']['met_stop']==GRB_T0+100000-43200


def test_W_runner_6_ft2_gap_is_requeried(tmp_path,toy_repo,monkeypatch):
    t=target();t.ra=248.748;t.dec=26.582;t.meta['t0_met']=GRB_T0
    state=state_target(tmp_path,t);item=state.items()[0];clock=GRB_T0+100000
    fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:clock)
    acq=Acquisitions(state.data,fetch);a=state.anchor(item['orcus_id']);b=acq.obtain(item,a,clock,clock)
    from engine.r5_data import reject_gap
    reject_gap(state.data,b);second=acq.obtain(item,a,clock,clock)
    assert len(fetch.calls)==2 and b['acquisition']!=second['acquisition']


def test_X8_visibility_uses_recipe_parameters(tmp_path):
    with fits.open(REAL/'ft2.fits') as h:r=h['SC_DATA'].data;row=r[10]
    w=real_window(float(row['START']),float(row['STOP']))
    ra,dec=float(row['RA_SCZ']),float(row['DEC_SCZ'])
    w['recipe']['settings']['zmax_deg']=-100
    assert visibility(REAL/'ft2.fits',w,ra,dec)['status']=='no_exposure'
    w['recipe']['settings']['roicut']='no'
    assert visibility(REAL/'ft2.fits',w,ra,dec)['status']=='ok'


def test_W_acquisition_2_visibility_intersects_FT1_GTIs(tmp_path):
    ph=tmp_path/'ph.fits'
    with fits.open(REAL/'ph_0000.fits') as h:
        h['GTI']=select_hdu(h['GTI'],np.zeros(len(h['GTI'].data),dtype=bool));h.writeto(ph)
    w=real_window(GRB_T0,GRB_T0+1000)
    assert visibility(REAL/'ft2.fits',w,248.748,26.582,[ph])['livetime']==0


def test_W_daemon_0_nonblocking_rate_limit_has_no_attempt_or_backoff(tmp_path,toy_repo):
    from engine.fssc_rate import reserve
    q=tmp_path/'quota.json';write_json(q,{'submits':list(range(0,1800,30))})
    assert reserve(q,clock=lambda:1800,blocking=False)==3600
    state=state_target(tmp_path);r=make_runner(tmp_path,toy_repo,state,None)
    r.stages.fetch=lambda *a:(_ for _ in ()).throw(RateLimited(r.clock()+123))
    r.run(1);row=state.items()[0]
    assert row['outcome']=='rate_limited' and row['attempts']==row['data_waits']==0
    assert row['retry_at']==r.clock()+123


def test_W_daemon_9_hostwide_quota_ignores_data_root(tmp_path,monkeypatch):
    from engine.fssc_rate import reserve
    q=tmp_path/'host.json';monkeypatch.setenv('RUBINLAT_FSSC_RATE_STATE',str(q))
    reserve(clock=lambda:100,blocking=False)
    monkeypatch.setenv('RUBINLAT_DATA',str(tmp_path/'other'))
    assert reserve(clock=lambda:101,blocking=False)==130


def test_X6_pending_query_resumes_without_resubmit_and_honours_budget(tmp_path):
    f=FSSC();mono=[0.];submitted=[];f.monotonic=lambda:mono[0];f.deadline=5
    f.submit=lambda q:(submitted.append(q) or 'https://fermi.gsfc.nasa.gov/mock')
    f.get=lambda url:SimpleNamespace(text='pending')
    f.sleep=lambda seconds:mono.__setitem__(0,mono[0]+seconds)
    beats=[];f.heartbeat=lambda:beats.append(mono[0])
    with pytest.raises(QueryPending) as e: f.acquire({},tmp_path/'acq')
    assert mono[0]<=5 and len(submitted)==1 and len(beats)>1
    f.deadline=10
    with pytest.raises(QueryPending): f.acquire({},tmp_path/'acq',pending=e.value.pending)
    assert len(submitted)==1 and mono[0]<=10
    f.deadline=100;f.stop=lambda:True
    with pytest.raises(QueryPending): f.acquire({},tmp_path/'acq',pending=e.value.pending)
    assert mono[0]==10


def test_W_daemon_1_slow_poll_leaves_a_claim_budget(tmp_path,monkeypatch):
    state=state_target(tmp_path);mono=[0.];calls=[]
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    monkeypatch.setattr('engine.r5_daemon.poll_registry',lambda *a,**k:(mono.__setitem__(0,700) or {'last_error':None}))
    class Runner:
        def run(self,**k):calls.append(1);return {'claimed':1,'processed':1}
    daemon(state.data,once=True,max_per_cycle=1,client=MockOrcus(),runner_factory=lambda *a:Runner(),monotonic=lambda:mono[0])
    assert calls==[1]


@pytest.mark.parametrize('bad',[{'typo':'hold'},{'no_bracket':'10d floor'},[], 'bad-json'])
def test_W_daemon_2_policy_validation_before_write(tmp_path,monkeypatch,bad):
    monkeypatch.setenv('RUBINLAT_R5_POLICIES',bad if isinstance(bad,str) else json.dumps(bad))
    with pytest.raises(ConfigError):policy_config(tmp_path)
    assert not (tmp_path/'state/r5_policies.json').exists()
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    assert daemon(tmp_path,once=True,client=MockOrcus())==CONFIG_EXIT


def test_W_daemon_10_policy_precedence_merges_saved_env_and_explicit(tmp_path,monkeypatch):
    policy_config(tmp_path,{'unmapped stream':'10 d floor'})
    monkeypatch.setenv('RUBINLAT_R5_POLICIES','{"no_bracket":"10 d floor"}')
    out=policy_config(tmp_path,{'no_bracket':'365 d generic ladder'})
    assert out['unmapped stream']=='10 d floor' and out['no_bracket']=='365 d generic ladder'
    assert json.loads((tmp_path/'state/r5_policies.json').read_text())=={
        'unmapped stream':'10 d floor','no_bracket':'365 d generic ladder'}


def test_W_daemon_8_preview_merges_env_without_write(tmp_path,monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_POLICIES','{"no_bracket":"10 d floor"}')
    assert policy_config(tmp_path,persist=False)['no_bracket']=='10 d floor'
    assert preview(tmp_path)['dry_run'] and list(tmp_path.iterdir())==[]


def test_X2_restart_closure_and_science_identity(tmp_path,toy_repo):
    from engine.r5_identity import RESTART_SET,import_closure,code_stamp,same_execution
    root=Path(__file__).parents[2]
    assert set(RESTART_SET)==set(import_closure(root))
    assert {'engine/product_store.py','engine/ledger.py','engine/pipeline_stages.py','engine/pipeline_common.py','engine/fssc_rate.py'}<=set(RESTART_SET)
    original=code_stamp(toy_repo);(toy_repo/'engine/product_store.py').write_text('NUMBER=1')
    updated=code_stamp(toy_repo);assert original['dep_set_sha']!=updated['dep_set_sha']
    (toy_repo/'engine/r5_render.py').write_text('LABEL=1')
    rendered=code_stamp(toy_repo);assert updated['dep_set_sha']==rendered['dep_set_sha']
    assert not same_execution(updated,rendered)


def test_W_daemon_3_execution_imports_eagerly(tmp_path,toy_repo):
    from engine.r5_identity import load_execution,RESTART_SET
    load_execution(toy_repo)
    assert all(p[:-3].replace('/','.') in sys.modules for p in RESTART_SET)


def test_X3_code_rerun_replans_current_settings(tmp_path,monkeypatch):
    state=state_target(tmp_path);row=state.items()[0];published(state,row,'bin')
    from engine import r5_policy
    old=r5_policy.recipe
    def changed(d):
        r=old(d);r['settings']['zmax_deg']=90;return r
    monkeypatch.setattr(r5_policy,'recipe',changed)
    refresh_code(state,now=0,stamp={'dep_set_sha':'new'})
    new=state.get(row['id']);assert new['plan']['windows']['bin']['recipe']['settings']['zmax_deg']==90
    with state.connect() as db: assert db.execute('SELECT count(*) FROM r5_plan_revisions WHERE item_id=?',(row['id'],)).fetchone()[0]==2


def test_W_daemon_5_code_change_keeps_final_wait_due(tmp_path):
    state=state_target(tmp_path);row=state.items()[0];published(state,row,'bin')
    due=wall_from_met(T0+1000+259200+43200)
    state.update(row['id'],phase='FINAL',retry_at=due,finality='PROVISIONAL')
    refresh_code(state,now=due-10000,stamp={'dep_set_sha':'new'})
    row=state.get(row['id']);assert row['retry_at']==due and row['data_waits']==0


def test_W_daemon_6_hold_release_reends_completed_event(tmp_path):
    state=state_target(tmp_path)
    with state.connect() as db: db.execute("UPDATE r5_items SET state='done',finality='FINAL'")
    state.end_if_complete('gcn:test');t=target();t.meta['t0_status']='pending'
    state.reconcile(state.snapshot(t,{},T0+3e6));t.meta['t0_status']='resolved'
    state.reconcile(state.snapshot(t,{},T0+4e6))
    with state.connect() as db: assert db.execute('SELECT status FROM r5_events').fetchone()[0]=='ENDED'


def test_W_daemon_7_window_reset_clears_rerun_and_wait_count(tmp_path):
    state=state_target(tmp_path);row=state.items()[0]
    state.update(row['id'],rerun_pending=1,data_waits=7)
    t=target();t.ra+=1;state.reconcile(state.snapshot(t,{},T0+3e6));row=state.get(row['id'])
    assert row['rerun_pending']==row['data_waits']==0


@pytest.mark.parametrize('wal',[False,True])
def test_X7_readonly_creates_no_sidecars(tmp_path,wal):
    data=tmp_path/'data';(data/'state').mkdir(parents=True);p=data/'state/ledger.sqlite3'
    db=sqlite3.connect(p);db.execute('PRAGMA journal_mode=WAL');db.execute('CREATE TABLE sample(n)');db.commit()
    if wal: db.execute('INSERT INTO sample VALUES (42)');db.commit()
    else: db.close()
    before={x.name:x.read_bytes() for x in p.parent.iterdir()}
    ro=readonly(data);assert ro.execute('SELECT count(*) FROM sample').fetchone()[0]==int(wal);ro.close()
    assert before=={x.name:x.read_bytes() for x in p.parent.iterdir()}
    if wal:db.close()


def test_W_state_2_photometry_once_and_snapshots_pruned(tmp_path):
    state=initialize(tmp_path/'data');t=target('opt','source','SN II')
    t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='g'),dict(mjd=t.t0_mjd-.001,mag=None,limiting_mag=20,filter='g')]
    first=state.snapshot(t,{'photometry':t.meta['photometry']},T0);state.reconcile(first)
    for n in range(5):
        t.meta['photometry'].append(dict(mjd=t.t0_mjd+n+1,mag=19,filter='g'))
        state.snapshot(t,{'photometry':t.meta['photometry']},T0+n+1)
    with state.connect() as db:
        rows=db.execute('SELECT payload,raw FROM r5_snapshots').fetchall();assert len(rows)==2
        assert all('photometry' not in json.loads(r[0])['meta'] for r in rows)
        assert all('photometry' not in json.loads(r[0])['meta'] for r in db.execute('SELECT payload FROM r5_items'))
    assert anchor_for(state.snapshots()[0]['payload'],'s')['delta_s']==pytest.approx(86.4)


def test_W_state_4_pointer_reconcile_filters_items_in_SQL(tmp_path,monkeypatch):
    state=state_target(tmp_path);old=state.items;calls=[]
    monkeypatch.setattr(state,'items',lambda *a,**k:(calls.append(k) or old(*a,**k)))
    products.reconcile_pointers(state.data,state,'gcn:test')
    assert calls==[{'orcus_id':'gcn:test'}]


def test_W_state_1_reconcile_rerenders_horizon(tmp_path,monkeypatch):
    state=state_target(tmp_path);products.render(state.data,state,'gcn:test',plot=False);calls=[]
    monkeypatch.setattr(products,'render',lambda *a,**k:calls.append(a[2]))
    t=target();t.ra+=1;state.reconcile(state.snapshot(t,{},T0+3e6));assert calls==['gcn:test']


def test_W_runner_0_no_exposure_is_rechecked_at_FINAL(tmp_path,toy_repo,monkeypatch):
    t=target();t.ra=248.748;t.dec=26.582;t.meta['t0_met']=GRB_T0
    state=state_target(tmp_path,t);item=state.items()[0]
    fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:GRB_T0+100000)
    raw=fetch.acquire({'met_start':GRB_T0-1000,'met_stop':GRB_T0+80000},tmp_path/'raw')
    from engine.r5_data import acquisition_bundle
    b=acquisition_bundle(raw,tmp_path/'ad');b['evidence']=dict(ft1_horizon=GRB_T0+80000,ft2_horizon=GRB_T0+80000,snapshot_met=GRB_T0+1e6,query_url='provisional',query=raw['query'],submit_met=GRB_T0+100000)
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['DATA_QUAL'][:]=0
    r=make_runner(tmp_path,toy_repo,state,b);r.clock=lambda:wall_from_met(GRB_T0+100000)
    r.one(item);row=state.get(item['id']);assert (row['state'],row['phase'],row['outcome'])==('waiting_data','FINAL','no_exposure')
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['DATA_QUAL'][:]=1
    b['evidence'].update(ft1_horizon=GRB_T0+400000,ft2_horizon=GRB_T0+400000,query_url='final',provisional_query_url='provisional',full_window_refetch=True,ft2_refetched_met=GRB_T0+400000)
    r.clock=lambda:wall_from_met(GRB_T0+500000);r.one(row);row=state.get(item['id'])
    assert (row['state'],row['finality'],row['outcome'])==('done','FINAL','ok')


def test_W_runner_2_P3_no_exposure_rerun_remains_admitted(tmp_path,toy_repo):
    state=state_target(tmp_path);row=state.items()[0];b=prepared(tmp_path/'b')
    with state.connect() as db:db.execute("UPDATE r5_events SET status='ENDED'")
    state.update(row['id'],'queued',rerun_pending=1,outcome='no_exposure',finality='PROVISIONAL')
    r=make_runner(tmp_path,toy_repo,state,b);r.one(state.get(row['id']));row=state.get(row['id'])
    assert row['rerun_pending']==1 and row['state']=='waiting_data'
    state.ready(row['retry_at']+1);assert state.claim()['id']==row['id']


def test_W_runner_3_empty_bin_at_decade_still_fits_cumulative(tmp_path,toy_repo):
    state=state_target(tmp_path);b=prepared(tmp_path/'b',bundle(tmp_path/'raw',zero=9));r=make_runner(tmp_path,toy_repo,state,b)
    row=next(i for i in state.items() if i['t_k']==10000)
    with state.connect() as db:db.execute('UPDATE r5_events SET coincidence_trigger_tk=5000')
    calls=[];r.stages.product=lambda product,*a,**k:(calls.append(product) or {},[])
    r.one(row);assert (10000,'cum') in r.stages.calls and (10000,'bin') not in r.stages.calls
    assert calls==['IMAGE','POSITION','SPECTRUM']


def test_W_runner_4_carried_cumulative_values_are_shown(tmp_path,toy_repo):
    state=state_target(tmp_path);b=prepared(tmp_path/'b',bundle(tmp_path/'raw',zero=1));r=make_runner(tmp_path,toy_repo,state,b)
    first,second=state.items()[:2];r.one(first);r.one(second)
    rows,k=products.history(state.data,state,first['orcus_id']);row=next(x for x in rows if x['current'] and x['t_k']==2000 and x['role']=='cum')
    assert row['outcome']=='carried' and row['carried_from']==1000 and row['TS_g2']==1 and row['UL95']==3e-8
    assert k==2


def test_W_state_0_coincidence_key_ignores_publication_metadata(tmp_path):
    p=tmp_path/'products/e/COINCIDENCES/COINCIDENCES.json';p.parent.mkdir(parents=True)
    r=dict(event={'orcus_id':'x'},content_sha256='old',numbers={'status':'complete','matches':[{'id':2,'window':[1,2]},{'id':1,'window':[3,4]}]})
    write_json(p,r);a=products.coincidence_info(tmp_path,'x')
    r['content_sha256']='new';r['numbers']['matches'].reverse();write_json(p,r)
    assert products.coincidence_info(tmp_path,'x')['fingerprint']==a['fingerprint']
    r['numbers']['status']='not_queried';write_json(p,r);assert products.coincidence_info(tmp_path,'x') is None


def test_X4_corrected_acquisition_queues_covered_done_windows(tmp_path,toy_repo):
    state=state_target(tmp_path);b=final_bundle(tmp_path/'b');r=make_runner(tmp_path,toy_repo,state,b)
    first,second=state.items()[:2];r.one(first)
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['DATA_QUAL'][0]=0
    r.one(second);old=state.get(first['id'])
    assert old['rerun_pending']==1 and old['result']['rerun_reason']=='delivery_changed' and old['phase']=='FINAL'


def test_X5_retire_products_between_vanished_and_surviving_trigger(tmp_path,toy_repo):
    state=state_target(tmp_path);b=prepared(tmp_path/'b',bundle(tmp_path/'raw',stop=T0+400000));r=make_runner(tmp_path,toy_repo,state,b)
    items={i['t_k']:i for i in state.items()}
    # A later surviving numerical trigger.
    p=published(state,items[200000]);p['numbers']['TS_g2']=12
    write_json(Path(p['record_path']).parent.parent/'current.json',p)
    published(state,items[100000],product='POSITION')
    published(state,items[100000],product='SPECTRUM')
    r.one(items[20000])
    # The decade map survives the vanished trigger under the P3 PI ruling.
    assert products.current(state.data,'gcn:test',100000,'cum','POSITION') is not None
    assert products.current(state.data,'gcn:test',100000,'cum','SPECTRUM') is None


def test_W_orcus_autofix_4_supported_family_ignores_unknown_labels():
    from engine.r5_policy import class_row
    t=asdict(target('s','source','GRB'));t['meta']['tags']=['afterglow'];assert class_row(t)['family']=='F3'
    t['meta']['tags']=[];t['classification']='SN II; SN; mystery';assert class_row(t)['family']=='F6'
    t['classification']='SN II; SN IIn';assert class_row(t)['hold']=='classification_conflict'


def test_W_orcus_autofix_2_inherited_methods_indirect_access_live_defaults_held():
    from engine.r5_autofix import protected_edit
    root=Path(__file__).parents[1];ledger=(root/'ledger.py').read_text();cli=(root/'rubinlat_orcus.py').read_text()
    assert protected_edit('engine/ledger.py',ledger,ledger.replace('def decode(row):','def decode(row, extra=None):'))
    assert protected_edit('engine/rubinlat_orcus.py',cli,cli.replace("'--live',action='store_true'","'--live',action='store_true',default=True"))
    assert protected_edit('engine/rubinlat_orcus.py',cli,cli+"\ngetattr(sys,'modules')['engine.r'+'5_policy'].ladder=lambda x:[]\n")


def test_W_orcus_autofix_3_legacy_dispatch_remains_fixable():
    from engine.r5_autofix import protected_edit
    cli=(Path(__file__).parents[1]/'rubinlat_orcus.py').read_text()
    assert not protected_edit('engine/rubinlat_orcus.py',cli,cli.replace('supervisor.run(args.maximum, args.dry_run)','supervisor.run(args.maximum, dry_run=args.dry_run)'))
    assert protected_edit('engine/rubinlat_orcus.py',cli,cli.replace('legacy_gcn_poll(ledger,client,events)','legacy_gcn_poll(ledger,client,[])'))


def test_W_orcus_autofix_5_user_t0_precision_and_date_rejection():
    from engine.r5_time import user_time
    with pytest.raises(ConfigError,match='Date-only'):user_time('2026-10-10')
    assert user_time('2026-10-10T12:00')[1]==60
    assert user_time('2026-10-10T12:00:00.01')[1]==.005


def test_credentials_before_schema(tmp_path,monkeypatch):
    monkeypatch.setattr('engine.r5_daemon.OrcusClient',lambda **k:(_ for _ in ()).throw(ConfigError('missing credentials')))
    with pytest.raises(ConfigError):schedule(tmp_path,live=True)
    assert list(tmp_path.iterdir())==[]


# Each alias names a review item whose independently stated requirement is the
# same invariant; pytest collects and executes every named regression.
test_W_acquisition_1_gap_not_reused=test_W_runner_6_ft2_gap_is_requeried
test_W_state_8_orphans=test_W_acquisition_7_orphans_and_closed_empty_users_reclaimed
test_W_state_5_final_empty=test_W_runner_0_no_exposure_is_rechecked_at_FINAL
test_W_state_6_carried=test_W_runner_4_carried_cumulative_values_are_shown
test_W_state_3_hold_release=test_W_daemon_6_hold_release_reends_completed_event
test_W_state_9_t0=test_W_orcus_autofix_5_user_t0_precision_and_date_rejection
test_W_runner_1_coincidence=test_W_state_0_coincidence_key_ignores_publication_metadata
test_W_daemon_4_restart_set=test_X2_restart_closure_and_science_identity
test_W_orcus_autofix_1_policies=test_W_daemon_10_policy_precedence_merges_saved_env_and_explicit


def test_W_orcus_autofix_0_legacy_pending_hold_releases_only_zero_attempt_hook_row(tmp_path,monkeypatch):
    from engine.r5_daemon import legacy_gcn_poll
    from engine.ledger import Ledger
    raw=json.loads(next(FIX.glob('gcn_event_SWIFT*.json')).read_text());full=raw.get('data',raw)
    listed=copy.deepcopy(full)
    for n in listed['gcn_notices']: n.pop('content',None)
    class Client:
        fail=True
        def _get(self,*a,**k):
            if self.fail: raise OSError('timeout')
            return full
    ledger=Ledger(tmp_path/'data');client=Client()
    legacy_gcn_poll(ledger,client,[listed]);row=ledger.items()[0]
    assert row['config_message']=='trigger detail pending' and row['state']=='held_config'
    client.fail=False;legacy_gcn_poll(ledger,client,[listed]);row=ledger.items()[0]
    assert row['state']=='new' and row['payload']['meta']['t0_met']==pytest.approx(813945910.47,.01)
    ledger.update(row['id'],'held_config',config_message='trigger detail pending',attempts=1)
    before=ledger.get(row['id']);legacy_gcn_poll(ledger,client,[listed]);assert ledger.get(row['id'])==before


def test_W_acquisition_5_legacy_script_mode_submit(tmp_path,monkeypatch):
    engine=Path(__file__).resolve().parents[1];quota=tmp_path/'script_quota.json'
    script="""
import json,os
from astroquery.fermi import FermiLATClass
FermiLATClass.query_object_async=lambda *a,**kw:'https://fermi.gsfc.nasa.gov/mock'
import fetch
assert fetch.submit(10,20,15,0,1000)=='https://fermi.gsfc.nasa.gov/mock'
assert len(json.load(open(os.environ['RUBINLAT_FSSC_RATE_STATE']))['submits'])==1
"""
    env=dict(os.environ,PYTHONPATH=str(engine),RUBINLAT_FSSC_RATE_STATE=str(quota),PYTHONDONTWRITEBYTECODE='1')
    result=subprocess.run([sys.executable,'-B','-c',script],cwd=engine,env=env,capture_output=True,text=True)
    assert result.returncode==0,result.stderr


def test_W_acquisition_0_real_7427_second_SN_gap_advances(tmp_path):
    start=797491944.09;end=start+500;t=target();t.meta['t0_met']=end-1000
    a=anchor_for(t,'s');item=dict(orcus_id='gap',t_k=1000,phase='PROVISIONAL',plan=checkpoint_plan(a,1000,0,1))
    clock=[end+43200]
    fetch=MockFSSC(REAL/'SN_gap_ph_0000.fits',REAL/'SN_gap_ft2.fits',lambda:clock[0]);acq=Acquisitions(tmp_path,fetch)
    first=acq.obtain(item,a,clock[0],clock[0]);clock[0]=start+7427+43200+1000
    second=acq.obtain(item,a,clock[0],clock[0])
    assert min(first['ft1_horizon'],first['ft2_horizon'])<end
    assert min(second['ft1_horizon'],second['ft2_horizon'])>=end
    assert len(fetch.calls)==2 and fetch.calls[1]['query']['met_stop']>fetch.calls[0]['query']['met_stop']


def test_W_runner_0_unchanged_no_exposure_reaches_FINAL(tmp_path,toy_repo):
    state=state_target(tmp_path);r=make_runner(tmp_path,toy_repo,state,final_bundle(tmp_path/'b',zero=0))
    r.one(state.items()[0]);row=state.items()[0]
    assert (row['state'],row['finality'],row['outcome'])==('done','FINAL','no_exposure')
    record=products.current(state.data,row['orcus_id'],row['t_k'],'bin')
    assert record['finality']=='FINAL' and record['numbers']['ul95_profile'] is None


def test_W_orcus_autofix_2_reflective_access_and_base_constructor_held():
    from engine.r5_autofix import protected_edit
    root=Path(__file__).parents[1];cli=(root/'rubinlat_orcus.py').read_text();ledger=(root/'ledger.py').read_text()
    assert protected_edit('engine/rubinlat_orcus.py',cli,cli+"\nsys.__getattribute__('modules')['engine.r'+'5_policy'].ladder=lambda _:[]\n")
    assert protected_edit('engine/ledger.py',ledger,ledger.replace("self.path = self.data / 'state' / 'ledger.sqlite3'","self.path = self.data / 'state' / 'other.sqlite3'"))


def test_X6_deadline_http_timeout_preserves_query_URL(tmp_path):
    import requests
    mono=[0.];f=FSSC();f.monotonic=lambda:mono[0];f.deadline=5
    submitted=[];f.submit=lambda q:(submitted.append(1) or 'https://fermi.gsfc.nasa.gov/mock/result')
    class Session:
        def request(self,*a,**k):mono[0]=5;raise requests.ReadTimeout('deadline')
    f.session=Session()
    with pytest.raises(QueryPending) as exc:f.acquire({},tmp_path/'acq')
    assert exc.value.pending['query_url'].endswith('/result') and len(submitted)==1


def test_X6_poll_transport_failure_keeps_pending_item_URL(tmp_path,toy_repo):
    from engine.pipeline_common import InfraError
    state=state_target(tmp_path);r=make_runner(tmp_path,toy_repo,state,None)
    error=InfraError('temporary poll failure');error.pending={'query_url':'https://fermi.gsfc.nasa.gov/mock/result'}
    r.stages.fetch=lambda *a:(_ for _ in ()).throw(error)
    r.run(1);row=state.items()[0]
    assert row['state']=='failed_infra' and row['result']['pending_query']==error.pending and row['attempts']==1


@pytest.mark.parametrize('mode',['nonfinal_retired','stale_corrupt_product'])
def test_X1_every_user_final_and_every_selector_verified(tmp_path,mode):
    state,item,dest,refs=retention_case(tmp_path)
    if mode=='nonfinal_retired': state.update(item['id'],outcome='not_applicable',finality='PROVISIONAL')
    else:
        artifact=tmp_path/'deep.png';artifact.write_bytes(b'figure')
        old=dict(item,plan=dict(item['plan'],fingerprint='superseded-plan'))
        record=published(state,old,'bin','POSITION',[file_record(artifact)])
        Path(record['files'][0]['path']).unlink()
    assert retain_acquisitions(state.data,state)==[] and (dest/'ph.fits').exists()


def test_W_state_7_cleanup_log_failure_stays_isolated(tmp_path,monkeypatch,capsys):
    from engine.r5_safety import log
    monkeypatch.setattr('engine.r5_safety.append_jsonl',lambda *a:(_ for _ in ()).throw(OSError('disk full')))
    log(tmp_path,'retention_error',error='disk full')
    assert 'retention_error' in capsys.readouterr().err


def test_W_acquisition_3_pending_destination_relocates_or_refetches(tmp_path):
    t=target();t.meta['t0_met']=GRB_T0;a=anchor_for(t,'s')
    row=dict(orcus_id='g',plan=checkpoint_plan(a,1000,0,1),t_k=1000,phase='PROVISIONAL')
    root=tmp_path/'data';outside=tmp_path/'outside';outside.mkdir()
    row['result']={'pending_query':{'dest':str(outside),'query':{},'query_url':'old','submit_met':0}}
    fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:GRB_T0+100000)
    acquired=Acquisitions(root,fetch).obtain(row,a,GRB_T0+100000,GRB_T0+100000)
    assert len(fetch.calls)==1 and list(outside.iterdir())==[]
    assert Path(acquired['ph_files'][0]).is_relative_to(root/'r5_data')


def test_W_acquisition_4_later_deep_product_reprepares_cleaned_run(tmp_path,toy_repo,monkeypatch):
    from engine.r5_runner import FollowupStages
    state=state_target(tmp_path);b=final_bundle(tmp_path/'b');r=make_runner(tmp_path,toy_repo,state,b)
    r.one(state.items()[0]);item=state.items()[0]
    summary=products.current(state.data,item['orcus_id'],item['t_k'],'cum')
    # An unchanged summary is reusable, but its deleted IMAGE requires preparation.
    (products.event_root(state.data,item['orcus_id'])/'1000_cum/IMAGE/current.json').unlink()
    calls=[]
    def prepare(run,name,plan,window,bundle,**kwargs):
        assert kwargs['lock_held'];calls.append((run,plan['fingerprint']))
        run.mkdir(parents=True);(run/'gtmktime.fits').write_bytes(b'prepared')
    monkeypatch.setattr('engine.r5_recipes.prepare',prepare)
    monkeypatch.setattr('engine.rubinlat_search.fermi_env',lambda **kw:None)
    class Stages(FollowupStages):
        def product(self,product,event,run,out,summary,**kwargs):
            assert (run/'gtmktime.fits').exists()
            return {'status':'ok'},[]
    r.stages=Stages(state.data);r.stages.fetch=lambda *a:b
    r.one(item)
    assert len(calls)==1 and calls[0][1]==item['plan']['fingerprint']
    assert products.current(state.data,item['orcus_id'],1000,'cum')['record_path']==summary['record_path']
    assert state.get(item['id'])['state']=='done'


@pytest.mark.parametrize('access',["(sys).modules", "sys._getframe().f_globals"])
def test_W_orcus_autofix_2_AST_indirect_module_access_held(access):
    from engine.r5_autofix import protected_edit
    before='import sys\nx=1\n'
    assert protected_edit('engine/rubinlat_orcus.py',before,before+access+"['engine.r'+'5_policy'].ladder=lambda _:[]\n")


def test_B2_disk_low_cannot_tick_agent(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);r=make_runner(tmp_path,toy_repo,state,None)
    r.autofix.tick=lambda:pytest.fail('agent tick while disk low')
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB','1e9')
    assert r.run(1)['claimed']==0


@pytest.mark.parametrize('line',['args.live = True', 'parser.set_defaults(live=True)', "parser.set_defaults(**{'l'+'ive':True})"])
def test_W_orcus_autofix_2_indirect_live_defaults_held(line):
    from engine.r5_autofix import protected_edit
    before='x=1\n'
    assert protected_edit('engine/rubinlat_orcus.py',before,before+line+'\n')



def test_X4_real_FT2_correction_invalidates_closed_checkpoint(tmp_path,toy_repo):
    t=target();t.meta['t0_met']=GRB_T0;t.ra=248.748;t.dec=26.582
    state=state_target(tmp_path,t);item=next(i for i in state.items() if i['t_k']==5000)
    anchor=state.anchor(item['orcus_id'])
    runner=make_runner(tmp_path,toy_repo,state,None)
    stamp=runner.startup_stamp
    b=dict(ph_files=[str(REAL/'ph_0000.fits')],sc_files=[str(REAL/'ft2.fits')],ft2=str(REAL/'ft2.fits'),files=[],
           evidence=dict(query={'met_start':GRB_T0-1000},submit_met=GRB_T0+400000,ft1_horizon=GRB_T0+86400,ft2_horizon=GRB_T0+86400))
    for role in ('bin','cum'):
        key=window_digest(b,item['plan']['windows'][role],anchor,stamp['dep_set_sha'])
        products.publish(state.data,{'orcus_id':item['orcus_id'],'name':'real'},item['plan'],role,'SUMMARY',
            {'outcome':'ok'},evidence=b['evidence'],inputs=[],science_digest=key,stamp=stamp,finality='FINAL')
    state.update(item['id'],'done',finality='FINAL',phase='FINAL')
    changed=tmp_path/'corrected_ft2.fits'
    with fits.open(REAL/'ft2.fits') as h:
        rows=h['SC_DATA'].data;selected=np.flatnonzero((rows['START']>GRB_T0+4000)&(rows['STOP']<GRB_T0+5000)&(rows['DATA_QUAL']>0))
        assert len(selected);rows['DATA_QUAL'][selected[0]]=0;h.writeto(changed)
    corrected=dict(b,sc_files=[str(changed)],ft2=str(changed))
    corrected['evidence']=dict(b['evidence'],submit_met=GRB_T0+500000)
    runner.propagate_delivery(next(i for i in state.items() if i['t_k']==6000),corrected)
    row=state.get(item['id'])
    assert row['state']=='waiting_data' and row['rerun_pending']==1 and row['result']['rerun_reason']=='delivery_changed'


@pytest.mark.parametrize('outcome',['merged','not_applicable'])
def test_W_acquisition_7_legacy_retired_disposition_migrates_FINAL(tmp_path,outcome):
    from engine.r5_state import install
    state,item,dest,refs=retention_case(tmp_path)
    state.update(item['id'],outcome=outcome,finality='WAITING_DATA')
    install(state)
    assert state.get(item['id'])['finality']=='FINAL'
    assert retain_acquisitions(state.data,state) and not (dest/'ph.fits').exists()
