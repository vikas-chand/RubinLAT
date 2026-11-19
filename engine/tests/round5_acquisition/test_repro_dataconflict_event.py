"""A delivery whose FT2 chunks conflict raises DataConflict ('retryable data delivery') in
acquisition_bundle AFTER its receipt was written. The receipt is never marked, so every retry
re-selects the same conflicting acquisition from the candidate list and fails again; the
item never re-queries, even though FSSC would now return a consistent delivery."""
import io, time
from types import SimpleNamespace
import numpy as np
from astropy.io import fits
from engine.tests.test_r5 import state_target
from engine.tests.test_r5_round2 import REAL
from engine.tests.phase3_archive import select_hdu
from .common import Clock, fake_fssc, runner

def chunk(rows_mask, bump=False):
    with fits.open(REAL/'ft2.fits') as src:
        h = fits.HDUList([x.copy() for x in src]); h['SC_DATA'] = select_hdu(src['SC_DATA'], rows_mask)
        if bump: h['SC_DATA'].data['LIVETIME'][0] *= 0.5     # duplicate START, conflicting value
        b = io.BytesIO(); h.writeto(b); return b.getvalue()


def test_acquisition_dataconflict_delivery_wedges_event_runner(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); first = state.items()[0]
    pass
    n = len(fits.getdata(REAL/'ft2.fits', 'SC_DATA')); idx = np.arange(n)
    sc0, sc1 = chunk(idx < 1000), chunk(idx >= 999, bump=True)
    good = (REAL/'ft2.fits').read_bytes(); ph = (REAL/'ph_0000.fits').read_bytes()
    clk = Clock(time.time())
    base = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/'
    def pages(url):
        q = url.split('id=Q')[-1] if 'QueryResults' in url else None
        if q == '1': return 200, 'wget %sA_PH00.fits wget %sA_SC00.fits wget %sA_SC01.fits' % (base, base, base), b''
        if q: return 200, 'wget %sB_PH00.fits wget %sB_SC00.fits' % (base, base), b''
        body = {'A_PH00': ph, 'A_SC00': sc0, 'A_SC01': sc1, 'B_PH00': ph, 'B_SC00': good}[url.split('/')[-1][:-5]]
        return 200, '', body
    f, submits = fake_fssc(monkeypatch, clk, pages)
    r = runner(tmp_path, toy_repo, state, f, lambda: clk.wall)
    for attempt in range(3):
        r.run(maximum=None, seen=set(), deadline=clk.mono+600, monotonic=clk.monotonic)
        clk.wall += 86400; clk.mono += 1
    rows = state.items()
    import json
    failed_ids = {json.loads(l)['item'] for l in (state.data/'logs/pipeline_events.jsonl').read_text().splitlines() if '"fetch"' in l and 'failed' in l}
    print('checkpoints in event', len(rows), '| distinct checkpoints that failed fetch with the same receipt', len(failed_ids),
          '| states', sorted({x['state'] for x in rows}), '| any measured', any((x['result'] or {}).get('records') for x in rows))
    row = state.get(first['id'])
    errors = [l for l in (state.data/'logs/pipeline_events.jsonl').read_text().splitlines() if '"fetch"' in l and 'failed' in l]
    print('after 6 daily retries: state', row['state'], 'attempts', row['attempts'], 'submits', len(submits),
          'fetch failures', len(errors), 'receipts', len(list((state.data/'r5_data').rglob('receipt.json'))))
    print('last error:', r.last_error)
    assert len(submits) > 1 or row['state'] != 'failed_infra'
