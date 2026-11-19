"""Offline R5 specification tests. No Fermitools or network; toy repositories only."""
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace
import copy
import hashlib
import json
import os
import plistlib
import signal
import sqlite3
import ssl
import time
import numpy as np
import pytest
import requests
from astropy.io import fits
from engine.connector import AlertTarget
from engine.fetch import met_to_mjd
from engine.ledger import Ledger
from engine.orcus import gcn_target
from engine.trigger_clock import trigger_time
from engine.r5_policy import (ladder,merge_for_bracket,optical_bracket,anchor_for,checkpoint_plan,
                              recipe,deep_due,class_row,wall_from_met,compute_trigger)
from engine.r5_state import R5State,install
from engine.r5_data import (acquisition_bundle,join_spacecraft,window_digest,visibility,FSSC,InfraError,DataConflict,horizons)
from engine.r5_daemon import initialize,daemon,schedule,status,StopFlag,RESTART_EXIT,poll_registry,resolve_clock
from engine.r5_runner import R5Runner,FollowupStages
from engine.pipeline_common import ConfigError
from engine.product_store import sha256,maturity
from engine import r5_products
from engine.autofix import AutoFix,VerificationError

FIX = Path(__file__).parent/'fixtures/phase3'
T0 = 800000000.


def target(oid='gcn:test',kind='gcn',classification='GCN'):
    return AlertTarget(oid,10.,20.,met_to_mjd(T0),'grb' if kind=='gcn' else 'sn','orcus',classification,
                       orcus_id=oid,meta=dict(kind=kind,t0_met=T0,t0_source='fixture',t0_precision_s=.005,
                       trigger_streams=['Swift'],t0_status='resolved'))


def state_target(tmp_path,t=None):
    state = initialize(tmp_path/'data'); t = t or target()
    snap = state.snapshot(t,asdict(t),T0+2000000); state.reconcile(snap)
    return state


def bundle(tmp_path,start=T0,stop=T0+400000,*,zero=None,zenith=False,count=4,version='1',offset=0):
    tmp_path.mkdir(parents=True,exist_ok=True)
    starts = np.arange(start,stop,1000.)
    cols = dict(START=starts,STOP=np.minimum(starts+1000,stop),LIVETIME=np.minimum(starts+1000,stop)-starts,
                RA_SCZ=np.full(len(starts),10.),DEC_SCZ=np.full(len(starts),20.),RA_SCX=np.full(len(starts),100.),
                DEC_SCX=np.zeros(len(starts)),RA_ZENITH=np.full(len(starts),190. if zenith else 10.),
                DEC_ZENITH=np.full(len(starts),-20. if zenith else 20.),DATA_QUAL=np.ones(len(starts)),LAT_CONFIG=np.ones(len(starts)))
    if zero is not None: cols['RA_SCZ'][zero]=190.; cols['DEC_SCZ'][zero]=-20.
    sc = fits.BinTableHDU.from_columns([fits.Column(name=k,format='D',array=v) for k,v in cols.items()],name='SC_DATA')
    sc.header['PROC_VER']=version
    fits.HDUList([fits.PrimaryHDU(),sc]).writeto(tmp_path/'sc.fits')
    values = dict(RUN_ID=np.ones(count),EVENT_ID=np.arange(count)+offset,TIME=np.linspace(start+10,stop-10,count),
                  ENERGY=np.full(count,1000.),RA=np.full(count,10.),DEC=np.full(count,20.))
    ev = fits.BinTableHDU.from_columns([fits.Column(name=k,format='D',array=v) for k,v in values.items()],name='EVENTS')
    ev.header['TSTOP']=stop+999999; ev.header['PROC_VER']=version
    gt = fits.BinTableHDU.from_columns([fits.Column(name='START',format='D',array=[start]),fits.Column(name='STOP',format='D',array=[stop])],name='GTI')
    fits.HDUList([fits.PrimaryHDU(),ev,gt]).writeto(tmp_path/'ph.fits')
    return dict(ph_files=[str(tmp_path/'ph.fits')],sc_files=[str(tmp_path/'sc.fits')],query_url='https://fermi.gsfc.nasa.gov/q/provisional',
                submit_met=stop,query=dict(met_start=start,met_stop=stop),**horizons([tmp_path/'ph.fits'],[tmp_path/'sc.fits']))


def prepared(tmp_path,receipt=None):
    receipt = receipt or bundle(tmp_path/'raw')
    b = acquisition_bundle(receipt,tmp_path/'adapter')
    b['evidence'] = dict(ft1_horizon=b['ft1_horizon'],ft2_horizon=b['ft2_horizon'],snapshot_met=T0+2000000,
                         query_url=receipt['query_url'],query=receipt['query'],submit_met=receipt['submit_met'])
    return b


@pytest.mark.parametrize('case',json.loads((FIX/'r5_ladder_oracle_claude.json').read_text())['cases'])
def test_oracle(case):
    g = ladder(case['t_stop_s'])
    assert merge_for_bracket(g,case['bracket_s'])['checkpoints']==case['checkpoints_s']
    assert g[-1]==case['t_stop_s'] and len(g)==len(set(g))


@pytest.mark.parametrize('stop,n',[(864000,27),(1000000,28),(2678400,30),(31536000,40)])
def test_ladder_count(stop,n): assert len(ladder(stop))==n


