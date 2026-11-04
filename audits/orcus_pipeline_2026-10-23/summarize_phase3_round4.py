"""Build C4 costs, preservation evidence and report from completed real receipts."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import os
import re
import shutil
import statistics
import sys

ROOT=Path(__file__).resolve().parents[2];A=Path(__file__).parent
D=ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay'
os.environ.update(RUBINLAT_DATA=str(D),RUBINLAT_FSSC_RATE_STATE=str(D/'quota/fssc_rate.json'))
sys.path[:0]=[str(ROOT),str(ROOT/'engine')]
from engine.r5_identity import code_stamp,same_execution
from engine.r5_daemon import preview
from engine.r5_policy import checkpoint_plan,ladder
from engine.product_store import file_record

def read(p):return json.loads(p.read_text())
def write(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def fmt(x):return '—' if x is None else (f'{x:.7g}' if isinstance(x,(int,float)) else str(x))
def fitcols(row):
    n=row['numbers'];return ' | '.join(fmt(x) for x in (n.get('TS_g2'),n.get('photon_flux'),n.get('ul95_profile'),
        n.get('fit_qc',{}).get('status'),n.get('fit_status')))


def main():
    c4=read(A/'phase3_round4_progress.json');assert c4['status']=='complete'
    base=read(A/'phase3_round4_start.json')
    protected={p:sha(ROOT/p)==h for p,h in base['protected'].items()}
    preserved={p:sha(ROOT/p)==h for p,h in base['round3_evidence'].items()}
    live=sha(ROOT/'RubinLAT_data/state/ledger.sqlite3')
    stamp=code_stamp(ROOT)
    invariants=dict(protected=protected,round3_evidence_files=len(preserved),round3_changed=[p for p,v in preserved.items() if not v],
        live_ledger_sha256=live,live_ledger_unchanged=live==base['live_ledger_sha256'],
        same_execution_before_after=same_execution(stamp,c4['execution']),
        all_fit_execution_matches=all(same_execution(stamp,r['execution']) for r in c4['measurements']),
        harness_sources_unchanged=all(sha(ROOT/p)==h for p,h in c4['harness_sources'].items()))
    write(A/'phase3_round4_invariants.json',invariants)
    assert all(protected.values()) and all(preserved.values()) and invariants['live_ledger_unchanged']
    assert invariants['same_execution_before_after'] and invariants['all_fit_execution_matches'] and invariants['harness_sources_unchanged']

    measured={}
    for name in ('SHORT','MEDIUM','LONG'):
        times=[r['wall_seconds'] for r in c4['measurements'] if r['recipe']==name]
        measured[name]=dict(count=len(times),mean=statistics.mean(times),median=statistics.median(times),total=sum(times),samples=times)
    images=[r['wall_seconds'] for r in c4['products'] if r['product']=='IMAGE']
    costs=read(A/'phase3_costs.json')
    costs.setdefault('pre_round4_measured_cost_model',costs['measured_cost_model'])
    costs['round4']=c4
    costs['round4_measured_cost_model']={n:v['mean'] for n,v in measured.items()}
    costs['round4_measured_cost_model']['IMAGE']=statistics.mean(images)
    # Keep the larger C3 SHORT/LONG samples; MEDIUM is measured for the first time.
    costs['measured_cost_model']=dict(costs['pre_round4_measured_cost_model'],MEDIUM=measured['MEDIUM']['mean'])
    costs['cost_model_note']='SHORT/LONG/IMAGE use C3 means; MEDIUM uses all 13 C4 prep+fit times. All samples retained. Excludes optional deep products, transfers and future refits.'
    write(A/'phase3_costs.json',costs)

    copied=D/'backlog_copy';(copied/'state').mkdir(parents=True,exist_ok=True)
    ledger=copied/'state/ledger.sqlite3'
    if not ledger.exists():shutil.copyfile(ROOT/'RubinLAT_data/state/ledger.sqlite3',ledger)
    assert sha(ledger)==base['live_ledger_sha256']
    forecast=preview(copied)
    counts=Counter();checkpoints=0
    for event in forecast['events']:
        cls=event['class_row']
        if not cls.get('family') or cls.get('pending'):continue
        anchor=dict(t0_met=0.,ra=0.,dec=0.,t_stop_s=cls['t_stop_s']);previous=0
        for tk in ladder(cls['t_stop_s']):
            p=checkpoint_plan(anchor,tk,previous,1);previous=tk;checkpoints+=1
            counts.update(w['recipe']['name'] for w in p['windows'].values())
    retained={name:[] for name in measured}
    for row in c4['measurements']:
        p=Path(row['run_dir']);retained[row['recipe']].append(sum(f.stat().st_size for f in p.rglob('*') if f.is_file()))
    retained_mean={k:statistics.mean(v) for k,v in retained.items()}
    forecast['disk_projection']=dict(checkpoints=checkpoints,windows=dict(counts),
        retained_run_bytes_mean=retained_mean,bytes=sum(counts[n]*retained_mean[n] for n in counts),
        note='One fit revision; retained run directories only, excluding products, PFILES, latest acquisitions and archive.')
    write(A/'schedule_phase3_round4_dry_run.json',forecast)
    write(A/'phase3_round4_costs.json',dict(measurements=measured,IMAGE=dict(count=len(images),mean=statistics.mean(images)),
        active_model=costs['measured_cost_model'],retained_run_bytes=retained,forecast=forecast['disk_projection']))

    output=(A/'pytest_phase3_round4.txt').read_text()
    passed=int(re.findall(r'(\d+) passed',output)[-1]);failed=re.findall(r'(\d+) failed',output);failed=int(failed[-1]) if failed else 0
    medium=[r for r in c4['measurements'] if r['recipe']=='MEDIUM'];qc=sum(r['numbers']['fit_qc']['status']=='PASS' for r in medium)
    assert len(medium)==13 and len(c4['measurements'])==22
    c2=read(A/'phase3_round2_progress.json')
    old={r['t_k']:r for r in c2['measurements'] if r['event']=='SN_field_R5' and r['role']=='cum' and r['t_k']>=200000}
    verdict='BUILT' if not failed else 'PARTIAL'
    header=f'VERDICT: {verdict}; tests {passed} passed / {failed} failed; C4 MEDIUM fits {len(medium)} (QC PASS {qc}); live ledger sha unchanged: yes'
    lines=['## Round 4','',
      'Authority: [round-4 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round4_recipe.md) and the PI ruling at the end of [the analysis specification](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md). The ruling says: “freezes every nuisance: 4FGL sources at their catalog values and the diffuse norms at 1.” Earlier briefs remain in force elsewhere.',
      '',f'**{passed} tests passed / {failed} failed**, running `engine/tests code/tests` together under `/Users/salim/anaconda3/bin/python`. [Combined test log](pytest_phase3_round4.txt). Real fits used the activated threeML environment. No network, commits, live scheduling or launchd changes.',
      '', '### Recipe, QC and replanning','',
      '| Duration | Recipe / release | Behavior |','|---|---|---|',
      '| ≤100000 s | SHORT / GRB-r3 | Unchanged |',
      '| 100000 < duration ≤2592000 s | MEDIUM / SN-r3-frozen | SN-r3 geometry, catalog shapes, energies, dispersion and thresholds; diffuse norms fixed at 1, free radius 0, no named free field sources |',
      '| >2592000 s | LONG / SN-r3 | Unchanged; NOT_VALIDATED |',
      '', 'MEDIUM carries exactly `NOT_VALIDATED: frozen-nuisance recipe (PI 2026-10-26); no reference reproduction`. The empty `free_sources` tuple is stored as its JSON equivalent `[]`; this keeps a persisted plan equal to a freshly generated plan.',
      '', 'Only `engine/r5_policy.py` and `engine/r5_recipes.py` changed in the execution set. All nine protected science files match the pre-round-4 baseline. The shared QC code already enumerates only free parameters; a direct regression exercises that code with a frozen nuisance on a bound and then with the same nuisance freed. No QC gate changed.',
      '', 'The R5 adapter had disabled optional index refinement. MEDIUM now gates it at the inherited `free_index_refit_ts=10`: first retain the Γ=2 fit and profile UL, then request the shared kernel’s free-index fit without repeating the UL scan. Only free-fit diagnostics and index values are copied back. SHORT and LONG retain their existing R5 behavior. Regression cases cover below/exactly/above threshold and preserve Γ=2 outputs.',
      '', 'The round-3 `R5State.replan` / P3 refresh path is reused unchanged. A regression starts with old LONG plans and published diagnostics at 200000 and 864000 s, records both LONG and MEDIUM plans, queues FINAL reruns, and verifies the old record bytes survive. A second replan is idempotent.',
      '', 'New tests: `engine/tests/test_r5_round4.py` (15 cases). Existing tests updated: `test_recipe_duration` now expects MEDIUM at 100001 s; `test_long_prep_own_bounds_no_floor` moves its LONG case above 30 d; the preview cost-cache fixture includes MEDIUM. No tests removed. The first combined run exposed tuple/list instability; this was fixed before any C4 fit.',
      '', '### C4 real fits','',
      'The same copied SN archive supplies both synthetic CCSNe at RA 186.609°, Dec 8.394°, each with a 500-s qualifying optical bracket. Mock FSSC preserves original FITS column definitions and SAA gaps, clips photons/GTIs by query and clock, and delivers overlapping FT2 rows. HTTP and socket connections are blocked. One live `fermitools.lock` is held around the entire serial replay.',
      '', 'There are 22 preparation/measurement calls: the requested 13 MEDIUM and one LONG, plus eight supporting SHORT bins for (a), allowing the ordinary runner publication, FINAL promotion, D17 and cleanup path. Every fit has tool arguments, photon count, in-view livetime, model freedoms, cube counts, timings, raw likelihood/QC and code identity in [the C4 receipt](phase3_round4_progress.json) and its `real_fit_receipt.json`. [Tool log](replay_phase3_round4.log).',
      '', '#### (a) T0 = 813000000: cumulative fits versus round-2 LONG diagnostics','',
      'Flux and profile UL95 are photon fluxes in 100 MeV–100 GeV (ph cm⁻² s⁻¹). Failed-QC estimates remain diagnostic. Fit status is the optimizer return code.',
      '', '| t_k (s) | MEDIUM TS_g2 | Flux | UL95 | QC | Fit status | Old LONG TS_g2 | Flux | UL95 | QC | Fit status |',
      '|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---:|']
    for r in c4['measurements']:
        if r['event']=='SN_field_C4' and r['role']=='cum':lines.append(f"| {r['t_k']} | {fitcols(r)} | {fitcols(old[r['t_k']])} |")
    lines+=['','#### (b) T0 = 810000000: 30-day boundary','',
        '| t_k (s) | Role | Duration (s) | Recipe | TS_g2 | Flux | UL95 | QC | Fit status |',
        '|---:|---|---:|---|---:|---:|---:|---|---:|']
    for r in c4['measurements']:
        if r['event']=='SN_boundary_C4':lines.append(f"| {r['t_k']} | {r['role']} | {r['interval']['duration_s']} | {r['recipe']} | {fitcols(r)} |")
    failures=[dict(event=r['event'],t_k=r['t_k'],role=r['role'],fit_qc=r['numbers']['fit_qc']) for r in medium if r['numbers']['fit_qc']['status']!='PASS']
    lines+=['',f'MEDIUM QC: **{qc}/{len(medium)} PASS**. '+('No MEDIUM failures.' if not failures else 'Failures, from fit outputs: `'+json.dumps(failures)+'`'),
        '', 'No recipe or bound was adjusted after examining fit outcomes. QC success on these fields does not supply reference reproduction or trial calibration.']
    for oid,e in c4['events'].items():
        lines+=['',f"{oid}: {e['submits']} mock FSSC submits; all {len(e['checkpoints'])} requested checkpoints reached FINAL; {e['FINAL_extra_fits']} extra fits during FINAL. [Event page]({e['page']})."]
    lines+=['','### Execution provenance and preservation','',
        f"All 22 calls and published C4 measurements use final execution `dep_set_sha={stamp['dep_set_sha']}`. The full source snapshot and identity are in `{D}/execution/{stamp['dep_set_sha']}/`. The harness checks the execution identity immediately before and after each fit and at completion. No execution-set file changed after a C4 fit; no diff exception is needed.",
        '', f"All {len(preserved)} protected round-3 evidence files remain byte-identical, including the replay tree, JSON receipts, pytest output and replay source/log. The live ledger remains `{live}`. [Preservation checks](phase3_round4_invariants.json).",
        '', '### Measured costs, cleanup and forecast','',
        '| Recipe | Fits | Mean prep+fit (s) | Median (s) | Total (s) | Mean retained bytes / fitted window |',
        '|---|---:|---:|---:|---:|---:|']
    for name,v in measured.items():lines.append(f"| {name} | {v['count']} | {v['mean']:.2f} | {v['median']:.2f} | {v['total']:.2f} | {retained_mean[name]:.0f} |")
    lines+=['', 'All C4 samples are retained in [phase3_costs.json](phase3_costs.json) under `round4`; [compact costs](phase3_round4_costs.json). The active forecast retains C3 SHORT/LONG/IMAGE means and adds the mean of all 13 C4 MEDIUM fits. It excludes transfer time, deep products and future changed-input refits.',
        '', '| Event | Checkpoint (s) | Recipes (bin / cum) | Run bytes before cleanup | Run bytes after cleanup |',
        '|---|---:|---|---:|---:|']
    for oid,e in c4['events'].items():
        for tk in e['checkpoints']:
            rows=[r for r in c4['measurements'] if r['event']==oid and r['t_k']==tk]
            paths={r['run_dir'] for r in rows}
            cleanrows=[r for r in c4['cleanup'] if r['run_dir'] in paths]
            after=sum(sum(p.stat().st_size for p in Path(r['run_dir']).rglob('*') if p.is_file()) for r in rows)
            lines.append(f"| {oid} | {tk} | {' / '.join(r['recipe'] for r in rows)} | {sum(r['before_bytes'] for r in cleanrows)} | {after} |")
    manifests=[read(Path(p)) for p in c4['retention']['manifests']]
    reclaimed=sum(sum(f['bytes'] if 'bytes' in f else f.get('size_bytes',0) for f in m['files']) for m in manifests)
    lines+=['',f"D17 ran normally: {len(manifests)} completed acquisition manifests, with the latest acquisition of each event retained. Run cleanup produced {len(c4['retention']['run_manifests'])} manifests. The receipt enumerates all paths, SHA256s and deleted byte counts. Outside `r5_data/` and `r5_runs/`, the scratch-tree hash was unchanged across the final cleanup pass: `{c4['retention']['before']['sha256']}`.",
        '', f"Copied-live-ledger dry-run: {forecast['lane_hours']:.3f} admitted lane-hours; {forecast['mapped_unmerged_lane_hours']:.3f} conditional mapped/unmerged lane-hours. The {checkpoints}-checkpoint conditional workload has "+', '.join(f'{counts[n]} {n}' for n in ('SHORT','MEDIUM','LONG'))+f" windows. One revision retains approximately {forecast['disk_projection']['bytes']/2**30:.3f} GiB in cleaned run directories; published products, PFILES, latest acquisitions and further revisions add space. [Full backlog and hold-scenario forecast](schedule_phase3_round4_dry_run.json).",
        '', '### Remaining scope','',
        'The PI ruling resolves the pending ≤30-day nuisance choice. MEDIUM retains its NOT_VALIDATED stamp; LONG remains NOT_VALIDATED, and any LONG QC failures remain diagnostic. D50, peak-based clocks and trial calibration remain outside this round. The separate round-3 review was not awaited or incorporated.']
    report=A/'REPORT_phase3.md';previous=report.read_text()
    assert '\n## Round 4\n' not in previous, 'Refuse to overwrite a previous Round 4 section'
    report.write_text(header+'\n'+previous.split('\n',1)[1].rstrip()+'\n\n'+'\n'.join(lines)+'\n')
    print(header)

if __name__=='__main__':main()
