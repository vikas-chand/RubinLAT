"""Adversarial repros for R5 disk guard / run cleanup / re-preparation (round 3).

Run from this directory with PYTHONPATH=<r3snap> and -p engine.tests.conftest.
"""
from collections import namedtuple
from pathlib import Path
import errno
import json
import os
import time
import pytest
from engine.tests.test_r5 import state_target, MockStages, NoAgent, prepared, bundle, T0, target
from engine.tests.test_r5_round3 import final_bundle, make_runner
from engine import r5_products as products
from engine.r5_runner import R5Runner, FollowupStages
from engine.r5_policy import wall_from_met
from engine.r5_safety import cleanup_runs

@pytest.fixture(autouse=True)
def never_spawn_agents(monkeypatch):
    """Belt and braces: no AutoFix in these repros may spawn a worker or agent process."""
    import engine.autofix as af
    monkeypatch.setattr(af.AutoFix, '_launch', lambda self, incident: None)
    import subprocess
    real = subprocess.Popen
    def popen(argv, *a, **k):
        if any('autofix_worker' in str(x) or 'codex' in str(x) for x in (argv if isinstance(argv, (list, tuple)) else [argv])):
            raise AssertionError('agent spawn blocked')
        return real(argv, *a, **k)
    monkeypatch.setattr(subprocess, 'Popen', popen)


HEAVY_NAMES = ('selected.fits', 'gtmktime.fits', 'ltcube.fits', 'srcmaps.fits', 'ccube.fits', 'bexpmap.fits', 'ft2.fits','diffrsp.fits','expmap.fits')


def heavy_bytes(data):
    return sum(p.stat().st_size for p in (Path(data) / 'r5_runs').rglob('*.fits') if p.is_file())


class FileStages(FollowupStages):
    """FollowupStages (so the runner's re-preparation branch is live) with a fake
    preparation that writes heavy intermediates like the real recipe."""
    def __init__(self, data, b, size=1 << 20, ts=1):
        super().__init__(data); self.b = b; self.size = size; self.ts = ts; self.built = []

    def fetch(self, *a):
        return self.b

    def measure(self, event, plan, role, bundle, live, run, *, lock_held):
        run.mkdir(parents=True)
        for n in HEAVY_NAMES:
            if n!='ccube.fits': (run / n).write_bytes(os.urandom(self.size))
        (run / 'model.xml').write_text('<source_library/>')
        (run/'prep_meta.json').write_text(json.dumps({'recipe':plan['windows'][role]['recipe']}))
        return dict(outcome='ok', TS_g2=self.ts, photon_flux=1e-8, ul95_profile=3e-8, fit_qc={'status': 'PASS'},
                    livetime=live, exposure=200, recipe=plan['windows'][role]['recipe']['name'])

    def product(self, product, event, run, out, summary, *, lock_held):
        self.built.append((product, run.name, (run / 'gtmktime.fits').exists()))
        out.mkdir(parents=True)
        return dict(counts=1), []


# ---------------------------------------------------------------- R1: ENOSPC

