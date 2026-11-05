"""Pure local renderers. No network, likelihood calls, or external page assets."""
from pathlib import Path
from html import escape
import json
import math
import os
import re
import shlex
from decimal import Decimal, ROUND_HALF_UP
import textwrap
from urllib.parse import quote
from engine.pipeline_common import atomic_text,write_json,utcnow,file_lock
from engine.product_store import PRODUCTS,slug,digest,file_record,current_products,sha256

LABELS=dict(SUMMARY='Summary',IMAGE='Image',POSITION='Position',LIGHTCURVE='Light curve',
            SPECTRUM='Spectrum',FLASH='Flash',COINCIDENCES='Coincidences',DATA='Data')
ALIASES=dict(SUMMARY='summary',IMAGE='image',POSITION='tsmap',LIGHTCURVE='lc',SPECTRUM='sed',FLASH='flash',COINCIDENCES='coinc',DATA='data')


def format_number(value):
    if value is None:return 'unavailable'
    if not isinstance(value,(int,float)):return str(value)
    d=Decimal(str(value))
    if not d.is_finite():return 'unavailable'
    if d==0:return '0'
    power=d.adjusted()
    rounded=d.quantize(Decimal(1).scaleb(power-2),rounding=ROUND_HALF_UP)
    return format(rounded,'.2E') if power < -2 or power > 3 else format(rounded,'f')


def pyplot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'serif','font.size':16,'mathtext.fontset':'stix',
      'axes.labelsize':18,'xtick.labelsize':14,'ytick.labelsize':14,'axes.linewidth':1.2,
      'xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,
      'xtick.minor.visible':True,'ytick.minor.visible':True,'xtick.major.size':6,'ytick.major.size':6,
      'xtick.minor.size':3,'ytick.minor.size':3,'xtick.major.width':1.2,'ytick.major.width':1.2,
      'xtick.minor.width':.8,'ytick.minor.width':.8,'figure.dpi':150,'lines.linewidth':1.8,'lines.markersize':6,
      'legend.fontsize':12,'legend.borderpad':.4,'legend.handlelength':1.8,'legend.labelspacing':.3,'legend.framealpha':.9,'legend.edgecolor':'.6','legend.fancybox':False,
      'savefig.dpi':300,'figure.facecolor':'white','savefig.facecolor':'white'})
    return plt


def figure(product,numbers,event,files,out):
    import numpy as np
    plt=pyplot();out=Path(out)
    fig,ax=plt.subplots(figsize=(8,5.8),layout='constrained')
    title=event['name']+' | '+LABELS[product]
    if product in ('IMAGE','POSITION') and any(Path(f['path']).name==('counts.fits' if product=='IMAGE' else 'tsmap.fits') for f in files):
        from astropy.io import fits
        from astropy.wcs import WCS
        from astropy.visualization.wcsaxes import SphericalCircle
        import astropy.units as u
        key='counts.fits' if product=='IMAGE' else 'tsmap.fits'
        path=next(f['path'] for f in files if Path(f['path']).name==key)
        with fits.open(path) as h:values=h[0].data;wcs=WCS(h[0].header).celestial
        ax.remove();ax=fig.add_subplot(111,projection=wcs)
        im=ax.imshow(values,origin='lower',cmap='viridis');fig.colorbar(im,ax=ax,label='Counts' if product=='IMAGE' else 'TS (free index)')
        ax.plot(event['ra'],event['dec'],marker='+',ms=13,mew=2,color='white',transform=ax.get_transform('world'),label='Target')
        if product=='IMAGE':
            for c in numbers.get('catalog_sources',[]):
                ax.plot(c['ra'],c['dec'],'o',ms=4,mfc='none',mec='#e69f00',transform=ax.get_transform('world'))
            rad=numbers.get('psf68_1gev_deg')
            if rad:
                ax.add_patch(SphericalCircle((event['ra']*u.deg,event['dec']*u.deg),rad*u.deg,
                           transform=ax.get_transform('world'),edgecolor='white',facecolor='none',linestyle='--'))
            ax.text(.02,.02,'Circles: 4FGL model sources\nDashed: PSF68 at 1 GeV',transform=ax.transAxes,color='white',fontsize=10)
        else:
            if numbers.get('localized'):
                ax.plot(numbers['best_ra'],numbers['best_dec'],'x',color='#e69f00',ms=10,transform=ax.get_transform('world'))
                peak=numbers['peak_TS']
                ax.contour(values,levels=[peak-4.61,peak-2.30],colors=['white','#e69f00'],linewidths=1)
            note='Dropout refits: '+str(numbers.get('refitted_pixels',0))
            if abs(numbers.get('seed_delta',0))>1e-3:
                note+='\nSeed map - direct TS = '+format_number(numbers['seed_delta'])+'; validation pending'
            ax.text(.02,.02,note,transform=ax.transAxes,color='white',fontsize=10)
        ax.set_xlim(-.5,values.shape[1]-.5);ax.set_ylim(-.5,values.shape[0]-.5)
        ax.coords[0].display_minor_ticks(True);ax.coords[1].display_minor_ticks(True)
        ax.set_xlabel('Right ascension');ax.set_ylabel('Declination')
    elif product=='SUMMARY' and numbers.get('rows'):
        rows=numbers['rows'];ax.bar(range(len(rows)),[r['TS_g2'] for r in rows],color='#4477aa')
        ax.set_xticks(range(len(rows)),[r.get('window','window') for r in rows]);ax.set_ylabel(r'$\mathrm{TS}_{\Gamma=2}$')
        ax.axhline(9,color='.45',ls='--',label='Product flag: TS=9');ax.legend()
    elif product in ('LIGHTCURVE','SPECTRUM') and any(r.get('TS_g2') is not None for r in numbers.get('rows',[])):
        cadences=list(dict.fromkeys(r.get('cadence','') for r in numbers['rows']))
        seen=set();colors=['#4477aa','#228833','#aa3377'];qc_labelled=False
        for r in numbers['rows']:
            if r.get('TS_g2') is None:continue
            cadence=r.get('cadence','');label=None
            color=colors[cadences.index(cadence)%len(colors)]
            if product=='LIGHTCURVE' and len(cadences)>1 and cadence not in seen:
                label=cadence;seen.add(cadence)
            failed=r.get('fit_qc',{}).get('status','UNKNOWN')!='PASS'
            marker='x' if failed else 'o'
            if failed:
                color='0.45'
                if not qc_labelled:label='Fit QC failed (diagnostic)';qc_labelled=True
            if product=='LIGHTCURVE':
                x=((r['met_start']+r['met_stop'])/2-event['t0_met'])/86400
                xe=(r['met_stop']-r['met_start'])/2/86400
                y,ye,ul=r['photon_flux'],r['photon_flux_err'],r['ul95_profile']
            else:
                x=r['energy_mev']/1000;xe=[[x-r['emin_mev']/1000],[r['emax_mev']/1000-x]]
                y,ye,ul=r['e2dnde'],r['e2dnde_err'],r['e2dnde_ul95']
            if r['TS_g2']<4:
                if ul is not None:ax.errorbar(x,ul,xerr=xe,yerr=.25*ul,uplims=True,fmt=marker,color=color if failed or len(cadences)>1 else '#cc6677',label=label)
            elif y>0:
                ax.errorbar(x,y,xerr=xe,yerr=ye,fmt=marker,color=color,mec='0.45' if failed else 'black',mew=1.2 if failed else .5,label=label)
        ax.set_yscale('log')
        if product=='SPECTRUM':
            ax.set_xscale('log');ax.set_xlabel('Energy [GeV]');ax.set_ylabel(r'$E^2 dN/dE\ [\mathrm{erg\ cm^{-2}\ s^{-1}}]$')
        else:
            ax.set_xlabel('Time from reference [days]');ax.set_ylabel(r'$F_{\gamma}\ [\mathrm{ph\ cm^{-2}\ s^{-1}}]$')
        if len(cadences)>1 or qc_labelled:ax.legend(loc='lower right' if product=='LIGHTCURVE' else 'best')
        missing=sum(r.get('TS_g2') is None for r in numbers['rows'])
        missing_ul=sum(r.get('TS_g2') is not None and r['TS_g2']<4 and r.get('ul95_profile') is None for r in numbers['rows'])
        notes=[]
        if missing:notes.append(str(missing)+' bin(s): no converged fit')
        if missing_ul:notes.append(str(missing_ul)+' bin(s): upper limit unavailable')
        if notes:ax.text(.02,.02,'; '.join(notes)+'; see diagnostics',transform=ax.transAxes,fontsize=10)
    else:
        ax.axis('off')
        lines=[]
        for k,v in numbers.items():
            if k=='files':v=f'{len(v)} linked inputs'
            if isinstance(v,(str,float,int,bool)) or v is None:lines.append(f'{k}: {v}')
        if not lines:lines=['See the data table and provenance below.']
        wrapped='\n'.join(textwrap.fill(s,68) for s in lines[:12])
        ax.text(.03,.94,wrapped,va='top',transform=ax.transAxes,fontsize=12)
    if product=='POSITION' and numbers.get('localized') is False:
        title+='\nNo localization (peak TS = '+format_number(numbers['peak_TS'])+')'
    ax.set_title(title,fontsize=17)
    output=[]
    for ext in ('png','pdf'):
        p=out/(product.lower()+'.'+ext)
        kwargs={'metadata':{'CreationDate':None,'ModDate':None}} if ext=='pdf' else {}
        fig.savefig(p,bbox_inches='tight',pad_inches=.03,**kwargs);output.append(file_record(p,'figure '+ext))
    plt.close(fig);return output


