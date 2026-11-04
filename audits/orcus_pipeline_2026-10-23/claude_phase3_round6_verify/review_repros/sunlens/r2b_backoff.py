"""Continue r2: drive the runner from the forced retry_at=now until the re-anchored window's true due time."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import common
work, repo = common.setup('r2b')
from dataclasses import asdict
from engine.tests.test_r5 import T0, target, state_target, prepared, bundle, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine import r5_products as products, r5_daemon as d
from engine.fetch import met_to_mjd
w = work/'x'; state = state_target(w)
b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000)); with_sun(b['ft2'], 100., 20.)
clock = [wall_from_met(T0+2e6)]
stages = MockStages(b)
runner = R5Runner(repo, state, stages=stages, autofix=NoAgent(), clock=lambda: clock[0], lock_path=w/'fermi.lock')
item = next(i for i in state.items() if i['t_k']==200000); runner.one(item)
t = target(); t.meta['t0_met'] = T0+1.9e6; t.t0_mjd = met_to_mjd(T0+1.9e6)
state.reconcile(state.snapshot(t, asdict(t), T0+2e6+1), None, clock[0])
due = state.get(item['id'])['retry_at']; start = clock[0]
d.refresh_code(state, clock[0], stamp=runner.startup_stamp)
calls = 0
while True:
    it = state.get(item['id'])
    if it['retry_at'] > due: break
    clock[0] = max(clock[0], it['retry_at'])
    before = len(stages.calls)
    runner.one(state.get(item['id'])); calls += 1
it = state.get(item['id'])
print('reconcile due = now+%.0f s; premature runner attempts (each a fetch) = %d; data_waits=%d;'
      ' next attempt after due at due+%.0f s' % (due-start, calls, it['data_waits'], it['retry_at']-due))
