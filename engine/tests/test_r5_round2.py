"""Round-2 regressions named by the verified finding identifiers in the report."""
from pathlib import Path
from dataclasses import asdict
import copy
import json
import shutil
import numpy as np
import pytest
from astropy.io import fits
from engine.tests.test_r5 import (target,state_target,bundle,prepared,MockStages,NoAgent,MockOrcus,T0,FIX)
from engine.tests.phase3_archive import MockFSSC,select_hdu
from engine.r5_data import (join_spacecraft,acquisition_bundle,visibility,window_digest,Acquisitions,retain_acquisitions)
from engine.r5_policy import anchor_for,checkpoint_plan,recipe,deep_due,class_row,wall_from_met
from engine.r5_daemon import initialize,poll_registry,legacy_gcn_poll,daemon,StopFlag,status
from engine.r5_runner import R5Runner
from engine.r5_identity import code_stamp
from engine import r5_products as products
from engine.product_store import sha256

REAL=FIX/'real'
GRB_T0=813352628.162212


def real_window(a,b):
    return dict(met_start=a,met_stop=b,recipe=recipe(b-a))


def test_C33_fits_fidelity_real_columns_and_values(tmp_path):
    dest=tmp_path/'joined.fits'
    join_spacecraft([REAL/'ft2.fits',REAL/'ft2.fits'],dest)
    with fits.open(REAL/'ft2.fits') as a,fits.open(dest) as b:
        assert str(a['SC_DATA'].columns)==str(b['SC_DATA'].columns)
        for c in a['SC_DATA'].columns:
            assert np.array_equal(a['SC_DATA'].data.field(c.name),b['SC_DATA'].data.field(c.name))
        assert not np.any(b['SC_DATA'].data['IN_SAA'])
    receipt=dict(ph_files=[str(REAL/'ph_0000.fits')],sc_files=[str(REAL/'ft2.fits')])
    before=sha256(REAL/'ph_0000.fits');out=acquisition_bundle(receipt,tmp_path/'adapter')
    assert sha256(out['ph_files'][0])==before
    with fits.open(out['ph_files'][0]) as h: assert h['EVENTS'].columns['EVENT_CLASS'].format=='32X'


def test_SAA_exposure_rule_real_spanning_inside_and_missing_rows(tmp_path):
    with fits.open(REAL/'ft2.fits') as h:
        r=h['SC_DATA'].data
        gaps=np.flatnonzero(r['START'][1:]-r['STOP'][:-1]>1000)
        # A field pointed at the row midpoint guarantees some visible livetime.
        i=int(gaps[0]);ra=float(r['RA_SCZ'][i]);dec=float(r['DEC_SCZ'][i])
        a=float(r['START'][i])-10;b=float(r['STOP'][i+1])+10
        w=real_window(a,b);w['recipe']=recipe(100001)
        v=visibility(REAL/'ft2.fits',w,ra,dec,[REAL/'ph_0000.fits'])
        theta=np.degrees(np.arccos(np.clip(np.sin(np.deg2rad(dec))*np.sin(np.deg2rad(r['DEC_SCZ']))+
              np.cos(np.deg2rad(dec))*np.cos(np.deg2rad(r['DEC_SCZ']))*np.cos(np.deg2rad(r['RA_SCZ']-ra)),-1,1)))
        overlap=np.maximum(0,np.minimum(r['STOP'],b)-np.maximum(r['START'],a))
        expected=np.sum(overlap*r['LIVETIME']/(r['STOP']-r['START'])*(r['DATA_QUAL']>0)*(r['LAT_CONFIG']==1)*(theta<65))
        assert v['status']=='ok' and v['livetime']==pytest.approx(expected,abs=1e-10)
        gap=real_window(float(r['STOP'][i])+1,float(r['START'][i+1])-1)
        assert visibility(REAL/'ft2.fits',gap,ra,dec,[REAL/'ph_0000.fits'])['status']=='no_exposure'
        bad=fits.HDUList([x.copy() for x in h]);mask=np.ones(len(r),bool);mask[i]=False
        bad['SC_DATA']=select_hdu(h['SC_DATA'],mask);bad.writeto(tmp_path/'bad.fits')
    assert visibility(tmp_path/'bad.fits',w,ra,dec,[REAL/'ph_0000.fits'])['status']=='ft2_gap'


