"""Round-7 regressions derived from Claude's Round-6 review reproducers."""
import copy
from dataclasses import asdict
import html
import json
from pathlib import Path
import re
import shutil

import pytest
from astropy.io import fits
from engine import r5_daemon as d, r5_products as products
from engine.fetch import met_to_mjd
from engine.pipeline_common import ConfigError
from engine.product_store import digest
from engine.r5_data import Acquisitions, window_inputs, window_digest
from engine.r5_policy import wall_from_met, met_from_wall, recipe
from engine.r5_recipes import measurement
from engine.r5_runner import R5Runner
from engine.r5_safety import products_verified, cleanup_runs, retain_acquisitions
from engine.rubinlat_run import LATENCY_S
from engine.tests.test_r5 import T0, target, state_target, prepared, bundle, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun


def runner_for(tmp_path, toy_repo):
    state = state_target(tmp_path)
    b = prepared(tmp_path/'adapter', bundle(tmp_path/'raw', stop=T0+600000))
    with_sun(b['ft2'], 100., 20.)
    clock = [wall_from_met(T0+2e6)]
    stages = MockStages(b)
    runner = R5Runner(toy_repo, state, stages=stages, autofix=NoAgent(),
                      clock=lambda: clock[0], lock_path=tmp_path/'fermi.lock')
    return state, b, clock, stages, runner


def test_R6_1_excluded_sun_final_reclaims_acquisitions_and_runs(tmp_path, toy_repo):
    # skeptic_excl_sun_pv/e2e_real_acq.py: real acquisition management,
    # fake delivery/measurement only; PROVISIONAL followed by FINAL refetch.
    state = state_target(tmp_path)
    clock = [wall_from_met(T0+200000+LATENCY_S+7000)]
    class Fetch:
        count = 0
        def acquire(self, query, dest):
            self.count += 1
            value = bundle(dest, start=query['met_start'], stop=query['met_stop'])
            with_sun(dest/'sc.fits', 10., 30.)
            return dict(value, query=query, submit_met=query['met_stop'],
                        query_url=f'https://fermi.gsfc.nasa.gov/q/{self.count}')
    class Stages(MockStages):
        def __init__(self):
            super().__init__(None)
            self.acquisitions = Acquisitions(state.data, Fetch())
        def fetch(self, item, anchor, snapshot_met, now_met):
            return self.acquisitions.obtain(item, anchor, snapshot_met, now_met)
        def measure(self, event, plan, role, b, live, run, *, lock_held):
            numbers = super().measure(event, plan, role, b, live, run, lock_held=lock_held)
            for name in ('srcmaps.fits', 'ltcube.fits', 'gtmktime.fits'):
                (run/name).write_bytes(b'heavy intermediate')
            return numbers
    runner = R5Runner(toy_repo, state, stages=Stages(), autofix=NoAgent(),
                      clock=lambda: clock[0], lock_path=tmp_path/'fermi.lock')
    item = next(i for i in state.items() if i['t_k']==200000)
    runner.one(item)
    assert state.get(item['id'])['finality']=='PROVISIONAL'
    clock[0] = wall_from_met(T0+200000+72*3600+LATENCY_S+5000)
    runner.one(state.get(item['id']))
    item = state.get(item['id'])
    assert (item['state'], item['finality'], item['rerun_pending'])==('done', 'FINAL', 0)
    assert products.current(state.data, item['orcus_id'], item['t_k'], 'cum')['outcome']=='excluded_sun'
    refs = item['result']['acquisitions']
    assert len(refs)==2
    first, latest = [state.data/ref for ref in refs]
    assert not (first.parent/'ph.fits').exists(), 'closed excluded_sun acquisition leaked'
    assert (latest.parent/'ph.fits').exists(), 'latest acquisition must remain'
    assert json.loads((first.parent/'retention_manifest.json').read_text())['status']=='completed'
    assert not list((state.data/'r5_runs'/str(item['id'])).rglob('srcmaps.fits'))
    assert products_verified(state.data, item)
    assert cleanup_runs(state.data, state)==[]
    assert retain_acquisitions(state.data, state)==[]