@pytest.mark.parametrize('where', ['ft2_copy', 'gtselect'])
def test_disk_1_enospc_waits_without_incident(tmp_path, toy_repo, monkeypatch, where):
    import shutil
    import engine.prep as prep
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); b = final_bundle(tmp_path / 'b')
    stages = FollowupStages(state.data); stages.fetch = lambda *a: b
    monkeypatch.setattr('engine.rubinlat_search.fermi_env', lambda **kw: None)
    if where == 'ft2_copy':
        real = shutil.copyfile
        def copyfile(src, dst, *a, **k):
            if Path(dst).name == 'ft2.fits' and 'r5_runs' in str(dst):
                Path(dst).write_bytes(b'partial')
                raise OSError(errno.ENOSPC, 'No space left on device')
            return real(src, dst, *a, **k)
        monkeypatch.setattr('engine.r5_recipes.shutil.copyfile', copyfile)
    else:
        def run_gt(tool, **kw):
            Path(kw['outfile']).write_bytes(b'partial selected events')
            raise RuntimeError(tool + ' failed: CFITSIO error 106: No space left on device')
        monkeypatch.setattr(prep, 'run_gt', run_gt)
    # Default autofix = R5AutoFix, as in the live daemon.
    # Live plist value; tick() is disabled so no agent process is ever spawned by this repro.
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND', '["/usr/bin/true"]')
    r = R5Runner(toy_repo, state, stages=stages, clock=lambda: wall_from_met(T0 + 2e6), lock_path=tmp_path / 'fermi.lock')
    launched = []
    r.autofix.tick = lambda: None
    r.autofix._launch = lambda incident: launched.append(incident['id'])
    item = state.items()[0]
    out = r.run(1)
    row = state.get(item['id'])
    incidents = state.incidents()
    print('\nRUN', where, out.get('claimed'), out.get('last_error'))
    print('ITEM state=%s outcome=%s attempts=%s signature=%s' % (row['state'], row['outcome'], row['attempts'], row['signature']))
    print('INCIDENTS', [(i['id'], i['status'], i['category']) for i in incidents])
    # Space comes back: the item is not resumed.
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    again = r.run(5)
    print('AFTER SPACE RETURNS claimed=%s item_state=%s' % (again['claimed'], state.get(item['id'])['state']))
    assert row['state']=='waiting_data' and row['outcome']=='disk_low' and row['attempts']==0 and incidents==[]
    assert state.get(item['id'])['state']=='waiting_data'


# ------------------------------------------------- R2: DiskLow inside measure

def test_disk_3_measurement_waits_without_attempt(tmp_path, toy_repo, monkeypatch):
    import shutil
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '50')
    Usage = namedtuple('Usage', 'total used free')
    low = {'v': False}
    monkeypatch.setattr(shutil, 'disk_usage', lambda p: Usage(10**13, 0, (10 if low['v'] else 100) * 1024**3))
    state = state_target(tmp_path); b = final_bundle(tmp_path / 'b')
    stages = FollowupStages(state.data); stages.fetch = lambda *a: b
    monkeypatch.setattr('engine.rubinlat_search.fermi_env', lambda **kw: None)
    def prepare(run, name, plan, window, bundle, **kw):
        run.mkdir(parents=True)
        for n in HEAVY_NAMES: (run / n).write_bytes(b'x' * 1000)
        if run.name == 'bin': low['v'] = True   # the bin preparation consumed the remaining headroom
        (run/'model.xml').write_text('<source_library/>')
        (run/'prep_meta.json').write_text(json.dumps({'recipe':window['recipe']}))
        return {}
    monkeypatch.setattr('engine.r5_recipes.prepare', prepare)
    monkeypatch.setattr('engine.r5_recipes.measurement', lambda run, event, window, live: dict(
        outcome='ok', TS_g2=1, photon_flux=1e-8, ul95_profile=3e-8, fit_qc={'status': 'PASS'}, livetime=live, exposure=200,
        recipe=window['recipe']['name']))
    r = R5Runner(toy_repo, state, stages=stages, autofix=NoAgent(), clock=time.time, lock_path=tmp_path / 'fermi.lock')
    # Run with a wall clock far after the window's FINAL due time.
    r.clock = lambda: wall_from_met(T0 + 2e6)
    item = state.items()[0]
    before = time.time()
    out = r.run(1)
    row = state.get(item['id'])
    print('\nRUN', {k: out.get(k) for k in ('claimed', 'processed', 'disk_low', 'free_bytes', 'last_error')})
    print('ITEM state=%s outcome=%s attempts=%s retry_in=%.0fs' % (row['state'], row['outcome'], row['attempts'], row['retry_at'] - before))
    runroots = list((state.data / 'r5_runs' / str(item['id'])).glob('*'))
    print('RUNROOTS', [(p.name, sorted(x.name for x in p.iterdir())) for p in runroots])
    print('LEFT HEAVY BYTES', heavy_bytes(state.data))
    assert row['state']=='waiting_data' and row['outcome']=='disk_low' and row['attempts']==0


# ------------------------------------- R3: no cleanup sweep; disk-low stalls forever

class Killed(BaseException):
    """Models SIGKILL / power loss: escapes every `except Exception` boundary."""


