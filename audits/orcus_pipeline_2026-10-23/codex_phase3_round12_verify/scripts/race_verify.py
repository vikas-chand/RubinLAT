"""Force publication order via Python profiling events, without replacing file I/O."""
import sys,os,importlib.util,multiprocessing as mp,json,time,sqlite3
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2]
sys.path[:0]=[str(W/'code'),str(W/'code/tests')]
import test_store_scheduler as fixed
from rubinlat.store import Store

def load(path):
 spec=importlib.util.spec_from_file_location('subject',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def child(source,db,lid,fp,result,barrier,bp_done,pipe,is_old):
 mod=load(source);target=Path(result)
 def trace(frame,event,arg):
  if frame.f_code.co_name not in ('read_text','write_text') or frame.f_locals.get('self')!=target:return
  if is_old and frame.f_code.co_name=='read_text' and event=='return':barrier.wait(20)
  if frame.f_code.co_name=='write_text':
   outcome=frame.f_locals['data'].strip()
   if event=='call':
    if not is_old:barrier.wait(20)
    if outcome=='OK':assert bp_done.wait(20)
   if event=='return':
    if outcome=='BP':bp_done.set()
    pipe.send(outcome)
 sys.setprofile(trace)
 try:mod._racer(db,lid,fp,result)
 finally:sys.setprofile(None);pipe.close()

def forced(label,source):
 root=V/'race'/label;root.mkdir(parents=True)
 db=str(root/'store.sqlite');s=Store(db,queue_depth_cap=1);fixed._promote(s)
 lid=s.ensure_job('31004',0,'SN','PROFILE_SN-r1','SN_W1');fp,_=s.add_revision(lid,dict(fixed.EXEC_INPUT));s.close()
 old=label=='old';shared=root/'shared.txt';shared.write_text('')
 paths=[shared,shared] if old else [root/'child0.txt',root/'child1.txt']
 ctx=mp.get_context('spawn');barrier=ctx.Barrier(2);bp=ctx.Event();pipes=[ctx.Pipe(False) for _ in paths]
 ps=[ctx.Process(target=child,args=(str(source),db,lid,fp,str(p),barrier,bp,pipes[i][1],old)) for i,p in enumerate(paths)]
 for p in ps:p.start()
 for p in ps:p.join(30)
 exits=[p.exitcode for p in ps]
 for p in ps:
  if p.is_alive():p.terminate();p.join()
 assert exits==[0,0],exits
 receipts=[r.recv() for r,w in pipes]
 conn=sqlite3.connect(db);attempts=conn.execute('SELECT count(*) FROM attempts').fetchone()[0];conn.close()
 retained=[p.read_text() for p in dict.fromkeys(paths)]
 assert sorted(receipts)==['BP','OK'] and attempts==1
 assert retained==['OK\n'] if old else sorted(retained)==['BP\n','OK\n']
 return dict(child_exits=exits,observed_outcomes=receipts,retained=retained,sql_attempts=attempts,schedule='Both old reads finish before BP writes; OK writes last. New writes rendezvous and use same order.')
if __name__=='__main__':
 out={name:forced(name,path) for name,path in [('old',V/'phase3_round11/code/tests/test_store_scheduler.py'),('fixed',W/'code/tests/test_store_scheduler.py')]}
 (V/'race_forced.json').write_text(json.dumps(out,indent=2));print(json.dumps(out),flush=True)
 rows=[];start=time.monotonic()
 for i in range(200):
  p=V/'race'/f'repeat_{i:03}';p.mkdir();fixed.test_R11V_1_two_process_cap_race(p)
  db=sqlite3.connect(str(p/'race.db'));count=db.execute('SELECT count(*) FROM attempts').fetchone()[0];db.close()
  rows.append(dict(iteration=i+1,passed=True,sql_attempts=count))
  if (i+1)%25==0:print(f'{i+1}/200 passed',flush=True)
 (V/'race_repeat.json').write_text(json.dumps(dict(passed=200,failed=0,seconds=time.monotonic()-start,iterations=rows),indent=2))
