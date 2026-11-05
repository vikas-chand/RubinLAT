"""Versioned product records, provenance and owned-file retention."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import math
import os
import platform
import re
import shlex
import shutil
import sys
import uuid
import xml.etree.ElementTree as ET
from engine.pipeline_common import atomic_text, write_json, utcnow, git, file_lock, append_jsonl

PRODUCTS=('SUMMARY','IMAGE','POSITION','LIGHTCURVE','SPECTRUM','FLASH','COINCIDENCES','DATA')


def clean(value):
    """Strict JSON values, including explicit nulls for failed numerical results."""
    if isinstance(value,dict):return {str(k):clean(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [clean(v) for v in value]
    if hasattr(value,'item'):return clean(value.item())
    if isinstance(value,float) and not math.isfinite(value):return None
    return value


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()


def digest(value): return hashlib.sha256(canonical(value)).hexdigest()


def sha256(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda:f.read(4*1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def file_record(path,role=None):
    p=Path(path).absolute()
    return dict(role=role or p.name,path=str(p),sha256=sha256(p),bytes=p.stat().st_size)


def slug(name):
    s=re.sub(r'[^A-Za-z0-9_.-]','',str(name))
    if not s or s in ('.','..'): raise ValueError('Empty/unsafe event name')
    return s


def code_stamp(repo):
    repo=Path(repo)
    files={str(p.relative_to(repo)):sha256(p) for p in sorted((repo/'engine').rglob('*.py'))}
    diff=git(repo,'diff','HEAD','--binary')
    return dict(git_commit=git(repo,'rev-parse','HEAD'),tree_dirty=bool(git(repo,'status','--porcelain')),
                diff_sha256=digest(dict(tracked_diff=diff,source_files=files)),
                dep_set_sha=digest(files),driver_sha=files.get('engine/products.py'),source_files=files,
                exec_set_sha=None,exec_set_status='NOT_VALIDATED: function-level execution tracing deferred')


def environment(wd,repo):
    import importlib.metadata
    versions={}
    for n in ('numpy','astropy','pyerfa'):
        try: versions[n]=importlib.metadata.version(n)
        except importlib.metadata.PackageNotFoundError: versions[n]='unavailable'
    prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix))
    fd=prefix/'share/fermitools'
    tool=[]
    for p in sorted((prefix/'conda-meta').glob('fermitools*.json')):
        d=json.loads(p.read_text());tool.append(dict(name=d['name'],version=d['version'],build=d['build'],manifest=file_record(p)))
    cal=[]
    for pat in ('**/irf_index.fits','**/caldb.indx','**/*P8R3_SOURCE_V3*.fits'):
        cal.extend(file_record(p) for p in sorted((fd/'data/caldb').glob(pat)))
    templates=[]
    model=Path(wd)/'model.xml'
    if model.exists():
        for node in ET.parse(model).iter():
            if node.get('file'):
                p=Path(os.path.expandvars(node.get('file')))
                templates.append(file_record(p) if p.is_file() else dict(path=str(p),status='missing'))
    catalog=Path(os.environ.get('RUBINLAT_FGL',Path(repo)/'RubinLAT_data/catalogs/gll_psc_v35.fit'))
    return dict(python=sys.version.split()[0],platform=platform.platform(),packages=versions,
                fermitools=tool,irf='P8R3_SOURCE_V3',caldb=cal,diffuse=templates,
                catalog=dict(version='4FGL-DR4 (cached model declaration; original file identity unverified)',
                             file=file_record(catalog) if catalog.exists() else dict(path=str(catalog),status='unavailable')),
                conda_lock=file_record(Path(repo)/'env/threeML.conda-explicit.lock'),
                RUBINLAT_DATA=str(Path(os.environ.get('RUBINLAT_DATA',Path(repo)/'RubinLAT_data')).resolve()),
                RUBINLAT_FGL=str(catalog.resolve()))


def maturity(coverage=None,stop=None,*,evidence=None):
    """Old observation dates do not imply FINAL. Evidence must establish all gates."""
    if evidence is not None:
        from engine.r5_maturity import maturity as r5_maturity
        return r5_maturity(evidence,stop)
    evidence = coverage or {}
    if min(evidence.get('ft1_horizon',-1),evidence.get('ft2_horizon',-1))<stop:
        return 'WAITING_DATA'
    required=stop+72*3600
    if (min(evidence['ft1_horizon'],evidence['ft2_horizon'])>=required
        and evidence.get('ft2_refetched_met',-1)>=required and evidence.get('snapshot_met',-1)>=required):
        return 'FINAL'
    return 'PROVISIONAL'


def validate_record(r):
    required={'schema_version','event','product','revision','created_utc','content_sha256','status',
              'finality','parameters','numbers','method','files','provenance'}
    if required-set(r): raise ValueError('Missing product fields: '+str(required-set(r)))
    if r['product'] not in PRODUCTS or r['revision']<1: raise ValueError('Invalid product identity')
    if r['finality'] not in ('FINAL','PROVISIONAL','WAITING_DATA'): raise ValueError('Invalid finality')
    if 'T' not in r['created_utc']: raise ValueError('UTC must be a full instant')
    canonical(r)
    for f in r['files']:
        if len(f['sha256'])!=64 or f['bytes']<0: raise ValueError('Invalid file hash')
    return r


def publish(data,event,product,*,numbers,method,parameters,inputs,files,stamp,env,
            status='built',finality='PROVISIONAL',limitations=(),started=None):
    data=Path(data);base=data/'products'/slug(event['name'])/product
    base.mkdir(parents=True,exist_ok=True)
    # Stable scientific content + output BYTES + code/environment; UUID/clock excluded.
    filekeys=[{k:f[k] for k in ('role','sha256','bytes')} for f in files]
    inputkeys=[{k:f[k] for k in ('role','sha256','bytes')} for f in inputs]
    fp=digest(dict(event=event,product=product,numbers=numbers,parameters=parameters,method=method,
                   files=filekeys,inputs=inputkeys,code=stamp['dep_set_sha'],environment=env,
                   status=status,finality=finality,limitations=list(limitations)))
    with file_lock(data/'state/products.lock'):
        current=base/(product+'.json')
        old=json.loads(current.read_text()) if current.exists() else None
        if old and old['content_sha256']==fp: return old
        revisions=[int(p.name[1:]) for p in (base/'revisions').glob('r*') if p.name[1:].isdigit()]
        revision=max(revisions,default=0)+1
        dest=base/'revisions'/f'r{revision}';dest.mkdir(parents=True,exist_ok=False)
        linked=[]
        for f in files:
            src=Path(f['path'])
            if src.suffix in ('.png','.pdf','.csv','.json','.fits','.xml','.txt') and f.get('copy',True):
                target=dest/src.name
                if target.exists():target=dest/(str(len(linked))+'_'+src.name)
                shutil.copyfile(src,target)
                linked.append(file_record(target,f['role']))
            else: linked.append({k:v for k,v in f.items() if k!='copy'})
        now=utcnow()
        prov=dict(record_id=str(uuid.uuid4()),record_type=product,schema_version='1.0',utc=now,
                  identity=dict(object_id=event.get('orcus_id') or event['name'],physical_id=event['name'],
                                episode_id=event.get('t0_met'),logical_id=event['name']+':'+product,
                                revision_fp=fp,attempt_id=str(uuid.uuid4()),plan_sha=digest(parameters)),
                  inputs=inputs,outputs=linked,generator=stamp,environment=env,
                  execution=dict(start_utc=started or now,end_utc=now,host=platform.node(),exit_status=0 if status=='built' else None),
                  parameters=parameters,state=dict(lifecycle=status,finality=finality,validation='NOT_VALIDATED',
                                                  supersedes=old['content_sha256'] if old else None))
        provpath=dest/(product+'.prov.json');write_json(provpath,prov)
        record=dict(schema_version='1.0',event=event,product=product,revision=revision,created_utc=now,
                    content_sha256=fp,status=status,finality=finality,parameters=parameters,numbers=numbers,
                    method=method,limitations=list(limitations),files=linked,provenance=str(provpath))
        validate_record(record)
        write_json(dest/(product+'.json'),record)
        write_json(current,record);write_json(base/(product+'.prov.json'),prov)
        append_jsonl(data/'logs/product_events.jsonl',dict(utc=now,event=event['name'],product=product,
                                                       revision=revision,content_sha256=fp,record_sha256=sha256(current)))
        return record


def current_products(data,event):
    base=Path(data)/'products'/slug(event)
    return {p:json.loads((base/p/(p+'.json')).read_text()) for p in PRODUCTS if (base/p/(p+'.json')).exists()}


def retention(data,run,records,enabled=True):
    """Delete exactly srcmaps.fits, only after published artifacts verify; refuse aliases."""
    data,run=Path(data).resolve(),Path(run).absolute()
    if not enabled: return {'status':'disabled'}
    if run.is_symlink() or not any(run.resolve().is_relative_to(data/root) for root in ('runs','product_work')):
        return {'status':'read_only_reference'}
    path=run/'srcmaps.fits'
    if path.is_symlink(): raise ValueError('Retention refuses symlinked srcmaps')
    manifest=run/'retention_manifest.json'
    if not path.exists(): return json.loads(manifest.read_text()) if manifest.exists() else {'status':'absent'}
    if not records or any(r['status'] not in ('built','not_applicable','pending') for r in records):
        return {'status':'products_incomplete'}
    for r in records:
        for f in r['files']:
            if sha256(f['path'])!=f['sha256']: raise ValueError('Product hash mismatch; retention refused')
    meta=json.loads((run/'prep_meta.json').read_text())
    args=dict(scfile=run/'ft2.fits',expcube=run/'ltcube.fits',cmap=run/'ccube.fits',
              srcmdl=run/'model.xml',bexpmap=run/'bexpmap.fits',outfile=path,
              irfs='P8R3_SOURCE_V3',edisp_bins=meta['edisp_bins'],ptsrc='yes')
    tool_command='gtsrcmaps '+' '.join(shlex.quote(str(k)+'='+str(v)) for k,v in args.items())
    command=' '.join(shlex.quote(str(x)) for x in (sys.executable,'-m','engine.product_science','regenerate-srcmaps',run,'--data-root',data))
    value=dict(schema_version='1.0',utc=utcnow(),file=file_record(path),regenerate_command=command,gtsrcmaps_command=tool_command,
               lock=str(data/'state/fermitools.lock'),product_hashes={r['product']:r['content_sha256'] for r in records},status='pending_deletion')
    write_json(manifest,value)
    path.unlink()
    value['status']='deleted'
    write_json(manifest,value)
    return value
