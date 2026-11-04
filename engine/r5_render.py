"""R5 history and local presentation; excluded from the science execution set."""
from pathlib import Path
from html import escape
import csv
import json
import os
from engine.pipeline_common import write_json,atomic_text,utcnow
from engine.r5_products import (current,event_root,matches_plan,matches_position,reconcile_pointers,
                                path_tree,resolve_path,position_window)


def flux_point(numbers):
    """The R5 light curve's flux/UL decision, also used by POSITION scheduling."""
    return (numbers.get('fit_qc',{}).get('status')=='PASS'
            and numbers.get('outcome')!='fit_failed' and (numbers.get('TS_g2') or 0)>=4)


def qc_reason(qc):
    if qc.get('reason') or qc.get('reasons'): return qc.get('reason') or qc.get('reasons')
    if qc.get('status')!='FAIL': return None
    reasons=[]
    if qc.get('nuisance_at_bound'): reasons.append('nuisance at bound: '+', '.join(qc['nuisance_at_bound']))
    if qc.get('bad_errors'): reasons.append('invalid parameter errors: '+str(qc['bad_errors']))
    if qc.get('covariance_available') is False: reasons.append('covariance unavailable')
    for name,value in qc.get('minuit',{}).items():
        if value is False: reasons.append('Minuit '+name+' failed')
    return '; '.join(reasons) or 'Fit quality failed; see recorded optimizer diagnostics'


def history(data,state,oid):
    rows = []; exposed = set()
    items=state.items(orcus_id=oid); by_tk={i['t_k']:i for i in items}
    for item in items:
        for role in ('cum','bin'):
            r = current(data,oid,item['t_k'],role)
            active = matches_plan(r,item)
            if active and (r['numbers'].get('livetime') or 0)>0: exposed.add((item['t_k'],role))
            carried=None
            if role=='cum' and not active and item['outcome']=='no_exposure':
                carried=(item.get('result') or {}).get('carried_from')
                if carried in by_tk:
                    candidate=current(data,oid,carried,'cum')
                    if matches_plan(candidate,by_tk[carried]): r=candidate;active=True
                    else: carried=None
            numbers = r['numbers'] if active else {}
            own=current(data,oid,item['t_k'],'bin') if carried else r
            pos=current(data,oid,item['t_k'],role,'POSITION')
            pos=pos if matches_position(pos,item) else None
            window=position_window(item['plan'],role)
            rows.append(dict(current=True,t_k=item['t_k'],role=role,finality=item['finality'] if carried else r['finality'] if active else item['finality'],
                    outcome='carried' if carried else numbers.get('outcome',item['outcome'] or 'waiting_data'),carried_from=carried,TS_g2=numbers.get('TS_g2'),
                    flux=numbers.get('photon_flux'),UL95=numbers.get('ul95_profile'),livetime=numbers.get('livetime'),
                    qc=numbers.get('fit_qc',{}).get('status'),qc_reason=qc_reason(numbers.get('fit_qc',{})),
                    free_qc=numbers.get('free_fit_qc',{}).get('status'),free_qc_reason=qc_reason(numbers.get('free_fit_qc',{})),
                    display=numbers.get('display'),recipe=item['plan']['windows'][role]['recipe']['name'],
                    validation=item['plan']['windows'][role]['recipe']['validation'],revision=own['revision'] if active and own else None,
                    generated_utc=own['generated_utc'] if active and own else None,record_path=r['record_path'] if active else None,
                    carried_revision=r['revision'] if carried else None,carried_record=r['record_path'] if carried else None,
                    window_start_s=window['start_s'],window_stop_s=window['stop_s'],
                    position_record_path=pos['record_path'] if pos else None,
                    position_page=os.path.relpath(Path(pos['record_path']).with_name('index.html'),event_root(data,oid)) if pos else None,
                    TS_free=numbers.get('TS_free'),gamma=numbers.get('gamma'),gamma_err=numbers.get('gamma_err'),
                    neighbour_warnings=numbers.get('neighbour_warnings'),neighbour_check=numbers.get('neighbour_check'),
                    sun_min_deg=numbers.get('sun_min_deg'),sun_mean_deg=numbers.get('sun_mean_deg'),sun_warning=numbers.get('sun_warning'),
                    moon_min_deg=numbers.get('moon_min_deg'),moon_mean_deg=numbers.get('moon_mean_deg'),moon_warning=numbers.get('moon_warning'),
                    sun_cut_deg=numbers.get('sun_cut_deg'),sun_cut_livetime_s=numbers.get('sun_cut_livetime_s'),
                    sun_cut_fraction=numbers.get('sun_cut_fraction'),sun_cut_note=(
                        f"Times with the Sun within {numbers['sun_cut_deg']:g}° of the target were removed ({100*numbers['sun_cut_fraction']:.2f}% of the window's good time)."
                        if numbers.get('sun_cut_livetime_s',0)>0 else None)))
    current_rows=list(rows)
    for row in current_rows:
        base=event_root(data,oid)/f'{row["t_k"]}_{row["role"]}'/'SUMMARY'
        for path in sorted(base.glob('r*/record.json')):
            if str(path)==row.get('record_path'):continue
            old=json.loads(path.read_text());n=old['numbers']
            rows.append(dict(current=False,t_k=old['t_k'],role=old['role'],
                finality='SUPERSEDED',
                outcome=old['outcome'],TS_g2=n.get('TS_g2'),flux=n.get('photon_flux'),UL95=n.get('ul95_profile'),
                livetime=n.get('livetime'),qc=n.get('fit_qc',{}).get('status'),qc_reason=qc_reason(n.get('fit_qc',{})),display=n.get('display'),recipe=old['interval']['recipe']['name'],
                TS_free=n.get('TS_free'),gamma=n.get('gamma'),gamma_err=n.get('gamma_err'),
                free_qc=n.get('free_fit_qc',{}).get('status'),free_qc_reason=qc_reason(n.get('free_fit_qc',{})),
                neighbour_warnings=n.get('neighbour_warnings'),neighbour_check=n.get('neighbour_check'),
                moon_min_deg=n.get('moon_min_deg'),moon_mean_deg=n.get('moon_mean_deg'),moon_warning=n.get('moon_warning'),
                validation=old['interval']['recipe']['validation'],revision=old['revision'],generated_utc=old['generated_utc'],record_path=str(path)))
    return sorted(rows,key=lambda r:(r['t_k'],r['role'],not r['current'],r.get('revision') or 0)),len(exposed)


