"""PI 2026-10-26 frozen-nuisance recipe: offline regression proofs."""
import builtins
import copy
import json
import shutil
from pathlib import Path
from types import SimpleNamespace
from xml.etree import ElementTree as ET

import pytest
from astropy.table import Table
from engine import r5_policy, r5_products
from engine.profiles import PROFILE_SN_R3, PROFILE_GRB_R3
from engine.r5_recipes import prepare, measurement
from engine.r5_daemon import refresh_code
from engine.tests.test_r5 import target, state_target, bundle, prepared, T0
from engine.tests.test_r5_round3 import published


@pytest.fixture(autouse=True)
def script_imports(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).parents[1]))


@pytest.mark.parametrize('duration,name',[(100000,'SHORT'),(100001,'MEDIUM'),
                                         (2592000,'MEDIUM'),(2592001,'LONG')])
def test_C4_recipe_boundaries(duration,name):
    assert r5_policy.recipe(duration)['name']==name


def test_C4_settings_and_validation_are_exact():
    before=copy.deepcopy(PROFILE_SN_R3)
    r=r5_policy.recipe(200000)
    expected=json.loads(json.dumps(PROFILE_SN_R3))
    expected.update(release='SN-r3-frozen',gal_norm=1.,iso_norm=1.,free_radius_deg=0.,free_sources=[],sun_cut_deg=25.,sun_flag_deg=25.,moon_flag_deg=15.,qc_bound_sigma=1.,qc_bound_tol_rel=.001,neighbour_check=dict(radius_deg=5.,aperture_deg=1.,emin_mev=1000.,sigma=3.,subpixels=9,method='poisson_exact_v1'))
    assert r['settings']==expected and r['release']=='SN-r3-frozen'
    assert r['validation']=='NOT_VALIDATED: frozen-nuisance recipe (PI 2026-10-26); no reference reproduction'
    assert r5_policy.recipe(2592001)['settings']==dict(json.loads(json.dumps(PROFILE_SN_R3)),sun_cut_deg=25.,sun_flag_deg=25.,moon_flag_deg=15.,qc_bound_sigma=1.,qc_bound_tol_rel=.001,neighbour_check=dict(radius_deg=5.,aperture_deg=1.,emin_mev=1000.,sigma=3.,subpixels=9,method='poisson_exact_v1'))
    assert r5_policy.recipe(100000)['settings']==dict(json.loads(json.dumps(PROFILE_GRB_R3)),sun_cut_deg=None,sun_flag_deg=25.,moon_flag_deg=15.,qc_bound_sigma=1.,qc_bound_tol_rel=.001,neighbour_check=None)
    r['settings']['gal_norm']=7
    assert PROFILE_SN_R3==before and r5_policy.recipe(200000)['settings']['gal_norm']==1.


