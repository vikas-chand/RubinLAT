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


def build_site(data):
    data=Path(data);site=data/'site';site.mkdir(parents=True,exist_ok=True);index=site/'index.html';rows=[];fps={}
    for eventdir in sorted((data/'products').iterdir()) if (data/'products').exists() else []:
        records=current_products(data,eventdir.name)
        if not records:continue
        event=next(iter(records.values()))['event'];ep=site/eventdir.name/'index.html';cards=[];links={}
        reports=sorted((eventdir/'REPORT').glob('*_r*.json'),key=lambda p:int(re.search(r'_r(\d+)\.json$',p.name).group(1)))
        report=json.loads(reports[-1].read_text()) if reports else None
        revision=report['revision'] if report else max(r['revision'] for r in records.values())
        fps[eventdir.name]={k:r['content_sha256'] for k,r in records.items()}
        for p in PRODUCTS:
            if p not in records:
                cmd='python -m engine.rubinlat_orcus products '+shlex.quote(str(event.get('orcus_id') or slug(event['name'])))+' --products '+ALIASES[p]
                links[p]='not built<br><code>'+escape(cmd)+'</code>';cards.append('<div class="card"><h2>'+LABELS[p]+'</h2>'+links[p]+'</div>');continue
            r=records[p];page=site/eventdir.name/(p.lower()+'.html');links[p]=link(page,index,LABELS[p])
            pic=next((f['path'] for f in r['files'] if f['role']=='figure png'),None)
            body=link(ep,page,event['name'])+' · '+link(index,page,'All events')
            body+='<p><span class="badge">'+r['finality']+'</span> '+escape(r['status'])+'</p>'
            if pic:body+='<img src="'+href(pic,page)+'" alt="'+escape(LABELS[p])+'">'
            body+='<p>'+escape(r['method'])+'</p>'+table(r['numbers'].get('rows',[r['numbers']]))
            body+='<p>'+escape('; '.join(r['limitations']))+'</p><h2>Files</h2><ul>'
            body+=''.join('<li>'+link(f['path'],page,f['role'])+' <code>'+f['sha256']+'</code></li>' for f in r['files'])+'</ul>'
            body+=link(eventdir/p/(p+'.json'),page,'Product JSON')+' · '+link(r['provenance'],page,'Provenance JSON')
            body+='<details><summary>Full numbers and diagnostics</summary><pre>'+escape(json.dumps(r['numbers'],indent=2))+'</pre></details>'
            body+='<details><summary>Provenance</summary><pre>'+escape(Path(r['provenance']).read_text())+'</pre></details>'
            html_page(page,event['name']+' | '+LABELS[p],body,r['revision'])
            card='<div class="card"><h2>'+link(page,ep,LABELS[p])+'</h2>'
            if pic:card+='<a href="'+href(page,ep)+'"><img src="'+href(pic,ep)+'" alt="'+LABELS[p]+'"></a>'
            cards.append(card+'<p>'+r['status']+'</p></div>')
        reportcmd='python -m engine.rubinlat_orcus products '+shlex.quote(str(event.get('orcus_id') or slug(event['name'])))+' --products summary'
        reportlinks='not built<br><code>'+escape(reportcmd)+'</code>'
        if report:
            reportlinks=link(eventdir/'REPORT'/report['pdf_filename'],index,'PDF')+' · '+link(reports[-1],index,'JSON')
        eventlinks=link(index,ep,'All events')
        if report:eventlinks+=' · '+link(eventdir/'REPORT'/report['pdf_filename'],ep,'PDF report')
        for filename in ('orcus_annotation.json','orcus_comment.json'):
            if (eventdir/filename).exists():eventlinks+=' · '+link(eventdir/filename,ep,filename)
        html_page(ep,event['name'],eventlinks+'<p>'+escape(verdict(records))+'</p><div class="cards">'+''.join(cards)+'</div>',revision)
        b=best_row(records);oid=event.get('orcus_id')
        flux=('UL95 '+format_number(b.get('ul95_profile'))) if b.get('TS_g2',0)<4 else format_number(b.get('photon_flux'))
        cells=[link(ep,index,event['name'])+'<br>'+escape(str(oid or '')),
               '<a href="https://orcusgate.org/source/'+quote(str(oid),safe='')+'">Orcus</a>' if oid else '—',
               escape(event.get('class') or 'unclassified'),escape(str(event['t0_met']))+' MET',
               escape(format_number(b.get('TS_g2','not built')))+'<br>'+escape(str(b.get('window',''))),escape(flux)]
        cells += [links[p] for p in ('POSITION','LIGHTCURVE','SPECTRUM','IMAGE','FLASH','COINCIDENCES','DATA')]+[reportlinks]
        rows.append('<tr>'+''.join('<td>'+s+'</td>' for s in cells)+'</tr>')
    registry=site/'site_revision.json';previous=json.loads(registry.read_text()) if registry.exists() else {}
    fp=digest(fps);rev=previous.get('revision',0)+(fp!=previous.get('sha256'))
    write_json(registry,dict(revision=rev,sha256=fp))
    columns=['Event / Orcus ID','Orcus','Class','Reference time','Max TS_g2 / window','Flux / UL [ph cm-2 s-1]',
             'Position','Light curve','Spectrum','Image','Flash','Coincidences','Data','Report']
    body='<p>Private local LAT products. Fixed-index TS is kept separate from free-index characterization. Each page records its own generation time.</p>'
    body+='<div class="scroll"><table><thead><tr>'+''.join('<th>'+c+'</th>' for c in columns)+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>'
    body+='<p>On demand: <code>python -m engine.rubinlat_orcus build --name NAME --ra RA --dec DEC --t0 UTC --products summary,image,tsmap,lc,sed --run-dir CACHED_RUN</code></p>'
    html_page(index,'Fermi-LAT event products',body,rev);return str(index)