def test_real_mock_gti_clipping_bit_and_logical_formats(tmp_path):
    clock=[GRB_T0+50000+43200]
    fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:clock[0])
    q=dict(met_start=GRB_T0,met_stop=GRB_T0+10000)
    r=fetch.acquire(q,tmp_path/'first')
    for original,new,ext in ((REAL/'ph_0000.fits',r['ph_files'][0],'EVENTS'),(REAL/'ft2.fits',r['sc_files'][0],'SC_DATA')):
        with fits.open(original) as a,fits.open(new) as b:
            assert str(a[ext].columns)==str(b[ext].columns)
    with fits.open(r['ph_files'][0]) as h:assert max(h['GTI'].data['STOP'])==q['met_stop']
    clock[0]=GRB_T0+4000+43200;r=fetch.acquire(q,tmp_path/'second')
    assert r['ft1_horizon']==GRB_T0+4000


@pytest.mark.parametrize('finding',['C16','C28','C34','R1'])
def test_FINAL_gap_advancing_horizon(finding,tmp_path):
    # Place the required maturity instant in a real SAA gap; the fit window is
    # earlier than this short fixture, which is sufficient to test the gate.
    with fits.open(REAL/'ft2.fits') as h:
        r=h['SC_DATA'].data;i=int(np.flatnonzero(r['START'][1:]-r['STOP'][:-1]>1000)[0])
        required=float(r['STOP'][i])+300;exit=float(r['START'][i+1])
    t=target();t.meta['t0_met']=required-259200-1000
    a=anchor_for(t,'s');p=checkpoint_plan(a,1000,0,1)
    item=dict(orcus_id='test',plan=p,t_k=1000,phase='FINAL',result={'provisional_query_url':'old'})
    clock=[exit+43200+300];fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:clock[0])
    out=Acquisitions(tmp_path,fetch).obtain(item,a,clock[0],clock[0])
    from engine.r5_maturity import maturity
    assert maturity(dict(out['evidence'],anchor_t0=a['t0_met']),required-259200)=='FINAL'
    assert fetch.calls[0]['query']['met_stop']>required


def test_C35_seam_and_overlay_removed():
    from engine import r5_data
    assert not hasattr(r5_data,'merge_acquisitions') and not hasattr(r5_data,'overlay_final')


@pytest.mark.parametrize('finding',['C37','R2'])
def test_window_PROC_VER_only_contributing_files(finding,tmp_path):
    a=bundle(tmp_path/'a',stop=T0+2000);b=bundle(tmp_path/'b',start=T0+3000,stop=T0+4000,version='2')
    ac=anchor_for(target(),'s');w=checkpoint_plan(ac,1000,0,1)['windows']['cum']
    before=window_digest(a,w,ac,'c')
    combined=dict(ph_files=a['ph_files']+b['ph_files'],sc_files=a['sc_files']+b['sc_files'],proc_ver={'FT1':['wrong']})
    assert window_digest(combined,w,ac,'c')==before
    with fits.open(a['sc_files'][0],mode='update') as h:h['SC_DATA'].header['PROC_VER']='3'
    assert window_digest(combined,w,ac,'c')!=before


@pytest.mark.parametrize('finding',['C14','R4'])
def test_event_holds_preserve_and_release_all_checkpoint_states(finding,tmp_path):
    t=target('source','source','SN II');t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='g'),dict(mjd=t.t0_mjd-.001,mag=None,limiting_mag=20,filter='g')]
    state=state_target(tmp_path,t);row=state.items()[0]
    state.update(row['id'],'done',finality='FINAL',phase='FINAL',outcome='ok')
    before=[(r['state'],r['finality'],r['phase'],r['outcome']) for r in state.items()]
    phot=t.meta['photometry'];t.meta['photometry']=phot[:1];state.reconcile(state.snapshot(t,asdict(t),T0+1))
    assert before==[(r['state'],r['finality'],r['phase'],r['outcome']) for r in state.items()]
    t.meta['photometry']=phot;state.reconcile(state.snapshot(t,asdict(t),T0+2))
    state.ready(wall_from_met(T0+1e7));assert state.claim() is not None
    assert state.get(row['id'])['finality']=='FINAL'


