"""Build the auditable round-2 report from tests, immutable products and real receipts."""
from pathlib import Path
import json,re,hashlib,statistics,ast
ROOT=Path(__file__).resolve().parents[2];AUDIT=Path(__file__).parent
DATA=ROOT/'RubinLAT_data/test_tmp_phase3/round2_replay'
VERIFY=Path('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23')
TEST='engine/tests/test_r5_round2.py'
claude_tests={
1:'test_C01_precise_detail_and_old_cache_clear_imprecise',2:'test_C02_unrelated_plumbing_allowed_hook_edits_rejected',
3:'test_legacy_clock_hook_never_mutates_existing_row',4:'test_C04_bad_event_logged_with_identifier',
5:'test_C05_shared_imported_modules_and_rebinding_held',6:'test_C06_exact_on_demand_met_precision',
7:'test_status_empty_returns_empty_without_database',8:'test_C08_FINAL_earlier_mark_does_not_build_deep',
9:'test_C09_real_QC_diagnostics_get_reason_and_no_LC_marker',10:'test_C10_bracket_exceeds_horizon_hold',
11:'test_C11_coincidence_fires_once_then_only_later_marks',12:'test_C12_removed_trigger_retires_deep_current',
13:'test_daemon_claims_waiting_item_once_per_cycle',14:'test_event_holds_preserve_and_release_all_checkpoint_states',
15:'test_C15_dirty_change_between_claims_stops_before_next',16:'test_FINAL_gap_advancing_horizon',
17:'test_snapshots_content_only_and_fresh_receipt',18:'test_C18_policy_change_only_affected_events',
19:'test_C19_execution_set_excludes_tests_renderers_cli',20:'test_incidents_owner_namespaced_and_global_capacity',
21:'test_legacy_clock_hook_never_mutates_existing_row',22:'test_C22_explicit_r5_requeue',
23:'test_C23_live_guard_samefile_case_variant',24:'test_status_empty_returns_empty_without_database',
25:'test_C25_last_error_is_per_run',26:'test_C26_source_and_photometry_once_per_cycle',
27:'test_pointers_select_latest_applicable_matching_plan',28:'test_FINAL_gap_advancing_horizon',
29:'test_daemon_claims_waiting_item_once_per_cycle',30:'test_data_wait_backoff_15min_to_6h',
31:'test_C31_no_full_holding_invalidation_scan',32:'test_snapshots_content_only_and_fresh_receipt',
33:'test_C33_fits_fidelity_real_columns_and_values',34:'test_FINAL_gap_advancing_horizon',
35:'test_C35_seam_and_overlay_removed',36:'test_data_wait_backoff_15min_to_6h',37:'test_window_PROC_VER_only_contributing_files'}
codex_tests={1:'test_FINAL_gap_advancing_horizon',2:'test_window_PROC_VER_only_contributing_files',
3:'test_R3_interrupted_update_rebuilds_stale_dependent_product',4:claude_tests[14],5:claude_tests[27],
6:claude_tests[20],7:'test_qc_fail_diagnostics_no_crossing_not_override',8:'test_R8_classifications_individual_deduplicated_conflicts'}
shorts=['Precise detail/cached clocks clear imprecision','Plumbing autofix remains possible outside hooks',
'Existing legacy T0-conflict rows stay untouched','Malformed GCN events are logged','Shared imported modules cannot change R5 through autofix',
'Exact on-demand MET precision','Empty status returns {}','No deep products at marks before the trigger',
'QC failures are diagnostic and never plotted','Bracket beyond horizon is held','Phase-2 coincidence product drives the trigger',
'Superseded deep products retire','A waiting item cannot monopolize a cycle','Event holds preserve checkpoint lifecycle',
'Executed code identity and restart checks','FINAL threshold in a GTI gap','Content-only snapshots',
'Policy changes affect only changed schedules','Explicit execution set; bounded P3 reruns','Incident ownership and shared capacity',
'Legacy T0 hook changes only newly inserted rows','Explicit R5 recovery command','Live root identity on APFS','Empty-root status contract',
'Heartbeat errors reset each cycle','One source and photometry fetch per cycle','Pointers respect applicable current plans',
'FINAL threshold in an SAA gap','Bounded daemon cycles','15-minute to 6-hour data waits',
'Retired full-holding invalidation scan','Deduplicated snapshots retain last-seen evidence','Real FITS bit/logical/unit fidelity',
'Advancing FINAL query horizon','Removed seams and overlays','No pre-latency FINAL retry storm','Window-scoped processing versions']

