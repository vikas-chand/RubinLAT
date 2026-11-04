"""Reproduce the unchanged test's lossy result channel, without editing it."""
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
import sqlite3
import subprocess
import sys

OUT=Path(__file__).resolve().parents[1];W=OUT.parents[2]
sys.path.insert(0,str(W/'code'))
from rubinlat.store import Store,Backpressure

def worker(dbpath,lid,fp,message_file,both_read,ok_written,results):
    store=Store(dbpath,queue_depth_cap=1)
    try:
        try:store.new_attempt(lid,fp);outcome='OK'
        except Backpressure:outcome='BP'
        # Same read/overwrite operation as the test. Force one permissible
        # scheduling interleaving rather than relying on random timing.
        old=Path(message_file).read_text()
        both_read.wait(timeout=15)
        if outcome=='OK':
            Path(message_file).write_text(old+outcome+'\n');ok_written.set()
        else:
            assert ok_written.wait(timeout=15)
            Path(message_file).write_text(old+outcome+'\n')
        results.put(outcome)
    finally:store.close()

if __name__=='__main__':
    root=OUT/'race_diagnosis';root.mkdir()
    failed=OUT/'pytest_set_v2/test_two_process_cap_race0'
    src=sqlite3.connect((failed/'race.db').as_uri()+'?mode=ro',uri=True)
    original_count=src.execute('SELECT count(*) FROM attempts').fetchone()[0]
    lid,fp=src.execute('SELECT logical_id,fingerprint FROM revisions').fetchone()
    db=root/'clone.db';dest=sqlite3.connect(db);src.backup(dest);src.close()
    dest.execute('DELETE FROM attempts');dest.commit();dest.close()
    f=root/'results.txt';f.write_text('')
    ctx=mp.get_context('spawn');barrier=ctx.Barrier(2);written=ctx.Event();q=ctx.Queue()
    workers=[ctx.Process(target=worker,args=(str(db),lid,fp,str(f),barrier,written,q)) for _ in range(2)]
    for p in workers:p.start()
    for p in workers:p.join(timeout=25)
    outcomes=sorted(q.get(timeout=5) for _ in workers)
    with sqlite3.connect(db.as_uri()+'?mode=ro',uri=True) as conn:
        count=conn.execute('SELECT count(*) FROM attempts').fetchone()[0]
    sha=lambda p:hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
    unchanged={name:sha(W/name)==sha(OUT/'round10_snapshot'/name) for name in
               ['code/tests/test_store_scheduler.py','code/rubinlat/store.py']}
    result=dict(original_failed_run=dict(barrier=(failed/'barrier.txt').read_text(),attempts=original_count),
        controlled_reproduction=dict(outcomes=outcomes,exit_codes=[p.exitcode for p in workers],
                                     attempts=count,barrier=f.read_text()),
        unchanged_since_round10=unchanged,
        diagnosis='Two correct transaction outcomes are lost by unsynchronized read_text + write_text in the test; no Round-11 production regression.',
        reproduced=outcomes==['BP','OK'] and all(p.exitcode==0 for p in workers) and count==1 and f.read_text()=='BP\n')
    runs=json.loads((OUT/'test_runs.json').read_text());env=runs[1]['environment']
    focused=[]
    for label,repo in [('current',W),('round10',OUT/'round10_snapshot')]:
        env=dict(env,PYTHONPATH=str(OUT/'scripts')+':'+str(repo))
        args=[sys.executable,'-B','-m','pytest','code/tests/test_store_scheduler.py::test_two_process_cap_race','-q',
              '--basetemp='+str(root/('pytest_'+label)),'-o','cache_dir='+str(root/('cache_'+label))]
        with (root/(label+'.log')).open('w') as log:
            p=subprocess.run(['/bin/zsh','-f','-c','exec "$@"','race',*args],cwd=repo,env=env,stdout=log,stderr=subprocess.STDOUT)
        focused.append(dict(label=label,exit_code=p.returncode))
    result['isolated_unmodified_test_reruns']=focused
    (OUT/'race_results.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))
