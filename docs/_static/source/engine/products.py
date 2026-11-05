"""Local products service; all Fermitools work uses the supervisor's file lock."""
from pathlib import Path
from contextlib import nullcontext
from dataclasses import asdict
import csv
import hashlib
import json
import math
import os
import sqlite3
import sys
import time
import uuid
from engine import pipeline_config as config
from engine.pipeline_common import ConfigError,file_lock,write_json,utcnow,redact
from engine.product_store import (PRODUCTS,slug,file_record,code_stamp,environment,publish,
                                 current_products,maturity,retention,clean)
from engine.product_render import figure,build_report,build_site,ALIASES

METHODS=dict(SUMMARY='Independent normalization-only Gamma=2 fit (1 dof), with reoptimized null. Free-index TS is separate characterization. Profile UL95 uses Delta log L=1.355; Bayesian calc_int is secondary, both at Gamma=2.',
 IMAGE='Counts from the cached GTI selection/counts cube. Target and modeled 4FGL positions are overlaid. PSF68 at 1 GeV comes from gtpsf integrated over this run livetime.',
 POSITION='Target removed from the null model; 51 by 51 gttsmap pixels at 0.1 degree. Free-index map is descriptive. Near-zero neighbor dropouts are tested with multiple starts at the same Gamma bounds.',
 LIGHTCURVE='New exposure and likelihood preparation in each time bin from cached GTI events. Gamma fixed at 2. Classified SLSN bins additionally free 4FGL normalizations with TS > 16. UL95 when TS_g2 < 4.',
 SPECTRUM='Two bins per decade; a Gamma=2 likelihood fit and both UL95 estimators per band. E-squared dN/dE is obtained analytically from the fitted integral power-law flux. Broadband Gamma is free only for TS_g2 >= 9.',
 FLASH='GRB channel only: observed photon triplets within 1 degree and 0.1-100 GeV. Prompt-scale cap defaults to 100 seconds (D42 open). No calibrated significance is assigned.',
 COINCIDENCES='Orcus GCN dateobs must lie inside the photometric non-detection/detection bracket. Source membership is queried in each 90 percent localization, with both mandatory source-save dates. GET only.',
 DATA='Links to original selected events, spacecraft file and input/fitted XML. SHA256 and byte count identify every linked file; no data copies are published.')


def event_from_target(target,plan,source_name=None):
    t=asdict(target) if not isinstance(target,dict) else target
    meta=t.get('meta') or {}
    return dict(name=meta.get('tns_name') or t['name'],orcus_id=t.get('orcus_id'),source_name=source_name or t['name'],
                ra=t['ra'],dec=t['dec'],t0_met=plan['t0_met'],channel=t['channel'],
                **{'class':t.get('classification','')},t_last_nondet_mjd=t.get('t_last_nondet_mjd'),
                first_det_mjd=meta.get('first_det_mjd',t.get('t0_mjd')),window=plan.get('window_label',t['channel']),
                t0_precision_s=meta.get('t0_precision_s'),t0_imprecise=meta.get('t0_imprecise',False))


def ledger_items(data):
    # Read-only: product builds never initialize, claim, migrate or mutate queue rows.
    path=Path(data)/'state/ledger.sqlite3'
    if not path.exists():return []
    db=sqlite3.connect('file:'+str(path.resolve())+'?mode=ro',uri=True);db.row_factory=sqlite3.Row
    try:
        rows=[dict(r) for r in db.execute('SELECT * FROM items ORDER BY id')]
        for r in rows:
            for k in ('payload','plan','result'):
                if r.get(k):r[k]=json.loads(r[k])
        return rows
    finally:db.close()


def resolve_event(data,identifier,r5_label=None):
    if r5_label is not None:
        from engine.r5_products import resolve
        return resolve(data,identifier,r5_label)
    matches=[r for r in ledger_items(data) if r['window_label']==r['channel'] and (str(r['id'])==str(identifier) or r['orcus_id']==str(identifier))]
    if not matches:
        saved=Path(data)/'products'/slug(identifier)/'event.json'
        if saved.exists():
            s=json.loads(saved.read_text());return s['event'],Path(s['run_dir'])
        raise ConfigError('No cached event for '+str(identifier))
    item=matches[-1]
    if not item.get('plan'):raise ConfigError('Event has no prepared plan')
    p,t=item['plan'],item['payload'];e=event_from_target(t,p)
    oid_hash=hashlib.sha256(item['orcus_id'].encode()).hexdigest()[:16]
    prefix=f'{oid_hash}_{item["channel"]}_{int(p["met_start"])}_{int(p["met_stop"])}'
    candidates=sorted((Path(data)/'runs'/prefix).glob('*/prep_meta.json'),key=lambda f:f.stat().st_mtime)
    if not candidates:raise ConfigError('No cached prepared run for '+str(identifier))
    return e,candidates[-1].parent


