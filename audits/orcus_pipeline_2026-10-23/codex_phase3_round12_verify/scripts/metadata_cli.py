"""Independent BSD stat replay of the historical preservation inventory."""
import json,subprocess,time
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=W/'RubinLAT_data/test_tmp_phase3/round12_replay'
count=0;skipped=[];deltas=[];batch=[];start=time.monotonic()
def check(rows):
 proc=subprocess.run(['/usr/bin/stat','-f','%z %m %p %i',*[r[0] for r in rows]],capture_output=True,text=True)
 if proc.returncode:
  # Retain only names/status, never read file contents.
  for row in rows:
   p=subprocess.run(['/usr/bin/stat','-f','%z %m %p %i',row[0]],capture_output=True,text=True)
   if p.returncode:deltas.append(dict(path=row[0],error='missing/inaccessible'));continue
   compare(row,p.stdout.strip())
 else:
  lines=proc.stdout.splitlines();assert len(lines)==len(rows)
  for row,line in zip(rows,lines):compare(row,line)
def compare(row,line):
 size,mtime,mode,inode=line.split();actual=[int(size),int(mtime),int(mode,8),int(inode)];expected=[row[1],row[2]//1000000000,row[3],row[4]]
 if actual!=expected:deltas.append(dict(path=row[0],expected=expected,actual=actual))
for line in (R/'prior_metadata.jsonl').open():
 row=json.loads(line);p=Path(row[0])
 if p.name=='fermitools.lock' or p==W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md' or W/'RubinLAT_data/test_tmp_phase3/ebl_study' in p.parents:skipped.append(row[0]);continue
 batch.append(row);count+=1
 if len(batch)==300:check(batch);batch=[]
if batch:check(batch)
out=dict(checked=count,skipped=skipped,changes=deltas,primitive='/usr/bin/stat: byte size, whole-second mtime, mode, inode (nanoseconds not available in this comparison)',seconds=time.monotonic()-start)
(V/'historical_metadata_cli.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
