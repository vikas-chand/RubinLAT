"""One never-completing PROVISIONAL pending query (claim class 0/1) is re-claimed ahead of every
FINAL/rerun item (class 3) in every cycle and polls until the cycle deadline, so FINAL work on
the whole data root is never claimed."""
import json, time
from engine.tests.test_r5 import state_target, T0
from engine.r5_policy import wall_from_met
from .common import Clock, fake_fssc, runner


def test_acquisition_dead_pending_forever_starves_final_fairness(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); items = {x['t_k']: x for x in state.items()}
    A, B = items[1000]['id'], items[2000]['id']
    for tk, x in items.items():
        if tk not in (1000, 2000): state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    # B already measured PROVISIONAL and is now due for its FINAL pass.
    state.update(B, 'waiting_data', phase='FINAL', finality='PROVISIONAL', retry_at=0,
                 result={'provisional_query_url': 'https://fermi.gsfc.nasa.gov/q/old'})
    clk = Clock(wall_from_met(T0+2e6))
    f, submits = fake_fssc(monkeypatch, clk, lambda url: (200, 'The state of your query is 1 (Query in progress)', b''))
    r = runner(tmp_path, toy_repo, state, f, clk.time)
    for cycle in range(12):                    # two hours of 10-minute daemon cycles
        r.run(maximum=None, seen=set(), deadline=clk.mono + 600, monotonic=clk.monotonic)
        clk.wall += 1; clk.mono += 1
    claims = {}
    for line in (state.data/'logs/pipeline_events.jsonl').read_text().splitlines():
        e = json.loads(line)
        if e['stage'] == 'r5_checkpoint' and e['status'] == 'start': claims[e['item']] = claims.get(e['item'], 0) + 1
    print('claims over 12 cycles: A (PROVISIONAL, dead pending) =', claims.get(A, 0), '| B (FINAL due) =', claims.get(B, 0),
          '| B state', state.get(B)['state'], '| submits', len(submits))
    assert claims.get(B, 0) > 0, 'FINAL checkpoint never claimed while a dead pending query exists'


def test_acquisition_dead_pending_forever_starves_final_deferred_priority(tmp_path):
    state=state_target(tmp_path);rows=state.items()
    for row in rows:state.update(row['id'],'queued',outcome='query_pending',retry_at=0)
    state.update(rows[-1]['id'],'queued',phase='FINAL',outcome='ok',retry_at=1)
    assert state.claim()['id']==rows[-1]['id']
