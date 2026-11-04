"""PI P5/P6/P7 and independent-verifier R9V-2/R9V-3 regressions."""
import copy
import importlib
import json
import shutil
from pathlib import Path
import numpy as np
import pytest
from astropy.io import fits
from astropy.wcs import WCS
from engine import r5_policy,r5_data,r5_products as products
from engine.tests.test_r5 import target,state_target,bundle,prepared,T0,MockStages,NoAgent
from engine.tests.test_r5_round9 import add_position
from engine.tests.test_r5_round6 import with_sun


def qc_module():return importlib.import_module('engine.r5_qc')
def neighbours():return importlib.import_module('engine.r5_neighbours')
def q(value=.01002,error=.012,min=.01,max=100,source='IsoDiffuse',param='Normalization'):
    return dict(status='PASS',free_params=[dict(source=source,param=param,value=value,error=error,min=min,max=max,at_bound=False)],nuisance_at_bound=[],bad_errors=[],covariance_available=True)


@pytest.mark.parametrize('duration',[1000,100000,864000,3000000])
def test_P5_moon15_no_cut_and_Sun25(duration):
    p=r5_policy.recipe(duration)['settings']
    assert p['moon_flag_deg']==15. and 'moon_cut_deg' not in p
    assert p['sun_cut_deg']==(None if duration<=100000 else 25.)
    assert r5_policy.recipe(duration,{'moon_flag_deg':8})['settings']['moon_flag_deg']==8


def test_P6_R9V_2_round9_near_floor_values():
    # R9V outputs/v4_table.csv A_70_100_1, rounded value requested by brief.
    out=qc_module().rescore(q(value=.01002,error=.0035923777970343503),'target')
    assert out['status']=='FAIL' and out['free_params'][0]['at_bound_rules']==['lower_1sigma']
    assert out['nuisance_at_bound']==['IsoDiffuse:Normalization']


@pytest.mark.parametrize('error',[None,float('nan'),float('inf'),0.,-1.])
def test_P6_unreliable_error_fails_closed(error):
    out=qc_module().rescore(q(value=50.,error=error),'target')
    assert out['status']=='FAIL' and out['free_params'][0]['at_bound_rules']==['error_unreliable']


@pytest.mark.parametrize('value,error,expected,rules',[(.01,.001,'FAIL',['lower_relative','lower_1sigma']),
    (99.,1.,'FAIL',['upper_1sigma']),(50.,.1,'PASS',[])])
def test_P6_relative_or_one_sigma_inclusive(value,error,expected,rules):
    out=qc_module().rescore(q(value=value,error=error),'target')
    assert out['status']==expected and out['free_params'][0]['at_bound_rules']==rules


def test_P6_only_target_Prefactor_lower_exempt():
    m=qc_module()
    out=m.rescore(q(value=.1,min=0,error=1,source='target',param='Prefactor'),'target')
    assert out['status']=='PASS' and out['free_params'][0]['bound_exempt']
    for override in ({'value':99.5},{'param':'Index'},{'source':'4FGL neighbour'},{'error':None}):
        args=dict(value=.1,min=0,error=1,source='target',param='Prefactor');args.update(override)
        assert m.rescore(q(**args),'target')['status']=='FAIL'


@pytest.mark.parametrize('duration',[1000,864000,3000000])
def test_P6_every_recipe_fixed_and_free_QC_adapter(tmp_path,duration):
    from engine.r5_recipes import measurement
    b=bundle(tmp_path/'run',count=1);wd=tmp_path/'run';shutil.copyfile(b['ph_files'][0],wd/'gtmktime.fits')
    calls=[]
    def fit(*a,**kw):
        calls.append(kw)
        return dict(TS_g2=25.,photon_flux=1e-8,ul95_profile=2e-8,fit_status=0,fit_qc=q(),free_fit_qc=q(),TS_free=30.)
    n=measurement(wd,dict(source_name='target',ra=10,dec=20),{'recipe':r5_policy.recipe(duration)},10.,fit=fit,exposure=100.)
    assert n['fit_qc']['status']==n['free_fit_qc']['status']=='FAIL'
    assert n['display']=='QC_FAIL' and n['outcome']=='fit_failed'
    assert n['TS_g2']==25. and n['photon_flux']==1e-8 and n['ul95_profile']==2e-8
    assert len(calls)==(1 if duration<=100000 else 2)


