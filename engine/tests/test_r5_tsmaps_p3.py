"""P3: map scheduling through real R5 state/runner, with offline science doubles."""
from dataclasses import asdict
from pathlib import Path
import fcntl
import json
import os
import pytest
from engine import r5_products as products
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine.product_store import file_record
from engine.tests.test_r5 import state_target,target,prepared,bundle,MockStages,NoAgent,T0


class MapStages(MockStages):
    def __init__(self,b,values=None,lock=None):
        super().__init__(b);self.values=values or {};self.maps=[];self.lock=lock;self.preparations=[]

    def measure(self,event,plan,role,bundle,live,run,*,lock_held):
        r=super().measure(event,plan,role,bundle,live,run,lock_held=lock_held)
        ts,qc=self.values.get((plan['t_k'],role),(1.,'PASS'))
        return dict(r,TS_g2=ts,fit_qc={'status':qc},outcome='ok' if qc=='PASS' else 'fit_failed')

    def product(self,product,event,run,out,summary,*,lock_held):
        assert lock_held
        if self.lock:
            with Path(self.lock).open('a') as f:
                with pytest.raises(BlockingIOError):fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
                fcntl.flock(f,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(f,fcntl.LOCK_UN)
        out.mkdir(parents=True,exist_ok=False)
        artifact=out/'map.txt';artifact.write_text(str(run))
        self.maps.append((event['window'],product,str(run),str(out)))
        return dict(peak_TS=8.,seed_map_TS=4.,localized=False),[file_record(artifact)]

    def prepare_position(self,event,plan,bundle,run,*,lock_held):
        assert lock_held;run.mkdir(parents=True);self.preparations.append(plan['t_k'])


def fixture(tmp_path,toy_repo,values=None,*,stop=20000,t=None):
    state=state_target(tmp_path,t);b=prepared(tmp_path/'bundle',bundle(tmp_path/'raw',stop=T0+stop))
    stages=MapStages(b,values)
    r=R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+500000),lock_shared=True)
    return state,r,stages


def execute(state,r,tk):
    row=next(i for i in state.items() if i['t_k']==tk)
    r.one(row)
    row=state.get(row['id'])
    assert row['state'] in ('done','waiting_data') and row['outcome'] in ('ok','fit_failed','no_exposure'),r.last_error
    return row


def record(state,tk,role='bin',product='POSITION'):
    return products.current(state.data,state.items()[0]['orcus_id'],tk,role,product)


@pytest.mark.parametrize('ts',[4.,5.66])
def test_T1_flux_boundary_and_QC_fail(tmp_path,toy_repo,ts):
    state,r,s=fixture(tmp_path,toy_repo,{(1000,'bin'):(ts,'PASS'),(2000,'bin'):(12.,'FAIL'),(3000,'bin'):(3.999,'PASS')})
    for tk in (1000,2000,3000):execute(state,r,tk)
    assert record(state,1000) is not None
    assert record(state,2000) is None and record(state,3000) is None
    assert record(state,1000,'cum') is None
    from engine.r5_render import flux_point
    from engine import r5_policy
    # Scheduling imports the renderer decision: no second threshold can drift.
    from unittest.mock import patch
    with patch('engine.r5_render.flux_point',return_value=True) as decision:
        assert r5_policy.position_due(3000,864000,'bin',{})
        decision.assert_called_once_with({})


def test_T2_quiet_decade_and_stop(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,stop=20000)
    execute(state,r,10000)
    assert record(state,10000,'cum') and not record(state,10000,'cum','SPECTRUM')
    # Exercise a non-decade stop without changing a measurement window.
    with state.connect() as db:
        a=state.anchor('gcn:test');a['t_stop_s']=20000
        db.execute('UPDATE r5_anchors SET anchor=?',(json.dumps(a),))
    execute(state,r,20000)
    assert record(state,20000,'cum') and not record(state,20000,'cum','SPECTRUM')
    with state.connect() as db:assert db.execute('SELECT ever_triggered FROM r5_events').fetchone()[0]==0


def test_T2_optical_merged_mark_has_map_without_flux_measurement(tmp_path,toy_repo):
    t=target('source:test','source','SN II')
    t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='r'),dict(mjd=t.t0_mjd-80000/86400,mag=None,limiting_mag=20,filter='r')]
    state,r,s=fixture(tmp_path,toy_repo,stop=100000,t=t)
    tk=state.anchor(t.orcus_id)['checkpoints'][0]
    execute(state,r,tk)
    assert record(state,10000,'cum') is not None
    assert record(state,10000,'bin','SUMMARY') is None and record(state,10000,'cum','SUMMARY') is None
    assert s.preparations==[10000] and all(call[0]!=10000 for call in s.calls)
    assert 'cumulative [0, 10000]' in (products.event_root(state.data,t.orcus_id)/'index.html').read_text()


