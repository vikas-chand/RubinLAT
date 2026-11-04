from likelihood_study import *
from engine.product_likelihood import open_likelihood
from scipy.integrate import quad
with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 results={}
 for key in ['short','medium','catalog']:
  cfg=json.loads((O/'windows.json').read_text())[key];name=cfg['target'];like=open_likelihood(cfg['run'],cfg['model'])
  for par in like.model.params:par.setFree(False)
  like.syncSrcParams();native=np.asarray(like.energies).copy()
  base=json.loads((O/(key+'_baseline.json')).read_text());points=json.loads((O/(key+'_spectrum_points.json')).read_text())
  actual=json.loads((O/(key+'_actual_refits.json')).read_text())
  if key=='short':
   shape(like,name,base['gamma'],1.822);own=freefit(like,name,base['gamma']);COUNTS['ebl_real_fits']+=1
   models=[dict(z=1.822,free=own)];save('short_own_redshift_fit.json',dict(z=1.822,free=own,delta_2logL=2*(own['loglike']-base['loglike'])))
  elif key=='medium':models=[r for r in actual['absorbed'] if r['z'] in [.5,1.,2.]]
  else:models=actual['absorbed']
  allmods=[dict(z=0.,free=base)]+models;lls=[]
  for mod in allmods:
   vals=[]
   for row in points:
    a,b=row['emin_MeV'],row['emax_MeV']
    if key=='short':like.setEnergyRange(a,b)
    else:like.selectEbounds(int(np.argmin(abs(native-a))),int(np.argmin(abs(native-b))))
    shape(like,name,mod['free']['gamma'],mod['z']);setq(like,name,mod['free']['q']);vals.append(float(like.logLike.value()))
   lls.append(dict(z=mod['z'],sum_bin_loglike=sum(vals),bin_loglikes=vals,fullband_loglike=mod['free']['loglike']))
  for r in lls:r['delta_2logL_bins']=2*(r['sum_bin_loglike']-lls[0]['sum_bin_loglike'])
  results[key]=lls
  if key=='catalog':
   row=points[-1];shape(like,name,base['gamma']);par=like.model[name].funcs['Spectrum'].getParam('Integral');par.setBounds(1e-8,1e8);par.setValue(.01);like.syncSrcParams(name)
   import IntegralUpperLimit
   ul,diag=IntegralUpperLimit.calc_int(like,name,cl=.95,emin=row['emin_MeV'],emax=row['emax_MeV'])
   # Independently integrate the same 1D fixed-background likelihood with scipy.quad.
   def lq(q):
    setq(like,name,max(q,1e-8));return float(like.logLike.value())
   peak=lq(1e-8);upper=100.
   denom=quad(lambda q:np.exp(lq(q)-peak),0,upper,epsabs=1e-9)[0]
   uq=brentq(lambda q:quad(lambda v:np.exp(lq(v)-peak),0,q,epsabs=1e-9)[0]/denom-.95,.001,upper)
   setq(like,name,1.);conv=row['e2dnde_ul95']/row['q_ul95_profile'];ff=float(like.flux(name,row['emin_MeV'],row['emax_MeV']))
   row.update(ul95_bayesian=float(ul),e2dnde_ul95_bayesian=float(ul/ff*conv),bayesian_q_independent=float(uq),bayesian_q_calc_int=float(ul/ff),bayesian_diagnostics={k:v for k,v in diag.items() if isinstance(v,(float,int,str,bool))},ul_method='bayesian_calc_int_95 (profile alternative retained)',numerical_floor_q=1e-8)
   save(key+'_spectrum_points.json',points)
  save('binned_model_comparison.json',results)
  del like
 save('likelihood_timing_final_checks.json',dict(wall_seconds=time.monotonic()-T0,counts=COUNTS))
