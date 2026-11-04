"""Independent numerical primitives. No pipeline or replay imports."""
import json, pathlib, numpy as np
from astropy.io import fits
B=pathlib.Path(__file__).resolve().parents[1];W=B.parents[2];R=B.parent/'round9_replay'
RA,DEC=186.95,8.5
CAT=pathlib.Path('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit')
def dump(name,x):
 (B/'outputs'/name).write_text(json.dumps(x,indent=2,default=lambda v:v.tolist() if isinstance(v,np.ndarray) else v.item(),allow_nan=False)+'\n')
def vec(ra,dec):
 a,d=np.radians(np.asarray(ra,dtype=float)),np.radians(np.asarray(dec,dtype=float))
 return np.stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)],axis=-1)
def sep(v,source):
 v=np.asarray(v,float);v=v/np.linalg.norm(v,axis=-1)[...,None]
 return np.degrees(np.arccos(np.clip(np.sum(v*source,axis=-1),-1,1)))
def separation(ra,dec,a=RA,d=DEC):return sep(vec(ra,dec),vec(a,d))
def solar(jd):
 """Almanac low-precision geometric Sun, date equator -> J2000, ~0.02 degree."""
 n=np.asarray(jd)-2451545.;g=np.radians((357.528+.9856003*n)%360)
 lon=np.radians((280.460+.9856474*n+1.915*np.sin(g)+.020*np.sin(2*g))%360)
 eps=np.radians(23.439-.0000004*n)
 v=np.stack([np.cos(lon),np.cos(eps)*np.sin(lon),np.sin(eps)*np.sin(lon)],axis=-1)
 t=n/36525.;zeta=np.radians((2306.2181*t+.30188*t*t+.017998*t**3)/3600)
 z=np.radians((2306.2181*t+1.09468*t*t+.018203*t**3)/3600)
 th=np.radians((2004.3109*t-.42665*t*t-.041833*t**3)/3600)
 # Inverse Rz(z) Ry(-theta) Rz(zeta), applied explicitly.
 x,y,zz=v.T;u=np.cos(z)*x+np.sin(z)*y;vv=-np.sin(z)*x+np.cos(z)*y
 q=np.cos(th)*u+np.sin(th)*zz;w=-np.sin(th)*u+np.cos(th)*zz
 return np.stack([np.cos(zeta)*q+np.sin(zeta)*vv,-np.sin(zeta)*q+np.cos(zeta)*vv,w],axis=-1)
def jpl_moon(jd):
 """Direct DE405 FITS Chebyshev interpolation; no ERFA/Meeus lunar primitive."""
 path=pathlib.Path('/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem/JPLEPH.405')
 with fits.open(path) as h:
  desc=h['DE2'].data;record=h['DE3'].data['ChebCoeffs'];print('JPL descriptors',desc,flush=True)
  q=next(r for r in desc if r['Object'].strip()=='Moon (geocentric)')
  pointer,ncoef,nsub=map(int,[q['Pointer'],q['NumCoeff'],q['NumSubIntv']])
  jd=np.asarray(jd);idx=np.searchsorted(record[:,0],jd,side='right')-1
  assert np.all((idx>=0)&(jd<=record[idx,1]))
  sublength=(record[idx,1]-record[idx,0])/nsub
  sub=np.minimum(((jd-record[idx,0])/sublength).astype(int),nsub-1)
  u=2*(jd-record[idx,0]-sub*sublength)/sublength-1
  out=np.zeros((len(jd),3))
  for axis in range(3):
   co=record[idx[:,None],pointer-1+sub[:,None]*ncoef*3+axis*ncoef+np.arange(ncoef)]
   # Clenshaw recurrence, independent of any ephemeris library.
   b1=np.zeros(len(jd));b2=b1.copy()
   for k in range(ncoef-1,0,-1):b0=2*u*b1-b2+co[:,k];b2,b1=b1,b0
   out[:,axis]=u*b1-b2+co[:,0]
 assert np.all((np.linalg.norm(out,axis=1)>340000)&(np.linalg.norm(out,axis=1)<410000))
 return out
def gti_integral(t,gti):
 a=np.asarray(gti['START']);b=np.asarray(gti['STOP']);order=np.argsort(a);a,b=a[order],b[order]
 assert np.all(a[1:]>=b[:-1])
 prefix=np.r_[0,np.cumsum(b-a)];j=np.searchsorted(b,t,side='right');val=prefix[j].copy();valid=j<len(a)
 val[valid]+=np.maximum(0,np.asarray(t)[valid]-a[j[valid]])
 return val
def weights(sc,gti,a,b,p):
 lo=np.maximum(sc['START'],a);hi=np.minimum(sc['STOP'],b)
 length=np.maximum(0,gti_integral(hi,gti)-gti_integral(lo,gti))
 good=(sc['DATA_QUAL']>0)&(sc['LAT_CONFIG']==1)&(hi>lo)
 if p['roicut'].lower()=='yes':good &= separation(sc['RA_ZENITH'],sc['DEC_ZENITH'])<=p['zmax_deg']-p['select_radius_deg']
 return length*sc['LIVETIME']/(sc['STOP']-sc['START'])*good
def pixel_vectors(h,x,y):
 assert h['CTYPE1']=='RA---STG' and h['CTYPE2']=='DEC--STG'
 assert h.get('CROTA2',0)==0
 xx=np.radians((x+1-h['CRPIX1'])*h['CDELT1']);yy=np.radians((y+1-h['CRPIX2'])*h['CDELT2'])
 a,d=np.radians([h['CRVAL1'],h['CRVAL2']]);east=np.array([-np.sin(a),np.cos(a),0]);north=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
 rho2=xx*xx+yy*yy;den=1+rho2/4
 return ((1-rho2/4)[...,None]*vec(h['CRVAL1'],h['CRVAL2'])+xx[...,None]*east+yy[...,None]*north)/den[...,None]
def aperture_sum(arr,h,radius,a=RA,d=DEC,n=13):
 yy,xx=np.indices(arr.shape);angles=sep(pixel_vectors(h,xx,yy),vec(a,d));margin=abs(h['CDELT1'])*1.6
 interior=angles<radius-margin;ey,ex=np.where(abs(angles-radius)<=margin);f=np.zeros(len(ex))
 for dx in (np.arange(n)+.5)/n-.5:
  for dy in (np.arange(n)+.5)/n-.5:f+=sep(pixel_vectors(h,ex+dx,ey+dy),vec(a,d))<=radius
 return float(arr[interior].sum()+np.dot(arr[ey,ex],f/(n*n)))
def sources():
 with fits.open(CAT) as h:c=h[1].data.copy()
 median=float(np.median(c['Flux1000']));angles=separation(c['RAJ2000'],c['DEJ2000'])
 names=np.array([str(x) for x in c['ASSOC1']]);use=((angles<=6)&(c['Flux1000']>median))|np.isin(names,['3C 273','3C 279'])
 return [dict(name=str(r['Source_Name']),assoc=str(r['ASSOC1']),ra=float(r['RAJ2000']),dec=float(r['DEJ2000']),flux1000=float(r['Flux1000']),blank_sep=float(s)) for r,s in zip(c[use],angles[use])]
