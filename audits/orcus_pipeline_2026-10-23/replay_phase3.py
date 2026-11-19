"""Offline scratch-only phase-3 replay, including the documented cache limitations."""
from pathlib import Path
import contextlib
import json
import os
import sys
import time
import uuid
from dataclasses import asdict
from astropy.io import fits
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
DATA=ROOT/'RubinLAT_data/test_tmp_phase3'/('replay_'+uuid.uuid4().hex[:10])
os.environ['RUBINLAT_DATA']=str(DATA)
os.environ['RUBINLAT_AUTOFIX_COMMAND']='["/usr/bin/true"]'
from engine.connector import AlertTarget
from engine.fetch import met_to_mjd
from engine.pipeline_common import ConfigError,InfraError,file_lock,write_json
from engine.product_store import sha256,file_record
from engine.r5_daemon import initialize
from engine.r5_runner import R5Runner,FollowupStages
from engine.r5_data import merge_acquisitions,horizons
from engine.r5_policy import wall_from_met
from engine import r5_daemon,r5_products

SOURCE=Path('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r6_isoedisp')
T0=520905605.

class NoAgent:
    def tick(self):pass
    def open(self,*args,**kwargs):raise AssertionError('Replay must never launch an autofix agent')

class CachedStages(FollowupStages):
    def __init__(self,data,bundle):
        super().__init__(data);self.bundle=bundle;self.horizon=T0
    def fetch(self,item,anchor,snapshot_met,now_met):
        b=dict(self.bundle)
        b['evidence']=dict(ft1_horizon=self.horizon,ft2_horizon=self.horizon,snapshot_met=snapshot_met,
                          query_url='OFFLINE cached replay; not an FSSC receipt')
        return b
    def measure(self,*args,**kwargs):
        # The evidence below proves these cached photons cannot represent the
        # required SHORT selection. Fail closed instead of inventing fit values.
        raise ConfigError('PARTIAL replay: cached selected.fits has ZENITH_ANGLE 0:100; SHORT requires 0:105; raw photons unavailable')

state=initialize(DATA)
t=AlertTarget('R5_SN2017egm_cache_replay',154.773,46.453,met_to_mjd(T0),'grb','offline','GCN',
              orcus_id='gcn:phase3-replay',meta=dict(kind='gcn',trigger_streams=['Swift'],t0_status='resolved',
              t0_met=T0,t0_source='synthetic replay anchor; not the SN physical trigger',t0_precision_s=0.))
state.reconcile(state.snapshot(t,asdict(t),T0+2000000))
receipt=dict(ph_files=[str(SOURCE/'selected.fits')],sc_files=[str(SOURCE/'ft2.fits')])
source_hashes={p:sha256(p) for p in receipt['ph_files']+receipt['sc_files']}
b=merge_acquisitions([receipt],DATA/'cached_union')
stages=CachedStages(DATA,b)
runner=R5Runner(ROOT,state,stages=stages,autofix=NoAgent(),clock=lambda:wall_from_met(T0+2000000),lock_held=True)
measured=[]
# This is the machine-wide lock specified by Step C, acquired exactly once.
with file_lock(ROOT/'RubinLAT_data/state/fermitools.lock'):
    for tk in [*range(1000,10001,1000),20000]:
        item=next(r for r in state.items() if r['t_k']==tk)
        stages.horizon=T0+tk
        state.update(item['id'],'running');started=time.monotonic()
        runner.one(state.get(item['id']))
        after=state.get(item['id'])
        measured.append(dict(t_k=tk,wall_seconds=time.monotonic()-started,state=after['state'],outcome=after['outcome'],
                             finality=after['finality'],config_message=after['config_message'],fit_count=0,
                             timing_kind='cached-input coverage/scheduler plumbing; not SHORT science cost'))
site=r5_products.render(DATA,state,t.orcus_id)
assert all(sha256(p)==v for p,v in source_hashes.items())
with fits.open(SOURCE/'ft2.fits') as h:
    d=h['SC_DATA'].data
    cuts=np.r_[0,np.where(d['START'][1:]>d['STOP'][:-1]+1e-6)[0]+1,len(d)]
    max_span=max(float(d['STOP'][j-1]-d['START'][i]) for i,j in zip(cuts[:-1],cuts[1:]))

# Exercise the actual CLI dispatch for daemon --once with mocked Orcus and FSSC.
from engine.rubinlat_orcus import main
from engine.r5_data import FSSC
import requests
class OutageSession:
    def request(self,*args,**kwargs):raise requests.exceptions.SSLError('hostname mismatch')
class OutageStages:
    def fetch(self,item,anchor,snapshot_met,now_met):
        p=item['plan']
        return FSSC(OutageSession()).submit(dict(ra=p['ra'],dec=p['dec'],radius_deg=p['radius_deg'],
                  met_start=p['t0_met'],met_stop=p['windows']['cum']['met_stop'],emin=100.,emax=1e5))
class MockOrcus:
    def __init__(self,**kwargs):pass
    def list_sources(self,*args):return []
    def list_gcn_events(self):
        raw=json.loads((ROOT/'engine/tests/fixtures/phase3/gcn_event_SWIFT_2026-10-17T16-05-05.json').read_text())
        return [raw.get('data',raw)]
real_runner=r5_daemon.R5Runner
r5_daemon.OrcusClient=MockOrcus
r5_daemon.R5Runner=lambda repo,state,**kw: real_runner(repo,state,stages=OutageStages(),autofix=NoAgent(),**kw)
OUTAGE=DATA.parent/('outage_'+uuid.uuid4().hex[:10]);os.environ['RUBINLAT_DATA']=str(OUTAGE)
assert main(['daemon','--once','--max-per-cycle','1'])==0
heart=json.loads((OUTAGE/'state/daemon_heartbeat.json').read_text())
assert heart['r5'].get('failed_infra')==1 and heart['last_error']

# Read-only forecast against the previously copied live DB; no writes or HTTP.
COPY=ROOT/'RubinLAT_data/test_tmp_phase3/baseline/ledger_copy'
os.environ['RUBINLAT_DATA']=str(COPY)
before=sha256(COPY/'state/ledger.sqlite3')
with (ROOT/'audits/orcus_pipeline_2026-10-23/schedule_phase3_dry_run.json').open('w') as stream:
    with contextlib.redirect_stdout(stream):assert main(['schedule','--dry-run'])==0
assert sha256(COPY/'state/ledger.sqlite3')==before
costs=dict(verdict='PARTIAL',event=t.name,checkpoints=len(measured),measurements=measured,source_hashes=source_hashes,
           cache_limitations=['selected photons have zenith<=100 rather than SHORT <=105',
                              f'FT2 maximum contiguous span {max_span:.6f} s; cumulative 10 ks contains gaps'],
           scientific_fits=0,fermitools_calls=0,site=site,scratch_root=str(DATA),outage_root=str(OUTAGE),heartbeat=heart)
write_json(ROOT/'audits/orcus_pipeline_2026-10-23/phase3_costs.json',costs)
print(json.dumps(dict(verdict='PARTIAL',replay_root=str(DATA),outage_heartbeat=heart,checkpoints=len(measured)),indent=2))
