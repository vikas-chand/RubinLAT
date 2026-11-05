"""Independent pyLikelihood refit of the R4-1 MEDIUM probe (run 116, 4FGL J1239.5+0443 position).

Reads the retained run inputs (srcmaps, ltcube, bexpmap) read-only and starts from the run's input model.xml copied
to scratch. Fit A: target norm only (Gamma=2 as built). Fit B: target index freed, starts at -2/-3/-4.
TS_g2 and TS_free are both 2*(logL - logL_null), null = target deleted. Holds the live fermitools.lock.
Also: 4FGL catalog spectral parameters for the source; Monte-Carlo ROI fraction outside the 15-deg archive circle.
"""
import fcntl, json, shutil, sys
from pathlib import Path
import numpy as np

run, lock, out = map(Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(run / 'model.xml', out / 'model_in.xml')
res = {}
with open(lock, 'a') as lk:
    fcntl.flock(lk, fcntl.LOCK_EX)
    from BinnedAnalysis import BinnedObs, BinnedAnalysis, BinnedConfig
    from pyLikelihood import NewMinuit
    obs = BinnedObs(srcMaps=str(run / 'srcmaps.fits'), expCube=str(run / 'ltcube.fits'), binnedExpMap=str(run / 'bexpmap.fits'), irfs='P8R3_SOURCE_V3')
    def build():
        return BinnedAnalysis(obs, str(out / 'model_in.xml'), optimizer='NewMinuit', config=BinnedConfig(edisp_bins=-2))
    def fit(like):
        opt = NewMinuit(like.logLike); like.fit(verbosity=0, covar=True, optObject=opt); return like.logLike.value(), opt.getRetCode()
    like = build()
    tgt = next(s for s in like.sourceNames() if s.startswith('R5_'))
    free = [f'{s}:{p}' for s in like.sourceNames() for p in like[s].funcs['Spectrum'].paramNames if like[s].funcs['Spectrum'].getParam(p).isFree()]
    la, ra = fit(like)
    ts_g2 = like.Ts(tgt, reoptimize=False)
    null = la - ts_g2 / 2
    starts = []
    for x0 in (-2.0, -3.0, -4.0):
        lk2 = build(); i = lk2.par_index(tgt, 'Index'); lk2[i] = x0; lk2[i].setFree(True); lk2.syncSrcParams()
        lb, rb = fit(lk2)
        starts.append(dict(start=x0, logL=lb, ret=rb, index=lk2[i].getValue(), err=lk2[i].error(),
                           pref=lk2[lk2.par_index(tgt, 'Prefactor')].getValue()))
    best = max(starts, key=lambda s: s['logL'])
    res.update(target=tgt, free_params_A=free, logL_A=la, ret_A=ra, TS_g2=ts_g2,
               prefactor_A=like[like.par_index(tgt, 'Prefactor')].getValue(), starts=starts,
               TS_free=2 * (best['logL'] - null), gamma=-best['index'], gamma_err=best['err'])
    fcntl.flock(lk, fcntl.LOCK_UN)
from astropy.io import fits
cat = fits.open(Path(sys.argv[4]))[1].data
k = np.where(np.char.strip(cat['Source_Name'].astype(str)) == '4FGL J1239.5+0443')[0][0]
res['catalog'] = {c: (cat[c][k].item() if hasattr(cat[c][k], 'item') else str(cat[c][k])) for c in
                  ('RAJ2000', 'DEJ2000', 'SpectrumType', 'PL_Index', 'Unc_PL_Index', 'LP_Index', 'LP_beta', 'Pivot_Energy', 'Flux1000', 'Signif_Avg')}
def unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec); return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)
rng = np.random.default_rng(1)
def outside(ra, dec, R=15.0, n=4_000_000):
    # uniform points in a cap of radius R about (ra,dec): rotate a cap about the pole
    z = rng.uniform(np.cos(np.radians(R)), 1, n); phi = rng.uniform(0, 2 * np.pi, n); s = np.sqrt(1 - z * z)
    v = np.stack([s * np.cos(phi), s * np.sin(phi), z], -1)
    a, d = np.radians(ra), np.radians(dec)
    th = np.pi / 2 - d
    Ry = np.array([[np.cos(th), 0, np.sin(th)], [0, 1, 0], [-np.sin(th), 0, np.cos(th)]])
    Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    w = v @ (Rz @ Ry).T
    c = unit(186.609, 8.394)
    return float(np.mean(np.degrees(np.arccos(np.clip(w @ c, -1, 1))) > R))
res['roi_outside_archive'] = {name: outside(*xy) for name, xy in
    {'4FGL J1223.5+0818': None, '4FGL J1223.0+1100': None, '4FGL J1239.5+0443': None}.items()
    for xy in [tuple(float(cat[c][np.where(np.char.strip(cat['Source_Name'].astype(str)) == name)[0][0]]) for c in ('RAJ2000', 'DEJ2000'))]}
(out / 'refit_check.json').write_text(json.dumps(res, indent=1, default=str))
print(json.dumps(res, indent=1, default=str))