def test_C10_bracket_exceeds_horizon_hold(tmp_path):
    t=target('source','source','SN II');t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='g'),dict(mjd=t.t0_mjd-40,mag=None,limiting_mag=20,filter='g')]
    state=state_target(tmp_path,t)
    with state.connect() as db:
        r=db.execute('SELECT * FROM r5_events').fetchone()
        assert r['status']=='held_config' and r['config_message']=='bracket_exceeds_horizon'


def test_R8_classifications_individual_deduplicated_conflicts():
    t=asdict(target('s','source','SN II; SN II'))
    t['classifications']=[dict(classification='SN II'),dict(classification='SN II')]
    assert class_row(t)['family']=='F6'
    t['classifications'].append(dict(classification='SLSN-I'))
    assert class_row(t)['hold']=='classification_conflict'


@pytest.mark.parametrize('finding',['C17','C32'])
def test_snapshots_content_only_and_fresh_receipt(finding,tmp_path):
    state=initialize(tmp_path/'data');t=target();a=state.snapshot(t,asdict(t),T0)
    b=state.snapshot(t,asdict(t),T0+5)
    assert a['id']==b['id'] and state.snapshots()[0]['snapshot_met']==T0+5
    t.ra+=1;c=state.snapshot(t,asdict(t),T0+10);assert c['id']!=a['id']


def test_C18_policy_change_only_affected_events(tmp_path):
    state=state_target(tmp_path);row=state.items()[0];state.update(row['id'],'done',finality='FINAL')
    snap=state.snapshots()[0];old=state.anchor(row['orcus_id'])
    state.reconcile(snap,{'unmapped class':'10 d floor'})
    assert state.anchor(row['orcus_id'])==old and state.get(row['id'])['finality']=='FINAL'


@pytest.mark.parametrize('finding',['C20','R6'])
def test_incidents_owner_namespaced_and_global_capacity(finding,tmp_path):
    from engine.ledger import Ledger
    state=state_target(tmp_path);legacy=Ledger(state.data)
    with state.connect() as db:
        for oid,owner in [('r','r5'),('l','legacy')]:
            db.execute('INSERT INTO incidents VALUES (?,?,?,?,?,?)',(oid,'same','agent_started','CODE',1,json.dumps({'owner':owner})))
    assert [r['id'] for r in state.incidents()]==['r']
    assert [r['id'] for r in legacy.incidents()]==['l']
    assert len(state.incidents(all_owners=True))==len(legacy.incidents(all_owners=True))==2
    assert legacy.incident('r') is None and state.incident('l') is None
    with pytest.raises(ValueError):legacy.update_incident('r','resolved')


def test_C22_explicit_r5_requeue(tmp_path):
    state=state_target(tmp_path);row=state.items()[0]
    state.update(row['id'],'held_config',config_message='missing resource')
    r=state.requeue(row['id']);assert r['state']=='waiting_data' and r['config_message'] is None


@pytest.mark.parametrize('finding',['C09','R7'])
def test_qc_fail_diagnostics_no_crossing_not_override(finding,tmp_path,monkeypatch):
    from engine.r5_recipes import measurement
    monkeypatch.setattr('engine.prep.n_events',lambda p:3)
    w=checkpoint_plan(anchor_for(target(),'s'),1000,0,1)['windows']['cum']
    r=measurement(tmp_path,{'source_name':'x'},w,100,exposure=200,
        fit=lambda *a,**k:dict(TS_g2=25,photon_flux=1e-5,fit_qc={'status':'FAIL','reason':'bound'},profile_status='NO_CROSSING'))
    assert r['outcome']=='fit_failed' and r['display']=='QC_FAIL' and r['TS_g2']==25


def test_C08_deep_products_only_after_flagging_checkpoint():
    assert not deep_due(10000,864000,False,20000)
    assert deep_due(100000,864000,False,20000)
    assert not deep_due(30000,864000,False,20000)


def test_C11_phase2_coincidence_product_can_trigger(tmp_path):
    p=tmp_path/'products/e/COINCIDENCES/COINCIDENCES.json';p.parent.mkdir(parents=True)
    p.write_text(json.dumps(dict(event={'orcus_id':'source'},numbers={'status':'complete','matches':[{'id':1}]})))
    assert products.coincidence(tmp_path,'source')