def parse_products(value):
    if value in (None,'auto'):return ['SUMMARY','IMAGE','COINCIDENCES','DATA']
    if value=='all':return list(PRODUCTS)
    aliases={v:k for k,v in ALIASES.items()};result=[]
    for p in value.split(','):
        key=aliases.get(p.strip().lower(),p.strip().upper())
        if key not in PRODUCTS:raise ValueError('Unknown product: '+p)
        if key not in result:result.append(key)
    return result


def summary_for_window(record,window):
    """Bind spectral metadata to the window whose events are being fitted."""
    wanted=window or 'cached'
    rows=[r for r in record.get('numbers',{}).get('rows',[]) if (r.get('window') or 'cached')==wanted]
    if len(rows)!=1:raise ConfigError('Missing or ambiguous broadband summary for window '+str(wanted))
    return rows[0]


def csv_rows(out,rows):
    path=Path(out)/'measurements.csv'
    keys=list(dict.fromkeys(k for r in rows for k,v in r.items() if not isinstance(v,(dict,list))))
    with path.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=keys);writer.writeheader()
        writer.writerows({k:r.get(k) for k in keys} for r in rows)
    return file_record(path)


def build_event(data,event,source,*,products=None,lc_bins=None,emin=100.,emax=1e5,
                automatic=False,client=None,live_coincidences=False,lock_held=False,retain=None,flash_cap=100.,
                prepared_lc=None):
    from engine import product_science as science
    from engine.rubinlat_search import fermi_env,product_likelihood_g2
    data,source=Path(data).resolve(),Path(source).resolve()
    if prepared_lc is not None:
        prepared_lc=Path(prepared_lc).resolve()
        if not prepared_lc.is_relative_to(data/'product_work'/slug(event['name'])):
            raise ConfigError('LC preparation reuse must be inside this event owned product workspace')
    if not (0<emin<emax<=1e5) or emin<100:raise ValueError('Cached band must be within 100 to 100000 MeV')
    if not (source/'model.xml').is_file():raise ConfigError('Missing cached model.xml: '+str(source))
    requested=parse_products(products)
    if 'SPECTRUM' in requested and 'SUMMARY' not in requested:requested.insert(0,'SUMMARY')
    base=data/'products'/slug(event['name']);base.mkdir(parents=True,exist_ok=True)
    write_json(base/'event.json',dict(event=event,run_dir=str(source)))
    stamp=code_stamp(config.REPO);env=environment(source,config.REPO)
    inputs=[file_record(source/n,n) for n in ('gtmktime.fits','ft2.fits','model.xml','prep_meta.json','srcmaps.fits','ccube.fits','ltcube.fits','bexpmap.fits','expmap.fits','diffrsp.fits') if (source/n).exists()]
    c=science.coverage(source);finality=maturity(c,c['met_stop'])
    costs=[];records=current_products(data,event['name'])
    with nullcontext() if lock_held else file_lock(data/'state/fermitools.lock'):
        for p in requested:
            start=time.monotonic();started=utcnow()
            out=data/'product_work'/slug(event['name'])/(p.lower()+'_'+uuid.uuid4().hex[:12]);out.mkdir(parents=True,exist_ok=False)
            files=[];extra_inputs=[];status='built';limitations=[]
            params=dict(coverage=c,emin_mev=emin,emax_mev=emax,window=event.get('window'),lc_bins=lc_bins,flash_cap_s=flash_cap)
            try:
                if p in ('SUMMARY','IMAGE','POSITION','LIGHTCURVE','SPECTRUM'):
                    fermi_env(pfiles_dir=out/'pfiles')
                if p=='SUMMARY':
                    wd=science.workspace(source,out/'run')
                    r=product_likelihood_g2(wd,event['source_name'],emin=emin,emax=emax,out=out)
                    r['window']=event.get('window','cached')
                    r.update(met_start=c['met_start'],met_stop=c['met_stop'])
                    previous=records.get('SUMMARY',{}).get('numbers',{}).get('rows',[])
                    rows=[x for x in previous if x.get('window')!=r['window']] + [r]
                    numbers=dict(rows=sorted(rows,key=lambda x:x['window']))
                    files += [file_record(f) for f in sorted(out.glob('model_*.xml'))]
                elif p=='IMAGE':numbers,files=science.image_data(source,event,out,emin,emax)
                elif p=='POSITION':
                    wd=(science.workspace(source,out/'run') if (emin,emax)==(100.,1e5) else
                        science.prepare_time_bin(source,event,out/'run',c['met_start'],c['met_stop'],emin,emax))
                    numbers,files=science.position(wd,event,out,emin,emax)
                    limitations.append('Map-contour extents are not gtfindsrc uncertainties. No systematic radius is inferred.')
                    if abs(numbers['seed_delta'])>1e-3:
                        limitations.append('Seed map/direct TS differ by '+str(numbers['seed_delta'])+'. Localization is diagnostic and has not passed the seed consistency check.')
                elif p=='LIGHTCURVE':
                    if prepared_lc is not None:
                        params['reused_preparation']=str(prepared_lc)
                        for bin_dir in sorted(prepared_lc.glob('bin_*')):
                            for name in ('gtmktime.fits','ft2.fits','model.xml','prep_meta.json','srcmaps.fits','ccube.fits','ltcube.fits','bexpmap.fits','expmap.fits','diffrsp.fits'):
                                if (bin_dir/name).exists():extra_inputs.append(file_record(bin_dir/name,bin_dir.name+' '+name))
                    numbers,files=science.lightcurve(source,event,out,lc_bins,emin,emax,prepared=prepared_lc)
                    status=numbers.get('status','built')
                    if not event.get('class'):
                        limitations.append('No class supplied: unclassified SN uses the disclosed 15-day default and parent nuisance freedoms. P15 SLSN/CCSN rules require an explicit class.')
                elif p=='SPECTRUM':
                    wd=science.workspace(source,out/'run');summary=summary_for_window(records.get('SUMMARY',{}),event.get('window'))
                    sr=records['SUMMARY']['revision']
                    extra_inputs.append(file_record(base/'SUMMARY/revisions'/f'r{sr}'/'SUMMARY.json','broadband summary'))
                    numbers,files=science.spectrum(wd,event,out,summary,emin,emax)
                    status=numbers.get('status','built')
                elif p=='FLASH':
                    if event.get('t0_imprecise') or event.get('t0_precision_s') is None:
                        limitations.append('T0 is imprecise: dateobs fallback or unresolved legacy precision; FLASH timing must be interpreted accordingly.')
                    numbers,files=science.flash(source,event,flash_cap);status=numbers.get('status','built')
                elif p=='COINCIDENCES':
                    if event.get('t_last_nondet_mjd') is None or event.get('first_det_mjd') is None or not event.get('orcus_id'):
                        numbers=dict(status='no_bracket',matches=None,reason='Orcus identity or measured optical bracket unavailable');status='pending'
                    elif client is None and not live_coincidences:
                        numbers=dict(status='not_queried',matches=None,reason='Offline build; live Orcus membership query pending');status='pending'
                    else:
                        from engine.coincidences import query_coincidences
                        if client is None:
                            from engine.orcus import OrcusClient
                            client=OrcusClient(data=data)
                        numbers,extra_inputs=query_coincidences(client,event['orcus_id'],event['t_last_nondet_mjd'],event['first_det_mjd'],out/'responses')
                        files=extra_inputs
                        if numbers['status']!='complete':status='pending'
                else:
                    files=[dict(file_record(source/n,n),copy=False) for n in ('selected.fits','gtmktime.fits','ft2.fits','model.xml','model_fitted.xml') if (source/n).exists()]
                    for f in records.get('SUMMARY',{}).get('files',[]):
                        if Path(f['path']).suffix=='.xml':files.append(dict(f,copy=False))
                    numbers=dict(files=files)
                numbers=clean(numbers)
                rows=numbers.get('rows')
                if rows:files.append(csv_rows(out,rows))
            except (ConfigError,FileNotFoundError):raise
            except Exception as exc:
                status='failed';numbers=dict(error=redact(type(exc).__name__+': '+str(exc)))
                import traceback
                (out/'error.txt').write_text(redact(traceback.format_exc()))
            files += figure(p,numbers,event,files,out)
            value_path=out/'values.json';write_json(value_path,numbers);files.append(file_record(value_path,'data JSON'))
            r=publish(data,event,p,numbers=numbers,method=METHODS[p],parameters=params,inputs=inputs+extra_inputs,
                      files=files,stamp=stamp,env=env,status=status,finality=finality,limitations=limitations,started=started)
            records[p]=r
            cost=dict(event=event['name'],product=p,wall_seconds=time.monotonic()-start,status=status,work_dir=str(out))
            costs.append(cost);write_json(base/'last_costs.json',costs)
            print(json.dumps(cost),flush=True)
        if automatic:
            r=max(records.get('SUMMARY',{}).get('numbers',{}).get('rows',[]),key=lambda x:x.get('TS_g2',0),default={})
            trip=records.get('FLASH',{}).get('numbers',{}).get('hit',False)
            if event['channel']=='grb' and 'FLASH' not in records:
                trip=science.flash(source,event,flash_cap)[0].get('hit',False)
            coinc=bool(records.get('COINCIDENCES',{}).get('numbers',{}).get('matches'))
            if r.get('TS_g2',0)>=9 or trip or coinc:
                extra=[p for p in ('POSITION','LIGHTCURVE','SPECTRUM') if p not in requested]
                if extra:
                    more=build_event(data,event,source,products=','.join(extra),lc_bins=lc_bins,emin=emin,emax=emax,
                                     lock_held=True,retain=False);costs+=more['costs'];records=current_products(data,event['name'])
        start=time.monotonic();report=build_report(data,event,records);site=build_site(data)
        costs.append(dict(event=event['name'],product='REPORT_SITE_PAYLOADS',wall_seconds=time.monotonic()-start,status='built'))
        if retain is None:retain=os.environ.get('RUBINLAT_RETAIN_SRCMAPS','0')!='1'
        retention_result=retention(data,source,list(records.values()),enabled=retain)
        if retain:
            for cached in (data/'product_work'/slug(event['name'])).rglob('srcmaps.fits'):
                retention(data,cached.parent,list(records.values()),enabled=True)
    write_json(base/'last_costs.json',costs)
    return dict(event=event['name'],report=str(base/'REPORT'/report['pdf_filename']),site=site,costs=costs,retention=retention_result)


