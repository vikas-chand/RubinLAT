from pathlib import Path
import fcntl,time,json,hashlib
import numpy as np
from scipy.optimize import brentq
S=Path(__file__).resolve().parents[1];W=S.parents[2];O=S/'outputs'
t0=time.monotonic()
with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 import pyLikelihood as p
 factory=p.FunctionFactory();p.AppHelpers_addFunctionPrototypes(factory)
 f=factory.create('EblAtten::PowerLaw2');f.setParam('Integral',1.);f.setParam('LowerLimit',100.);f.setParam('UpperLimit',1e5)
 e=np.geomspace(.1,100,601);zs=[.03,.1,.3,.5,1,2,3,4]
 f.setParam('tau_norm',0.);plain=np.array([f(p.dArg(v*1000)) for v in e]);f.setParam('tau_norm',1.)
 result=dict(implementation='Fermitools EblAtten::PowerLaw2',energy_GeV=e.tolist(),redshifts=zs,models={})
 for model,num in [('dominguez',10),('gilmore',14)]:
  f.setParam('ebl_model',num);grids=[];roots=[]
  for z in zs:
   f.setParam('redshift',z)
   grids.append((-np.log(np.array([f(p.dArg(v*1000)) for v in e])/plain)).tolist())
   def tau(loge):
    v=10**loge*1000
    f.setParam('tau_norm',0.);a=f(p.dArg(v));f.setParam('tau_norm',1.);b=f(p.dArg(v));return -np.log(max(b/a,1e-300))
   upper=4.49
   roots.append(float(10**brentq(lambda x:tau(x)-1,0,upper)) if tau(upper)>=1 else None)
  result['models'][model]=dict(tau=grids,tau1_GeV=roots,ebl_model_id=num)
 result['wall_seconds']=time.monotonic()-t0
 result['local_tables']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/eblAtten').glob('*') if p.is_file()}
 (O/'fermi_grid.json').write_text(json.dumps(result,indent=2)+'\n')
 print({m:r['tau1_GeV'] for m,r in result['models'].items()})
