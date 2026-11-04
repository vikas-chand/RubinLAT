"""Quiet-epoch variant: same field, model and tool arguments as the 864000-s cum fit, time range shifted to
epochs with the Sun > 100 deg and the Moon > 45 deg from the target.

Does the frozen MEDIUM background (Gal = Iso = 1, 4FGL at catalog) predict the observed counts?

Independent of engine/: rebuilds each window from the archive copies with the receipt's tool arguments, then
(A) fits the MEDIUM model as built (target norm only) and (B) frees only the Gal and Iso norms.
Reports observed vs predicted counts overall and per energy band, the fitted diffuse norms and 2*dlogL(B-A).
Holds the live fermitools.lock for the whole run. Writes only inside the output directory.
"""
import fcntl, json, shutil, subprocess, sys, time
from pathlib import Path
import numpy as np

prog, archive, lock, out = map(Path, sys.argv[1:5])
CASES = [('SN_field_C4', 864000, 'cum', 797299200.0), ('SN_field_C4', 864000, 'cum', 801705600.0)]
d = json.loads(prog.read_text())
ph, ft2 = archive / 'ph_0000.fits', archive / 'ft2.fits'

def gt(tool, **kw):
    t = time.time()
    r = subprocess.run([tool] + [f'{k}={v}' for k, v in kw.items()] + ['chatter=1'], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f'{tool} failed: {r.stdout[-500:]} {r.stderr[-500:]}')
    return round(time.time() - t, 1)

def components(like, target):
    gal, iso = 'GalDiffuse', 'IsoDiffuse'
    cnt = {s: np.asarray(like._srcCnts(s)) for s in like.sourceNames()}
    fgl = sum(v for s, v in cnt.items() if s.startswith('4FGL'))
    return dict(target=cnt[target], gal=cnt[gal], iso=cnt[iso], fgl=fgl, total=sum(cnt.values()))

def fit(like):
    from pyLikelihood import NewMinuit
    opt = NewMinuit(like.logLike); like.fit(verbosity=0, covar=True, optObject=opt)
    return like.logLike.value(), opt.getRetCode()

def band_table(nobs, comp, edges):
    bands = [(100, 300), (300, 1000), (1000, 10000), (10000, 100000)]
    rows = []
    for lo, hi in bands:
        c = np.sqrt(edges[:-1] * edges[1:]); k = (c >= lo) & (c < hi)  # every bin in exactly one band
        rows.append(dict(band_mev=[lo, hi], obs=float(nobs[k].sum()),
                         **{c: float(v[k].sum()) for c, v in comp.items()}))
    return rows