from engine.product_policy import best_row, verdict


def payloads(event,records,report_name,out):
    row=best_row(records)
    fields=dict(event=event['name'],TS_g2=row.get('TS_g2'),TS_free=row.get('TS_free'),
                window=row.get('window'),photon_flux=row.get('photon_flux'),energy_flux=row.get('energy_flux'),
                ul95_profile=row.get('ul95_profile'),ul95_bayesian=row.get('ul95_bayesian'),
                finality=records.get('SUMMARY',{}).get('finality','PROVISIONAL'),verdict=verdict(records),report=report_name)
    for p,r in records.items():fields[p.lower()+'_sha256']=r['content_sha256']
    annotation=dict(origin='fermilat',data=fields)
    comment=dict(text=verdict(records)+' '+report_name)
    write_json(Path(out)/'orcus_annotation.json',annotation);write_json(Path(out)/'orcus_comment.json',comment)
    return annotation,comment


def build_report(data,event,records):
    data=Path(data);out=data/'products'/slug(event['name'])/'REPORT';out.mkdir(parents=True,exist_ok=True)
    hashes={k:sha256(data/'products'/slug(event['name'])/k/(k+'.json')) for k in sorted(records)}
    fp=digest(hashes)
    with file_lock(data/'state/reports.lock'):
        paths=sorted(out.glob('*_r*.json'),key=lambda p:int(re.search(r'_r(\d+)\.json$',p.name).group(1)))
        if paths:
            old=json.loads(paths[-1].read_text())
            if old['product_manifest_sha256']==fp:
                payloads(event,records,old['pdf_filename'],out.parent);return old
        rev=(int(re.search(r'_r(\d+)\.json$',paths[-1].name).group(1))+1) if paths else 1
        name=slug(event['name'])+f'_FermiLAT_search_report_r{rev}'
        report=dict(schema_version='1.0',revision=rev,supersedes=paths[-1].name if paths else None,
                    generated_utc=utcnow(),event=event,outcome=verdict(records),product_hashes=hashes,
                    product_manifest_sha256=fp,result_ids={k:r['content_sha256'] for k,r in records.items()},
                    data_horizon=records.get('SUMMARY',{}).get('parameters',{}).get('coverage'),
                    validation='NOT_VALIDATED',trials='No calibrated p-value supplied',pdf_filename=name+'.pdf',
                    regeneration_command='python -m engine.rubinlat_orcus products '+shlex.quote(str(event.get('orcus_id') or slug(event['name']))),
                    renderer_sha=sha256(Path(__file__)))
        plt=pyplot();from matplotlib.backends.backend_pdf import PdfPages
        spaced=event['name'];compact=slug(spaced)
        with PdfPages(out/(name+'.pdf'),metadata={'Title':spaced+' ('+compact+') Fermi-LAT search report',
                      'Subject':spaced+' / '+compact+' local LAT products',
                      'Keywords':spaced+', '+compact+', Fermi-LAT', 'CreationDate':None,'ModDate':None}) as pdf:
            fig=plt.figure(figsize=(8.27,11.69));fig.text(.08,.94,spaced+' | Fermi-LAT',fontsize=21)
            lines=[report['outcome'],'',f'Revision r{rev} | '+report['generated_utc'],
                   f'RA {event["ra"]:.6f} deg; Dec {event["dec"]:.6f} deg',
                   f'Reference MET: {event["t0_met"]}', 'Validation: NOT_VALIDATED; local characterization products',
                   'TS_g2 is fixed Gamma=2, 1 dof. TS_free is characterization only.',
                   'Photon flux: ph cm^-2 s^-1. Energy flux: erg cm^-2 s^-1.',
                   'Values and limits refer to the energy band stored in each product.', '']
            row=best_row(records)
            for k in ('TS_g2','TS_free','gamma','gamma_err','photon_flux','photon_flux_err','energy_flux','energy_flux_err','ul95_profile','ul95_bayesian','npred'):
                if k in row:lines.append(f'{k}: {format_number(row[k])}')
            lines+=['','Products:']+[k+': '+r['status']+'; revision '+str(r['revision']) for k,r in records.items()]
            y=.88
            for line in lines:
                for segment in textwrap.wrap(line,86) or ['']:
                    fig.text(.08,y,segment,fontsize=10);y-=.022
            pdf.savefig(fig);plt.close(fig)
            for product,r in records.items():
                fig=plt.figure(figsize=(8.27,11.69));fig.text(.08,.95,LABELS[product],fontsize=20)
                pic=next((f['path'] for f in r['files'] if f['role']=='figure png'),None)
                if pic:
                    ax=fig.add_axes([.07,.38,.86,.54]);ax.imshow(plt.imread(pic));ax.axis('off')
                y=.33
                text=r['method']+'\n'+'\n'.join(r['limitations'])
                for line in text.splitlines():
                    for segment in textwrap.wrap(line,90):fig.text(.08,y,segment,fontsize=10);y-=.022
                fig.text(.08,.06,'Content SHA256: '+r['content_sha256'],fontsize=7)
                fig.text(.08,.04,r['finality']+' | r'+str(r['revision'])+' | '+r['created_utc'],fontsize=9)
                pdf.savefig(fig);plt.close(fig)
        report['pdf_sha256']=sha256(out/(name+'.pdf'));write_json(out/(name+'.json'),report)
        payloads(event,records,name+'.pdf',out.parent)
        return report