def test_C4_MEDIUM_XML_has_no_free_nuisance(tmp_path,monkeypatch):
    from engine import prep
    # Exercise the actual catalog-to-XML builder, including curved spectra.
    catalog=tmp_path/'catalog.fits'
    table=Table(dict(Source_Name=['4FGL PL','4FGL LP'],RAJ2000=[10.5,11.],DEJ2000=[20.,20.],
        SpectrumType=['PowerLaw','LogParabola'],PL_Flux_Density=[2e-12,3e-12],
        PL_Index=[2.1,2.2],Pivot_Energy=[1000.,2000.],LP_Flux_Density=[2e-12,4e-12],
        LP_Index=[2.1,2.3],LP_beta=[.1,.2]))
    table.meta['EXTNAME']='LAT_Point_Source_Catalog';table.write(catalog)
    monkeypatch.setenv('RUBINLAT_FGL',str(catalog))
    b=prepared(tmp_path/'inputs',bundle(tmp_path/'raw',count=1))
    from engine.tests.test_r5_round6 import with_sun
    with_sun(b['ft2'],180.)
    plan=r5_policy.checkpoint_plan(r5_policy.anchor_for(target(),'s'),200000,100000,1)
    calls=[]
    def execute(tool,**params):
        calls.append((tool,params))
        if tool in ('gtselect','gtmktime'):shutil.copyfile(b['ph_files'][0],params['outfile'])
        elif params.get('outfile'):Path(params['outfile']).write_bytes(b'offline tool stub')
    wd=tmp_path/'run';prepare(wd,'target',plan,plan['windows']['cum'],b,lock_held=True,execute=execute)
    sources={s.attrib['name']:s for s in ET.parse(wd/'model.xml').getroot().findall('source')}
    assert {'target','GalDiffuse','IsoDiffuse','4FGL PL','4FGL LP'}==set(sources)
    for name,source in sources.items():
        free=[p.attrib['name'] for p in source.iter('parameter') if p.attrib['free']=='1']
        assert free==(['Prefactor'] if name=='target' else [])
    for name,param in [('GalDiffuse','Prefactor'),('IsoDiffuse','Normalization')]:
        p=next(p for p in sources[name].iter('parameter') if p.attrib['name']==param)
        assert float(p.attrib['value'])==1.
    assert float(sources['4FGL PL'].find("spectrum/parameter[@name='Prefactor']").attrib['scale'])==2e-12
    assert float(sources['4FGL LP'].find("spectrum/parameter[@name='norm']").attrib['scale'])==4e-12
    assert float(sources['4FGL LP'].find("spectrum/parameter[@name='beta']").attrib['value'])==.2
    assert 'R5 MEDIUM' in (wd/'model.xml').read_text()
    assert any(tool=='gtsrcmaps' and p['edisp_bins']==-2 for tool,p in calls)


@pytest.mark.parametrize('frozen',[True,False])
def test_C4_QC_ignores_frozen_parameters(monkeypatch,frozen):
    from engine.product_likelihood import fit_quality
    class Parameter:
        def __init__(self,free,value):self.free,self.v=free,value
        def isFree(self):return self.free
        def getBounds(self):return (.01,100.)
        def value(self):return self.v
        def error(self):return .001
    class Spectrum:
        paramNames=['Prefactor']
        def __init__(self,p):self.p=p
        def getParam(self,name):return self.p
    opt=SimpleNamespace(getRetCode=lambda:0,getQuality=lambda:3,userIsValid=lambda:True,
        userHasCovariance=lambda:True,userCovarianceStatus=lambda:3,minuitIsValid=lambda:True,
        minuitIsAccurate=lambda:True,userEdm=lambda:0.)
    model={name:SimpleNamespace(funcs={'Spectrum':Spectrum(p)}) for name,p in
           [('target',Parameter(True,1.)),('frozen_at_lower_bound',Parameter(not frozen,.01))]}
    like=SimpleNamespace(logLike=None,model=model,sourceNames=lambda:list(model),covariance=[[1.]],optObject=opt)
    like.fit=lambda **kwargs:None
    # Return an in-memory optimizer double; never import installed Fermitools.
    original=builtins.__import__
    def fake_import(name,*a,**k):
        if name=='pyLikelihood':return SimpleNamespace(NewMinuit=lambda loglike:opt)
        return original(name,*a,**k)
    monkeypatch.setattr(builtins,'__import__',fake_import)
    rc,q=fit_quality(like,'target')
    assert rc==0 and q['status']==('PASS' if frozen else 'FAIL')
    assert q['nuisance_at_bound']==([] if frozen else ['frozen_at_lower_bound:Prefactor'])
    assert len(q['free_params'])==(1 if frozen else 2)


@pytest.mark.parametrize('duration,ts,refine',[(200000,9.999,False),(200000,10.,True),
    (200000,25.,True),(100000,25.,False),(2592001,25.,True)])
