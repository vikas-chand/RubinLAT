"""P7 catalog-variability warnings; evaluate only, never fit or alter a recipe."""
from pathlib import Path
import math
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from astropy import units as u
from scipy.stats import poisson, norm
from engine.pipeline_common import ConfigError
from engine.product_store import file_record


def separation(ra,dec,lon,lat):
    a,b,c,d=map(np.radians,(ra,dec,lon,lat))
    h=np.clip(np.sin((b-d)/2)**2+np.cos(b)*np.cos(d)*np.sin((a-c)/2)**2,0,1)
    return np.degrees(2*np.arctan2(np.sqrt(h),np.sqrt(1-h)))


def candidates(path,ra,dec,radius=5.):
    with fits.open(path,memmap=False) as h:
        t=h['LAT_Point_Source_Catalog']; rows=t.data
        threshold=float(t.header['VARMIN'])
        flux=np.asarray(rows['Flux1000'],float);median=float(np.median(flux[np.isfinite(flux)]))
        dist=separation(rows['RAJ2000'],rows['DEJ2000'],ra,dec)
        use=(dist<=radius)&((flux>median)|(rows['Variability_Index']>threshold))
        sources=[]
        for i in np.flatnonzero(use):
            row=rows[i];name=str(row['Source_Name']).strip()
            association=str(row['ASSOC1']).strip() if 'ASSOC1' in rows.names else ''
            sources.append(dict(name=name,display_name=association or name,ra=float(row['RAJ2000']),dec=float(row['DEJ2000']),
                distance_deg=float(dist[i]),flux1000=float(flux[i]),variability_index=float(row['Variability_Index']),
                above_median=bool(flux[i]>median),variable=bool(row['Variability_Index']>threshold)))
        return dict(sources=sources,catalog=file_record(path),catalog_version=t.header.get('VERSION'),
                    catalog_variability_threshold=threshold,catalog_threshold_keyword='LAT_Point_Source_Catalog:VARMIN',
                    catalog_flux1000_median=median)


def poisson_sigma(observed,predicted):
    """Inclusive exact one-sided Poisson tail; signed normal equivalent.

    No Gaussian counts approximation or fitted-error estimate. Inclusive discrete
    tails are conservative. The sign is descriptive when the tail exceeds 1/2.
    The two-sided test at 3 sigma is equivalently tail < normal.sf(3).
    """
    if not math.isfinite(predicted) or predicted<0:raise ConfigError('Invalid neighbour model prediction')
    if observed==predicted:return 0.,1.
    bright=observed>predicted
    logp=float(poisson.logsf(observed-1,predicted) if bright else poisson.logcdf(observed,predicted))
    from scipy.special import ndtri_exp
    z=max(0.,float(-ndtri_exp(logp)))
    return (z if bright else -z),float(np.exp(logp))


def aperture(wcs,shape,ra,dec,radius,subpixels):
    """Require the entire sky aperture within the actual fitted pixel footprint."""
    ny,nx=shape;center=SkyCoord(ra*u.deg,dec*u.deg)
    ring=center.directional_offset_by(np.linspace(0,360,1441)*u.deg,radius*u.deg)
    x,y=wcs.world_to_pixel_values(ring.ra.deg,ring.dec.deg)
    # One pixel inward is a conservative allowance for curved projected edges.
    # Apertures closer to the edge are skipped, never partially integrated.
    if not (np.isfinite(x).all() and np.isfinite(y).all() and
            x.min()>=.5 and x.max()<=nx-1.5 and y.min()>=.5 and y.max()<=ny-1.5):return None
    yy,xx=np.indices(shape);weight=np.zeros(shape)
    for dx in (np.arange(subpixels)+.5)/subpixels-.5:
        for dy in (np.arange(subpixels)+.5)/subpixels-.5:
            lon,lat=wcs.pixel_to_world_values(xx+dx,yy+dy)
            weight+=(separation(lon,lat,ra,dec)<=radius)/(subpixels**2)
    return weight


