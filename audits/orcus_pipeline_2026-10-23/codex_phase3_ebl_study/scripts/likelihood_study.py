"""Saved-response EBL study. No pipeline implementation. All fitted data are copies.
Scalar likelihood optimization and profile crossings retain frozen recipe backgrounds.
Expected-index projections use response-folded, source-only energy likelihood (labelled).
"""
from pathlib import Path
import os,sys,json,time,fcntl,math,traceback,hashlib,inspect
import numpy as np
from scipy.optimize import minimize_scalar,brentq,minimize
from astropy.io import fits
S=Path(__file__).resolve().parents[1]; W=S.parents[2]; O=S/'outputs'
sys.path[:0]=[str(W),str(W/'engine')]
ZS=[.03,.1,.3,.5,1.,2.,3.,4.]
GAMMAS=[1.8988692643,2.,2.441617489,2.695492791,3.317427783]
MODELS={'dominguez':10,'gilmore':14}
COUNTS={'scalar_fits':0,'free_index_fits':0,'bin_fits':0,'ebl_real_fits':0,'response_projections':0}
T0=time.monotonic()
def save(name,data):
 (O/name).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
def state(msg):
 print(msg,flush=True)
 (S/'WORK_STATE.txt').write_text(msg+'\nFermitools running serially under live read-open flock, activated threeML.\nAll scratch/results in this study. Source and live ledger untouched.\nCounts '+json.dumps(COUNTS)+'\nElapsed Fermitools process seconds '+str(round(time.monotonic()-T0,1))+'\n')
def setpar(like,name,param,val,free=False,scale=1.,bounds=None):
 par=like.model[name].funcs['Spectrum'].getParam(param)
 if bounds is None:bounds=(-1e12,1e12)
 par.setBounds(*bounds);par.setScale(scale);par.setValue(float(val));par.setFree(free)
 like.syncSrcParams(name)
def shape(like,name,gamma=2,z=0,model=10,phi=1e-7):
 like.setSpectrum(name,'EblAtten::PowerLaw2')
 for p,v in [('Integral',phi/1e-7),('Index',-gamma),('LowerLimit',100),('UpperLimit',1e5),('tau_norm',1. if z else 0.),('redshift',z),('ebl_model',model)]:
  setpar(like,name,p,v,p=='Integral',1e-7 if p=='Integral' else 1.,(0.,1e8) if p=='Integral' else None)
 setpar(like,name,'Index',-gamma,False,1.,(-5.,-1.))
def setq(like,name,q):
 like.model[name].funcs['Spectrum'].getParam('Integral').setValue(float(q));like.syncSrcParams(name)
def setgamma(like,name,g):
 like.model[name].funcs['Spectrum'].getParam('Index').setValue(-float(g));like.syncSrcParams(name)
def scalar(like,name,limits=True):
 COUNTS['scalar_fits']+=1
 setq(like,name,1.);k=max(float(like.NpredValue(name)),1e-20)
 # Count-based high bound encloses the MLE for a nonnegative source and fixed backgrounds.
 nobs=max(1.,float(np.sum(like.nobs)))
 hi=max(1.,nobs/k*1.2)
 null_cache=[]
 def ll(q):
  if q==0 and null_cache:return null_cache[0]
  setq(like,name,max(q,1e-7/k));return float(like.logLike.value())
 fit=minimize_scalar(lambda q:-ll(q),bounds=(0.,hi),method='bounded',options={'xatol':max(1e-10,hi*1e-9)})
 q=max(0.,float(fit.x));peak=ll(q)
 # Source removal is the recipe's null primitive. Exact zero normalization
 # triggers a discontinuity in this installed binned DRM cache.
 null=peak-.5*float(like.Ts(name,reoptimize=False,approx=False))
 null_cache.append(null)
 if null>peak:q=0.;peak=null
 def crossing(delta):
  top=max(q*1.1,q+1./k)
  while ll(top)>peak-delta:
   top*=2
   if top>1e8:raise RuntimeError('Profile crossing exceeds allowed normalization')
  return float(brentq(lambda x:ll(x)-peak+delta,q,top,xtol=max(1e-12,top*1e-9)))
 r=dict(q=q,loglike=peak,null_loglike=null,TS=max(0.,2*(peak-null)),success=bool(fit.success))
 if limits:
  r['q_ul95_profile']=crossing(1.355)
  r['q_hi68']=crossing(.5)
  r['q_lo68']=float(brentq(lambda x:ll(x)-peak+.5,0.,q,xtol=max(1e-12,q*1e-9))) if q>0 and null<peak-.5 else 0.
 setq(like,name,q)
 r.update(photon_flux=float(like.flux(name,100.,1e5)),energy_flux=float(like.energyFlux(name,100.,1e5))*1.602176634e-6,npred=float(like.NpredValue(name)))
 return r