def test_C4_MEDIUM_index_refit_uses_SN_threshold(tmp_path,duration,ts,refine):
    b=bundle(tmp_path/'run',count=1);wd=tmp_path/'run'
    shutil.copyfile(b['ph_files'][0],wd/'gtmktime.fits')
    calls=[]
    def fit(*a,**kw):
        calls.append(kw)
        return dict(TS_g2=999 if kw['free_index'] else ts,photon_flux=999 if kw['free_index'] else 1e-8,
            ul95_profile=None if kw['free_index'] else 2e-8,fit_status=0,fit_qc={'status':'PASS'},
            TS_free=30 if kw['free_index'] else None,gamma=2.4 if kw['free_index'] else 2.,
            gamma_fixed=not kw['free_index'],free_fit_status=0)
    result=measurement(wd,dict(source_name='target',ra=10,dec=20),{'recipe':r5_policy.recipe(duration)},
                       100.,fit=fit,exposure=200.)
    assert len(calls)==1+refine
    assert result['TS_g2']==ts and result['photon_flux']==1e-8 and result['ul95_profile']==2e-8
    assert result['gamma_fixed']==(not refine)
    if refine:assert calls[1]['free_index'] and calls[1]['limits'] is False


def test_C4_existing_LONG_plans_replan_and_preserve_diagnostics(tmp_path,monkeypatch):
    new_recipe=r5_policy.recipe
    def old_recipe(duration):return new_recipe(2592001 if duration>100000 else duration)
    with monkeypatch.context() as m:
        m.setattr(r5_policy,'recipe',old_recipe)
        state=state_target(tmp_path)
        rows=[r for r in state.items() if r['t_k'] in (200000,864000)]
        old_records=[]
        for row in rows:
            assert row['plan']['windows']['cum']['recipe']['name']=='LONG'
            for role in ('bin','cum'):old_records.append(published(state,row,role))
            state.update(row['id'],'done',finality='FINAL',phase='FINAL')
    old_bytes={r['record_path']:Path(r['record_path']).read_bytes() for r in old_records}
    assert refresh_code(state,now=0,stamp={'dep_set_sha':'round4'})==2
    for row in rows:
        current=state.get(row['id'])
        assert current['plan']['windows']['cum']['recipe']['name']=='MEDIUM'
        assert current['rerun_pending']==1 and current['phase']=='FINAL'
        with state.connect() as db:
            revisions=db.execute('SELECT plan FROM r5_plan_revisions WHERE item_id=?',(row['id'],)).fetchall()
        assert {json.loads(r[0])['windows']['cum']['recipe']['name'] for r in revisions}=={'LONG','MEDIUM'}
        assert not r5_products.matches_plan(r5_products.current(state.data,row['orcus_id'],row['t_k'],'cum'),current)
        assert state.replan(current)['plan']==current['plan']
        with state.connect() as db:
            assert db.execute('SELECT count(*) FROM r5_plan_revisions WHERE item_id=?',(row['id'],)).fetchone()[0]==2
    assert all(Path(p).read_bytes()==b for p,b in old_bytes.items())


def test_C4_boundary_checkpoint_roles_and_costs():
    anchor=dict(t0_met=810000000.,ra=186.609,dec=8.394,t_stop_s=2678400)
    model=dict(SHORT=100.,MEDIUM=200.,LONG=300.,IMAGE=1.)
    for tk,prev,names in [(1000000,864000,('MEDIUM','MEDIUM')),
                          (2000000,1000000,('MEDIUM','MEDIUM')),
                          (2678400,2000000,('MEDIUM','LONG'))]:
        plan=r5_policy.checkpoint_plan(anchor,tk,prev,1)
        assert tuple(plan['windows'][role]['recipe']['name'] for role in ('bin','cum'))==names
        assert r5_policy.plan_cost(plan,model)==(sum(model[n] for n in names)+1.)/3600
    assert 'MEDIUM' in r5_policy.cost_model()