@pytest.mark.parametrize('cause', ['hard_kill_after_done', 'keep_toggled', 'retention_raises_once'])
def test_disk_2_cleanup_sweep_before_disk_guard(tmp_path, toy_repo, monkeypatch, cause):
    state = state_target(tmp_path); b = final_bundle(tmp_path / 'b')
    stages = FileStages(state.data, b)
    r = R5Runner(toy_repo, state, stages=stages, autofix=NoAgent(), clock=lambda: wall_from_met(T0 + 2e6), lock_path=tmp_path / 'fermi.lock')
    item = state.items()[0]
    # Make this the last open checkpoint of the event (as for the final t_stop checkpoint).
    for other in state.items()[1:]: state.update(other['id'], 'done', outcome='not_applicable', finality='FINAL')
    if cause == 'hard_kill_after_done':
        def render(*a, **k): raise Killed()
        monkeypatch.setattr(products, 'render', render)
        state.ready(wall_from_met(T0 + 2e6)); claimed = state.claim(); assert claimed['id'] == item['id']
        with pytest.raises(Killed): r.one(claimed)
        monkeypatch.undo()
    elif cause == 'keep_toggled':
        monkeypatch.setenv('RUBINLAT_R5_KEEP_RUN_INTERMEDIATES', '1')
        r.run(1)
        monkeypatch.delenv('RUBINLAT_R5_KEEP_RUN_INTERMEDIATES')
    else:
        import sqlite3
        def boom(*a, **k): raise sqlite3.OperationalError('database is locked')
        monkeypatch.setattr('engine.r5_safety.retain_acquisitions', boom)
        r.run(1)
        monkeypatch.undo()
        print('cleanup log:', (state.data / 'logs/r5_cleanup.jsonl').read_text().strip()[:200])
    row = state.get(item['id'])
    print('\n[%s] ITEM state=%s finality=%s; heavy bytes in r5_runs=%d' % (cause, row['state'], row['finality'], heavy_bytes(state.data)))
    # New daemon process, cleanup enabled, disk below the guard: nothing is ever reclaimed.
    r2 = R5Runner(toy_repo, state, stages=FileStages(state.data, b), autofix=NoAgent(), clock=lambda: wall_from_met(T0 + 3e6), lock_path=tmp_path / 'fermi.lock')
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '1e9')
    for cycle in range(3):
        out = r2.run(5)
        print('  low cycle %d: claimed=%s disk_low=%s heavy bytes=%d' % (cycle, out['claimed'], out.get('disk_low'), heavy_bytes(state.data)))
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    out = r2.run(5)
    print('  space OK: claimed=%s heavy bytes=%d' % (out['claimed'], heavy_bytes(state.data)))
    still = heavy_bytes(state.data)
    removed = cleanup_runs(state.data, state)
    print('  a manual cleanup_runs() would free: %d bytes in %d manifests' % (still - heavy_bytes(state.data), len(removed)))
    assert still==0 and not removed


# ---------------------------------------- R4: one full re-preparation per deep product

def test_disk_4_deletion_3_single_reprepare_actual_run(tmp_path, toy_repo, monkeypatch):
    state = state_target(tmp_path); b = prepared(tmp_path / 'b')
    stages = FileStages(state.data, b, size=1000)
    r = R5Runner(toy_repo, state, stages=stages, autofix=NoAgent(), clock=lambda: wall_from_met(T0 + 2e6), lock_path=tmp_path / 'fermi.lock')
    first = state.items()[0]
    r.one(first)   # PROVISIONAL: SUMMARY + IMAGE, then cleanup of the (valid) run
    row = state.get(first['id'])
    print('\nPASS 1 state=%s finality=%s built=%s' % (row['state'], row['finality'], stages.built))
    # A matched Orcus coincidence lands before the FINAL pass of this checkpoint.
    p = state.data / 'products/e/COINCIDENCES/COINCIDENCES.json'; p.parent.mkdir(parents=True)
    p.write_text(json.dumps(dict(event={'orcus_id': first['orcus_id']}, numbers={'status': 'complete', 'matches': [{'id': 1}]})))
    b['evidence'].update(ft2_refetched_met=T0 + 400000, full_window_refetch=True, provisional_query_url='old')
    calls = []
    def prepare(run, name, plan, window, bundle, **kw):
        calls.append(run.name); run.mkdir(parents=True)
        for n in HEAVY_NAMES: (run / n).write_bytes(b'p' * 1000)
        (run/'model.xml').write_text('<source_library/>')
        (run/'prep_meta.json').write_text(json.dumps({'recipe':window['recipe']}))
        return {}
    monkeypatch.setattr('engine.r5_recipes.prepare', prepare)
    monkeypatch.setattr('engine.rubinlat_search.fermi_env', lambda **kw: None)
    stages.built.clear()
    r.one(state.get(first['id']))
    row = state.get(first['id'])
    print('PASS 2 state=%s finality=%s built=%s' % (row['state'], row['finality'], stages.built))
    print('PREPARE CALLS', calls)
    pos = products.current(state.data, first['orcus_id'], first['t_k'], 'cum', 'POSITION')
    print('POSITION record run_dir=%s (exists gtmktime: %s)' % (Path(pos['run_dir']).name, (Path(pos['run_dir']) / 'gtmktime.fits').exists()))
    assert len(calls)==1
    assert Path(pos['run_dir']).name==calls[0]


