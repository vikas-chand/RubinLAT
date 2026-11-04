"""V4: recover fit covariance on copies and independent linear-template curvature."""
import os,fcntl,shutil,time,gc,xml.etree.ElementTree as ET
from primitives import *
P=json.loads((R/'science_progress.json').read_text());result=[]
with (W/'RubinLAT_data/state/fermitools.lock').open('rb') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 from BinnedAnalysis import BinnedObs,BinnedAnalysis,BinnedConfig
 for e in P['windows']:
  if e['case']['part']!='A':continue
  label=e['case']['label'];s=B/'scratch/covariance'/label;s.mkdir(parents=True,exist_ok=True);start=time.monotonic()
  for name in ['srcmaps.fits','ltcube.fits','bexpmap.fits','ccube.fits','model_free_diffuse.xml']:
   if not (s/name).exists():shutil.copyfile(pathlib.Path(e['run_dir'])/name,s/name)
  # Diffuse assets are read-only calibration inputs; only event/response products are scratch.
  obs=BinnedObs(srcMaps=str(s/'srcmaps.fits'),expCube=str(s/'ltcube.fits'),binnedExpMap=str(s/'bexpmap.fits'),irfs='P8R3_SOURCE_V3')
  like=BinnedAnalysis(obs,str(s/'model_free_diffuse.xml'),optimizer='NewMinuit',config=BinnedConfig(edisp_bins=-2))
  like.selectEbounds(0,24)
  keys=[('GalDiffuse','Prefactor'),('IsoDiffuse','Normalization'),('Round9_blank','Prefactor')]
  params=[like[like.par_index(*k)] for k in keys];initial=[float(p.getValue()) for p in params]
  like.writeModelMap(str(s/'base.fits'))
  with fits.open(s/'base.fits') as h:base=h[0].data.astype(float).ravel()
  with fits.open(s/'ccube.fits') as h:counts=h[0].data.astype(float).ravel()
  templates=[]
  for i,p in enumerate(params):
   p.setValue(initial[i]+1);like.syncSrcParams();like.writeModelMap(str(s/f'plus_{i}.fits'))
   with fits.open(s/f'plus_{i}.fits') as h:templates.append(h[0].data.astype(float).ravel()-base)
   p.setValue(initial[i]);like.syncSrcParams()
  T=np.array(templates);valid=base>0;H=(T[:,valid]*(counts[valid]/base[valid]**2))@T[:,valid].T
  cov=np.linalg.inv(H);corr=cov[0,1]/np.sqrt(cov[0,0]*cov[1,1])
  orig=e['diffuse']['norms']['IsoDiffuse'];row=dict(label=label,original_norms=e['diffuse']['norms'],iso_distance_in_reported_sigma=(orig['value']-.01)/orig['error'],physical_hessian=H,physical_covariance=cov,physical_gal_iso_correlation=float(corr),original_values=initial,base_prediction=float(base.sum()),original_logL=float(like.logLike.value()))
  try:
   like.fit(verbosity=0,tol=.0001,covar=True)
   order=[]
   for i in range(len(like.model.params)):
    if like.model[i].isFree():
     order.append(next(k[0]+':'+k[1] for k in keys if like.par_index(*k)==i))
   cv=np.array(like.covariance);i,j=order.index('GalDiffuse:Prefactor'),order.index('IsoDiffuse:Normalization')
   row.update(refit_values=[float(p.getValue()) for p in params],refit_errors=[float(p.error()) for p in params],refit_logL=float(like.logLike.value()),minuit_order=order,minuit_covariance=cv,minuit_gal_iso_correlation=float(cv[i,j]/np.sqrt(cv[i,i]*cv[j,j])),returncode=int(like.optObject.getRetCode()))
  except Exception as exc:row['refit_error']=repr(exc)
  row['wall_seconds']=time.monotonic()-start;result.append(row);dump('v4_covariance.json',result);print(label,row,flush=True)
  del like,obs;gc.collect()
 fcntl.flock(lock,fcntl.LOCK_UN)
