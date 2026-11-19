"""A pending acquisition directory holding already-downloaded raw FITS has no receipt.json.
When its pending query is abandoned (here: anchor T0 revision resets the item's result), no
code path ever reclaims it: retention only enumerates acq_*/receipt.json."""
from dataclasses import asdict
from types import SimpleNamespace
from engine.tests.test_r5 import state_target, target, MockStages, NoAgent, T0
from engine.tests.test_r5_round2 import REAL
from engine.r5_data import Acquisitions
from engine.r5_runner import R5Runner
from engine.r5_safety import retain_acquisitions, cleanup_runs
from engine.r5_policy import wall_from_met
from .common import Clock, fake_fssc
from .test_repro_final_older import Fetch
from .test_repro_final_older_runner import Stages

PH = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L1_PH00.fits'
SC = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L1_SC00.fits'


def isolate(state):
    for x in state.items():
        if x['t_k'] != 1000: state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    return next(x['id'] for x in state.items() if x['t_k'] == 1000)


def test_acquisition_abandoned_pending_dirs_never_reclaimed(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); A = isolate(state)
    clk = Clock(wall_from_met(T0+400000)); deadline = clk.mono + 600
    def pages(url):
        if 'QueryResults' in url: return 200, 'wget %s\nwget %s' % (PH, SC), b''
        if url == PH: clk.mono = deadline + 1; return 200, '', (REAL/'ph_0000.fits').read_bytes()   # budget runs out after PH
        return 200, '', (REAL/'ft2.fits').read_bytes()
    f, submits = fake_fssc(monkeypatch, clk, pages)
    r1 = R5Runner(toy_repo, state, stages=Stages(Acquisitions(state.data, f)), autofix=NoAgent(),
                  clock=clk.time, lock_path=tmp_path/'l')
    r1.run(maximum=1, seen=set(), deadline=deadline, monotonic=clk.monotonic)
    orphan = next(p.parent for p in (state.data/'r5_data').rglob('pending.json'))
    print('1) pending saved:', bool(state.get(A)['result'].get('pending_query')), '| raw in pending dir:',
          sorted(p.name for p in orphan.iterdir()))
    # 2) Anchor T0 revision (same position) resets the checkpoint; its pending query is dropped.
    t = target(); t.meta['t0_met'] = T0 + 50
    state.reconcile(state.snapshot(t, asdict(t), T0+2000001)); A = isolate(state)
    print('2) after T0 revision, pending in ledger:', bool((state.get(A)['result'] or {}).get('pending_query')))
    # 3) The checkpoint completes PROVISIONAL then FINAL from two fresh deliveries.
    r2 = R5Runner(toy_repo, state, stages=Stages(Acquisitions(state.data, Fetch())), autofix=NoAgent(),
                  clock=clk.time, lock_path=tmp_path/'l')
    r2.one(state.get(A)); r2.one(state.get(A))
    row = state.get(A)
    removed = retain_acquisitions(state.data, state); cleanup_runs(state.data, state)
    left = sorted(p.relative_to(orphan.parent).as_posix() for p in orphan.rglob('*'))
    import json
    manifests = {m.parent.name[-8:]: json.loads(m.read_text())['status'] for m in (state.data/'r5_data').rglob('retention_manifest.json')}
    acqs = {p.name[-8:]: ('receipt' if (p/'receipt.json').exists() else 'pending-only') for p in orphan.parent.glob('acq_*')}
    print('3) checkpoint', row['state'], row['finality'], '| acquisitions', acqs, '| retention manifests (incl. those run inside R5Runner.one)', manifests)
    print('   orphan pending dir still holds:', left, '| bytes', sum(p.stat().st_size for p in orphan.rglob('*')))
    assert not (orphan/'ph_0000.fits').exists(), 'abandoned raw FITS never reclaimed'
