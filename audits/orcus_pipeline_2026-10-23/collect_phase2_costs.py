"""Collect measured costs, separating initial preparation and cached refits."""
from pathlib import Path
import json
import re

AUDIT=Path(__file__).resolve().parent
def collect():
    measurements=[];completed=[]
    for filename,phase in (('demo_AT2026nlu.log','initial_cheap'),
                           ('demo_SN2017egm.log','initial_full'),
                           ('demo_AT2026nlu_full.log','initial_full'),
                           ('demo_SN_profile_recovery.log','profile_recovery')):
        path=AUDIT/filename
        if not path.exists():continue
        content=path.read_text();costs=[]
        for line in content.splitlines():
            try:r=json.loads(line)
            except (ValueError,TypeError):continue
            if isinstance(r,dict) and 'wall_seconds' in r and 'product' in r:costs.append(r)
        # The terminal result includes report/site timing, which has no progress line.
        for m in re.finditer(r'^\{\n  "event":',content,re.M):
            try:result=json.loads(content[m.start():])
            except ValueError:continue
            if 'costs' in result:costs=result['costs'];completed.append(filename)
        measurements.extend(dict(r,phase=phase,log=str(path.relative_to(AUDIT.parents[1]))) for r in costs)
    final=AUDIT/'final_refit_costs.json'
    if final.exists():
        measurements.extend(dict(r,phase='final_cached_refit',log='audits/orcus_pipeline_2026-10-23/demo_final_refits.log')
                            for r in json.loads(final.read_text())['costs'])
    done=all((AUDIT/(event+'_final_refit.json')).is_file() for event in ('SN2017egm','AT2026nlu'))
    totals={}
    for row in measurements:
        key=row['event']+' / '+row['phase'];totals[key]=totals.get(key,0)+row['wall_seconds']
    coverage={}
    for event in ('AT2026nlu','SN2017egm'):
        source=AUDIT.parents[1]/'RubinLAT_data/products'/event/'SUMMARY/SUMMARY.json'
        if source.exists():
            c=json.loads(source.read_text())['parameters']['coverage']
            coverage[event]=dict(met_start=c['met_start'],met_stop=c['met_stop'],
                                 span_days=(c['met_stop']-c['met_start'])/86400)
    if (AUDIT/'demo_SN_profile_recovery.log').exists() and 'demo_SN_profile_recovery.log' not in completed:done=False
    result=dict(status='complete' if done else 'in_progress',lc_binning='n:3 for both cached demonstrations',
                network='not used; coincidence timing is pending-record rendering only',
                cached_refit_note='Final LC fits reuse exactly matching hashed bin preparation; full preparation costs are initial_full.',
                cached_windows=coverage,completed_logs=completed,measurements=measurements,totals_wall_seconds=totals)
    probe=AUDIT/'profile_retry_probe/diagnostics.json'
    if probe.exists():result['profile_retry_diagnostic_seconds']=json.loads(probe.read_text())['wall_seconds']
    (AUDIT/'phase2_costs.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'measurements':len(measurements),'totals_wall_seconds':totals},indent=2))

if __name__=='__main__':collect()