def freefit(like,name,gstart=2.):
 COUNTS['free_index_fits']+=1
 setgamma(like,name,gstart);base=scalar(like,name,limits=False)
 def obj(x):
  setq(like,name,np.exp(x[0]));setgamma(like,name,x[1]);return -float(like.logLike.value())
 opt=minimize(obj,[np.log(max(base['q'],1e-8)),gstart],method='L-BFGS-B',bounds=[(-25.,18.),(1.,5.)],options={'ftol':1e-12,'gtol':1e-5,'maxiter':100})
 setgamma(like,name,float(opt.x[1]));r=scalar(like,name)
 r.update(gamma=float(opt.x[1]),free_success=bool(opt.success),free_message=str(opt.message))
 return r

def response_key(key):
 cfg=json.loads((O/"windows.json").read_text())[key]
 grids=json.loads((O/"fermi_grid.json").read_text())
 data=dict(inputs=cfg["manifest"],tables=grids["local_tables"],function=inspect.getsource(response),gamma=GAMMAS,z=ZS,models=MODELS)
 return hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()

def response(like,name,key):
 # Native binned IRF/PSF/edisp response; finer energy-only integration for unbinned data.
 old=np.asarray(like.energies).copy()
 if key=='short':like.energies=np.geomspace(100,1e5,61)
 rows=[]
 for gamma in GAMMAS:
  shape(like,name,gamma)
  unabs=np.asarray(like._srcCnts(name));n0=unabs.sum()
  for mod,num in MODELS.items():
   for z in ZS:
    shape(like,name,gamma,z,num);absorbed=np.asarray(like._srcCnts(name));na=absorbed.sum()
    observed_flux=float(like.flux(name,100.,1e5));observed_eflux=float(like.energyFlux(name,100.,1e5))
    # Source-only Asimov spectrum: analytically profile amplitude, numerically fit gamma.
    def loss(g):
     shape(like,name,float(g));v=np.maximum(np.asarray(like._srcCnts(name)),1e-200);v=v/v.sum()
     return -float(np.sum(absorbed*np.log(v)))
    fit=minimize_scalar(loss,bounds=(1.,5.),method='bounded',options={'xatol':1e-5})
    shape(like,name,float(fit.x));count_fit=np.asarray(like._srcCnts(name)).sum();qfit=na/count_fit
    e0=(1e-7*(math.log(1e5/100)/(1/100-1/1e5))) if gamma==2 else (1e-7*(1-gamma)/(2-gamma)*(1e5**(2-gamma)-100**(2-gamma))/(1e5**(1-gamma)-100**(1-gamma)))
    rows.append(dict(window=key,model=mod,gamma=gamma,z=z,count_loss=1-na/n0,counts_unabsorbed=float(n0),counts_absorbed=float(na),observed_photon_fraction=observed_flux/1e-7,observed_energy_fraction=observed_eflux/e0,
     fixed_gamma_reported_to_intrinsic=na/n0,fixed_gamma_reported_to_observed=(na/n0)/(observed_flux/1e-7),counts_equivalent_intrinsic_UL_factor=n0/na,
     source_only_fitted_gamma=float(fit.x),source_only_index_shift=float(fit.x)-gamma,source_only_reported_to_intrinsic=qfit))
    COUNTS['response_projections']+=1
  state(f'Response grid {key}: gamma {gamma:.5f} complete')
 like.energies=old
 save('response_'+key+'.json',rows)
 save('response_'+key+'_cache.json',dict(input_key=response_key(key),data_sha256=hashlib.sha256((O/('response_'+key+'.json')).read_bytes()).hexdigest()))
 return rows

def event_counts(cfg):
 with fits.open(Path(cfg['run'])/'gtmktime.fits') as h:d=h['EVENTS'].data;e=np.array(d['ENERGY']);ra=np.array(d['RA']);dec=np.array(d['DEC'])
 import xml.etree.ElementTree as ET
 src=ET.parse(Path(cfg['run'])/cfg['model']).getroot().find("source[@name='%s']"%cfg['target'])
 pos={x.get('name'):float(x.get('value'))*float(x.get('scale','1')) for x in src.find('spatialModel').findall('parameter')}
 r0,d0=np.deg2rad(pos['RA']),np.deg2rad(pos['DEC']);r,d=np.deg2rad(ra),np.deg2rad(dec)
 sep=np.rad2deg(2*np.arcsin(np.sqrt(np.clip(np.sin((d-d0)/2)**2+np.cos(d)*np.cos(d0)*np.sin((r-r0)/2)**2,0,1))))
 return e,sep