def test_C12_removed_trigger_retires_deep_current(tmp_path):
    a=anchor_for(target(),'s');p=checkpoint_plan(a,10000,0,1)
    r=products.publish(tmp_path,dict(orcus_id='x',name='x'),p,'cum','POSITION',{},evidence={},inputs=[],science_digest='old',stamp={},finality='PROVISIONAL')
    products.retire(tmp_path,'x',10000,'POSITION')
    assert products.current(tmp_path,'x',10000,'cum','POSITION') is None
    assert Path(r['record_path']).exists()


@pytest.mark.parametrize('finding',['C27','R5'])
def test_pointers_select_latest_applicable_matching_plan(finding,tmp_path):
    state=state_target(tmp_path);first,last=state.items()[0],state.items()[-1]
    for i in (first,last):
        products.publish(state.data,dict(orcus_id=i['orcus_id'],name='x'),i['plan'],'cum','SUMMARY',{},evidence={},inputs=[],science_digest='s',stamp={},finality='FINAL')
    state.update(last['id'],'done',outcome='not_applicable')
    products.reconcile_pointers(state.data,state,first['orcus_id'])
    p=products.event_root(state.data,first['orcus_id'])/'current/SUMMARY.json'
    assert json.loads(p.read_text())['t_k']==first['t_k']


def test_R3_interrupted_update_rebuilds_stale_dependent_product(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);item=state.items()[0];b=prepared(tmp_path/'b');stages=MockStages(b)
    runner=R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'lock')
    a=state.anchor(item['orcus_id']);stamp=runner.startup_stamp;event=dict(orcus_id=item['orcus_id'],name='x')
    for role in ('cum','bin'):
        products.publish(state.data,event,item['plan'],role,'SUMMARY',dict(TS_g2=1,fit_qc={'status':'PASS'}),evidence={},inputs=[],
            science_digest=window_digest(b,item['plan']['windows'][role],a,stamp['dep_set_sha']),stamp=stamp,finality='PROVISIONAL',run_dir=tmp_path/'run')
    products.publish(state.data,event,item['plan'],'cum','IMAGE',{},evidence={},inputs=[],science_digest='stale',stamp=stamp,finality='PROVISIONAL')
    calls=[];stages.product=lambda *args,**kw:(calls.append(args[0]) or {},[])
    runner._measure(item,dict(bundle=b,anchor=a,stamp=stamp,evidence={},finality='FINAL',runroot=tmp_path/'runroot',event=event))
    assert calls==['IMAGE'] and not stages.calls


def test_C23_live_guard_samefile_case_variant(tmp_path,monkeypatch):
    from engine import r5_daemon as d
    from engine.pipeline_common import ConfigError
    repo=tmp_path/'repo';live=repo/'RubinLAT_data';live.mkdir(parents=True)
    monkeypatch.setattr(d.config,'REPO',repo)
    alias=repo/'rubinlat_DATA'
    if not alias.exists():alias.symlink_to(live,target_is_directory=True)
    with pytest.raises(ConfigError):d.guard(alias)


@pytest.mark.parametrize('finding',['C07','C24'])
def test_status_empty_returns_empty_without_database(finding,tmp_path,monkeypatch,capsys):
    from engine.rubinlat_orcus import main
    monkeypatch.setenv('RUBINLAT_DATA',str(tmp_path));assert main(['status'])==0
    assert json.loads(capsys.readouterr().out)=={} and not (tmp_path/'state/ledger.sqlite3').exists()


def test_C02_unrelated_plumbing_allowed_hook_edits_rejected():
    from engine.r5_autofix import protected_edit
    source=(Path(__file__).parents[1]/'ledger.py').read_text()
    # Round 3 explicitly protects definitions on the inherited base class.
    assert protected_edit('engine/ledger.py',source,source.replace('ORDER BY id','ORDER BY id DESC'))
    assert protected_edit('engine/ledger.py',source,source.replace('R5State(self.data)','R5State(self.data.parent)'))


def test_C05_shared_imported_modules_and_rebinding_held():
    from engine.r5_autofix import protected_edit
    for name in ('supervisor','product_render'):
        assert protected_edit('engine/'+name+'.py','x=1\n','x=2\n')
    assert protected_edit('engine/ledger.py','x=1\n','x=1\nimport importlib\n')