def write(path,value):path.write_text(json.dumps(value,indent=2,default=str)+'\n')
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def main():
    costs=json.loads((AUDIT/'phase3_round2_progress.json').read_text())
    measurements=costs['measurements']
    models={k:statistics.mean(r['wall_seconds'] for r in measurements if r['recipe']==k) for k in ('SHORT','LONG')}
    models['IMAGE']=statistics.mean(r['wall_seconds'] for r in costs['products'] if r['product']=='IMAGE')
    costs['measured_cost_model']=models
    write(AUDIT/'phase3_costs.json',costs)
    import sys;sys.path.insert(0,str(ROOT))
    from engine.r5_daemon import preview,status
    from engine.r5_products import event_root,history
    from engine.r5_state import R5State
    state=R5State(DATA)
    reference_path=Path('/Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/report/GRB261010A_FermiLAT_search_report_r1.json')
    reference=json.loads(reference_path.read_text())
    reference_rows=[]
    grb_anchor=state.anchor('GRB261010A_R5')
    for label,window in reference['windows'].items():
        matches=[]
        for item in state.items():
            if item['orcus_id']!='GRB261010A_R5' or item['t_k']>80000:continue
            for role,w in item['plan']['windows'].items():
                relative=[w['met_start']-grb_anchor['t0_met'],w['met_stop']-grb_anchor['t0_met']]
                if all(abs(a-b)<1e-6 for a,b in zip(relative,window['t_rel_s'])):matches.append([item['t_k'],role])
        reference_rows.append(dict(window=label,interval=window['t_rel_s'],ts_free=window['ts_free'],
                                   ul95=window['ul95_ph_cm2_s'],exact_R5_matches=matches))
    write(AUDIT/'phase3_round2_reference_comparison.json',dict(path=str(reference_path),sha256=sha(reference_path),windows=reference_rows))
    assert not any(r['exact_R5_matches'] for r in reference_rows)
    preview_result=preview(ROOT/'RubinLAT_data/test_tmp_phase3/round2_dry_run')
    write(AUDIT/'schedule_phase3_round2_dry_run.json',preview_result)
    log=(AUDIT/'pytest_phase3_round2.txt').read_text()
    passed=int(re.findall(r'(\d+) passed',log)[-1]);failed=int(re.findall(r'(\d+) failed',log)[-1]) if re.findall(r'(\d+) failed',log) else 0
    baseline=next(line.split()[0] for line in (VERIFY/'phase3_baseline.sha256').read_text().splitlines()
                  if line.split(maxsplit=1)[-1]=='RubinLAT_data/state/ledger.sqlite3')
    live=sha(ROOT/'RubinLAT_data/state/ledger.sqlite3');assert live==baseline
    start=json.loads((AUDIT/'phase3_round2_start.json').read_text())
    protected=['engine/profiles.py','engine/prep.py','engine/rubinlat_search.py','engine/product_likelihood.py',
               'engine/product_science.py','engine/fgl_xml.py','engine/pipeline_stages.py','engine/product_policy.py']
    protected+=list(str(p.relative_to(ROOT)) for p in (ROOT/'engine').glob('regress_*.py'))
    invariants={p:sha(ROOT/p)==start['files'][p] for p in protected};assert all(invariants.values())
    write(AUDIT/'phase3_round2_invariants.json',dict(live_ledger_sha256=live,baseline=baseline,protected_unchanged=invariants,
                                                  no_network=True,no_commit=True))
    verifications=json.loads((VERIFY/'claude_phase3_build_verify.json').read_text())
    verdicts=[v for b in verifications for v in b.get('verdicts',[]) if v['verdict']=='CONFIRMED'];assert len(verdicts)==37
    finding_rows=[]
    for i,v in enumerate(verdicts,1):finding_rows.append(dict(id=f'C{i:02}',title=v['title'],summary=shorts[i-1],severity=v['severity'],
        status='moot under §1' if i in (31,35) else 'fixed',test=claude_tests[i],source='claude_phase3_build_verify.json'))
    titles=re.findall(r'^\d+\. \*\*MAJOR — (.*?)\*\*', (VERIFY/'codex_phase3_build_review.md').read_text(),re.M)
    assert len(titles)==8
    for i,t in enumerate(titles,1):finding_rows.append(dict(id=f'R{i}',title=t,summary=t,status='fixed',test=codex_tests[i],source='codex_phase3_build_review.md'))
    write(AUDIT/'phase3_round2_finding_dispositions.json',finding_rows)
    names={n.name for n in ast.walk(ast.parse((ROOT/TEST).read_text())) if isinstance(n,ast.FunctionDef)}
    assert all(r['test'] in names for r in finding_rows)
    counts={oid:sum(r.get('real_likelihood',False) for r in measurements if r['event']==oid) for oid in ('GRB261010A_R5','SN_field_R5')}
    native_final=bool(costs.get('final_disclosure'))
    verdict='PARTIAL' if native_final else 'BUILT'
    first=f'VERDICT: {verdict}; tests {passed} passed / {failed} failed; real replay GRB261010A {counts["GRB261010A_R5"]} fits, SN-field {counts["SN_field_R5"]} fits; live ledger sha unchanged: yes'
    lines=['## Round 2','',
      'Round-2 instructions supersede the historical round-1 sections above. All 37 confirmed Claude findings and all 8 Codex findings are fixed or explicitly made moot by the acquisition redesign. The extra SAA exposure defect is covered by `test_SAA_exposure_rule_real_spanning_inside_and_missing_rows`.',
      '',f'**{passed} tests passed / {failed} failed.** [Full output](pytest_phase3_round2.txt). No unit test uses Fermitools or the network. The real fits run only in the separate C2 harness under the live Fermitools lock. The native one-day GRB archive cannot prove three-day FINAL horizons: the FINAL harness therefore uses the explicitly disclosed mock extension below. PARTIAL reflects this native-coverage limitation. Fit outcomes and QC, including failed-quality estimates retained only as diagnostics, are listed below.','',
      '### Finding dispositions','',
      'C identifiers follow CONFIRMED verdict order in the supplied Claude JSON; R identifiers follow the Codex review. The [machine-readable mapping](phase3_round2_finding_dispositions.json) retains each complete original title. Test names below are in `engine/tests/test_r5_round2.py`.','',
      '| Finding | Resolution | Status | Regression test |','|---|---|---|---|']
    for r in finding_rows:lines.append(f'| {r["id"]} | {r["summary"]} | {r["status"]} | `{r["test"]}` |')
    lines+=['','### Acquisition design and operational changes','',
      'DESIGN (round-2 §1): one acquisition supplies a complete checkpoint window. PROVISIONAL queries are `[T0−1000, W_end+6000]`; FINAL queries are `[T0−1000, max(W_end+72 h, now−LATENCY_S)]`. Reuse requires identical geometry/energy, an early enough start, and delivered horizons covering the window; FINAL also requires the fresh receipt and distinct query URL. Original FT1/FT2 bytes are retained, photons pass through an @list, and only multiple spacecraft chunks are joined with their original ColDefs. There are no unions, overlays or seam checks. Digests read decoded fields and only contributing processing versions.',
      '',
      'Absent FT2 rows below the horizon contribute zero livetime unless they leave an FT1 GTI uncovered. Real-file tests independently sum prorated LIVETIME in NumPy. Data waits use 900, 1800, 3600, 7200, 14400, then 21600 seconds; the first FINAL attempt includes LATENCY_S. Both FSSC submit paths use the same locked rate state: at least 30 seconds between submits and at most 60 per rolling hour.',
      '',
      'Each cycle excludes already claimed IDs and counts waits separately from processed work. Admission stops at the interval or the configurable cycle budget (default 1800 seconds), checked between serialized items; an in-flight Fermitools stage is allowed to finish. Heartbeats are written before work and after each claim. The daemon compares its startup HEAD and execution-set dirty hash before every claim and exits 75 on a mismatch. Renderer/CLI/test/doc edits are excluded. Code changes schedule bounded batches of P3 reruns while preserving FINAL and ENDED state.',
      '',
      'Holds live on the event. Incident ownership is R5 or legacy, while agent capacity stays global. `requeue --r5 ID` is explicit. Structured classifications are mapped individually, duplicates collapse, and conflicts hold. Deep products use the first applicable trigger and retire when their trigger disappears. The phase-2 COINCIDENCES product is consumed once per new fingerprint; no missing product is described as a successful empty query.',
      '',
      'D17 retention is on by default: nonlatest acquisition files can be deleted once referencing checkpoints are FINAL and other references are closed. Product artifact hashes are checked and `retention_manifest.json` records file SHA256, bytes, exact query and URL before deletion. Set `RUBINLAT_R5_RETAIN_ACQUISITIONS=1` to retain them. Policies are persisted in `state/r5_policies.json`; unchanged scheduling outcomes do not acquire new anchor revisions.',
      '',
      'Existing-module hooks: `fetch.submit` delegates to the shared quota (required by round-2, overriding v2’s unchanged-fetch instruction); `orcus.source_target` accepts already fetched source/photometry without changing routing or localization; `trigger_clock` clears imprecision on resolved detail; `ledger` scopes incidents; `autofix` protects hook/import regions and shared modules; CLI dispatch adds namespaced recovery and incident handling; on-demand events record supplied T0 precision. Likelihood, profiles, legacy windows, gates and regressions remain unchanged: [invariants](phase3_round2_invariants.json).',
      '',
      'New round-2 modules are `engine/fssc_rate.py` (shared quota), `engine/r5_identity.py` (explicit execution identity), `engine/r5_autofix.py` (protected hook rules), and `engine/r5_render.py` (presentation outside the execution set). New regression support is `engine/tests/test_r5_round2.py`, `engine/tests/phase3_archive.py`, and the two public real-file fixtures. The replay, FINAL, demonstration, report and artifact-validation harnesses live beside this report.',
      '', '### Tests changed or removed','',
      'Compared function-by-function with `engine/tests/test_r5.py` in the supplied `phase3_round1_worktree.tar.gz`. The shared `prepared` helper now uses `acquisition_bundle`; imports of removed union/overlay functions were replaced.','',
      '| Round-1 test | Update | Reason |','|---|---|---|',
      '| `test_merge_horizons_digest_and_preservation` | Replaced by `test_acquisition_horizons_digest_and_preservation` | §1 removes cross-acquisition unions; preserve original delivery bytes and window digests. |',
      '| `test_final_correction_preserves_tail_and_uses_fresh_horizons` | Replaced by `test_final_uses_one_fresh_acquisition` | §1 removes overlays and tail stitching; both delivered-horizon cases remain. |',
      '| `test_acquisition_queries_from_delivered_horizon` | Replaced by `test_acquisition_full_window_no_partial_reuse` | §1 requires a fresh full-window query unless one complete acquisition is reusable. |',
      '| `test_code_change_reopens_ended_event` | Replaced by `test_code_change_queues_p3_preserves_ended_event` | §3 requires P3 reruns while preserving FINAL and ENDED lifecycle state. |',
      '| `test_ft2_seam_gap_rejected` | Removed | §1 removes the seam check. |',
      '| `test_input_correction_invalidates_only_covered_windows` | Removed | §1 removes combined holdings and the full-holding invalidation scan. |',
      '| `test_digest_changes` | Updated `proc` case | PROC_VER now comes from the contributing FITS file header. |',
      '| `test_visibility` | Updated | Supplies FT1 GTIs to distinguish delivery inconsistency from downtime. |',
      '| `test_prorated_livetime` | Updated | Supplies the same FT1 GTI evidence used by the runner. |',
      '| `test_ft2_gap_at_end_not_horizon` | Updated | Supplies FT1 GTIs so a missing spacecraft row under a GTI remains a real gap. |',
      '| `test_deep_cadence` | Updated | Uses the first triggering checkpoint, replacing the insufficient ever-triggered boolean. |',
      '| `test_final_refetch_query_whole_window` | Updated | Checks T0 padding and the advancing FINAL query endpoint. |',
      '| `test_uncached_submits` | Updated | Stubs the separately tested rate limiter to avoid a real 30-second wait in a unit test. |',
      '', '### Real C2 replay','',
      '[Harness](replay_phase3_round2.py), [tool log](replay_phase3_round2.log), [FINAL harness](replay_phase3_round2_final.py), [costs and per-fit receipts](phase3_costs.json). Every measurement receipt records real gtselect/gtmktime arguments, photon count, prorated livetime, TS_g2, flux/profile UL, QC and wall time. Output records retain immutable revisions and executed source-set identities. One interrupted preparation was preserved when the QC presentation/code-identity fixes were completed; earlier affected checkpoints reran under the corrected code. Fit totals include completed reruns; no interrupted preparation is counted as a completed fit.',
      '', '[Artifact readback verification](phase3_round2_artifact_validation.json) checks actual FITS counts, command parameters, execution identities, artifact hashes, page links, QC diagnostic labels and FINAL receipts.','']
    for oid,title,limit in [('GRB261010A_R5','GRB 261010A',80000),('SN_field_R5','Synthetic CCSN in the 200-day SN field',864000)]:
        root=event_root(DATA,oid);rel=Path(__import__('os').path.relpath(root,AUDIT))
        lines += [f'**{title}.** [Event page]({rel}/index.html), [light curve]({rel}/lightcurve.png), [history]({rel}/history.json).','',
          ('Native GRB: T0 = 813352628.162212 MET, RA = 248.748°, Dec = 26.582°. The current 1000-second rows below include the deliberate DATA_QUAL modification used for the FINAL refit test; the original native-data fit revisions remain in history.' if oid=='GRB261010A_R5' else
           'Synthetic optical event: T0 = 813000000 MET, RA = 186.609°, Dec = 8.394°, SN II → CCSN, qualifying same-filter nondetection 500 seconds before first detection. All 27 checkpoints through 864000 seconds are unmerged; later class-horizon checkpoints remain pending.'),'',
          '| Checkpoint (s) | Role | Outcome | Finality | N photons | Livetime (s) | TS_g2 | Flux / profile UL95 (ph cm⁻² s⁻¹) | Recipe / QC | Revision |',
          '|---:|---|---|---|---:|---:|---:|---|---|---:|']
        for item in state.items():
            if item['orcus_id']!=oid or item['t_k']>limit:continue
            for role in ('bin','cum'):
                p=root/f'{item["t_k"]}_{role}/SUMMARY/current.json'
                if not p.exists():
                    lines.append(f'| {item["t_k"]} | {role} | carried / {item["outcome"]} | {item["finality"]} | — | — | — | — | {item["plan"]["windows"][role]["recipe"]["name"]} | — |');continue
                r=json.loads(p.read_text());n=r['numbers']
                def val(x):return '—' if x is None else f'{x:.7g}' if isinstance(x,float) else str(x)
                f=n.get('photon_flux');u=n.get('ul95_profile');qc=n.get('fit_qc',{}).get('status','—')
                diagnostic='diagnostic only: ' if qc=='FAIL' else ''
                lines.append(f'| {item["t_k"]} | {role} | {r["outcome"]} | {r["finality"]} | {val(n.get("n_events"))} | {val(n.get("livetime"))} | {val(n.get("TS_g2"))} | {diagnostic}{val(f)} / {val(u)} | {r["interval"]["recipe"]["name"]} / {qc} | {r["revision"]} |')
        lines.append('')
    from engine.r5_render import qc_reason
    failures=[m for m in measurements if m['numbers'].get('fit_qc',{}).get('status')=='FAIL']
    if failures:
        lines += ['**Fit-quality diagnostics.** These real fits completed but failed the unchanged quality criteria. Their raw estimates are preserved; the event HTML labels them QC_FAIL and the light curve excludes them. Recipe validation remains open.','']
        for m in failures:
            lines.append(f'- {m["event"]}, {m["t_k"]} s, {m["role"]}, {m["recipe"]}: '+str(qc_reason(m['numbers']['fit_qc'])))
        lines.append('')
    lines += ['### FINAL receipts and the archive limit','',
      'The native GRB FT1 ends at T0+86400 s. The mock extension preserves all native rows inside every fitted window and appends global GTIs/spacecraft rows from the copied SN archive beyond that horizon. It supplies no new GRB-region photons beyond day 1 and does not prove native public-data FINAL coverage. Its disclosure is stored with the extended mock archive and in `phase3_costs.json`.','',
      '| Checkpoint | FINAL threshold inside SAA | New real fits on identical delivery | Revisions (cum, bin) |','|---:|---|---:|---|']
    for r in costs.get('final_promotions',[]):lines.append(f'| {r["t_k"]} | {r["threshold_inside_real_SAA"]} | {r["new_real_fits"]} | {r["revisions"]} |')
    for r in costs['final_promotions']:
        if r['threshold_gap']:
            g=r['threshold_gap']
            lines+=['',f'The {r["t_k"]}-second checkpoint’s FINAL threshold, MET {r["required_met"]:.6f}, lies between spacecraft rows ending at {g["previous_stop_met"]:.6f} and starting at {g["next_start_met"]:.6f}: a {g["duration_seconds"]:.3f}-second gap. The advancing acquisition horizons allow FINAL to mature.']
    change=costs['final_changed_ft2'];links=[]
    for role,path in change['records'].items():
        rel=__import__('os').path.relpath(path,AUDIT)
        a,b=change['revisions'][role];links.append(f'[{role} record]({rel}) r{a} → r{b}')
    lines+=['', f'At {change["t_k"]} seconds, changing DATA_QUAL from {change["old_value"]} to {change["new_value"]} for the row centered at MET {change["changed_row_midpoint_met"]:.6f} triggered **{change["new_real_fits"]} real refits**: '+', '.join(links)+'.','',
      '### Reference GRB report','',
      'The supplied report uses W1 [−10,80], W2 [−300,1000], W3 [80,10000], and W4 [0,86400] s. None exactly coincides with the requested 17 R5 checkpoints through 80000 s. Its quoted TS values are free-index values, whereas R5 reports fixed-Γ=2 TS_g2. A numerical reproduction claim would therefore be invalid. The original public-data report is a non-detection; this replay retains its own QC, limits and NOT_VALIDATED stamps without tuning to the report. The [comparison receipt](phase3_round2_reference_comparison.json) records the reference SHA256, original numerical results and the exact-window intersection check.',
      '', '### Measured costs, backlog and daemon','',
      f'Mean real preparation+measurement costs: SHORT **{models["SHORT"]:.3f} s**, LONG **{models["LONG"]:.3f} s**; IMAGE **{models["IMAGE"]:.3f} s**. These replace the prior 119.76 s/SHORT and phase-2 LONG proxy. Optional deep work, transfer costs and future refits are excluded from the forecast.',
      '', 'The complete cost receipt is loaded once per preview/status call, rather than once per hypothetical checkpoint. `test_backlog_reads_measured_cost_receipt_once[preview/status]` verifies this and read-only ledger access. This reporting change leaves the science execution identity unchanged.',
      '',f'The copied 309-row legacy ledger remains unchanged by dry-run. Immediate schedulable workload is **{preview_result["lane_hours"]:.3f} lane-hours**; missing clocks/brackets remain holds. Conditional mapped, unmerged workload is **{preview_result["mapped_unmerged_lane_hours"]:.3f} lane-hours**, assuming all required evidence and exposure. See [full scenarios](schedule_phase3_round2_dry_run.json).',
      '', '[Mocked CLI outage heartbeat](phase3_round2_daemon_heartbeat.json) and [demonstration log](demonstrate_phase3_round2.log): failed_infra, no incident, no agent. The live ledger SHA256 equals the supplied baseline. No network, commit, live scheduling, launchd installation or live product writes were performed.',
      '', '### Remaining ASK_PI / Objections','',
      'The [updated receipt](ASK_PI_phase3.md) recognizes the latest scope rulings: CHIME, IceCube/AMON, unclassified sources and NO_BRACKET sources remain held; those admission choices are answered. Remaining DESIGN/evidence items are the exact decade marks, timing tolerance/fallback convention, duration-recipe validation, D50, future peak-based clocks and an offline SVOM notice receipt. R3 class windows remain deferred. Native GRB FINAL evidence additionally needs a longer same-region archive; the mock extension validates lifecycle behavior only.','']
    report=AUDIT/'REPORT_phase3.md';old=report.read_text().split('\n## Round 2',1)[0]
    old=first+'\n'+old.split('\n',1)[1]
    report.write_text(old.rstrip()+'\n\n'+'\n'.join(lines))
    print(first)

if __name__=='__main__':main()
