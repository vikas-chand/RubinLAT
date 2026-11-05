"""GRB position refinement (>0.05 deg): reconcile resets already-run items; r6 refresh_code then marks them
rerun_pending=1, which moves them to claim priority 3 (behind every fresh GCN/source item)."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import common
which = sys.argv[1] if len(sys.argv)>1 else 'r6'
if which=='r5': common.SNAP = common.SNAP.parent.parent/'p3r5verify'/'r5snap'
work, repo = common.setup('r3_'+which)
from dataclasses import asdict
from engine.tests.test_r5 import T0, target, state_target, prepared, bundle, MockStages, NoAgent
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine import r5_products as products, r5_daemon as d
from engine.fetch import met_to_mjd
w = work/'x'
state = state_target(w)               # GRB A, T0
b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000))
if which=='r6':
    from engine.tests.test_r5_round6 import with_sun; with_sun(b['ft2'], 100., 20.)
now = wall_from_met(T0+2e6)
runner = R5Runner(repo, state, stages=MockStages(b), autofix=NoAgent(), clock=lambda: now, lock_path=w/'fermi.lock')
for tk in (1000, 2000, 3000):
    runner.one(next(i for i in state.items() if i['t_k']==tk))
# fresh GRB B, triggered later
tb = target('gcn:other'); tb.meta['t0_met'] = T0+1.5e6; tb.t0_mjd = met_to_mjd(T0+1.5e6)
state.reconcile(state.snapshot(tb, asdict(tb), T0+2e6), None, now)
# GRB A: XRT position moves 0.2 deg
ta = target(); ta.ra = 10.2
state.reconcile(state.snapshot(ta, asdict(ta), T0+2e6+1), None, now)
n = d.refresh_code(state, now, stamp=runner.startup_stamp)
a_items = [i for i in state.items(orcus_id='gcn:test') if i['t_k'] in (1000,2000,3000)]
print(which, 'refresh_code scheduled', n, '; A reset items rerun_pending', [i['rerun_pending'] for i in a_items],
      'retry_at-now', [round(i['retry_at']-now) for i in a_items])
state.ready(now)
order = []
for _ in range(6):
    c = state.claim(exclude=[x[2] for x in order])
    if not c: break
    order.append((c['orcus_id'], c['t_k'], c['id']))
print(which, 'claim order:', [(o, t) for o, t, _ in order])
