"""Round 11: FT2 header-family precedence and honest aperture warning text."""
import copy
import json
from html import unescape
from pathlib import Path

import numpy as np
import pytest
from astropy.io import fits

from engine import r5_data, r5_moon, r5_neighbours, r5_policy, r5_products
from engine.pipeline_common import ConfigError
from engine.tests.test_r5 import state_target
from engine.tests.test_r5_round10 import inputs


def ft2(path, start=0., primary=None, extension=None, unit='m'):
    table = fits.BinTableHDU.from_columns([
        fits.Column(name='START', format='D', unit='s', array=[start]),
        fits.Column(name='STOP', format='D', unit='s', array=[start+10]),
        fits.Column(name='SC_POSITION', format='3D', unit=unit, array=[[7e6, 0., 0.]]),
        fits.Column(name='DATA_QUAL', format='I', array=[1]),
        fits.Column(name='LAT_CONFIG', format='I', array=[1]),
        fits.Column(name='LIVETIME', format='D', unit='s', array=[10.]),
    ], name='SC_DATA')
    p = fits.PrimaryHDU()
    p.header.update(primary or {})
    table.header.update(extension or {})
    fits.HDUList([p, table]).writeto(path)
    return path


def metadata(path):
    with fits.open(path) as h:
        return r5_moon.geometry_metadata(h['SC_DATA'], h[0].header)


@pytest.mark.parametrize('different_extension', [True, False])
def test_R10V_1_verifier_epoch_probes(tmp_path, different_extension):
    """Both exact verifier probes: no output for conflicts, join for agreement."""
    a = ft2(tmp_path/'a.fits', primary={'MJDREF':51910.25 if different_extension else 51000.25},
            extension={'MJDREFI':51910., 'MJDREFF':.25})
    b = ft2(tmp_path/'b.fits', 10., primary={'MJDREF':51910.25 if different_extension else 52000.25},
            extension={'MJDREFI':51911. if different_extension else 51910., 'MJDREFF':.25})
    dest = tmp_path/'joined.fits'
    if different_extension:
        with pytest.raises(r5_data.DataConflict, match='metadata'):
            r5_data.join_spacecraft([a, b], dest)
        assert not list(tmp_path.glob('joined.fits*'))
    else:
        r5_data.join_spacecraft([a, b], dest)
        with fits.open(dest) as h:
            assert list(h['SC_DATA'].data['START']) == [0., 10.]
        assert metadata(dest)['mjdrefi'] == 51910.
    assert metadata(a)['mjdrefi'] == 51910.
    assert metadata(b)['mjdrefi'] == (51911. if different_extension else 51910.)


@pytest.mark.parametrize('primary,extension,field,expected', [
    ({'MJDREFI':51000., 'MJDREFF':.1}, {'MJDREF':51910.25}, 'mjdrefi', 51910.),
    ({'MJDREFI':51000., 'MJDREFF':.1}, {'MJDREFI':51910.}, 'mjdreff', 0.),
    ({'MJDREFI':51000., 'MJDREFF':.1}, {'MJDREFF':.25}, 'mjdrefi', 0.),
    ({'RADESYS':'FK4'}, {'RADECSYS':' fk5 '}, 'radecsys', 'FK5'),
    ({'RADECSYS':'FK4'}, {'RADESYS':' icrs '}, 'radecsys', 'ICRS'),
    ({'EQUINOX':1950.}, {'EQUINOX':2000.}, 'equinox', 2000.),
    ({'TIMESYS':'UTC'}, {'TIMESYS':' TT '}, 'timesys', 'tt'),
    ({'TIMEREF':'SOLARSYSTEM'}, {'TIMEREF':' local '}, 'timeref', 'LOCAL'),
    ({'TIMEUNIT':'d'}, {'TIMEUNIT':'s'}, 'timeunit', 's'),
    ({'TIMEZERO':100.}, {'TIMEZERO':0.}, 'timezero', 0.),
    ({'TUNIT3':'km'}, {'TUNIT3':'m'}, 'position_unit', 'm'),
])
def test_R10V_1_extension_family_precedence(tmp_path, primary, extension, field, expected):
    p = ft2(tmp_path/'scope.fits', primary=primary, extension=extension)
    assert metadata(p)[field] == expected


@pytest.mark.parametrize('primary,field,expected', [
    ({'MJDREF':51911.25}, 'mjdrefi', 51911.),
    ({'MJDREFI':51911., 'MJDREFF':.25}, 'mjdreff', .25),
    ({'EQUINOX':1950.}, 'equinox', 1950.),
    ({'RADESYS':'ICRS'}, 'radecsys', 'ICRS'),
    ({'RADECSYS':'ICRS'}, 'radecsys', 'ICRS'),
    ({'TIMESYS':'UTC'}, 'timesys', 'utc'),
    ({'TIMEREF':'SOLARSYSTEM'}, 'timeref', 'SOLARSYSTEM'),
    ({'TIMEUNIT':'d'}, 'timeunit', 'd'),
    ({'TIMEZERO':100.}, 'timezero', 100.),
    ({'TUNIT3':'km'}, 'position_unit', 'km'),
])
def test_R10V_1_primary_family_fallback(tmp_path, primary, field, expected):
    p = ft2(tmp_path/'fallback.fits', primary=primary, unit=None)
    assert metadata(p)[field] == expected


