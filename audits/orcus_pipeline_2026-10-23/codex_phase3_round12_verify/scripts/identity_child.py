import os,sys,json,time,collections,hashlib,sqlite3
from pathlib import Path
V=Path(os.environ['R12_VERIFY']);root=Path(sys.argv[1]);label=sys.argv[2];repo=Path(sys.argv[3])
from engine.r5_state import R5State
from engine.r5_identity import code_stamp
from engine.r5_daemon import reconcile,refresh_code
from engine.r5_runner import R5Runner
s=R5State(root);before=s.items();stamp=code_stamp(repo)
counts=lambda rows:dict(collections.Counter(i['state'] for i in rows))
recipes=lambda rows,role:dict(collections.Counter(i['plan']['windows'][role]['recipe']['name'] for i in rows))
# Get names from actual dictionaries instead of assuming plan schema.
print('recipe sample',before[0]['plan']['windows']['bin']['recipe'],flush=True)
post_reconcile=reconcile(s,now=time.time(),stamp=stamp);after=s.items()
deltas=[dict(id=a['id'],fields=[k for k in a if a[k]!=b[k]]) for a,b in zip(before,after) if a!=b]
refresh=refresh_code(s,stamp=stamp,limit=100000)
runner=object.__new__(R5Runner);runner.ledger=s;runner.data=root;runner.policy_overrides=None;runner.effective_policies=None;runner.clock=lambda:2e9
fetch_stops=[]
def stop_stage(item,name,func,ctx):
 assert name=='fetch';fetch_stops.append(item['id']);return False,None
runner.stage=stop_stage
with s.connect() as db:db.execute("UPDATE r5_items SET state='queued' WHERE state='waiting_data'")
claimed=[]
while True:
 item=s.claim()
 if item is None:break
 runner._one(item);claimed.append(item['id'])
 if len(claimed)%200==0:print(label,'claimed',len(claimed),flush=True)
claimed_rows=s.items();changes=[]
for old,new in zip(before,claimed_rows):
 changed={}
 for role in ('bin','cum'):
  a=old['plan']['windows'][role]['recipe'];b=new['plan']['windows'][role]['recipe']
  if a!=b:changed[role]={'before':a,'after':b}
 if old['plan']!=new['plan']:changes.append(dict(id=old['id'],recipes=changed))
# Undo the artificial claim lifecycle only, preserving production plan changes.
with s.connect() as db:
 for row in before:db.execute('UPDATE r5_items SET state=?,updated_at=? WHERE id=?',(row['state'],row['updated_at'],row['id']))
final=s.items()
out=dict(label=label,waiting_ids=[i['id'] for i in before if i['state']=='waiting_data'],checkpoints=len(before),before_counts=counts(before),after_reconcile_counts=counts(after),reconcile_deltas=deltas,refresh_scheduled=refresh,claimed=len(claimed),fetch_stops=len(fetch_stops),plan_changed_on_claim=len(changes),changes=changes,original_plans={str(i['id']):i['plan'] for i in before},final_plans={str(i['id']):i['plan'] for i in final},nonplan_deltas=[dict(id=a['id'],fields=[k for k in a if k!='plan' and a[k]!=b[k]]) for a,b in zip(before,final) if any(a[k]!=b[k] for k in a if k!='plan')],stamp=stamp,recipes_bin=dict(collections.Counter(str(i['plan']['windows']['bin']['recipe'].get('name',i['plan']['windows']['bin']['recipe'].get('regime'))) for i in before)))
(V/f'identity_{label}.json').write_text(json.dumps(out,indent=2));print('Complete',label,len(changes),flush=True)