# ---------------------------------------------- R5: bad env validated only after a full poll

def test_disk_5_startup_validation(tmp_path, monkeypatch):
    from engine.r5_daemon import daemon, initialize
    data = tmp_path / 'data'; initialize(data)
    monkeypatch.setenv('RUBINLAT_AUTOFIX_COMMAND', '["/usr/bin/true"]')
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '50GB')
    calls = []
    class Client:
        workers = 1
        def list_sources(self, *a): calls.append('list_sources'); return []
        def list_gcn_events(self): calls.append('list_gcn_events'); return []
    hb = data / 'state/daemon_heartbeat.json'
    try:
        rc = daemon(data, once=True, client=Client(), runner_factory=lambda s, stop: None)
        print('\nreturn code', rc)
    except Exception as exc:
        print('\nRAISED %s: %s' % (type(exc).__name__, exc))
    print('Orcus calls before the config error:', calls)
    print('heartbeat written:', hb.exists(), json.loads(hb.read_text()) if hb.exists() else None)
    print('poll log:', (data / 'logs/r5_poll.jsonl').exists())
    assert not calls and rc==78
    assert json.loads(hb.read_text())['configuration_error']


# ------------------------------- R6: per-attempt pfiles + product dirs are never reclaimed

def test_disk_6_cleanup_pfiles_and_published_duplicates(tmp_path, toy_repo, monkeypatch):
    import shutil
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); b = final_bundle(tmp_path / 'b')
    attempts = {'n': 0}
    class Stages(FollowupStages):
        def fetch(self, *a): return b
        def product(self, product, event, run, out, summary, *, lock_held):
            out.mkdir(parents=True)
            (out / 'counts.fits').write_bytes(b'c' * 325440); (out / 'image.png').write_bytes(b'p' * 157432)
            return dict(counts=1), []
    def prepare(run, name, plan, window, bundle, **kw):
        run.mkdir(parents=True)
        for n in HEAVY_NAMES: (run / n).write_bytes(b'x' * 1000)
        if run.name == 'cum' and attempts['n'] < 3:
            attempts['n'] += 1; raise OSError(errno.EIO, 'transient tool failure')   # CODE/INFRA retry fodder
        (run/'model.xml').write_text('<source_library/>')
        (run/'prep_meta.json').write_text(json.dumps({'recipe':window['recipe']}))
        return {}
    monkeypatch.setattr('engine.r5_recipes.prepare', prepare)
    monkeypatch.setattr('engine.r5_recipes.measurement', lambda run, event, window, live: dict(
        outcome='ok', TS_g2=1, photon_flux=1e-8, ul95_profile=3e-8, fit_qc={'status': 'PASS'}, livetime=live, exposure=200,
        recipe=window['recipe']['name']))
    class Agent(NoAgent):
        def open(self, item, stage, exc, paths=()): state.update(item['id'], 'failed_infra', retry_at=0)
    r = R5Runner(toy_repo, state, stages=Stages(state.data), autofix=Agent(), clock=lambda: wall_from_met(T0 + 2e6), lock_path=tmp_path / 'fermi.lock')
    item = state.items()[0]
    for _ in range(4):
        state.update(item['id'], retry_at=0) if state.get(item['id'])['state'] != 'done' else None
        state.ready(wall_from_met(T0 + 2e6)); c = state.claim(exclude=[i['id'] for i in state.items() if i['id'] != item['id']])
        if c is None: break
        r.one(c)
    row = state.get(item['id'])
    root = state.data / 'r5_runs' / str(item['id'])
    def du(p): return sum(f.stat().st_size for f in p.rglob('*') if f.is_file())
    print('\nITEM state=%s finality=%s' % (row['state'], row['finality']))
    for rr in sorted(root.iterdir()):
        print('  runroot %s: %s' % (rr.name[:8], {d.name: du(d) for d in sorted(rr.iterdir())}))
    print('TOTAL retained in r5_runs/%s after cleanup: %d bytes; heavy .fits left: %d' % (item['id'], du(root), heavy_bytes(state.data)))
    assert du(root)<100000
    assert not list(root.rglob('counts.fits'))
    assert not list(root.rglob('*.par'))


