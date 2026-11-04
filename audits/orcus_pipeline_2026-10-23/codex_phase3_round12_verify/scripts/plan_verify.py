import json,subprocess,hashlib,re,collections,shutil
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=W/'RubinLAT_data/test_tmp_phase3/round12_replay'
def git(*args,input=None):return subprocess.run(['git','--no-optional-locks',*args],cwd=W,input=input,capture_output=True)
raw=git('status','--porcelain=v1','-z','-uall').stdout
actual={s[3:].decode():s[:2].decode() for s in raw.split(b'\0') if s}
plan=json.loads((R/'path_classification.json').read_text());planned={p['path']:p for p in plan}
core=(R/'core_paths.txt').read_text().splitlines();nul=[p.decode() for p in (R/'core_paths.nul').read_bytes().split(b'\0') if p]
pins=json.loads((R/'commit_source_sha256.json').read_text());hash_mismatch=[p for p,h in pins.items() if hashlib.sha256((W/p).read_bytes()).hexdigest()!=h]
patterns={
 'private-key-header':r'-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----',
 'provider-token':r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-(?:proj-|ant-)?[A-Za-z0-9_-]{24,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{16,})\b',
 'jwt-literal':r'\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b',
 'credential-url':r'https?://[^\s/\x27\x22:]+:[^\s/\x27\x22@]+@',
 'bearer-literal':r'(?i)Bearer\s+[A-Za-z0-9._~+/=-]{16,}',
 'quoted-secret-assignment':r'(?i)[\x27\x22]?(?:api[_-]?key|access[_-]?token|secret|password|authorization|orcus_token)[\x27\x22]?\s*[:=]\s*[\x27\x22][^\x27\x22\n]{4,}[\x27\x22]',
}
scan=[];paths=[];large=[];binary=[]
for name in core:
 p=W/name;b=p.read_bytes()
 if len(b)>1048576:large.append(dict(path=name,bytes=len(b)))
 try:content=b.decode()
 except UnicodeDecodeError:binary.append(name);continue
 for i,line in enumerate(content.splitlines(),1):
  for cls,regex in patterns.items():
   if re.search(regex,line):scan.append(dict(file=name,line=i,pattern_class=cls))
  if re.search(r'/(?:Users|home)/[^/\s]+/',line):paths.append(dict(file=name,line=i,pattern_class='machine-absolute-path'))
(V/'secret_scan.json').write_text(json.dumps(scan,indent=2))
(V/'machine_paths.json').write_text(json.dumps(paths,indent=2))
(V/'secret_scan_locations.txt').write_text(''.join(f"{r['file']}:{r['line']} {r['pattern_class']}\n" for r in scan))
patchroot=V/'ignore_patch';patchroot.mkdir(exist_ok=True);shutil.copyfile(W/'.gitignore',patchroot/'.gitignore')
patch=subprocess.run(['/usr/bin/patch','-p1','--batch','-i',str(R/'gitignore_proposed.patch')],cwd=patchroot,capture_output=True,text=True)
assert patch.returncode==0
checks=['.env','.env.local','.env.example','nested/.env','nested/.env.test','nested/secret.key','nested/cert.pem','.pytest_cache/test','RubinLAT_data/test.fits','engine/tests/fixtures/x.fit','audits/orcus_pipeline_2026-10-23/example.json','engine/fssc_probe.py']
# Use git's own pattern engine in a disposable directory; no index or ref is created/used.
toy=V/'ignore_repo';toy.mkdir(exist_ok=True)
subprocess.run(['git','init','--quiet',str(toy)],check=True)
shutil.copyfile(patchroot/'.gitignore',toy/'.gitignore')
ign={}
for p in checks:
 r=subprocess.run(['git','--no-optional-locks','check-ignore','--no-index',p],cwd=toy,capture_output=True);ign[p]=r.returncode==0
out=dict(status_paths=len(actual),classifications=dict(collections.Counter(p['classification'] for p in plan)),missing_from_plan=sorted(actual.keys()-planned.keys()),not_in_status=sorted(planned.keys()-actual.keys()),status_mismatches=[p for p in actual.keys()&planned.keys() if actual[p]!=planned[p]['status']],core_count=len(core),core_equals_nul=core==nul,pin_count=len(pins),pin_mismatches=hash_mismatch,core_classifications=dict(collections.Counter(planned[p]['classification'] for p in core)),core_not_commit=[p for p in core if planned[p]['classification']!='commit'],commit_missing_from_core=[p['path'] for p in plan if p['classification']=='commit' and p['path'] not in core],large_core=large,binary_core=binary,secret_match_count=len(scan),machine_path_count=len(paths),ignore_patch_exit=patch.returncode,ignore_results=ign,head=git('rev-parse','HEAD').stdout.decode().strip(),branch=git('branch','--show-current').stdout.decode().strip(),core_paths_with_pathspec_magic=[p for p in core if any(c in p for c in '*?[:')])
(V/'plan_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2));print('Secret locations:');print((V/'secret_scan_locations.txt').read_text());print('Machine path locations:');print(json.dumps(paths,indent=2))