def on_demand_event(args,data):
    from astropy.time import Time
    from engine.fetch import mjd_to_met
    from engine.product_science import coverage
    if not (0<=args.ra<360 and -90<=args.dec<=90):raise ValueError('Invalid coordinates')
    from engine.r5_time import user_time
    t0,precision=user_time(args.t0)
    source=Path(args.run_dir).resolve() if args.run_dir else None
    if source is None:
        # Only registered cached runs, no network/download fallback.
        for item in ledger_items(data):
            t=item['payload']
            if abs(t.get('ra',-999)-args.ra)<1e-5 and abs(t.get('dec',-999)-args.dec)<1e-5:
                _,source=resolve_event(data,item['id']);break
    if source is None:raise ConfigError('No matching cached run; provide --run-dir with cached coverage')
    import xml.etree.ElementTree as ET
    targets=[s for s in ET.parse(source/'model.xml').getroot() if s.get('type')=='PointSource' and not s.get('name','').startswith('4FGL')]
    if len(targets)!=1:raise ConfigError('Cached model must have one identified target')
    s=targets[0];pars={p.get('name'):float(p.get('value')) for p in s.findall('spatialModel/parameter')}
    reposition=abs(pars['RA']-args.ra)>1e-5 or abs(pars['DEC']-args.dec)>1e-5
    if reposition:
        from astropy.io import fits
        from astropy.wcs import WCS
        from astropy.coordinates import SkyCoord
        import astropy.units as u
        if not (source/'ccube.fits').exists():
            raise ConfigError('New unbinned positions require a separately prepared cached ROI')
        with fits.open(source/'ccube.fits') as h:
            wcs=WCS(h[0].header).celestial;x,y=wcs.all_world2pix(args.ra,args.dec,0)
            ny,nx=h[0].data.shape[-2:]
        if not (10<x<nx-10 and 10<y<ny-10):
            raise ConfigError('Position is outside the supported interior of the cached counts map')
        # Fixed ROI remains the observed sky area. Only the trial target moves;
        # every other source and nuisance freedom is retained verbatim.
        from engine.product_science import workspace,regenerate_srcmaps
        from engine.rubinlat_search import fermi_env
        dest=Path(data)/'runs'/'on_demand'/uuid.uuid4().hex
        with file_lock(Path(data)/'state/fermitools.lock'):
            fermi_env(pfiles_dir=dest/'pfiles');workspace(source,dest)
            tree=ET.parse(dest/'model.xml')
            target=next(n for n in tree.getroot() if n.get('name')==s.get('name'))
            for param in target.findall('spatialModel/parameter'):
                if param.get('name')=='RA':param.set('value',str(args.ra))
                if param.get('name')=='DEC':param.set('value',str(args.dec))
            tree.write(dest/'model.xml',encoding='unicode')
            # gtsrcmaps clobbers only this owned copy, never a reference input.
            regenerate_srcmaps(dest)
        source=dest
    meta=json.loads((source/'prep_meta.json').read_text());c=coverage(source)
    event=dict(name=args.name,source_name=s.get('name'),orcus_id=None,ra=args.ra,dec=args.dec,t0_met=t0,
               channel=meta['channel'],**{'class':getattr(args,'classification','')},window='on_demand',t_last_nondet_mjd=None,first_det_mjd=None)
    event.update(t0_precision_s=precision,t0_imprecise=False if args.t0.startswith('met:') else precision>=.5,t0_source='user-supplied')
    if args.tstart is not None or args.tstop is not None:
        a=t0+(args.tstart or 0);b=t0+args.tstop if args.tstop is not None else c['met_stop']
        if a<c['met_start']-1e-3 or b>c['met_stop']+1e-3 or b<=a:raise ConfigError('Requested interval exceeds cached coverage')
        from engine.product_science import prepare_time_bin
        from engine.rubinlat_search import fermi_env
        dest=Path(data)/'runs'/'on_demand'/uuid.uuid4().hex
        with file_lock(Path(data)/'state/fermitools.lock'):
            fermi_env(pfiles_dir=dest/'pfiles');source=prepare_time_bin(source,event,dest,a,b)
    return event,source


