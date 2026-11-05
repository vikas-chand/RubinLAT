"""Independent skeptic repro: drive the daemon-cycle reconcile() (state.reconcile over all snapshots + refresh_code),
not refresh_code directly.  Case 'move': GRB XRT refinement 0.2 deg.  Case 'shift': T0 revised 1 day later."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import common
which, case = sys.argv[1], sys.argv[2]
if which=='r5': common.SNAP = common.SNAP.parent.parent/'p3r5verify'/'r5snap'
work, repo = common.setup(f's1_{which}_{case}')
from dataclasses import asdict
from engine.tests.test_r5 import T0, target, initialize, prepared, bundle, MockStages, NoAgent
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met, met_from_wall
from engine import r5_products as products, r5_daemon as d
from engine.fetch import met_to_mjd
w = work/'x'
state = initialize(w/'data')
t = target(); state.snapshot(t, asdict(t), T0+2000)
b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000))
if which=='r6':
    from engine.tests.test_r5_round6 import with_sun; with_sun(b['ft2'], 100., 20.)
clock=[wall_from_met(T0+3000+43200+60)]   # just after the 3000-s checkpoint became due
runner = R5Runner(repo, state, stages=MockStages(b), autofix=NoAgent(), clock=lambda: clock[0], lock_path=w/'fermi.lock')
stamp=runner.startup_stamp
d.reconcile(state, None, clock[0], stamp=stamp)
tks=sorted(i['t_k'] for i in state.items())
print('ladder head', tks[:8])
for tk in (1000,2000,3000):
    runner.one(next(i for i in state.items() if i['t_k']==tk))
print('ran 1000,2000,3000; bin records', [bool(products.current(state.data,'gcn:test',tk,'bin')) for tk in (1000,2000,3000)])
clock[0]+=600
t2 = target()
if case=='move': t2.ra = 10.2
else: t2.meta['t0_met']=T0+86400; t2.t0_mjd=met_to_mjd(T0+86400)
state.snapshot(t2, asdict(t2), met_from_wall(clock[0]))
d.reconcile(state, None, clock[0], stamp=stamp)
now=clock[0]; now_met=met_from_wall(now)
for i in sorted(state.items(orcus_id='gcn:test'), key=lambda i:i['t_k'])[:6]:
    end=i['plan']['windows']['cum']['met_stop']
    print(which, case, 'tk', i['t_k'], 'rev', i['plan']['anchor_revision'], 'rerun_pending', i['rerun_pending'],
          'retry_at-now %.0f'%(i['retry_at']-now), 'window_end-now_met %.0f'%(end-now_met), 'state', i['state'])
state.ready(now)
order=[]
for _ in range(6):
    c=state.claim(exclude=[x[1] for x in order])
    if not c: break
    order.append((c['t_k'],c['id']))
print(which, case, 'claim order', [o for o,_ in order])