@pytest.mark.parametrize('key,value',[('EQUINOX',1950.),('RADECSYS','FK4'),('RADESYS','FK4'),
    ('TIMESYS','UTC'),('TIMEREF','SOLARSYSTEM'),('MJDREFI',51000.),('MJDREFF',.1),('MJDREF',51000.),
    ('TIMEUNIT','d'),('TIMEZERO',1),('SC_POSITION','km')])
def test_R9V_3_mixed_metadata_rejected_no_output(tmp_path,key,value):
    a=bundle(tmp_path/'a',start=T0,stop=T0+1000)['sc_files'][0]
    b=bundle(tmp_path/'b',start=T0+1000,stop=T0+2000)['sc_files'][0]
    add_position(a);add_position(b)
    with fits.open(b,mode='update') as h:
        if key=='SC_POSITION':h['SC_DATA'].header['TUNIT'+str(h['SC_DATA'].columns.names.index(key)+1)]=value
        else:h['SC_DATA'].header[key]=value
    dest=tmp_path/'joined.fits'
    with pytest.raises((r5_data.DataConflict,__import__('engine.pipeline_common',fromlist=['ConfigError']).ConfigError),match='metadata|RADESYS'):
        r5_data.join_spacecraft([a,b],dest)
    assert not dest.exists() and not list(tmp_path.glob('joined.fits.*'))
    # Consistent native-style defaults and decoded position column still join.
    with fits.open(b,mode='update') as h:
        if key=='SC_POSITION':h['SC_DATA'].header['TUNIT'+str(h['SC_DATA'].columns.names.index(key)+1)]='m'
        else:del h['SC_DATA'].header[key]
    r5_data.join_spacecraft([a,b],dest)
    with fits.open(dest) as h:assert len(h['SC_DATA'].data)==2


def test_R9V_3_primary_header_inheritance(tmp_path):
    paths=[bundle(tmp_path/str(i),start=T0+1000*i,stop=T0+1000*(i+1))['sc_files'][0] for i in range(2)]
    for p in paths:add_position(p)
    with fits.open(paths[1],mode='update') as h:h[0].header['TIMEREF']='SOLARSYSTEM'
    with pytest.raises(r5_data.DataConflict,match='timeref'):r5_data.join_spacecraft(paths,tmp_path/'bad.fits')


def catalog(path):
    names=['bright','variable','quiet','outside','edge']
    cols=[fits.Column(name='Source_Name',format='20A',array=names),
        fits.Column(name='RAJ2000',format='D',array=[10.,11.,12.,16.,14.8]),
        fits.Column(name='DEJ2000',format='D',array=[20.]*5),
        fits.Column(name='Flux1000',format='D',array=[10.,1.,2.,20.,12.]),
        fits.Column(name='Variability_Index',format='D',array=[0.,31.,0.,40.,0.])]
    t=fits.BinTableHDU.from_columns(cols,name='LAT_Point_Source_Catalog');t.header['VARMIN']=30.;t.header['VERSION']='test'
    fits.HDUList([fits.PrimaryHDU(),t]).writeto(path);return path


def inputs(tmp_path):
    cat=catalog(tmp_path/'cat.fits');w=WCS(naxis=2);w.wcs.crpix=[50.5,50.5];w.wcs.cdelt=[-.1,.1];w.wcs.crval=[10,20];w.wcs.ctype=['RA---STG','DEC--STG']
    eb=fits.BinTableHDU.from_columns([fits.Column(name='E_MIN',format='D',unit='keV',array=[1e6,1e7])],name='EBOUNDS')
    cube=tmp_path/'cube.fits';fits.HDUList([fits.PrimaryHDU(np.full((2,100,100),.01),header=w.to_header()),eb]).writeto(cube)
    ev=tmp_path/'events.npz';np.savez(ev,ra=np.full(50,10.),dec=np.full(50,20.),energy=np.full(50,1500.))
    return cat,cube,ev


