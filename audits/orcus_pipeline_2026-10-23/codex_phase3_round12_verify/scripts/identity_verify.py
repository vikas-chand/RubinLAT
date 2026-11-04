import os,subprocess,sys,json,shutil,concurrent.futures
from pathlib import Path
from run_suites import environment
V=Path(__file__).resolve().parents[1];W=V.parents[2]
# Fresh APFS clones, excluding test/scratch trees and the shared Fermitools lock.
base=V/'live_copy';base.mkdir(exist_ok=True)
for p in (W/'RubinLAT_data').iterdir():
 if p.name.startswith('test_tmp') or p.name in ('tmp','pycache','.mpl'):continue
 if p.name=='state':
  (base/'state').mkdir()
  for f in p.iterdir():
   if f.name=='fermitools.lock':continue
   subprocess.run(['/bin/cp','-cR',str(f),str(base/'state'/f.name)],check=True)
 else:subprocess.run(['/bin/cp','-cR',str(p),str(base/p.name)],check=True)
for name in ('round11','round12'):
 subprocess.run(['/bin/cp','-cR',str(base),str(V/f'live_{name}')],check=True)
def one(label):
 repo=V/'phase3_round11' if label=='round11' else W
 env=environment('identity_env_'+label,repo=repo);env.update(RUBINLAT_DATA=str(V/f'live_{label}'),RUBINLAT_CONDA_PREFIX='/Users/salim/anaconda3/envs/threeML')
 with (V/f'identity_{label}.log').open('w') as f:
  rc=subprocess.call(['/Users/salim/anaconda3/bin/python','-B',str(V/'scripts/identity_child.py'),str(V/f'live_{label}'),label,str(repo)],cwd=repo,env=env,stdout=f,stderr=subprocess.STDOUT)
 print(label,rc,flush=True)
 return rc
with concurrent.futures.ThreadPoolExecutor(2) as ex:codes=list(ex.map(one,['round11','round12']))
assert codes==[0,0],codes
