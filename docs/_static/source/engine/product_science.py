"""Cached-input product calculations. Public orchestration holds fermitools.lock."""
from pathlib import Path
import json
import math
import os
import re
import shutil
import xml.etree.ElementTree as ET
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
from engine.pipeline_common import ConfigError,write_json
from engine.product_store import file_record,clean
from engine.product_likelihood import open_likelihood,fit_g2


def run_gt(tool,**params):
    from engine.prep import run_gt as execute
    execute(tool,**params)


def workspace(source,out):
    """Reference immutable inputs; copy mutable source maps and XML before loading."""
    source,out=Path(source),Path(out);out.mkdir(parents=True,exist_ok=True)
    for name in ('ft2.fits','gtmktime.fits','selected.fits','diffrsp.fits','ltcube.fits','ccube.fits','bexpmap.fits','expmap.fits','prep_meta.json'):
        src=source/name;dst=out/name
        if src.exists() and not dst.exists(): dst.symlink_to(src.resolve())
    for name in ('model.xml','srcmaps.fits'):
        if (source/name).exists() and not (out/name).exists(): shutil.copyfile(source/name,out/name)
    if (source/'ccube.fits').exists() and not (out/'srcmaps.fits').exists(): regenerate_srcmaps(out)
    return out


def regenerate_srcmaps(wd):
    wd=Path(wd);meta=json.loads((wd/'prep_meta.json').read_text())
    run_gt('gtsrcmaps',scfile=str(wd/'ft2.fits'),expcube=str(wd/'ltcube.fits'),cmap=str(wd/'ccube.fits'),
           srcmdl=str(wd/'model.xml'),bexpmap=str(wd/'bexpmap.fits'),outfile=str(wd/'srcmaps.fits'),
           irfs='P8R3_SOURCE_V3',edisp_bins=meta['edisp_bins'],ptsrc='yes')


def coverage(run):
    with fits.open(Path(run)/'gtmktime.fits') as h:
        hdr=h['EVENTS'].header
        start=float(hdr['TSTART']);stop=float(hdr['TSTOP'])
    with fits.open(Path(run)/'ft2.fits') as h: ft2=float(np.max(h['SC_DATA'].data['STOP']))
    return dict(met_start=start,met_stop=stop,ft1_horizon=stop,ft2_horizon=ft2)


def image_data(wd,event,out,emin=100.,emax=1e5):
    wd,out=Path(wd),Path(out)
    if (wd/'ccube.fits').exists():
        with fits.open(wd/'ccube.fits') as h:
            data=np.sum(h[0].data,axis=0);wcs=WCS(h[0].header).celestial
        if (emin,emax)!=(100.,1e5):
            with fits.open(wd/'gtmktime.fits') as h:
                ev=h['EVENTS'].data
                ev=ev[(ev['ENERGY']>=emin)&(ev['ENERGY']<=emax)]
            x,y=wcs.all_world2pix(ev['RA'],ev['DEC'],0)
            data=np.histogram2d(y,x,bins=(np.arange(data.shape[0]+1)-.5,np.arange(data.shape[1]+1)-.5))[0]
    else:
        with fits.open(wd/'gtmktime.fits') as h:
            ev=h['EVENTS'].data
            ev=ev[(ev['ENERGY']>=emin)&(ev['ENERGY']<=emax)]
        wcs=WCS(naxis=2);wcs.wcs.crpix=[100.5,100.5];wcs.wcs.cdelt=[-.1,.1]
        wcs.wcs.crval=[event['ra'],event['dec']];wcs.wcs.ctype=['RA---STG','DEC--STG']
        x,y=wcs.all_world2pix(ev['RA'],ev['DEC'],0)
        data=np.histogram2d(y,x,bins=(np.arange(201)-.5,np.arange(201)-.5))[0]
    path=out/'counts.fits';fits.writeto(path,data,wcs.to_header(),overwrite=True)
    psf=out/'psf_1gev.fits'
    run_gt('gtpsf',expcube=str(wd/'ltcube.fits'),outfile=str(psf),irfs='P8R3_SOURCE_V3',evtype=3,
           ra=event['ra'],dec=event['dec'],emin=1000.,emax=1000.1,nenergies=2,thetamax=20.,ntheta=1000)
    with fits.open(psf) as h:
        theta=np.radians(h['THETA'].data['Theta']);p=np.asarray(h['PSF'].data['PSF'][0])
    density=p*np.sin(theta)*2*np.pi
    c=np.r_[0.,np.cumsum((density[1:]+density[:-1])/2*np.diff(theta))]
    r68=float(np.degrees(np.interp(.68*c[-1],c,theta)))
    catalog=[]
    for src in ET.parse(wd/'model.xml').getroot():
        if not src.get('name','').startswith('4FGL'):continue
        pars={p.get('name'):float(p.get('value')) for p in src.findall('spatialModel/parameter')}
        if 'RA' in pars and 'DEC' in pars: catalog.append(dict(name=src.get('name'),ra=pars['RA'],dec=pars['DEC']))
    return dict(counts=int(data.sum()),psf68_1gev_deg=r68,catalog_sources=catalog),[file_record(path),file_record(psf)]


