"""Round-5 records (digest without recipe) + first round-6 delivery: propagate_delivery requeues every done
checkpoint of the event at once as 'delivery_changed' (outside refresh_code's 8-item bound)."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import common
work, repo = common.setup('r4')
import copy
from engine.tests.test_r5 import T0, state_target, prepared, bundle, MockStages, NoAgent
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine.r5_data import window_inputs
from engine.product_store import digest
from engine import r5_products as products
w = work/'x'; state = state_target(w)
b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000))
now = wall_from_met(T0+2e6)
runner = R5Runner(repo, state, stages=MockStages(b), autofix=NoAgent(), clock=lambda: now, lock_path=w/'fermi.lock')
dep = runner.startup_stamp['dep_set_sha']
def r5_plan(plan):
    p = copy.deepcopy(plan); p.pop('fingerprint')
    for win in p['windows'].values():
        win['recipe']['settings'].pop('sun_cut_deg', None); win['recipe']['settings'].pop('sun_flag_deg', None)
    p['fingerprint'] = digest(p); return p
def r5_digest(window, anchor):
    parts = window_inputs(b, window); parts.update(anchor={k:anchor[k] for k in ('t0_met','ra','dec','delta_s')}, dep_set_sha=dep)
    return digest(parts)
items = [i for i in state.items() if i['t_k']<=100000]
for it in items:
    plan = r5_plan(it['plan']); anchor = state.anchor(it['orcus_id'], plan['anchor_revision'])
    for role in ('bin','cum'):
        products.publish(state.data, dict(orcus_id=it['orcus_id'], name='x'), plan, role, 'SUMMARY', dict(outcome='ok', livetime=1.),
            evidence=dict(submit_met=0), inputs=[], science_digest=r5_digest(plan['windows'][role], anchor),
            stamp=dict(dep_set_sha=dep), finality='FINAL')
    state.update(it['id'], 'done', plan=plan, finality='FINAL', phase='FINAL', outcome='ok', result=dict(submit_met=0, dep_set_sha=dep))
new = next(i for i in state.items() if i['t_k']==200000)
runner.propagate_delivery(new, b)
after = [state.get(i['id']) for i in items]
print('done round-5-format checkpoints:', len(items))
print('requeued by propagate_delivery:', sum(i['rerun_pending'] for i in after),
      'reasons:', sorted({(i['result'] or {}).get('rerun_reason') for i in after}))
