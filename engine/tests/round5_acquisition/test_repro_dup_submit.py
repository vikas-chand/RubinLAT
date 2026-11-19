"""A slow FSSC (result not ready within one claim budget) makes each new cycle claim a
different checkpoint of the SAME backlog event, which cannot see the outstanding pending query
of its sibling and submits an (almost) identical new query."""
import json, os
from engine.tests.test_r5 import state_target, T0
from engine.r5_policy import wall_from_met
from .common import Clock, fake_fssc, runner, quota


def test_acquisition_sibling_checkpoints_duplicate_submits(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path)
    clk = Clock(wall_from_met(T0+2e6))
    f, submits = fake_fssc(monkeypatch, clk, lambda url: (200, 'The state of your query is 1 (Query in progress)', b''))
    r = runner(tmp_path, toy_repo, state, f, clk.time)
    for cycle in range(4):
        deadline = clk.mono + 600
        out = r.run(maximum=None, seen=set(), deadline=deadline, monotonic=clk.monotonic)
        rows = [x for x in state.items() if (x.get('result') or {}).get('pending_query')]
        print('cycle', cycle, 'claimed', out['claimed'], 'submits', len(submits),
              'items_with_pending', sorted((x['t_k'], x['result']['pending_query']['query_url'][-2:]) for x in rows))
        clk.wall += 60  # inter-cycle gap
    print('distinct obsdates submitted:', [s['obsdates'] for s in submits])
    print('quota stamps:', len(quota(os.environ['RUBINLAT_FSSC_RATE_STATE'])))
    assert len(submits) == 1, 'pending query of one checkpoint was resubmitted by its siblings'