def test_T3_triggered_SPECTRUM_schedule_unchanged(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,{(1000,'bin'):(4.,'PASS'),(2000,'cum'):(12.,'PASS'),(3000,'bin'):(12.,'PASS')})
    for tk in (1000,2000,3000,10000):execute(state,r,tk)
    assert [m[0] for m in s.maps if m[1]=='SPECTRUM']==['r5:2000','r5:10000']
    assert record(state,1000) and record(state,3000)
    assert record(state,2000,'cum') and record(state,10000,'cum')
    assert not record(state,3000,'cum')


def test_T4_record_page_index_and_lightcurve_link(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,{(10000,'bin'):(4.,'PASS')})
    execute(state,r,10000)
    binmap,cummap=record(state,10000),record(state,10000,'cum')
    assert binmap and cummap
    assert binmap['window']==dict(kind='bin',start_s=9000.,stop_s=10000.,met_start=T0+9000,met_stop=T0+10000)
    assert cummap['window']['kind']=='cumulative' and cummap['window']['start_s']==0
    page=Path(binmap['record_path']).with_name('index.html').read_text()
    assert 'bin [9000, 10000] s since T0' in page and 'record.json' in page
    base=products.event_root(state.data,'gcn:test');index=(base/'index.html').read_text()
    assert 'cumulative [0, 10000]' in index and '>1e-08</a>' in index
    history=json.loads((base/'history.json').read_text())
    point=next(x for x in history['rows'] if x['current'] and x['role']=='bin' and x['t_k']==10000)
    assert (base/point['position_page']).is_file()
    assert point['position_page'] in (base/'lightcurve.svg').read_text()
    assert not Path(point['position_record_path']).is_absolute()
    # A relocated scratch tree retains every relative map/point link.
    import shutil
    moved=state.data.parent/'relocated';shutil.copytree(state.data,moved)
    from engine.r5_state import R5State
    products.render(moved,R5State(moved),'gcn:test',plot=False)
    from html.parser import HTMLParser
    class Links(HTMLParser):
        def handle_starttag(self,tag,attrs):
            for key,value in attrs:
                if key in ('href','src'):
                    from urllib.parse import urlsplit,unquote
                    url=urlsplit(value)
                    if url.scheme:
                        assert url.scheme in ('https','http')
                        continue
                    target=self.base/unquote(url.path)
                    assert target.exists(),value
                    if url.fragment:assert 'id="'+url.fragment+'"' in target.read_text(),value
    for path in products.event_root(moved,'gcn:test').rglob('*.html'):
        parser=Links();parser.base=path.parent;parser.feed(path.read_text())


def test_T5_measurements_plans_and_retries_unchanged(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,{(10000,'bin'):(4.,'PASS')})
    for row in state.items():state.replan(row)
    before={i['id']:i['plan'] for i in state.items()}
    execute(state,r,10000)
    records=[record(state,10000,role,'SUMMARY') for role in ('bin','cum')]
    counts=list(s.calls)
    row=next(i for i in state.items() if i['t_k']==10000)
    state.update(row['id'],phase='PROVISIONAL')  # retry the same acquisition, before FINAL refetch
    execute(state,r,10000)
    assert s.calls==counts==[(10000,'bin'),(10000,'cum')]
    assert [record(state,10000,role,'SUMMARY')['numbers'] for role in ('bin','cum')]==[x['numbers'] for x in records]
    assert {i['id']:i['plan'] for i in state.items()}==before
    assert not any(i['rerun_pending'] for i in state.items())
    assert record(state,10000) and record(state,10000,'cum')
    assert len([x for x in s.maps if x[1]=='POSITION'])==2


def test_T6_shared_lock_distinct_paths_and_retention(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,{(10000,'bin'):(4.,'PASS')});s.lock=r.lock_path
    row=execute(state,r,10000)
    maps=[x for x in s.maps if x[1]=='POSITION']
    assert len(maps)==2 and len({x[2] for x in maps})==2 and len({x[3] for x in maps})==2
    a,b=record(state,10000),record(state,10000,'cum')
    assert a['logical_id']!=b['logical_id'] and a['record_path']!=b['record_path'] and a['fingerprint']!=b['fingerprint']
    from engine.r5_safety import products_verified
    assert products_verified(state.data,row)
    products.retire(state.data,'gcn:test',10000,'POSITION',role='bin')
    assert not products_verified(state.data,row)
    with r.lock_path.open('a') as f:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)


@pytest.mark.parametrize('exclusive',[False,True])
def test_V_P2_01_invalid_preflight_preserves_active_heartbeat(tmp_path,monkeypatch,exclusive):
    from engine.r5_daemon import daemon
    from engine.r5_parallel import daemon_lock
    data=tmp_path/'data';heart=data/'state/daemon_heartbeat.json';heart.parent.mkdir(parents=True)
    sentinel=b'{"active":true}\n';heart.write_bytes(sentinel)
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    with daemon_lock(data,exclusive=exclusive):assert daemon(data,workers=0,once=True)==78
    assert heart.read_bytes()==sentinel
    rows=[json.loads(x) for x in (data/'logs/daemon_refusals.jsonl').read_text().splitlines()]
    assert len(rows)==1 and rows[0]['workers']==0 and rows[0]['configuration_error'] and rows[0]['pid']==os.getpid()


