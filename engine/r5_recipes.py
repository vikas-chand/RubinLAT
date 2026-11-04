"""Protected, floor-free R5 adapters; legacy prep and profiles are unchanged."""
from pathlib import Path
import json
import shutil
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from engine.pipeline_common import ConfigError, write_json
from engine.product_store import clean, file_record


def validate_run(run):
    """Determine the mode from preparation metadata, then require its inputs."""
    run=Path(run)
    if (run/'run_manifest.json').exists(): raise ConfigError('Run is cleaned or partly cleaned')
    meta=json.loads((run/'prep_meta.json').read_text())
    binned=meta['recipe']['name']!='SHORT'
    required=('gtmktime.fits','ft2.fits','ltcube.fits','model.xml')+(
        ('ccube.fits','srcmaps.fits','bexpmap.fits') if binned else ('diffrsp.fits','expmap.fits'))
    if any(not (run/p).is_file() for p in required): raise ConfigError('Recipe input missing; re-prepare required')
    if not binned and (run/'ccube.fits').exists(): raise ConfigError('Unexpected binned input in SHORT preparation')
    return binned


def reusable_run(run):
    try: validate_run(run);return True
    except (OSError,ValueError,KeyError,ConfigError): return False


def prepare(wd, name, plan, window, bundle, *, lock_held=False, execute=None):
    if not lock_held: raise RuntimeError('R5 preparation requires the caller Fermitools lock')
    from engine.r5_safety import require_space
    from engine.pipeline_config import data_root
    require_space(data_root())
    from engine import prep
    run = execute or prep.run_gt
    wd = Path(wd); wd.mkdir(parents=True,exist_ok=False)
    p = window['recipe']['settings']; short = window['recipe']['name']=='SHORT'
    from engine.r5_data import visibility
    live=visibility(bundle['ft2'],window,plan['ra'],plan['dec'],bundle.get('ph_files',()))
    shutil.copyfile(bundle['ft2'],wd/'ft2.fits')
    def tool(name, **params): return run(name,**{k:str(v) if isinstance(v,Path) else v for k,v in params.items()})
    tool('gtselect',infile='@'+bundle['ph_list'],outfile=wd/'selected.fits',ra=plan['ra'],dec=plan['dec'],
         rad=p['select_radius_deg'],tmin=window['met_start'],tmax=window['met_stop'],emin=p['emin_mev'],emax=p['emax_mev'],
         zmax=p['zmax_deg'],evclass=p['evclass'],evtype=p['evtype'])
    time_filter=p['mktime_filter']
    if window['recipe']['name'] in ('MEDIUM','LONG'):
        cut=p.get('sun_cut_deg',25.)
        time_filter+=f" && ANGSEP(RA_SUN,DEC_SUN,{plan['ra']:.15g},{plan['dec']:.15g})>{cut:.15g}"
    tool('gtmktime',scfile=wd/'ft2.fits',evfile=wd/'selected.fits',outfile=wd/'gtmktime.fits',
         filter=time_filter,roicut=p['roicut'])
    n = prep.n_events(wd/'gtmktime.fits')
    if live['status']=='excluded_sun':
        meta=dict(n_events=n,recipe=window['recipe'],mktime_filter=time_filter,**live)
        write_json(wd/'prep_meta.json',meta)
        return meta
    tool('gtltcube',evfile=wd/'gtmktime.fits',scfile=wd/'ft2.fits',outfile=wd/'ltcube.fits',
         dcostheta=.025,binsz=1.,zmax=p['zmax_deg'])
    blocks = [prep._target_block(name,plan['ra'],plan['dec'],free_index=p.get('target_index_free',False)),
              prep._gal_block(p['gal_norm']),prep._iso_block(p.get('iso_norm'))]
    if short:
        prep._write_xml(wd/'model.xml',blocks,name+' R5 SHORT')
        prep._write_xml(wd/'model_nogrb.xml',blocks[1:],name+' null model')
        shutil.copyfile(wd/'gtmktime.fits',wd/'diffrsp.fits')
        tool('gtdiffrsp',evfile=wd/'diffrsp.fits',scfile=wd/'ft2.fits',srcmdl=wd/'model.xml',irfs=p['irf'])
        tool('gtexpmap',evfile=wd/'diffrsp.fits',scfile=wd/'ft2.fits',expcube=wd/'ltcube.fits',outfile=wd/'expmap.fits',
             irfs=p['irf'],srcrad=p['select_radius_deg']+10,nlong=120,nlat=120,nenergies=20)
    else:
        from engine.fgl_xml import build_blocks
        from engine.r5_identity import catalog_path
        field,shapes = build_blocks(str(catalog_path()),plan['ra'],plan['dec'],p['fgl_radius_deg'],
                    free_radius=p['free_radius_deg'],exclude_radius=p['fgl_exclude_radius_deg'],
                    free_sources=tuple(p['free_sources']),exact_shapes=p['fgl_exact_shapes'])
        prep._write_xml(wd/'model.xml',blocks+field,name+' R5 '+window['recipe']['name'])
        grid = dict(coordsys='CEL',xref=plan['ra'],yref=plan['dec'],axisrot=0.,proj=p['proj'],binsz=p['binsz_deg'],
                    ebinalg='LOG',emin=p['emin_mev'],emax=p['emax_mev'],enumbins=p['enumbins'])
        tool('gtbin',algorithm='CCUBE',evfile=wd/'gtmktime.fits',scfile=wd/'ft2.fits',outfile=wd/'ccube.fits',
             nxpix=p['npix'],nypix=p['npix'],**grid)
        tool('gtexpcube2',infile=wd/'ltcube.fits',cmap='none',outfile=wd/'bexpmap.fits',irfs=p['irf'],
             evtype=p['evtype'],edisp_bins=p['edisp_bins'],nxpix=700,nypix=700,**grid)
        tool('gtsrcmaps',scfile=wd/'ft2.fits',expcube=wd/'ltcube.fits',cmap=wd/'ccube.fits',srcmdl=wd/'model.xml',
             bexpmap=wd/'bexpmap.fits',outfile=wd/'srcmaps.fits',irfs=p['irf'],edisp_bins=p['edisp_bins'],ptsrc='yes')
    meta = dict(status='ok',n_events=n,channel='grb' if short else 'sn',recipe=window['recipe'],
                met_start=window['met_start'],met_stop=window['met_stop'],edisp_bins=p.get('edisp_bins',0),
                event_floor=None,plan_fingerprint=plan['fingerprint'],mktime_filter=time_filter)
    write_json(wd/'prep_meta.json',meta)
    return meta