CSS='''body{font:16px/1.55 system-ui,sans-serif;color:#20313d;background:#f5f7f9;margin:0}header,main,footer{max-width:1280px;margin:auto;padding:24px}header{border-bottom:3px solid #396c89}h1{margin:0;font-family:Georgia,serif}a{color:#12628a}table{border-collapse:collapse;width:100%;background:white}td,th{border:1px solid #ccd6dd;padding:10px;text-align:left;vertical-align:top}th{background:#e6eef3}pre,code{white-space:pre-wrap;overflow-wrap:anywhere}pre{padding:16px;background:#e9eff3;font-size:12px}img{max-width:100%;height:auto}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}.card{background:white;padding:16px;border:1px solid #ccd6dd}.scroll{overflow-x:auto}.muted{color:#536570}.badge{padding:3px 8px;background:#fff2c2}details{margin:16px 0}footer{font-size:13px;color:#536570}'''


def href(path,page):return quote(os.path.relpath(path,Path(page).parent),safe='/._-')
def link(path,page,label):return '<a href="'+href(path,page)+'">'+escape(str(label))+'</a>'


def html_page(path,title,body,revision):
    now=utcnow()
    html='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    html+='<title>'+escape(title)+'</title><style>'+CSS+'</style></head><body><header><h1>'+escape(title)+'</h1></header><main>'+body+'</main>\n'
    html+='<footer>Generated UTC: '+now+' | Revision: '+str(revision)+'</footer>\n</body></html>\n'
    atomic_text(path,html)


def table(rows):
    if not rows:return '<p>No numeric rows available.</p>'
    keys=list(dict.fromkeys(k for r in rows for k,v in r.items() if not isinstance(v,(dict,list))))
    return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+escape(k)+'</th>' for k in keys)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(str(r.get(k,'')))+'</td>' for k in keys)+'</tr>' for r in rows)+'</tbody></table></div>'


# Presentation-only helpers shared by legacy and R5 stored-product pages.
PAGE_PRODUCTS=('SUMMARY','POSITION','LIGHTCURVE','SPECTRUM','IMAGE','FLASH','COINCIDENCES','DATA')
DOCS={
 'products':('Products','These pages render stored Fermi-LAT measurements. Summary, maps, light curves, spectra, images, flash searches, coincidences and downloads retain their recorded provenance. Missing products are labelled not built.'),
 'not-in-lat-view':('Not in LAT view','A bin with no retained LAT livetime has no measurement or upper limit. Waiting for data is a separate state. A cumulative value carried from an earlier window is labelled with that window.'),
 'upper-limits':('Upper limits','Light curves show flux for TS_g2 ≥ 4 and QC PASS. Other QC-passing bins show the stored 95% upper limit when available. Failed fits remain diagnostic records and are not plotted. An upper limit above the stored grid is labelled as such.'),
 'ts-map-estimator':('TS map estimator','The map uses the recorded Fermitools gttsmap estimator, with a free spectral index and the recorded dropout repair. TS_g2 is the fixed-index measurement and is distinct from map TS. A TS map is not a localization unless the stored product explicitly reports a localization. Read each product’s estimator, radius method and validation status.'),
 'quality-flags':('Quality flags','Not in LAT view, Sun exclusion, failed fit quality and waiting for data are listed by bin window. Moon proximity and neighbouring-source flare flags follow the stored diagnostics. Missing diagnostics mean not recorded, not a clean bill of health.'),
 'ebl-labelling':('EBL labelling','Observed fluxes and any intrinsic or EBL-corrected quantities retain the labels and model/redshift assumptions in their stored records. The renderer applies no EBL correction and does not infer a redshift.'),
 'systematics':('Systematics','A LAT position needs a systematic error. The calibration is being finalized in the LAT localization-systematics project. No numerical systematic error is adopted here until the PI adopts one. Statistical map contours alone do not include that systematic error.'),
 'revisions':('Revisions','Product pages use the displayed header record\'s rN (the latest checkpoint when several records are shown). Event and data pages, and follow-up light curves assembled from multiple records, use a persistent event-site revision. That counter advances when the selected product records change, including additions and withdrawals. Initial event-site revisions start at the largest retained current record revision. Page revisions are stored in page_revisions.json and the bundle manifest, and shown in the catalogue. Re-rendering unchanged records does not increment either counter. Historical records remain available. Retired measurements and their bin maps are excluded from current plots.')}

