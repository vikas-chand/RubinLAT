"""Measure current cleanup on copied real runs; leave every replay input intact."""
import json
import shutil
import statistics
import sys
from pathlib import Path
from audit_phase3_round5 import ROOT,BASE,DATA,AUDIT,read,write
sys.path[:0]=[str(ROOT),str(ROOT/'engine')]
from engine.r5_daemon import initialize
from engine.r5_safety import cleanup_runs

def copy_areas(source,dest):
    if dest.exists():raise RuntimeError('Fresh storage copy required')
    dest.mkdir()
    for area in ('state','r5_runs','r5_products'):shutil.copytree(source/area,dest/area)

def sizes(paths):
    files={p for root in paths for p in root.rglob('*') if p.is_file() and p.name!='real_fit_receipt.json'}
    return dict(logical_bytes=sum(p.stat().st_size for p in files),allocated_bytes=sum(p.stat().st_blocks*512 for p in files),files=len(files))

def sample(data,row,oldroot):
    run=data/Path(row['run_dir']).relative_to(oldroot)
    parts=[run,run.parent/(run.name+'_pfiles')]
    if row['role']=='cum':parts.extend(run.parent/name for name in ('IMAGE','POSITION','SPECTRUM'))
    return dict(event=row['event'],t_k=row['t_k'],role=row['role'],recipe=row['recipe'],**sizes(parts))

def main():
    replay=read(BASE/'science_progress.json');assert replay['status']=='complete'
    storage=BASE/'storage_projection_copy';copy_areas(DATA,storage);state=initialize(storage)
    # The adapter-only demonstrators intentionally have no bin record. Retire
    # their copied checkpoint so normal cleanup can reclaim the completed run;
    # no synthetic measurement is invented and no real replay state is changed.
    retired=[]
    for trial in replay['R4_1']:
        oid=trial['record']['event']['orcus_id']
        item=next(i for i in state.items(orcus_id=oid) if i['t_k']==2000000)
        state.update(item['id'],'done',outcome='not_applicable',finality='FINAL');retired.append(item['id'])
    cleanup_runs(storage,state)
    samples=[sample(storage,m,DATA) for m in replay['measurements']]
    old=ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay';longcopy=BASE/'storage_projection_LONG_copy';copy_areas(old,longcopy)
    longstate=initialize(longcopy);cleanup_runs(longcopy,longstate)
    c4=read(AUDIT/'phase3_round4_progress.json')
    samples += [sample(longcopy,m,old) for m in c4['measurements'] if m['recipe']=='LONG']
    # Scientific duration/class ladders are unchanged from round 4. This is the
    # conditional mapped/unmerged workload, not the admitted (held) backlog.
    forecast=read(AUDIT/'schedule_phase3_round4_dry_run.json')['disk_projection']
    recipes={}
    for name,count in forecast['windows'].items():
        subset=[r for r in samples if r['recipe']==name]
        means={k:statistics.mean(r[k] for r in subset) for k in ('logical_bytes','allocated_bytes')}
        recipes[name]=dict(samples=len(subset),backlog_windows=count,**means,
            projected_allocated_bytes=count*means['allocated_bytes'])
    result=dict(scope='One fit revision, cleaned run directories including role PFILES and published-product duplicate-directory manifests; harness-only real_fit_receipt.json excluded.',
        exclusions='Published product revisions, state/log/site files, current acquisitions, source snapshots and archive are separate. This remains a run-storage subtotal, not total operating capacity.',
        method='Current cleanup on copies of C5 and MEDIUM runs; original round-4 LONG run copied and cleaned with current code. Adapter-only copied checkpoints are retired to make their verified published artifacts eligible, without inventing bin measurements.',
        checkpoints=forecast['checkpoints'],recipes=recipes,projected_allocated_bytes=sum(v['projected_allocated_bytes'] for v in recipes.values()),
        retired_copied_checkpoint_ids=retired,samples=samples)
    write(BASE/'disk_projection.json',result);print(json.dumps({k:v for k,v in result.items() if k!='samples'},indent=2))

if __name__=='__main__':main()
