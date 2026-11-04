import tarfile,hashlib,json,difflib,subprocess
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2];A=Path('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23')
rows={};versions={}
for label in ('phase2_baseline','phase3_baseline',*[f'phase3_round{i}' for i in range(1,13)]):
 p=A/f'{label}_worktree.tar.gz'
 with tarfile.open(p) as tf:
  members={m.name.removeprefix('./'):m for m in tf.getmembers() if m.isfile()}
  versions[label]={name:tf.extractfile(members[name]).read() for name in ('engine/prep.py','engine/rubinlat_search.py') if name in members}
  rows[label]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'protected_sha256':{n:hashlib.sha256(b).hexdigest() for n,b in versions[label].items()}}
  if label in ('phase3_round11','phase3_round12'):
   dest=V/label;dest.mkdir(exist_ok=True)
   for name,m in members.items():
    target=dest/name
    assert target.resolve().is_relative_to(dest.resolve())
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(tf.extractfile(m).read())
assert rows['phase3_round11']['sha256'].startswith('d2bac0b71647541d')
assert rows['phase3_round12']['sha256'].startswith('5f155de92cf7fbe0')
for name in ('engine/prep.py','engine/rubinlat_search.py'):
 old=subprocess.check_output(['git','--no-optional-locks','show',f'HEAD:{name}'],cwd=W)
 sequence={'HEAD':old,**{k:v[name] for k,v in versions.items()}}
 out=[];prevlabel,prev=next(iter(sequence.items()))
 for label,body in list(sequence.items())[1:]:
  if body!=prev:out+=difflib.unified_diff(prev.decode().splitlines(True),body.decode().splitlines(True),fromfile=f'{prevlabel}/{name}',tofile=f'{label}/{name}')
  prevlabel,prev=label,body
 (V/(Path(name).stem+'_history.diff')).write_text(''.join(out))
old=V/'phase3_round11';new=V/'phase3_round12'
a={str(p.relative_to(old)):p.read_bytes() for p in old.rglob('*') if p.is_file()}
b={str(p.relative_to(new)):p.read_bytes() for p in new.rglob('*') if p.is_file()}
rows['delta_11_12']={'changed':[n for n in a.keys()&b.keys() if a[n]!=b[n]],'new':sorted(b.keys()-a.keys()),'removed':sorted(a.keys()-b.keys())}
(V/'snapshots.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows['delta_11_12'],indent=2))
