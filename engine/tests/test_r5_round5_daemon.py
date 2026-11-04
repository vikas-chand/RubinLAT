"""Round-5 daemon/provenance regressions derived from wf_r3/daemon repros."""
import json
import math
import os
from pathlib import Path
from types import SimpleNamespace
import pytest
from engine import r5_daemon as d, r5_products as products
from engine.r5_identity import code_stamp
from engine.pipeline_common import write_json
from engine.tests.test_r5 import target, state_target, MockOrcus, T0
from engine.tests.test_r5_round3 import published


def test_daemon_1_policy_reread_saved_environment_explicit(tmp_path,monkeypatch,toy_repo):
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    state=d.initialize(tmp_path/'data');clock=[0.];cycles=[]
    original=d.reconcile
    def reconcile(state,policies,*a,**kw):
        out=original(state,policies,*a,**kw)
        cycles.append(d.policy_config(state.data,policies,persist=False))
        if len(cycles)==1:
            p=state.data/'state/r5_policies.json';saved=json.loads(p.read_text());saved['unmapped stream']='10 d floor';write_json(p,saved)
            monkeypatch.setenv('RUBINLAT_R5_POLICIES','{"no_bracket":"10 d floor"}')
        if len(cycles)==2:monkeypatch.delenv('RUBINLAT_R5_POLICIES')
        return out
    monkeypatch.setattr(d,'reconcile',reconcile)
    runner=SimpleNamespace(repo=toy_repo,startup_stamp=code_stamp(toy_repo),run=lambda **kw:{'claimed':0})
    assert d.daemon(state.data,interval=1,client=MockOrcus(),runner_factory=lambda *a:runner,
        clock=lambda:clock[0],monotonic=lambda:clock[0],sleep=lambda s:clock.__setitem__(0,clock[0]+s),
        stop=lambda:len(cycles)==3,policies={'unmapped class':'365 d generic ladder'})==0
    assert [v['unmapped stream'] for v in cycles]==['hold','10 d floor','10 d floor']
    assert [v['no_bracket'] for v in cycles]==['hold','10 d floor','hold']
    assert all(v['unmapped class']=='365 d generic ladder' for v in cycles)
    saved=json.loads((state.data/'state/r5_policies.json').read_text())
    assert 'no_bracket' not in saved and saved['unmapped stream']=='10 d floor'
    assert json.loads((state.data/'state/daemon_heartbeat.json').read_text())['policies']==cycles[-1]


def test_daemon_2_gcn_and_source_round_robin(tmp_path):
    state=d.initialize(tmp_path/'data');mono=[0.];covered=[];gcn=[]
    from engine.connector import AlertTarget
    class Client:
        def list_gcn_events(self):gcn.append(True);mono[0]+=1;return []
        def list_sources(self,*a):mono[0]+=1;return [{'id':str(i)} for i in range(8)]
        def get_source(self,oid):mono[0]+=2;return {'id':oid}
        def photometry(self,oid):mono[0]+=2;return []
        def source_target(self,oid,**kw):covered.append(oid);return target(oid,'source','SN II')
    for _ in range(4):
        out=d.poll_registry(state,Client(),deadline=mono[0]+10,monotonic=lambda:mono[0])
        assert out['counts']['gcn_polled']==1
    assert len(gcn)==4 and set(covered)=={str(i) for i in range(8)}


@pytest.mark.parametrize('component',['catalog','diffuse','caldb','fermitools'])
def test_daemon_3_environment_identity_bounded_P3(tmp_path,toy_repo,monkeypatch,component):
    prefix=tmp_path/'env';meta=prefix/'conda-meta';meta.mkdir(parents=True)
    version=meta/'fermitools-1.json';write_json(version,dict(name='fermitools',version='1',build='a'))
    cat=tmp_path/'catalog.fits';cat.write_bytes(b'catalog1')
    diffuse=prefix/'share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits';diffuse.parent.mkdir(parents=True);diffuse.write_bytes(b'gal1')
    caldb=prefix/'share/fermitools/data/caldb/caldb.indx';caldb.parent.mkdir(parents=True);caldb.write_bytes(b'cal1')
    monkeypatch.setenv('RUBINLAT_CONDA_PREFIX',str(prefix));monkeypatch.setenv('RUBINLAT_FGL',str(cat))
    old=code_stamp(toy_repo);state=state_target(tmp_path)
    for item in state.items():
        products.publish(state.data,{'orcus_id':item['orcus_id']},item['plan'],'bin','SUMMARY',{'outcome':'ok'},
            evidence={},inputs=[],science_digest='s',stamp=old,finality='FINAL')
        state.update(item['id'],'done',finality='FINAL',phase='FINAL')
    if component=='fermitools':write_json(version,dict(name='fermitools',version='2',build='b'))
    else:{'catalog':cat,'diffuse':diffuse,'caldb':caldb}[component].write_bytes(b'changed')
    new=code_stamp(toy_repo)
    assert new['dep_set_sha']!=old['dep_set_sha'] and new['runtime_sha']!=old['runtime_sha']
    assert d.refresh_code(state,now=0,stamp=new)==8
    assert sum(i['rerun_pending'] for i in state.items())==8
    assert all(i['finality']=='FINAL' for i in state.items())
    rec=products.current(state.data,state.items()[0]['orcus_id'],1000,'bin')
    assert rec['code']['environment']==old['environment']


