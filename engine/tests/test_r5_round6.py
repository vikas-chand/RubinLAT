"""Round-6 review/PI regressions; adapter tests never import a Fermitools kernel."""
import copy
import json
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
from astropy.io import fits
from engine import r5_daemon as d, r5_products as products
from engine.pipeline_common import write_json
from engine.r5_policy import POLICIES,recipe,checkpoint_plan,anchor_for,wall_from_met,valid_policies
from engine.r5_data import visibility,sun_separation
from engine.r5_runner import R5Runner
from engine.r5_recipes import measurement,prepare
from engine.tests.test_r5 import T0,target,state_target,prepared,bundle,MockStages,MockOrcus,NoAgent

ROOT=Path(__file__).resolve().parents[2]


def with_sun(path,ras,decs=None):
    with fits.open(path,mode='update') as h:
        rows=h['SC_DATA'].data;n=len(rows)
        cols=h['SC_DATA'].columns+fits.ColDefs([
            fits.Column(name='RA_SUN',format='D',array=np.broadcast_to(ras,n)),
            fits.Column(name='DEC_SUN',format='D',array=np.broadcast_to(0. if decs is None else decs,n))])
        h['SC_DATA']=fits.BinTableHDU.from_columns(cols,name='SC_DATA')


@pytest.mark.parametrize('command',['schedule','daemon'])
@pytest.mark.parametrize('catalog',['missing','invalid'])
def test_R5_1_live_catalog_error_exit_and_heartbeat(tmp_path,monkeypatch,command,catalog):
    root=tmp_path/'data';cat=tmp_path/'catalog.fits'
    if catalog=='invalid':cat.write_text('not FITS')
    monkeypatch.setenv('RUBINLAT_FGL',str(cat));monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    monkeypatch.setenv('RUBINLAT_ENV_FILE',str(tmp_path/'absent.env'))
    out=subprocess.run([sys.executable,'-m','engine.rubinlat_orcus',command,'--live']+
                       (['--once'] if command=='daemon' else []),cwd=ROOT,capture_output=True,text=True)
    assert out.returncode==78,(out.stdout,out.stderr)
    heartbeat=root/'state/daemon_heartbeat.json'
    assert heartbeat.exists(),'missing configuration_error heartbeat'
    assert json.loads(heartbeat.read_text())['configuration_error']
    assert 'catalog' in json.loads(heartbeat.read_text())['last_error'].lower()
    assert not (root/'state/ledger.sqlite3').exists()


def test_R5_1_plist_catalog_explicit():
    env=plistlib.loads((ROOT/'ops/org.rubinlat.daemon.plist').read_bytes())['EnvironmentVariables']
    assert env.get('RUBINLAT_FGL')=='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'


def test_R5_2_only_explicit_saved_default_evolves_and_legacy_is_explicit(tmp_path,monkeypatch):
    path=tmp_path/'state/r5_policies.json'
    assert d.policy_config(tmp_path)['sun_flag_deg']==25
    assert json.loads(path.read_text())=={}
    monkeypatch.setitem(d.POLICIES,'sun_flag_deg',30.)
    assert d.policy_config(tmp_path)['sun_flag_deg']==30
    monkeypatch.setenv('RUBINLAT_R5_POLICIES','{"sun_flag_deg":40}')
    assert d.policy_config(tmp_path,{'sun_flag_deg':50})['sun_flag_deg']==50
    assert json.loads(path.read_text())=={'sun_flag_deg':50}
    monkeypatch.delenv('RUBINLAT_R5_POLICIES')
    write_json(path,{'sun_flag_deg':25.,'no_bracket':'hold'})
    assert d.policy_config(tmp_path)['sun_flag_deg']==25
    assert json.loads(path.read_text())=={'sun_flag_deg':25.,'no_bracket':'hold'}


