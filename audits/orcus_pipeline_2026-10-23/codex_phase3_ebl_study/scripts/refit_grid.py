"""Full event/spatial likelihood flux and profile-UL grid for both native EBL models."""
from likelihood_study import *
from engine.product_likelihood import open_likelihood
with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 rows=[];free=[]
 for key in ['short','medium']:
  cfg=json.loads((O/'windows.json').read_text())[key];name=cfg['target'];like=open_likelihood(cfg['run'],cfg['model'])
  for par in like.model.params:par.setFree(False)
  like.syncSrcParams()
  for gamma in GAMMAS:
   shape(like,name,gamma);base=scalar(like,name)
   for model,num in MODELS.items():
    for z in ZS:
     shape(like,name,gamma,z,num);r=scalar(like,name);COUNTS['ebl_real_fits']+=1
     rows.append(dict(window=key,gamma=gamma,model=model,z=z,unabsorbed=base,absorbed=r,ignored_to_intrinsic_flux=base['q']/r['q'],ignored_to_intrinsic_UL=base['q_ul95_profile']/r['q_ul95_profile']))
     save('full_likelihood_grid.json',rows)
   state(f'Full likelihood flux/UL grid {key}, gamma={gamma:.5f} complete')
  plain=json.loads((O/(key+'_baseline.json')).read_text())
  for z in ZS:
   shape(like,name,plain['gamma'],z,14);r=freefit(like,name,plain['gamma']);COUNTS['ebl_real_fits']+=1
   free.append(dict(window=key,model='gilmore',z=z,free=r,delta_2logL=2*(r['loglike']-plain['loglike'])))
   save('gilmore_free_refits.json',free)
  del like
 save('likelihood_timing_refit_grid.json',dict(wall_seconds=time.monotonic()-T0,counts=COUNTS))