results = []
with open(lock, 'a') as lk:
    fcntl.flock(lk, fcntl.LOCK_EX)
    from BinnedAnalysis import BinnedObs, BinnedAnalysis, BinnedConfig
    for ev, tk, role, qstart in CASES:
        m = next(x for x in d['measurements'] if (x['event'], x['t_k'], x['role']) == (ev, tk, role))
        a = {c['tool']: dict(c['arguments']) for c in m['commands']}
        a['gtselect'].update(tmin=qstart, tmax=qstart + 864000.0)
        wd = out / f'quiet_{int(qstart)}'
        if wd.exists(): shutil.rmtree(wd)
        wd.mkdir(parents=True)
        shutil.copyfile(Path(m['run_dir']) / 'model.xml', wd / 'model.xml')
        g, mk, lt, b, ex = a['gtselect'], a['gtmktime'], a['gtltcube'], a['gtbin'], a['gtexpcube2']
        grid = {k: b[k] for k in ('coordsys', 'xref', 'yref', 'axisrot', 'proj', 'binsz', 'ebinalg', 'emin', 'emax', 'enumbins')}
        wall = dict(
            gtselect=gt('gtselect', infile=ph, outfile=wd / 'sel.fits', **{k: g[k] for k in ('ra', 'dec', 'rad', 'tmin', 'tmax', 'emin', 'emax', 'zmax', 'evclass', 'evtype')}),
            gtmktime=gt('gtmktime', scfile=ft2, evfile=wd / 'sel.fits', outfile=wd / 'mkt.fits', filter=mk['filter'], roicut=mk['roicut']),
            gtltcube=gt('gtltcube', evfile=wd / 'mkt.fits', scfile=ft2, outfile=wd / 'ltcube.fits', dcostheta=lt['dcostheta'], binsz=lt['binsz'], zmax=lt['zmax']),
            gtbin=gt('gtbin', algorithm='CCUBE', evfile=wd / 'mkt.fits', scfile=ft2, outfile=wd / 'ccube.fits', nxpix=b['nxpix'], nypix=b['nypix'], **grid),
            gtexpcube2=gt('gtexpcube2', infile=wd / 'ltcube.fits', cmap='none', outfile=wd / 'bexp.fits', irfs=ex['irfs'], evtype=ex['evtype'], edisp_bins=ex['edisp_bins'], nxpix=ex['nxpix'], nypix=ex['nypix'], **grid),
            gtsrcmaps=gt('gtsrcmaps', scfile=ft2, expcube=wd / 'ltcube.fits', cmap=wd / 'ccube.fits', srcmdl=wd / 'model.xml', bexpmap=wd / 'bexp.fits', outfile=wd / 'srcmaps.fits', irfs=ex['irfs'], edisp_bins=ex['edisp_bins'], ptsrc='yes'))
        from astropy.io import fits
        n_sel = len(fits.getdata(wd / 'mkt.fits', 'EVENTS'))
        obs = BinnedObs(srcMaps=str(wd / 'srcmaps.fits'), expCube=str(wd / 'ltcube.fits'), binnedExpMap=str(wd / 'bexp.fits'), irfs=ex['irfs'])
        like = BinnedAnalysis(obs, str(wd / 'model.xml'), optimizer='NewMinuit', config=BinnedConfig(edisp_bins=int(ex['edisp_bins'])))
        target = next(s for s in like.sourceNames() if s.startswith('R5_'))
        free_a = [f'{s}:{pn}' for s in like.sourceNames() for pn in like[s].funcs['Spectrum'].paramNames
                  if like[s].funcs['Spectrum'].getParam(pn).isFree()]
        nobs = np.asarray(like.nobs); edges = np.asarray(like.energies)
        logl_a, rc_a = fit(like); comp_a = components(like, target)
        ts_a = like.Ts(target, reoptimize=False)
        gal = like.par_index('GalDiffuse', 'Prefactor'); iso = like.par_index('IsoDiffuse', 'Normalization')
        like[gal].setFree(True); like[iso].setFree(True); like.syncSrcParams()
        logl_b, rc_b = fit(like); comp_b = components(like, target)
        ts_b = like.Ts(target, reoptimize=True)
        r = dict(event=ev, t_k=tk, role=role, quiet_tmin=qstart, n_events_mine=n_sel, n_events_receipt=m['numbers']['n_events'],
                 free_params_A=free_a, wall_s=wall,
                 obs_total=float(nobs.sum()),
                 A=dict(ret=rc_a, logL=logl_a, TS_target=ts_a, pred_total=float(comp_a['total'].sum()),
                        pred_over_obs=float(comp_a['total'].sum() / nobs.sum()),
                        parts={k: float(v.sum()) for k, v in comp_a.items()}, bands=band_table(nobs, comp_a, edges)),
                 B=dict(ret=rc_b, logL=logl_b, TS_target=ts_b, gal_norm=like[gal].getValue(), gal_err=like[gal].error(),
                        iso_norm=like[iso].getValue(), iso_err=like[iso].error(),
                        pred_total=float(comp_b['total'].sum()), parts={k: float(v.sum()) for k, v in comp_b.items()},
                        bands=band_table(nobs, comp_b, edges)),
                 two_dlogL_B_minus_A=2 * (logl_b - logl_a))
        results.append(r)
        print(json.dumps({k: r[k] for k in ('quiet_tmin', 'event', 't_k', 'role', 'n_events_mine', 'n_events_receipt', 'obs_total', 'two_dlogL_B_minus_A')}),
              'A pred/obs', round(r['A']['pred_over_obs'], 4), 'B gal', round(r['B']['gal_norm'], 3), '+-', round(r['B']['gal_err'], 3),
              'iso', round(r['B']['iso_norm'], 3), '+-', round(r['B']['iso_err'], 3), flush=True)
        for p in ('srcmaps.fits', 'bexp.fits', 'ltcube.fits', 'sel.fits'):
            (wd / p).unlink()
    fcntl.flock(lk, fcntl.LOCK_UN)
(out / 'frozen_model_check_quiet.json').write_text(json.dumps(results, indent=1))