def test_R5_3_cli_policy_reaches_runner_record(tmp_path,monkeypatch,toy_repo):
    from engine.rubinlat_orcus import main
    state=state_target(tmp_path);b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw'))
    with_sun(b['ft2'],30.,20.)
    write_json(state.data/'state/r5_policies.json',{'sun_flag_deg':5.})
    monkeypatch.setenv('RUBINLAT_R5_POLICIES','{"sun_flag_deg":10}')
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    runner=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),
                    clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'fermi.lock')
    original=d.daemon
    def daemon(data,**kw):
        return original(data,**kw,client=MockOrcus(),runner_factory=lambda *a:runner,clock=runner.clock)
    monkeypatch.setattr(d,'daemon',daemon)
    # Test the actual daemon API as well as CLI forwarding; the former exposes
    # the round-5 runner's environment-over-CLI precedence defect.
    assert original(state.data,once=True,max_per_cycle=1,client=MockOrcus(),
        runner_factory=lambda *a:runner,clock=runner.clock,policies={'sun_flag_deg':40.})==0
    record=products.current(state.data,'gcn:test',1000,'bin')
    assert record and record['numbers']['sun_flag_deg']==40
    assert record['numbers']['sun_warning']
    assert record['interval']['recipe']['settings']['sun_flag_deg']==40
    assert main(['daemon','--once','--max-per-cycle','0','--sun-flag-deg','40','--sun-cut-deg','35'])==0
    assert runner.effective_policies['sun_cut_deg']==35
    item=next(i for i in state.items() if i['t_k']==200000)
    plan=state.replan(item,policies=runner.effective_policies)['plan']
    assert plan['windows']['cum']['recipe']['settings']['sun_cut_deg']==35


@pytest.mark.parametrize('value',[-1,181,float('nan'),float('inf'),True,'25'])
def test_P1_sun_policy_validation(value):
    assert 'sun_cut_deg' in POLICIES
    assert not valid_policies({'sun_cut_deg':value})


def test_P1_medium_cut_weights_and_short_uncut(tmp_path):
    b=bundle(tmp_path/'raw',stop=T0+3000)
    with_sun(b['sc_files'][0],[10,90,180])
    # Source at (0,0); SCZ within 65 degrees throughout. A partial first GTI.
    with fits.open(b['ph_files'][0],mode='update') as h:h['GTI'].data['START'][0]=T0+500
    w=dict(met_start=T0,met_stop=T0+3000,recipe=recipe(200000))
    r=visibility(b['sc_files'][0],w,0,0,b['ph_files'])
    assert r['livetime']==pytest.approx(2000)
    assert r['sun_cut_livetime_s']==pytest.approx(500)
    assert r['sun_cut_fraction']==pytest.approx(.2)
    sun=sun_separation(b['sc_files'][0],w,0,0,b['ph_files'])
    assert sun['sun_min_deg']==pytest.approx(10)
    assert sun['sun_mean_deg']==pytest.approx((10*500+90*1000+180*1000)/2500)
    for duration in (1000,):
        w['recipe']=recipe(duration);r=visibility(b['sc_files'][0],w,0,0,b['ph_files'])
        assert r['livetime']==2500 and r['sun_cut_livetime_s']==0 and r['sun_cut_deg'] is None


def test_P1_real_adapter_filter_and_excluded_short_circuit(tmp_path,monkeypatch):
    b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw'))
    with_sun(b['ft2'],10.,20.)
    plan=checkpoint_plan(anchor_for(target(),'s'),200000,0,1)
    calls=[]
    def execute(name,**kw):
        calls.append((name,kw))
        assert name in ('gtselect','gtmktime'),'excluded Sun must stop before exposure/fit'
        shutil.copyfile(b['ph_files'][0],kw['outfile'])
    run=tmp_path/'run'
    meta=prepare(run,'target',plan,plan['windows']['cum'],b,lock_held=True,execute=execute)
    assert meta['status']=='excluded_sun'
    assert 'ANGSEP(RA_SUN,DEC_SUN,10,20)>25' in calls[1][1]['filter']
    r=measurement(run,{},plan['windows']['cum'],0,fit=lambda *a,**k:pytest.fail('fit after exclusion'))
    assert r['outcome']=='excluded_sun' and all(r[k] is None for k in ('TS_g2','photon_flux','ul95_profile'))


def test_P1_runner_final_recomputes_exclusion_and_page(tmp_path,toy_repo):
    state=state_target(tmp_path);b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+600000))
    with_sun(b['ft2'],100.,20.)
    stages=MockStages(b);runner=R5Runner(toy_repo,state,stages=stages,autofix=NoAgent(),
        clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'fermi.lock')
    item=next(i for i in state.items() if i['t_k']==200000)
    runner.one(item)
    prior=products.current(state.data,item['orcus_id'],200000,'cum');assert prior['outcome']=='ok'
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['RA_SUN']=10
    b['evidence'].update(ft2_refetched_met=T0+600000,full_window_refetch=True,provisional_query_url='old')
    runner.one(state.get(item['id']))
    r=products.current(state.data,item['orcus_id'],200000,'cum')
    assert r['finality']=='FINAL' and r['outcome']=='excluded_sun'
    assert r['numbers']['sun_cut_fraction']==1 and r['numbers']['sun_min_deg']==pytest.approx(0)
    assert r['run_dir'] is None and r['numbers']['ul95_profile'] is None
    assert products.current(state.data,item['orcus_id'],200000,'cum','IMAGE') is None
    page=Path(products.render(state.data,state,item['orcus_id'],plot=False)).read_text()
    assert 'excluded: Sun' in page and 'within 25°' in page and '100.00%' in page
    assert json.loads(Path(prior['record_path']).read_text())['outcome']=='ok'