def test_C19_execution_set_excludes_tests_renderers_cli(tmp_path,toy_repo):
    original=code_stamp(toy_repo)
    for f in ('engine/tests/added.py','engine/product_render.py','engine/rubinlat_orcus.py'):(toy_repo/f).write_text('x=1')
    assert code_stamp(toy_repo)['dep_set_sha']==original['dep_set_sha']
    (toy_repo/'engine/profiles.py').write_text('THRESHOLD=24')
    assert code_stamp(toy_repo)['dep_set_sha']!=original['dep_set_sha']


def test_C15_dirty_code_change_requires_restart_before_claim(tmp_path,toy_repo):
    state=state_target(tmp_path);runner=R5Runner(toy_repo,state,stages=MockStages(None),autofix=NoAgent())
    (toy_repo/'engine/profiles.py').write_text('THRESHOLD=24')
    out=runner.run(1);assert out['restart_required'] and out['claimed']==0
    assert all(r['attempts']==0 for r in state.items())


@pytest.mark.parametrize('finding',['C13','C29'])
def test_daemon_claims_waiting_item_once_per_cycle(finding,tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);clock=[wall_from_met(T0+2e6)];stages=MockStages(None);calls=[]
    def fetch(*args):calls.append(args[0]['id']);clock[0]+=1000;return None
    stages.fetch=fetch;monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    def factory(s,stop):return R5Runner(toy_repo,s,stages=stages,autofix=NoAgent(),clock=lambda:clock[0],stop=stop)
    assert daemon(state.data,once=True,client=MockOrcus(),runner_factory=factory,clock=lambda:clock[0])==0
    assert len(calls)==len(set(calls))==27
    heart=json.loads((state.data/'state/daemon_heartbeat.json').read_text())
    assert heart['processed']==0 and heart['claimed']==27


@pytest.mark.parametrize('finding',['C30','C36'])
def test_data_wait_backoff_15min_to_6h(finding,tmp_path,toy_repo):
    state=state_target(tmp_path);clock=[wall_from_met(T0+2e6)];r=R5Runner(toy_repo,state,stages=MockStages(None),autofix=NoAgent(),clock=lambda:clock[0])
    item=state.items()[0]
    for delay in (900,1800,3600,7200,14400,21600,21600):
        r.one(state.get(item['id']));row=state.get(item['id'])
        assert row['retry_at']==clock[0]+delay and row['attempts']==0
        clock[0]=row['retry_at']


def test_cycle_wall_time_cap(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);mono=[0.];calls=[];stages=MockStages(None)
    def fetch(*a):calls.append(a[0]['id']);mono[0]+=11;return None
    stages.fetch=fetch;monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    def factory(s,stop):return R5Runner(toy_repo,s,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+2e6))
    daemon(state.data,once=True,client=MockOrcus(),runner_factory=factory,max_cycle_seconds=10,monotonic=lambda:mono[0])
    assert len(calls)==1


def test_C31_no_full_holding_invalidation_scan():
    assert not hasattr(R5Runner,'_invalidate_covered')


def test_C25_last_error_is_per_run(tmp_path,toy_repo):
    state=state_target(tmp_path);r=R5Runner(toy_repo,state,stages=MockStages(None),autofix=NoAgent())
    r.last_error='old';assert r.run(0)['last_error'] is None


def test_FSSC_shared_locked_quota(tmp_path):
    from engine.fssc_rate import reserve
    clock=[0.];times=[]
    def sleep(s):clock[0]+=s
    for _ in range(61):times.append(reserve(tmp_path/'quota.json',clock=lambda:clock[0],sleep=sleep))
    assert min(np.diff(times))>=30 and times[60]-times[0]>=3600
    assert len(json.loads((tmp_path/'quota.json').read_text())['submits'])<=60


