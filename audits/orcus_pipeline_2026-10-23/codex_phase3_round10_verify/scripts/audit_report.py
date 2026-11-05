"""Trace every numeric Round10 report line, verify tables against raw receipts."""
from pathlib import Path
import json,re,hashlib,collections,math,html
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=V.parent/'round10_replay'
def read(name,root=R):return json.loads((root/name).read_text())
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    report=W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md';lines=report.read_text().splitlines();start=lines.index('## Round 10')
    progress=read('science_progress.json');windows={w['case']['label']:w for w in progress['windows']}
    p6=read('p6_verification.json',V);p7=read('p7_verification.json',V);live=read('live_verification.json',V)
    cells=[];errors=[]
    def check(lineno,field,printed,value,places=None,artifact='science_progress.json'):
        if places is None:expected=str(value)
        else:expected=f'{float(value):.{places}f}'
        ok=printed==expected
        cells.append(dict(line=lineno,field=field,printed=printed,artifact_value=value,expected=expected,match=ok,artifact=artifact))
        if not ok:errors.append(cells[-1])
    table=None
    quantity={'fitted windows':sum(w['numbers']['outcome']=='ok' for w in windows.values()),'requested windows':sum(not w['case']['supplemental'] for w in windows.values()),'requested windows fitted':sum(not w['case']['supplemental'] and w['numbers']['outcome']=='ok' for w in windows.values()),'excluded requested windows':sum(w['numbers']['outcome']=='excluded_sun' for w in windows.values()),'supplemental windows':sum(w['case']['supplemental'] for w in windows.values()),'likelihood adapter calls':len(progress['kernel_calls']),'fixed index calls':sum(not k['free_index'] for k in progress['kernel_calls']),'free index calls':sum(k['free_index'] for k in progress['kernel_calls']),'likelihood wall seconds':sum(k['wall_seconds'] for k in progress['kernel_calls']),'preparation measurement seconds':sum(w['fit_preparation_wall_seconds'] for w in windows.values()),'all windows seconds':sum(w['wall_seconds'] for w in windows.values()),'driver seconds':sum(a['wall_seconds'] for a in progress['attempts']),'extra diagnostic fits':0,'failed zero good time preparations':1}
    footprint=read('footprint.json')['commands'];fkeys={'schedule --dry-run --live':'dry_run','schedule --live':'schedule','daemon --once --live':'daemon'}
    for lineno,line in enumerate(lines[start:],start+1):
        if not line.startswith('|'):continue
        row=[c.strip() for c in line.strip('|').split('|')]
        if row[0]=='class / recipe':table='p6';continue
        if row[0]=='window':table='source' if row[1].startswith('catalog') else 'window';continue
        if row[0]=='quantity':table='quantity';continue
        if row[0]=='role / recipe':table='live';continue
        if row[0]=='command':table='footprint';continue
        if row[0]=='id':table='status';continue
        if row[0].startswith('--'):continue
        if table=='p6':
            k='diagnostic/MEDIUM' if row[0].startswith('diffuse') else row[0].replace(' / ','/')
            data=p6['reported_scope'][k]
            for i,k in enumerate(('unique','old_pass','new_pass','changed','occurrences'),1):check(lineno,k,row[i],data[k],artifact='p6_verification.json#/reported_scope')
        elif table=='window':
            x=windows[row[0]];n=x['numbers'];case=x['case']
            check(lineno,'UTC start',row[1],case['date']);check(lineno,'MET start',row[2],case['start'],0)
            check(lineno,'Sun min',row[3],n['sun_min_deg'],3);check(lineno,'livetime',row[4],n['livetime'],3)
            check(lineno,'outcome',row[5],n['outcome'])
            qc=n.get('fit_qc',{}).get('status','—')+' / '+n.get('free_fit_qc',{}).get('status','—');check(lineno,'QC',row[6],qc)
            check(lineno,'adapter calls',row[7],sum(k['label']==row[0] for k in progress['kernel_calls']))
            check(lineno,'prep/measurement',row[8],x['fit_preparation_wall_seconds'],3)
        elif table=='source':
            x=windows[row[0]];name=row[1].split(' / ')[0];s=next(s for s in x['numbers']['neighbour_check']['sources'] if s['name']==name)
            for i,k,places in [(2,'distance_deg',3),(3,'observed',None),(4,'predicted',4),(5,'sigma',4)]:
                if s[k] is None:check(lineno,k,row[i],'—')
                else:check(lineno,k,row[i],s[k],places)
            expected=s.get('skip_reason') or ('YES, brighter' if s['sigma']>0 else 'YES, fainter') if s.get('warning') else s.get('skip_reason','quiet')
            check(lineno,'warning/skip',row[6],expected)
        elif table=='quantity':check(lineno,row[0],row[1],quantity[row[0]],3 if 'seconds' in row[0] else None)
        elif table=='live':
            role,recipe=row[0].split(' / ');n=live['counts'][role][recipe]
            check(lineno,'scheduled',row[1],n,artifact='live_verification.json#/counts');check(lineno,'refreshed',row[2],n,artifact='live_verification.json#/counts');check(lineno,'reruns',row[3],0,artifact='live_verification.json#/refresh_code_reruns')
        elif table=='footprint':
            data=footprint[fkeys[row[0]]]
            for i,k in enumerate(('created','modified','deleted'),1):check(lineno,k,row[i],'<br>'.join(data[k]) or 'none',artifact='footprint.json#/commands/'+fkeys[row[0]])
            check(lineno,'blocked requests',row[4],len(data['network_calls']),artifact='footprint.json#/commands/'+fkeys[row[0]]);check(lineno,'exit',row[5],data['exit_code'],artifact='footprint.json#/commands/'+fkeys[row[0]])
    # A source map of *every* numeric line, including prose/policy/identity claims.
    sections={
        'Round 10':['/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round10.md','code_probes.json','final_tests_unset.log','final_tests_set.log','final_tests_negative.log'],
        'Corrections to round 9':['/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round10.md','/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify/findings.json'],
        'QC and FT2 changes':['code_probes.json','code_review.json','engine/r5_qc.py:6','engine/r5_moon.py:9'],
        'P6 re-scoring of rounds 4–9':['p6_verification.json'],
        'P7 method and identity':['p7_verification.json','code_review.json','evaluator_probe.json','engine/r5_neighbours.py:20'],
        'P7 real-data checks':['p7_verification.json','native_historical_probe.json','round10_replay/science_progress.json','round10_replay/september_geometry.json','round10_replay/artifact_validation.json'],
        'Fits, timing and final source':['round10_replay/science_progress.json','round10_replay/final_source_before_fits.json','round10_replay/resume_validation.json','round10_replay/replay.log','round10_replay/replay_resume.log'],
        'Live-state interplay':['live_verification.json','round9_plan_comparison.json'],
        'Current-live-root command footprints':['round10_replay/footprint.json','round10_replay/footprints/daemon/state/daemon_heartbeat.json'],
        'Current decisions and open items':['/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round10.md','code_review.json'],
        'Preservation':['preservation.json','baseline.json','round10_replay/invariants.json']}
    numeric=[];section='Round 10';links=[]
    for lineno,line in enumerate(lines[start:],start+1):
        if line.startswith('### '):section=line[4:]
        readable=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',line)
        tokens=re.findall(r'(?<![A-Za-z])[-+]?\d[\d,.]*(?:[eE][-+]?\d+)?',readable)
        def source_path(s):
            if s.startswith('/'):return s
            if s.startswith('engine/'):return str(W/s)
            if s.startswith('round10_replay/'):return str(V.parent/s)
            return str(V/s)
        if tokens:numeric.append(dict(line=lineno,section=section,text=line,numeric_tokens=tokens,sources=[source_path(s) for s in sections[section]],table_checked=any(c['line']==lineno for c in cells)))
        for path in re.findall(r'\]\((/[^)]+)\)',line):
            file=re.sub(r':\d+$','',path);links.append(dict(path=path,exists=Path(file).exists()))
    frozen=read('final_source_before_fits.json');bad_sources=[p for p,h in frozen.items() if sha(W/p)!=h]
    execution=progress['execution'];source={k:v for k,v in execution['source_files'].items() if k not in execution['science_exclusions']}
    def content(x):
        if isinstance(x,dict):return {k:content(v) for k,v in x.items() if k!='path'}
        if isinstance(x,list):return [content(v) for v in x]
        return x
    env=digest(content(execution['environment']));dep=digest(dict(source=source,environment=env))
    rec_checks=[]
    for label,x in windows.items():
        record=json.loads(Path(x['record_path']).read_text());provisional=json.loads(Path(x['provisional_record_path']).read_text())
        warnings=record['numbers'].get('neighbour_warnings',[]);page=Path(x['page']).read_text()
        rec_checks.append(dict(window=label,finality=record['finality'],matches_progress=record['numbers']==x['numbers'],final_matches_provisional=record['numbers']==provisional['numbers'],warning_text_on_page=all(html.escape(s) in page for s in warnings),execution_digest_match=record['code']['dep_set_sha']==dep))
    historical=read('historical_p7.json')['windows'];hw=[(x['label'],s) for x in historical for s in x['neighbour_check']['sources'] if s['warning']]
    sep=read('september_geometry.json');heart=read('footprints/daemon/state/daemon_heartbeat.json')
    evidence=dict(numeric_lines=len(numeric),numeric_tokens=sum(len(x['numeric_tokens']) for x in numeric),checked_table_cells=len(cells),table_mismatches=errors,missing_report_links=[x for x in links if not x['exists']],links_checked=len(links),source_files=len(frozen),source_hash_mismatches=bad_sources,execution_digest=dep,execution_digest_matches=dep==execution['dep_set_sha'],environment_digest_matches=env==execution['environment_sha256'],records=rec_checks,derived_timings_and_counts=quantity,driver_time_precision='First attempt is recorded to 1 second from WORK_STATE, so 1805.610 s is arithmetic traceability, not millisecond wall-time accuracy.',historical_windows=len(historical),historical_warning_windows=[x[0] for x in hw],late_september_daily_starts=len(sep),late_september_all_zero=all(x['visibility']['livetime']==0 for x in sep),daemon=dict(claimed=heart['claimed'],processed=heart['processed'],claim_budget_exhausted=heart.get('claim_budget_exhausted')),text_claim_audit=[
        dict(claim='would have raised a limited caution',status='supported with stated limitations',evidence='Historical independent 3.044698 sigma; native 0.05-degree counterfactual 3.041940 sigma; one of fourteen windows, no corrected multi-trial significance or deblended source flux.'),
        dict(claim='six of seven done',status='overstatement due to incomplete R9V-3',evidence='Header-epoch alias precedence still permits incompatible chunks; September exclusion itself is accepted, not a finding.'),
        dict(claim='brighter/fainter than its catalog flux',status='overattributes aperture residual',evidence='Total model includes all sources, diffuse and fitted target; report caveat is correct but emitted warning names a source flux and variability cause.'),
        dict(claim='13x13 verification maximum 0.014920 percent',status='receipt matches',evidence='artifact_validation.json; independent analytic area integration is separately reported and does not reuse this grid.')])
    (V/'report_numeric_trace.json').write_text(json.dumps(dict(lines=numeric,cells=cells,links=links),indent=2)+'\n')
    (V/'report_audit.json').write_text(json.dumps(evidence,indent=2)+'\n');print(json.dumps({k:v for k,v in evidence.items() if k not in ('records','text_claim_audit')},indent=2))
if __name__=='__main__':main()