def test_P1_recipe_change_bounded_P3_preserves_FINAL(tmp_path):
    state=state_target(tmp_path)
    for item in state.items():
        products.publish(state.data,{'orcus_id':item['orcus_id']},item['plan'],'bin','SUMMARY',{'outcome':'ok'},
            evidence={},inputs=[],science_digest='s',stamp={'dep_set_sha':'same'},finality='FINAL')
        state.update(item['id'],'done',finality='FINAL',phase='FINAL')
    assert d.refresh_code(state,now=0,stamp={'dep_set_sha':'same'},policies={'sun_cut_deg':30,'sun_flag_deg':30})==8
    assert sum(i['rerun_pending'] for i in state.items())==8
    assert all(i['finality']=='FINAL' for i in state.items())


@pytest.mark.parametrize('ts',[9.999,10.,15.])
def test_P2_LONG_real_adapter_threshold_and_isolated_XML(tmp_path,ts):
    b=bundle(tmp_path/'run',count=1);run=tmp_path/'run';shutil.copyfile(b['ph_files'][0],run/'gtmktime.fits')
    calls=[]
    def fit(wd,name,*,out,free_index,**kw):
        calls.append((Path(out),free_index));(Path(out)/'model_g2.xml').write_text('refit' if free_index else 'original')
        if free_index:(Path(out)/'model_free.xml').write_text('free')
        return dict(TS_g2=ts,TS_free=20. if free_index else None,gamma=2.3 if free_index else 2.,
                    gamma_err=.2 if free_index else None,gamma_fixed=not free_index,fit_qc={'status':'PASS'})
    r=measurement(run,{'source_name':'target'},{'recipe':recipe(3000000)},100,fit=fit,exposure=200)
    assert r.get('free_index_refit_requested')==(ts>=10)
    assert len(calls)==1+int(ts>=10)
    assert (run/'model_g2.xml').read_text()=='original'
    if ts>=10:
        assert calls[-1]==(run/'index_refit',True) and (run/'model_free.xml').read_text()=='free'
        assert r['TS_free']==20 and r['gamma']==2.3 and r['gamma_err']==.2
        assert r['model_g2_sha256_before_refit']==r['model_g2_sha256_after_refit']


def test_R5_3_medium_CLI_cut_reaches_record(tmp_path,monkeypatch,toy_repo):
    from engine.rubinlat_orcus import main
    state=state_target(tmp_path)
    for i in state.items():
        if i['t_k']!=200000:state.update(i['id'],'done',finality='FINAL')
    b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+600000))
    with_sun(b['ft2'],30.,20.)  # 18.78 deg from target: cut at 25, kept at 15.
    write_json(state.data/'state/r5_policies.json',{'sun_cut_deg':30.})
    monkeypatch.setenv('RUBINLAT_R5_POLICIES','{"sun_cut_deg":25}')
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND','["/usr/bin/true"]')
    runner=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),
        clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'fermi.lock')
    original=d.daemon
    monkeypatch.setattr(d,'daemon',lambda data,**kw:original(data,**kw,client=MockOrcus(),
        runner_factory=lambda *a:runner,clock=runner.clock))
    assert main(['daemon','--once','--max-per-cycle','1','--sun-cut-deg','15','--sun-flag-deg','40'])==0
    record=products.current(state.data,'gcn:test',200000,'cum')
    assert record and record['outcome']=='ok'
    assert record['numbers']['sun_cut_deg']==15 and record['numbers']['sun_cut_livetime_s']==0
    assert record['numbers']['sun_flag_deg']==40 and record['numbers']['sun_warning']
    assert record['interval']['recipe']['settings']['sun_cut_deg']==15


def test_P1_all_cut_fractional_livetime_is_exactly_zero(tmp_path):
    b=bundle(tmp_path/'raw',zero=slice(None,None,3));with_sun(b['sc_files'][0],10.,20.)
    with fits.open(b['sc_files'][0],mode='update') as h:
        h['SC_DATA'].data['LIVETIME']=np.random.default_rng(42).uniform(0,1000,len(h['SC_DATA'].data))
    w=dict(met_start=T0,met_stop=T0+400000,recipe=recipe(400000))
    r=visibility(b['sc_files'][0],w,10,20,b['ph_files'])
    assert r['status']=='excluded_sun' and r['livetime']==0 and r['sun_cut_fraction']==1
