"""Own log-Poisson likelihood, response quadrature, score roots, and profile/posterior limits.
No imports from study, engine, ebltable, or Fermitools. Fermitools is only upstream
for instrument DRM/per-event response and fixed-background model export.
"""
from pathlib import Path
import numpy as np,json,xml.etree.ElementTree as ET
from scipy.optimize import brentq,minimize_scalar,minimize
from scipy.integrate import simpson,quad
from raw_tables import Table
V=Path(__file__).resolve().parents[1];O=V/'outputs';S=V.parent/'ebl_study/outputs'
from astropy.io import fits

def spectrum(e,g):return 1e-7*(1-g)/(1e5**(1-g)-100**(1-g))*e**(-g)
def integrate_nodes_exact(e,values):
 # Integral of the power-law segment joining each pair of positive endpoints.
 # Stable at slope -1; zeros handled by a linear segment.
 a,b=values[:-1],values[1:];de=np.diff(np.log(e));sh=(len(de),)+(1,)*(a.ndim-1);dx=de.reshape(sh);ee=e[:-1].reshape(sh)
 slope=np.log(np.maximum(b,1e-300)/np.maximum(a,1e-300))/dx+1
 z=slope*dx
 fac=np.where(abs(z)<1e-8,dx,np.expm1(np.clip(z,-700,700))/np.where(abs(slope)<1e-100,1,slope))
 out=a*ee*fac
 return np.where((a>0)&(b>0),out,(a+b)*.5*np.diff(e).reshape(sh))
def integrate_nodes(e,values):
 sh=(len(e)-1,)+(1,)*(values.ndim-1)
 return .5*(values[:-1]*e[:-1].reshape(sh)+values[1:]*e[1:].reshape(sh))*np.diff(np.log(e)).reshape(sh)
class Binned:
 def __init__(self,key):
  self.key=key;self.d=np.load(O/(key+'_response.npz'));self.e=self.d['source_energies'];self.bg=self.d['background'];self.n=fits.getdata(O/'windows'/key/'ccube.fits').astype(float)
  self.mask=self.n>0;self.nv=self.n[self.mask];self.bv=self.bg[self.mask];self.bsum=self.bg.sum();self.name=json.loads((S/'windows.json').read_text())[key]['target']
  self.maps=fits.getdata(O/'windows'/key/'srcmaps.fits',self.name).astype(float).reshape(25,-1)
  # Restrict spatial response to locations with counts; full spatial sum kept separately.
  self.spatial_mask=np.any(self.mask,axis=0).ravel();self.m=self.maps[:,self.spatial_mask];self.msum=self.maps.sum(axis=1)
 def model(self,g,z=0,model='dominguez'):
  phi=spectrum(self.e,g)
  if z:phi*=np.exp(-Table(model).tau(self.e/1000,z))
  raw=integrate_nodes(self.e,self.m*phi[:,None]);total=integrate_nodes(self.e,self.msum*phi)
  ext=np.r_[total[0]**3/total[1]**2,total[0]**2/total[1],total,total[-1]**2/total[-2],total[-1]**3/total[-2]**2]
  smeared=ext@self.d['drm'];corr=smeared/total
  raw*=corr[:,None]
  return raw[self.mask.reshape(24,-1)[:,self.spatial_mask]],smeared.sum(),smeared
 def llparts(self,g,z=0,model='dominguez',lo=100.,hi=1e5):
  v,total,bins=self.model(g,z,model);idx=np.where(self.mask)[0];ka=np.argmin(abs(self.e-lo));kb=np.argmin(abs(self.e-hi));sel=(idx>=ka)&(idx<kb)
  return self.nv[sel],self.bv[sel],v[sel],float(bins[ka:kb].sum()),float(self.bg[ka:kb].sum())
class Short:
 def __init__(self):
  d=np.load(O/'short_event_response.npz');self.d=d;self.e=d['energy']
  with fits.open(O/'windows/short/expmap.fits') as h:
   self.x=h['ENERGIES'].data['Energy'];self.y=h[0].data[:,59:61,59:61].mean(axis=(1,2)).astype(float)
 def exposure(self,e):return np.interp(e,self.d['exposure_energy'],self.d['exposure'])
 def count(self,g,z=0,model='dominguez',lo=100.,hi=1e5):
  nodes=self.d['exposure_energy'];e=np.r_[lo,nodes[(nodes>lo)&(nodes<hi)],hi]
  phi=spectrum(e,g)*(np.exp(-Table(model).tau(e/1000,z)) if z else 1)
  return integrate_nodes(e,phi*self.exposure(e)).sum()
 def llparts(self,g,z=0,model='dominguez',lo=100.,hi=1e5):
  sel=(self.e>=lo)&(self.e<hi);v=spectrum(self.e[sel],g)*self.d['response'][sel]
  if z:v*=np.exp(-Table(model).tau(self.e[sel]/1000,z))
  return np.ones(sel.sum()),self.d['background'][sel],v,float(self.count(g,z,model,lo,hi)),0.

def fit(parts):
 n,b,s,total,bt=parts
 def ll(q):return float(np.dot(n,np.log(np.maximum(b+q*s,1e-300)))-q*total-bt)
 def score(q):return np.sum(n*s/np.maximum(b+q*s,1e-300))-total
 hi=max(n.sum()/total*2,1.)
 q=0. if score(0)<=0 else brentq(score,0,hi,xtol=1e-11);peak=ll(q);null=ll(0)
 def upper(delta):
  h=max(q*1.5,1.)
  while ll(h)>peak-delta:h*=2
  return brentq(lambda a:ll(a)-peak+delta,q,h,xtol=1e-10)
 low=brentq(lambda a:ll(a)-peak+.5,0,q) if null<peak-.5 else 0.
 return dict(q=q,loglike=peak,TS=2*(peak-null),q_ul95_profile=upper(1.355),q_lo68=low,q_hi68=upper(.5)),ll
if __name__=='__main__':
 for key in ['medium','catalog']:
  x=Binned(key);cfg=json.loads((S/'windows.json').read_text())[key];xml=ET.parse(O/'windows'/key/cfg['model']).getroot().find("source[@name='%s']"%x.name).find('spectrum');p={a.get('name'):float(a.get('value'))*float(a.get('scale','1')) for a in xml.findall('parameter')}
  if xml.get('type')=='PowerLaw':
   g=-p['Index'];q=p['Prefactor']*p['Scale']**g*(1e5**(1-g)-100**(1-g))/(1-g)/1e-7;v,tot,bins=x.model(g);ref=x.d['reference_target'];print(key,'plain reference',g,q,'total ratio',q*tot/ref.sum(),'occupied ratio range',np.quantile(q*v/np.maximum(ref[x.mask],1e-300),[0,.1,.5,.9,1]),'counts bins',bins)
  r,ll=fit(x.llparts(2));print(key,'Gamma2 own',r)
 x=Short();print('short',fit(x.llparts(2))[0])
