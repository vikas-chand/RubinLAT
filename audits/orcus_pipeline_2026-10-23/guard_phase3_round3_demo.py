"""Constrain the running offline C3 harness disk-demo claim to its requested ranges."""
from pathlib import Path
import json,sqlite3,time
A=Path(__file__).resolve().parent
D=A.parents[1]/'RubinLAT_data/test_tmp_phase3/round3_replay'
path=D/'state/ledger.sqlite3'
record={'reason':'Disk-demo claim must not analyse checkpoints beyond C3 requested ranges. Harness-only retry suppression; no science code change.', 'rows':[]}
seen=set()
for _ in range(3600):
    if path.exists():
        with sqlite3.connect(path,timeout=30) as db:
            rows=db.execute("SELECT id,orcus_id,t_k,retry_at FROM r5_items WHERE (orcus_id='GRB261010A_C3' AND t_k>80000) OR (orcus_id='SN_field_C3' AND t_k>300000)").fetchall()
            for item,oid,tk,retry in rows:
                if item in seen: continue
                db.execute("UPDATE r5_items SET retry_at=? WHERE id=? AND state='waiting_data'",(1e12,item))
                record['rows'].append(dict(id=item,event=oid,t_k=tk,previous_retry_at=retry,temporary_retry_at=1e12));seen.add(item)
        (A/'phase3_round3_demo_guard.json').write_text(json.dumps(record,indent=2)+'\n')
        if any(r['event']=='SN_field_C3' for r in record['rows']):
            print('Guarded',len(record['rows']),'out-of-range harness rows',flush=True)
            break
    time.sleep(2)
else: raise RuntimeError('SN replay did not start within two hours')