def test_R6_1_carried_excluded_sun_is_verified(tmp_path):
    # sunlens/r1_products_verified.py, extended to the second cleanup branch.
    state = state_target(tmp_path)
    source, carried = [next(i for i in state.items() if i['t_k']==tk) for tk in (200000, 300000)]
    for item, role, outcome in ((source, 'cum', 'excluded_sun'), (carried, 'bin', 'no_exposure')):
        products.publish(state.data, {'orcus_id':item['orcus_id']}, item['plan'], role, 'SUMMARY',
                         {'outcome':outcome, 'livetime':0}, evidence={}, inputs=[],
                         science_digest='s', stamp={'dep_set_sha':'same'}, finality='FINAL')
    state.update(carried['id'], 'done', outcome='no_exposure', finality='FINAL',
                 result={'carried_from':source['t_k']})
    item = state.get(carried['id'])
    assert products_verified(state.data, item)
    record = products.current(state.data, source['orcus_id'], source['t_k'], 'cum')
    Path(record['record_path']).write_text('{}')
    assert not products_verified(state.data, item), 'corrupt carried record must block cleanup'


@pytest.mark.parametrize('change', ['move', 'timing'])
@pytest.mark.parametrize('cycle', [False, True], ids=['refresh', 'daemon_reconcile'])
def test_R6_2_reanchor_preserves_retry_and_claim_priority(tmp_path, toy_repo, change, cycle):
    # sunlens/r2*, r3* and skeptic_reanchor/s1_daemon_cycle.py.
    state, b, clock, stages, runner = runner_for(tmp_path, toy_repo)
    for tk in (1000, 2000, 3000):
        runner.one(next(i for i in state.items() if i['t_k']==tk))
    other = target('gcn:other')
    other.meta['t0_met'] = T0+1.5e6
    other.t0_mjd = met_to_mjd(other.meta['t0_met'])
    state.reconcile(state.snapshot(other, asdict(other), T0+2e6), None, clock[0])
    revised = target()
    if change=='move':
        revised.ra += .2
    else:
        revised.meta['t0_met'] = T0+2e6
        revised.t0_mjd = met_to_mjd(revised.meta['t0_met'])
    snapshot = state.snapshot(revised, asdict(revised), T0+2e6+1)
    state.reconcile(snapshot, None, clock[0])
    before = state.items(orcus_id=revised.orcus_id)
    if cycle:
        d.reconcile(state, None, clock[0], stamp=runner.startup_stamp)
    else:
        assert d.refresh_code(state, clock[0], stamp=runner.startup_stamp)==0
    after = state.items(orcus_id=revised.orcus_id)
    assert after==before, 'refresh must preserve the reset state, due time and P0 priority'
    assert all(i['rerun_pending']==0 and i['data_waits']==0 for i in after)
    state.ready(clock[0])
    claims = [state.claim() for _ in range(3)]
    if change=='move':
        assert [(i['orcus_id'], i['t_k']) for i in claims]==[('gcn:test', tk) for tk in (1000, 2000, 3000)]
    else:
        assert all(i['orcus_id']=='gcn:other' for i in claims)


def test_R6_2_timing_revision_fetches_once_at_due(tmp_path, toy_repo):
    # skeptic_reanchor/s2_shift_latency.py: delayed data delivery exposes backoff.
    state, full, clock, stages, runner = runner_for(tmp_path, toy_repo)
    clock[0] = wall_from_met(T0+3000+LATENCY_S+60)
    item = next(i for i in state.items() if i['t_k']==3000)
    runner.one(item)
    partial = prepared(tmp_path/'partial', bundle(tmp_path/'partial_raw', stop=T0+3100))
    with_sun(partial['ft2'], 100., 20.)
    fetches = []
    def fetch(item, anchor, snapshot_met, now_met):
        fetches.append(now_met)
        return full if now_met-LATENCY_S>=item['plan']['windows']['cum']['met_stop'] else partial
    stages.fetch = fetch
    clock[0] += 600
    revised = target()
    revised.meta['t0_met'] += 86400
    revised.t0_mjd = met_to_mjd(revised.meta['t0_met'])
    state.snapshot(revised, asdict(revised), met_from_wall(clock[0]))
    d.reconcile(state, None, clock[0], stamp=runner.startup_stamp)
    due = wall_from_met(T0+86400+3000+LATENCY_S)
    for _ in range(100):
        item = state.get(item['id'])
        if (item['result'] or {}).get('records'):
            break
        clock[0] = max(clock[0], item['retry_at'])
        runner.one(item)
    assert fetches==[met_from_wall(due)]
    assert clock[0]==due and state.get(item['id'])['data_waits']==0


