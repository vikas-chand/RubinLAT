"""Independent P7 verification. No pipeline/replay imports.

Spherical cosine distances; STG circle/square intersection area with adaptive
1D integration; Poisson probabilities from gamma-density integrals; normal
equivalent from a root of math.erfc. No subpixel quadrature or scipy.stats.
"""
from pathlib import Path
import json, math, hashlib, csv
from xml.etree import ElementTree as ET
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.integrate import quad
from scipy.optimize import brentq

V=Path(__file__).resolve().parents[1]; W=V.parents[2]; R=V.parent/'round10_replay'
CAT=Path('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit')

def angle(a,d,a0,d0):
    a,d,a0,d0=[np.deg2rad(np.asarray(x,dtype=float)) for x in (a,d,a0,d0)]
    return np.rad2deg(np.arccos(np.clip(np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(a-a0),-1,1)))

def circle(w,ra,dec,radius):
    # Direct geodesic solution, projected at 24 bearings. A spherical circle
    # maps to an exact circle under this isotropic stereographic projection.
    assert list(w.wcs.ctype)==['RA---STG','DEC--STG']
    assert abs(abs(w.wcs.cdelt[0])-abs(w.wcs.cdelt[1]))<1e-12
    a,d,r=np.deg2rad([ra,dec,radius]);t=np.arange(24)*2*np.pi/24
    lat=np.arcsin(np.sin(d)*np.cos(r)+np.cos(d)*np.sin(r)*np.cos(t))
    lon=a+np.arctan2(np.sin(t)*np.sin(r)*np.cos(d),np.cos(r)-np.sin(d)*np.sin(lat))
    x,y=w.world_to_pixel_values(np.rad2deg(lon),np.rad2deg(lat))
    # Solve using only three points, use the remaining points as validation.
    use=[0,8,16]; A=np.column_stack([2*x[use],2*y[use],np.ones(3)])
    cx,cy,c=np.linalg.solve(A,(x*x+y*y)[use]);rad=math.sqrt(c+cx*cx+cy*cy)
    assert np.max(np.abs(np.hypot(x-cx,y-cy)-rad))<1e-8
    return cx,cy,rad

def weights(shape,c):
    cx,cy,r=c;ny,nx=shape;out=np.zeros(shape)
    for iy in range(max(0,int(math.floor(cy-r-.5))),min(ny,int(math.ceil(cy+r+.5)))):
        yl,yh=iy-.5-cy,iy+.5-cy
        for ix in range(max(0,int(math.floor(cx-r-.5))),min(nx,int(math.ceil(cx+r+.5)))):
            xl,xh=ix-.5-cx,ix+.5-cx
            if max(abs(xl),abs(xh))**2+max(abs(yl),abs(yh))**2<=r*r:
                out[iy,ix]=1.;continue
            low=max(xl,-r);high=min(xh,r)
            if low>=high:continue
            points=[]
            for y in (yl,yh):
                if abs(y)<r:
                    q=math.sqrt(r*r-y*y)
                    points.extend(x for x in (-q,q) if low<x<high)
            def section(x):
                s=math.sqrt(max(0.,r*r-x*x))
                return max(0.,min(yh,s)-max(yl,-s))
            out[iy,ix]=quad(section,low,high,points=sorted(set(points)),epsabs=2e-11,epsrel=2e-11)[0]
    return out

def significance(n,mu):
    if n==mu:return 0.,1.
    excess=n>mu
    if mu==0:return (float('inf'),0.)
    # P(N>=n)=integral_0^mu Gamma(n,1); P(N<=n)=integral_mu^inf Gamma(n+1,1).
    k=n if excess else n+1
    def density(x):
        if x==0:return 1. if k==1 else 0.
        return math.exp((k-1)*math.log(x)-x-math.lgamma(k))
    p=quad(density,0.,mu,epsabs=1e-60,epsrel=2e-12)[0] if excess else quad(density,mu,np.inf,epsabs=1e-60,epsrel=2e-12)[0]
    z=0. if p>=.5 else brentq(lambda z:math.erfc(z/math.sqrt(2))/2-p,0,40,xtol=1e-13)
    return z if excess else -z,p

