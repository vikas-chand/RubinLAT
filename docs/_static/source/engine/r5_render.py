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


def applicable_position(data,oid,item,role,record):
    """Only link a map belonging to the current measurement, including revisions."""
    if not matches_position(record,item):return False
    summary=current(data,oid,item['t_k'],role)
    if role=='bin' and (not matches_plan(summary,item) or not flux_point(summary['numbers'])):return False
    if matches_plan(summary,item):return record.get('science_digest')==summary.get('science_digest')
    # Bracket-merged cumulative maps and explicit unavailable windows have no fit.
    return role=='cum'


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
            pos=pos if applicable_position(data,oid,item,role,pos) else None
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


def position_page(record,*,event_base=None,files=(),site=None):
    """A revision page describes its stored map, while navigation leads to current pages."""
    from engine.product_render import (record_header,record_revision,related_pages,notices,product_content,
        downloads_section,about_links,html_page,docs_page)
    base=Path(record['record_path']).parent
    event_base=Path(event_base or base.parents[2]);site=Path(site or event_base.parent.parent/'site')
    docs=docs_page(site);event=record['event'];w=record.get('window') or position_window(record['plan'],record['role'])
    label=f"{w['kind']} [{w['start_s']:g}, {w['stop_s']:g}] s since T0"
    page=base/'index.html'
    version=record_revision([record])
    body=record_header(event,[record],version=version)+related_pages(event,event_base,page,site/'index.html')
    body+=notices([dict(record['numbers'],window_start_s=w['start_s'],window_stop_s=w['stop_s'])],event)
    body+='<p>'+escape(label)+f"; MET [{w['met_start']:.9f}, {w['met_stop']:.9f}]</p>"
    body+=product_content('POSITION',[record],page,event_base,event,[])
    body+=downloads_section(page,files)+about_links(page,docs)
    html_page(page,event.get('name',event['orcus_id'])+' | TS map · '+label,body,version['revision'])
    return str(page)


def render(data,state,oid,*,plot=True,update_index=True,site=None):
    # Selection is read-only. Never reconcile pointers or alter a stored record here.
    from engine.product_render import render_event_pages,build_index,table
    from engine.product_store import sha256
    rows,k=history(data,state,oid)
    base=event_root(data,oid);base.mkdir(parents=True,exist_ok=True)
    anchor=state.anchor(oid)
    write_json(base/'history.json',path_tree(data,dict(rows=rows,trials_note=f'not trial-calibrated; K = {k}',anchor=anchor),relative=True))
    with (base/'lightcurve.csv').open('w',newline='') as f:
        keys=[x for x in rows[0] if x!='record_path'] if rows else ['t_k']
        writer=csv.DictWriter(f,fieldnames=keys);writer.writeheader()
        writer.writerows(path_tree(data,{key:r.get(key) for key in keys},relative=True) for r in rows if r['role']=='bin' and r['current'])
    records=[]
    for item in state.items(orcus_id=oid):
        for role in ('bin','cum'):
            for product in ('SUMMARY','POSITION','SPECTRUM','IMAGE'):
                r=current(data,oid,item['t_k'],role,product)
                if (applicable_position(data,oid,item,role,r) if product=='POSITION' else matches_plan(r,item)):records.append(r)
    event=dict(next((r['event'] for r in records),{'name':oid,'orcus_id':oid}))
    snapshot=next((s['payload'] for s in state.snapshots() if s['orcus_id']==oid),{})
    event.setdefault('name',snapshot.get('name') or oid)
    event.setdefault('class',snapshot.get('classification'))
    event.setdefault('meta',snapshot.get('meta',{}))
    bins=[r for r in rows if r['role']=='bin' and r['current'] and r['outcome'] not in ('merged','not_applicable')]
    extra=f'<p>not trial-calibrated; K = {k}</p><p><a href="history.json">History JSON and merge map</a> · <a href="lightcurve.csv">Light curve CSV</a></p>'
    for r in records:
        if r['product']=='POSITION':
            w=r.get('window') or position_window(r['plan'],r['role'])
            label=f"{w['kind']} [{w['start_s']:g}, {w['stop_s']:g}] s since T0"
            extra+='<p>POSITION '+escape(label)+': <a href="'+escape(os.path.relpath(Path(r['record_path']).with_name('index.html'),base),quote=True)+'">TS map</a></p>'
    # Retain the diagnostic history, but mask failed scientific values in the page.
    shown=[]
    for r in rows:
        x={**r}
        if r['outcome']=='no_exposure':x['outcome']='not in LAT view'
        if r['outcome']=='excluded_sun':x['outcome']='excluded: Sun'
        if r.get('qc')=='FAIL':
            for key in ('TS_g2','TS_free','gamma','gamma_err','flux','UL95'):x[key]='QC_FAIL (diagnostic)'
        if r.get('free_qc')=='FAIL':
            for key in ('TS_free','gamma','gamma_err'):x[key]='QC_FAIL (diagnostic)'
        if r.get('display')=='UL above grid':x['UL95']='UL above grid'
        shown.append(x)
    extra+='<details><summary>Measurement history and diagnostics</summary>'+table([{k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in row.items()} for row in shown])+'</details>'
    render_event_pages(data,event,base,records,rows=bins,extra=extra,plot=plot,site=site)
    # Bundle membership is already fixed before adding presentation-only HTML pages.
    manifest=json.loads((base/'downloads.json').read_text())
    files=[(base/name,sha256(base/name)) for name in ('products.tar.gz','products.zip','downloads.json')]
    files += [(base/m['name'],m['sha256']) for m in manifest if not m['name'].startswith('external/')]
    for path in base.glob('*_*/POSITION/r*/record.json'):
        r=path_tree(data,json.loads(path.read_text()))
        position_page(r,event_base=base,files=files,site=site)
    if update_index:build_index(data,site)
    return str(base/'index.html')
