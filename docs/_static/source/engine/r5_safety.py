"""Protected disk admission and manifest-driven, confined R5 cleanup."""
from collections import defaultdict
from pathlib import Path
import json
import os
import shutil
import stat
import sys
import errno
import hashlib
import time
from engine.pipeline_common import InfraError, ConfigError, append_jsonl, write_json, utcnow
from engine.product_store import file_record


class DiskLow(InfraError):
    def __init__(self, info):
        self.info = info
        super().__init__('disk_low: '+str(info['free_bytes'])+' bytes free')


def disk_exhausted(exc):
    return (isinstance(exc,OSError) and exc.errno in (errno.ENOSPC,errno.EDQUOT) or
            any(s in str(exc).lower() for s in ('no space left on device','disk quota exceeded')))


def validate_areas(data):
    root=Path(data).resolve()
    for area in ('r5_data','r5_runs'):
        p=root/area
        if p.is_symlink() or (p.exists() and not p.is_dir()):
            raise ConfigError(area+' must be a real directory inside the data root')


def cleanup_sweep(data,state,oid=None,exclude=()):
    # Independent boundaries: a failed raw-data retention cannot block run cleanup.
    # `exclude`: events in flight in parallel workers; their owner sweeps them per item.
    for action in (retain_acquisitions,cleanup_runs):
        try:
            if action is retain_acquisitions and os.environ.get('RUBINLAT_R5_RETAIN_ACQUISITIONS')=='1': continue
            if exclude: action(data,state,oid=oid,exclude=frozenset(exclude))
            else: action(data,state,oid=oid)
        except Exception as exc: log(data,'cleanup_failed',operation=action.__name__,error=str(exc))


def disk_status(data):
    root = Path(data).resolve()
    while not root.exists(): root = root.parent
    try: minimum = float(os.environ.get('RUBINLAT_R5_MIN_FREE_GB', '50'))
    except ValueError: raise ConfigError('RUBINLAT_R5_MIN_FREE_GB must be a nonnegative number') from None
    if not 0 <= minimum < float('inf'): raise ConfigError('Invalid RUBINLAT_R5_MIN_FREE_GB')
    free = shutil.disk_usage(root).free
    return dict(disk_low=free < minimum*1024**3, free_bytes=free, min_free_bytes=int(minimum*1024**3))


def require_space(data):
    info = disk_status(data)
    if info['disk_low']: raise DiskLow(info)
    return info


def log(data, action, **values):
    entry = dict(utc=utcnow(), action=action, **values)
    try: append_jsonl(Path(data)/'logs/r5_cleanup.jsonl', entry)
    except OSError: print('R5 cleanup logging unavailable: '+json.dumps(entry), file=sys.stderr)


def confined(data, owner, path, area):
    """Validate every component; symlinks, including directory symlinks, are refused."""
    root = Path(data).resolve(); base = root/area
    owner = Path(owner).absolute(); path = Path(path)
    if not path.is_absolute(): path = root/path
    path = path.absolute()
    if '..' in path.parts or '..' in owner.parts: raise ValueError('parent traversal refused')
    if not owner.is_relative_to(base) or not path.is_relative_to(owner):
        raise ValueError('path outside acquisition/run ownership: '+str(path))
    for p in (path, *path.parents):
        if p == root: break
        if p.is_symlink(): raise ValueError('symlink refused: '+str(p))
    if not path.resolve().is_relative_to(owner.resolve()) or not owner.resolve().is_relative_to(base):
        raise ValueError('resolved path outside ownership')
    if path.exists() and not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError('not a regular file: '+str(path))
    return path


def resolve_receipt(data, receipt_path, receipt):
    result = dict(receipt)
    for role in ('ph_files','sc_files'):
        result[role] = [str(confined(data, Path(receipt_path).parent, p, 'r5_data')) for p in receipt[role]]
    return result


def relative_receipt(data, receipt):
    result = dict(receipt); root = Path(data).resolve()
    for role in ('ph_files','sc_files'):
        result[role] = [str(Path(p).resolve().relative_to(root)) for p in receipt[role]]
    result['files'] = [dict(f, path=str(Path(f['path']).resolve().relative_to(root))) for f in receipt.get('files',[])]
    return result


def verified_record(record,data=None):
    if not record: return False
    try:
        from engine.r5_products import path_tree
        stored=json.loads(Path(record['record_path']).read_text())
        if (path_tree(data,stored) if data is not None else stored) != record: return False
        return all(Path(f['path']).is_file() and file_record(f['path'])['sha256']==f['sha256']
                   for f in record.get('files',[]))
    except (OSError, ValueError, KeyError): return False


