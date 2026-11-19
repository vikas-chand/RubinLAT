"""Protected immutable per-window R5 products, references and measurement history."""
from pathlib import Path
from html import escape
import csv
import json
import os
import shutil
from engine.pipeline_common import write_json, atomic_text, utcnow, file_lock, ConfigError
from engine.product_store import clean, digest, file_record


PATH_KEYS = frozenset(('path','record_path','run_dir','fit_reference','supersedes','reprepared_from','carried_record','position_record_path'))


def position_window(plan,role):
    w=plan['windows'][role]
    return dict(kind='cumulative' if role=='cum' else 'bin',start_s=w['met_start']-plan['t0_met'],
                stop_s=w['met_stop']-plan['t0_met'],met_start=w['met_start'],met_stop=w['met_stop'])


def resolve_path(data,value):
    p=Path(value)
    if not p.is_absolute(): return Path(data).resolve()/p
    # Read old immutable records after relocation; only known R5 areas rebase.
    for area in ('r5_products','r5_runs','r5_data'):
        if area in p.parts: return Path(data).resolve()/Path(*p.parts[p.parts.index(area):])
    return p


def path_tree(data,value,*,relative=False,key=None):
    if isinstance(value,dict): return {k:path_tree(data,v,relative=relative,key=k) for k,v in value.items()}
    if isinstance(value,list): return [path_tree(data,v,relative=relative,key=key) for v in value]
    if key in PATH_KEYS and isinstance(value,str) and value:
        p=resolve_path(data,value)
        if relative and p.is_relative_to(Path(data).resolve()): return str(p.relative_to(Path(data).resolve()))
        return str(p)
    return value


def save(data,path,value):
    write_json(path,path_tree(data,value,relative=True))


def event_root(data,oid):
    return Path(data)/'r5_products'/digest(str(oid))[:24]


def current(data,oid,tk,role,product='SUMMARY'):
    path = event_root(data,oid)/f'{tk}_{role}'/product/'current.json'
    return path_tree(data,json.loads(path.read_text())) if path.exists() else None


def publish(data,event,plan,role,product,numbers,*,evidence,inputs,science_digest,stamp,
            finality,files=(),fit_reference=None,run_dir=None):
    oid = event['orcus_id']; tk = plan['t_k']
    base = event_root(data,oid)/f'{tk}_{role}'/product
    with file_lock(Path(data)/'state/r5_products.lock'):
        prior = current(data,oid,tk,role,product)
        fp = digest(clean(dict(plan=plan,product=product,numbers=numbers,science_digest=science_digest,
                               finality=finality,files=[f['sha256'] for f in files],
                               **({'window':position_window(plan,role)} if product=='POSITION' else {}))))
        if prior and prior['fingerprint']==fp: return prior
        revision = max([int(p.name[1:]) for p in base.glob('r*') if p.name[1:].isdigit()]+[0])+1
        dest = base/f'r{revision}'; dest.mkdir(parents=True,exist_ok=False)
        linked = []
        for f in files:
            target = dest/Path(f['path']).name
            if target.exists(): target = dest/(str(len(linked))+'_'+target.name)
            shutil.copyfile(f['path'],target); linked.append(file_record(target,f.get('role')))
        r = clean(dict(schema_version='r5.1',event=event,logical_id=f'{oid}:{product}:r5:{tk}:{role}',
                       product=product,t_k=tk,role=role,revision=revision,generated_utc=utcnow(),
                       interval=plan['windows'][role],plan=plan,inputs=inputs,evidence=evidence,
                       science_digest=science_digest,code=stamp,finality=finality,
                       outcome=numbers.get('outcome','ok'),coverage_status=numbers.get('coverage_status','ok'),
                       qc=numbers.get('fit_qc',{}),numbers=numbers,files=linked,fingerprint=fp,
                       fit_reference=fit_reference,run_dir=(None if numbers.get('outcome') in ('no_exposure','excluded_sun') else
                           str(run_dir) if run_dir else (prior or {}).get('run_dir')),
                       supersedes=(prior or {}).get('record_path'),record_path=str(dest/'record.json')))
        if product=='POSITION': r['window']=position_window(plan,role)
        save(data,dest/'record.json',r); save(data,base/'current.json',r)
        if role=='cum':
            pointer = event_root(data,oid)/'current'/f'{product}.json'
            old = path_tree(data,json.loads(pointer.read_text())) if pointer.exists() else None
            if old is None or tk>=old['t_k']:
                save(data,pointer,dict(t_k=tk,record_path=r['record_path'],revision=revision,anchor_revision=plan['anchor_revision']))
            elif prior and old.get('record_path')==prior['record_path']:
                save(data,pointer,dict(old,record_path=r['record_path'],revision=revision))
            elif old.get('record_path') is None:
                save(data,pointer,dict(old,record_path=r['record_path'],revision=revision,carried_from=tk))
        return r


def matches_plan(record,item):
    return (record and item['outcome'] not in ('merged','not_applicable') and
            record['plan']['fingerprint']==item['plan']['fingerprint'])


def matches_position(record,item):
    # A bracket-merged checkpoint may still own a cumulative decade map.
    return (record and item['outcome']!='not_applicable' and
            record['plan']['fingerprint']==item['plan']['fingerprint'])