def flagged(ts):
    from scipy.ndimage import maximum_filter
    return (np.asarray(ts)<=.01)&(maximum_filter(ts,size=3,mode='constant',cval=0)>=.3)


def position(wd,event,out,emin=100.,emax=1e5):
    from engine.rubinlat_search import _fit_r90,refine_position
    wd,out=Path(wd),Path(out)
    tree=ET.parse(wd/'model.xml');root=tree.getroot()
    for src in list(root):
        if src.get('name')==event['source_name']:root.remove(src)
    null=out/'model_null.xml';tree.write(null,encoding='unicode')
    path=out/'tsmap_raw.fits'
    common=dict(expcube=str(wd/'ltcube.fits'),srcmdl=str(null),outfile=str(path),irfs='P8R3_SOURCE_V3',
                optimizer='MINUIT',ftol=1e-3,nxpix=51,nypix=51,binsz=.1,coordsys='CEL',
                xref=event['ra'],yref=event['dec'],proj='STG')
    if (wd/'ccube.fits').exists():
        meta=json.loads((wd/'prep_meta.json').read_text())
        common.update(statistic='BINNED',cmap=str(wd/'ccube.fits'),bexpmap=str(wd/'bexpmap.fits'),edisp_bins=meta['edisp_bins'])
        run_gt('gttsmap',**common)
    else:
        # Reuse existing map driver in this unique workspace; no cached-map reuse.
        shutil.copyfile(null,wd/'model_nogrb.xml')
        refine_position(wd,event['ra'],event['dec'],half_deg=2.55,binsz=.1)
        shutil.copyfile(wd/'tsmap_nogrb.fits',path)
    with fits.open(path) as h: ts=h[0].data.astype(float);header=h[0].header
    wcs=WCS(header);mask=flagged(ts);initial=mask.copy();repaired=np.zeros_like(mask)
    diagnostics=[]
    def direct(x,y):
        ra,dec=map(float,wcs.all_pix2world(x,y,0))
        test=ET.fromstring(ET.tostring(root))
        from engine.prep import _target_block
        testname=f'PRODUCT_TEST_{x}_{y}'
        src=ET.fromstring(_target_block(testname,ra,dec,free_index=True))
        # Match the gttsmap estimator; never extend the corrected -3.5 floor.
        for p in src.findall('spectrum/parameter'):
            if p.get('name')=='Index':p.set('min','-3.5');p.set('max','-1.0')
            if p.get('name')=='Prefactor':p.set('min','0')
        test.append(src);trial=out/'model_pixel.xml';ET.ElementTree(test).write(trial,encoding='unicode')
        # Binned source-map generation is owned by this working directory only.
        like=open_likelihood(wd,model=str(trial),emin=emin,emax=emax)
        best=0.;runs=[]
        for index in (-2.,-3.,-3.5):
            for norm in (.5,5.):
                s=like.model[testname].funcs['Spectrum'];s.getParam('Index').setValue(index)
                s.getParam('Prefactor').setValue(norm);like.syncSrcParams(testname)
                try:
                    from engine.product_likelihood import fit_quality
                    rc,q=fit_quality(like,testname);value=float(like.Ts(testname,reoptimize=True))
                    runs.append(dict(index=index,norm=norm,status=rc,TS=value))
                    if rc==0:best=max(best,value)
                except RuntimeError as exc:runs.append(dict(error=str(exc)))
        diagnostics.append(dict(x=int(x),y=int(y),starts=runs,best=best))
        return best
    # Preserve the mask even if repair cannot establish a converged solution.
    for iteration in range(ts.size):
        new=flagged(ts)&~repaired
        if not new.any():break
        for y,x in np.argwhere(new):
            ts[y,x]=direct(x,y);repaired[y,x]=True
    seed_direct=direct(25,25)
    clean=out/'tsmap.fits';fits.writeto(clean,ts,header,overwrite=True)
    masks=out/'dropout_mask.fits'
    fits.HDUList([fits.PrimaryHDU(initial.astype('u1'),header),fits.ImageHDU(flagged(ts).astype('u1'),name='REMAINING'),
                  fits.ImageHDU(repaired.astype('u1'),name='REFITTED')]).writeto(masks,overwrite=True)
    diag=_fit_r90(clean)
    result=dict(peak_TS=diag['ts_max'],localized=diag['ts_max']>=25,
                seed_map_TS=float(ts[25,25]),seed_direct_TS=seed_direct,seed_delta=float(ts[25,25])-seed_direct,
                dropout_pixels=int(initial.sum()),refitted_pixels=int(repaired.sum()),remaining_dropouts=int(flagged(ts).sum()),
                estimator='free index, Gamma in [1,3.5]; descriptive 2-dof TS',
                radius_method='maximum angular extent of Delta-TS contours; not gtfindsrc',
                gtfindsrc_status='not available for binned likelihood; contour extents only')
    result['seed_validation']='consistent to 1e-3 TS' if abs(result['seed_delta'])<=1e-3 else 'MISMATCH: map and multistart seed differ'
    if result['localized']:
        result.update(best_ra=diag['best_ra'],best_dec=diag['best_dec'],
                      R68_contour_deg=diag['r68_stat_deg'],R90_contour_deg=diag['r90_stat_deg'],edge=diag['r90_at_map_edge'])
    else:result['localization']='no localization'
    if result['localized'] and not (wd/'ccube.fits').exists():
        # Same unbinned statistic, no conversion of a binned fit into gtfindsrc.
        locmodel=ET.parse(wd/'model.xml')
        target=next(n for n in locmodel.getroot() if n.get('name')==event['source_name'])
        for param in target.findall('spectrum/parameter'):
            if param.get('name')=='Index':
                param.set('min','-3.5');param.set('max','-1.0');param.set('free','1')
                param.set('value',str(max(-3.5,min(-1.,float(param.get('value'))))))
            if param.get('name')=='Prefactor':param.set('min','0');param.set('free','1')
        for param in target.findall('spatialModel/parameter'):
            if param.get('name')=='RA':param.set('value',str(diag['best_ra']))
            if param.get('name')=='DEC':param.set('value',str(diag['best_dec']))
        locxml=out/'localization_model.xml';locmodel.write(locxml,encoding='unicode')
        findout=out/'gtfindsrc.txt'
        run_gt('gtfindsrc',evfile=str(wd/'diffrsp.fits'),scfile=str(wd/'ft2.fits'),
               expmap=str(wd/'expmap.fits'),expcube=str(wd/'ltcube.fits'),srcmdl=str(locxml),
               irfs='P8R3_SOURCE_V3',target=event['source_name'],ra=diag['best_ra'],dec=diag['best_dec'],
               coordsys='CEL',optimizer='MINUIT',ftol=1e-10,reopt='yes',atol=1e-3,
               toltype='ABS',posacc=.01,outfile=str(findout))
        ra,dec,r68=parse_gtfindsrc(findout.read_text())
        result.update(best_ra=ra,best_dec=dec,R68_deg=r68,
                      R90_deg=r68*math.sqrt(math.log(.1)/math.log(.32)),
                      gtfindsrc_status='built',radius_method='gtfindsrc R68; circular Gaussian conversion to R90')
    dpath=out/'dropout_refits.json';write_json(dpath,diagnostics)
    artifacts=[path,clean,masks,null,dpath]
    artifacts += [p for p in (out/'localization_model.xml',out/'gtfindsrc.txt') if p.exists()]
    return result,[file_record(p) for p in artifacts]