@pytest.mark.parametrize('delta,first',[(10000,10000),(15000,20000),(864000,864000),(900000,None),(None,None)])
def test_bracket_edges(delta,first):
    m = merge_for_bracket(ladder(864000),delta)
    assert (m['checkpoints'][0] if m['checkpoints'] else None)==first
    assert merge_for_bracket(ladder(864000),delta,optical=False)['checkpoints']==ladder(864000)


def test_depth_filter_bracket():
    rows = [dict(mjd=60000,mag=19,filter='g'),dict(mjd=59999,mag=None,limiting_mag=20,filter='g'),
            dict(mjd=59999.9,mag=None,limiting_mag=18,filter='g'),dict(mjd=59999.99,mag=None,limiting_mag=21,filter='r')]
    assert optical_bracket(rows)['delta_s']==86400
    assert optical_bracket(rows[:1])['status']=='NO_BRACKET'


@pytest.mark.parametrize('prefix,truth,precision,eligible',[
 ('gcn_event_GRB261024A',814551785.79,.005,False),('gcn_event_SWIFT',813945910.47,.005,True),
 ('gcn_event_WXT',814605602.40,.0005,True)])
def test_clock_fixtures(prefix,truth,precision,eligible):
    raw=json.loads(next(FIX.glob(prefix+'*.json')).read_text()); e=raw.get('data',raw)
    c=trigger_time(e); assert c['t0_met']==pytest.approx(truth,abs=.01)
    assert c['t0_precision_s']==precision
    t=gcn_target(e); assert (t is not None)==eligible
    if eligible: assert t.meta['t0_met']==pytest.approx(truth,abs=.01)
    if 'GRB261024A' in prefix:
        for n in e['gcn_notices']: n.pop('content',None)
        assert trigger_time(e)['t0_met']==pytest.approx(truth,abs=.01)


def test_fallback_bad_and_conflict():
    e=dict(id=1,dateobs='2026-10-17T16:05:05',localizations=[dict(name='1_2_0.5')])
    assert trigger_time(e)['t0_precision_s']==.5
    assert trigger_time(e)['t0_imprecise']
    for bad in (None,{},dict(dateobs='bad'),dict(localizations=[{}])):
        assert gcn_target(bad) is None
        trigger_time(bad)
    raw=json.loads(next(FIX.glob('gcn_event_SWIFT*.json')).read_text()); e=raw.get('data',raw)
    e['dateobs']='2026-10-17T16:04:05'; t=gcn_target(e)
    assert t.meta['t0_conflict']
    assert anchor_for(t,'sha')['hold']=='t0_conflict'


@pytest.mark.parametrize('label,family', [('SN II','F6'),('II-SLSN','F4'),('SN IIn','F5'),('TDE','F7'),('nova','F9'),('LFBOT','F8'),('orphan afterglow','F3')])
def test_classes(label,family): assert class_row(target('source','source',label))['family']==family


def test_policy_holds_and_opt_in():
    t=target('source','source',''); a=anchor_for(t,'s')
    assert 'unmapped class' in a['hold'] and 'no_bracket' in a['hold']
    a=anchor_for(t,'s',{'unmapped class':'10 d floor','no_bracket':'10 d floor'})
    assert a['t_stop_s']==864000 and a['delta_s'] is None
    assert len(a['checkpoints'])==27
    t=target();t.meta['trigger_streams']=['CHIME']
    assert anchor_for(t,'s')['hold']=='unmapped stream'


def test_mixed_ledger_separation_and_waiting(tmp_path):
    state=state_target(tmp_path); legacy=Ledger(state.data); old=legacy.add(target('legacy'))
    legacy.ready(); saved=legacy.items()
    state.ready(wall_from_met(T0+1000000)); item=state.claim()
    assert item['window_label'].startswith('r5:') and item['attempts']==0
    assert legacy.items()==saved
    legacy.claim(); assert state.get(item['id'])['state']=='running'
    assert len(legacy.items())==1 and len(state.items())==27
    assert all(r['state']=='waiting_data' for r in state.items()[1:]) is False


def test_anchor_revision_all_and_class_changes(tmp_path):
    state=state_target(tmp_path)
    for r in state.items()[:3]: state.update(r['id'],'done',finality='FINAL')
    t=target();t.meta['t0_met']-=100;t.t0_mjd=met_to_mjd(t.meta['t0_met'])
    state.reconcile(state.snapshot(t,asdict(t),T0+3000000))
    assert all(r['plan']['anchor_revision']==2 and r['state']=='waiting_data' for r in state.items())
    assert state.anchor(t.orcus_id,1)['t0_met']==T0
    t.ra+=.01;state.reconcile(state.snapshot(t,asdict(t),T0+3000001));assert state.anchor(t.orcus_id)['revision']==2
    t.ra+=.1;state.reconcile(state.snapshot(t,asdict(t),T0+3000002));assert state.anchor(t.orcus_id)['revision']==3
    t.meta['kind']='source';t.classification='SLSN-I'; t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='g'),dict(mjd=t.t0_mjd-.01,mag=None,limiting_mag=20,filter='g')]
    state.reconcile(state.snapshot(t,asdict(t),T0+3000003));assert len(state.items())==40
    with state.connect() as db: db.execute("UPDATE r5_events SET status='ENDED'")
    t.classification='SN II';state.reconcile(state.snapshot(t,asdict(t),T0+3000004))
    assert len(state.items())==41 and sum(r['outcome']=='not_applicable' for r in state.items())>=10