CSS+='''\nbody{background:#fff;font-size:15px;color:#182d39}header,main,footer{max-width:1480px;padding:18px 28px}header{background:#edf3f6;border-top:8px solid #173e59;border-bottom:1px solid #b6c9d5}h1{font-size:28px}h2{font-size:21px;color:#173e59;border-bottom:1px solid #bcced9;padding-bottom:6px;margin-top:28px}h3{font-size:17px}nav.related{background:#173e59;padding:12px;display:flex;flex-wrap:wrap;gap:8px 18px}nav.related a{color:white}nav.years{padding:12px 0;display:flex;flex-wrap:wrap;gap:14px}table.catalogue{font-size:13px}td,th{padding:8px}figure{margin:16px 0}figure img,object{max-width:960px;width:100%;height:auto}object{aspect-ratio:8/5}.notice{border-left:4px solid #bd8d20;background:#fff8e8;padding:10px 16px}.downloads code{font-size:11px;overflow-wrap:anywhere}.downloads td:first-child{min-width:180px}.meta{font-size:14px;margin:8px 0}.not-built{color:#6b4e32}.plot-options{margin:6px 0 20px}.overview{display:flex;flex-wrap:wrap;gap:16px}.overview a{padding:8px 0}.compact{font-size:13px}@media(max-width:700px){header,main,footer{padding:14px}h1{font-size:24px}}'''


def docs_page(site):
    path=Path(site)/'about.html'
    body='<p>Fermi-LAT follow-up products · generated from stored records only.</p>'
    body+=''.join('<section id="'+k+'"><h2>'+escape(title)+'</h2><p>'+escape(text)+'</p></section>' for k,(title,text) in DOCS.items())
    html_page(path,'About these products',body,'documentation')
    return path


def about_links(page,docs):
    return '<h2>About these products</h2><p>'+ ' · '.join('<a href="'+href(docs,page)+'#'+k+'">'+escape(title)+'</a>' for k,(title,_) in DOCS.items())+'</p>'


def external_links(event):
    from urllib.parse import urlencode
    meta=event.get('meta') or {}
    oid=event.get('orcus_id');url=event.get('source_url') or meta.get('source_url') or meta.get('url')
    if not url and oid:url='https://orcusgate.org/source/'+quote(str(oid),safe='')
    result=[]
    if url and str(url).startswith(('https://','http://')):result.append((url,'Orcus source'))
    if event.get('channel')=='grb' or meta.get('kind')=='gcn' or str(oid).startswith('gcn:'):
        circulars=event.get('gcn_circulars') or meta.get('gcn_circulars') or []
        if not isinstance(circulars,list):circulars=[circulars]
        for c in circulars:
            value=c.get('url') or c.get('id') if isinstance(c,dict) else c
            if str(value).isdigit():value='https://gcn.nasa.gov/circulars/'+str(value)
            if str(value).startswith(('https://','http://')):result.append((value,'GCN circular'))
        if not circulars:result.append(('https://gcn.nasa.gov/circulars?'+urlencode({'query':event.get('name',str(oid))}),'GCN circulars'))
    return result


def related_pages(event,base,page,index):
    links=[link(index,page,'All events'),link(base/'index.html',page,'Event')]
    links += [link(base/(p.lower()+'.html'),page,LABELS[p]) for p in PAGE_PRODUCTS]
    links += ['<a href="'+escape(url,quote=True)+'">'+escape(label)+'</a>' for url,label in external_links(event)]
    return '<nav class="related" aria-label="Related pages">'+''.join(links)+'</nav>'


def header_record(records):
    return max(records,key=lambda r:(r.get('t_k',-1),r.get('generated_utc',r.get('created_utc','')),
               r.get('revision',0),r.get('product',''),r.get('role','')),default={})


def record_revision(records):
    """The same record supplies a product page's metadata and revision."""
    r=header_record(records)
    return dict(revision=r.get('revision'),scope='product record',product=r.get('product'),
                checkpoint=r.get('t_k'),role=r.get('role'))


def page_revisions(base,records):
    """Presentation state only: a persistent counter for the selected record set."""
    identities=[]
    for r in records:
        path=Path(r['record_path']) if r.get('record_path') else None
        identities.append(dict(product=r['product'],checkpoint=r.get('t_k'),role=r.get('role'),
            revision=r.get('revision'),sha256=sha256(path) if path and path.is_file() else r.get('content_sha256') or digest(r)))
    identities.sort(key=lambda r:json.dumps(r,sort_keys=True))
    fp=digest(identities);path=base/'page_revisions.json'
    old=json.loads(path.read_text()) if path.exists() else None
    revision=(old['site_revision']+(old['records_sha256']!=fp)) if old else max((r.get('revision',0) for r in records),default=1)
    event_version=dict(revision=revision,scope='event site')
    pages={'EVENT':event_version,'DATA':event_version}
    for p in PAGE_PRODUCTS:
        if p=='DATA':continue
        selected=[r for r in records if r['product']==p]
        pages[p]=event_version if p=='LIGHTCURVE' and not selected else record_revision(selected)
    value=dict(schema_version=1,site_revision=revision,records_sha256=fp,records=identities,pages=pages)
    if value!=old:write_json(path,value)
    return value


def record_header(event,records,*,version=None):
    latest=header_record(records);version=record_revision(records) if version is None else version
    tk=latest.get('t_k');rev=version['revision']
    horizon=('Last updated after the LAT data horizon reached T0+'+str(tk)+' s (checkpoint '+str(tk)+' s)') if tk is not None else 'LAT data horizon / checkpoint: not recorded for this product'
    if tk is None:
        coverage=latest.get('parameters',{}).get('coverage') or latest.get('data_horizon') or {}
        if isinstance(coverage,dict):
            known=[coverage[k] for k in ('ft1_horizon','ft2_horizon') if coverage.get(k) is not None]
            met=min(known) if len(known)==2 else coverage.get('met_stop')
            if met is not None:
                horizon='Recorded LAT coverage ends at MET '+str(met)
                t0=latest.get('event',event).get('t0_met')
                if t0 is not None:horizon+=' (T0+'+str(met-t0)+' s)'
                horizon+='; checkpoint: not recorded for this product'
            elif known:
                horizon='Recorded LAT horizon: '+', '.join(k+' MET '+str(coverage[k]) for k in ('ft1_horizon','ft2_horizon') if coverage.get(k) is not None)+'; checkpoint: not recorded for this product'
    code=latest.get('code') or latest.get('_provenance',{}).get('generator',{})
    env=code.get('environment') or latest.get('_provenance',{}).get('environment',{})
    versions=', '.join(str(t.get('name','Fermitools'))+' '+str(t.get('version','not recorded')) for t in env.get('fermitools',[])) or 'not recorded'
    pipeline=code.get('git_commit') or code.get('dep_set_sha') or 'not recorded'
    generated=latest.get('generated_utc',latest.get('created_utc','not recorded'))
    return ('<p class="meta">Orcus ID: '+escape(str(event.get('orcus_id') or 'not recorded'))+'</p><p class="meta">'+escape(horizon)+
            ', revision '+('r'+str(rev) if rev is not None else 'not recorded')+' ('+escape(version['scope'])+')</p><p class="meta">Fermitools: '+escape(versions)+
            ' · Pipeline: '+escape(str(pipeline))+'</p><p class="meta">Product generation time (UTC): '+escape(generated)+'</p>')