def time_edges(start,stop,t0,choice,channel,classification=''):
    span=stop-start
    if not math.isfinite(span) or span<=0:raise ValueError('Invalid time interval')
    default=False
    if not choice:
        default=True
        choice='log:8' if channel=='grb' else ('fixed:86400' if 'nova' in classification.lower() or is_ccsn(classification) else 'fixed:1296000')
    if choice.isdigit():choice='n:'+choice
    parts=choice.split(':');kind=parts[0];arg=parts[1] if len(parts)>1 else '8'
    if kind=='fixed':
        width=float(arg)
        if width<=0 or span/width>10000:raise ValueError('Invalid fixed bin width')
        edges=np.r_[np.arange(start,stop,width),stop]
    elif kind=='n':
        n=int(arg)
        if not 1<=n<=10000:raise ValueError('Invalid bin count')
        edges=np.linspace(start,stop,n+1)
    elif kind=='log':
        n=int(arg)
        if not 1<=n<=10000:raise ValueError('Invalid bin count')
        # log in elapsed time from the coverage start, explicitly including zero.
        edges=start+np.r_[0.,np.geomspace(max(span*1e-4,.001),span,n)]
    else:raise ValueError('lc-bins: use fixed:SECONDS, log:N, n:N, or integer N')
    return edges,dict(specification=choice,default=default,anchor_met=start,
                      companion_fixed_seconds=[259200.,604800.] if default and channel!='grb' and is_ccsn(classification) else [],
                      default_note='SLSN 15 d; unclassified SN fallback 15 d; nova daily; CCSN 1, 3 and 7 d; GRB log with probability-count merging')