def test_P7_catalog_own_threshold_and_selection(tmp_path):
    out=neighbours().candidates(catalog(tmp_path/'c.fits'),10,20)
    assert out['catalog_variability_threshold']==30
    assert {s['name'] for s in out['sources']}=={'variable','edge'} # median=10, strictly above
    assert out['catalog_flux1000_median']==10


@pytest.mark.parametrize('observed,predicted,sign',[(12,1,1),(0,10,-1),(1,.9,0)])
def test_P7_exact_small_count_both_directions(observed,predicted,sign):
    z,p=neighbours().poisson_sigma(observed,predicted)
    if sign:assert z*sign>3 and p<.0013498981
    else:assert abs(z)<3
    if observed==0:assert p==pytest.approx(np.exp(-predicted))


def test_P7_aperture_counts_edges_FINAL_hash_and_no_fit(tmp_path,monkeypatch):
    m=neighbours();cat,cube,ev=inputs(tmp_path);monkeypatch.setenv('RUBINLAT_FGL',str(cat))
    # Include central bright source; do not alter selection rule for the test.
    with fits.open(cat,mode='update') as h:h[1].data['Variability_Index'][0]=31
    window=dict(recipe=r5_policy.recipe(864000));event=dict(ra=10.,dec=20.)
    n=m.evaluate(cube,ev,event,window['recipe']['settings']['neighbour_check'])
    rows={r['name']:r for r in n['neighbour_check']['sources']}
    assert rows['bright']['observed']==50 and rows['bright']['sigma']>3 and rows['bright']['warning']
    assert rows['edge']['status']=='skipped' and rows['edge']['observed'] is None
    # Recompute, rather than trust recorded warning/significance.
    bad=copy.deepcopy(n);bad['neighbour_check']['sources'][0]['observed']=-1;bad['neighbour_warnings']=[]
    assert m.recompute(bad,window,event)==n
    with ev.open('ab') as f:f.write(b'changed')
    with pytest.raises(Exception,match='changed before FINAL'):m.recompute(n,window,event)


def test_P7_SHORT_excluded_and_identity_digest(tmp_path):
    m=neighbours()
    assert m.diagnose(tmp_path,{},dict(recipe=r5_policy.recipe(1000)))['neighbour_check']['status']=='not_applicable_SHORT'
    from engine.r5_identity import import_closure
    assert {'engine/r5_neighbours.py','engine/r5_qc.py'}.issubset(import_closure(Path(__file__).resolve().parents[2]))
    a=r5_policy.anchor_for(target(),'s');b=prepared(tmp_path/'ad',bundle(tmp_path/'raw'))
    w=dict(met_start=T0,met_stop=T0+1000,recipe=r5_policy.recipe(864000));old=copy.deepcopy(w)
    old['recipe']['settings']['neighbour_check']['sigma']=4
    assert r5_data.window_digest(b,w,a,'same')!=r5_data.window_digest(b,old,a,'same')


def test_P5_P6_P7_bounded_P3_and_unmeasured_claim(tmp_path,monkeypatch):
    from engine.r5_daemon import refresh_code
    from engine.tests.test_r5_round3 import published
    # Ensure this case fails on round9 as a test, not at collection.
    assert r5_policy.recipe(864000)['settings']['moon_flag_deg']==15
    state=state_target(tmp_path);items=state.items()[:4]
    old_records=[]
    for item in items[:3]:
        plan=copy.deepcopy(item['plan'])
        for w in plan['windows'].values():
            w['recipe']['settings']['moon_flag_deg']=10
            w['recipe']['settings'].pop('qc_bound_sigma');w['recipe']['settings'].pop('qc_bound_tol_rel');w['recipe']['settings'].pop('neighbour_check')
        from engine.product_store import digest
        plan.pop('fingerprint');plan['fingerprint']=digest(plan)
        with state.connect() as db:db.execute('UPDATE r5_items SET plan=? WHERE id=?',(json.dumps(plan),item['id']))
        old_records.append(published(state,state.get(item['id']),'bin'))
    oldbytes={r['record_path']:Path(r['record_path']).read_bytes() for r in old_records}
    assert refresh_code(state,now=0,limit=2,stamp={'dep_set_sha':'old'})==2
    assert sum(i['rerun_pending'] for i in state.items())==2
    assert state.get(items[3]['id'])['rerun_pending']==0
    assert refresh_code(state,now=0,limit=2,stamp={'dep_set_sha':'old'})==1
    assert all(Path(p).read_bytes()==v for p,v in oldbytes.items())
    row=state.replan(state.get(items[0]['id']))
    assert row['plan']['windows']['cum']['recipe']['settings']['qc_bound_sigma']==1