@pytest.mark.parametrize('duration', [200000, 3000000], ids=['MEDIUM', 'LONG'])
@pytest.mark.parametrize('fixed_qc,free_qc', [('FAIL','FAIL'), ('FAIL','PASS'), ('PASS','FAIL')])
def test_R6_3_page_masks_failed_fit_and_free_refit(tmp_path, duration, fixed_qc, free_qc):
    # skeptic_longqc/scripts/e2e.py, including fixed PASS / free FAIL.
    t = target('sn:test', 'source', 'SLSN-I')
    t.meta['photometry'] = [dict(mjd=t.t0_mjd-.001, mag=None, limiting_mag=20, filter='g'),
                            dict(mjd=t.t0_mjd, mag=18, filter='g')]
    state = state_target(tmp_path, t)
    item = next(i for i in state.items() if i['t_k']==duration)
    run = tmp_path/'run'
    b = bundle(run, count=1)
    shutil.copyfile(b['ph_files'][0], run/'gtmktime.fits')
    def fit(wd, name, *, out, free_index, **kw):
        (Path(out)/('model_free.xml' if free_index else 'model_g2.xml')).write_text('model')
        numbers = dict(TS_g2=442., TS_free=None, gamma=2., gamma_err=0., gamma_fixed=True,
                       fit_qc={'status':fixed_qc}, photon_flux=1e-7, ul95_profile=2e-7)
        if free_index:
            numbers.update(TS_free=478., gamma=2.38, gamma_err=.064, gamma_fixed=False,
                           free_fit_qc={'status':free_qc, 'reason':'free refit QC'}, free_fit_status=0)
        return numbers
    numbers = measurement(run, {'source_name':'test'}, item['plan']['windows']['cum'],
                          100., fit=fit, exposure=200.)
    record = products.publish(state.data, {'orcus_id':item['orcus_id']}, item['plan'], 'cum', 'SUMMARY',
                              numbers, evidence={}, inputs=[], science_digest='s',
                              stamp={'dep_set_sha':'x'}, finality='FINAL')
    raw = Path(record['record_path']).read_bytes()
    page = Path(products.render(state.data, state, item['orcus_id'], plot=False)).read_text()
    rows = re.findall(r'<tr>(.*?)</tr>', page, re.S)
    headers = re.findall(r'<th>(.*?)</th>', rows[0])
    cells = [dict(zip(headers, map(html.unescape, re.findall(r'<td>(.*?)</td>', r, re.S)))) for r in rows[1:]]
    shown = next(r for r in cells if r['t_k']==str(duration) and r['role']=='cum')
    for name in ('TS_free', 'gamma', 'gamma_err'):
        assert shown[name]=='QC_FAIL (diagnostic)', (name, shown)
    for name in ('TS_g2', 'flux', 'UL95'):
        assert (shown[name]=='QC_FAIL (diagnostic)')==(fixed_qc=='FAIL')
    assert Path(record['record_path']).read_bytes()==raw
    assert record['numbers']['TS_free']==478. and record['numbers']['gamma']==2.38
    assert record['numbers']['gamma_err']==.064


def test_R6_4_catalog_pinned_before_credentials_schema_check(tmp_path, monkeypatch):
    # The same pre-schema credential contract as test_credentials_before_schema.
    monkeypatch.setattr(d, 'OrcusClient', lambda **kw: (_ for _ in ()).throw(ConfigError('missing credentials')))
    with pytest.raises(ConfigError, match='missing credentials'):
        d.schedule(tmp_path, live=True)
    assert list(tmp_path.iterdir())==[]


