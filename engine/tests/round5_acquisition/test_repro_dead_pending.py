"""A pending FSSC result URL that never yields PH/SC links (server-side failure) or that has
been purged (HTTP 404) is resumed forever: no resubmit, no age limit, no escalation."""
import pytest
from engine.tests.test_r5 import state_target, T0
from engine.r5_policy import wall_from_met
from .common import Clock, fake_fssc, runner


@pytest.mark.parametrize('page', ['never_ready', 'http_404'])
def test_acquisition_dead_pending_forever_starves_final_age(tmp_path, toy_repo, monkeypatch, page):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path)
    first = state.items()[0]
    for x in state.items()[1:]: state.update(x['id'], 'done', finality='FINAL', outcome='merged')  # isolate one checkpoint
    import time; clk = Clock(time.time())  # Supervisor.failure uses real time.time() for INFRA retry_at
    def pages(url):
        if page == 'never_ready': return 200, 'The state of your query is 1 (Query in progress)', b''
        return 404, 'Not Found', b''
    f, submits = fake_fssc(monkeypatch, clk, pages)
    r = runner(tmp_path, toy_repo, state, f, lambda: clk.wall)
    budget_used = []
    for cycle in range(30):
        start = clk.mono
        r.run(maximum=None, seen=set(), deadline=clk.mono + 600, monotonic=clk.monotonic)
        budget_used.append(round(clk.mono - start))
        row = state.get(first['id'])
        clk.wall += 7*86400 / 30  # 30 cycles spread over a week of wall time
        clk.mono += 1
        if cycle in (0, 1, 29):
            print(page, 'cycle', cycle, 'state', row['state'], 'outcome', row['outcome'], 'attempts', row['attempts'],
                  'submits', len(submits), 'pending_url', (row['result'] or {}).get('pending_query', {}).get('query_url'))
    print(page, 'GETs of the same URL:', len(f.session.gets), 'distinct URLs:', len(set(f.session.gets)),
          'claim-budget seconds used per cycle (first 5):', budget_used[:5])
    assert len(submits) > 1, 'dead pending query never resubmitted after a week'