def test_C01_precise_detail_and_old_cache_clear_imprecise(tmp_path):
    raw=json.loads(next(FIX.glob('gcn_event_SWIFT*.json')).read_text());full=raw.get('data',raw)
    listrow=copy.deepcopy(full)
    for n in listrow['gcn_notices']:n.pop('content',None)
    class Client(MockOrcus):
        def list_gcn_events(self):return [listrow]
        def _get(self,*a,**k):return full
    state=initialize(tmp_path/'data');client=Client()
    for _ in range(2):
        poll_registry(state,client)
        meta=state.snapshots()[0]['payload']['meta']
        assert meta['t0_status']=='resolved' and meta['t0_imprecise'] is False
        # Simulate a pre-fix cache that lacks the explicit flag.
        for p in (state.data/'state/trigger_clocks').glob('*.json'):
            r=json.loads(p.read_text());r['clock'].pop('t0_imprecise',None);p.write_text(json.dumps(r))
    from engine.ledger import Ledger
    legacy=Ledger(state.data);legacy_gcn_poll(legacy,client,[listrow])
    assert legacy.items()[0]['payload']['meta']['t0_imprecise'] is False


@pytest.mark.parametrize('finding',['C03','C21'])
@pytest.mark.parametrize('old_state',['new','waiting_data','queued','running','done','parked','held','held_config','failed_infra'])
def test_legacy_clock_hook_never_mutates_existing_row(finding,old_state,tmp_path):
    from engine.ledger import Ledger
    from engine.orcus import gcn_target
    raw=json.loads(next(FIX.glob('gcn_event_SWIFT*.json')).read_text());event=raw.get('data',raw)
    ledger=Ledger(tmp_path/'data');row=ledger.add(gcn_target(event));ledger.update(row['id'],old_state,config_message='preserve')
    before=ledger.get(row['id']);changed=copy.deepcopy(event);changed['dateobs']='2026-10-17T16:04:05'
    legacy_gcn_poll(ledger,MockOrcus(),[changed])
    assert ledger.get(row['id'])==before


def test_C04_bad_event_logged_with_identifier(tmp_path):
    class Client(MockOrcus):
        def list_gcn_events(self):return [dict(id=123,localizations=[{'name':None}])]
    state=initialize(tmp_path/'data');poll_registry(state,Client())
    assert '123' in (state.data/'logs/r5_poll.jsonl').read_text()
    from engine.ledger import Ledger
    legacy_gcn_poll(Ledger(state.data),Client(),Client().list_gcn_events())
    assert '123' in (state.data/'logs/gcn_poll.jsonl').read_text()


def test_C26_source_and_photometry_once_per_cycle(tmp_path):
    from engine.orcus import OrcusClient
    calls=[]
    class Client(MockOrcus):
        source_target=OrcusClient.source_target
        def list_sources(self,*a):return [{'id':'source'}]
        def get_source(self,oid):calls.append('source');return dict(ra=10,dec=20,classifications=[{'classification':'SN II'}])
        def photometry(self,oid):calls.append('phot');return [dict(mjd=60000,mag=18,filter='g')]
    state=initialize(tmp_path/'data');poll_registry(state,Client());assert calls==['source','phot']
    assert len(state.snapshots())==1


def test_C06_exact_on_demand_met_precision(tmp_path,monkeypatch):
    from types import SimpleNamespace
    from engine.products import on_demand_event
    run=tmp_path/'run';run.mkdir()
    (run/'model.xml').write_text('<source_library><source name="target" type="PointSource"><spatialModel><parameter name="RA" value="10"/><parameter name="DEC" value="20"/></spatialModel></source></source_library>')
    (run/'prep_meta.json').write_text('{"channel":"grb"}')
    monkeypatch.setattr('engine.product_science.coverage',lambda *a:{})
    args=SimpleNamespace(ra=10,dec=20,t0='met:813352628.162212',run_dir=str(run),name='exact',tstart=None,tstop=None)
    event,_=on_demand_event(args,tmp_path)
    assert event['t0_imprecise'] is False and event['t0_precision_s']==5e-7


def test_acquisition_retention_latest_and_open_references(tmp_path):
    # Round 3: advancing backlog queries reuse the same acquisition, and missing
    # product records must block deletion even after every user is FINAL.
    state=state_target(tmp_path);row=state.items()[0];a=state.anchor(row['orcus_id'])
    class Fetch:
        def acquire(self,q,dest):
            r=bundle(dest,start=q['met_start'],stop=q['met_stop']);return dict(r,query=q)
    acq=Acquisitions(state.data,Fetch())
    one=acq.obtain(row,a,T0+2e6,T0+2e6)
    later=dict(row,plan=checkpoint_plan(a,20000,10000,1),t_k=20000)
    two=acq.obtain(later,a,T0+2e6,T0+2e6)
    assert one['acquisition']==two['acquisition']
    state.update(row['id'],'done',finality='FINAL',result={'acquisitions':[one['acquisition']]})
    assert retain_acquisitions(state.data,state)==[]