def test_disk_3_repeated_disk_low_keeps_attempts(tmp_path, toy_repo, monkeypatch):
    import shutil
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '50')
    Usage = namedtuple('Usage', 'total used free')
    low = {'v': False}
    monkeypatch.setattr(shutil, 'disk_usage', lambda p: Usage(10**13, 0, (49 if low['v'] else 51) * 1024**3))
    state = state_target(tmp_path); b = final_bundle(tmp_path / 'b')
    class Stages(FollowupStages):
        def fetch(self, *a): return b
        def measure(self, event, plan, role, bundle, live, run, *, lock_held):
            low['v'] = role == 'cum'      # the bin preparation just consumed the last GiB above the guard
            try: return super().measure(event, plan, role, bundle, live, run, lock_held=lock_held)
            finally: low['v'] = False     # ...and other processes free it again shortly after
    monkeypatch.setattr('engine.rubinlat_search.fermi_env', lambda **kw: None)
    def prepare(run, name, plan, window, bundle, **kw):
        run.mkdir(parents=True); (run / 'gtmktime.fits').write_bytes(b'x'); return {}
    monkeypatch.setattr('engine.r5_recipes.prepare', prepare)
    monkeypatch.setattr('engine.r5_recipes.measurement', lambda run, event, window, live: dict(
        outcome='ok', TS_g2=1, photon_flux=1e-8, ul95_profile=3e-8, fit_qc={'status': 'PASS'}, livetime=live, exposure=200,
        recipe=window['recipe']['name']))
    r = R5Runner(toy_repo, state, stages=Stages(state.data), autofix=NoAgent(), clock=lambda: wall_from_met(T0 + 2e6), lock_path=tmp_path / 'fermi.lock')
    item = state.items()[0]; others = [i['id'] for i in state.items() if i['id'] != item['id']]
    print()
    for n in range(5):
        state.update(item['id'], retry_at=0); state.ready(wall_from_met(T0 + 2e6))
        c = state.claim(exclude=others); t = time.time(); r.one(c); row = state.get(item['id'])
        print('claim %d: state=%s outcome=%s attempts=%d retry_in=%.0fs runroots=%d' % (
            n + 1, row['state'], row['outcome'], row['attempts'], row['retry_at'] - t,
            len(list((state.data / 'r5_runs' / str(item['id'])).iterdir()))))
    assert row['state']=='waiting_data' and row['outcome']=='disk_low' and row['attempts']==0


def test_disk_2_interrupted_running_prep_reclaimed_before_low_guard(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);item=state.items()[0]
    state.update(item['id'],'running')
    run=state.data/'r5_runs'/str(item['id'])/'interrupted'/'cum';run.mkdir(parents=True)
    (run/'srcmaps.fits').write_bytes(b'unpublished heavy data')
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB','1e9')
    r=R5Runner(toy_repo,state,stages=MockStages(None),autofix=NoAgent(),lock_path=tmp_path/'lock')
    out=r.run(1)
    assert out['disk_low'] and out['claimed']==0 and not (run/'srcmaps.fits').exists()
    assert state.get(item['id'])['state']=='queued'
