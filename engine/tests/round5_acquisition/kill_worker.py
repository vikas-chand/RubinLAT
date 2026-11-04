"""Subprocess worker: run one R5 claim against a fake FSSC. Mode 'kill' hard-exits (as SIGKILL
or power loss would) during the first result-page poll, i.e. after the submit and after
pending.json was written; mode 'ok' serves a ready result page and real FITS."""
import os, sys, socket, time
from pathlib import Path
from types import SimpleNamespace
socket.socket.connect = lambda *a, **k: (_ for _ in ()).throw(AssertionError('network blocked'))
data, repo, mode = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
os.environ['RUBINLAT_R5_MIN_FREE_GB'] = '0'
from astroquery.fermi import FermiLATClass
FermiLATClass.query_object_async = lambda self, c, **kw: 'https://fermi.gsfc.nasa.gov/cgi-bin/LAT/QueryResults.cgi?id=' + mode
from engine.r5_state import R5State
from engine.r5_data import FSSC, Acquisitions
from engine.r5_runner import R5Runner, FollowupStages
from engine.tests.test_r5 import NoAgent
from engine.tests.test_r5_round2 import REAL
PH = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L1_PH00.fits'
SC = 'https://fermi.gsfc.nasa.gov/FTP/fermi/data/lat/queries/L1_SC00.fits'
class Session:
    def request(self, method, url, **kw):
        if mode == 'kill': os._exit(137)
        body = {PH: (REAL/'ph_0000.fits').read_bytes(), SC: (REAL/'ft2.fits').read_bytes()}.get(url, b'')
        return SimpleNamespace(url=url, status_code=200, history=[], headers={}, text='wget %s\nwget %s' % (PH, SC), content=body)
offset = 0 if mode == 'kill' else 100   # keep the 30-s spacing out of the picture
f = FSSC(session=Session(), clock=lambda: time.time() + offset)
state = R5State(data)
r = R5Runner(repo, state, stages=FollowupStages(data, acquisitions=Acquisitions(data, f), repo=repo),
             autofix=NoAgent(), clock=time.time, lock_path=data/'fermi.lock')
r.run(maximum=1, seen=set())
row = state.items()[0]
print(mode, 'state', row['state'], 'pending_query', (row['result'] or {}).get('pending_query', {}).get('query_url') if row['result'] else None,
      'acquisition', (row['result'] or {}).get('acquisition'))
