"""M1 Moon flag, spacecraft parallax and independent lunar ephemeris gates."""
import importlib
import json
import shutil
import warnings
from pathlib import Path
import numpy as np
import pytest
from astropy.io import fits
from astropy.utils.exceptions import AstropyWarning
from engine import r5_data, r5_policy, r5_products as products
from engine.r5_runner import R5Runner
from engine.tests.test_r5 import T0, target, state_target, bundle, prepared, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun
from engine.tests.moon_reference import lunar_ecliptic, moon_angles


@pytest.fixture(autouse=True)
def coordinate_warnings_are_errors():
    with warnings.catch_warnings():
        warnings.simplefilter('error',AstropyWarning)
        yield


def moon_module():
    # Runtime import: the Round-8 negative control must fail as a test, not collection.
    return importlib.import_module('engine.r5_moon')


def add_position(path,xyz=(0,7000000,0)):
    with fits.open(path) as h:
        table=h['SC_DATA'];data=table.data
        new=fits.BinTableHDU.from_columns(table.columns+fits.ColDefs([
            fits.Column(name='SC_POSITION',format='3D',unit='m',array=np.tile(xyz,(len(data),1)))]),header=table.header,name='SC_DATA')
        for name in data.names:new.data[name]=data[name]
        result=fits.HDUList([h[0].copy(),new])
    result.writeto(path,overwrite=True)


@pytest.mark.parametrize('duration',[1000,100000,100001,864000,3000000])
def test_M1_policy_all_recipes(duration):
    r=r5_policy.recipe(duration)
    assert r['settings']['moon_flag_deg']==15.
    assert r5_policy.recipe(duration,{'moon_flag_deg':7})['settings']['moon_flag_deg']==7
    assert r['settings']['sun_cut_deg']==(None if duration<=100000 else 25.)


@pytest.mark.parametrize('value',[True,False,-1,181,float('nan'),float('inf'),'10',None])
def test_M1_policy_validation(value):
    assert r5_policy.valid_policies({'moon_flag_deg':10})
    assert not r5_policy.valid_policies({'moon_flag_deg':value})
    with pytest.raises(ValueError):r5_policy.recipe(1000,{'moon_flag_deg':value})


def test_M1_identity_and_digest(tmp_path):
    from engine.r5_identity import import_closure
    assert 'engine/r5_moon.py' in import_closure(Path(__file__).resolve().parents[2])
    a=r5_policy.anchor_for(target(),'s');b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+3000));add_position(b['ft2'])
    p=r5_policy.checkpoint_plan(a,1000,0,1)
    q=r5_policy.checkpoint_plan(a,1000,0,1,{'moon_flag_deg':7})
    assert p['fingerprint']!=q['fingerprint']
    w=p['windows']['cum'];d=lambda:r5_data.window_digest(b,w,a,'same')
    before=d()
    assert before!=r5_data.window_digest(b,q['windows']['cum'],a,'same')
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].data['SC_POSITION'][0,0]+=1000
    assert d()!=before;before=d()
    with fits.open(b['ft2'],mode='update') as h:h['SC_DATA'].header['TIMEZERO']=1
    assert d()!=before;before=d()
    # Position column units, rather than arbitrary metadata, enter the digest.
    with fits.open(b['ft2'],mode='update') as h:
        i=h['SC_DATA'].columns.names.index('SC_POSITION')+1;h['SC_DATA'].header[f'TUNIT{i}']='km'
    assert d()!=before


@pytest.mark.parametrize('duration',[100000,864000,3000000])
def test_M1_same_good_time_weights_and_no_cut(tmp_path,monkeypatch,duration):
    m=moon_module();b=bundle(tmp_path/'raw',stop=T0+4000);p=b['sc_files'][0]
    add_position(p);with_sun(p,[5,15,25,35],0)
    with fits.open(p,mode='update') as h:
        h['SC_DATA'].data['DATA_QUAL'][2]=0
        h['SC_DATA'].data['LIVETIME'][1]=500
    with fits.open(b['ph_files'][0],mode='update') as h:h['GTI'].data['START'][0]=T0+500
    w=dict(met_start=T0,met_stop=T0+4000,recipe=r5_policy.recipe(duration))
    monkeypatch.setattr(m,'spacecraft_moon_angles',lambda start,*a:np.array([5.,15.,35.]))
    before=r5_data.visibility(p,w,0,0,b['ph_files'])
    result=m.moon_separation(p,w,0,0,b['ph_files'])
    assert result['moon_min_deg']==5
    assert result['moon_mean_deg']==pytest.approx((500*5+500*15+1000*35)/2000)
    sun=r5_data.sun_separation(p,w,0,0,b['ph_files'])
    assert result['moon_mean_deg']==pytest.approx(sun['sun_mean_deg'])
    assert result['moon_warning']=='Moon within 5.0° of the target during this window; the background model omits lunar emission.'
    assert r5_data.visibility(p,w,0,0,b['ph_files'])==before
    assert not m.moon_separation(p,w,0,0,b['ph_files'],flag_deg=5)['moon_warning']


