import subprocess,concurrent.futures,json
from pathlib import Path
from run_suites import environment
V=Path(__file__).resolve().parents[1];W=V.parents[2]
for label in ('round11','round12'):subprocess.run(['/bin/cp','-cR',str(V/'live_copy'),str(V/f'live_{label}')],check=True)
def one(label):
 repo=V/'phase3_round11' if label=='round11' else W
 env=environment('identity_env_'+label,repo=repo);env.update(RUBINLAT_DATA=str(V/f'live_{label}'),RUBINLAT_CONDA_PREFIX='/Users/salim/anaconda3/envs/threeML')
 with (V/f'identity_{label}.log').open('w') as f:
  rc=subprocess.call(['/Users/salim/anaconda3/bin/python','-B',str(V/'scripts/identity_child.py'),str(V/f'live_{label}'),label,str(repo)],cwd=repo,env=env,stdout=f,stderr=subprocess.STDOUT)
 print(label,rc,flush=True);return rc
with concurrent.futures.ThreadPoolExecutor(2) as ex:codes=list(ex.map(one,['round11','round12']))
assert codes==[0,0],codes