def exposure_integral(energies, exposure, gamma=2.):
    """Exact piecewise power-law quadrature, FBOT fill_zero_events.py:99–127."""
    e,x = np.asarray(energies,dtype=float),np.asarray(exposure,dtype=float)
    if len(e)<2 or np.any(np.diff(e)<=0) or np.any(x<0) or not np.all(np.isfinite(x)):
        raise ConfigError('Invalid exposure quadrature nodes')
    norm = 1/np.log(e[-1]/e[0]) if gamma==1 else (1-gamma)/(e[-1]**(1-gamma)-e[0]**(1-gamma))
    f = x*norm*e**(-gamma); total = 0.
    for a,b,fa,fb in zip(e[:-1],e[1:],f[:-1],f[1:]):
        if fa<=0 or fb<=0: total += .5*(fa+fb)*(b-a); continue
        slope = np.log(fb/fa)/np.log(b/a)
        total += fa*a*np.log(b/a) if abs(slope+1)<1e-8 else (fb*b-fa*a)/(slope+1)
    return float(total)


def exposure_at(wd,ra,dec):
    wd = Path(wd); p = wd/('bexpmap.fits' if (wd/'bexpmap.fits').exists() else 'expmap.fits')
    with fits.open(p) as h:
        w = WCS(h[0].header).celestial
        x,y = w.world_to_pixel_values(ra,dec); ix,iy = int(round(float(x))),int(round(float(y)))
        data = h[0].data
        if not (0<=iy<data.shape[-2] and 0<=ix<data.shape[-1]): raise ConfigError('Source outside exposure map')
        e = np.asarray([r[0] for r in h['ENERGIES'].data],dtype=float)
        return exposure_integral(e,data[:,iy,ix])