def anchor_revision(state,oid):
    return (state.anchor(oid) or {}).get('revision')


def position_page(record):
    """Local per-revision page; regeneration never edits the immutable record."""
    base=Path(record['record_path']).parent
    w=record.get('window') or position_window(record['plan'],record['role'])
    label=f"{w['kind']} [{w['start_s']:g}, {w['stop_s']:g}] s since T0"
    lines=['<!doctype html><meta charset="utf-8"><title>POSITION '+escape(label)+'</title>',
           '<h1>TS map: '+escape(record['event'].get('name',record['event']['orcus_id']))+'</h1>',
           '<p>'+escape(label)+f"; MET [{w['met_start']:.9f}, {w['met_stop']:.9f}]</p>",
           '<p>'+escape(record['finality'])+f" · revision {record['revision']} · generated "+escape(record['generated_utc'])+'</p>',
           '<p><a href="record.json">Record, window and provenance (JSON)</a></p>',
           '<p>Method: Fermitools gttsmap, 51 × 51 pixels at 0.1°, with dropout repair; TS uses a free index.</p>']
    for f in record['files']:
        link=escape(os.path.relpath(f['path'],base),quote=True)
        lines.append('<p><a href="'+link+'">'+escape(Path(f['path']).name)+'</a></p>')
        if str(f['path']).endswith('.png'): lines.append('<img style="max-width:900px" src="'+link+'" alt="TS map '+escape(label)+'">')
    lines.append('<table>'+''.join('<tr><th>'+escape(str(k))+'</th><td>'+escape(str(v))+'</td></tr>'
                                  for k,v in record['numbers'].items() if not isinstance(v,(dict,list)))+'</table>')
    lines.append('<h2>Provenance</h2><pre>'+escape(json.dumps(dict(recipe=record['interval']['recipe'],
                 code=record['code'],inputs=record['inputs']),indent=2))+'</pre>')
    atomic_text(base/'index.html','\n'.join(lines))
    return str(base/'index.html')