def test_priority(tmp_path):
    state=state_target(tmp_path)
    optical=target('opt','source','SN II');optical.meta['photometry']=[dict(mjd=optical.t0_mjd,mag=18,filter='r'),dict(mjd=optical.t0_mjd-.001,mag=None,limiting_mag=19,filter='r')]
    state.reconcile(state.snapshot(optical,asdict(optical),T0+3000000))
    for r in state.items(): state.update(r['id'],'queued',retry_at=1,phase='FINAL' if r['t_k']==1000 else 'PROVISIONAL')
    a=state.claim(); assert a['orcus_id']=='gcn:test' and a['phase']=='PROVISIONAL'
    for r in state.items():
        if r['orcus_id']=='gcn:test': state.update(r['id'],'done')
    assert state.claim()['orcus_id']=='opt'


def test_readonly_commands(tmp_path,monkeypatch):
    data=tmp_path/'data';Ledger(data).add(target()); p=data/'state/ledger.sqlite3';before=sha256(p)
    monkeypatch.setattr(Ledger,'__init__',lambda *a:pytest.fail('DDL constructor'))
    assert schedule(data,dry_run=True)['legacy_rows']==1
    status(data)
    assert sha256(p)==before


@pytest.mark.parametrize('duration,name',[(1000,'SHORT'),(100000,'SHORT'),(100001,'MEDIUM')])
def test_recipe_duration(duration,name): assert recipe(duration)['name']==name


def test_deep_cadence():
    assert deep_due(10000,864000,False,1000)
    assert not deep_due(20000,864000,False,1000)
    assert not deep_due(1000000,31536000,False,1000)
    assert not deep_due(10000,864000,False,None)
    assert compute_trigger([dict(TS_g2=10,fit_qc={'status':'PASS'})])
    assert not compute_trigger([dict(TS_g2=10,fit_qc={'status':'FAIL'})])


def test_acquisition_horizons_digest_and_preservation(tmp_path):
    a=bundle(tmp_path/'a',stop=T0+10000)
    u=acquisition_bundle(a,tmp_path/'adapter')
    assert u['ft1_horizon']==T0+10000
    assert u['ph_files']==a['ph_files'] and u['ft2']==a['sc_files'][0]
    assert all(sha256(f['path'])==f['sha256'] for f in u['files'])


@pytest.mark.parametrize('mutation',['ft2','photons','proc','code','anchor','outside','reorder'])
def test_digest_changes(tmp_path,mutation):
    b=prepared(tmp_path); a=anchor_for(target(),'s');w=checkpoint_plan(a,1000,0,1)['windows']['cum']
    before=window_digest(b,w,a,'code'); code='code'
    if mutation=='ft2':
        with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['DATA_QUAL'][0]=0
    elif mutation=='photons':
        with fits.open(b['ph_files'][0],mode='update') as h:h['EVENTS'].data['ENERGY'][0]=999
    elif mutation=='proc':
        with fits.open(b['ph_files'][0],mode='update') as h:h['EVENTS'].header['PROC_VER']='2'
    elif mutation=='code': code='changed'
    elif mutation=='anchor': a['t0_met']+=.1
    elif mutation=='outside':
        with fits.open(b['ph_files'][0],mode='update') as h:h['EVENTS'].data['ENERGY'][-1]=999
    elif mutation=='reorder':
        with fits.open(b['ph_files'][0],mode='update') as h:h['EVENTS'].data=h['EVENTS'].data[::-1].copy()
    assert (before!=window_digest(b,w,a,code))==(mutation not in ('outside','reorder'))


@pytest.mark.parametrize('case,status_name',[('normal','ok'),('theta','no_exposure'),('zenith','no_exposure'),('gap','ft2_gap'),('horizon','waiting_data')])
def test_visibility(tmp_path,case,status_name):
    b=bundle(tmp_path/'raw',stop=T0+4000,zero=slice(None) if case=='theta' else None,zenith=case=='zenith')
    w=checkpoint_plan(anchor_for(target(),'s'),3000,0,1)['windows']['bin']
    if case=='gap':
        with fits.open(b['sc_files'][0],mode='update') as h:h['SC_DATA'].data=h['SC_DATA'].data[[0,2,3]]
    if case=='horizon':w['met_stop']=T0+5000
    v=visibility(b['sc_files'][0],w,10,20,b['ph_files']);assert v['status']==status_name
    if case=='normal':assert v['livetime']==3000


def test_prorated_livetime(tmp_path):
    b=bundle(tmp_path/'raw',stop=T0+3000)
    w=checkpoint_plan(anchor_for(target(),'s'),1000,0,1)['windows']['bin'];w.update(met_start=T0+200,met_stop=T0+1800)
    assert visibility(b['sc_files'][0],w,10,20,b['ph_files'])['livetime']==1600