def main():
    with fits.open(CAT) as h:
        tab=h['LAT_Point_Source_Catalog'].data.copy();threshold=float(h[1].header['VARMIN']);version=h[1].header['VERSION']
    flux=np.array(tab['Flux1000'],float);median=float(np.median(flux[np.isfinite(flux)]))
    new=json.loads((R/'science_progress.json').read_text())
    hist=json.loads((R/'historical_p7.json').read_text())
    old=json.loads((V.parent/'round9_replay/science_progress.json').read_text())
    oldruns={x['case']['label']:Path(x['run_dir']) for x in old['windows']}
    rows=[];selection=[];checks=[];errors=[];weight_cache={};model_tables=[]
    for group,windows in [('real',new['windows']),('historical',hist['windows'])]:
        for x in windows:
            label=x.get('label',x['case'].get('label'));diag=x.get('numbers',x)['neighbour_check']
            ra,dec=(x['case']['ra'],x['case']['dec']) if group=='real' else (186.95,8.5)
            dd=angle(tab['RAJ2000'],tab['DEJ2000'],ra,dec)
            selected=(dd<=5)&((flux>median)|(np.array(tab['Variability_Index'],float)>threshold))
            names={str(n).strip() for n in tab['Source_Name'][selected]}
            actual={s['name'] for s in diag['sources']}
            selection.append(dict(group=group,window=label,selected=sorted(names),match=names==actual))
            if names!=actual:errors.append([group,label,'selection mismatch'])
            run=Path(x['run_dir']) if group=='real' else oldruns[label]
            if diag['status']!='ok':
                assert label=='blank_september' and x['visibility']['livetime']==0
                for s in diag['sources']:rows.append(dict(group=group,window=label,source=s['name'],status='excluded_sun',observed=None,predicted=None,sigma=None,claimed_observed=s['observed'],note='No selected-photon/model artifact; zero inferred from zero GTI (accepted brief error).'))
                continue
            cube=Path(diag['inputs'][0]['path'])
            with fits.open(cube) as h:
                header=h[0].header;w=WCS(header).celestial;en=np.asarray(h['EBOUNDS'].data['E_MIN'],float)
                unit=h['EBOUNDS'].columns['E_MIN'].unit;assert unit=='keV'
                assert np.isclose(en,1e6,rtol=2e-5).any()
                image=np.asarray(h[0].data,dtype=float)[en>=1e6*(1-2e-5)].sum(axis=0)
                included={str(n).strip() for n in h['CATALOG_SOURCES'].data['NAME']}
            xml_names={s.attrib['name'] for s in ET.parse(run/'model.xml').getroot().findall('source') if s.attrib['name'].startswith('4FGL ')}
            assert included==xml_names
            model_tables.append(dict(group=group,window=label,catalog_names_match_original_model_xml=True))
            with fits.open(run/'gtmktime.fits') as h:
                ev=h['EVENTS'].data;ev=ev[ev['ENERGY']>=1000];era=np.array(ev['RA'],float);edec=np.array(ev['DEC'],float)
                energy=np.array(ev['ENERGY'])
            with np.load(diag['inputs'][1]['path']) as saved:
                assert np.array_equal(era,saved['ra']) and np.array_equal(edec,saved['dec']) and np.array_equal(energy,saved['energy'])
            if group=='historical':
                with fits.open(x['original_model_cube']['path']) as h:assert np.array_equal(h[0].data[:,110:210,110:210],fits.getdata(cube))
            for s in diag['sources']:
                c=circle(w,s['ra'],s['dec'],1.);cx,cy,rad=c;ny,nx=image.shape
                bounds=[cx-rad,cx+rad,cy-rad,cy+rad]
                contained=cx-rad>=.5 and cx+rad<=nx-1.5 and cy-rad>=.5 and cy+rad<=ny-1.5
                status='ok' if contained and s['name'] in included else 'skipped'
                reason='absent' if s['name'] not in included else ('edge' if not contained else None)
                entry=dict(group=group,window=label,source=s['name'],association=s['display_name'],status=status,skip_class=reason,boundary_pixel_extrema=bounds,claimed_status=s['status'],claimed_skip=s.get('skip_reason'))
                if status!=s['status']:errors.append([group,label,s['name'],'skip mismatch'])
                if status=='ok':
                    n=int(np.count_nonzero(angle(era,edec,s['ra'],s['dec'])<=1))
                    key=(tuple(image.shape),tuple(w.wcs.crval),tuple(w.wcs.cdelt),s['name'])
                    if key not in weight_cache:weight_cache[key]=weights(image.shape,c)
                    mu=float(np.sum(image*weight_cache[key]));z,p=significance(n,mu);z_saved,p_saved=significance(n,s['predicted'])
                    entry.update(observed=n,predicted=mu,sigma=z,one_sided_p=p,warning=abs(z)>3,claimed_observed=s['observed'],claimed_predicted=s['predicted'],claimed_sigma=s['sigma'],sigma_at_claimed_prediction=z_saved,relative_prediction_difference=mu/s['predicted']-1)
                    if n!=s['observed'] or abs(z_saved-s['sigma'])>1e-9 or (abs(z)>3)!=bool(s['warning']):errors.append([group,label,s['name'],'numerical mismatch'])
                rows.append(entry)
            checks.append(dict(group=group,window=label,selected_events_match_npz=True,source_cube=str(cube),original_events=str(run/'gtmktime.fits')))
            (V/'p7_rows.json').write_text(json.dumps(rows,indent=2)+'\n')
    model_hashes=[]
    for x in new['windows']:
        for m in x['numbers'].get('models',[]):
            unchanged=hashlib.sha256(Path(m['path']).read_bytes()).hexdigest()==m['sha256'];assert unchanged
            model_hashes.append(dict(window=x['case']['label'],path=m['path'],saved_sha=m['sha256'],unchanged=unchanged))
    result=dict(method=__doc__,catalog=str(CAT),catalog_version=version,VARMIN=threshold,Flux1000_median=median,source_selection=selection,checks=checks,rows=rows,errors=errors,catalog_source_table_checks=model_tables,saved_fit_model_sha_checks=model_hashes)
    for g in ('real','historical'):
        usable=[r for r in rows if r['group']==g and r['status']=='ok']
        result[g]=dict(rows=sum(r['group']==g for r in rows),usable=len(usable),max_relative_prediction_difference=max(abs(r['relative_prediction_difference']) for r in usable),warnings=[r for r in usable if r['warning']])
    (V/'p7_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k in ('real','historical','errors','VARMIN','Flux1000_median')},indent=2))

if __name__=='__main__':main()