def evaluate(cube,events,event,settings,catalog=None):
    from engine.r5_identity import catalog_path
    result=candidates(catalog or catalog_path(),event['ra'],event['dec'],settings['radius_deg'])
    with fits.open(cube,memmap=False) as h:
        # EBOUNDS uses keV, as written by gtbin. Enforce the boundary: no partial bin.
        unit=str(h['EBOUNDS'].columns['E_MIN'].unit or 'keV')
        lo=np.asarray(h['EBOUNDS'].data['E_MIN'],float)*u.Unit(unit).to(u.MeV)
        if not np.any(np.isclose(lo,settings['emin_mev'],rtol=2e-5)):
            raise ConfigError('Neighbour energy cut must match a fitted cube bin edge')
        model=np.asarray(h[0].data,dtype=float)[lo>=settings['emin_mev']*(1-2e-5)].sum(axis=0)
        wcs=WCS(h[0].header).celestial
        included=set(h['CATALOG_SOURCES'].data['NAME']) if 'CATALOG_SOURCES' in h else None
    with np.load(events) as ev:
        use=ev['energy']>=settings['emin_mev'];ra=ev['ra'][use];dec=ev['dec'][use]
    warnings=[]
    for source in result['sources']:
        if included is not None and source['name'] not in included:
            source.update(status='skipped',skip_reason='catalog source absent from recipe model (target exclusion or unsupported spectrum)',observed=None,predicted=None,sigma=None,warning=None)
            continue
        weight=aperture(wcs,model.shape,source['ra'],source['dec'],settings['aperture_deg'],settings['subpixels'])
        if weight is None:
            source.update(status='skipped',skip_reason='aperture outside fitted region (including one-pixel edge margin)',observed=None,predicted=None,sigma=None,warning=None)
            continue
        observed=int(np.count_nonzero(separation(ra,dec,source['ra'],source['dec'])<=settings['aperture_deg']))
        predicted=float(np.sum(model*weight));z,p=poisson_sigma(observed,predicted)
        warning=None
        if abs(z)>settings['sigma']:
            direction='above' if z>0 else 'below'
            warning=(f"Counts around catalog source {source['display_name']} ({source['distance_deg']:.2f}° from the target) are {abs(z):.2f} σ {direction} "
                     "the frozen-model prediction in this window; variability of that source is a likely cause, "
                     "and the frozen background model does not follow it.")
            warnings.append(warning)
        source.update(status='ok',observed=observed,predicted=predicted,sigma=z,one_sided_p=p,warning=warning)
    result.update(status='ok',settings=settings,warnings=warnings,
        interpretation='Aperture residual against the total catalog-background model, including diffuse emission and fitted target; not a deblended source-flux measurement.',
        trials='Per-source exact Poisson warning, not corrected for multiple sources/windows.',
        inputs=[file_record(cube),file_record(events)])
    return dict(neighbour_check=result,neighbour_warnings=warnings)


def diagnose(wd,event,window,*,zero_counts=False):
    settings=window['recipe']['settings'].get('neighbour_check')
    if settings is None:return dict(neighbour_check=dict(status='not_applicable_SHORT'),neighbour_warnings=[])
    wd=Path(wd)
    model='model.xml' if zero_counts else 'model_g2.xml'
    if not (wd/model).is_file() or not (wd/'ccube.fits').is_file():
        return dict(neighbour_check=dict(status='unavailable_no_fitted_model'),neighbour_warnings=[])
    from engine.product_likelihood import open_likelihood
    from xml.etree import ElementTree as ET
    like=open_likelihood(wd,model)
    if zero_counts:
        like.normPar(event['source_name']).setValue(0.);like.syncSrcParams(event['source_name'])
    # Separate evaluator: reset only catalog sources to their original values.
    # This also keeps the warning meaningful for LONG's released catalog norms.
    # The fit object, XML and likelihood recipe are untouched.
    catalog_names=[]
    for source in ET.parse(wd/'model.xml').getroot().findall('source'):
        name=source.attrib['name']
        if not name.startswith('4FGL '):continue
        catalog_names.append(name)
        spectrum=like[name].funcs['Spectrum']
        for p in source.findall('spectrum/parameter'):
            par=spectrum.getParam(p.attrib['name']);par.setValue(float(p.attrib['value']))
        like.syncSrcParams(name)
    cube=wd/'neighbour_counts.fits';events=wd/'neighbour_events.npz'
    like.writeModelMap(str(cube));del like
    with fits.open(wd/'ccube.fits',memmap=False) as h:energy=h['EBOUNDS'].copy()
    with fits.open(cube,mode='update') as h:
        if 'EBOUNDS' not in h:h.append(energy)
        h.append(fits.BinTableHDU.from_columns([fits.Column(name='NAME',format='32A',array=catalog_names)],name='CATALOG_SOURCES'))
    with fits.open(wd/'gtmktime.fits',memmap=False) as h:
        ev=h['EVENTS'].data;use=ev['ENERGY']>=settings['emin_mev']
        np.savez_compressed(events,ra=ev['RA'][use],dec=ev['DEC'][use],energy=ev['ENERGY'][use])
    return evaluate(cube,events,event,settings)


def recompute(numbers,window,event):
    """FINAL promotion: re-integrate retained model and photons, without a fit.

    Same science digest guarantees identical delivery/window/recipe/catalog/code.
    These small evaluation inputs survive run cleanup; hashes bind them to the
    immutable record. Changed delivery or identity takes the normal fit path.
    """
    if 'neighbour_check' not in numbers:return {}
    prior=numbers['neighbour_check']
    if prior.get('status')!='ok':return dict(neighbour_check=prior,neighbour_warnings=numbers.get('neighbour_warnings',[]))
    for entry in prior['inputs']:
        if file_record(entry['path'])['sha256']!=entry['sha256']:
            raise ConfigError('Neighbour diagnostic input changed before FINAL')
    return evaluate(prior['inputs'][0]['path'],prior['inputs'][1]['path'],event,window['recipe']['settings']['neighbour_check'])