def products_verified(data, item):
    from engine.r5_products import current, matches_plan, matches_position
    records = {}
    for role in ('bin','cum'):
        for product in ('SUMMARY','IMAGE','POSITION','SPECTRUM'):
            record = current(data,item['orcus_id'],item['t_k'],role,product)
            if record:
                if not verified_record(record,data): return False
                match=matches_position if product=='POSITION' else matches_plan
                if match(record,item): records[role,product] = record
    if item['outcome']=='not_applicable': return True
    if item['outcome']=='merged':
        return all(('cum',p) in records for p in (item.get('result') or {}).get('required_products',[]))
    if ('bin','SUMMARY') not in records: return False
    carried = (item.get('result') or {}).get('carried_from')
    if item['outcome']=='no_exposure' and ('cum','SUMMARY') not in records:
        if carried is None: return True
        source=current(data,item['orcus_id'],carried,'cum')
        return (verified_record(source,data) and (source['outcome'] in ('no_exposure','excluded_sun') or
                verified_record(current(data,item['orcus_id'],carried,'cum','IMAGE'),data)))
    if ('cum','SUMMARY') not in records: return False
    if records['cum','SUMMARY']['outcome'] not in ('no_exposure','excluded_sun') and ('cum','IMAGE') not in records: return False
    for p in (item.get('result') or {}).get('required_products',[]):
        role,product=p.split(':',1) if ':' in p else ('cum',p)
        if (role,product) not in records: return False
    return True


def execute_manifest(data, owner, manifest_path, paths, area, **metadata):
    """Write-ahead inventory; replay pending entries even after all raw files vanished."""
    manifest_path = confined(data, owner, manifest_path, area)
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        if manifest.get('status')=='completed': return None
    else:
        inventory = []
        for path in paths:
            p = confined(data, owner, path, area)
            if p.exists(): inventory.append(dict(file_record(p), path=str(p.relative_to(Path(data).resolve()))))
        manifest = dict(metadata, status='pending', files=inventory)
        write_json(manifest_path,manifest)
    # Validate ALL paths before deleting even one. Revalidate immediately before unlink.
    for f in manifest['files']: confined(data,owner,f['path'],area)
    # Invalidate prepared runs first, including manifests made by older code.
    ordered=sorted(manifest['files'],key=lambda f: Path(f['path']).name!='gtmktime.fits')
    for f in ordered:
        p = confined(data,owner,f['path'],area)
        unlink_verified(data,p,f['sha256'])
    manifest['status']='completed'; manifest['completed_utc']=utcnow()
    confined(data,owner,manifest_path,area)
    write_json(manifest_path,manifest)
    return manifest