def quality_flags(row):
    flags=[];outcome=row.get('outcome')
    if outcome=='no_exposure':flags.append('not in LAT view: no retained LAT livetime')
    if outcome=='excluded_sun':flags.append('Sun-excluded: Sun cut removed the usable window')
    if outcome in ('waiting_data','pending') or row.get('finality')=='WAITING_DATA':flags.append('waiting for data: '+str(row.get('reason') or 'LAT coverage has not reached this window'))
    qc=row.get('qc') or (row.get('fit_qc') or {}).get('status')
    if qc=='FAIL' or outcome=='fit_failed':flags.append('QC-failed: '+str(row.get('qc_reason') or (row.get('fit_qc') or {}).get('reason') or 'fit quality failed')+'; kept as diagnostics, not plotted')
    for key,label in (('sun_warning','Sun'),('moon_warning','Moon'),('neighbour_warnings','neighbour-flare')):
        if row.get(key):
            reason=str(row[key])
            if isinstance(row[key],bool):
                reason='proximity flagged in stored diagnostics'
                angle=row.get(key.replace('_warning','_min_deg'))
                if angle is not None:reason+='; minimum separation '+str(angle)+' deg'
            flags.append(label+': '+reason)
    if row.get('sun_cut_note'):flags.append(row['sun_cut_note'])
    return flags


def window_label(row,event):
    a=row.get('window_start_s');b=row.get('window_stop_s',row.get('t_k'))
    if a is None and row.get('met_start') is not None and event.get('t0_met') is not None:
        a=row['met_start']-event['t0_met'];b=row['met_stop']-event['t0_met']
    if a is not None and b is not None:return f'[{a:g}, {b:g}] s since T0'
    return str(row.get('window','window not recorded'))


def notices(rows,event):
    entries=['<li>'+escape(window_label(r,event)+': '+'; '.join(flags))+'</li>' for r in rows if (flags:=quality_flags(r))]
    return '<h2>Data-quality notices</h2>'+('<div class="notice"><ul>'+''.join(entries)+'</ul></div>' if entries else '<p>No exclusion or warning is recorded in the available bin diagnostics.</p>')


def missing_product(event,product,reason='No stored product record is available.'):
    cmd='python -m engine.rubinlat_orcus products '+shlex.quote(str(event.get('orcus_id') or slug(event['name'])))+' --products '+ALIASES[product]
    return '<span class="not-built">not built</span><details><summary>'+escape(reason)+'</summary><code>'+escape(cmd)+'</code></details>'


