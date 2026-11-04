"""Near the end of the claim budget FSSC.get shortens the HTTP timeouts to remaining/2. A
server response slower than that raises ReadTimeout while budget still remains, so the
deadline-induced timeout is classified as a genuine transport failure: failed_infra,
attempts+1 and exponential backoff, instead of query_pending with an immediate resume."""
import time
from types import SimpleNamespace
import requests
from engine.tests.test_r5 import state_target
from engine.tests.test_r5_round2 import REAL
from .common import Clock, fake_fssc, runner

PH = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L1_PH00.fits'
SC = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L1_SC00.fits'


def test_acquisition_budget_shortened_timeout_misclassified(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); first = state.items()[0]
    for x in state.items()[1:]: state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    clk = Clock(time.time())
    f, submits = fake_fssc(monkeypatch, clk, lambda url: None)
    seen_timeouts = []
    class Session:
        gets = []
        def request(self, method, url, timeout=None, **kw):
            seen_timeouts.append((url[-8:], round(clk.mono, 1), timeout))
            if 'QueryResults' in url:
                text = 'wget %s\nwget %s' % (PH, SC) if clk.mono >= 585 else 'Query in progress'
                return SimpleNamespace(url=url, status_code=200, history=[], headers={}, text=text, content=b'')
            latency = 10.0                       # FSSC slow but well inside the normal 35-s read timeout
            if latency > timeout[1]:
                clk.mono += timeout[1]; raise requests.ReadTimeout('read timed out')
            clk.mono += latency
            return SimpleNamespace(url=url, status_code=200, history=[], headers={}, text='',
                                   content=(REAL/'ph_0000.fits').read_bytes() if url == PH else (REAL/'ft2.fits').read_bytes())
    f.session = Session()
    r = runner(tmp_path, toy_repo, state, f, lambda: clk.wall)
    deadline = clk.mono + 600
    r.run(maximum=None, seen=set(), deadline=deadline, monotonic=clk.monotonic)
    row = state.get(first['id'])
    print('download GET (url tail, mono, timeout):', seen_timeouts[-1], '| budget left after timeout:', round(deadline - clk.mono, 1))
    print('row state', row['state'], 'outcome', row['outcome'], 'attempts', row['attempts'],
          'retry_in_s', round(row['retry_at'] - time.time()), 'pending kept', bool((row['result'] or {}).get('pending_query')))
    assert row['outcome'] == 'query_pending' and row['attempts'] == 0
