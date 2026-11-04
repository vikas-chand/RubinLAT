"""Offline CLI footprints on independent APFS clones of the live operational root."""
from pathlib import Path
import contextlib,io,json,os,subprocess,sys,hashlib,sqlite3
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
LIVE=ROOT/'RubinLAT_data';BASE=LIVE/'test_tmp_phase3/round6_replay/footprints'
from engine.product_store import file_record
from engine.pipeline_common import write_json
from engine.rubinlat_orcus import main
import requests,socket
def no_socket(*a,**kw):raise RuntimeError('Offline footprint: socket blocked')
socket.create_connection=socket.socket.connect=socket.socket.connect_ex=no_socket
calls=[]
def blocked(method,url,**kwargs):
    calls.append(dict(method=method,url=url,params=kwargs.get('params'),blocked=True))
    raise requests.ConnectionError('Offline footprint: network blocked')
requests.sessions.Session.request=lambda self,method,url,**kw:blocked(method,url,**kw)
import engine.orcus as orcus
# Skip only the backoff in this offline probe; every attempted GET is recorded.
original_init=orcus.OrcusClient.__init__
def client_init(self,*a,**kw):kw['sleep']=lambda s:None;original_init(self,*a,**kw)
orcus.OrcusClient.__init__=client_init
os.environ.update(ORCUS_TOKEN='offline-footprint-placeholder',RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]')
index=Path(subprocess.check_output(['git','--no-optional-locks','rev-parse','--git-path','index'],cwd=ROOT,text=True).strip())
if not index.is_absolute():index=ROOT/index
index_before=file_record(index);index_stat=index.stat().st_mtime_ns

def tree(root):
    return {str(p.relative_to(root)):dict(sha256=file_record(p)['sha256'],bytes=p.stat().st_size)
            for p in root.rglob('*') if p.is_file()}


# Python records atomic/log writes; connection-boundary snapshots additionally
# observe WAL/SHM writes performed inside SQLite's C implementation.
watched=None;file_io=[];sqlite_changes=[];last_sqlite={}
def audit_hook(event,args):
    if watched is None:return
    if event=='open':
        path,mode,flags=args
        if not isinstance(path,(str,bytes,os.PathLike)):return
        if not flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):return
        paths=[os.fsdecode(path)]
    elif event in ('os.rename','os.remove','os.rmdir','os.mkdir'):
        paths=[os.fsdecode(x) for x in args[:2 if event=='os.rename' else 1] if isinstance(x,(str,bytes,os.PathLike))]
    else:return
    owned=[str(Path(x).absolute().relative_to(watched)) for x in paths if Path(x).absolute().is_relative_to(watched)]
    if owned:file_io.append(dict(event=event,paths=owned))
sys.addaudithook(audit_hook)

def observe_sqlite(operation):
    global last_sqlite
    if watched is None:return
    now={str(p.relative_to(watched)):dict(sha256=file_record(p)['sha256'],bytes=p.stat().st_size)
         for p in (watched/'state').glob('ledger.sqlite3*') if p.is_file()}
    for path in sorted(set(last_sqlite)|set(now)):
        if last_sqlite.get(path)==now.get(path):continue
        action='created' if path not in last_sqlite else 'deleted' if path not in now else 'modified'
        sqlite_changes.append(dict(operation=operation,action=action,path=path,before=last_sqlite.get(path),after=now.get(path)))
    last_sqlite=now

original_connect=sqlite3.connect
def tracked_connect(*a,**kw):
    base=kw.get('factory',sqlite3.Connection)
    class Tracked(base):
        def execute(self,*a,**kw):
            try:return super().execute(*a,**kw)
            finally:observe_sqlite('execute')
        def executescript(self,*a,**kw):
            try:return super().executescript(*a,**kw)
            finally:observe_sqlite('executescript')
        def commit(self):
            try:return super().commit()
            finally:observe_sqlite('commit')
        def close(self):
            try:return super().close()
            finally:observe_sqlite('close')
        def __exit__(self,*a):
            try:return super().__exit__(*a)
            finally:observe_sqlite('context exit')
    kw['factory']=Tracked
    value=original_connect(*a,**kw);observe_sqlite('connect');return value
sqlite3.connect=tracked_connect

def main_probe():
    global watched,last_sqlite
    if BASE.exists():raise RuntimeError('fresh footprint roots required')
    BASE.mkdir(parents=True);results={}
    # No test roots are part of the live operational root. This also prevents
    # recursively copying the destination. Every other live entry is cloned.
    included=[p for p in LIVE.iterdir() if not p.name.startswith('test_tmp') and p.name!='.env']
    for label,args in [('dry_run',['schedule','--dry-run','--live']),('schedule',['schedule','--live']),
                       ('daemon',['daemon','--once','--live'])]:
        root=BASE/label;root.mkdir()
        for source in included:subprocess.run(['/bin/cp','-cRp',str(source),str(root/source.name)],check=True)
        os.environ['RUBINLAT_DATA']=str(root);os.environ['RUBINLAT_FSSC_RATE_STATE']=str(root/'state/host_quota.json')
        before=tree(root);calls.clear();stdout=io.StringIO()
        watched=root.resolve();file_io.clear();sqlite_changes.clear()
        last_sqlite={p:info for p,info in before.items() if p.startswith('state/ledger.sqlite3')}
        with contextlib.redirect_stdout(stdout):exit_code=main(args)
        observe_sqlite('command complete');watched=None
        after=tree(root)
        results[label]=dict(argv=args,data=str(root),exit_code=exit_code,
            created=sorted(set(after)-set(before)),deleted=sorted(set(before)-set(after)),
            modified=sorted(p for p in set(before)&set(after) if before[p]!=after[p]),
            network_calls=list(calls),file_io=list(file_io),sqlite_file_changes=list(sqlite_changes),output=json.loads(stdout.getvalue()) if stdout.getvalue().strip() else None)
        write_json(LIVE/'test_tmp_phase3/round6_replay/footprint.json',dict(commands=results))
        print(label,'created',results[label]['created'],'modified',results[label]['modified'],'deleted',results[label]['deleted'],flush=True)
    assert not any(results['dry_run'][k] for k in ('created','modified','deleted','network_calls'))
    final=dict(commands=results,included_live_entries=[p.name for p in included],
        excluded='test_tmp* (scratch trees), .env (prohibited and absent)',
        git_index_unchanged=file_record(index)==index_before and index.stat().st_mtime_ns==index_stat,
        live_ledger_sha256=file_record(LIVE/'state/ledger.sqlite3')['sha256'],
        transient_files='Exact Python write/rename/unlink paths are in each command file_io; SQLite C-level sidecar changes are observed at connection/statement/commit/close boundaries in sqlite_file_changes. before/after inventory covers durable files. Dry-run uses immutable mode for the empty live WAL.')
    assert final['git_index_unchanged']
    write_json(LIVE/'test_tmp_phase3/round6_replay/footprint.json',final)

if __name__=='__main__':main_probe()
