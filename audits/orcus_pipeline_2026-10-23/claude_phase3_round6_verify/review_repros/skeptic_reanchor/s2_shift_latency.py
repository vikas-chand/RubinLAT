"""T0 revised 1 day later. Data appear LATENCY (12 h) after real time (fetch stub models FSSC: full data
only once now_met-LATENCY >= window end). Count fetches and time of the successful measurement vs due."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import common
which = sys.argv[1]
if which=='r5': common.SNAP = common.SNAP.parent.parent/'p3r5verify'/'r5snap'
work, repo = common.setup(f's2_{which}')
from dataclasses import asdict
from engine.tests.test_r5 import T0, target, initialize, prepared, bundle, MockStages, NoAgent
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met, met_from_wall
from engine.rubinlat_run import LATENCY_S
from engine import r5_products as products, r5_daemon as d
from engine.fetch import met_to_mjd
w = work/'x'
state = initialize(w/'data')
t = target(); state.snapshot(t, asdict(t), T0+2000)
full = prepared(w/'full', bundle(w/'rawfull', stop=T0+600000))
part = prepared(w/'part', bundle(w/'rawpart', stop=T0+3100))
if which=='r6':
    from engine.tests.test_r5_round6 import with_sun; with_sun(full['ft2'],100.,20.); with_sun(part['ft2'],100.,20.)
class Stages(MockStages):
    def __init__(s): super().__init__(full); s.fetches=[]
    def fetch(s,item,anchor,snapshot_met,now_met):
        s.fetches.append((item['t_k'],now_met))
        return full if now_met-LATENCY_S >= item['plan']['windows']['cum']['met_stop'] else part
stages=Stages()
clock=[wall_from_met(T0+3000+LATENCY_S+60)]
runner = R5Runner(repo, state, stages=stages, autofix=NoAgent(), clock=lambda: clock[0], lock_path=w/'fermi.lock')
stamp=runner.startup_stamp
d.reconcile(state, None, clock[0], stamp=stamp)
for tk in (1000,2000,3000): runner.one(next(i for i in state.items() if i['t_k']==tk))
clock[0]+=600
t2=target(); t2.meta['t0_met']=T0+86400; t2.t0_mjd=met_to_mjd(T0+86400)
state.snapshot(t2, asdict(t2), met_from_wall(clock[0])); d.reconcile(state, None, clock[0], stamp=stamp)
it=next(i for i in state.items() if i['t_k']==3000)
due=wall_from_met(T0+86400+3000+LATENCY_S); stages.fetches.clear()
start=clock[0]
# drive only this item through its retry_at schedule until it is measured
for _ in range(100):
    it=state.get(it['id'])
    if it['result'] and it['result'].get('records'): break
    clock[0]=max(clock[0],it['retry_at'])
    runner.one(state.get(it['id']))
it=state.get(it['id'])
print(which, 'reconcile->due %.0f s; fetches %d (premature %d); measured at due%+.0f s; data_waits=%d; rerun_pending=%s phase=%s'%(
    due-start, len(stages.fetches), sum(1 for _,m in stages.fetches if m < met_from_wall(due)),
    clock[0]-due, it['data_waits'], it['rerun_pending'], it['phase']))
