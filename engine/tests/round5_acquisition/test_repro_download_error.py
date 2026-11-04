"""Delivery-content errors raised inside FSSC.acquire after the submit do not carry the pending
query, so the result URL is dropped and the next attempt resubmits. A truncated FITS body
passes acquire's validator, is persisted, then horizons() raises KeyError -> CODE incident."""
import time
from pathlib import Path
import pytest
from engine.tests.test_r5 import state_target, T0
from engine.tests.test_r5_round2 import REAL
from .common import Clock, fake_fssc, runner

PH = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L2610260000_PH00.fits'
SC = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L2610260000_SC00.fits'


class RecordingAgent:
    def __init__(self, state): self.state = state; self.opened = []
    def tick(self): pass
    def open(self, item, stage, exc, paths=()):
        self.opened.append((stage, type(exc).__name__, str(exc)[:60])); self.state.update(item['id'], 'parked')


@pytest.mark.parametrize('body', ['html_error_page', 'truncated_fits'])
def test_acquisition_content_error_drops_pending_truncated_fits_code_incident(tmp_path, toy_repo, monkeypatch, body):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); first = state.items()[0]
    for x in state.items()[1:]: state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    clk = Clock(time.time()); bad = [True]
    raw_ph = (REAL/'ph_0000.fits').read_bytes(); raw_sc = (REAL/'ft2.fits').read_bytes()
    def pages(url):
        if 'QueryResults' in url: return 200, 'wget %s\nwget %s\n' % (PH, SC), b''
        if url == PH:
            if bad[0]:
                return 200, '', (b'<html>503 Service Unavailable</html>' if body == 'html_error_page'
                                 else raw_ph[:int(len(raw_ph)*0.9)])
            return 200, '', raw_ph
        return 200, '', raw_sc
    f, submits = fake_fssc(monkeypatch, clk, pages)
    r = runner(tmp_path, toy_repo, state, f, lambda: clk.wall)
    agent = RecordingAgent(state); r.autofix = agent
    r.run(maximum=1, seen=set(), deadline=clk.mono+600, monotonic=clk.monotonic)
    row = state.get(first['id'])
    pend = sorted(p.relative_to(state.data).as_posix() for p in (state.data/'r5_data').rglob('pending.json'))
    print(body, 'after attempt 1: state', row['state'], 'attempts', row['attempts'], 'ledger pending_query',
          (row['result'] or {}).get('pending_query'), '| pending.json on disk', pend, '| agent incidents', agent.opened)
    # Server recovers; the item is retried as soon as it is due again.
    bad[0] = False; clk.wall += 86400; clk.mono += 1
    if row['state'] == 'parked': state.update(first['id'], 'failed_infra', retry_at=0)  # simulate incident release
    r.run(maximum=1, seen=set(), deadline=clk.mono+600, monotonic=clk.monotonic)
    print(body, 'after attempt 2: submits', len(submits), 'acq dirs', sorted(p.name[:4] for p in (state.data/'r5_data').glob('*/acq_*')),
          'orphan acq dirs without receipt', sum(1 for p in (state.data/'r5_data').glob('*/acq_*') if not (p/'receipt.json').exists()))
    assert len(submits) == 1, 'valid pending query discarded and resubmitted'
