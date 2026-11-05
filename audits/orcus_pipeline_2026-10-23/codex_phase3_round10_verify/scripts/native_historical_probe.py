"""Native-grid counterfactual for the one retrospective warning; no fitting."""
from pathlib import Path
import os,sys,json,subprocess,fcntl,time,hashlib
V=Path(__file__).resolve().parents[1];W=V.parents[2];sys.path[:0]=[str(W),str(W/'engine'),str(V/'scripts')]
os.environ['RUBINLAT_DATA']=str(V/'native_historical_data')
os.environ['RUBINLAT_FGL']='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'
def main():
    assert os.environ['CONDA_DEFAULT_ENV']=='threeML'
    old=json.loads((V.parent/'round9_replay/science_progress.json').read_text())
    window=next(x for x in old['windows'] if x['case']['label']=='A_30_40_2')
    dest=V/'native_historical';subprocess.run(['/bin/cp','-cRp',window['run_dir'],str(dest)],check=True)
    original={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.glob('model*.xml')}
    with (W/'RubinLAT_data/state/fermitools.lock').open('rb') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX);start=time.monotonic()
        from engine.rubinlat_search import fermi_env
        fermi_env(pfiles_dir=V/'native_historical_pfiles')
        from BinnedAnalysis import BinnedAnalysis
        def nofit(*a,**k):raise AssertionError('No fits authorized')
        BinnedAnalysis.fit=BinnedAnalysis.optimize=nofit
        from engine.r5_neighbours import diagnose
        from engine.r5_policy import recipe
        out=diagnose(dest,dict(ra=186.95,dec=8.5,source_name='Round9_blank'),dict(recipe=recipe(864000)))
        elapsed=time.monotonic()-start;fcntl.flock(lock,fcntl.LOCK_UN)
    # Verify the production outcome using the independent circle-area primitive.
    from verify_p7 import circle,weights,angle,significance
    from astropy.io import fits
    from astropy.wcs import WCS
    import numpy as np
    with fits.open(dest/'neighbour_counts.fits') as h:
        image=np.asarray(h[0].data,float)[h['EBOUNDS'].data['E_MIN']>=1e6*(1-2e-5)].sum(0);w=WCS(h[0].header).celestial
    with fits.open(dest/'gtmktime.fits') as h:ev=h['EVENTS'].data.copy();ev=ev[ev['ENERGY']>=1000]
    own=[]
    for s in out['neighbour_check']['sources']:
        if s['status']!='ok':continue
        n=int(np.count_nonzero(angle(ev['RA'],ev['DEC'],s['ra'],s['dec'])<=1.));mu=float(np.sum(image*weights(image.shape,circle(w,s['ra'],s['dec'],1.))))
        z,p=significance(n,mu);own.append(dict(source=s['name'],observed=n,predicted=mu,sigma=z,warning=abs(z)>3))
    final={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.glob('model*.xml')}
    result=dict(window=window['case'],fermitools_seconds=elapsed,fit_calls=0,model_hashes_before=original,model_hashes_after=final,model_unchanged=original==final,native_diagnostic=out,independent_native=own)
    (V/'native_historical_probe.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(own,indent=2))
if __name__=='__main__':main()
