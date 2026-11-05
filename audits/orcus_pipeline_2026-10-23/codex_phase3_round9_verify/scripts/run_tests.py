import os,sys,pathlib,shutil,subprocess,hashlib,tarfile,json,time
B=pathlib.Path(__file__).resolve().parents[1];W=B.parents[2]
tar=pathlib.Path('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round8_worktree.tar.gz')
sha=hashlib.sha256(tar.read_bytes()).hexdigest();assert sha.startswith('eb659119')
old=B/'scratch/round8';new=B/'scratch/current';old.mkdir(exist_ok=True);new.mkdir(exist_ok=True)
if not (old/'engine').exists():
 with tarfile.open(tar) as t:
  for m in t.getmembers():
   assert '..' not in pathlib.Path(m.name).parts and not m.issym() and not m.islnk(),m.name
  t.extractall(old)
for name in ['engine','code','skills','env','ops','notes','audits']:
 if (W/name).exists() and not (new/name).exists():shutil.copytree(W/name,new/name,ignore=shutil.ignore_patterns('__pycache__','.pytest_cache'))
for name in ['PROJECT_BRIEF.md','AUDIT_PROTOCOL.md','.gitignore']:
 shutil.copyfile(W/name,new/name)
# Add only the prescribed new test files to round8 scratch, preserving the extracted engine.
for name in ['test_r5_round9.py','moon_reference.py']:shutil.copyfile(W/'engine/tests'/name,old/'engine/tests'/name)
env=os.environ.copy();env['PYTHONPATH']=str(B/'scripts');env['PYTEST_DISABLE_PLUGIN_AUTOLOAD']='1';env['GIT_OPTIONAL_LOCKS']='0'
results=[]
for label,root,paths,cat in [('unset',new,['engine/tests','code/tests'],None),('set',new,['engine/tests','code/tests'],'/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'),('round8_negative',old,['engine/tests/test_r5_round9.py'],None)]:
 if cat is None:env.pop('RUBINLAT_FGL',None)
 else:env['RUBINLAT_FGL']=cat
 cmd=[sys.executable,'-B','-m','pytest',*paths,'-q','--tb=short','-p','no:cacheprovider','--basetemp',str(B/'scratch'/('pytest_'+label))]
 start=time.monotonic()
 with (B/'outputs'/('pytest_'+label+'.log')).open('w') as log:r=subprocess.run(cmd,cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT)
 results.append(dict(label=label,command=cmd,returncode=r.returncode,seconds=time.monotonic()-start,RUBINLAT_FGL=cat));(B/'outputs/test_runs.json').write_text(json.dumps(dict(snapshot_sha256=sha,runs=results),indent=2))
 print(label,r.returncode,flush=True)
