"""After a T0 revision, refresh_code's new fingerprint test requeues reset items at retry_at=now,
even when their re-anchored window has not ended yet (round 5 left them at their due time)."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import common
which = sys.argv[1] if len(sys.argv)>1 else 'r6'
if which=='r5':
    common.SNAP = common.SNAP.parent.parent/'p3r5verify'/'r5snap'
work, repo = common.setup('r2_'+which)
import json, inspect
from dataclasses import asdict
from engine.tests.test_r5 import T0, target, state_target, prepared, bundle, MockStages, NoAgent
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met, met_from_wall
from engine import r5_products as products, r5_daemon as d
from engine.fetch import met_to_mjd
w = work/'x'
state = state_target(w)
b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000))
if which=='r6':
    from engine.tests.test_r5_round6 import with_sun; with_sun(b['ft2'], 100., 20.)
now = wall_from_met(T0+2e6)
runner = R5Runner(repo, state, stages=MockStages(b), autofix=NoAgent(), clock=lambda: now, lock_path=w/'fermi.lock')
item = next(i for i in state.items() if i['t_k']==200000)
runner.one(item)
print('ran t_k=200000; bin record?', bool(products.current(state.data, item['orcus_id'], 200000, 'bin')))
# T0 revised later by 1.9e6 s (e.g. optical first detection retracted / revised)
t = target(); t.meta['t0_met'] = T0+1.9e6; t.t0_mjd = met_to_mjd(T0+1.9e6)
snap = state.snapshot(t, asdict(t), T0+2e6+1); state.reconcile(snap, None, now)
it = state.get(item['id'])
end = it['plan']['windows']['cum']['met_stop']
print('after reconcile: window end - now_met = %.0f s; retry_at - now = %.0f s; rerun_pending=%s' % (end-met_from_wall(now), it['retry_at']-now, it['rerun_pending']))
kw = dict(stamp=runner.startup_stamp)
n = d.refresh_code(state, now, **kw)
it = state.get(item['id'])
print('refresh_code scheduled', n, '; item retry_at - now = %.0f s; rerun_pending=%s state=%s' % (it['retry_at']-now, it['rerun_pending'], it['state']))