def test_daemon_4_operational_doc_change_only_restarts(toy_repo):
    p=toy_repo/'engine/askpi.py';p.write_text('"""Approval receipts."""\n')
    before=code_stamp(toy_repo);p.write_text('"""Approval receipt documentation."""\n');after=code_stamp(toy_repo)
    assert before['dep_set_sha']==after['dep_set_sha'] and before['runtime_sha']!=after['runtime_sha']


@pytest.mark.parametrize('case',['monkeypatch','constant','early_return','live_concat','exit_mapping'])
def test_daemon_5_autofix_holds_behavior(toy_repo,case):
    from engine.r5_autofix import protected_edit
    root=Path(__file__).parents[1]
    name='ledger.py' if case in ('monkeypatch','constant') else 'rubinlat_orcus.py'
    before=(root/name).read_text()
    after={'monkeypatch':lambda s:s+'\nLedger.connect = lambda self: None\n',
           'constant':lambda s:s.replace("'held', 'held_config')","'held')"),
           'early_return':lambda s:s.replace('    args = parser.parse_args(argv)',"    if 'daemon' in (argv or []): return 0\n    args = parser.parse_args(argv)"),
           'live_concat':lambda s:s.replace('    args = parser.parse_args(argv)',"    argv = list(argv or []) + ['--li'+'ve']\n    args = parser.parse_args(argv)"),
           'exit_mapping':lambda s:s.replace('sys.exit(main())','main(); sys.exit(0)')}[case](before)
    assert after!=before and protected_edit('engine/'+name,before,after)


@pytest.mark.parametrize('key,value',[('RUBINLAT_R5_MIN_FREE_GB','50GB'),('RUBINLAT_R5_MIN_FREE_GB',''),
    ('RUBINLAT_AUTOFIX_COMMAND','broken'),('RUBINLAT_AUTOFIX_COMMAND','[]'),('RUBINLAT_R5_POLICIES','{')])
def test_daemon_6_disk_5_configuration_before_poll(tmp_path,monkeypatch,key,value):
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]');monkeypatch.setenv(key,value)
    class NoPoll:
        def list_sources(self,*a):pytest.fail('poll before validation')
        def list_gcn_events(self):pytest.fail('poll before validation')
    assert d.daemon(tmp_path,once=True,client=NoPoll())==78
    assert json.loads((tmp_path/'state/daemon_heartbeat.json').read_text())['configuration_error']
    assert not (tmp_path/'state/ledger.sqlite3').exists()


def test_daemon_6_real_missing_credentials(tmp_path,monkeypatch):
    monkeypatch.setenv('RUBINLAT_ENV_FILE',str(tmp_path/'missing.env'));monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    assert d.daemon(tmp_path,once=True)==78
    assert json.loads((tmp_path/'state/daemon_heartbeat.json').read_text())['configuration_error']
    assert not (tmp_path/'state/ledger.sqlite3').exists()


def test_daemon_7_zero_TTL_no_cache_write(tmp_path):
    from engine.orcus import OrcusClient
    client=OrcusClient('fixture',data=tmp_path,cache_ttl=0,get=lambda *a,**k:SimpleNamespace(status_code=200,headers={},json=lambda:{'data':{'id':1}}))
    assert client._get('/api/source',cache=True)=={'id':1}
    assert not (tmp_path/'cache').exists()


@pytest.mark.parametrize('interval',[float('nan'),float('inf'),-1.,0.])
def test_daemon_8_nonfinite_interval(tmp_path,monkeypatch,interval):
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    assert d.daemon(tmp_path,interval=interval,client=MockOrcus(),once=True)==78
    assert json.loads((tmp_path/'state/daemon_heartbeat.json').read_text())['configuration_error']


@pytest.mark.parametrize('area',['r5_data','r5_runs'])
def test_deletion_2_deletion_4_symlink_configuration_error(tmp_path,monkeypatch,area):
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    data=tmp_path/'data';data.mkdir();outside=tmp_path/'outside';outside.mkdir();(data/area).symlink_to(outside,target_is_directory=True)
    assert d.daemon(data,client=MockOrcus(),once=True)==78
    assert json.loads((data/'state/daemon_heartbeat.json').read_text())['configuration_error']
    assert list(outside.iterdir())==[] and not (data/'state/ledger.sqlite3').exists()
