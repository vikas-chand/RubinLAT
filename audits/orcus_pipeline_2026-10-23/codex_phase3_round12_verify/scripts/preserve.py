import os,sys,json,hashlib,subprocess
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2]
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def git(*args):return subprocess.check_output(['git','--no-optional-locks',*args],cwd=W,text=True).strip()
def inventory():
 rows={}
 for root,dirs,files in os.walk(W):
  dirs[:]=[d for d in dirs if Path(root)/d not in (V,W/'RubinLAT_data/test_tmp_phase3/ebl_study')]
  for name in files:
   p=Path(root)/name
   if name=='fermitools.lock':continue
   s=p.lstat();rel=str(p.relative_to(W))
   rows[rel]=[s.st_size,s.st_mtime_ns,s.st_mode,s.st_ino]
 return rows
def state():
 b=json.loads((W/'RubinLAT_data/test_tmp_phase3/round12_replay/baseline.json').read_text())
 files=list(b['protected'])+list(b['live'])+['.gitignore','audits/orcus_pipeline_2026-10-23/REPORT_phase3.md']
 files+=list(b['source_sha256'])+['engine/fssc_probe.py','engine/tests/test_fssc_probe.py']
 files=[p for p in files if not p.endswith('fermitools.lock')]
 return dict(hashes={p:sha(W/p) for p in sorted(set(files))},head=git('rev-parse','HEAD'),refs=git('show-ref'),index=sha(Path(b['index_path'])),status=git('status','--porcelain=v1','-uall'))
if __name__=='__main__':
 if sys.argv[1]=='before':
  (V/'preservation_before.json').write_text(json.dumps(state(),indent=2))
  (V/'metadata_before.json').write_text(json.dumps(inventory()))
  print('Captured initial hashes and metadata')
 else:
  before=json.loads((V/'preservation_before.json').read_text());after=state()
  a=json.loads((V/'metadata_before.json').read_text());b=inventory()
  out=dict(hash_changes=[k for k,v in before['hashes'].items() if after['hashes'].get(k)!=v],metadata_changed=[k for k in a.keys()&b.keys() if a[k]!=b[k]],metadata_added=sorted(b.keys()-a.keys()),metadata_removed=sorted(a.keys()-b.keys()),metadata_files=len(a),git_unchanged=all(before[k]==after[k] for k in ('head','refs','index','status')),live_ledger_sha=after['hashes']['RubinLAT_data/state/ledger.sqlite3'])
  (V/'preservation_final.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
