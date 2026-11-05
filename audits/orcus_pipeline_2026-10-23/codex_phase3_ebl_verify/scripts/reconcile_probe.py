"""Behavioral redshift-only change probe, exclusively on another private ledger copy."""
from pathlib import Path
import sys,json,shutil,sqlite3,copy,os
V=Path(__file__).resolve().parents[1];O=V/'outputs';W=V.parents[2];sys.path.insert(0,str(W))
os.environ['TMPDIR']=str(O/'tmp')
D=O/'reconcile_copy';(D/'state').mkdir(parents=True,exist_ok=True)
for p in (O/'live_state_copy').glob('ledger.sqlite3*'):shutil.copyfile(p,D/'state'/p.name)
from engine.r5_state import R5State
st=R5State(D)
with st.connect() as db:
 row=dict(db.execute("SELECT s.* FROM r5_events e JOIN r5_snapshots s ON s.id=e.snapshot_id WHERE e.status='ACTIVE' AND json_extract(s.payload,'$.redshift') IS NOT NULL LIMIT 1").fetchone())
p=json.loads(row['payload']);raw=json.loads(row['raw']);oid=p['orcus_id']
def evidence():
 with st.connect() as db:
  e=dict(db.execute('SELECT * FROM r5_events WHERE orcus_id=?',(oid,)).fetchone());n=db.execute('SELECT count(*) FROM r5_items WHERE orcus_id=?',(oid,)).fetchone()[0]
  return dict(anchor_revision=e['anchor_revision'],snapshot_id=e['snapshot_id'],items=n,anchor=st.anchor(oid))
before=evidence();snap=st.snapshot(p,raw,row['snapshot_met']);st.reconcile(snap,now=1793120400.);baseline=evidence()
p['redshift']=.73;rr=copy.deepcopy(raw);rr.get('source',rr)['redshift']=.73
snap2=st.snapshot(p,rr,row['snapshot_met']+1);st.reconcile(snap2,now=1793120401.);after=evidence()
out=dict(orcus_id=oid,original_redshift=.03,test_redshift=.73,baseline_reconcile_changed_anchor=before['anchor']!=baseline['anchor'],snapshot_hash_changed=snap['sha256']!=snap2['sha256'],redshift_changed_anchor=baseline['anchor']!=after['anchor'],before=before,baseline=baseline,after=after)
(O/'redshift_reconciliation_probe.json').write_text(json.dumps(out,indent=2)+'\n');print({k:v for k,v in out.items() if k not in ['before','baseline','after']})
