"""Export instrument/background primitives only; no EBL evaluation, likelihood evaluation or fits.
All Fermitools input files are private scratch copies; live flock opened read-only.
"""
from pathlib import Path
import json,shutil,fcntl,time,os
import numpy as np
from astropy.io import fits
V=Path(__file__).resolve().parents[1];W=V.parents[2];O=V/'outputs';S=V.parent/'ebl_study/outputs'
start=time.monotonic()
with (W/'RubinLAT_data/state/fermitools.lock').open('r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 import pyLikelihood as p
 factory=p.FunctionFactory();p.AppHelpers_addFunctionPrototypes(factory);f=factory.create('EblAtten::PowerLaw2');names=p.StringVector();f.getParamNames(names)
 (O/'eblatten_parameter_names.json').write_text(json.dumps(list(names),indent=2)+'\n')
 cfg=json.loads((S/'windows.json').read_text())
 for key in ['short','medium','catalog']:
  if (O/(key+'_response.npz')).exists():continue
  dest=O/'windows'/key;dest.mkdir(parents=True,exist_ok=True)
  for old in (S/'windows'/key).iterdir():
   if old.is_file() and not (dest/old.name).exists():shutil.copyfile(old,dest/old.name)
  name=cfg[key]['target'];model=dest/cfg[key]['model']
  print('Opening',key,flush=True)
  if key=='short':
   from UnbinnedAnalysis import UnbinnedObs,UnbinnedAnalysis
   obs=UnbinnedObs(str(dest/'diffrsp.fits'),str(dest/'ft2.fits'),expMap=str(dest/'expmap.fits'),expCube=str(dest/'ltcube.fits'),irfs='P8R3_SOURCE_V3')
   like=UnbinnedAnalysis(obs,str(model));ev=obs.observation.eventCont().events();src=like.logLike.getSource(name)
   e=np.array([v.getEnergy() for v in ev]);response=np.array([src.fluxDensity(v)/src.spectrum()(p.dArg(v.getEnergy())) for v in ev])
   background=sum(np.array([like.logLike.getSource(n).fluxDensity(v) for v in ev]) for n in like.sourceNames() if n!=name)
   np.savez(O/'short_event_response.npz',energy=e,response=response,background=background,exposure_energy=np.array(obs.observation.roiCuts().energies()),exposure=np.array(src.exposure()),gal_exposure=np.array(like.logLike.getSource('GalDiffuse').exposure()),iso_exposure=np.array(like.logLike.getSource('IsoDiffuse').exposure()))
   print('SHORT extracted',len(e),flush=True)
  else:
   from BinnedAnalysis import BinnedObs,BinnedAnalysis,BinnedConfig
   obs=BinnedObs(srcMaps=str(dest/'srcmaps.fits'),expCube=str(dest/'ltcube.fits'),binnedExpMap=str(dest/'bexpmap.fits'),irfs='P8R3_SOURCE_V3')
   like=BinnedAnalysis(obs,str(model),config=BinnedConfig(edisp_bins=-2))
   sm=like.logLike.sourceMap(name);drm=like.logLike.drm();mat=np.array([list(drm.row(i)) for i in range(drm.ntrue())])
   sources=p.StringVector()
   for n in like.sourceNames():
    if n!=name:sources.push_back(n)
   bg=p.FloatVector();like.logLike.computeModelMap(sources,bg,False)
   target=p.FloatVector();like.logLike.computeModelMap(name,target,False)
   np.savez(O/(key+'_response.npz'),drm=mat,energies=np.array(drm.energies()),full_energies=np.array(drm.full_energies()),background=np.array(bg).reshape(24,200,200),reference_target=np.array(target).reshape(24,200,200),source_energies=np.array(sm.energies()))
   meta=dict(edisp_val=sm.edisp_val(),edisp_bins=sm.edisp_bins(),edisp_offset=sm.edisp_offset(),drm_bins=drm.edisp_bins(),drm_shape=list(mat.shape))
   (O/(key+'_response_meta.json')).write_text(json.dumps(meta,indent=2)+'\n');print(key,meta,flush=True)
  del like,obs
 (O/'response_extraction_timing.json').write_text(json.dumps(dict(seconds=time.monotonic()-start,fits=0,ebl_evaluations=0,lock='live read-open exclusive flock'),indent=2)+'\n')