def is_ccsn(classification):
    label=re.sub(r'[^a-z0-9]','',classification.lower())
    return label in ('ccsn','snii','sniip','sniil','sniin','sniib','snib','snic','snicbl','snibc')


def slsn_neighbor_policy(like,target,emin,emax):
    """P15 product-only census; parent profiles and shape freedoms are preserved."""
    from LikelihoodState import LikelihoodState
    from engine.product_likelihood import fit_quality
    fit_g2(like,target,emin=emin,emax=emax,free_index=False,limits=False)
    baseline=LikelihoodState(like);census=[]
    for name in like.sourceNames():
        if not name.startswith('4FGL'):continue
        baseline.restore();norm=like.normPar(name);was_free=bool(norm.isFree())
        norm.setFree(True);like.syncSrcParams(name)
        rc,qc=fit_quality(like,target)
        ts=float(like.Ts(name,reoptimize=True))
        if rc!=0 or not math.isfinite(ts):
            baseline.restore()
            raise RuntimeError('SLSN neighbor census failed for '+name)
        census.append(dict(source=name,TS_raw=ts,TS=max(0.,ts),fit_status=rc,fit_qc=qc,
                           was_free=was_free,free_normalization=was_free or ts>16))
    baseline.restore()
    for row in census:
        if row['free_normalization']:
            like.normPar(row['source']).setFree(True);like.syncSrcParams(row['source'])
    return census