@pytest.mark.parametrize('scope', ['primary', 'extension'])
@pytest.mark.parametrize('conflict', [
    {'MJDREF':51910.25, 'MJDREFI':51911., 'MJDREFF':.25},
    {'RADESYS':'ICRS', 'RADECSYS':'FK5'},
])
def test_R10V_1_same_scope_contradictions_rejected(tmp_path, scope, conflict):
    p = ft2(tmp_path/'conflict.fits', **{scope:conflict})
    with pytest.raises(ConfigError, match='Conflicting FT2'):
        r5_data.join_spacecraft([p], tmp_path/'joined.fits')
    assert not list(tmp_path.glob('joined.fits*'))


def test_R10V_1_consistent_aliases_and_scalar_split_join(tmp_path):
    header = {'MJDREF':51910.25, 'MJDREFI':51910., 'MJDREFF':.25,
              'RADESYS':'FK5', 'RADECSYS':' fk5 '}
    a = ft2(tmp_path/'a.fits', extension=header)
    b = ft2(tmp_path/'b.fits', 10., extension={'MJDREFI':51910., 'MJDREFF':.25})
    r5_data.join_spacecraft([a, b], tmp_path/'joined.fits')
    assert metadata(a) == metadata(b) == metadata(tmp_path/'joined.fits')


@pytest.mark.parametrize('primary_unit', ['m', 'km'])
def test_R10V_1_position_unit_join_uses_effective_metadata(tmp_path, primary_unit):
    a = ft2(tmp_path/'a.fits', primary={'TUNIT3':primary_unit}, unit=None)
    b = ft2(tmp_path/'b.fits', 10., unit='m')
    dest = tmp_path/'joined.fits'
    if primary_unit == 'm':
        r5_data.join_spacecraft([a, b], dest)
        assert metadata(dest)['position_unit'] == 'm'
        with fits.open(dest) as h:
            assert np.array_equal(h['SC_DATA'].data['SC_POSITION'], [[7e6, 0., 0.]]*2)
    else:
        with pytest.raises(r5_data.DataConflict, match='position_unit'):
            r5_data.join_spacecraft([a, b], dest)
        assert not list(tmp_path.glob('joined.fits*'))


def test_R10V_1_moon_uses_same_extension_epoch(tmp_path):
    a = ft2(tmp_path/'a.fits', primary={'MJDREF':51000.25},
            extension={'MJDREFI':51910., 'MJDREFF':.25})
    b = ft2(tmp_path/'b.fits', primary={'MJDREF':52000.25},
            extension={'MJDREFI':51910., 'MJDREFF':.25})
    window = dict(met_start=0., met_stop=10., recipe=r5_policy.recipe(864000))
    first = r5_moon.moon_separation(a, window, 10., 20.)
    second = r5_moon.moon_separation(b, window, 10., 20.)
    assert first['moon_status'] == 'ok'
    assert first == second


@pytest.mark.parametrize('direction', ['above', 'below'])
def test_R10V_2_warning_record_FINAL_history_page(tmp_path, monkeypatch, direction):
    cat, cube, ev = inputs(tmp_path)
    monkeypatch.setenv('RUBINLAT_FGL', str(cat))
    with fits.open(cat, mode='update') as h:
        h[1].data['Variability_Index'][0] = 31
    if direction == 'below':
        np.savez(ev, ra=[], dec=[], energy=[])
        with fits.open(cube, mode='update') as h:
            h[0].data *= 10
    settings = r5_policy.recipe(864000)['settings']['neighbour_check']
    result = r5_neighbours.evaluate(cube, ev, dict(ra=10., dec=20.), settings)
    source = next(s for s in result['neighbour_check']['sources'] if s['name'] == 'bright')
    assert source['observed'] == (50 if direction == 'above' else 0)
    assert abs(source['sigma']) > settings['sigma'] == 3.
    expected = (f"Counts around catalog source bright (0.00° from the target) are {abs(source['sigma']):.2f} σ {direction} "
                "the frozen-model prediction in this window; variability of that source is a likely cause, "
                "and the frozen background model does not follow it.")
    assert source['warning'] == expected
    assert expected in result['neighbour_warnings']
    assert settings['aperture_deg'] == 1.
    assert source['sigma'] == r5_neighbours.poisson_sigma(source['observed'], source['predicted'])[0]

    state = state_target(tmp_path/'pipeline')
    item = next(i for i in state.items() if i['t_k'] == 200000)
    event = dict(orcus_id=item['orcus_id'], name='fixture', ra=10., dec=20.)
    numbers = dict(result, outcome='ok', livetime=10., fit_qc={'status':'PASS'})
    record = r5_products.publish(state.data, event, item['plan'], 'cum', 'SUMMARY', numbers,
        evidence={}, inputs=[], science_digest='round11', stamp={'dep_set_sha':'round11'}, finality='PROVISIONAL')
    window = item['plan']['windows']['cum']
    forged = copy.deepcopy(numbers)
    forged['neighbour_warnings'] = ['stale warning']
    renewed = dict(numbers, **r5_neighbours.recompute(forged, window, event))
    final = r5_products.promote(state.data, record, {}, {'dep_set_sha':'round11'}, numbers=renewed)
    saved = json.loads(Path(final['record_path']).read_text())
    assert expected in saved['numbers']['neighbour_warnings']
    assert saved['numbers']['neighbour_check']['sources'][0]['warning'] == expected
    assert final['science_digest'] == record['science_digest'] == 'round11'
    assert final['fit_reference'] == record['record_path']
    page = Path(r5_products.render(state.data, state, item['orcus_id'], plot=False))
    assert expected in unescape(page.read_text())
    rows = json.loads((page.parent/'history.json').read_text())['rows']
    assert any(expected in (r.get('neighbour_warnings') or []) for r in rows if r['current'])