def test_C15_dirty_change_between_claims_stops_before_next(tmp_path,toy_repo):
    state=state_target(tmp_path);stages=MockStages(None);calls=[]
    def fetch(*a):
        calls.append(a[0]['id']);(toy_repo/'engine/profiles.py').write_text('THRESHOLD=24');return None
    stages.fetch=fetch
    r=R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+2e6))
    result=r.run(2)
    assert result['restart_required'] and result['claimed']==1 and len(calls)==1


def test_C11_coincidence_fires_once_then_only_later_marks(tmp_path,toy_repo):
    state=state_target(tmp_path);first,second=state.items()[:2];b=prepared(tmp_path/'b');a=state.anchor(first['orcus_id'])
    runner=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent());calls=[]
    runner.stages.product=lambda product,*args,**kw:(calls.append(product) or {},[])
    p=state.data/'products/e/COINCIDENCES/COINCIDENCES.json';p.parent.mkdir(parents=True)
    p.write_text(json.dumps(dict(event={'orcus_id':first['orcus_id']},numbers={'status':'complete','matches':[{'id':1}]})))
    for row in (first,second):
        ctx=dict(bundle=b,anchor=a,stamp=runner.startup_stamp,evidence={},finality='PROVISIONAL',
                 runroot=tmp_path/('run'+str(row['t_k'])),event=dict(orcus_id=row['orcus_id'],name='x'))
        runner._measure(row,ctx)
    assert calls==['IMAGE','POSITION','SPECTRUM','IMAGE']


def test_C08_FINAL_earlier_mark_builds_map_without_spectrum(tmp_path,toy_repo):
    state=state_target(tmp_path);a=state.anchor(target().orcus_id);b=prepared(tmp_path/'b')
    mark=next(r for r in state.items() if r['t_k']==10000);later=next(r for r in state.items() if r['t_k']==20000)
    products.publish(state.data,dict(orcus_id=later['orcus_id'],name='x'),later['plan'],'cum','SUMMARY',
       dict(TS_g2=12,fit_qc={'status':'PASS'}),evidence={},inputs=[],science_digest='s',stamp={},finality='PROVISIONAL')
    r=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent());calls=[]
    r.stages.product=lambda product,*args,**kw:(calls.append(product) or {},[])
    r._measure(mark,dict(bundle=b,anchor=a,stamp=r.startup_stamp,evidence={},finality='FINAL',
                        runroot=tmp_path/'run',event=dict(orcus_id=mark['orcus_id'],name='x')))
    # PI 2026-11-04: maps are unconditional at marks; SPECTRUM still waits for trigger.
    assert calls==['IMAGE','POSITION']


def test_FSSC_limiter_applies_to_legacy_and_r5(monkeypatch):
    from astroquery.fermi import FermiLATClass
    from engine import fetch
    from engine.r5_data import FSSC
    calls=[]
    monkeypatch.setattr('engine.fssc_rate.reserve',lambda **kwargs:(calls.append(kwargs) or 0.))
    monkeypatch.setattr(FermiLATClass,'query_object_async',lambda *a,**k:'https://fermi.gsfc.nasa.gov/mock/q')
    fetch.submit(10,20,15,0,1000)
    FSSC().submit(dict(ra=10,dec=20,radius_deg=15,met_start=0,met_stop=1000,emin=100,emax=1e5))
    assert len(calls)==2


def test_C02_incident_ownership_hooks_are_protected():
    from engine.r5_autofix import protected_edit
    source=(Path(__file__).parents[1]/'ledger.py').read_text()
    assert protected_edit('engine/ledger.py',source,source.replace("if row['metadata'].get('r5') else 'legacy'","if False else 'legacy'"))