def build_unavailable_event(data,event,source,reason):
    """A science/preparation outcome remains an outcome, never an autofix incident."""
    data,source=Path(data),Path(source)
    inputs=[file_record(p) for p in sorted(source.glob('*.fits'))]
    stamp=code_stamp(config.REPO);env=environment(source,config.REPO)
    for p in ('SUMMARY','IMAGE','COINCIDENCES','DATA'):
        out=data/'product_work'/slug(event['name'])/(p.lower()+'_'+uuid.uuid4().hex[:12]);out.mkdir(parents=True)
        n={'reason':reason,'rows':[]} if p=='SUMMARY' else {'reason':reason}
        files=figure(p,n,event,[],out)
        publish(data,event,p,numbers=n,method=METHODS[p],parameters={},inputs=inputs,files=files,
                stamp=stamp,env=env,status='pending',finality='PROVISIONAL',limitations=[reason])
    records=current_products(data,event['name']);report=build_report(data,event,records)
    return {'report':report,'site':build_site(data)}


def refresh_artifacts(data,event_name):
    """Re-render retained fits and recalculate UL crossings; preserve raw grids.

    This is also a repair for pre-publication artifact layout changes. It never
    reinterprets failed computations as successful ones or invokes Fermitools.
    """
    from engine.product_store import digest,sha256
    data=Path(data);records=current_products(data,event_name)
    for product,r in records.items():
        out=data/'product_work'/slug(event_name)/('render_'+product.lower()+'_'+uuid.uuid4().hex[:12])
        out.mkdir(parents=True,exist_ok=False)
        prov=json.loads(Path(r['provenance']).read_text())
        n=r['numbers'];inputs=list(prov['inputs']);limitations=list(r['limitations'])
        if not any(f['role']=='pre-refresh product record' for f in inputs):
            original=data/'products'/slug(event_name)/product/'revisions'/f'r{r["revision"]}'/(product+'.json')
            inputs.append(file_record(original,'pre-refresh product record'))
        # Re-evaluate the new UL interpolation rule from retained numerical fits.
        # No likelihood grid point, status, or failed-fit diagnostic is discarded.
        from engine.product_likelihood import profile_crossing,MEV_ERG
        for row in n.get('rows',[]):
            if 'fit_qc' in row:
                row['fit_qc_status']=row['fit_qc']['status']
                if row['fit_qc_status']!='PASS':row['display']='QC_FAIL'
            if row.get('profile_loglike'):
                vals=[float('nan') if v is None else v for v in row['profile_loglike']];codes=row['profile_fit_status']
                peak=row.get('profile_peak_loglike')
                if peak is None and row.get('profile_peak_delta') is not None:
                    peak=max(v for v in vals if math.isfinite(v))-row['profile_peak_delta']
                if peak is None:
                    row.update(ul95_profile=None,energy_ul95_profile=None,profile_status='FIT_FAILED: peak unavailable')
                    if product=='SPECTRUM':row['e2dnde_ul95']=None
                    continue
                ul,status=profile_crossing(row['profile_flux'],vals,peak,fit_status=codes)
                row.update(ul95_profile=ul,profile_status=status,
                           profile_grid_status='FAILED_POINTS' if any(c!=0 for c in codes) else 'COMPLETE',
                           profile_failed_indices=[i for i,c in enumerate(codes) if c!=0])
                a,b=row['emin_mev'],row['emax_mev']
                row['energy_ul95_profile']=None if ul is None else ul*MEV_ERG*math.log(b/a)/(1/a-1/b)
                if product=='SPECTRUM':row['e2dnde_ul95']=None if ul is None else ul*MEV_ERG/(1/a-1/b)
        if any(row.get('profile_failed_indices') for row in n.get('rows',[])):
            note='Failed profile-grid points are retained. An UL is reported only when every grid fit from the fitted peak through its upper confidence crossing succeeds.'
            if note not in limitations:limitations.append(note)
        if product=='POSITION' and 'seed_delta' in n:
            n['seed_validation']='consistent to 1e-3 TS' if abs(n['seed_delta'])<=1e-3 else 'MISMATCH: map and multistart seed differ'
            warning='Seed map/direct TS differ by '+str(n['seed_delta'])+'. Localization is diagnostic and has not passed the seed consistency check.'
            if abs(n['seed_delta'])>1e-3 and warning not in limitations:limitations.append(warning)
        files=[f for f in r['files'] if not f['role'].startswith('figure ')
               and Path(f['path']).name not in ('values.json','measurements.csv')
               and not re_bin_fit(f['role'])]
        # Per-bin fit JSON is regenerated from the retained full-precision rows,
        # avoiding any historical basename collision in a publication directory.
        for i,row in enumerate(n.get('rows',[])):
            if product in ('LIGHTCURVE','SPECTRUM'):
                p=out/f'fit_{i:03d}.json';write_json(p,row);files.append(file_record(p,f'bin {i} fit'))
        if product=='SPECTRUM' and records.get('SUMMARY',{}).get('numbers',{}).get('rows'):
            summary=summary_for_window(records['SUMMARY'],r['parameters'].get('window') or r['event'].get('window'))
            for key in ('gamma','gamma_err','gamma_fixed','TS_free'):n[key]=summary.get(key)
            inputs=[f for f in inputs if f['role']!='broadband summary']
            sr=records['SUMMARY']['revision']
            inputs.append(file_record(data/'products'/slug(event_name)/'SUMMARY/revisions'/f'r{sr}'/'SUMMARY.json','broadband summary'))
        if n.get('rows'):files.append(csv_rows(out,n['rows']))
        p=out/'values.json';write_json(p,n);files.append(file_record(p,'data JSON'))
        files+=figure(product,n,r['event'],files,out)
        generator=dict(prov['generator']);renderer=sha256(Path(__file__).with_name('product_render.py'))
        generator['science_generator']=prov['generator'].get('science_generator',prov['generator'])
        generator['renderer_sha']=renderer
        postprocess=sha256(Path(__file__))
        generator['postprocessor_sha']=postprocess
        generator['profile_interpolator_sha']=sha256(Path(__file__).with_name('product_likelihood.py'))
        generator['dep_set_sha']=digest(dict(science=generator['science_generator']['dep_set_sha'],renderer=renderer,
                                             postprocessor=postprocess,interpolator=generator['profile_interpolator_sha']))
        if product=='DATA':files=[dict(f,copy=False) if f['role'] not in ('figure png','figure pdf','data JSON') else f for f in files]
        records[product]=publish(data,r['event'],product,numbers=n,method=r['method'],parameters=r['parameters'],
                                 inputs=inputs,files=files,stamp=generator,env=prov['environment'],status=r['status'],
                                 finality=r['finality'],limitations=limitations)
    event=next(iter(records.values()))['event']
    report=build_report(data,event,records)
    return dict(report=report,site=build_site(data))


def re_bin_fit(role):
    return role.startswith('bin ') and role.endswith(' fit')