@pytest.mark.parametrize('n',[0,1,3])
def test_no_event_floor(tmp_path,n):
    from engine.r5_recipes import prepare,measurement,exposure_integral
    b=prepared(tmp_path/'inputs',bundle(tmp_path/'raw',stop=T0+3000,count=n)); a=anchor_for(target(),'s');p=checkpoint_plan(a,1000,0,1)
    calls=[]
    def execute(tool,**kw):
        calls.append((tool,kw))
        if tool in ('gtselect','gtmktime'):
            import shutil;shutil.copyfile(b['ph_files'][0],kw['outfile'])
        elif kw.get('outfile'):Path(kw['outfile']).write_bytes(b'fake tool output')
    wd=tmp_path/'run'; prepare(wd,'target',p,p['windows']['cum'],b,lock_held=True,execute=execute)
    assert calls[0][1]['tmin']==T0 and calls[0][1]['tmax']==T0+1000
    called=[]
    def fit(*args,**kw):called.append(True);return dict(TS_g2=1,fit_qc={'status':'PASS'},profile_status='NO_CROSSING')
    r=measurement(wd,dict(source_name='target',ra=10,dec=20),p['windows']['cum'],100,fit=fit,exposure=200.)
    assert r['outcome']==('ok_zero_counts' if n==0 else 'ok')
    assert bool(called)==bool(n)
    if n==0:assert r['ul95_profile']==2.9957/200
    else:assert r['display']=='UL above grid'
    assert exposure_integral(np.geomspace(100,1e5,20),np.full(20,200.))==pytest.approx(200.,rel=1e-12)


@pytest.mark.parametrize('missing',['ft1_horizon','ft2_horizon','ft2_refetched_met','snapshot_met','full_window_refetch','provisional_query_url','none','same_url'])
def test_final_receipts(missing):
    stop=T0+1000
    e=dict(ft1_horizon=stop+259200,ft2_horizon=stop+259200,ft2_refetched_met=stop+259201,
           snapshot_met=stop+259201,full_window_refetch=True,query_url='new',provisional_query_url='old',
           anchor_t0=T0,query={'met_start':T0,'met_stop':stop+259200})
    if missing=='same_url':e['query_url']='old'
    elif missing!='none':e.pop(missing)
    assert (maturity(None,stop,evidence=e)=='FINAL')==(missing=='none')


def response(status=200,url='https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/LATDataQuery.cgi',text=''):
    return SimpleNamespace(status_code=status,url=url,history=[],headers={},text=text,content=text.encode())


@pytest.mark.parametrize('error',['ssl','raw_ssl','503','nasa','no_url'])
def test_fssc_failures(error):
    class Session:
        def request(self,*args,**kw):
            if error=='ssl':raise requests.exceptions.SSLError('hostname mismatch')
            if error=='raw_ssl':raise ssl.SSLError('hostname mismatch')
            return response(503 if error=='503' else 200,'https://nasa.gov/' if error=='nasa' else 'https://fermi.gsfc.nasa.gov/query',text='<html>error</html>')
    with pytest.raises(InfraError):FSSC(Session()).submit(dict(ra=10,dec=20,radius_deg=15,met_start=T0,met_stop=T0+1000,emin=100,emax=1e5))


def test_uncached_submits(monkeypatch):
    monkeypatch.setattr("engine.fssc_rate.reserve",lambda **kw:0.)
    calls=[]
    class Session:
        def request(self,*args,**kw):
            calls.append(kw);return response(text='The results of your query may be found at <a href="https://fermi.gsfc.nasa.gov/result'+str(len(calls))+'"')
    f=FSSC(Session()); q=dict(ra=10,dec=20,radius_deg=15,met_start=T0,met_stop=T0+1000,emin=100,emax=1e5)
    assert f.submit(q)!=f.submit(q) and len(calls)==2


class NoAgent:
    def __init__(self):self.launches=0
    def tick(self):pass
    def open(self,*a,**kw):self.launches+=1;raise AssertionError('unexpected agent')


class MockStages:
    def __init__(self,b,exception=None,signal_during=False):self.b=b;self.exception=exception;self.calls=[];self.signal_during=signal_during
    def fetch(self,*a):
        if self.exception:raise self.exception
        return self.b
    def measure(self,event,plan,role,bundle,live,run,*,lock_held):
        assert lock_held;run.mkdir(parents=True);self.calls.append((plan['t_k'],role))
        if self.signal_during:os.kill(os.getpid(),signal.SIGTERM)
        return dict(outcome='ok',TS_g2=1,photon_flux=1e-8,ul95_profile=3e-8,fit_qc={'status':'PASS'},livetime=live,exposure=200,recipe=plan['windows'][role]['recipe']['name'])
    def product(self,product,event,run,out,summary,*,lock_held):return dict(counts=1),[]
    def prepare_position(self,event,plan,bundle,run,*,lock_held):
        assert lock_held
        run.mkdir(parents=True)


@pytest.mark.parametrize('error',[requests.exceptions.SSLError('hostname mismatch'),InfraError('FSSC HTTP 503'),InfraError('off nasa.gov')])
def test_runner_infra_no_incident(tmp_path,toy_repo,error):
    state=state_target(tmp_path); agent=NoAgent()
    runner=R5Runner(toy_repo,state,stages=MockStages(None,error),autofix=agent,clock=lambda:wall_from_met(T0+2000000),lock_path=tmp_path/'fermi.lock')
    runner.run(1);assert state.items()[0]['state']=='failed_infra'
    assert agent.launches==0 and state.incidents()==[]


def test_wait_does_not_increment_attempts(tmp_path,toy_repo):
    state=state_target(tmp_path);r=R5Runner(toy_repo,state,stages=MockStages(None),autofix=NoAgent(),clock=lambda:wall_from_met(T0+2000000),lock_path=tmp_path/'lock')
    r.run(1);assert state.items()[0]['attempts']==0 and state.items()[0]['state']=='waiting_data'