def test_C09_real_QC_diagnostics_get_reason_and_no_LC_marker(tmp_path,monkeypatch):
    state=state_target(tmp_path);item=state.items()[0]
    r=products.publish(state.data,dict(orcus_id=item['orcus_id'],name='x'),item['plan'],'bin','SUMMARY',
        dict(outcome='fit_failed',TS_g2=25,photon_flux=1e-5,ul95_profile=2e-5,livetime=100,
             fit_qc={'status':'FAIL','nuisance_at_bound':['IsoDiffuse:Normalization']}),
        evidence={},inputs=[],science_digest='s',stamp={},finality='FINAL')
    import matplotlib.axes
    calls=[];original=matplotlib.axes.Axes.plot
    def traced(self,*args,**kwargs):calls.append(args);return original(self,*args,**kwargs)
    monkeypatch.setattr(matplotlib.axes.Axes,'plot',traced)
    path=products.render(state.data,state,item['orcus_id'])
    assert 'nuisance at bound: IsoDiffuse:Normalization' in Path(path).read_text()
    assert calls==[]
    assert 'QC_FAIL (diagnostic)' in Path(path).read_text()


def test_renderer_changes_do_not_invalidate_execution_set(toy_repo):
    before=code_stamp(toy_repo)
    (toy_repo/'engine/r5_render.py').write_text('new_renderer=True')
    assert code_stamp(toy_repo)['dep_set_sha']==before['dep_set_sha']


def test_C14_event_hold_also_blocks_pending_code_reruns(tmp_path):
    state=state_target(tmp_path);row=state.items()[0]
    state.update(row['id'],'queued',rerun_pending=1)
    with state.connect() as db:db.execute("UPDATE r5_events SET status='held_config'")
    assert state.claim() is None


def test_mock_empty_window_keeps_zero_rows_and_column_formats(tmp_path):
    fetch=MockFSSC(REAL/'ph_0000.fits',REAL/'ft2.fits',lambda:GRB_T0+100000)
    r=fetch.acquire(dict(met_start=GRB_T0-2000,met_stop=GRB_T0-1500),tmp_path/'q')
    with fits.open(r['ph_files'][0]) as h:
        assert len(h['EVENTS'].data)==len(h['GTI'].data)==0
        assert h['EVENTS'].columns['EVENT_CLASS'].format=='32X'
    with fits.open(r['sc_files'][0]) as h: assert len(h['SC_DATA'].data)==0


def test_spacecraft_chunk_partition_does_not_change_digest(tmp_path):
    a=bundle(tmp_path/'a',stop=T0+2000);ac=anchor_for(target(),'s')
    window=checkpoint_plan(ac,1000,0,1)['windows']['cum']
    duplicated=dict(a,sc_files=a['sc_files']*2)
    assert window_digest(a,window,ac,'c')==window_digest(duplicated,window,ac,'c')


def test_multiple_spacecraft_adapter_reuse_is_immutable(tmp_path):
    raw=tmp_path/'raw';raw.mkdir()
    with fits.open(REAL/'ft2.fits') as h:
        n=len(h['SC_DATA'].data);mid=n//2
        for k,mask in enumerate((np.arange(n)<mid,np.arange(n)>=mid)):
            out=fits.HDUList([x.copy() for x in h]);out['SC_DATA']=select_hdu(h['SC_DATA'],mask);out.writeto(raw/f'sc{k}.fits')
    receipt=dict(ph_files=[str(REAL/'ph_0000.fits')],sc_files=[str(raw/'sc0.fits'),str(raw/'sc1.fits')])
    first=acquisition_bundle(receipt,tmp_path/'adapter');before=sha256(first['ft2'])
    second=acquisition_bundle(receipt,tmp_path/'adapter')
    assert sha256(second['ft2'])==before


@pytest.mark.parametrize('command',['preview','status'])
def test_backlog_reads_measured_cost_receipt_once(tmp_path,monkeypatch,command):
    from engine import r5_daemon,r5_policy
    state=state_target(tmp_path);ledger=state.data/'state/ledger.sqlite3';before=sha256(ledger)
    calls=[];model=dict(SHORT=117.,MEDIUM=222.,LONG=333.,IMAGE=1.)
    def load_model():calls.append(1);return model
    monkeypatch.setattr(r5_daemon,'cost_model',load_model)
    monkeypatch.setattr(r5_policy,'cost_model',lambda:pytest.fail('Repeated cost-receipt read inside checkpoint loop'))
    result=getattr(r5_daemon,command)(state.data)
    assert calls==[1] and result['cost_model']==model
    assert result['lane_hours' if command=='preview' else 'backlog_lane_hours']>0
    assert sha256(ledger)==before
