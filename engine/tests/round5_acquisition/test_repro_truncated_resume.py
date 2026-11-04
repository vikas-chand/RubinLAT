"""A truncated PH body passes acquire's FITS check and is persisted. If the budget then runs out
before the SC download, the pending query is resumed later, the truncated file is skipped as
'already downloaded', horizons() raises KeyError and a CODE (autofix) incident opens - on every
resume, because the resumed pending keeps pointing at the same truncated file."""
import time
from engine.tests.test_r5 import state_target
from engine.tests.test_r5_round2 import REAL
from .common import Clock, fake_fssc, runner
from .test_repro_download_error import RecordingAgent, PH, SC


def test_acquisition_content_error_drops_pending_truncated_fits_code_incident_resume(tmp_path, toy_repo, monkeypatch):
    monkeypatch.setenv('RUBINLAT_R5_MIN_FREE_GB', '0')
    state = state_target(tmp_path); A = state.items()[0]['id']
    for x in state.items()[1:]: state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    clk = Clock(time.time()); raw = (REAL/'ph_0000.fits').read_bytes(); dl = []
    deadline = [clk.mono + 600]
    def pages(url):
        if 'QueryResults' in url: return 200, 'wget %s\nwget %s' % (PH, SC), b''
        dl.append(url[-9:])
        if url == PH:
            if len(dl) == 1: clk.mono = deadline[0] + 1; return 200, '', raw[:int(len(raw)*0.9)]  # truncated, then budget out
            return 200, '', raw
        return 200, '', (REAL/'ft2.fits').read_bytes()
    f, submits = fake_fssc(monkeypatch, clk, pages)
    r = runner(tmp_path, toy_repo, state, f, lambda: clk.wall); agent = RecordingAgent(state); r.autofix = agent
    for attempt in range(3):
        r.run(maximum=1, seen=set(), deadline=deadline[0], monotonic=clk.monotonic)
        row = state.get(A)
        print('attempt', attempt, 'state', row['state'], 'outcome', row['outcome'], 'pending kept',
              bool((row['result'] or {}).get('pending_query')), '| downloads so far', dl, '| incidents', len(agent.opened),
              agent.opened[-1][1:] if agent.opened else '')
        if row['state'] == 'parked': state.update(A, 'failed_infra', retry_at=0)   # incident released
        clk.mono += 10; deadline[0] = clk.mono + 600; clk.wall += 3600
    print('submits', len(submits))
    assert len(agent.opened) == 0