@pytest.mark.parametrize('jd,expected',[(2448724.5,116.65200450),(2451545.,146.77335637),(2461330.5,102.67967648)])
def test_M1_hand_checked_epochs_and_parallax(jd,expected):
    m=moon_module();xyz=np.array([[0.,7000000.,0.]])
    g=dict(mjdrefi=51910.,mjdreff=64.184/86400,timezero=0.,timesys='tt',timeunit='s',position_unit='m',equinox=2000.,radecsys='FK5')
    met=np.array([(jd-2400000.5-51910.-g['mjdreff'])*86400])
    reference=moon_angles(np.array([jd]),xyz,10,20)[0]
    assert reference==pytest.approx(expected,abs=1e-7)
    actual=m.spacecraft_moon_angles(met,xyz,10,20,g)[0]
    assert actual==pytest.approx(expected,abs=.05)
    geocentric=m.spacecraft_moon_angles(met,xyz*0,10,20,g)[0]
    independent_shift=reference-moon_angles(np.array([jd]),xyz*0,10,20)[0]
    assert actual-geocentric==pytest.approx(independent_shift,abs=.001)
    assert abs(actual-geocentric)>.01
    assert m.spacecraft_moon_angles(met,xyz/1000,10,20,dict(g,position_unit='km'))[0]==pytest.approx(actual,abs=1e-10)


def test_M1_ephemeris_reference_worked_example():
    moon_module()
    # Meeus ch.47, 1992-04-12 TT: full series 133.162655, -3.229126, 368409.7 km.
    lon,lat,r=lunar_ecliptic(2448724.5)
    assert lon==pytest.approx(133.162655,abs=.02)
    assert lat==pytest.approx(-3.229126,abs=.02)
    assert r==pytest.approx(368409.7,abs=100)


def test_M1_missing_position_no_good_time_invalid_position(tmp_path):
    m=moon_module();b=bundle(tmp_path/'raw',stop=T0+1000);p=b['sc_files'][0]
    w=dict(met_start=T0,met_stop=T0+1000,recipe=r5_policy.recipe(1000))
    assert m.moon_separation(p,w,10,20)['moon_status']=='FT2 SC_POSITION unavailable'
    add_position(p,(np.nan,0,0))
    from engine.pipeline_common import ConfigError
    with pytest.raises(ConfigError,match='SC_POSITION'):m.moon_separation(p,w,10,20)
    with fits.open(p,mode='update') as h:h['SC_DATA'].data['LIVETIME']=0
    assert m.moon_separation(p,w,10,20)['moon_status']=='no_good_time'


@pytest.mark.parametrize('duration',[1000,200000,3000000])
def test_M1_final_recomputes_records_history_page(tmp_path,toy_repo,monkeypatch,duration):
    m=moon_module();t=target(kind='source',classification='SLSN-I')
    t.meta['photometry']=[dict(mjd=t.t0_mjd-500/86400,mag=None,limiting_mag=20,filter='g'),dict(mjd=t.t0_mjd,mag=18,filter='g')]
    state=state_target(tmp_path,t);b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+3400000));add_position(b['ft2']);with_sun(b['ft2'],100,20)
    minimum=[40.]
    def angles(start,*args):return np.full(len(start),minimum[0])
    monkeypatch.setattr(m,'spacecraft_moon_angles',angles)
    runner=R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),clock=lambda:r5_policy.wall_from_met(T0+4000000),lock_path=tmp_path/'fermi.lock')
    item=next(i for i in state.items() if i['t_k']==duration);runner.one(item)
    prior=products.current(state.data,item['orcus_id'],duration,'cum')
    assert prior['numbers']['moon_min_deg']==40
    minimum[0]=2.
    b['evidence'].update(snapshot_met=T0+3400000,ft2_refetched_met=T0+3400000,full_window_refetch=True,provisional_query_url='old')
    runner.one(state.get(item['id']))
    current=products.current(state.data,item['orcus_id'],duration,'cum')
    assert current['finality']=='FINAL' and current['numbers']['moon_min_deg']==2
    assert current['science_digest']==prior['science_digest'] # same input promotion must recompute
    page=Path(products.render(state.data,state,item['orcus_id'],plot=False))
    assert 'Moon within 2.0°' in page.read_text() and 'omits lunar emission' in page.read_text()
    history=json.loads((page.parent/'history.json').read_text())
    assert any(r.get('moon_min_deg')==2 for r in history['rows'])
    assert json.loads(Path(prior['record_path']).read_text())['numbers']['moon_min_deg']==40


def test_M1_short_filter_has_no_moon_cut(tmp_path):
    moon_module();b=prepared(tmp_path/'adapter',bundle(tmp_path/'raw',stop=T0+1000));add_position(b['ft2'])
    p=r5_policy.checkpoint_plan(r5_policy.anchor_for(target(),'s'),1000,0,1)
    seen=[]
    class Stop(Exception):pass
    def execute(name,**kw):
        if name=='gtmktime':seen.append(kw['filter']);raise Stop
    from engine.r5_recipes import prepare
    with pytest.raises(Stop):prepare(tmp_path/'run','blank',p,p['windows']['cum'],b,lock_held=True,execute=execute)
    assert seen==['(DATA_QUAL>0)&&(LAT_CONFIG==1)']