from engine.tests.parallel_stubs import Factory as BaseFactory,Stages as BaseStages


class ParallelMaps(BaseStages):
    def measure(self,*args,**kwargs):
        return dict(super().measure(*args,**kwargs),TS_g2=4.)

    def product(self,product,event,run,out,summary,*,lock_held):
        from engine.tests.parallel_stubs import record as log
        assert lock_held
        lock=Path(self.log).with_name('fermitools.lock')
        with lock.open('a') as f:
            try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:pass
            else:raise AssertionError('product escaped the shared Fermitools lock')
            fcntl.flock(f,fcntl.LOCK_SH|fcntl.LOCK_NB)
        out.mkdir(parents=True,exist_ok=False)
        path=out/'map.txt';path.write_text(str(run))
        log(Path(self.log).with_name('maps.jsonl'),oid=event['orcus_id'],tk=int(event['window'].split(':')[1]),product=product,out=str(out))
        return dict(peak_TS=8.,localized=False),[file_record(path)]


class MapFactory(BaseFactory):
    def __call__(self,data,stop):
        runner=super().__call__(data,stop)
        runner.stages=ParallelMaps(self.bundle,self.log,self.seconds)
        return runner


def test_T6_eight_workers_preserve_per_event_order(tmp_path,toy_repo,monkeypatch):
    from engine.tests.test_r5_parallel import scenario,run,intervals,item_spans
    from engine.tests.parallel_stubs import rows
    from engine.r5_parallel import FixedClock
    from engine.rubinlat_run import LATENCY_S
    state=scenario(tmp_path,events=8)
    factory=MapFactory(toy_repo,tmp_path/'bundle.json',tmp_path/'log.jsonl',tmp_path/'fermitools.lock',
                       FixedClock(wall_from_met(T0+2000+LATENCY_S)),seconds=.03)
    assert run(state,factory,8,monkeypatch)==0
    assert all(i['state']!='running' for i in state.items())
    spans,_=intervals(tmp_path/'log.jsonl');times=item_spans(spans)
    for n in range(8):
        oid=f'gcn:p{n}'
        assert times[oid,1000][1]<=times[oid,2000][0]
        for tk in (1000,2000):
            assert products.current(state.data,oid,tk,'bin','POSITION') is not None
    maps=[r for r in rows(tmp_path/'maps.jsonl') if r['product']=='POSITION']
    assert len(maps)==16 and len({m['out'] for m in maps})==16


def test_T2_no_exposure_mark_records_unavailable_map(tmp_path,toy_repo):
    state=state_target(tmp_path)
    b=prepared(tmp_path/'b',bundle(tmp_path/'raw',stop=T0+20000,zero=slice(None)))
    s=MapStages(b);r=R5Runner(toy_repo,state,stages=s,autofix=NoAgent(),clock=lambda:wall_from_met(T0+500000))
    execute(state,r,10000)
    pos=record(state,10000,'cum')
    assert pos is not None and pos['outcome']=='no_exposure' and pos['files']==[]
    assert pos['window']['start_s']==0 and pos['window']['stop_s']==10000
    assert s.calls==[] and s.maps==[]


def test_T1_corrected_QC_withdraws_only_bin_map(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,{(10000,'bin'):(4.,'PASS')})
    row=execute(state,r,10000);old=record(state,10000);assert old
    old_bytes=Path(old['record_path']).read_bytes()
    s.values[10000,'bin']=(6.,'FAIL');r.startup_stamp=dict(r.startup_stamp,dep_set_sha='corrected-delivery-test')
    state.update(row['id'],phase='PROVISIONAL')
    execute(state,r,10000)
    assert record(state,10000) is None and record(state,10000,'cum') is not None
    assert Path(old['record_path']).read_bytes()==old_bytes
    assert 'bin:POSITION' not in state.get(row['id'])['result']['required_products']


def test_T5_FINAL_promotes_both_maps_without_measurement_reruns(tmp_path,toy_repo):
    state,r,s=fixture(tmp_path,toy_repo,{(10000,'bin'):(4.,'PASS')},stop=400000)
    row=execute(state,r,10000)
    old=[record(state,10000,role) for role in ('bin','cum')];assert all(old)
    calls=list(s.calls);maps=list(s.maps)
    s.b['evidence'].update(full_window_refetch=True,ft2_refetched_met=T0+400000,provisional_query_url='offline://earlier-query')
    execute(state,r,10000)
    assert state.get(row['id'])['finality']=='FINAL' and s.calls==calls and s.maps==maps
    for role,prior in zip(('bin','cum'),old):
        new=record(state,10000,role)
        assert new['finality']=='FINAL' and new['revision']==prior['revision']+1
        assert new['window']==prior['window'] and new['numbers']==prior['numbers']
