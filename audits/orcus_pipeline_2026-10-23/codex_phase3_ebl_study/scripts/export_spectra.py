from pathlib import Path
import json,fcntl,time
import numpy as np
S=Path(__file__).resolve().parents[1];W=S.parents[2];O=S/'outputs';t=time.monotonic()
def load(n):return json.loads((O/n).read_text())
with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 import pyLikelihood as p
 ff=p.FunctionFactory();p.AppHelpers_addFunctionPrototypes(ff);f=ff.create('EblAtten::PowerLaw2')
 e=np.geomspace(100,1e5,800);result={}
 for key in ['short','medium','catalog']:
  base=load(key+'_baseline.json');actual=load(key+'_actual_refits.json')
  rows=[dict(z=0,free=base)]
  rows+=([load('short_own_redshift_fit.json')] if key=='short' else [r for r in actual['absorbed'] if key=='catalog' or r['z'] in [.5,1,2]])
  result[key]=[]
  for row in rows:
   params={'Integral':row['free']['q']*1e-7,'Index':-row['free']['gamma'],'LowerLimit':100,'UpperLimit':1e5,'redshift':row['z'],'tau_norm':1. if row['z'] else 0.,'ebl_model':10}
   for k,v in params.items():f.setParam(k,float(v))
   result[key].append(dict(z=row['z'],energy_MeV=e.tolist(),e2dnde=[float(f(p.dArg(x))*x*x*1.602176634e-6) for x in e],params=params))
 (O/'model_spectral_curves.json').write_text(json.dumps(result,indent=2)+'\n')
 (O/'spectral_curve_timing.json').write_text(json.dumps({'wall_seconds':time.monotonic()-t})+'\n')