def prepare_time_bin(source,event,out,start,stop,emin=100.,emax=1e5):
    """Use cached GTI events, preserving the original model/nuisance and selection."""
    source,out=Path(source),Path(out);out.mkdir(parents=True,exist_ok=True)
    meta=json.loads((source/'prep_meta.json').read_text());binned=(source/'ccube.fits').exists()
    if (emin,emax)!=(100.,1e5):
        meta['enumbins']=max(1,int(round(8*np.log10(emax/emin))))
        meta['emin_mev']=emin;meta['emax_mev']=emax
    (out/'ft2.fits').symlink_to((source/'ft2.fits').resolve())
    shutil.copyfile(source/'model.xml',out/'model.xml')
    write_json(out/'prep_meta.json',meta)
    run_gt('gtselect',infile=str(source/'gtmktime.fits'),outfile=str(out/'gtmktime.fits'),ra=event['ra'],dec=event['dec'],
           rad=meta.get('roi',15.),tmin=start,tmax=stop,emin=emin,emax=emax,zmax=meta['zmax'],evclass=128,evtype=3)
    run_gt('gtltcube',evfile=str(out/'gtmktime.fits'),scfile=str(out/'ft2.fits'),outfile=str(out/'ltcube.fits'),
           dcostheta=.025,binsz=1.,zmax=meta['zmax'])
    if binned:
        geometry=dict(nxpix=meta['npix'],nypix=meta['npix'],binsz=meta['binsz'],coordsys='CEL',
                      xref=event['ra'],yref=event['dec'],axisrot=0.,proj='STG',ebinalg='LOG',emin=emin,emax=emax,enumbins=meta['enumbins'])
        run_gt('gtbin',algorithm='CCUBE',evfile=str(out/'gtmktime.fits'),scfile=str(out/'ft2.fits'),outfile=str(out/'ccube.fits'),**geometry)
        geometry.update(nxpix=700,nypix=700)
        run_gt('gtexpcube2',infile=str(out/'ltcube.fits'),cmap='none',outfile=str(out/'bexpmap.fits'),
               irfs='P8R3_SOURCE_V3',evtype=3,edisp_bins=meta['edisp_bins'],**geometry)
        regenerate_srcmaps(out)
    else:
        shutil.copyfile(out/'gtmktime.fits',out/'diffrsp.fits')
        run_gt('gtdiffrsp',evfile=str(out/'diffrsp.fits'),scfile=str(out/'ft2.fits'),srcmdl=str(out/'model.xml'),irfs='P8R3_SOURCE_V3')
        run_gt('gtexpmap',evfile=str(out/'diffrsp.fits'),scfile=str(out/'ft2.fits'),expcube=str(out/'ltcube.fits'),
               outfile=str(out/'expmap.fits'),irfs='P8R3_SOURCE_V3',srcrad=meta['roi']+10,nlong=120,nlat=120,nenergies=20)
    return out