def test_P7_FINAL_runner_history_page(tmp_path,toy_repo,monkeypatch):
    m=neighbours();from engine.r5_runner import R5Runner
    state=state_target(tmp_path);b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+3400000));with_sun(b['ft2'],100.,20.)
    runner=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),clock=lambda:r5_policy.wall_from_met(T0+2e6),lock_path=tmp_path/'fermi.lock')
    item=next(i for i in state.items() if i['t_k']==200000);runner.one(item)
    calls=[]
    def recompute(n,w,e):
        calls.append(w);return dict(neighbour_check={'status':'ok','sources':[{'name':'example'}]},neighbour_warnings=['Catalog source example (1.00° from the target) is 4.00 σ brighter than its catalog flux in this window; the frozen background model does not follow its variability.'])
    monkeypatch.setattr(m,'recompute',recompute)
    b['evidence'].update(snapshot_met=T0+3400000,ft2_refetched_met=T0+3400000,full_window_refetch=True,provisional_query_url='old')
    runner.one(state.get(item['id']))
    assert len(calls)==2
    page=Path(products.render(state.data,state,item['orcus_id'],plot=False))
    assert 'Catalog source example' in page.read_text()
    assert any((r.get('neighbour_check') or {}).get('sources') for r in json.loads((page.parent/'history.json').read_text())['rows'])


def test_P6_deep_product_band_QC():
    m=qc_module();n=dict(rows=[dict(fit_qc=q(),free_fit_qc=q(),TS_g2=20.)])
    m.apply_tree(n,'target',r5_policy.recipe(864000)['settings'])
    assert n['rows'][0]['fit_qc']['status']==n['rows'][0]['free_fit_qc']['status']=='FAIL'
    assert n['rows'][0]['TS_g2']==20. and n['rows'][0]['display']=='QC_FAIL'


@pytest.mark.parametrize('zero',[False,True])
def test_P7_evaluation_only_restores_catalog_and_never_fits(tmp_path,monkeypatch,zero):
    from types import SimpleNamespace
    m=neighbours();cat,cube,ev=inputs(tmp_path);monkeypatch.setenv('RUBINLAT_FGL',str(cat))
    xml='<source_library><source name="4FGL example"><spectrum><parameter name="norm" value="1"/></spectrum></source></source_library>'
    (tmp_path/'model.xml').write_text(xml);(tmp_path/'model_g2.xml').write_text(xml.replace('value="1"','value="9"'))
    before=(tmp_path/'model_g2.xml').read_bytes();shutil.copyfile(cube,tmp_path/'ccube.fits')
    raw=bundle(tmp_path/'raw',count=1);shutil.copyfile(raw['ph_files'][0],tmp_path/'gtmktime.fits')
    assigned=[]
    class Like:
        def __getitem__(self,key):return SimpleNamespace(funcs={'Spectrum':SimpleNamespace(getParam=lambda n:SimpleNamespace(setValue=lambda x:assigned.append((key,n,x))))})
        def syncSrcParams(self,*a):pass
        def normPar(self,key):return SimpleNamespace(setValue=lambda x:assigned.append((key,'Prefactor',x)))
        def writeModelMap(self,path):shutil.copyfile(cube,path)
        def fit(self,*a,**kw):raise AssertionError('Diagnostic must never fit')
    monkeypatch.setattr('engine.product_likelihood.open_likelihood',lambda *a,**k:Like())
    result=m.diagnose(tmp_path,dict(ra=10.,dec=20.,source_name='target'),dict(recipe=r5_policy.recipe(864000)),zero_counts=zero)
    assert ('4FGL example','norm',1.) in assigned
    assert (('target','Prefactor',0.) in assigned)==zero
    assert (tmp_path/'model_g2.xml').read_bytes()==before and result['neighbour_check']['status']=='ok'