@pytest.mark.parametrize('migration', ['round5_formula', 'code_formula', 'policy'])
def test_R6_5_digest_migration_uses_bounded_refresh(tmp_path, toy_repo, migration):
    # sunlens/r4_propagate_migration.py plus a future digest-code migration.
    state, b, clock, stages, runner = runner_for(tmp_path, toy_repo)
    dep = runner.startup_stamp['dep_set_sha']
    old_dep = 'previous-digest-code' if migration=='code_formula' else dep
    items = [i for i in state.items() if i['t_k']<=100000]
    assert len(items)>8
    for item in items:
        plan = copy.deepcopy(item['plan'])
        if migration=='round5_formula':
            for w in plan['windows'].values():
                w['recipe']['settings'].pop('sun_cut_deg')
                w['recipe']['settings'].pop('sun_flag_deg')
            plan.pop('fingerprint')
            plan['fingerprint'] = digest(plan)
        anchor = state.anchor(item['orcus_id'], plan['anchor_revision'])
        for role, window in plan['windows'].items():
            if migration=='round5_formula':
                parts = window_inputs(b, window)
                parts.update(anchor={k:anchor[k] for k in ('t0_met','ra','dec','delta_s')}, dep_set_sha=dep)
                key = digest(parts)
            elif migration=='code_formula':
                key = 'previous-formula-digest'
            else:
                key = window_digest(b, window, anchor, dep)
            products.publish(state.data, {'orcus_id':item['orcus_id']}, plan, role, 'SUMMARY',
                             {'outcome':'ok', 'livetime':1.}, evidence={'submit_met':0}, inputs=[],
                             science_digest=key, stamp={'dep_set_sha':old_dep}, finality='FINAL')
        state.update(item['id'], 'done', plan=plan, finality='FINAL', phase='FINAL', outcome='ok',
                     result={'submit_met':0, 'dep_set_sha':old_dep})
    if migration=='policy':
        runner.policy_overrides = {'sun_flag_deg':30.}
        # A recipe change and an actual delivery correction arriving together
        # still belong to the bounded refresh until the recipe is current.
        with fits.open(b['ph_files'][0], mode='update') as h:
            h['EVENTS'].data['ENERGY'][0] += 1
    incoming = next(i for i in state.items() if i['t_k']==200000)
    runner.propagate_delivery(incoming, b)
    assert not any(state.get(i['id'])['rerun_pending'] for i in items), 'migration misclassified as delivery_changed'
    assert d.refresh_code(state, clock[0], stamp=runner.startup_stamp, limit=3,
                          policies=runner.policy_overrides)==3
    queued = [state.get(i['id']) for i in items if state.get(i['id'])['rerun_pending']]
    assert len(queued)==3 and all(i['finality']=='FINAL' for i in queued)
    assert all(i['result'].get('rerun_reason')!='delivery_changed' for i in queued)


def test_R6_5_same_execution_delivery_correction_still_propagates(tmp_path, toy_repo):
    state, b, clock, stages, runner = runner_for(tmp_path, toy_repo)
    old = next(i for i in state.items() if i['t_k']==1000)
    anchor = state.anchor(old['orcus_id'])
    for role, window in old['plan']['windows'].items():
        products.publish(state.data, {'orcus_id':old['orcus_id']}, old['plan'], role, 'SUMMARY',
                         {'outcome':'ok'}, evidence={'submit_met':0}, inputs=[],
                         science_digest=window_digest(b, window, anchor, runner.startup_stamp['dep_set_sha']),
                         stamp=runner.startup_stamp, finality='FINAL')
    state.update(old['id'], 'done', finality='FINAL', phase='FINAL', outcome='ok')
    incoming = next(i for i in state.items() if i['t_k']==200000)
    runner.propagate_delivery(incoming, b)
    assert not state.get(old['id'])['rerun_pending']
    with fits.open(b['ph_files'][0], mode='update') as h:
        h['EVENTS'].data['ENERGY'][0] += 1
    runner.propagate_delivery(incoming, b)
    updated = state.get(old['id'])
    assert updated['rerun_pending'] and updated['result']['rerun_reason']=='delivery_changed'
