"""Check verifier-start hashes and all pre-existing evidence file stats."""
import pathlib,json,hashlib,os
B=pathlib.Path(__file__).resolve().parents[1];W=B.parents[2]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for buf in iter(lambda:f.read(8*1024*1024),b''):h.update(buf)
 return h.hexdigest()
base=json.loads((B/'outputs/baseline_hashes.json').read_text());changed=[]
for name,digest in base.items():
 p=pathlib.Path(name)
 if not p.exists() or sha(p)!=digest:changed.append(name)
meta=json.loads((B/'outputs/baseline_evidence_stat.json').read_text());stat_changed=[]
for name,old in meta.items():
 p=pathlib.Path(name)
 if not p.exists():stat_changed.append(dict(path=name,change='missing'));continue
 st=p.stat()
 if [st.st_size,st.st_mtime_ns]!=old:stat_changed.append(dict(path=name,old=old,new=[st.st_size,st.st_mtime_ns]))
added=[]
for p in (W/'RubinLAT_data/test_tmp_phase3').rglob('*'):
 if B in p.parents:continue
 if p.is_file() and str(p) not in meta:added.append(str(p))
ledger=sha(W/'RubinLAT_data/state/ledger.sqlite3');out=dict(hashed_files=len(base),hash_changes=changed,evidence_files=len(meta),evidence_stat_changes=stat_changed,unexpected_evidence_files=added,live_ledger_sha256=ledger,live_ledger_unchanged=ledger=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8',scope='Full hashes for engine/code/report/live state+logs and top-level round9 artifacts; size/mtime for all earlier and round9 evidence. No SQLite connection opened to live ledger.')
(B/'outputs/preservation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert not changed and not stat_changed and not added and out['live_ledger_unchanged']
