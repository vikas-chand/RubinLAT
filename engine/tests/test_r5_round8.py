"""P3: PI 2026-10-26 LONG Sun cut; SHORT flag only, MEDIUM unchanged."""
import copy
import json
import shutil
from pathlib import Path
import pytest
from astropy.io import fits
from engine import r5_daemon as d, r5_products as products
from engine.product_store import digest
from engine.r5_policy import recipe, checkpoint_plan, anchor_for, wall_from_met
from engine.r5_data import visibility, sun_separation, window_digest
from engine.r5_recipes import prepare, measurement
from engine.r5_runner import R5Runner
from engine.tests.test_r5 import T0, target, state_target, bundle, prepared, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun


@pytest.mark.parametrize('duration,cut',[(100000,None),(100001,25.),(2592000,25.),(2592001,25.),(3000000,25.)])
def test_P3_recipe_boundary_and_flag(tmp_path,duration,cut):
    b=bundle(tmp_path/'raw',stop=T0+3000);with_sun(b['sc_files'][0],[10,90,180])
    with fits.open(b['ph_files'][0],mode='update') as h:h['GTI'].data['START'][0]=T0+500
    w=dict(met_start=T0,met_stop=T0+3000,recipe=recipe(duration))
    assert w['recipe']['settings']['sun_cut_deg']==cut
    v=visibility(b['sc_files'][0],w,0,0,b['ph_files'])
    assert v['livetime']==pytest.approx(2500 if cut is None else 2000)
    assert v['sun_cut_livetime_s']==pytest.approx(0 if cut is None else 500)
    assert v['sun_cut_fraction']==pytest.approx(0 if cut is None else .2)
    s=sun_separation(b['sc_files'][0],w,0,0,b['ph_files'])
    assert s['sun_warning'] and s['sun_min_deg']==pytest.approx(10)
    assert s['sun_mean_deg']==pytest.approx((500*10+1000*90+1000*180)/2500)


@pytest.mark.parametrize('duration',[200000,3000000])
def test_P3_filter_and_excluded_sun(tmp_path,duration):
    b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+duration))
    with_sun(b['ft2'],10.,20.)
    plan=checkpoint_plan(anchor_for(target(),'s'),duration,0,1,{'sun_cut_deg':30})
    calls=[]
    def execute(name,**kw):
        calls.append((name,kw))
        assert name in ('gtselect','gtmktime'),'excluded Sun reached exposure preparation'
        shutil.copyfile(b['ph_files'][0],kw['outfile'])
    run=tmp_path/'run';w=plan['windows']['cum']
    meta=prepare(run,'target',plan,w,b,lock_held=True,execute=execute)
    assert meta['status']=='excluded_sun' and meta['sun_cut_fraction']==1
    assert 'ANGSEP(RA_SUN,DEC_SUN,10,20)>30' in calls[1][1]['filter']
    result=measurement(run,{},w,0,fit=lambda *a,**k:pytest.fail('fit after Sun exclusion'))
    assert result['outcome']=='excluded_sun'
    assert all(result[k] is None for k in ('TS_g2','TS_free','photon_flux','ul95_profile'))


def test_P3_short_gtmktime_uncut(tmp_path):
    b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+1000));with_sun(b['ft2'],10.,20.)
    plan=checkpoint_plan(anchor_for(target(),'s'),1000,0,1)
    calls=[]
    class StopAfterFilter(Exception):pass
    def execute(name,**kw):
        calls.append((name,kw))
        if name=='gtmktime':raise StopAfterFilter
    with pytest.raises(StopAfterFilter):prepare(tmp_path/'run','target',plan,plan['windows']['cum'],b,lock_held=True,execute=execute)
    assert 'RA_SUN' not in calls[1][1]['filter']
    assert sun_separation(b['ft2'],plan['windows']['cum'],10,20,b['ph_files'])['sun_warning']


def test_P3_long_settings_fingerprint_digest(tmp_path):
    a=anchor_for(target(),'s');b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw'))
    p=checkpoint_plan(a,3000000,2000000,1)
    q=checkpoint_plan(a,3000000,2000000,1,{'sun_cut_deg':35})
    assert p['windows']['cum']['recipe']['settings']['sun_cut_deg']==25
    assert q['windows']['cum']['recipe']['settings']['sun_cut_deg']==35
    assert p['fingerprint']!=q['fingerprint']
    assert window_digest(b,p['windows']['cum'],a,'same')!=window_digest(b,q['windows']['cum'],a,'same')


def long_state(tmp_path):
    t=target(kind='source',classification='SLSN-I')
    t.meta['photometry']=[dict(mjd=t.t0_mjd-500/86400,mag=None,limiting_mag=20,filter='g'),dict(mjd=t.t0_mjd,mag=18,filter='g')]
    return state_target(tmp_path,t)


def test_P3_long_final_recomputes_and_page(tmp_path,toy_repo):
    state=long_state(tmp_path);b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+3400000))
    with_sun(b['ft2'],100.,20.)
    b['evidence']['snapshot_met']=T0+3400000
    runner=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),clock=lambda:wall_from_met(T0+4000000),lock_path=tmp_path/'fermi.lock')
    item=next(i for i in state.items() if i['t_k']==3000000)
    runner.one(item)
    prior=products.current(state.data,item['orcus_id'],3000000,'cum');assert prior['outcome']=='ok'
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['RA_SUN']=10
    b['evidence'].update(ft2_refetched_met=T0+3400000,full_window_refetch=True,provisional_query_url='old')
    runner.one(state.get(item['id']))
    r=products.current(state.data,item['orcus_id'],3000000,'cum')
    assert r['finality']=='FINAL' and r['outcome']=='excluded_sun'
    assert r['numbers']['sun_cut_fraction']==1 and r['numbers']['sun_min_deg']==pytest.approx(0)
    assert r['run_dir'] is None and r['numbers']['ul95_profile'] is None
    assert products.current(state.data,item['orcus_id'],3000000,'cum','IMAGE') is None
    page=Path(products.render(state.data,state,item['orcus_id'],plot=False)).read_text()
    assert 'excluded: Sun' in page and 'within 25°' in page and '100.00%' in page
    assert json.loads(Path(prior['record_path']).read_text())['outcome']=='ok'


def test_P3_scheduled_without_record_replans_at_fetch(tmp_path,toy_repo):
    state=long_state(tmp_path)
    item=next(i for i in state.items() if i['t_k']==3000000)
    old=copy.deepcopy(item['plan']);old['windows']['cum']['recipe']['settings']['sun_cut_deg']=None
    old.pop('fingerprint');old['fingerprint']=digest(old)
    with state.connect() as db:db.execute('UPDATE r5_items SET plan=? WHERE id=?',(json.dumps(old),item['id']))
    before=state.items()
    assert d.refresh_code(state,now=0,stamp={'dep_set_sha':'new'})==0
    assert state.items()==before
    seen=[]
    class FetchOnly:
        def fetch(self,item,*args):seen.append(item);return None
    runner=R5Runner(toy_repo,state,stages=FetchOnly(),autofix=NoAgent(),clock=lambda:wall_from_met(T0+4000000),lock_path=tmp_path/'fermi.lock')
    runner.one(state.get(item['id']))
    assert seen[0]['plan']['windows']['cum']['recipe']['settings']['sun_cut_deg']==25
    assert seen[0]['rerun_pending']==0 and seen[0]['attempts']==0
    assert seen[0]['plan']['fingerprint']!=old['fingerprint']
    for row in state.items():
        if row['id']!=item['id']:assert row==next(r for r in before if r['id']==row['id'])
