"""Exercise live checkpoint claims on a fresh APFS clone, without acquisition."""
from pathlib import Path
import os,sys,json,sqlite3,subprocess,hashlib,collections,copy
V=Path(__file__).resolve().parents[1];W=V.parents[2];D=V/'live_clone';LIVE=W/'RubinLAT_data'
os.environ.update(RUBINLAT_DATA=str(D),RUBINLAT_ENV_FILE=str(V/'absent.env'),RUBINLAT_FSSC_RATE_STATE=str(D/'quota.json'),RUBINLAT_FGL='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit')
sys.path.insert(0,str(W))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def snapshot():
    with sqlite3.connect(str(D/'state/ledger.sqlite3')) as db:
        tables=[r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
        return {n:[list(r) for r in db.execute('SELECT * FROM "'+n+'" ORDER BY rowid')] for n in tables}
def main():
    assert not D.exists();D.mkdir()
    for p in LIVE.iterdir():
        if not p.name.startswith('test_tmp') and p.name!='.env':subprocess.run(['/bin/cp','-cRp',str(p),str(D/p.name)],check=True)
    initial_sha=sha(D/'state/ledger.sqlite3');initial=snapshot()
    from engine.r5_state import R5State
    from engine.r5_daemon import refresh_code
    from engine.r5_runner import R5Runner
    state=R5State(D);before={x['id']:x for x in state.items()}
    waiting={i:x for i,x in before.items() if x['state']=='waiting_data'}
    refresh_count=refresh_code(state,now=0,stamp={'dep_set_sha':'independent-round10-verification'})
    after_refresh=snapshot();assert initial==after_refresh
    class BoundaryReached(BaseException):pass
    captured=[]
    class ObserveFetch:
        def fetch(self,item,*args):captured.append(copy.deepcopy(item));raise BoundaryReached
    class NoAgent:
        def tick(self):pass
        def open(self,*args,**kwargs):raise AssertionError('No agent invocation')
    now=max(x['retry_at'] or 0 for x in waiting.values())+400*86400
    state.ready(now)
    runner=R5Runner(W,state,stages=ObserveFetch(),autofix=NoAgent(),clock=lambda:now,lock_path=D/'state/fermitools.lock')
    seen=[]
    while True:
        item=state.claim(exclude=seen)
        if item is None:break
        try:runner.one(item)
        except BoundaryReached:pass
        assert captured[-1]['id']==item['id']
        seen.append(item['id'])
        # Restore just the harness's scheduling/claim mutations; retain replan.
        old=before[item['id']]
        with state.connect() as db:db.execute('UPDATE r5_items SET state=?,updated_at=? WHERE id=?',(old['state'],old['updated_at'],item['id']))
        if len(seen)%200==0:
            with (V/'WORK_STATE.txt').open('a') as f:f.write(f'V4: {len(seen)} checkpoints claimed on fresh copy; acquisition boundary only.\n')
            print('claims',len(seen),flush=True)
    after={x['id']:x for x in state.items()};final=snapshot()
    unchanged_fields=all({k:v for k,v in a.items() if k!='plan'}=={k:v for k,v in after[i].items() if k!='plan'} for i,a in before.items())
    other_tables=all(initial[t]==final[t] for t in initial if t not in ('r5_items','r5_plan_revisions'))
    counts={role:dict(collections.Counter(x['plan']['windows'][role]['recipe']['name'] for x in captured)) for role in ('cum','bin')}
    payload=dict(plans=[dict(id=x['id'],before=before[x['id']]['plan'],after=x['plan']) for x in captured])
    (V/'claimed_plans.json').write_text(json.dumps(payload,indent=2)+'\n')
    out=dict(initial_copy_sha=initial_sha,live_sha=sha(LIVE/'state/ledger.sqlite3'),waiting=len(waiting),claims=len(captured),ids_match=set(seen)==set(waiting),counts=counts,refresh_code_reruns=refresh_count,refresh_changes_no_tables=initial==after_refresh,rerun_pending_sum=sum(x['rerun_pending'] for x in after.values()),attempts_sum=sum(x['attempts'] for x in after.values()),nonplan_fields_unchanged=unchanged_fields,other_tables_unchanged=other_tables,changed_plans=sum(before[i]['plan']!=x['plan'] for i,x in after.items()),plan_revision_rows_added=len(final['r5_plan_revisions'])-len(initial['r5_plan_revisions']),merged_checkpoints_unchanged=sum(a['outcome']=='merged' and a==after[i] for i,a in before.items()))
    (V/'live_verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
