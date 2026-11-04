"""Runner-level: B's FINAL is published from the older uncorrected delivery; when a sibling
later uses the corrected delivery, B is requeued 'delivery_changed' but its FINAL rerun picks
the same older delivery again, so the correction never reaches B's published FINAL."""
import os
from engine.tests.test_r5 import state_target, MockStages, NoAgent, T0
from engine.r5_data import Acquisitions
from engine.r5_runner import R5Runner, FollowupStages
from engine.r5_policy import wall_from_met
from engine import r5_products as products
from .test_repro_final_older import Fetch


class Stages(MockStages):
    """Real Acquisitions.obtain for fetch; stubbed measure/product (no Fermitools)."""
    def __init__(self, acquisitions): super().__init__(None); self.acquisitions = acquisitions
    def fetch(self, item, anchor, snapshot_met, now_met): return self.acquisitions.obtain(item, anchor, snapshot_met, now_met)


def test_acquisition_final_uses_older_delivery_than_provisional_runner(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); items = {x['t_k']: x for x in state.items()}
    for tk, x in items.items():
        if tk not in (1000, 2000, 3000): state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    f = Fetch(); stages = Stages(Acquisitions(state.data, f))
    r = R5Runner(toy_repo, state, stages=stages, autofix=NoAgent(), clock=lambda: wall_from_met(T0+400000),
                 lock_path=tmp_path/'fermi.lock')
    A, B, C = (items[k]['id'] for k in (1000, 2000, 3000))
    w = items[2000]['plan']['windows']['bin']; f.row = int((w['met_start'] - (T0-1000)) // 1000)
    def go(i): r.one(state.get(i))
    def rec(i, role='bin'):
        x = state.get(i); c = products.current(state.data, x['orcus_id'], x['t_k'], role)
        return (x['state'], x['finality'], c['finality'], c['evidence']['query_url'][-3:], x.get('rerun_pending'),
                (x['result'] or {}).get('rerun_reason'))
    go(A)                      # A PROVISIONAL -> creates Y (q/0, uncorrected)
    go(C)                      # C PROVISIONAL reuses Y
    f.corrected = True
    go(C)                      # C FINAL excludes Y -> creates X (q/1, corrected)
    go(B)                      # B PROVISIONAL takes newest, X
    print('B after PROVISIONAL (state, finality, rec finality, delivery, rerun, reason):', rec(B))
    go(B)                      # B FINAL excludes X -> Y (older, uncorrected)
    print('B after FINAL       :', rec(B))
    go(A)                      # A FINAL excludes Y -> X; propagate_delivery sees B's digest != X
    print('B after sibling uses X:', rec(B))
    go(B)                      # B FINAL rerun
    print('B after its rerun   :', rec(B))
    go(C)                      # any later use of X requeues B again
    print('B after next X use  :', rec(B))
    print('fetch submits:', len(f.calls))
    assert products.current(state.data,items[2000]['orcus_id'],2000,'bin')['outcome']=='no_exposure'
    assert state.get(B)['rerun_pending']==0
