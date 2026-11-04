"""Separate interpreter loading only freshly extracted round9 policy."""
from pathlib import Path
import sys,json,collections
V=Path(__file__).resolve().parents[1];S=V/'round9_snapshot'
sys.path.insert(0,str(S))
from engine.r5_policy import checkpoint_plan
assert str(sys.modules['engine.r5_policy'].__file__).startswith(str(S))
def changes(a,b,p=''):
    if isinstance(a,dict) and isinstance(b,dict):
        out=[]
        for k in sorted(set(a)|set(b)):
            if k not in a or k not in b:out.append(dict(path=p+'/'+k,old=a.get(k),new=b.get(k)))
            else:out.extend(changes(a[k],b[k],p+'/'+k))
        return out
    return [] if a==b else [dict(path=p,old=a,new=b)]
rows=[];paths=collections.Counter();bad=[]
for x in json.loads((V/'claimed_plans.json').read_text())['plans']:
    p=x['after'];old=checkpoint_plan(p['anchor'],p['t_k'],round(p['windows']['bin']['met_start']-p['t0_met']),p['anchor_revision'],{})
    diff=changes(old,p)
    for d in diff:
        paths[d['path']]+=1
        allowed=d['path']=='/fingerprint' or any(d['path']==f'/windows/{r}/recipe/settings/{k}' for r in ('cum','bin') for k in ('moon_flag_deg','qc_bound_sigma','qc_bound_tol_rel','neighbour_check'))
        if not allowed:bad.append(dict(id=x['id'],**d))
    rows.append(dict(id=x['id'],changes=diff))
out=dict(checkpoints=len(rows),change_counts=dict(paths),unexpected=bad,rows=rows)
(V/'round9_plan_comparison.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