def reconcile_pointers(data,state,oid):
    items=state.items(orcus_id=oid)
    with file_lock(Path(data)/'state/r5_products.lock'):
        for product in ('SUMMARY','IMAGE','POSITION','SPECTRUM'):
            match=matches_position if product=='POSITION' else matches_plan
            records=[r for i in items if match((r:=current(data,oid,i['t_k'],'cum',product)),i)]
            path=event_root(data,oid)/'current'/f'{product}.json'
            if records:
                r=max(records,key=lambda r:r['t_k'])
                save(data,path,dict(t_k=r['t_k'],record_path=r['record_path'],revision=r['revision'],
                                     anchor_revision=r['plan']['anchor_revision']))
            elif path.exists(): path.unlink()


def retire(data,oid,tk,product,role='cum'):
    with file_lock(Path(data)/'state/r5_products.lock'):
        p=event_root(data,oid)/f'{tk}_{role}'/product/'current.json'
        if p.exists():
            old=json.loads(p.read_text())
            save(data,p.parent/'retired.json',dict(record_path=old['record_path'],reason='product scheduling condition no longer applies',
                                                  finality='SUPERSEDED',utc=utcnow()))
            p.unlink()


def coincidence_info(data,oid):
    """Read the phase-2 product; do not invent an empty successful query."""
    for p in (Path(data)/'products').glob('*/COINCIDENCES/COINCIDENCES.json'):
        r=json.loads(p.read_text())
        if str(r.get('event',{}).get('orcus_id'))==str(oid):
            numbers=r.get('numbers',{})
            if numbers.get('status')!='complete': return None
            # Content only: ignore generation, code, finality and product hashes.
            matches=sorted((dict(m) for m in numbers.get('matches',[])),key=lambda m:digest(m))
            identities=[{'dateobs':m['dateobs']} if m.get('dateobs') else {'id':m.get('id')} for m in matches]
            identities=sorted({digest(i):i for i in identities}.values(),key=digest)
            return dict(matched=bool(matches),identities=[digest(i) for i in identities],
                        fingerprint=digest(dict(matches=identities,window=numbers.get('bracket'))),record_path=str(p))
    return None


def coincidence(data,oid):
    return bool((coincidence_info(data,oid) or {}).get('matched'))


def first_trigger(data,state,oid,tk,current_trigger):
    from engine.r5_policy import compute_trigger
    triggers=[tk] if current_trigger else []
    with state.connect() as db:
        event=db.execute('SELECT coincidence_trigger_tk FROM r5_events WHERE orcus_id=?',(oid,)).fetchone()
        if event and event[0] is not None: triggers.append(event[0])
    for item in state.items(orcus_id=oid):
        if item['t_k']==tk: continue
        records=[current(data,oid,item['t_k'],role) for role in ('cum','bin')]
        if any(matches_plan(r,item) and compute_trigger([r['numbers']]) for r in records):
            triggers.append(item['t_k'])
    return min(triggers) if triggers else None


def promote(data,record,evidence,stamp,*,numbers=None):
    return publish(data,record['event'],record['plan'],record['role'],record['product'],record['numbers'] if numbers is None else numbers,
                   evidence=evidence,inputs=record['inputs'],science_digest=record['science_digest'],stamp=stamp,
                   finality='FINAL',files=record['files'],fit_reference=record['fit_reference'] or record['record_path'],
                   run_dir=record.get('run_dir'))


def carry(data,oid,tk,prior_tk):
    path = event_root(data,oid)/f'{tk}_carry.json'
    write_json(path,dict(t_k=tk,carried_from=prior_tk,outcome='no_exposure',generated_utc=utcnow()))
    with file_lock(Path(data)/'state/r5_products.lock'):
        withdrawn=set()
        for current_path in (event_root(data,oid)/f'{tk}_cum').glob('*/current.json'):
            withdrawn.add(str(resolve_path(data,json.loads(current_path.read_text())['record_path'])))
            current_path.unlink()  # mutable selectors only; every rN record stays intact
        for product in ('SUMMARY','IMAGE'):
            pointer=event_root(data,oid)/'current'/f'{product}.json'
            old=path_tree(data,json.loads(pointer.read_text())) if pointer.exists() else None
            previous=current(data,oid,prior_tk,'cum',product) if prior_tk is not None else None
            if old is None or tk>=old['t_k'] or old.get('record_path') in withdrawn:
                save(data,pointer,dict(t_k=max(tk,(old or {}).get('t_k',0)),carried_from=prior_tk,
                    record_path=(previous or {}).get('record_path'),revision=(previous or {}).get('revision')))


def resolve(data,identifier,label):
    # Explicit r5:<seconds>[:role]; legacy resolution is unchanged by default.
    pieces = label.split(':'); tk = int(pieces[1]); role = pieces[2] if len(pieces)>2 else 'cum'
    r = current(data,identifier,tk,role)
    if not r or not r.get('run_dir'): raise ConfigError('No prepared R5 window for '+identifier+' '+label)
    return r['event'],Path(r['run_dir'])


def history(data,state,oid):
    from engine.r5_render import history as build_history
    return build_history(data,state,oid)


def render(data,state,oid,*,plot=True):
    from engine.r5_render import render as render_page
    return render_page(data,state,oid,plot=plot)


def safe_render(data,state,oid,**kwargs):
    try: return render(data,state,oid,**kwargs)
    except Exception as exc:
        from engine.r5_safety import log
        log(data,'render_failed',orcus_id=oid,error=str(exc))