def measurement(wd,event,window,live,*,fit=None,exposure=None):
    from engine.prep import n_events
    meta=Path(wd)/'prep_meta.json'
    if meta.exists() and json.loads(meta.read_text()).get('status')=='excluded_sun':
        return dict(outcome='excluded_sun',livetime=0.,TS_g2=None,TS_free=None,
                    photon_flux=None,ul95_profile=None,coverage_status='excluded_sun')
    n = n_events(Path(wd)/'gtmktime.fits')
    eint = exposure if exposure is not None else exposure_at(wd,event['ra'],event['dec'])
    if eint<=0: raise ConfigError('Positive in-view livetime but nonpositive integrated exposure')
    if n==0:
        r = dict(outcome='ok_zero_counts',TS_g2=0.,photon_flux=None,ul95_profile=2.9957/eint,
                 profile_status='ok',fit_qc={'status':'PASS','method':'analytic zero counts'},display='UL95')
    else:
        if fit is None:
            from engine.rubinlat_search import product_likelihood_g2
            fit = product_likelihood_g2
        try:
            r = fit(wd,event['source_name'],out=wd,free_index=False)
            if window['recipe']['name'] in ('MEDIUM','LONG'):
                threshold=window['recipe']['settings']['free_index_refit_ts']
                r['free_index_refit_ts']=threshold
                r['free_index_refit_requested']=(r.get('TS_g2') or 0)>=threshold
                if r['free_index_refit_requested']:
                    # The shared product kernel refines at TS>=9. Gate it here
                    # at the SN-r3 threshold, preserving the original Gamma=2
                    # fit, QC, flux and profile UL independently of refinement.
                    try:
                        refit_out=Path(wd)/'index_refit';refit_out.mkdir(exist_ok=True)
                        before=file_record(Path(wd)/'model_g2.xml')['sha256'] if (Path(wd)/'model_g2.xml').exists() else None
                        refined=fit(wd,event['source_name'],out=refit_out,free_index=True,limits=False)
                        after=file_record(Path(wd)/'model_g2.xml')['sha256'] if before else None
                        if before!=after: raise RuntimeError('Free-index refinement changed the Gamma=2 model')
                        if (refit_out/'model_free.xml').exists(): shutil.copyfile(refit_out/'model_free.xml',Path(wd)/'model_free.xml')
                        r.update(model_g2_sha256_before_refit=before,model_g2_sha256_after_refit=after)
                        r.update({k:v for k,v in refined.items() if k.startswith(('TS_free','free_fit_'))
                                  or k in ('gamma','gamma_err','gamma_fixed')})
                    except RuntimeError as exc:
                        from engine.pipeline_common import redact
                        r.update(free_fit_status=-1,free_fit_qc={'status':'FAIL','reason':redact(str(exc))})
            r['outcome'] = 'fit_failed' if r.get('fit_qc',{}).get('status')=='FAIL' else 'ok'
            if r['outcome']=='fit_failed': r['display']='QC_FAIL'
        except RuntimeError as exc:
            from engine.pipeline_common import redact
            r = dict(outcome='fit_failed',TS_g2=None,photon_flux=None,ul95_profile=None,
                     fit_qc={'status':'FAIL','reason':redact(str(exc))},display='QC_FAIL')
        if r.get('profile_status')=='NO_CROSSING' and r.get('display')!='QC_FAIL': r['display'] = 'UL above grid'
    from engine.r5_qc import apply
    apply(r,event['source_name'],window['recipe']['settings'])
    from engine.r5_neighbours import diagnose
    r.update(diagnose(wd,event,window,zero_counts=n==0))
    r['models']=[file_record(Path(wd)/name) for name in ('model.xml','model_g2.xml','model_free.xml') if (Path(wd)/name).exists()]
    return clean(dict(r,n_events=n,exposure=eint,livetime=live,recipe=window['recipe']['name'],
                      validation=window['recipe']['validation']))