def lightcurve(source,event,out,choice,emin,emax,prepared=None):
    c=coverage(source);edges,info=time_edges(c['met_start'],c['met_stop'],event['t0_met'],choice,event['channel'],event.get('class',''))
    rows=[];files=[]
    if event['channel']=='grb' and info['default']:
        source=Path(source)
        prob=Path(out)/'srcprob.fits'
        run_gt('gtsrcprob',evfile=str(source/'diffrsp.fits'),scfile=str(source/'ft2.fits'),
               srcmdl=str(source/'model.xml'),outfile=str(prob),irfs='P8R3_SOURCE_V3')
        with fits.open(prob) as h:
            d=h['EVENTS'].data;t=np.asarray(d['TIME'][d[event['source_name']]>.9])
        t=t[(t>=edges[0])&(t<edges[-1])]
        if len(t)<3:
            return dict(status='pending',rows=[],edges_met=[],binning=info,n_prob_gt09=int(len(t)),
                        reason='P15 default requires at least 3 photons with source probability > 0.9; no eligible bin'),[file_record(prob)]
        merged=[edges[0]];left=edges[0]
        for right in edges[1:]:
            if ((t>=left)&(t<right)).sum()>=3:merged.append(right);left=right
        if merged[-1]!=edges[-1]:
            if len(merged)>1:merged[-1]=edges[-1]
            else:merged.append(edges[-1])
        edges=np.asarray(merged);files.append(file_record(prob))
    series=[(info['specification'],edges)]
    for width in info['companion_fixed_seconds']:
        label='fixed:'+str(int(width))
        extra,_=time_edges(c['met_start'],c['met_stop'],event['t0_met'],label,event['channel'])
        series.append((label,extra))
    slsn='slsn' in event.get('class','').lower()
    for label,bounds in series:
        for a,b in zip(bounds[:-1],bounds[1:]):
            i=len(rows)
            dest=Path(out)/f'bin_{i:03d}'
            if prepared is None:
                wd=prepare_time_bin(source,event,dest,float(a),float(b))
            else:
                wd=Path(prepared)/f'bin_{i:03d}';actual=coverage(wd)
                if not (math.isclose(actual['met_start'],a,rel_tol=0,abs_tol=1e-3)
                        and math.isclose(actual['met_stop'],b,rel_tol=0,abs_tol=1e-3)):
                    raise ConfigError('Cached LC preparation does not match requested time edges')
                dest.mkdir(parents=True,exist_ok=False)
            like=open_likelihood(wd,emin=emin,emax=emax)
            census=slsn_neighbor_policy(like,event['source_name'],emin,emax) if slsn else None
            r=fit_g2(like,event['source_name'],emin=emin,emax=emax,out=dest,free_index=False)
            r.update(met_start=float(a),met_stop=float(b),bin=i,cadence=label,
                     nuisance_policy='P15 SLSN TS>16 normalization census' if slsn else 'parent model freedoms',
                     neighbor_census=census);rows.append(r)
            p=dest/'fit.json';write_json(p,clean(r));files.append(file_record(p,f'bin {i} fit'))
            if (dest/'model_g2.xml').exists():files.append(file_record(dest/'model_g2.xml',f'bin {i} fitted model'))
    return dict(rows=rows,edges_met=edges.tolist(),series_edges_met={label:b.tolist() for label,b in series},binning=info),files


def spectrum(wd,event,out,summary,emin,emax):
    edges=np.geomspace(emin,emax,int(round(2*np.log10(emax/emin)))+1)
    rows=[];files=[];out=Path(out)
    for i,(a,b) in enumerate(zip(edges[:-1],edges[1:])):
        band=out/f'band_{i:03d}';band.mkdir(parents=True,exist_ok=False)
        like=open_likelihood(wd,emin=float(a),emax=float(b))
        try:
            r=fit_g2(like,event['source_name'],emin=float(a),emax=float(b),free_index=False,out=band)
            r['status']='built'
        except RuntimeError as exc:
            from engine.pipeline_common import redact
            message=redact(str(exc))
            r=dict(status='failed',error=message,TS_raw=None,TS_g2=None,photon_flux=None,
                   photon_flux_err=None,energy_flux=None,energy_flux_err=None,ul95_profile=None,
                   ul95_bayesian=None,emin_mev=float(a),emax_mev=float(b),fit_status=-1,
                   fit_qc={'status':'FAIL','reason':message},fit_qc_status='FAIL',display='QC_FAIL',
                   profile_status='FIT_FAILED',bayesian_status='NOT_RUN')
            import traceback
            diagnostic=band/'error.txt';diagnostic.write_text(redact(traceback.format_exc()))
            files.append(file_record(diagnostic,f'band {i} failure'))
        energy=math.sqrt(a*b)
        # At fixed Gamma=2, E^2 dN/dE is constant across the bin.
        factor=1.602176634e-6/(1/a-1/b)
        r.update(bin=i,energy_mev=energy,e2dnde=None if r['photon_flux'] is None else r['photon_flux']*factor,
                 e2dnde_err=None if r['photon_flux_err'] is None else r['photon_flux_err']*factor,
                 e2dnde_ul95=None if r['ul95_profile'] is None else r['ul95_profile']*factor)
        rows.append(r)
        p=band/'fit.json';write_json(p,clean(r));files.append(file_record(p,f'bin {i} fit'))
        if (band/'model_g2.xml').exists():files.append(file_record(band/'model_g2.xml',f'band {i} fitted model'))
        write_json(out/'partial_spectrum.json',clean(dict(rows=rows,edges_mev=edges.tolist())))
        print(json.dumps(dict(stage='SPECTRUM',event=event['name'],band=i+1,total=len(edges)-1,status=r['status'])),flush=True)
    failed=sum(r['status']=='failed' for r in rows)
    return dict(status='failed' if failed else 'built',failed_bands=failed,rows=rows,edges_mev=edges.tolist(),
                gamma=summary.get('gamma'),gamma_err=summary.get('gamma_err'),
                gamma_fixed=summary.get('gamma_fixed'),TS_free=summary.get('TS_free')),files