def unlink_verified(data,path,expected):
    """Walk from a pinned root fd; never resolve a mutable parent at unlink time."""
    parts=Path(path).relative_to(Path(data).resolve()).parts
    fd=os.open(Path(data).resolve(),os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        for component in parts[:-1]:
            child=os.open(component,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd)
            os.close(fd);fd=child
        try: source=os.open(parts[-1],os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd)
        except FileNotFoundError: return
        try:
            before=os.fstat(source)
            if not stat.S_ISREG(before.st_mode): raise ValueError('cleanup requires a regular file')
            h=hashlib.sha256()
            while chunk:=os.read(source,1024*1024): h.update(chunk)
            after=os.stat(parts[-1],dir_fd=fd,follow_symlinks=False)
            if (before.st_dev,before.st_ino)!=(after.st_dev,after.st_ino) or h.hexdigest()!=expected:
                raise ValueError('changed file in cleanup manifest')
            os.unlink(parts[-1],dir_fd=fd)
        finally: os.close(source)
    finally: os.close(fd)


def closed(item, event_status):
    return (event_status != 'held_config' and item['state']=='done' and not item.get('rerun_pending')
            and item['finality']=='FINAL')


def retain_acquisitions(data,state,enabled=True,oid=None,exclude=frozenset()):
    if not enabled: return []
    data=Path(data).resolve(); removed=[]; users=defaultdict(list)
    items=state.items(orcus_id=oid)
    with state.connect() as db: events=dict(db.execute('SELECT orcus_id,status FROM r5_events'))
    # O(items + receipts), with one reference index rather than a scan per receipt.
    for item in items:
        for ref in (item.get('result') or {}).get('acquisitions',[]):
            p=Path(ref); p=p if p.is_absolute() else data/p
            users[str(p)].append(item)
    receipts=[]
    for p in (data/'r5_data').glob('*/acq_*/receipt.json'):
        try:
            confined(data,p.parent,p,'r5_data')
            r=json.loads(p.read_text())
            if exclude and (r.get('orcus_id') is None or r.get('orcus_id') in exclude): continue
            if oid is None or r.get('orcus_id')==oid: receipts.append((p,r))
        except (OSError,ValueError) as exc: log(data,'refused',path=str(p),error=str(exc))
    latest={}
    for p,r in receipts:
        event=r.get('orcus_id')
        if event not in latest or p.parent.name>latest[event].parent.name: latest[event]=p
    for p,r in receipts:
        try:
            manifest=p.parent/'retention_manifest.json'
            if manifest.exists() and json.loads(manifest.read_text()).get('status')=='completed': continue
            if p==latest[r.get('orcus_id')] and not manifest.exists(): continue
            refs=users[str(p)]
            if events.get(r.get('orcus_id'))=='held_config': continue
            if any(not closed(i,events.get(i['orcus_id'])) or not products_verified(data,i) for i in refs): continue
            resolved=resolve_receipt(data,p,r)
            paths=resolved['ph_files']+resolved['sc_files']
            adapter=p.parent/'adapter'
            if adapter.is_symlink(): raise ValueError('symlink adapter refused')
            paths += [x for x in adapter.rglob('*') if not x.is_dir() or x.is_symlink()] if adapter.exists() else []
            result=execute_manifest(data,p.parent,manifest,paths,'r5_data', acquisition=str(p.relative_to(data)),
                      query=r['query'],query_url=r['query_url'],checkpoint_ids=[i['id'] for i in refs])
            if result: removed.append(result)
        except (OSError,ValueError,KeyError) as exc: log(data,'retention_error',path=str(p),error=str(exc))
    # Receipt-less downloads are resumable for six hours. Reclaim abandoned,
    # unreferenced queries with the same confined write-ahead inventory.
    pending_refs={str((data/Path(q['dest'])).resolve()) for i in items
                  if (q:=(i.get('result') or {}).get('pending_query')) and q.get('dest')}
    for p in (data/'r5_data').glob('*/acq_*/pending.json'):
        if (p.parent/'receipt.json').exists() or str(p.parent.resolve()) in pending_refs: continue
        try:
            confined(data,p.parent,p,'r5_data');pending=json.loads(p.read_text())
            if oid is not None and pending.get('orcus_id')!=oid: continue
            if exclude and (pending.get('orcus_id') is None or pending.get('orcus_id') in exclude): continue
            age=time.time()-pending.get('first_submit_wall',p.stat().st_mtime)
            if not pending.get('abandoned') and age<21600: continue
            paths=[f for f in p.parent.rglob('*') if f.is_file() and f.name not in ('pending.json','retention_manifest.json')]
            result=execute_manifest(data,p.parent,p.parent/'retention_manifest.json',paths,'r5_data',
                                    reason='abandoned pending query',query=pending.get('query'),query_url=pending.get('query_url'))
            if result: removed.append(result)
        except (OSError,ValueError) as exc: log(data,'pending_retention_error',path=str(p),error=str(exc))
    return removed


HEAVY = ('srcmaps','bexpmap','expmap','ltcube','ccube','diffrsp','ft2','selected','gtmktime','tsmap','ts_map')


def cleanup_runs(data,state,oid=None,exclude=frozenset()):
    if os.environ.get('RUBINLAT_R5_KEEP_RUN_INTERMEDIATES')=='1': return []
    data=Path(data).resolve(); removed=[]
    from engine.r5_products import current
    for item in state.items(orcus_id=oid):
        if item['state']=='running' or item['orcus_id'] in exclude: continue
        valid=products_verified(data,item)
        active={str(Path(r['run_dir']).resolve()) for role in ('bin','cum')
                if (r:=current(data,item['orcus_id'],item['t_k'],role)) and r.get('run_dir')
                and r['plan']['fingerprint']==item['plan']['fingerprint']}
        root=data/'r5_runs'/str(item['id'])
        for attempt in root.glob('*'):
            if not attempt.is_dir() or attempt.is_symlink(): continue
            for run in attempt.iterdir():
                if not run.is_dir() or run.is_symlink(): continue
                if str(run.resolve()) in active and not valid: continue
                # Unpublished/interrupted preparations and superseded runs are safe to reprepare.
                discard_all=run.name.endswith('_pfiles') or (valid and run.name in ('IMAGE','POSITION','SPECTRUM','bin_POSITION'))
                paths=[p for p in run.rglob('*') if (p.is_file() or p.is_symlink()) and p.name!='run_manifest.json'
                       and (discard_all or (p.suffix.lower() in ('.fits','.fit') and any(p.stem.lower().startswith(k) for k in HEAVY)))]
                if not paths and not (run/'run_manifest.json').exists(): continue
                try:
                    result=execute_manifest(data,run,run/'run_manifest.json',paths,'r5_runs',item_id=item['id'],
                              plan_fingerprint=item['plan']['fingerprint'],regenerate='R5 prepare from acquisition and recorded plan')
                    if result: removed.append(result)
                except (OSError,ValueError) as exc: log(data,'run_cleanup_error',path=str(run),error=str(exc))
    return removed
