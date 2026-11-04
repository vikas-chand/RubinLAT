"""Offline CLI outage and read-only copied-ledger demonstrations (no Fermitools)."""
from pathlib import Path
import sys,os,json,shutil,hashlib
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
DATA=ROOT/'RubinLAT_data/test_tmp_phase3/round2_outage_final'
os.environ['RUBINLAT_DATA']=str(DATA);os.environ['RUBINLAT_AUTOFIX_COMMAND']='["/usr/bin/true"]'
from engine.r5_daemon import initialize
from engine.connector import AlertTarget
from engine.fetch import met_to_mjd
from engine.pipeline_common import InfraError,write_json
from engine import r5_daemon,r5_data,rubinlat_orcus
from engine.r5_policy import met_from_wall
import time
class MockOrcus:
    def __init__(self,*a,**k):pass
    def list_sources(self,*a):return []
    def list_gcn_events(self):return []
def unavailable(*a,**k):raise InfraError('Mock FSSC SSL hostname mismatch; no network call')
r5_daemon.OrcusClient=MockOrcus;r5_data.FSSC.acquire=unavailable
state=initialize(DATA);t0=813352628.162212
q=AlertTarget('offline-outage',248.748,26.582,met_to_mjd(t0),'grb','orcus','GCN',orcus_id='offline-outage',
    meta=dict(kind='gcn',t0_met=t0,t0_status='resolved',t0_source='offline fixture',t0_precision_s=1e-6,trigger_streams=['Swift']))
state.reconcile(state.snapshot(q,vars(q),met_from_wall(time.time())))
code=rubinlat_orcus.main(['daemon','--once','--max-per-cycle','1'])
assert code==0 and len(state.incidents())==0 and state.counts().get('failed_infra')==1
AUDIT=Path(__file__).parent
write_json(AUDIT/'phase3_round2_daemon_heartbeat.json',json.loads((DATA/'state/daemon_heartbeat.json').read_text()))
COPY=ROOT/'RubinLAT_data/test_tmp_phase3/round2_dry_run';(COPY/'state').mkdir(parents=True,exist_ok=True)
if not (COPY/'state/ledger.sqlite3').exists():
    shutil.copyfile(ROOT/'RubinLAT_data/state/ledger.sqlite3',COPY/'state/ledger.sqlite3')
file=COPY/'state/ledger.sqlite3';before=hashlib.sha256(file.read_bytes()).hexdigest()
result=r5_daemon.schedule(COPY,dry_run=True)
assert hashlib.sha256(file.read_bytes()).hexdigest()==before
write_json(AUDIT/'schedule_phase3_round2_dry_run.json',result)
print(json.dumps(dict(daemon_exit=code,incidents=0,legacy_rows=result['legacy_rows'],copied_ledger_sha_unchanged=True,
                     lane_hours=result['lane_hours'],mapped_unmerged_lane_hours=result['mapped_unmerged_lane_hours']),indent=2))