def write_download_rows(base,name,rows):
    import csv
    write_json(base/(name+'.json'),rows)
    keys=list(dict.fromkeys(k for r in rows for k in r)) or ['window']
    with (base/(name+'.csv')).open('w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=keys);writer.writeheader()
        writer.writerows({k:json.dumps(v,sort_keys=True) if isinstance(v,(list,dict)) else v for k,v in r.items()} for r in rows)


def lightcurve_plots(base,rows,event):
    """Always replace the current plots, including an empty revision (V-P3-01)."""
    from engine.r5_render import flux_point
    signature=digest(dict(rows=rows,event=event,renderer=sha256(Path(__file__))))
    cache=base/'plot_state.json'
    if cache.exists() and json.loads(cache.read_text()).get('sha256')==signature and all((base/(n+'.'+e)).exists() for n in ('lightcurve','ts_g2') for e in ('png','pdf','svg')):return
    plt=pyplot();plt.rcParams['svg.hashsalt']='rubinlat-stored-products'
    for name in ('lightcurve','ts_g2'):
        fig,ax=plt.subplots(figsize=(8,5),layout='constrained');count=0
        for r in rows:
            qc=r.get('qc') or (r.get('fit_qc') or {}).get('status')
            if qc!='PASS' or r.get('outcome') in ('fit_failed','no_exposure','excluded_sun','waiting_data'):continue
            x=r.get('t_k')
            if x is None and r.get('met_stop') is not None:x=r['met_stop']-event['t0_met']
            if x is None:continue
            point=flux_point(dict(TS_g2=r.get('TS_g2'),fit_qc={'status':qc},outcome=r.get('outcome')))
            if name=='ts_g2':y=r.get('TS_g2')
            else:y=r.get('flux',r.get('photon_flux')) if point else r.get('UL95',r.get('ul95_profile'))
            if y is None or (name=='lightcurve' and y<=0):continue
            artist,=ax.plot(x,y,'o' if name=='ts_g2' or point else 'v',color='#0072b2' if point else '#aa3377')
            if name=='lightcurve' and point and r.get('position_page'):artist.set_url(r['position_page'])
            count+=1
        if count:
            if all((r.get('t_k',r.get('met_stop',0)-event.get('t0_met',0)) or 0)>0 for r in rows):ax.set_xscale('log')
            if name=='lightcurve':ax.set_yscale('log')
        else:ax.text(.5,.5,'No current plottable bins',ha='center',va='center',transform=ax.transAxes)
        ax.set_xlabel('Time since T0 (s)');ax.set_ylabel(r'$F\ [\mathrm{ph\ cm^{-2}\ s^{-1}}]$' if name=='lightcurve' else r'$\mathrm{TS}_{\Gamma=2}$')
        ax.set_title('Flux and 95% upper limits' if name=='lightcurve' else 'Fixed-index TS versus time',fontsize=16)
        for ext in ('png','pdf','svg'):fig.savefig(base/(name+'.'+ext),dpi=300,bbox_inches='tight',metadata={'Date':None} if ext=='svg' else {'CreationDate':None,'ModDate':None} if ext=='pdf' else None)
        plt.close(fig)
    write_download_rows(base,'flux_data',rows)
    write_download_rows(base,'ts_g2_data',[{k:r.get(k) for k in ('t_k','window_start_s','window_stop_s','met_start','met_stop','TS_g2','qc','fit_qc','outcome')} for r in rows])


    write_json(cache,dict(sha256=signature))


def plot_group(base,page,name,title,data_name=None):
    pic=base/(name+'.svg');tag='<object type="image/svg+xml" data="'+href(pic,page)+'" aria-label="'+escape(title)+'"></object>'
    options=[link(base/(name+'.'+ext),page,ext.upper()) for ext in ('png','pdf','svg') if (base/(name+'.'+ext)).exists()]
    if data_name:options += [link(base/(data_name+'.'+ext),page,ext.upper()+' data') for ext in ('csv','json')]
    return '<figure><h3>'+escape(title)+'</h3>'+tag+'<figcaption class="plot-options">'+' · '.join(options)+'</figcaption></figure>'


def bin_table(rows,event):
    body='<div class="scroll"><table><tr><th>Window</th><th>TS_g2</th><th>Flux or 95% UL [ph cm−2 s−1]</th><th>Livetime [s]</th><th>Flags</th><th>Bin TS map</th></tr>'
    for r in rows:
        qc=r.get('qc') or (r.get('fit_qc') or {}).get('status');ts=r.get('TS_g2');value='unavailable'
        if qc=='PASS' and r.get('outcome')!='fit_failed':
            if ts is not None and ts>=4:
                f=r.get('flux',r.get('photon_flux'));value=escape(str(f)) if f is not None else 'unavailable'
                if f is not None and r.get('position_page'):value='<a href="'+escape(r['position_page'],quote=True)+'">'+value+'</a>'
            else:value='95% UL '+escape(str(r.get('UL95',r.get('ul95_profile')))) if r.get('UL95',r.get('ul95_profile')) is not None else 'UL unavailable'
        if qc=='FAIL' or r.get('outcome')=='fit_failed':value='QC_FAIL (diagnostic)'
        if r.get('display')=='UL above grid':value='UL above grid'
        map_cell='<a href="'+escape(r['position_page'],quote=True)+'">TS map</a>' if r.get('position_page') else (missing_product(event,'POSITION','No stored POSITION for this bin; rendering does not run a map.') if qc=='PASS' and ts is not None and ts>=4 else 'No flux-bin map required')
        body+='<tr><td>'+escape(window_label(r,event))+'</td><td>'+escape(str(ts) if qc=='PASS' else 'QC_FAIL (diagnostic)' if qc=='FAIL' else 'unavailable')+'</td><td>'+value+'</td><td>'+escape(str(r.get('livetime','not recorded')))+'</td><td>'+escape('; '.join(quality_flags(r)) or str(qc or 'not recorded'))+'</td><td>'+map_cell+'</td></tr>'
    return body+'</table></div>'


def data_products(base,paths,*,revisions=None):
    """Deterministic bundles of retained products and exports, never a science run."""
    import gzip,tarfile,zipfile
    files={}
    for path in paths:
        path=Path(path)
        if path.is_file():
            name=os.path.relpath(path,base)
            if name.startswith('..'):name='external/'+sha256(path)[:12]+'/'+path.name
            files[name]=path
    manifest=[dict(name=name,sha256=sha256(path),bytes=path.stat().st_size) for name,path in sorted(files.items())]
    if revisions is not None:
        bundle_manifest=base/'bundle_manifest.json'
        write_json(bundle_manifest,dict(revisions,files=manifest))
        files[bundle_manifest.name]=bundle_manifest
        manifest.append(dict(name=bundle_manifest.name,sha256=sha256(bundle_manifest),bytes=bundle_manifest.stat().st_size))
        manifest.sort(key=lambda m:m['name'])
    stamp=base/'downloads.json';old=json.loads(stamp.read_text()) if stamp.exists() else None
    if old!=manifest or not all((base/('products.'+ext)).exists() for ext in ('tar.gz','zip')):
        write_json(stamp,manifest)
        members={**files,'downloads.json':stamp}
        with (base/'products.tar.gz.tmp').open('wb') as raw:
            with gzip.GzipFile(fileobj=raw,mode='wb',mtime=0,filename='') as gz:
                with tarfile.open(fileobj=gz,mode='w') as tar:
                    for name,path in sorted(members.items()):
                        info=tar.gettarinfo(str(path),arcname=name);info.mtime=0;info.uid=info.gid=0;info.uname=info.gname='';info.mode=0o644
                        with path.open('rb') as f:tar.addfile(info,f)
        os.replace(base/'products.tar.gz.tmp',base/'products.tar.gz')
        with zipfile.ZipFile(base/'products.zip.tmp','w',compression=zipfile.ZIP_DEFLATED) as archive:
            for name,path in sorted(members.items()):
                info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
                with path.open('rb') as src,archive.open(info,'w') as dest:
                    import shutil
                    shutil.copyfileobj(src,dest)
        os.replace(base/'products.zip.tmp',base/'products.zip')
    return [(p,sha256(p)) for p in (base/'products.tar.gz',base/'products.zip',stamp)]+[(files[m['name']],m['sha256']) for m in manifest]


def downloads_section(page,files):
    return '<h2>Data products</h2><p>All retained event product files and current plot data. SHA256 checksums are shown for bundles and individual files.</p><details class="downloads"><summary>Bundled archives and individual files ('+str(len(files))+')</summary><table><tr><th>File</th><th>SHA256</th></tr>'+''.join('<tr><td>'+link(p,page,os.path.relpath(p,Path(page).parent))+'</td><td><code>'+sha+'</code></td></tr>' for p,sha in files)+'</table></details><p>'+' · '.join(link(p,page,p.name) for p,_ in files[:3])+'</p>'


def product_content(product,records,page,base,event,rows):
    if product=='LIGHTCURVE' and rows:
        return '<h2>Plots</h2>'+plot_group(base,page,'lightcurve','Flux light curve · 95% upper limits','flux_data')+plot_group(base,page,'ts_g2','TS_g2 versus time','ts_g2_data')+'<h2>Per-bin measurements</h2>'+bin_table(rows,event)
    if not records:return '<h2>'+LABELS[product]+'</h2>'+missing_product(event,product)
    body='<h2>Plots and measurements</h2>'
    for r in records:
        n=r['numbers'];w=r.get('window')
        if isinstance(w,dict):body+='<h3>'+escape(f"{w['kind']} [{w['start_s']:g}, {w['stop_s']:g}] s since T0")+'</h3>'
        if product=='POSITION':
            if not n.get('localized'):body+='<p class="notice">This TS map is not a localization.</p>'
            body+='<p>Estimator: '+escape(str(n.get('estimator') or 'Fermitools gttsmap; TS uses a free index; dropout repair follows the stored recipe.'))+'</p>'
        if r.get('method'):body+='<p>'+escape(r['method'])+'</p>'
        if r.get('outcome') in ('no_exposure','excluded_sun'):body+='<p>'+escape(r['outcome'])+': no map available.</p>'
        if r.get('record_path'):body+='<p>'+link(r['record_path'],page,'Record, window and provenance (JSON)')+'</p>'
        for f in r.get('files',[]):
            if str(f['path']).endswith('.png') and Path(f['path']).exists():
                body+='<figure><img src="'+href(f['path'],page)+'" alt="'+escape(LABELS[product])+'"><figcaption>'
                body+=' · '.join(link(x['path'],page,Path(x['path']).suffix[1:].upper()) for x in r['files'] if Path(x['path']).suffix in ('.png','.pdf','.csv','.json','.fits') and Path(x['path']).exists())+'</figcaption></figure>'
        body+=table(n.get('rows',[n]))
        body+='<p>'+escape('; '.join(r.get('limitations',[])))+'</p><details><summary>Full numbers and diagnostics</summary><pre>'+escape(json.dumps(n,indent=2))+'</pre></details>'
        body+='<details><summary>Provenance</summary><pre>'+escape(json.dumps(r.get('_provenance') or {k:r.get(k) for k in ('interval','code','inputs')},indent=2))+'</pre></details>'
    return body


def render_event_pages(data,event,base,records,*,rows=(),extra='',plot=True,site=None):
    base=Path(base);base.mkdir(parents=True,exist_ok=True)
    with file_lock(base/'page_render.lock'):
        return _render_event_pages(data,event,base,records,rows=rows,extra=extra,plot=plot,site=site)


def _render_event_pages(data,event,base,records,*,rows=(),extra='',plot=True,site=None):
    data=Path(data);base=Path(base);base.mkdir(parents=True,exist_ok=True);site=Path(site or data/'site');site.mkdir(parents=True,exist_ok=True)
    docs=docs_page(site);index=site/'index.html'
    if rows:lightcurve_plots(base,rows,event)
    elif not rows and plot and any((base/('lightcurve.'+x)).exists() for x in ('svg','png','pdf')):lightcurve_plots(base,[],event)
    revisions=page_revisions(base,records)
    paths=[p for p in base.rglob('*') if p.is_file() and p.suffix not in ('.html','.lock') and p.name not in ('downloads.json','bundle_manifest.json','products.tar.gz','products.zip') and not p.name.endswith('.tmp')]
    for r in records:
        paths += [Path(f['path']) for f in r.get('files',[])]
        paths += [Path(r[k]) for k in ('record_path','provenance') if r.get(k)]
    legacy=Path(data)/'products'/slug(event['name'])
    if legacy.exists():paths += [p for p in legacy.rglob('*') if p.is_file()]
    files=data_products(base,paths,revisions=revisions)
    grouped={p:[r for r in records if r['product']==p] for p in PAGE_PRODUCTS}
    has={p:bool(grouped[p]) or p=='LIGHTCURVE' and bool(rows) or p=='DATA' and bool(records) for p in PAGE_PRODUCTS}
    for p in ('EVENT',*PAGE_PRODUCTS):
        page=base/('index.html' if p=='EVENT' else p.lower()+'.html')
        selected=records if p in ('EVENT','DATA') or p=='LIGHTCURVE' and not grouped[p] else grouped[p]
        version=revisions['pages'][p]
        header=record_header(event,selected,version=version)
        body=header+related_pages(event,base,page,index)+notices(rows,event)
        if p=='EVENT':
            body+='<h2>Products</h2><div class="overview">'+''.join(link(base/(q.lower()+'.html'),page,LABELS[q]) for q in PAGE_PRODUCTS)+'</div>'+extra
            if rows:body+='<h2>Current light curve</h2>'+plot_group(base,page,'lightcurve','Current per-bin measurements','flux_data')+bin_table(rows,event)
        elif p=='DATA':body+='<h2>Stored event data</h2><p>Downloads below include historical revisions; current pages select only applicable records.</p>'
        else:body+=product_content(p,grouped[p],page,base,event,rows)
        body+=downloads_section(page,files)+about_links(page,docs)
        html_page(page,event['name']+(' | Event products' if p=='EVENT' else ' | '+LABELS[p]),body,version['revision'] if version['revision'] is not None else 'not recorded')
    latest=header_record(records)
    descriptor=dict(event=event,base=str(base.resolve()),available=has,finality=latest.get('finality','WAITING_DATA'),checkpoint=latest.get('t_k'),revision=revisions['site_revision'],page_revisions=revisions['pages'],has_lat=any(r['product'] in ('SUMMARY','IMAGE','POSITION','LIGHTCURVE','SPECTRUM') for r in records))
    dest=site/'events';dest.mkdir(exist_ok=True)
    identity=str(event.get('orcus_id') or event.get('source_name') or event['name'])
    pointer=dest/(digest(identity)[:24]+'.json')
    if not pointer.exists() or event.get('orcus_id') or not json.loads(pointer.read_text())['event'].get('orcus_id'):write_json(pointer,descriptor)
    return descriptor


def met_utc(met):
    if met is None:return 'not recorded'
    from astropy.time import Time,TimeDelta
    from astropy.utils import iers
    with iers.conf.set_temp('auto_download',False):return (Time('2001-01-01T00:00:00',scale='utc')+TimeDelta(met,format='sec')).utc.isot+'Z'


def build_index(data,site=None):
    site=Path(site or Path(data)/'site');site.mkdir(parents=True,exist_ok=True)
    # Per-event workers publish descriptors first; serialize the shared catalogue.
    with file_lock(site/'render.lock'):return _build_index(data,site)


def _build_index(data,site=None):
    site=Path(site or Path(data)/'site');site.mkdir(parents=True,exist_ok=True);docs_page(site)
    entries={}
    for p in (site/'events').glob('*.json'):
        d=json.loads(p.read_text());e=d['event'];entries[str(e.get('orcus_id') or e.get('source_name') or e['name'])]=d
    # Read only: rendering never installs schema, replans, claims or refreshes code.
    from engine.r5_state import readonly
    db=readonly(data)
    if db:
        try:
            tables={r[0] for r in db.execute("select name from sqlite_master where type='table'")}
            if 'r5_events' in tables:
                for row in db.execute('select e.*,s.payload from r5_events e left join r5_snapshots s on s.id=e.snapshot_id'):
                    e=json.loads(row['payload']) if row['payload'] else {'name':row['orcus_id']}
                    e['t0_met']=e.get('t0_met',(e.get('meta') or {}).get('t0_met'));e['class']=e.get('class',e.get('classification'));oid=row['orcus_id'];e['orcus_id']=oid
                    if e['t0_met'] is None and row['anchor_revision'] is not None:
                        anchor=db.execute('select anchor from r5_anchors where orcus_id=? and revision=?',(oid,row['anchor_revision'])).fetchone()
                        if anchor:e['t0_met']=json.loads(anchor[0]).get('t0_met')
                    if e['t0_met'] is None and e.get('t0_mjd') is not None:
                        # Display conversion of the stored UTC MJD, identical to fetch.mjd_to_met.
                        from astropy.time import Time
                        from astropy.utils import iers
                        with iers.conf.set_temp('auto_download',False):
                            e['t0_met']=float((Time(e['t0_mjd'],format='mjd',scale='utc')-Time('2001-01-01T00:00:00',scale='utc')).sec)
                        e['time_display_source']='stored UTC MJD'
                    e['name']=(e.get('meta') or {}).get('tns_name') or e.get('name') or oid
                    if oid not in entries:entries[oid]=dict(event=e,available={},has_lat=False,finality='WAITING_DATA',checkpoint=None)
                    entries[oid]['scope_reason']=row['config_message'] if row['status']!='ACTIVE' else None
        finally:db.close()
    ordered=sorted(entries.values(),key=lambda d:d['event'].get('t0_met') or float('-inf'),reverse=True)
    for d in ordered:d['year']=met_utc(d['event'].get('t0_met'))[:4]
    years=sorted({d['year'] for d in ordered if d['year'].isdigit()},reverse=True)
    fp=digest(ordered);registry=site/'site_revision.json';old=json.loads(registry.read_text()) if registry.exists() else {};rev=old.get('revision',0)+(old.get('sha256')!=fp);write_json(registry,dict(revision=rev,sha256=fp))
    for year in (None,*years):
        page=site/('index.html' if year is None else 'year-'+year+'.html')
        body='<p>Fermi-LAT follow-up products, newest T0 first. Select a year to browse the stored event catalogue.</p><nav class="years" aria-label="Year">'+link(site/'index.html',page,'All')+' '.join(link(site/('year-'+y+'.html'),page,y) for y in years)+'</nav>'
        for pending in (False,True):
            body+='<h2>'+('Events with no LAT data yet or held by scope rules' if pending else 'Events with LAT products')+'</h2><div class="scroll"><table class="catalogue"><thead><tr>'
            columns=['Event name','Class','T0 (UTC / MET)','Status / last checkpoint']+[LABELS[p] for p in PAGE_PRODUCTS]
            body+=''.join('<th>'+c+'</th>' for c in columns)+'</tr></thead><tbody>'
            for d in ordered:
                if year and d['year']!=year:continue
                held=bool(d.get('scope_reason')) or not d.get('has_lat')
                if pending!=held:continue
                e=d['event'];base=Path(d['base']) if d.get('base') else None
                name=link(base/'index.html',page,e['name']) if base else escape(e['name'])
                reason=d.get('scope_reason') or 'No LAT measurement record yet.' if held else ''
                if reason:name+='<br><span class="muted">'+escape(reason)+'</span>'
                cells=[name,escape(e.get('class') or e.get('classification') or 'not recorded'),escape(met_utc(e.get('t0_met')))+'<br>MET '+escape(str(e.get('t0_met','not recorded'))),escape(d['finality'])+'<br>checkpoint '+escape(str(d.get('checkpoint') if d.get('checkpoint') is not None else 'not recorded'))]
                if d.get('revision') is not None:cells[3]+='<br>event-site revision r'+str(d['revision'])
                for p in PAGE_PRODUCTS:
                    cell=link(base/(p.lower()+'.html'),page,LABELS[p]) if base and d['available'].get(p) else missing_product(e,p,reason or 'No stored '+LABELS[p]+' product.')
                    v=d.get('page_revisions',{}).get(p,{})
                    if base and d['available'].get(p) and v.get('revision') is not None:cell+=' <span class="muted">r'+str(v['revision'])+'</span>'
                    cells.append(cell)
                body+='<tr>'+''.join('<td>'+c+'</td>' for c in cells)+'</tr>'
            body+='</tbody></table></div>'
        html_page(page,'Fermi-LAT event products',body,rev)
    return str(site/'index.html')


def stored_path(data,value):
    p=Path(value)
    for area in ('products','product_work','r5_products','r5_runs','r5_data','runs'):
        if area in p.parts:
            candidate=Path(data)/Path(*p.parts[p.parts.index(area):])
            if candidate.exists():return candidate
    return p if p.is_absolute() else Path(data)/p


def build_site(data,*,site=None):
    """Re-render stored legacy and follow-up products without changing a record."""
    data=Path(data);site=Path(site or data/'site')
    for eventdir in sorted((data/'products').iterdir()) if (data/'products').exists() else []:
        records=[]
        for p in PAGE_PRODUCTS:
            path=eventdir/p/(p+'.json')
            if not path.exists():continue
            r=json.loads(path.read_text());r['record_path']=str(path)
            r['files']=[dict(f,path=str(stored_path(data,f['path']))) for f in r['files']]
            r['provenance']=str(stored_path(data,r['provenance']))
            r['_provenance']=json.loads(Path(r['provenance']).read_text()) if Path(r['provenance']).exists() else {}
            records.append(r)
        if not records:continue
        event=records[0]['event'];rows=next((r['numbers'].get('rows',[]) for r in records if r['product']=='LIGHTCURVE'),[])
        render_event_pages(data,event,site/eventdir.name,records,rows=rows,site=site)
    from engine.r5_state import readonly,R5State
    db=readonly(data)
    if db:
        try:
            names={r[0] for r in db.execute("select name from sqlite_master where type='table'")}
            ids=[r[0] for r in db.execute('select orcus_id from r5_events')] if 'r5_events' in names else []
        finally:db.close()
        from engine.r5_render import render
        for oid in ids:
            if (data/'r5_products'/digest(oid)[:24]).exists():render(data,R5State(data),oid,update_index=False,site=site)
    return build_index(data,site)