def test_no_exposure_and_no_refit_bins(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);b=prepared(tmp_path/'b',bundle(tmp_path/'raw',stop=T0+20000,zero=0)); stages=MockStages(b)
    monkeypatch.setattr(r5_products,'render',lambda *a,**k:None)
    r=R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+100000),lock_path=tmp_path/'lock')
    r.run(2);assert state.items()[0]['outcome']=='no_exposure'
    assert stages.calls==[(2000,'bin'),(2000,'cum')]
    r.run(1);assert stages.calls[-2:]==[(3000,'bin'),(3000,'cum')]


def test_promote_pointer_and_immutable(tmp_path):
    a=anchor_for(target(),'s'); event=dict(orcus_id='x',name='x')
    records=[]
    for tk in (1000,5000):
        p=checkpoint_plan(a,tk,0,1)
        records.append(r5_products.publish(tmp_path,event,p,'cum','SUMMARY',dict(TS_g2=15,livetime=1),
                        evidence={},inputs=[],science_digest='key',stamp={},finality='PROVISIONAL'))
    before=Path(records[0]['record_path']).read_bytes()
    r5_products.promote(tmp_path,records[0],{'new':True},{})
    pointer=json.loads((r5_products.event_root(tmp_path,'x')/'current/SUMMARY.json').read_text())
    assert pointer['t_k']==5000 and Path(records[0]['record_path']).read_bytes()==before
    assert 'rows' not in records[0]['numbers']


class MockOrcus:
    workers=1
    def list_sources(self,*a):return []
    def list_gcn_events(self):return []


@pytest.mark.parametrize('restart',[False,True])
def test_daemon_lock_signal_heartbeat(tmp_path,toy_repo,monkeypatch,restart):
    data=tmp_path/'data';state=state_target(tmp_path);b=prepared(tmp_path/'b')
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    monkeypatch.setattr(r5_products,'render',lambda *a,**k:None)
    stages=MockStages(b,signal_during=not restart)
    def factory(state,stop):
        if restart:return SimpleNamespace(run=lambda maximum:dict(processed=0,restart_required=True))
        return R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+2000000),stop=stop,lock_path=tmp_path/'lock')
    # SIGALRM turns any nested flock deadlock into a bounded test failure.
    old=signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(AssertionError('deadlock')));signal.alarm(10)
    try:code=daemon(data,once=True,max_per_cycle=1,client=MockOrcus(),runner_factory=factory,clock=lambda:wall_from_met(T0+2000000))
    finally:signal.alarm(0);signal.signal(signal.SIGALRM,old)
    assert code==(RESTART_EXIT if restart else 0)
    heart=json.loads((data/'state/daemon_heartbeat.json').read_text());assert heart['cycle']==1
    assert state.incidents()==[]
    if not restart:assert not any(r['state']=='running' for r in state.items())


def test_recover_running(tmp_path):
    state=state_target(tmp_path);state.update(state.items()[0]['id'],'running');state.recover_running()
    assert state.items()[0]['state']=='queued'


def test_plist_guard(tmp_path,monkeypatch):
    from engine import pipeline_config as cfg
    v=plistlib.loads((Path(__file__).resolve().parents[2]/'ops/org.rubinlat.daemon.plist').read_bytes())
    assert v['ProgramArguments'][0]=='/Users/salim/anaconda3/envs/threeML/bin/python'
    assert json.loads(v['EnvironmentVariables']['RUBINLAT_AUTOFIX_COMMAND'])==['/usr/bin/true']
    assert v['ExitTimeOut']>0 and v['KeepAlive']['SuccessfulExit'] is False
    assert daemon(tmp_path/'fresh',once=True,client=MockOrcus())==78
    with pytest.raises(ConfigError):schedule(cfg.REPO/'RubinLAT_data',dry_run=True)


def test_detail_cached_and_timeout_pending(tmp_path):
    raw=json.loads(next(FIX.glob('gcn_event_SWIFT*.json')).read_text());e=raw.get('data',raw); listing=copy.deepcopy(e)
    for n in listing['gcn_notices']:n.pop('content',None)
    calls=[]
    c=SimpleNamespace(_get=lambda *a,**kw:(calls.append(a) or e))
    one=resolve_clock(c,listing,tmp_path);two=resolve_clock(c,listing,tmp_path)
    assert one==two and len(calls)==1 and one['t0_met']==pytest.approx(813945910.47,abs=.01)
    c=SimpleNamespace(_get=lambda *a,**kw:(_ for _ in ()).throw(InfraError('timeout')))
    listing['id']='new'
    with pytest.raises(InfraError):resolve_clock(c,listing,tmp_path)
    assert trigger_time(listing)['status']=='pending'


@pytest.mark.parametrize('module',['r5_policy','trigger_clock','r5_state','r5_data','r5_recipes','r5_maturity','r5_products','r5_runner','r5_daemon','orcus'])
def test_new_science_paths_protected(toy_repo,module):
    from engine.pipeline_common import git
    base=git(toy_repo,'rev-parse','HEAD'); iid='phase3'
    (toy_repo/f'engine/tests/test_incident_{iid}.py').write_text('def test_it(): pass\n')
    out=toy_repo/f'incidents/{iid}';out.mkdir(parents=True);(out/'REPORT.md').write_text('cause category fix earlier failure')
    with (toy_repo/'skills/BUG_CATALOGUE.md').open('a') as f:f.write('\nphase3 date category what happened why it survived detection fix test\n')
    (toy_repo/'engine'/f'{module}.py').write_text('changed=True\n')
    af=AutoFix(toy_repo,Ledger(toy_repo.parent/'autofix_data'),agent_command=['/usr/bin/true'])
    with pytest.raises(VerificationError,match='Protected path'):af._check_paths(toy_repo,base,iid)