def run_window(key):
 import pyLikelihood as p
 from engine.product_likelihood import open_likelihood
 cfg=json.loads((O/'windows.json').read_text())[key];name=cfg['target'];t=time.monotonic()
 state('Opening '+key)
 like=open_likelihood(cfg['run'],cfg['model'])
 # Freeze the original window's other sources exactly at their saved values.
 for par in like.model.params:par.setFree(False)
 like.syncSrcParams()
 e,sep=event_counts(cfg)
 shape(like,name,2.)
 base=freefit(like,name)
 base['high_energy_counts']={str(v):dict(selected_ROI=int(np.sum(e>=v)),within_1deg=int(np.sum((e>=v)&(sep<1)))) for v in [1e4,3e4,5e4]}
 base['target']=name
 save(key+'_baseline.json',base);print('BASE',key,base,flush=True)
 # E3 response and actual fixed-index flux/UL and free-index comparisons.
 if key in ['short','medium']:
  if not (O/('response_'+key+'_cache.json')).exists() or json.loads((O/('response_'+key+'_cache.json')).read_text())['input_key']!=response_key(key):response(like,name,key)
  shape(like,name,2.)
  g2=scalar(like,name);actual=[]
  for z in ZS:
   shape(like,name,2.,z,10)
   fixed=scalar(like,name);free=freefit(like,name,base['gamma']);COUNTS['ebl_real_fits']+=2
   fixed['intrinsic_flux']=fixed['q']*1e-7;fixed['intrinsic_ul95']=fixed['q_ul95_profile']*1e-7
   fixed['observed_ul95']=fixed['photon_flux']*fixed['q_ul95_profile']/fixed['q'] if fixed['q'] else None
   actual.append(dict(z=z,fixed=fixed,free=free,delta_2logL=2*(free['loglike']-base['loglike'])))
   save(key+'_actual_refits.json',dict(unabsorbed_g2=g2,unabsorbed_free=base,absorbed=actual))
   state(f'Real EBL refits {key}, z={z:g} complete')
 else:
  shape(like,name,2.,cfg['redshift'],10);free=freefit(like,name,base['gamma']);COUNTS['ebl_real_fits']+=1
  save(key+'_actual_refits.json',dict(unabsorbed_free=base,absorbed=[dict(z=cfg['redshift'],free=free,delta_2logL=2*(free['loglike']-base['loglike']))]))
 # Fine bins: four per decade, exactly paired native bins for binned windows.
 shape(like,name,base['gamma']);setq(like,name,base['q'])
 native=np.asarray(like.energies)
 candidates=np.geomspace(100,1e5,13) if key=='short' else native[::2]
 if candidates[-1]<native[-1]*(1-1e-6):candidates=np.r_[candidates,native[-1]]
 if key=='short':
  predicted=[float(like.logLike.getSource(name).Npred(a,b)) for a,b in zip(candidates[:-1],candidates[1:])]
 else:predicted=np.asarray(like._srcCnts(name)).reshape(-1,2).sum(axis=1).tolist()
 # Merge from high energy downward until >=3 expected source counts; do not use observed fluctuations.
 bins=[];hi=float(candidates[-1]);total=0.
 for k in range(len(predicted)-1,-1,-1):
  total+=predicted[k]
  if total>=3 or k==0:
   bins.append((float(candidates[k]),hi,total));hi=float(candidates[k]);total=0.
 bins=bins[::-1];points=[]
 for i,(lo,hi,pred) in enumerate(bins):
  if key=='short':like.setEnergyRange(lo,hi)
  else:like.selectEbounds(int(np.argmin(abs(native-lo))),int(np.argmin(abs(native-hi))))
  shape(like,name,base['gamma']);r=scalar(like,name);COUNTS['bin_fits']+=1
  mid=np.sqrt(lo*hi);q=r['q'];spec=like.logLike.getSource(name).spectrum()
  setq(like,name,1.);conv=float(spec(p.dArg(mid)))*mid**2*1.602176634e-6
  r.update(emin_MeV=lo,emax_MeV=hi,e_MeV=mid,expected_source_for_merging=pred,n_selected_ROI=int(np.sum((e>=lo)&(e<hi))),n_within_1deg=int(np.sum((e>=lo)&(e<hi)&(sep<1))),gamma=base['gamma'],e2dnde=q*conv,e2dnde_lo=r['q_lo68']*conv,e2dnde_hi=r['q_hi68']*conv,e2dnde_ul95=r['q_ul95_profile']*conv,limit=r['TS']<4,ul_method='profile_delta_logL_1.355 (R5 displayed estimator)')
  setq(like,name,q)
  if r['TS']<4:
   try:
    import IntegralUpperLimit
    ul,diag=IntegralUpperLimit.calc_int(like,name,cl=.95,emin=lo,emax=hi,skip_global_opt=True)
    r['ul95_bayesian']=float(ul);r['bayesian_diagnostics']={k:v for k,v in diag.items() if isinstance(v,(float,int,str,bool)) and not isinstance(v,np.ndarray)}
    setq(like,name,1.);bf=float(like.flux(name,lo,hi));r['e2dnde_ul95_bayesian']=ul/bf*conv
   except Exception as exc:r['bayesian_error']=str(exc)
  points.append(r);save(key+'_spectrum_points.json',points)
  state(f'Fine bins {key}: {i+1}/{len(bins)}')
 save(key+'_timing.json',dict(wall_seconds=time.monotonic()-t,bins=len(points)))
 del like

if __name__=='__main__':
 with open(W/'RubinLAT_data/state/fermitools.lock','r') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  try:
   for key in sys.argv[1:] or ['short','medium','catalog']:run_window(key)
  finally:
   save('likelihood_timing_'+('_'.join(sys.argv[1:]) or 'all')+'.json',dict(wall_seconds=time.monotonic()-T0,counts=COUNTS))
