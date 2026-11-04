from likelihood_study import *
from engine.product_likelihood import open_likelihood
with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 results={}
 for key in ['short','medium','catalog']:
  cfg=json.loads((O/'windows.json').read_text())[key];name=cfg['target']
  like=open_likelihood(cfg['run'],cfg['model']);initial=float(like.logLike.value())
  original_ts=float(like.Ts(name,reoptimize=False,approx=False));original_flux=float(like.flux(name,100.,1e5))
  for par in like.model.params:par.setFree(False)
  like.syncSrcParams()
  shape(like,name,2);r=freefit(like,name);setgamma(like,name,r['gamma']);setq(like,name,r['q'])
  delete_ts=float(like.Ts(name,reoptimize=False,approx=False));scan=[]
  for q in [r['q'],1e-2,1e-4,1e-8,0,1e-8,r['q']]:
   setq(like,name,q);scan.append([q,float(like.logLike.value()),float(like.NpredValue(name))])
  results[key]=dict(original_loglike=initial,original_TS=original_ts,original_flux=original_flux,fit=r,delete_TS=delete_ts,zero_scan=scan)
  print(key,results[key],flush=True)
  if key=='short':
   shape(like,name,r['gamma'],1.822,10);ebl=freefit(like,name,r['gamma'])
   results[key]['own_redshift_fit']=dict(z=1.822,free=ebl,delta_2logL=2*(ebl['loglike']-r['loglike']))
  del like
  save('likelihood_validation.json',results)
 save('likelihood_timing_validation.json',dict(wall_seconds=time.monotonic()-T0,counts=COUNTS))