def test_integration_protected(toy_repo):
    from engine.pipeline_common import git
    base=git(toy_repo,'rev-parse','HEAD');iid='phase3'
    (toy_repo/f'engine/tests/test_incident_{iid}.py').write_text('def test_it(): pass\n')
    out=toy_repo/f'incidents/{iid}';out.mkdir(parents=True);(out/'REPORT.md').write_text('cause category fix earlier failure')
    with (toy_repo/'skills/BUG_CATALOGUE.md').open('a') as f:f.write('\nphase3 date category what happened why it survived detection fix test\n')
    (toy_repo/'engine/ledger.py').write_text('from engine.r5_state import R5State\n')
    af=AutoFix(toy_repo,Ledger(toy_repo.parent/'autofix_data'),agent_command=['/usr/bin/true'])
    with pytest.raises(VerificationError,match='Protected R5 integration'):af._check_paths(toy_repo,base,iid)


def test_same_inputs_promote_without_refit(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);b=prepared(tmp_path/'b');stages=MockStages(b)
    monkeypatch.setattr(r5_products,'render',lambda *a,**k:None)
    runner=R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+2000000),lock_path=tmp_path/'lock')
    runner.run(1); assert len(stages.calls)==2
    item=state.items()[0];before=r5_products.current(state.data,item['orcus_id'],1000,'bin')
    # Prioritize its FINAL job for this controlled replay; no other job is claimed.
    for r in state.items()[1:]:state.update(r['id'],'done')
    b['evidence'].update(query_url='https://fermi.gsfc.nasa.gov/new',provisional_query_url=b['evidence']['query_url'],
                        ft2_refetched_met=T0+1000000,full_window_refetch=True)
    state.update(item['id'],retry_at=wall_from_met(T0+2000000)-1)
    runner.run(1);after=r5_products.current(state.data,item['orcus_id'],1000,'bin')
    assert len(stages.calls)==2 and after['finality']=='FINAL' and after['revision']==before['revision']+1
    assert after['fit_reference']==before['record_path']


def test_ended_reopens_append_only(tmp_path):
    t=target('source','source','SN II');t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='r'),dict(mjd=t.t0_mjd-.01,mag=None,limiting_mag=20,filter='r')]
    state=state_target(tmp_path,t)
    for r in state.items():state.update(r['id'],'done',finality='FINAL')
    state.end_if_complete(t.orcus_id);assert status(state.data)['events']=={'ENDED':1}
    t.classification='SLSN-I';state.reconcile(state.snapshot(t,asdict(t),T0+3000000))
    assert status(state.data)['events']=={'ACTIVE':1}
    assert next(r for r in state.items() if r['t_k']==2678400)['finality']=='FINAL'
    assert len(state.items())==41


def test_explicit_r5_resolution_keeps_legacy(tmp_path,monkeypatch):
    from engine.products import resolve_event
    state=state_target(tmp_path);old=Ledger(state.data).add(target());p={'t0_met':T0,'met_start':T0-300,'met_stop':T0+1000}
    Ledger(state.data).update(old['id'],plan=p)
    prefix=hashlib.sha256(old['orcus_id'].encode()).hexdigest()[:16]+f'_grb_{int(T0-300)}_{int(T0+1000)}'
    legacy=state.data/'runs'/prefix/'attempt1';legacy.mkdir(parents=True);(legacy/'prep_meta.json').write_text('{}')
    item=state.items()[0];event=dict(orcus_id=old['orcus_id'],name='R5')
    r5_products.publish(state.data,event,item['plan'],'cum','SUMMARY',{},evidence={},inputs=[],science_digest='x',stamp={},finality='PROVISIONAL',run_dir=tmp_path/'r5_run')
    assert resolve_event(state.data,old['orcus_id'])[1]==legacy
    assert resolve_event(state.data,old['orcus_id'],'r5:1000')[1]==tmp_path/'r5_run'


def test_ft2_gap_at_end_not_horizon(tmp_path):
    b=bundle(tmp_path/'b',stop=T0+5000)
    with fits.open(b['sc_files'][0],mode='update') as h:h['SC_DATA'].data=h['SC_DATA'].data[[0,1,4]]
    w=checkpoint_plan(anchor_for(target(),'s'),3000,0,1)['windows']['cum']
    assert visibility(b['sc_files'][0],w,10,20,b['ph_files'])['status']=='ft2_gap'


def test_poll_conflict_and_list_failure_continue(tmp_path):
    state=initialize(tmp_path/'data');raw=json.loads(next(FIX.glob('gcn_event_SWIFT*.json')).read_text());e=raw.get('data',raw)
    e['dateobs']='2026-10-17T16:04:05'
    class Client(MockOrcus):
        def list_sources(self,*a):raise InfraError('Orcus list down')
        def list_gcn_events(self):return [None,e,dict(id=8,dateobs='2026-10-17T16:05:05',localizations=[{'name':'1_2_.5'}])]
    result=poll_registry(state,Client()); assert result['last_error']
    from engine.r5_daemon import reconcile
    reconcile(state)
    assert len(state.snapshots())==2
    with state.connect() as db:assert all(r[0]=='held_config' for r in db.execute('SELECT status FROM r5_events'))