def render(data,state,oid,*,plot=True):
    reconcile_pointers(data,state,oid)
    rows,k = history(data,state,oid)
    base = event_root(data,oid); base.mkdir(parents=True,exist_ok=True)
    anchor = state.anchor(oid)
    write_json(base/'history.json',path_tree(data,dict(rows=rows,trials_note=f'not trial-calibrated; K = {k}',anchor=anchor),relative=True))
    with (base/'lightcurve.csv').open('w',newline='') as f:
        keys = [x for x in rows[0] if x!='record_path'] if rows else ['t_k']
        writer = csv.DictWriter(f,fieldnames=keys);writer.writeheader()
        writer.writerows(path_tree(data,{key:r.get(key) for key in keys},relative=True) for r in rows if r['role']=='bin' and r['current'])
    if plot and any((r.get('flux') or r.get('UL95')) for r in rows if r['role']=='bin' and r['current']):
        from engine.product_render import pyplot
        plt = pyplot(); fig,ax = plt.subplots(figsize=(8,5),layout='constrained')
        for r in rows:
            if r['role']!='bin' or not r['current']: continue
            if r.get('qc')!='PASS' or r['outcome']=='fit_failed': continue
            point = flux_point(dict(TS_g2=r['TS_g2'],fit_qc={'status':r['qc']},outcome=r['outcome']))
            y = r['flux'] if point else r['UL95']
            if y and y>0:
                artist,=ax.plot(r['t_k'],y,'o' if point else 'v',color='#0072b2')
                if point and r.get('position_page'): artist.set_url(r['position_page'])
        ax.set(xscale='log',yscale='log',xlabel='Checkpoint since T0 (s)',ylabel=r'$F\ [\mathrm{ph\ cm^{-2}\ s^{-1}}]$')
        ax.set_title(f'R5 measurements; not trial-calibrated (K = {k})',fontsize=14)
        for ext in ('png','pdf','svg'): fig.savefig(base/('lightcurve.'+ext),bbox_inches='tight',dpi=300)
        plt.close(fig)
    def cell(value): return escape('—' if value is None else str(value))
    headers = ('t_k','role','window_start_s','window_stop_s','position_page','finality','outcome','qc','qc_reason','free_qc','free_qc_reason','TS_g2','TS_free','gamma','gamma_err','flux','UL95','livetime','sun_min_deg','sun_mean_deg','sun_warning','sun_cut_note','moon_min_deg','moon_mean_deg','moon_warning','neighbour_warnings','recipe','validation','revision','generated_utc')
    lines = ['<!doctype html><meta charset="utf-8"><title>R5 '+escape(oid)+'</title>',
             '<style>body{font:16px serif;margin:2em}table{border-collapse:collapse}td,th{padding:.4em;border:1px solid #aaa}img{max-width:800px}</style>',
             '<h1>R5 '+escape(oid)+'</h1>',f'<p>not trial-calibrated; K = {k}</p>',
             '<p><a href="history.json">History JSON and merge map</a> · <a href="lightcurve.csv">Light curve CSV</a></p>']
    if (base/'lightcurve.svg').exists():
        lines.append('<object type="image/svg+xml" data="lightcurve.svg" aria-label="R5 per-bin measurements; flux points link to TS maps"></object>')
    elif (base/'lightcurve.png').exists(): lines.append('<img src="lightcurve.png" alt="R5 per-bin measurements">')
    for item in state.items(orcus_id=oid):
        for role in ('bin','cum'):
            r=current(data,oid,item['t_k'],role,'POSITION')
            if not matches_position(r,item): continue
            page=position_page(r);w=r.get('window') or position_window(r['plan'],role)
            label=f"{w['kind']} [{w['start_s']:g}, {w['stop_s']:g}] s since T0"
            lines.append('<p>POSITION '+escape(label)+': <a href="'+escape(os.path.relpath(page,base),quote=True)+'">TS map</a></p>')
    for p in sorted((base/'current').glob('*.json')):
        ptr = json.loads(p.read_text())
        if not ptr.get('record_path'):continue
        r = path_tree(data,json.loads(resolve_path(data,ptr['record_path']).read_text()))
        lines.append('<p>'+escape(p.stem)+f' at {ptr["t_k"]} s: <a href="'+os.path.relpath(r['record_path'],base)+'">record</a></p>')
        for f in r['files']:
            if f['path'].endswith('.png'): lines.append('<img src="'+os.path.relpath(f['path'],base)+'" alt="'+escape(p.stem)+'">')
    lines.append('<table><tr>'+''.join('<th>'+h+'</th>' for h in headers)+'</tr>')
    for r in rows:
        shown = {**r,'outcome':'not in LAT view' if r['outcome']=='no_exposure' else (f"carried from {r['carried_from']} s" if r['outcome']=='carried' else r['outcome'])}
        if r['outcome']=='excluded_sun': shown['outcome']='excluded: Sun'
        if r.get('qc')=='FAIL':
            for key in ('TS_g2','TS_free','gamma','gamma_err','flux','UL95'): shown[key]='QC_FAIL (diagnostic)'
        elif r.get('display')=='UL above grid': shown['UL95']='UL above grid'
        if r.get('free_qc')=='FAIL':
            for key in ('TS_free','gamma','gamma_err'): shown[key]='QC_FAIL (diagnostic)'
        def table_cell(h):
            link=r.get('position_page')
            if link and (h=='position_page' or (h=='flux' and r['role']=='bin' and
                    flux_point(dict(TS_g2=r['TS_g2'],fit_qc={'status':r['qc']},outcome=r['outcome'])))):
                return '<a href="'+escape(link,quote=True)+'">'+('TS map' if h=='position_page' else cell(shown.get(h)))+'</a>'
            return cell(shown.get(h))
        lines.append('<tr>'+''.join('<td>'+table_cell(h)+'</td>' for h in headers)+'</tr>')
    lines.append('</table><p>Generated '+utcnow()+'</p>')
    atomic_text(base/'index.html','\n'.join(lines))
    return str(base/'index.html')
