"""FINAL reuse excludes only the item's own provisional URL and then takes the latest remaining
candidate. When the provisional acquisition is itself the newest FINAL-grade delivery, FINAL is
measured on an OLDER delivery, regressing a correction that the provisional already had."""
import time
from pathlib import Path
from engine.tests.test_r5 import state_target, bundle, T0
from engine.r5_data import Acquisitions, window_digest
from engine.r5_policy import wall_from_met


class Fetch:
    """Synthetic FSSC: each acquire returns a full-coverage delivery; the k-th call can carry a
    correction (one FT2 row pointed away from the source, as a DATA_QUAL/attitude fix would)."""
    def __init__(self): self.calls = []; self.corrected = False; self.row = None
    def acquire(self, query, dest):
        dest = Path(dest); n = len(self.calls)
        r = bundle(dest, start=T0-1000, stop=T0+400000, zero=self.row if self.corrected else None)
        r.update(query=dict(query), query_url='https://fermi.gsfc.nasa.gov/q/%d' % n, submit_met=T0+300000+1000*n)
        self.calls.append(r); time.sleep(0.002); return r


def test_acquisition_final_uses_older_delivery_than_provisional(tmp_path):
    state = state_target(tmp_path); items = {x['t_k']: x for x in state.items()}
    a = state.anchor(items[1000]['orcus_id']); now = T0+400000
    f = Fetch(); acq = Acquisitions(state.data, f)
    A, B, C = items[1000], dict(items[2000]), items[3000]
    w = B['plan']['windows']['bin']; f.row = int((w['met_start'] - (T0-1000)) // 1000)
    # 1) A's PROVISIONAL creates delivery Y (uncorrected)
    Y = acq.obtain(dict(A, phase='PROVISIONAL'), a, now, now)
    # 2) FSSC corrects the data; C's FINAL (its provisional was Y) fetches the corrected delivery X
    f.corrected = True
    X = acq.obtain(dict(C, phase='FINAL', result={'provisional_query_url': Y['query_url']}), a, now, now)
    # 3) B's PROVISIONAL picks the newest candidate, X (corrected)
    Bp = acq.obtain(dict(B, phase='PROVISIONAL'), a, now, now)
    # 4) B's FINAL excludes its provisional URL X and falls back to the older Y
    Bf = acq.obtain(dict(B, phase='FINAL', result={'provisional_query_url': Bp['query_url']}), a, now, now)
    dp = window_digest(Bp, w, a, 'dep'); df = window_digest(Bf, w, a, 'dep')
    print('submits', len(f.calls), '| Y', Y['query_url'][-3:], 'X', X['query_url'][-3:],
          '| B provisional uses', Bp['query_url'][-3:], 'submit_met', Bp['submit_met']-T0,
          '| B FINAL uses', Bf['query_url'][-3:], 'submit_met', Bf['submit_met']-T0)
    print('B bin digest provisional==final ?', dp == df, '| FINAL digest equals uncorrected Y ?', df == window_digest(Y, w, a, 'dep'))
    assert Bf['submit_met'] >= Bp['submit_met'], 'FINAL measured on an older delivery than PROVISIONAL'