def test_acquisition_full_window_no_partial_reuse(tmp_path):
    from engine.r5_data import Acquisitions
    queries=[]
    class Fetcher:
        def acquire(self,q,dest):
            queries.append(q)
            r=bundle(dest,start=q['met_start'],stop=T0+2000 if len(queries)==1 else T0+4000,count=0)
            return dict(r,query=q)
    a=anchor_for(target(),'s');item=dict(orcus_id='x',plan=checkpoint_plan(a,1000,0,1),t_k=1000,phase='PROVISIONAL')
    acq=Acquisitions(tmp_path,Fetcher());acq.obtain(item,a,T0+2000000,T0+100000)
    item.update(plan=checkpoint_plan(a,3000,2000,1),t_k=3000)
    acq.obtain(item,a,T0+2000000,T0+100000)
    assert queries[0]['met_start']==queries[1]['met_start']==T0-1000
    acq.obtain(item,a,T0+2000000,T0+100000)
    assert len(queries)==2


def test_readonly_forecast_unresolved_placeholder(tmp_path):
    data=tmp_path/'data';Ledger(data).add(dict(orcus_id='unresolved',channel='sn',unresolved=True))
    output=schedule(data,dry_run=True)
    assert output['legacy_rows']==1 and output['events'][0]['checkpoints']==0
    assert output['events'][0]['new_t0_met'] is None


@pytest.mark.parametrize('error',['ssl','503','nasa'])
def test_outage_http_to_runner_boundary(tmp_path,toy_repo,error):
    class Session:
        def request(self,*a,**kw):
            if error=='ssl':raise requests.exceptions.SSLError('hostname mismatch')
            return response(503 if error=='503' else 200,'https://nasa.gov/' if error=='nasa' else 'https://fermi.gsfc.nasa.gov/query','<html>outage</html>')
    class Stages(MockStages):
        def fetch(self,*a):return FSSC(Session()).submit(dict(ra=10,dec=20,radius_deg=15,met_start=T0,met_stop=T0+1000,emin=100,emax=1e5))
    state=state_target(tmp_path);agent=NoAgent()
    r=R5Runner(toy_repo,state,stages=Stages(None),autofix=agent,clock=lambda:wall_from_met(T0+2000000),lock_path=tmp_path/'lock')
    r.run(1)
    assert state.items()[0]['state']=='failed_infra' and state.items()[0]['attempts']==1
    assert agent.launches==0 and state.incidents()==[]


def test_invalid_fits_not_cached(tmp_path):
    class Session:
        def request(self,method,url,**kw):
            if method=='POST':return response(text='The results of your query may be found at <a href="https://fermi.gsfc.nasa.gov/query"')
            if url.endswith('query'):
                return response(url=url,text='wget https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/a_PH00.fits https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/a_SC00.fits')
            return response(url=url,text='<html>Error page</html>')
    f=FSSC(Session());q=dict(ra=10,dec=20,radius_deg=15,met_start=T0,met_stop=T0+1000,emin=100,emax=1e5)
    with pytest.raises(InfraError,match='non-FITS'):f.acquire(q,tmp_path/'acq')
    assert not list((tmp_path/'acq').glob('*.fits')) and not (tmp_path/'acq/receipt.json').exists()


def test_long_prep_own_bounds_no_floor(tmp_path,monkeypatch):
    from engine.r5_recipes import prepare
    from engine import fgl_xml
    monkeypatch.setattr(fgl_xml,'build_blocks',lambda *a,**kw:([],{}))
    b=prepared(tmp_path/'inputs',bundle(tmp_path/'raw',count=1));a=anchor_for(target(),'s');p=checkpoint_plan(a,2592001,2592000,1)
    assert p['windows']['cum']['recipe']['name']=='LONG' and p['windows']['bin']['recipe']['name']=='SHORT'
    calls=[]
    def execute(tool,**kw):
        calls.append((tool,kw))
        if tool in ('gtselect','gtmktime'):
            import shutil;shutil.copyfile(b['ph_files'][0],kw['outfile'])
        elif kw.get('outfile'):Path(kw['outfile']).write_bytes(b'test')
    prepare(tmp_path/'run','x',p,p['windows']['cum'],b,lock_held=True,execute=execute)
    assert calls[0][1]['tmin']==T0 and calls[0][1]['tmax']==T0+2592001
    assert calls[0][1]['rad']==15 and any(n=='gtsrcmaps' for n,kw in calls)


def test_final_refetch_query_whole_window(tmp_path):
    from engine.r5_data import Acquisitions
    queries=[]
    class Fetch:
        def acquire(self,q,dest):
            queries.append(q);return bundle(dest,start=q['met_start'],stop=q['met_stop'],count=0)
    a=anchor_for(target(),'s');p=checkpoint_plan(a,20000,10000,1)
    item=dict(orcus_id='x',plan=p,t_k=20000,phase='FINAL',result={'provisional_query_url':'old'})
    b=Acquisitions(tmp_path,Fetch()).obtain(item,a,T0+2000000,T0+2000000)
    assert queries[0]['met_start']==T0-1000 and queries[0]['met_stop']==T0+2000000-43200
    assert b['evidence']['full_window_refetch'] and b['evidence']['provisional_query_url']=='old'