def flash(source,event,cap=100.):
    if event['channel']!='grb':return dict(status='not_applicable',reason='R2: no SN triplet search in phase 2'),[]
    if not math.isfinite(cap) or cap<=0:raise ValueError('Triplet cap must be positive')
    source=Path(source)
    with fits.open(source/'gtmktime.fits') as h:
        d=h['EVENTS'].data;c=SkyCoord(d['RA']*u.deg,d['DEC']*u.deg)
        sep=c.separation(SkyCoord(event['ra']*u.deg,event['dec']*u.deg)).deg
        mask=(sep<=1.)&(d['ENERGY']>=100)&(d['ENERGY']<=1e5)
        rows=sorted(zip(d['TIME'][mask].tolist(),d['ENERGY'][mask].tolist(),sep[mask].tolist()))
    times=np.asarray([r[0] for r in rows]);dt=times[2:]-times[:-2]
    best=float(dt.min()) if len(dt) else None
    return dict(photons=rows,n_photons=len(rows),delta_t3_s=best,cap_s=cap,
                hit=best is not None and best<=cap,coverage=coverage(source),
                calibrated=False,method='observed GTI photon separation; no null significance or dead-time correction claimed'),[]


def parse_gtfindsrc(text):
    """Parser ported from the vendored validated localizer, lines 171-176."""
    m=re.search(r'final values:\s*([\d.eE+\-]+)\s+([\d.eE+\-]+)',text)
    rows=re.findall(r'^\s*[\d.eE+\-]+\s+[\d.eE+\-]+\s+[\d.eE+\-]+\s+([\d.eE+\-]+)\s*$',text,re.M)
    if m is None or not rows:raise ValueError('No gtfindsrc localization')
    ra,dec,r= float(m.group(1)),float(m.group(2)),float(rows[-1])
    if not all(map(math.isfinite,(ra,dec,r))) or not (0<=ra<360 and -90<=dec<=90 and 0<r<=5):
        raise ValueError('Invalid gtfindsrc localization')
    return ra,dec,r


if __name__=='__main__':
    import argparse
    from engine.pipeline_common import file_lock
    from engine.pipeline_config import data_root
    parser=argparse.ArgumentParser(description='Locked regeneration of owned source maps')
    parser.add_argument('command',choices=['regenerate-srcmaps'])
    parser.add_argument('run_dir',type=Path)
    parser.add_argument('--data-root',type=Path,default=data_root())
    args=parser.parse_args()
    root=args.data_root.resolve();run=args.run_dir.resolve()
    if not any(run.is_relative_to(root/k) for k in ('runs','product_work')):
        parser.error('Refusing regeneration outside owned runs/product_work')
    from engine.pipeline_stages import ENGINE
    from engine.rubinlat_search import fermi_env
    with file_lock(root/'state/fermitools.lock'):
        fermi_env(pfiles_dir=run/'pfiles')
        regenerate_srcmaps(run)