def test_superseded_history_not_duplicate_lc(tmp_path):
    state=state_target(tmp_path);item=state.items()[0];event=dict(orcus_id=item['orcus_id'],name='x')
    r=r5_products.publish(state.data,event,item['plan'],'bin','SUMMARY',dict(TS_g2=1,livetime=100),
        evidence={},inputs=[],science_digest='x',stamp={},finality='PROVISIONAL')
    r5_products.promote(state.data,r,{},{});state.update(item['id'],finality='FINAL')
    rows,k=r5_products.history(state.data,state,item['orcus_id'])
    assert k==1 and any(row['finality']=='SUPERSEDED' for row in rows)
    assert sum(row['current'] and row['t_k']==1000 and row['role']=='bin' for row in rows)==1


def test_bad_notice_container_never_raises():
    for n in (0,3.14,{},None,'not a notice list'):
        e=dict(dateobs='2026-10-17T16:05:05',gcn_notices=n,localizations=[{'name':'1_2_.5'}])
        assert trigger_time(e)['status']=='fallback' and gcn_target(e) is not None


@pytest.mark.parametrize('fresh_stop,finality',[(100000,'PROVISIONAL'),(300000,'FINAL')])
def test_final_uses_one_fresh_acquisition(tmp_path,fresh_stop,finality):
    from engine.r5_data import Acquisitions
    queries=[]
    class Fetch:
        def acquire(self,q,dest):
            queries.append(q);n=len(queries)
            r=bundle(dest,start=q['met_start'],stop=T0+(400000 if n==1 else fresh_stop))
            return dict(r,query=q,submit_met=T0+2000000,query_url='https://fermi.gsfc.nasa.gov/q/'+str(n))
    a=anchor_for(target(),'s');item=dict(orcus_id='x',plan=checkpoint_plan(a,1000,0,1),t_k=1000,phase='PROVISIONAL')
    acq=Acquisitions(tmp_path,Fetch());old=acq.obtain(item,a,T0+2000000,T0+2000000)
    item.update(phase='FINAL',result=dict(provisional_query_url=old['evidence']['query_url']))
    new=acq.obtain(item,a,T0+2000000,T0+2000000)
    assert maturity(None,T0+1000,evidence=dict(new['evidence'],anchor_t0=T0))==finality
    assert new['ft2_horizon']==T0+fresh_stop and 'holdings' not in new
    assert all(sha256(f['path'])==f['sha256'] for f in old['files'])


def test_code_change_queues_p3_preserves_ended_event(tmp_path,toy_repo,monkeypatch):
    from engine import r5_daemon
    from engine.r5_identity import code_stamp
    state=state_target(tmp_path);item=state.items()[0]
    for row in state.items():state.update(row['id'],'done',finality='FINAL')
    r5_products.publish(state.data,dict(orcus_id=item['orcus_id'],name='x'),item['plan'],'bin','SUMMARY',
        dict(livetime=100),evidence={},inputs=[],science_digest='s',stamp=code_stamp(toy_repo),finality='FINAL')
    state.end_if_complete(item['orcus_id']);assert status(state.data)['events']=={'ENDED':1}
    monkeypatch.setattr(r5_daemon.config,'REPO',toy_repo)
    r5_daemon.refresh_code(state);assert state.get(item['id'])['state']=='done'
    (toy_repo/'engine/profiles.py').write_text('THRESHOLD = 24\n')
    r5_daemon.refresh_code(state)
    assert state.get(item['id'])['state']=='waiting_data' and state.get(item['id'])['rerun_pending']==1 and status(state.data)['events']=={'ENDED':1}


def test_corrected_no_exposure_withdraws_current_fit_preserves_history(tmp_path):
    state=state_target(tmp_path);first,second=state.items()[:2];event=dict(orcus_id=first['orcus_id'],name='x')
    records=[]
    for item in (first,second):
        records.append(r5_products.publish(state.data,event,item['plan'],'cum','SUMMARY',dict(TS_g2=3,livetime=1000),
            evidence={},inputs=[],science_digest=str(item['t_k']),stamp={},finality='PROVISIONAL'))
    old_hash=sha256(records[1]['record_path'])
    r5_products.carry(state.data,event['orcus_id'],2000,1000)
    state.update(second['id'],'done',outcome='no_exposure')
    assert r5_products.current(state.data,event['orcus_id'],2000,'cum') is None
    pointer=r5_products.event_root(state.data,event['orcus_id'])/'current/SUMMARY.json'
    p=json.loads(pointer.read_text());assert p['t_k']==2000 and str(r5_products.resolve_path(state.data,p['record_path']))==records[0]['record_path']
    assert sha256(records[1]['record_path'])==old_hash
    rows,k=r5_products.history(state.data,state,event['orcus_id'])
    assert any(r['record_path']==records[1]['record_path'] and r['finality']=='SUPERSEDED' for r in rows)
    r5_products.promote(state.data,records[0],{},{});assert json.loads(pointer.read_text())['t_k']==2000
    # No preceding measurement is represented explicitly; rendering must not
    # invent a cumulative fit or dereference a null record path.
    r5_products.carry(state.data,event['orcus_id'],1000,None)
    r5_products.render(state.data,state,event['orcus_id'],plot=False)
