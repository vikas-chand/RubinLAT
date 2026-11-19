VERDICT: BUILT; tests 752 passed / 0 failed (RUBINLAT_FGL unset) and 752 / 0 (set, worst of 3); round-13 items done 3 of 3; live ledger sha unchanged: yes
PARALLEL P1: PARTIAL; tests 778 passed / 0 failed (RUBINLAT_FGL unset) and 778 / 0 (set, worst of 3); identity: same; timing N=12: pending (machine contention; rerun by orchestrator when idle); live ledger sha unchanged: yes
PARALLEL P2: PARTIAL; tests 790 passed / 0 failed (unset) and 790 / 0 (set, worst of 3); findings fixed 5 of 5 (+ optional); live ledger sha unchanged: yes
ROUND P3: PARTIAL; tests 804/804 (unset), 804/804 (set, worst of 3); T1–T6 done 6 of 6; real fits 0; live ledger sha unchanged: yes
ROUND P4: PARTIAL; tests 816/816 (unset), 816/816 (set, worst of 3); X1–X10 done 10 of 10; live ledger sha unchanged: no
ROUND P4b: BUILT; tests 825/825 (unset), 825/825 (set, worst of 3); V-P4-01 fixed: yes

Phase 3 v2 is implemented and tested offline. The requested scientific replay is
PARTIAL because the allowed cache cannot support SHORT re-selection. No scientific
fit was run, no network was used, and no live scheduling or launchd installation
was performed. The supplied fixtures also contain no SVOM notice content with
which to validate that stream's precise-time field.

## Evidence and scope

- [Design memo](PLAN_phase3.md), written before implementation.
- [Full pytest output](pytest_phase3.txt): **320 passed**, comprising the original
  211 and 109 new R5 cases; two dependency warnings, no failures. Command:
  `/Users/salim/anaconda3/bin/python -m pytest engine/tests code/tests -q --basetemp=RubinLAT_data/test_tmp_phase3/tests_handoff_20261025`.
- [Invariants](phase3_invariants.json): the live ledger SHA256 is
  `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`, equal to
  the supplied baseline. The copied ledger is also unchanged by dry-run.
- `profiles.py`, legacy preparation/windows, likelihood code, gates,
  `regress_*.py`, `pipeline_stages.py`, `product_science.py` and the localization
  selection are unchanged from the phase-3 start. `classify_channel` has identical
  AST. `git diff --check` and compilation with threeML's Python passed.
- Worktree HEAD remains `d13b1107b58371e7c3f6183cebbd9e677caf8501`; no worktree
  commit was made. Disposable toy repositories retain the existing test fixture's
  commit-based autofix tests. No `.env` access, process killing, external messages,
  live product/site changes, or alternative data service was used.

## Files and integration hooks

New protected modules, under `engine/`:

| File | Responsibility |
|---|---|
| `trigger_clock.py` | Pure, guarded notice-type clock extraction and provenance |
| `r5_policy.py` | Oracle ladder, class table, qualifying bracket, policies, recipes, cadence and cost estimates |
| `r5_state.py` | Separate R5 schema, frozen anchors/plans, revision reconciliation, claims and recovery |
| `r5_data.py` | Checked FSSC adapter, immutable acquisitions/unions, horizons, visibility and canonical digests |
| `r5_maturity.py` | Evidence-based PROVISIONAL/FINAL gate |
| `r5_recipes.py` | Explicit-bound, floor-free SHORT/LONG preparation and Gamma=2 measurements |
| `r5_products.py` | Immutable per-window records, monotone pointers, history, CSV and local page |
| `r5_runner.py` | R5-only execution, explicit products, promotions and changed-input invalidation |
| `r5_daemon.py` | Snapshot polling, clock resolution, read-only forecast/status and daemon lifecycle |

Every hook into a pre-existing engine module is listed here:

| File | Change |
|---|---|
| `orcus.py` | Approved timing hook in `gcn_target`; safe malformed-input wrapper; timing/stream metadata. Circle selection is unchanged. |
| `ledger.py` | `insert_r5_checkpoints` delegates to protected R5 reconciliation. Legacy tables/claims are unchanged. |
| `supervisor.py` | Raw `ssl.SSLError` joins INFRA; existing 60 s–6 h backoff remains. |
| `product_store.py` | Keyword `evidence=` delegates to R5 maturity; legacy positional behavior remains. |
| `products.py` | Explicit `r5_label` resolution; default resolution remains legacy; timing metadata and imprecise-T0 FLASH limitation. |
| `rubinlat_orcus.py` | Thin schedule/daemon/status dispatch before Ledger construction; timing-resolution hook for legacy GCN polling. Already queued legacy T0 values remain frozen. |
| `autofix.py` | Existing plumbing files containing R5 integration become whole-file protected. The allow-list and command-environment behavior are unchanged. |

Other changes: `engine/tests/test_r5.py`; the offline/Fermitools test guard in
`engine/tests/conftest.py`; three notice fixtures and the ladder oracle under
`engine/tests/fixtures/phase3/`; legacy fetch bug RL-051 in
`skills/BUG_CATALOGUE.md`; and `ops/org.rubinlat.daemon.plist` (file only, scratch
root, `/usr/bin/true`, threeML Python, ExitTimeOut 1800, nonzero-exit KeepAlive).
Audit outputs include this report, memo, baseline/invariant receipts, replay
harness/log/costs, dry-run JSON, test log and ASK_PI receipt.

## Behavior and review resolutions

R5 uses separate `r5_snapshots`, `r5_events`, `r5_anchors`, `r5_items` and
`r5_plans` tables. A reserved `r5_clocks` table is additive; resolved clocks are
currently persisted as hashed JSON receipts under `state/trigger_clocks/`.
Legacy and R5 readiness, recovery, claims and incidents are isolated. Mixed-ledger
tests prove both directions. Dry-run/status open SQLite with `mode=ro`.

The ladder matches the independent oracle: 27 checkpoints through 10 d, 28 for
afterglow, 30 for CCSN, 40 for SLSN/IIn before bracket merges. An extension
preserves an already analyzed off-grid endpoint, so CCSN→SLSN has 41 retained
checkpoints. A shortening retains surplus rows as `not_applicable`. T0, bracket
or >0.05° position changes revise all applicable windows. Fresh snapshots are
reconciled every cycle; code and covered-data changes reopen affected work.

Plans freeze exact cumulative/bin MET edges, recipe, selection radius, anchor
and fingerprint. Readiness stays outside plans. Missing data do not increment
attempts. Claims prioritize GCN PROVISIONAL, optical PROVISIONAL, then FINAL.
ENDED waits for all checkpoints to be FINAL or an allowed terminal coverage
outcome. The daemon checks its stop flag between items, avoids nested locks,
recovers interrupted rows, and exits 75 after a restart-required heartbeat.

Acquisitions disable astroquery caching and reject non-2xx/off-host responses or
non-FITS downloads. Ordinary increments start at the delivered minimum horizon
minus 60 s. Photon IDs, GTIs and FT2 seams are checked; conflicting duplicate rows
fail as infrastructure/data delivery errors. Full FINAL re-fetches replace covered
rows while retaining the already acquired later tail. Old files remain immutable.
FINAL evidence uses the fresh delivery's horizons, never the retained tail.
Tests verify that short re-fetches cannot borrow an old horizon to become FINAL.

FINAL requires both delivered horizons through end+72 h, a new full-window query
submitted after that instant, a different query URL and a newer Orcus snapshot.
Canonical per-window FT1/GTI/FT2, processing version, anchor science inputs and
code digests decide refit versus promotion by reference. Changed earlier inputs
requeue every affected checkpoint, including otherwise completed work.

The cheap package stores cumulative/bin Gamma=2 measurements and a cumulative
IMAGE. Stored bins form the LC. Positive-livetime bins have no event floor;
zero counts use `2.9957/E_int`, and missing FT2 remains a gap/wait. Zero-livetime
bins have no fit or UL and carry the cumulative result. Deep work uses the
current checkpoint's QC-passing TS≥9 or coincidence, then the specified cadence
after the first trigger. R5 never calls automatic phase-2 product escalation,
FLASH, or `append_result`, and never contributes to legacy SUMMARY rows.

History separates finality/outcome, retains revisions, validation, generation
times and provenance, and states `not trial-calibrated; K = ...`. Current
SUMMARY/IMAGE pointers cannot move backward on an earlier FINAL promotion.
If corrected data turn a bin into no_exposure, its old cumulative fit leaves
the current view while immutable revisions remain in the history.
No sigma, p-value or “LAT excess; watch” claim is generated for R5.

The v2 brief overrides the reviewers' earlier 1 h retry cap, unconditional 365 d
fallback, FLASH-based R5 trigger and optional 1e6 s decade mark. The implementation
uses 6 h, configurable holds, no R5 FLASH, and the exact v2 marks respectively.

## Precise clocks

| Stream | Clock field and demonstrated result |
|---|---|
| GBM FLT/GND/FIN_POS | VOEvent `WhereWhen/.../ISOTime`; list-only fallback to the embedded IVORN time. GRB 261024A gives MET 814551785.79, precision 0.005 s; it remains ineligible because every circle exceeds 1°. |
| Swift BAT GRB POS* | VOEvent `WhereWhen/.../ISOTime`, never XRT/UVOT. Fixture gives MET 813945910.47, precision 0.005 s. |
| EP-WXT | JSON `trigger_time`; fixture gives MET 814605602.40, precision 0.0005 s. |
| SVOM ECLAIRs/GRM | Guarded standard VOEvent ISOTime or explicit JSON `trigger_time` support exists. **No supplied SVOM content fixture: actual field mapping is unverified offline.** Missing content remains pending for detail retrieval. |
| AMON | Content event time/VOEvent ISOTime or embedded IVORN time; remains held as an unmapped R5 stream. |
| Other streams | Rounded `dateobs`, precision 0.5 s, marked imprecise; FLASH displays that limitation. |

Clock precision is half the final quoted digit. Eligible pending details resolve
outside the list loop and are cached by notice identity with response SHA256;
timeouts remain pending. Conflicts exceeding 1 s are held_config. The copied
legacy ledger lacks raw trigger notices, so its forecast reports new clocks as
pending rather than fabricating subsecond T0 values.

## Replay, costs and outage

The [replay harness](replay_phase3.py), run with
`/Users/salim/anaconda3/envs/threeML/bin/python`, advances a synthetic T0 through
11 checkpoints including 10 ks and 20 ks using the allowed SN2017egm cache.
It takes the live Fermitools lock once at top level. Cached files were read only
and their hashes checked afterward. See [cost receipts](phase3_costs.json),
[log](replay_phase3.log), and the
[local history page](../../RubinLAT_data/test_tmp_phase3/replay_27e0b0caf1/r5_products/db8a6109831cae0eef9d9557/index.html).

`selected.fits` records `ZENITH_ANGLE=0:100`; SHORT needs `0:105`. Photons already
removed by that selection cannot be recovered. The longest contiguous FT2 span
is 6039.449791 s, so the cumulative 10 ks window also contains gaps. As Step C
permits, the replay is PARTIAL: **0 scientific fits and 0 Fermitools calls**.
Five bins are correctly `no_exposure`, four are `ft2_gap`, and two exposed
checkpoint attempts are held because SHORT re-selection is unsupported.

| Checkpoint (s) | Plumbing wall time (s) | Outcome |
|---:|---:|---|
| 1,000 | 1.916 | held_config: cache selection |
| 2,000 | 1.974 | held_config: cache selection |
| 3,000 | 0.424 | ft2_gap |
| 4,000 | 0.433 | ft2_gap |
| 5,000 | 1.600 | no_exposure |
| 6,000 | 2.709 | no_exposure |
| 7,000 | 3.814 | no_exposure |
| 8,000 | 4.934 | no_exposure |
| 9,000 | 6.104 | no_exposure |
| 10,000 | 6.197 | ft2_gap |
| 20,000 | 6.076 | ft2_gap |

Total checkpoint plumbing time was 36.181 s. These are coverage, hashing,
scheduling and publication timings, **not measured SHORT fit costs**.
Backlog estimates use the brief's 119.76 s/SHORT, phase-2 fresh three-bin LC
time/3 = 417.461272 s/LONG, and 1.826721 s/IMAGE. They exclude optional deep
work, changed-input refits and future data-transfer costs.

The actual `daemon --once --max-per-cycle 1` CLI ran against mocked Orcus and
the FSSC hostname-mismatch path. Its
[heartbeat](../../RubinLAT_data/test_tmp_phase3/outage_78181da4fd/state/daemon_heartbeat.json)
at `2026-10-25T20:06:25.198286+00:00` reports cycle 1, processed 1,
`failed_infra=1`, `queued=23`, `waiting_data=3`, ACTIVE events 1, backlog
2.471659 lane-hours, `last_error="InfraError: FSSC transport SSLError"`, and
`restart_required=false`. No incident or agent was launched. Unit tests also
exercise raw SSL, HTTP 503 and HTTP-200 nasa.gov HTML failures.

## Read-only forecast of the copied live ledger

[Saved output](schedule_phase3_dry_run.json) accounts for all **309** rows:
F1 GRB **20**, F2 FXT **27**, F4 SLSN **1**, and unmapped **261**. The legacy
population was 298 queued / 11 done and was not changed.

The copy has no fresh R5 snapshots, raw qualifying photometry or trigger
content, so the immediately schedulable estimate is **0 lane-hours**. With
timing evidence resolved, the 48 mapped candidates would cost **121.661 h**
before optical merging or exposure discounts. This is a conditional forecast,
not a claim that 309 live events should all be scheduled now.

| Hold reason | Count | hold (h) | 10 d floor (h) | 365 d generic (h) |
|---|---:|---:|---:|---:|
| unmapped class | 151 | 0 | 373.220 | 829.481 |
| no_bracket | 150 | 0 | 373.770 | 823.988 |
| unmapped stream | 110 | 0 | 271.882 | 604.258 |

Counts overlap: do not sum these rows. The NO_BRACKET 10 d policy retains the
SLSN's longer class horizon. Costs assume exposed, unmerged bins; opening one
policy does not bypass other holds or missing timing evidence. Additional
evidence holds are `missing T0=3` and `trigger detail pending=157`.

The mutually exclusive combinations are: unmapped class + no_bracket **148**;
no_bracket alone **1**; unmapped class + no_bracket + missing T0 **1**;
unmapped class + missing T0 **2**; trigger detail pending alone **47**;
unmapped stream + trigger detail pending **110**.

Policy configuration is JSON in `RUBINLAT_R5_POLICIES`, keyed by
`unmapped stream`, `unmapped class`, and `no_bracket`. Values are exactly
`hold`, `10 d floor`, or `365 d generic ladder`; all default to `hold`.

## DESIGN, objections and ASK_PI

The [local ASK_PI receipt](ASK_PI_phase3.md) records sources, proposals and
falsifiers. D52–D56, the instrument trigger clock and the excluded localization
changes are already settled; they are not reopened.

1. **DESIGN:** retain decade marks 1e4, 1e5, 864000, 1e7 and 1e8 s. Only this
   exact numerical convention, not the accepted D56 cadence, remains for PI review.
2. **DESIGN:** retain the >1 s timing-conflict test and 0.5 s fallback precision.
3. **DESIGN:** retain default holds until the unmapped-stream, unmapped-class
   and NO_BRACKET populations receive explicit policy choices. If CHIME is
   admitted, which clock is intended: `trigger_time` or `trigger_time_inf_freq`?
4. **DESIGN:** retain recipe-by-duration with NOT_VALIDATED on SHORT >1300 s
   and all LONG windows. The missing SHORT field sources and failed LONG
   reproduction have not been scientifically repaired or validated here.
5. TDE remains PENDING D50; LFBOT and nova remain unschedulable without the
   required clock/label evidence. IIn uses t_fd as v2 directs; peak−30 d remains
   an unresolved alternative outside this implementation.
6. R3 class windows are deferred because R3:17 says “r2 remains the operational
   baseline until injection validation.” This is a scope objection, not a new
   request to overturn D53. A verified offline SVOM content receipt is still
   needed before that clock mapping can be described as validated.

## Exact live commands for Claude after review

These commands are provided for handoff only and were **not executed**. They
require the existing Orcus credential setup and restored FSSC availability for
data acquisition. The dry-run remains read-only and uses cached snapshots;
`schedule --live` performs the fresh poll and additive schema/schedule work.

```bash
cd /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
export RUBINLAT_DATA="$PWD/RubinLAT_data"
export RUBINLAT_FGL=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit
export RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]'
/Users/salim/anaconda3/envs/threeML/bin/python -m engine.rubinlat_orcus schedule --dry-run --live
/Users/salim/anaconda3/envs/threeML/bin/python -m engine.rubinlat_orcus schedule --live
/Users/salim/anaconda3/envs/threeML/bin/python -m engine.rubinlat_orcus daemon --once --live
```

The provided plist deliberately still points to a scratch preview root. It has
not been loaded or copied to `~/Library`.

## Round 2

Round-2 instructions supersede the historical round-1 sections above. All 37 confirmed Claude findings and all 8 Codex findings are fixed or explicitly made moot by the acquisition redesign. The extra SAA exposure defect is covered by `test_SAA_exposure_rule_real_spanning_inside_and_missing_rows`.

**397 tests passed / 0 failed.** [Full output](pytest_phase3_round2.txt). No unit test uses Fermitools or the network. The real fits run only in the separate C2 harness under the live Fermitools lock. The native one-day GRB archive cannot prove three-day FINAL horizons: the FINAL harness therefore uses the explicitly disclosed mock extension below. PARTIAL reflects this native-coverage limitation. Fit outcomes and QC, including failed-quality estimates retained only as diagnostics, are listed below.

### Finding dispositions

C identifiers follow CONFIRMED verdict order in the supplied Claude JSON; R identifiers follow the Codex review. The [machine-readable mapping](phase3_round2_finding_dispositions.json) retains each complete original title. Test names below are in `engine/tests/test_r5_round2.py`.

| Finding | Resolution | Status | Regression test |
|---|---|---|---|
| C01 | Precise detail/cached clocks clear imprecision | fixed | `test_C01_precise_detail_and_old_cache_clear_imprecise` |
| C02 | Plumbing autofix remains possible outside hooks | fixed | `test_C02_unrelated_plumbing_allowed_hook_edits_rejected` |
| C03 | Existing legacy T0-conflict rows stay untouched | fixed | `test_legacy_clock_hook_never_mutates_existing_row` |
| C04 | Malformed GCN events are logged | fixed | `test_C04_bad_event_logged_with_identifier` |
| C05 | Shared imported modules cannot change R5 through autofix | fixed | `test_C05_shared_imported_modules_and_rebinding_held` |
| C06 | Exact on-demand MET precision | fixed | `test_C06_exact_on_demand_met_precision` |
| C07 | Empty status returns {} | fixed | `test_status_empty_returns_empty_without_database` |
| C08 | No deep products at marks before the trigger | fixed | `test_C08_FINAL_earlier_mark_does_not_build_deep` |
| C09 | QC failures are diagnostic and never plotted | fixed | `test_C09_real_QC_diagnostics_get_reason_and_no_LC_marker` |
| C10 | Bracket beyond horizon is held | fixed | `test_C10_bracket_exceeds_horizon_hold` |
| C11 | Phase-2 coincidence product drives the trigger | fixed | `test_C11_coincidence_fires_once_then_only_later_marks` |
| C12 | Superseded deep products retire | fixed | `test_C12_removed_trigger_retires_deep_current` |
| C13 | A waiting item cannot monopolize a cycle | fixed | `test_daemon_claims_waiting_item_once_per_cycle` |
| C14 | Event holds preserve checkpoint lifecycle | fixed | `test_event_holds_preserve_and_release_all_checkpoint_states` |
| C15 | Executed code identity and restart checks | fixed | `test_C15_dirty_change_between_claims_stops_before_next` |
| C16 | FINAL threshold in a GTI gap | fixed | `test_FINAL_gap_advancing_horizon` |
| C17 | Content-only snapshots | fixed | `test_snapshots_content_only_and_fresh_receipt` |
| C18 | Policy changes affect only changed schedules | fixed | `test_C18_policy_change_only_affected_events` |
| C19 | Explicit execution set; bounded P3 reruns | fixed | `test_C19_execution_set_excludes_tests_renderers_cli` |
| C20 | Incident ownership and shared capacity | fixed | `test_incidents_owner_namespaced_and_global_capacity` |
| C21 | Legacy T0 hook changes only newly inserted rows | fixed | `test_legacy_clock_hook_never_mutates_existing_row` |
| C22 | Explicit R5 recovery command | fixed | `test_C22_explicit_r5_requeue` |
| C23 | Live root identity on APFS | fixed | `test_C23_live_guard_samefile_case_variant` |
| C24 | Empty-root status contract | fixed | `test_status_empty_returns_empty_without_database` |
| C25 | Heartbeat errors reset each cycle | fixed | `test_C25_last_error_is_per_run` |
| C26 | One source and photometry fetch per cycle | fixed | `test_C26_source_and_photometry_once_per_cycle` |
| C27 | Pointers respect applicable current plans | fixed | `test_pointers_select_latest_applicable_matching_plan` |
| C28 | FINAL threshold in an SAA gap | fixed | `test_FINAL_gap_advancing_horizon` |
| C29 | Bounded daemon cycles | fixed | `test_daemon_claims_waiting_item_once_per_cycle` |
| C30 | 15-minute to 6-hour data waits | fixed | `test_data_wait_backoff_15min_to_6h` |
| C31 | Retired full-holding invalidation scan | moot under §1 | `test_C31_no_full_holding_invalidation_scan` |
| C32 | Deduplicated snapshots retain last-seen evidence | fixed | `test_snapshots_content_only_and_fresh_receipt` |
| C33 | Real FITS bit/logical/unit fidelity | fixed | `test_C33_fits_fidelity_real_columns_and_values` |
| C34 | Advancing FINAL query horizon | fixed | `test_FINAL_gap_advancing_horizon` |
| C35 | Removed seams and overlays | moot under §1 | `test_C35_seam_and_overlay_removed` |
| C36 | No pre-latency FINAL retry storm | fixed | `test_data_wait_backoff_15min_to_6h` |
| C37 | Window-scoped processing versions | fixed | `test_window_PROC_VER_only_contributing_files` |
| R1 | FINAL queries can remain permanently short of their required horizon. | fixed | `test_FINAL_gap_advancing_horizon` |
| R2 | FINAL overlays corrupt processing-version provenance and cause repeated invalidation. | fixed | `test_window_PROC_VER_only_contributing_files` |
| R3 | Restarting an interrupted update can promote stale IMAGE/POSITION/SPECTRUM products to FINAL. | fixed | `test_R3_interrupted_update_rebuilds_stale_dependent_product` |
| R4 | Resolved scheduling holds leave checkpoints permanently held. | fixed | `test_event_holds_preserve_and_release_all_checkpoint_states` |
| R5 | Shortening the class horizon leaves withdrawn results selected as current. | fixed | `test_pointers_select_latest_applicable_matching_plan` |
| R6 | Incident ownership allows legacy/R5 cross-talk. | fixed | `test_incidents_owner_namespaced_and_global_capacity` |
| R7 | Failed-QC fits appear as successful measurements on the event page and light curve. | fixed | `test_qc_fail_diagnostics_no_crossing_not_override` |
| R8 | Multiple valid classification records can make a supported source unschedulable. | fixed | `test_R8_classifications_individual_deduplicated_conflicts` |

### Acquisition design and operational changes

DESIGN (round-2 §1): one acquisition supplies a complete checkpoint window. PROVISIONAL queries are `[T0−1000, W_end+6000]`; FINAL queries are `[T0−1000, max(W_end+72 h, now−LATENCY_S)]`. Reuse requires identical geometry/energy, an early enough start, and delivered horizons covering the window; FINAL also requires the fresh receipt and distinct query URL. Original FT1/FT2 bytes are retained, photons pass through an @list, and only multiple spacecraft chunks are joined with their original ColDefs. There are no unions, overlays or seam checks. Digests read decoded fields and only contributing processing versions.

Absent FT2 rows below the horizon contribute zero livetime unless they leave an FT1 GTI uncovered. Real-file tests independently sum prorated LIVETIME in NumPy. Data waits use 900, 1800, 3600, 7200, 14400, then 21600 seconds; the first FINAL attempt includes LATENCY_S. Both FSSC submit paths use the same locked rate state: at least 30 seconds between submits and at most 60 per rolling hour.

Each cycle excludes already claimed IDs and counts waits separately from processed work. Admission stops at the interval or the configurable cycle budget (default 1800 seconds), checked between serialized items; an in-flight Fermitools stage is allowed to finish. Heartbeats are written before work and after each claim. The daemon compares its startup HEAD and execution-set dirty hash before every claim and exits 75 on a mismatch. Renderer/CLI/test/doc edits are excluded. Code changes schedule bounded batches of P3 reruns while preserving FINAL and ENDED state.

Holds live on the event. Incident ownership is R5 or legacy, while agent capacity stays global. `requeue --r5 ID` is explicit. Structured classifications are mapped individually, duplicates collapse, and conflicts hold. Deep products use the first applicable trigger and retire when their trigger disappears. The phase-2 COINCIDENCES product is consumed once per new fingerprint; no missing product is described as a successful empty query.

D17 retention is on by default: nonlatest acquisition files can be deleted once referencing checkpoints are FINAL and other references are closed. Product artifact hashes are checked and `retention_manifest.json` records file SHA256, bytes, exact query and URL before deletion. Set `RUBINLAT_R5_RETAIN_ACQUISITIONS=1` to retain them. Policies are persisted in `state/r5_policies.json`; unchanged scheduling outcomes do not acquire new anchor revisions.

Existing-module hooks: `fetch.submit` delegates to the shared quota (required by round-2, overriding v2’s unchanged-fetch instruction); `orcus.source_target` accepts already fetched source/photometry without changing routing or localization; `trigger_clock` clears imprecision on resolved detail; `ledger` scopes incidents; `autofix` protects hook/import regions and shared modules; CLI dispatch adds namespaced recovery and incident handling; on-demand events record supplied T0 precision. Likelihood, profiles, legacy windows, gates and regressions remain unchanged: [invariants](phase3_round2_invariants.json).

New round-2 modules are `engine/fssc_rate.py` (shared quota), `engine/r5_identity.py` (explicit execution identity), `engine/r5_autofix.py` (protected hook rules), and `engine/r5_render.py` (presentation outside the execution set). New regression support is `engine/tests/test_r5_round2.py`, `engine/tests/phase3_archive.py`, and the two public real-file fixtures. The replay, FINAL, demonstration, report and artifact-validation harnesses live beside this report.

### Tests changed or removed

Compared function-by-function with `engine/tests/test_r5.py` in the supplied `phase3_round1_worktree.tar.gz`. The shared `prepared` helper now uses `acquisition_bundle`; imports of removed union/overlay functions were replaced.

| Round-1 test | Update | Reason |
|---|---|---|
| `test_merge_horizons_digest_and_preservation` | Replaced by `test_acquisition_horizons_digest_and_preservation` | §1 removes cross-acquisition unions; preserve original delivery bytes and window digests. |
| `test_final_correction_preserves_tail_and_uses_fresh_horizons` | Replaced by `test_final_uses_one_fresh_acquisition` | §1 removes overlays and tail stitching; both delivered-horizon cases remain. |
| `test_acquisition_queries_from_delivered_horizon` | Replaced by `test_acquisition_full_window_no_partial_reuse` | §1 requires a fresh full-window query unless one complete acquisition is reusable. |
| `test_code_change_reopens_ended_event` | Replaced by `test_code_change_queues_p3_preserves_ended_event` | §3 requires P3 reruns while preserving FINAL and ENDED lifecycle state. |
| `test_ft2_seam_gap_rejected` | Removed | §1 removes the seam check. |
| `test_input_correction_invalidates_only_covered_windows` | Removed | §1 removes combined holdings and the full-holding invalidation scan. |
| `test_digest_changes` | Updated `proc` case | PROC_VER now comes from the contributing FITS file header. |
| `test_visibility` | Updated | Supplies FT1 GTIs to distinguish delivery inconsistency from downtime. |
| `test_prorated_livetime` | Updated | Supplies the same FT1 GTI evidence used by the runner. |
| `test_ft2_gap_at_end_not_horizon` | Updated | Supplies FT1 GTIs so a missing spacecraft row under a GTI remains a real gap. |
| `test_deep_cadence` | Updated | Uses the first triggering checkpoint, replacing the insufficient ever-triggered boolean. |
| `test_final_refetch_query_whole_window` | Updated | Checks T0 padding and the advancing FINAL query endpoint. |
| `test_uncached_submits` | Updated | Stubs the separately tested rate limiter to avoid a real 30-second wait in a unit test. |

### Real C2 replay

[Harness](replay_phase3_round2.py), [tool log](replay_phase3_round2.log), [FINAL harness](replay_phase3_round2_final.py), [costs and per-fit receipts](phase3_costs.json). Every measurement receipt records real gtselect/gtmktime arguments, photon count, prorated livetime, TS_g2, flux/profile UL, QC and wall time. Output records retain immutable revisions and executed source-set identities. One interrupted preparation was preserved when the QC presentation/code-identity fixes were completed; earlier affected checkpoints reran under the corrected code. Fit totals include completed reruns; no interrupted preparation is counted as a completed fit.

[Artifact readback verification](phase3_round2_artifact_validation.json) checks actual FITS counts, command parameters, execution identities, artifact hashes, page links, QC diagnostic labels and FINAL receipts.

**GRB 261010A.** [Event page](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/35783306268db60b9677efc7/index.html), [light curve](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/35783306268db60b9677efc7/lightcurve.png), [history](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/35783306268db60b9677efc7/history.json).

Native GRB: T0 = 813352628.162212 MET, RA = 248.748°, Dec = 26.582°. The current 1000-second rows below include the deliberate DATA_QUAL modification used for the FINAL refit test; the original native-data fit revisions remain in history.

| Checkpoint (s) | Role | Outcome | Finality | N photons | Livetime (s) | TS_g2 | Flux / profile UL95 (ph cm⁻² s⁻¹) | Recipe / QC | Revision |
|---:|---|---|---|---:|---:|---:|---|---|---:|
| 1000 | bin | ok | FINAL | 11 | 488.5434 | 5.668018 | 7.529056e-07 / 2.58223e-06 | SHORT / PASS | 5 |
| 1000 | cum | ok | FINAL | 11 | 488.5434 | 5.668018 | 7.529056e-07 / 2.58223e-06 | SHORT / PASS | 5 |
| 2000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 3 |
| 2000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 3000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 3 |
| 3000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 4000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 3 |
| 4000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 5000 | bin | ok | FINAL | 5 | 466.1438 | 0 | 2.278097e-12 / 1.260667e-06 | SHORT / PASS | 4 |
| 5000 | cum | ok | FINAL | 18 | 982.5676 | 4.432083 | 4.333615e-07 / 1.519099e-06 | SHORT / PASS | 4 |
| 6000 | bin | ok | PROVISIONAL | 17 | 889.9093 | 0 | 4.407128e-14 / 4.725127e-07 | SHORT / PASS | 2 |
| 6000 | cum | ok | PROVISIONAL | 35 | 1872.477 | 2.87909 | 1.803656e-07 / 6.865801e-07 | SHORT / PASS | 1 |
| 7000 | bin | ok | PROVISIONAL | 1 | 76.22812 | 0.08570498 | 8.765428e-07 / 9.621761e-06 | SHORT / PASS | 1 |
| 7000 | cum | ok | PROVISIONAL | 36 | 1948.705 | 2.913757 | 1.83331e-07 / 6.932802e-07 | SHORT / PASS | 1 |
| 8000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 8000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 9000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 9000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 10000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 10000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 20000 | bin | ok | FINAL | 46 | 3160.147 | 0 | 1.339076e-14 / 1.546204e-07 | SHORT / PASS | 2 |
| 20000 | cum | ok | FINAL | 82 | 5108.852 | 1.184043 | 5.477564e-08 / 2.455947e-07 | SHORT / PASS | 2 |
| 30000 | bin | ok | PROVISIONAL | 47 | 3225.506 | 0 | 6.769852e-12 / 2.111773e-07 | SHORT / PASS | 1 |
| 30000 | cum | ok | PROVISIONAL | 129 | 8334.358 | 0.7384421 | 3.32363e-08 / 1.622163e-07 | SHORT / PASS | 1 |
| 40000 | bin | ok | PROVISIONAL | 47 | 3112.276 | 1.416142 | 2.047997e-07 / 6.509815e-07 | SHORT / PASS | 1 |
| 40000 | cum | ok | PROVISIONAL | 176 | 11446.63 | 1.347032 | 5.164784e-08 / 1.8767e-07 | SHORT / PASS | 1 |
| 50000 | bin | ok | PROVISIONAL | 25 | 2077.378 | 0 | 1.390565e-09 / 3.824651e-07 | SHORT / PASS | 1 |
| 50000 | cum | ok | PROVISIONAL | 201 | 13524.01 | 1.181129 | 4.434504e-08 / 1.642516e-07 | SHORT / PASS | 1 |
| 60000 | bin | ok | PROVISIONAL | 42 | 3074.169 | 1.154656 | 1.372485e-07 / 5.159855e-07 | SHORT / PASS | 1 |
| 60000 | cum | ok | PROVISIONAL | 243 | 16598.18 | 1.964738 | 5.854888e-08 / 1.743875e-07 | SHORT / PASS | 1 |
| 70000 | bin | ok | PROVISIONAL | 54 | 3292.247 | 0.01810445 | 2.037478e-08 / 4.41179e-07 | SHORT / PASS | 1 |
| 70000 | cum | ok | PROVISIONAL | 297 | 19890.43 | 1.958592 | 5.575011e-08 / 1.632883e-07 | SHORT / PASS | 1 |
| 80000 | bin | ok | PROVISIONAL | 42 | 3290.278 | 0 | 3.518507e-13 / 1.583302e-07 | SHORT / PASS | 1 |
| 80000 | cum | ok | PROVISIONAL | 339 | 23180.71 | 1.181074 | 4.025794e-08 / 1.268695e-07 | SHORT / PASS | 1 |

**Synthetic CCSN in the 200-day SN field.** [Event page](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/3887342494f4f45428414b51/index.html), [light curve](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/3887342494f4f45428414b51/lightcurve.png), [history](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/3887342494f4f45428414b51/history.json).

Synthetic optical event: T0 = 813000000 MET, RA = 186.609°, Dec = 8.394°, SN II → CCSN, qualifying same-filter nondetection 500 seconds before first detection. All 27 checkpoints through 864000 seconds are unmerged; later class-horizon checkpoints remain pending.

| Checkpoint (s) | Role | Outcome | Finality | N photons | Livetime (s) | TS_g2 | Flux / profile UL95 (ph cm⁻² s⁻¹) | Recipe / QC | Revision |
|---:|---|---|---|---:|---:|---:|---|---|---:|
| 1000 | bin | ok | PROVISIONAL | 3 | 824.2352 | 2.917141 | 8.352351e-07 / 2.764045e-06 | SHORT / PASS | 1 |
| 1000 | cum | ok | PROVISIONAL | 3 | 824.2352 | 2.917141 | 8.352351e-07 / 2.764045e-06 | SHORT / PASS | 1 |
| 2000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 2000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 3000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 3000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 4000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 4000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 5000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 5000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 6000 | bin | ok | PROVISIONAL | 4 | 682.0756 | 3.312084 | 6.421899e-07 / 2.356221e-06 | SHORT / PASS | 1 |
| 6000 | cum | ok | PROVISIONAL | 8 | 1506.311 | 5.861239 | 6.834562e-07 / 1.741095e-06 | SHORT / PASS | 1 |
| 7000 | bin | ok | PROVISIONAL | 7 | 738.4059 | 0 | 5.547814e-19 / 8.521094e-07 | SHORT / PASS | 1 |
| 7000 | cum | ok | PROVISIONAL | 15 | 2244.717 | 4.224329 | 4.117757e-07 / 1.148223e-06 | SHORT / PASS | 1 |
| 8000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 8000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 9000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 9000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 10000 | bin | no_exposure | PROVISIONAL | — | 0 | — | — / — | SHORT / — | 1 |
| 10000 | cum | carried / no_exposure | PROVISIONAL | — | — | — | — | SHORT | — |
| 20000 | bin | ok | PROVISIONAL | 32 | 2458.951 | 1.713927 | 4.440928e-07 / 1.330564e-06 | SHORT / PASS | 1 |
| 20000 | cum | ok | PROVISIONAL | 48 | 4703.667 | 5.887446 | 4.25978e-07 / 9.426616e-07 | SHORT / PASS | 1 |
| 30000 | bin | ok | PROVISIONAL | 18 | 2554.441 | 0 | 1.680988e-16 / 2.428962e-07 | SHORT / PASS | 1 |
| 30000 | cum | ok | PROVISIONAL | 66 | 7258.109 | 2.768308 | 1.807007e-07 / 5.065479e-07 | SHORT / PASS | 1 |
| 40000 | bin | ok | PROVISIONAL | 16 | 1723.723 | 0 | 9.298136e-16 / 3.555885e-07 | SHORT / PASS | 1 |
| 40000 | cum | ok | PROVISIONAL | 82 | 8981.832 | 1.646044 | 1.163676e-07 / 3.681843e-07 | SHORT / PASS | 1 |
| 50000 | bin | ok | PROVISIONAL | 21 | 1745.46 | 0 | 2.820398e-14 / 6.535228e-07 | SHORT / PASS | 1 |
| 50000 | cum | ok | PROVISIONAL | 103 | 10727.29 | 1.297836 | 9.469838e-08 / 3.156562e-07 | SHORT / PASS | 1 |
| 60000 | bin | ok | PROVISIONAL | 20 | 2843.348 | 0 | 6.222206e-14 / 3.16353e-07 | SHORT / PASS | 1 |
| 60000 | cum | ok | PROVISIONAL | 123 | 13570.64 | 0.6830191 | 5.640159e-08 / 2.37704e-07 | SHORT / PASS | 1 |
| 70000 | bin | ok | PROVISIONAL | 25 | 2610.114 | 2.158524 | 4.025188e-07 / 1.273612e-06 | SHORT / PASS | 1 |
| 70000 | cum | ok | PROVISIONAL | 148 | 16180.75 | 1.735792 | 9.117548e-08 / 2.777466e-07 | SHORT / PASS | 1 |
| 80000 | bin | ok | PROVISIONAL | 23 | 2702.904 | 0 | 1.682791e-13 / 3.633657e-07 | SHORT / PASS | 1 |
| 80000 | cum | ok | PROVISIONAL | 171 | 18883.66 | 1.160156 | 6.681984e-08 / 2.293802e-07 | SHORT / PASS | 1 |
| 90000 | bin | ok | PROVISIONAL | 19 | 1998.081 | 0.115402 | 8.910589e-08 / 8.882091e-07 | SHORT / PASS | 1 |
| 90000 | cum | ok | PROVISIONAL | 190 | 20881.74 | 1.270361 | 7.143125e-08 / 2.248806e-07 | SHORT / PASS | 1 |
| 100000 | bin | ok | PROVISIONAL | 23 | 3022.116 | 0.1925592 | 9.160779e-08 / 6.823814e-07 | SHORT / PASS | 1 |
| 100000 | cum | ok | PROVISIONAL | 213 | 23903.86 | 1.454019 | 6.854458e-08 / 2.159693e-07 | SHORT / PASS | 1 |
| 200000 | bin | ok | PROVISIONAL | 189 | 26595.22 | 0 | 3.858263e-11 / 9.206593e-08 | SHORT / PASS | 1 |
| 200000 | cum | fit_failed | PROVISIONAL | 633 | 50499.07 | 0 | diagnostic only: 7.200729e-14 / 6.683304e-08 | LONG / FAIL | 1 |
| 300000 | bin | ok | PROVISIONAL | 164 | 22493.16 | 0.2434326 | 3.993078e-08 / 2.373322e-07 | SHORT / PASS | 1 |
| 300000 | cum | fit_failed | PROVISIONAL | 896 | 72992.24 | 0 | diagnostic only: 1.203651e-11 / 5.351506e-08 | LONG / FAIL | 1 |
| 400000 | bin | ok | PROVISIONAL | 154 | 16963.58 | 0.003088645 | 4.967656e-09 / 1.797148e-07 | SHORT / PASS | 1 |
| 400000 | cum | fit_failed | PROVISIONAL | 1146 | 89955.82 | 0 | diagnostic only: 2.047143e-16 / 4.546842e-08 | LONG / FAIL | 1 |
| 500000 | bin | ok | PROVISIONAL | 145 | 15550.77 | 1.184551 | 8.443548e-08 / 2.848314e-07 | SHORT / PASS | 1 |
| 500000 | cum | fit_failed | PROVISIONAL | 1382 | 105506.6 | 0 | diagnostic only: 4.621107e-14 / 3.821572e-08 | LONG / FAIL | 1 |
| 600000 | bin | ok | PROVISIONAL | 146 | 14824.76 | 0 | 1.126706e-11 / 1.221096e-07 | SHORT / PASS | 1 |
| 600000 | cum | fit_failed | PROVISIONAL | 1612 | 120331.4 | 0 | diagnostic only: 1.173579e-13 / 2.756721e-08 | LONG / FAIL | 1 |
| 700000 | bin | ok | PROVISIONAL | 158 | 15720.98 | 0 | 1.58531e-11 / 1.559785e-07 | SHORT / PASS | 1 |
| 700000 | cum | fit_failed | PROVISIONAL | 1861 | 136052.3 | 0 | diagnostic only: 2.87075e-13 / 2.278606e-08 | LONG / FAIL | 1 |
| 800000 | bin | ok | PROVISIONAL | 149 | 16148.67 | 0 | 1.532319e-12 / 1.210232e-07 | SHORT / PASS | 1 |
| 800000 | cum | fit_failed | PROVISIONAL | 2101 | 152201 | 0 | diagnostic only: 1.428823e-13 / 2.08059e-08 | LONG / FAIL | 1 |
| 864000 | bin | ok | PROVISIONAL | 107 | 10656.29 | 0 | 5.635094e-12 / 1.668496e-07 | SHORT / PASS | 1 |
| 864000 | cum | fit_failed | PROVISIONAL | 2270 | 162857.3 | 0 | diagnostic only: 5.547814e-19 / 1.821224e-08 | LONG / FAIL | 1 |

**Fit-quality diagnostics.** These real fits completed but failed the unchanged quality criteria. Their raw estimates are preserved; the event HTML labels them QC_FAIL and the light curve excludes them. Recipe validation remains open.

- SN_field_R5, 200000 s, cum, LONG: nuisance at bound: 4FGL J1215.1+0731:Prefactor, 4FGL J1216.1+0930:Prefactor, 4FGL J1223.0+1100:norm, 4FGL J1226.7+0637:norm, IsoDiffuse:Normalization
- SN_field_R5, 300000 s, cum, LONG: nuisance at bound: IsoDiffuse:Normalization; invalid parameter errors: ['4FGL J1215.1+0731:Prefactor', '4FGL J1223.5+0818:Prefactor', '4FGL J1226.7+0637:norm']
- SN_field_R5, 400000 s, cum, LONG: nuisance at bound: 4FGL J1215.1+0731:Prefactor, 4FGL J1216.1+0930:Prefactor, 4FGL J1223.5+0818:Prefactor, 4FGL J1226.7+0637:norm, IsoDiffuse:Normalization
- SN_field_R5, 500000 s, cum, LONG: nuisance at bound: 4FGL J1215.1+0731:Prefactor, 4FGL J1216.1+0930:Prefactor, 4FGL J1226.7+0637:norm
- SN_field_R5, 600000 s, cum, LONG: invalid parameter errors: ['4FGL J1215.1+0731:Prefactor', '4FGL J1216.1+0930:Prefactor', '4FGL J1223.5+0818:Prefactor']
- SN_field_R5, 700000 s, cum, LONG: invalid parameter errors: ['4FGL J1223.5+0818:Prefactor', '4FGL J1226.7+0637:norm']
- SN_field_R5, 800000 s, cum, LONG: nuisance at bound: IsoDiffuse:Normalization; invalid parameter errors: ['4FGL J1223.5+0818:Prefactor', '4FGL J1226.7+0637:norm']
- SN_field_R5, 864000 s, cum, LONG: nuisance at bound: 4FGL J1215.1+0731:Prefactor, 4FGL J1216.1+0930:Prefactor, 4FGL J1226.7+0637:norm

### FINAL receipts and the archive limit

The native GRB FT1 ends at T0+86400 s. The mock extension preserves all native rows inside every fitted window and appends global GTIs/spacecraft rows from the copied SN archive beyond that horizon. It supplies no new GRB-region photons beyond day 1 and does not prove native public-data FINAL coverage. Its disclosure is stored with the extended mock archive and in `phase3_costs.json`.

| Checkpoint | FINAL threshold inside SAA | New real fits on identical delivery | Revisions (cum, bin) |
|---:|---|---:|---|
| 1000 | False | 0 | {'cum': [3, 4], 'bin': [3, 4]} |
| 5000 | False | 0 | {'cum': [3, 4], 'bin': [3, 4]} |
| 20000 | True | 0 | {'cum': [1, 2], 'bin': [1, 2]} |

The 20000-second checkpoint’s FINAL threshold, MET 813631828.162212, lies between spacecraft rows ending at 813630650.085536 and starting at 813632428.668846: a 1778.583-second gap. The advancing acquisition horizons allow FINAL to mature.

At 1000 seconds, changing DATA_QUAL from 1 to 0 for the row centered at MET 813352658.600000 triggered **2 real refits**: [cum record](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/35783306268db60b9677efc7/1000_cum/SUMMARY/r5/record.json) r4 → r5, [bin record](../../RubinLAT_data/test_tmp_phase3/round2_replay/r5_products/35783306268db60b9677efc7/1000_bin/SUMMARY/r5/record.json) r4 → r5.

### Reference GRB report

The supplied report uses W1 [−10,80], W2 [−300,1000], W3 [80,10000], and W4 [0,86400] s. None exactly coincides with the requested 17 R5 checkpoints through 80000 s. Its quoted TS values are free-index values, whereas R5 reports fixed-Γ=2 TS_g2. A numerical reproduction claim would therefore be invalid. The original public-data report is a non-detection; this replay retains its own QC, limits and NOT_VALIDATED stamps without tuning to the report. The [comparison receipt](phase3_round2_reference_comparison.json) records the reference SHA256, original numerical results and the exact-window intersection check.

### Measured costs, backlog and daemon

Mean real preparation+measurement costs: SHORT **117.041 s**, LONG **334.985 s**; IMAGE **2.307 s**. These replace the prior 119.76 s/SHORT and phase-2 LONG proxy. Optional deep work, transfer costs and future refits are excluded from the forecast.

The complete cost receipt is loaded once per preview/status call, rather than once per hypothetical checkpoint. `test_backlog_reads_measured_cost_receipt_once[preview/status]` verifies this and read-only ledger access. This reporting change leaves the science execution identity unchanged.

The copied 309-row legacy ledger remains unchanged by dry-run. Immediate schedulable workload is **0.000 lane-hours**; missing clocks/brackets remain holds. Conditional mapped, unmerged workload is **110.775 lane-hours**, assuming all required evidence and exposure. See [full scenarios](schedule_phase3_round2_dry_run.json).

[Mocked CLI outage heartbeat](phase3_round2_daemon_heartbeat.json) and [demonstration log](demonstrate_phase3_round2.log): failed_infra, no incident, no agent. The live ledger SHA256 equals the supplied baseline. No network, commit, live scheduling, launchd installation or live product writes were performed.

### Remaining ASK_PI / Objections

The [updated receipt](ASK_PI_phase3.md) recognizes the latest scope rulings: CHIME, IceCube/AMON, unclassified sources and NO_BRACKET sources remain held; those admission choices are answered. Remaining DESIGN/evidence items are the exact decade marks, timing tolerance/fallback convention, duration-recipe validation, D50, future peak-based clocks and an offline SVOM notice receipt. R3 class windows remain deferred. Native GRB FINAL evidence additionally needs a longer same-region archive; the mock extension validates lifecycle behavior only.

## Round 3

Authority: [round-3 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round3_fixes.md), with v2 and round 2 retained where not overridden. No network, project commit, live scheduling or launchd installation. The live ledger remains `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`.

Combined verification: **482 passed / 0 failed** in `engine/tests code/tests`. [Test log](pytest_phase3_round3.txt). [Protected-file and LONG-branch checks](phase3_round3_invariants.json).

### Lifecycle and operational changes

Deletion is manifest-driven, confined to each acquisition/run directory, and refuses symlinks. Receipts use data-root-relative paths. Open reruns, held users/events, missing summaries and corrupt current artifacts block D17. Completed manifests are skipped; interrupted manifests resume even after raw files have vanished. Orphans are reclaimable; the latest acquisition is retained. Retention errors are isolated from checkpoint state. Users are indexed once per retention pass. All referenced users must have FINAL terminal dispositions; every current selector is hash-checked, including selectors from an older plan. If cleanup logging itself fails, a stderr fallback preserves checkpoint state.

Run cleanup is enabled by default and keeps XML, preparation metadata, receipts, logs and small figures. `RUBINLAT_R5_KEEP_RUN_INTERMEDIATES=1` disables it. A later automatic deep build regenerates preparation when needed; a regression deletes a previously published IMAGE after cleanup and verifies re-preparation without another summary fit. The free-space guard defaults to 50 GiB (`RUBINLAT_R5_MIN_FREE_GB`), claims nothing while low, records `disk_low`/free bytes, logs INFRA and resumes without an incident or agent. The guard runs before any autofix tick.

Policy precedence is explicit argument > environment > saved file > defaults; all layers are validated, then merged and persisted. Dry-run performs the same merge without writing. A pending FSSC URL survives both cycle expiry and transport failure, and its scratch destination is confined and relocatable. Configuration errors use exit 78; code changes use exit 75. The generated live plist has a 600-second launchd throttle and the stub autofix command.

Restart identity is the static closure of engine imports, including function-local imports. Every member is imported at startup. The science set excludes only the documented renderers and CLI dispatch; its changes queue bounded P3 reruns. Git calls disable optional locks. Recipe changes append old/new plan fingerprints and replan before preparation. Corrected acquisitions cache per-window digests and queue covered done checkpoints with `delivery_changed`.

PROVISIONAL queries advance to `max(W_end+6000, now−LATENCY_S)`. Inconsistent FT2 deliveries are not reused. Visibility intersects FT2 rows with FT1 GTIs and derives the zenith cut from recipe settings. PROVISIONAL no-exposure results wait for FINAL; carries show their source values. Unexposed decade/t_stop bins still permit cumulative/deep work. Coincidence identity uses sorted match content and windows, independent of publication metadata.

### Finding dispositions

| Item | Status | Regression tests | Fix |
|---|---|---|---|
| X1 | implemented; regression passes | `test_X1_every_user_final_and_every_selector_verified`<br>`test_X1_retention_requires_ownership_closed_users_and_complete_products` | `engine/r5_safety.py:135` |
| X2 | implemented; regression passes | `test_X2_restart_closure_and_science_identity` | `engine/r5_identity.py:15` |
| X3 | implemented; regression passes | `test_X3_code_rerun_replans_current_settings` | `engine/r5_state.py:145` |
| X4 | implemented; regression passes | `test_X4_corrected_acquisition_queues_covered_done_windows`<br>`test_X4_real_FT2_correction_invalidates_closed_checkpoint` | `engine/r5_runner.py:83` |
| X5 | implemented; regression passes | `test_X5_retire_products_between_vanished_and_surviving_trigger` | `engine/r5_runner.py:186` |
| X6 | implemented; regression passes | `test_X6_deadline_http_timeout_preserves_query_URL`<br>`test_X6_pending_query_resumes_without_resubmit_and_honours_budget`<br>`test_X6_poll_transport_failure_keeps_pending_item_URL` | `engine/r5_data.py:119` |
| X7 | implemented; regression passes | `test_X7_readonly_creates_no_sidecars` | `engine/r5_state.py:24` |
| X8 | implemented; regression passes | `test_X8_visibility_uses_recipe_parameters` | `engine/r5_data.py:269` |
| X9 | implemented; regression passes | `test_X9_manifest_restart_finishes_adapter_after_raw_unlink` | `engine/r5_safety.py:105` |
| W-orcus_autofix-0 | implemented; regression passes | `test_W_orcus_autofix_0_legacy_pending_hold_releases_only_zero_attempt_hook_row` | `engine/r5_daemon.py:289` |
| W-orcus_autofix-1 | implemented; regression passes | `test_W_orcus_autofix_1_policies` | `engine/r5_daemon.py:98` |
| W-orcus_autofix-2 | implemented; regression passes | `test_W_orcus_autofix_2_AST_indirect_module_access_held`<br>`test_W_orcus_autofix_2_indirect_live_defaults_held`<br>`test_W_orcus_autofix_2_inherited_methods_indirect_access_live_defaults_held`<br>`test_W_orcus_autofix_2_reflective_access_and_base_constructor_held` | `engine/r5_autofix.py:11` |
| W-orcus_autofix-3 | implemented; regression passes | `test_W_orcus_autofix_3_legacy_dispatch_remains_fixable` | `engine/r5_autofix.py:11` |
| W-orcus_autofix-4 | implemented; regression passes | `test_W_orcus_autofix_4_supported_family_ignores_unknown_labels` | `engine/r5_policy.py:70` |
| W-orcus_autofix-5 | implemented; regression passes | `test_W_orcus_autofix_5_user_t0_precision_and_date_rejection` | `engine/r5_time.py:9` |
| W-runner-0 | implemented; regression passes | `test_W_runner_0_no_exposure_is_rechecked_at_FINAL`<br>`test_W_runner_0_unchanged_no_exposure_reaches_FINAL` | `engine/r5_runner.py:107` |
| W-runner-1 | implemented; regression passes | `test_W_runner_1_coincidence` | `engine/r5_products.py:86` |
| W-runner-2 | implemented; regression passes | `test_W_runner_2_P3_no_exposure_rerun_remains_admitted` | `engine/r5_runner.py:107` |
| W-runner-3 | implemented; regression passes | `test_W_runner_3_empty_bin_at_decade_still_fits_cumulative` | `engine/r5_runner.py:186` |
| W-runner-4 | implemented; regression passes | `test_W_runner_4_carried_cumulative_values_are_shown` | `engine/r5_render.py:23` |
| W-runner-6 | implemented; regression passes | `test_W_runner_6_ft2_gap_is_requeried` | `engine/r5_data.py:362` |
| W-state-0 | implemented; regression passes | `test_W_state_0_coincidence_key_ignores_publication_metadata` | `engine/r5_products.py:86` |
| W-state-1 | implemented; regression passes | `test_W_state_1_reconcile_rerenders_horizon` | `engine/r5_state.py:167` |
| W-state-2 | implemented; regression passes | `test_W_state_2_photometry_once_and_snapshots_pruned` | `engine/r5_state.py:102` |
| W-state-3 | implemented; regression passes | `test_W_state_3_hold_release` | `engine/r5_state.py:167` |
| W-state-4 | implemented; regression passes | `test_W_state_4_pointer_reconcile_filters_items_in_SQL` | `engine/r5_products.py:63` |
| W-state-5 | implemented; regression passes | `test_W_state_5_final_empty` | `engine/r5_runner.py:107` |
| W-state-6 | implemented; regression passes | `test_W_state_6_carried` | `engine/r5_render.py:23` |
| W-state-7 | implemented; regression passes | `test_W_state_7_cleanup_failure_cannot_reclassify_checkpoint`<br>`test_W_state_7_cleanup_log_failure_stays_isolated` | `engine/r5_runner.py:72` |
| W-state-8 | implemented; regression passes | `test_W_state_8_orphans` | `engine/r5_safety.py:135` |
| W-state-9 | implemented; regression passes | `test_W_state_9_t0` | `engine/r5_time.py:9` |
| W-acquisition-0 | implemented; regression passes | `test_W_acquisition_0_provisional_stop_advances_across_gap`<br>`test_W_acquisition_0_real_7427_second_SN_gap_advances` | `engine/r5_data.py:305` |
| W-acquisition-1 | implemented; regression passes | `test_W_acquisition_1_gap_not_reused` | `engine/r5_data.py:362` |
| W-acquisition-2 | implemented; regression passes | `test_W_acquisition_2_visibility_intersects_FT1_GTIs` | `engine/r5_data.py:269` |
| W-acquisition-3 | implemented; regression passes | `test_W_acquisition_3_pending_destination_relocates_or_refetches`<br>`test_W_acquisition_3_receipts_relocate_and_legacy_outside_paths_refetch` | `engine/r5_safety.py:60` |
| W-acquisition-4 | implemented; regression passes | `test_W_acquisition_4_later_deep_product_reprepares_cleaned_run`<br>`test_W_acquisition_4_run_cleanup_preserves_diagnostics_and_manifest` | `engine/r5_safety.py:179` |
| W-acquisition-5 | implemented; regression passes | `test_W_acquisition_5_legacy_script_mode_submit` | `engine/fetch.py:76` |
| W-acquisition-7 | implemented; regression passes | `test_W_acquisition_7_legacy_retired_disposition_migrates_FINAL`<br>`test_W_acquisition_7_orphans_and_closed_empty_users_reclaimed` | `engine/r5_safety.py:135` |
| W-acquisition-8 | implemented; regression passes | `test_W_acquisition_8_retention_indexes_users_once` | `engine/r5_safety.py:135` |
| W-daemon-0 | implemented; regression passes | `test_W_daemon_0_nonblocking_rate_limit_has_no_attempt_or_backoff` | `engine/fssc_rate.py:12` |
| W-daemon-1 | implemented; regression passes | `test_W_daemon_1_slow_poll_leaves_a_claim_budget` | `engine/r5_daemon.py:223` |
| W-daemon-2 | implemented; regression passes | `test_W_daemon_2_policy_validation_before_write` | `engine/r5_daemon.py:98` |
| W-daemon-3 | implemented; regression passes | `test_W_daemon_3_execution_imports_eagerly` | `engine/r5_identity.py:57` |
| W-daemon-4 | implemented; regression passes | `test_W_daemon_4_restart_set` | `engine/r5_identity.py:15` |
| W-daemon-5 | implemented; regression passes | `test_W_daemon_5_code_change_keeps_final_wait_due` | `engine/r5_daemon.py:332` |
| W-daemon-6 | implemented; regression passes | `test_W_daemon_6_hold_release_reends_completed_event` | `engine/r5_state.py:167` |
| W-daemon-7 | implemented; regression passes | `test_W_daemon_7_window_reset_clears_rerun_and_wait_count` | `engine/r5_state.py:167` |
| W-daemon-8 | implemented; regression passes | `test_W_daemon_8_preview_merges_env_without_write` | `engine/r5_daemon.py:137` |
| W-daemon-9 | implemented; regression passes | `test_W_daemon_9_hostwide_quota_ignores_data_root` | `engine/fssc_rate.py:12` |
| W-daemon-10 | implemented; regression passes | `test_W_daemon_10_policy_precedence_merges_saved_env_and_explicit` | `engine/r5_daemon.py:98` |
| partial C02 | addressed with W-orcus_autofix-3 | `test_W_orcus_autofix_3_legacy_dispatch_remains_fixable` | `engine/r5_autofix.py:11` |
| partial C05 | addressed with W-orcus_autofix-2 | `test_W_orcus_autofix_2_AST_indirect_module_access_held`<br>`test_W_orcus_autofix_2_indirect_live_defaults_held`<br>`test_W_orcus_autofix_2_inherited_methods_indirect_access_live_defaults_held`<br>`test_W_orcus_autofix_2_reflective_access_and_base_constructor_held` | `engine/r5_autofix.py:11` |
| partial R8 | addressed with W-orcus_autofix-4 | `test_W_orcus_autofix_4_supported_family_ignores_unknown_labels` | `engine/r5_policy.py:70` |
| partial C17 | addressed with W-state-2 | `test_W_state_2_photometry_once_and_snapshots_pruned` | `engine/r5_state.py:102` |
| partial C27 | addressed with W-state-1 | `test_W_state_1_reconcile_rerenders_horizon` | `engine/r5_state.py:167` |
| partial R5 | addressed with W-state-1 | `test_W_state_1_reconcile_rerenders_horizon` | `engine/r5_state.py:167` |
| partial C11 | addressed with W-state-0 | `test_W_state_0_coincidence_key_ignores_publication_metadata` | `engine/r5_products.py:86` |
| partial C15 | addressed with W-daemon-3 | `test_W_daemon_3_execution_imports_eagerly` | `engine/r5_identity.py:57` |

UNVERIFIED_CAPPED items were checked directly: receipt orphan handling, T0 precision, single-pass retention indexing, dry-run environment policies, host-wide quota state and merged policy updates each have a named regression above.

Existing-test updates: `test_uncached_submits` and `test_FSSC_limiter_applies_to_legacy_and_r5` return a permitted timestamp from their quota stub; the two C11 coincidence fixtures now explicitly say `status=complete`; `test_acquisition_retention_latest_and_open_references` now expects advancing-query reuse and refuses deletion without products. `test_C02_unrelated_plumbing_allowed_hook_edits_rejected` now rejects edits to inherited Ledger definitions, as round 3 explicitly requires; unrelated CLI dispatch remains tested as fixable. No existing test was removed.

### C3 real-fit replay

Current replay status: **complete**. 64 real preparation/measurement calls are recorded in [the C3 receipt](phase3_round3_progress.json); every call records tool arguments, photons, in-view livetime, TS_g2, flux/UL, elapsed time and its run directory. [Replay log](replay_phase3_round3.log).

Native GRB photons and in-window GTIs/FT2 preserved through 86400 s. Later GTIs and FT2 copied from SN global archive solely to demonstrate FINAL maturity; no added GRB photons or native FINAL coverage claim.

The threeML environment is activated and the live Fermitools lock is held once around all real fits. HTTP and socket connections are blocked in the harness. An additional nested OS network sandbox was attempted but the host refused `sandbox_apply`; no elevated access was requested.

Backlog GRB: **2 FSSC submits** for the 17-checkpoint initial PROVISIONAL/FINAL pass; **3 including the correction acquisition**. The clock starts after every requested FINAL due time.

| Checkpoint (s) | Bin finality/outcome | Bin TS / UL95 | Cum TS / UL95 | Bin / cum revision |
|---:|---|---|---|---|
| 1000 | FINAL / ok | 5.658352 / 2.548367e-06 | 5.658352 / 2.548367e-06 | 2 / 2 |
| 2000 | FINAL / no_exposure | — / — | 5.658352 / 2.548367e-06 | 3 / carried from 1000 s (r2) |
| 3000 | FINAL / no_exposure | — / — | 5.658352 / 2.548367e-06 | 2 / carried from 1000 s (r2) |
| 4000 | FINAL / no_exposure | — / — | 5.658352 / 2.548367e-06 | 2 / carried from 1000 s (r2) |
| 5000 | FINAL / ok | 0 / 1.260667e-06 | 4.432083 / 1.519099e-06 | 3 / 3 |
| 6000 | FINAL / ok | 0 / 4.725127e-07 | 2.87909 / 6.865801e-07 | 2 / 3 |
| 7000 | FINAL / ok | 0.08570498 / 9.621761e-06 | 2.913757 / 6.932802e-07 | 2 / 3 |
| 8000 | FINAL / no_exposure | — / — | 2.913757 / 6.932802e-07 | 2 / carried from 7000 s (r3) |
| 9000 | FINAL / no_exposure | — / — | 2.913757 / 6.932802e-07 | 2 / carried from 7000 s (r3) |
| 10000 | FINAL / no_exposure | — / — | 2.893265 / 6.853645e-07 | 2 / 3 |
| 20000 | FINAL / ok | 0 / 1.546204e-07 | 1.184043 / 2.455947e-07 | 2 / 3 |
| 30000 | FINAL / ok | 0 / 2.111773e-07 | 0.7384421 / 1.622163e-07 | 2 / 3 |
| 40000 | FINAL / ok | 1.416142 / 6.509815e-07 | 1.347032 / 1.8767e-07 | 2 / 3 |
| 50000 | FINAL / ok | 0 / 3.824651e-07 | 1.181129 / 1.642516e-07 | 2 / 3 |
| 60000 | FINAL / ok | 1.154656 / 5.159855e-07 | 1.964738 / 1.743875e-07 | 2 / 3 |
| 70000 | FINAL / ok | 0.01810445 / 4.41179e-07 | 1.958592 / 1.632883e-07 | 2 / 3 |
| 80000 | FINAL / ok | 0 / 1.583302e-07 | 1.181074 / 1.268695e-07 | 2 / 3 |

All requested terminal rows verified: **38/38**, including 17 GRB and 21 SN checkpoints. [Event pages and exact tool receipts](phase3_round3_progress.json). The finishing disk demonstration uses the GRB clock and an explicit claim scope; temporary retry suppression of out-of-range harness rows is restored ([scope receipt](phase3_round3_demo_guard.json)).

SN field: synthetic CCSN at MET 813000000, RA 186.609°, Dec 8.394°, 500-s qualifying optical bracket. Requested checkpoints extend through 300000 s, including LONG cumulative fits at 200000 and 300000 s. The LONG recipe and QC gates are unchanged; failed-QC estimates remain diagnostic.

| Recipe / run | Before cleanup (bytes) | After cleanup (bytes) | Manifest |
|---|---:|---:|---|
| SHORT | 19487225 | 20045 | [/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round3_replay/r5_runs/1/48422ef09b7f43588394d43ceb1a8b95/bin/run_manifest.json](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round3_replay/r5_runs/1/48422ef09b7f43588394d43ceb1a8b95/bin/run_manifest.json) |
| LONG | 472623405 | 149743 | [/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round3_replay/r5_runs/47/4f4b8ed05af948f897a423cff0e31720/cum/run_manifest.json](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round3_replay/r5_runs/47/4f4b8ed05af948f897a423cff0e31720/cum/run_manifest.json) |

| LONG checkpoint | Photons | Outcome / QC | Diagnostic reason |
|---:|---:|---|---|
| 200000 s | 633 | fit_failed / FAIL | 4FGL J1215.1+0731:Prefactor, 4FGL J1216.1+0930:Prefactor, 4FGL J1223.0+1100:norm, 4FGL J1226.7+0637:norm, IsoDiffuse:Normalization |
| 300000 s | 896 | fit_failed / FAIL | IsoDiffuse:Normalization |

Event page: [GRB261010A_C3](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round3_replay/r5_products/1264a35087bd13034a97d393/index.html).

Event page: [SN_field_C3](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round3_replay/r5_products/1e454a41c899335ed0a4761d/index.html).

Correction revisions (one DATA_QUAL row inside the 5000-s bin):

| Checkpoint | Role | Before → after revision | Carry source |
|---:|---|---|---|
| 5000 | bin | 2 → 3 | — |
| 5000 | cum | 2 → 3 | — |
| 6000 | bin | 2 → 2 | — |
| 6000 | cum | 2 → 3 | — |
| 7000 | bin | 2 → 2 | — |
| 7000 | cum | 2 → 3 | — |
| 8000 | bin | 2 → 2 | 7000 |
| 8000 | cum | — → — | 7000 |
| 9000 | bin | 2 → 2 | 7000 |
| 9000 | cum | — → — | 7000 |
| 10000 | bin | 2 → 2 | — |
| 10000 | cum | 2 → 3 | — |
| 20000 | bin | 2 → 2 | — |
| 20000 | cum | 2 → 3 | — |
| 30000 | bin | 2 → 2 | — |
| 30000 | cum | 2 → 3 | — |
| 40000 | bin | 2 → 2 | — |
| 40000 | cum | 2 → 3 | — |
| 50000 | bin | 2 → 2 | — |
| 50000 | cum | 2 → 3 | — |
| 60000 | bin | 2 → 2 | — |
| 60000 | cum | 2 → 3 | — |
| 70000 | bin | 2 → 2 | — |
| 70000 | cum | 2 → 3 | — |
| 80000 | bin | 2 → 2 | — |
| 80000 | cum | 2 → 3 | — |

Unexposed ordinary checkpoints have no independent cumulative fit; they are requeued for the delivery change and carry the revised exposed checkpoint. The acquisition-only 90000-s FINAL query supplies the later correction; no fit beyond native GRB photon coverage is claimed.

Gap-stall evidence: `{"final_horizons": [797500371.09, 797500390.6], "gap_seconds": 7427, "gap_start": 797491944.09, "initial_horizons": [797491944.0917498, 797491944.0917498], "maturity_after": "PROVISIONAL", "maturity_before": "WAITING_DATA", "queries": [{"dec": 8.394, "emax": 100000.0, "emin": 100.0, "met_start": 797490444.09, "met_stop": 797498444.09, "ra": 186.609, "radius_deg": 15.0}, {"dec": 8.394, "emax": 100000.0, "emin": 100.0, "met_start": 797490444.09, "met_stop": 797500371.09, "ra": 186.609, "radius_deg": 15.0}], "visibility": {"data_qual_2_fraction": 0.0, "livetime": 462.03647592227355, "status": "ok"}, "window_end": 797492444.09}`.

Low-space/resume evidence: `{"clock_met": 813773228.162212, "event": "GRB261010A_C3", "finality": "FINAL", "low": {"claimed": 0, "disk_low": true, "free_bytes": 129433600000, "min_free_bytes": 1073741824000000000, "processed": 0}, "note": "Claim restricted to the requested GRB no-exposure checkpoint, at a clock beyond its FINAL due time.", "rerun_pending": 0, "resumed": {"claimed": 1, "counts": {"done": 38, "waiting_data": 19}, "last_error": null, "processed": 1, "restart_required": false}, "state": "done", "t_k": 2000}`.

FINAL no-exposure checkpoints: `[{"event": "GRB261010A_C3", "finality": "FINAL", "state": "done", "t_k": 2000}, {"event": "GRB261010A_C3", "finality": "FINAL", "state": "done", "t_k": 3000}, {"event": "GRB261010A_C3", "finality": "FINAL", "state": "done", "t_k": 4000}, {"event": "GRB261010A_C3", "finality": "FINAL", "state": "done", "t_k": 8000}, {"event": "GRB261010A_C3", "finality": "FINAL", "state": "done", "t_k": 9000}, {"event": "GRB261010A_C3", "finality": "FINAL", "state": "done", "t_k": 10000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 2000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 3000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 4000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 5000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 8000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 9000}, {"event": "SN_field_C3", "finality": "FINAL", "state": "done", "t_k": 10000}]`.

Retention outside-tree hash unchanged: **True**. Before: `7189c590534c9eba16faac4ad8c068f1add0b1e541df900e34eb3f59890459f8`; after: `7189c590534c9eba16faac4ad8c068f1add0b1e541df900e34eb3f59890459f8`. Acquisition and run manifests are enumerated in the C3 receipt.

Real fits used the preserved execution snapshot `d83b65e194ebecac9ce3d5398eaddd714084f89668caadbb0616bc4ed3af59dc`. Final source changes applied after the fit replay: `["engine/r5_autofix.py", "engine/r5_data.py", "engine/r5_policy.py", "engine/r5_runner.py", "engine/r5_safety.py", "engine/r5_state.py"]`. These tighten cleanup, pending-query, disk-admission and autofix guards; preparation recipes and likelihood kernels are unchanged. Final cleanup and the low-space/resume check run under the final source, with no extra fit.

### Live command footprint on copied roots

| Command | Created | Modified | Deleted | Blocked network attempts |
|---|---|---|---|---:|
| `schedule --dry-run --live` | none | none | none | 0 |
| `schedule --live` | logs/r5_poll.jsonl; logs/r5_poll.lock; state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm; state/ledger.sqlite3-wal | 6 |
| `daemon --once --live` | logs/r5_poll.jsonl; logs/r5_poll.lock; state/daemon_heartbeat.json; state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm; state/ledger.sqlite3-wal | 6 |

Git index bytes and mtime unchanged: **True**. [Complete path and GET inventory](phase3_round3_footprint.json). Each operational root was independently cloned; pre-existing test roots and the prohibited `.env` were excluded. Atomic temporary files and transient SQLite sidecars are described in the receipt.

[Generated live plist](../../ops/org.rubinlat.daemon.plist) points `RUBINLAT_DATA` to the live root, passes `--live`, retains `RUBINLAT_AUTOFIX_COMMAND=["/usr/bin/true"]` and `ThrottleInterval=600`. It was not installed or loaded.

### Disk projection

C3 SHORT: 62 measured preparation/fit calls, mean 118.00 s and median 117.62 s. Exact samples are retained in `phase3_costs.json` alongside the round-2 evidence.
C3 LONG: 2 measured preparation/fit calls, mean 345.09 s and median 345.09 s. Exact samples are retained in `phase3_costs.json` alongside the round-2 evidence.
Copied-root dry-run lane-hours with the C3 cost model: admitted 0.000; conditional mapped/unmerged 112.208.
Mean retained run bytes per fitted window: SHORT **20125**, LONG **149742**. A two-SHORT checkpoint uses approximately **40249 bytes**; a SHORT-bin/LONG-cumulative checkpoint uses approximately **169866 bytes**. The conditional mapped backlog is 1309 checkpoints (2208 SHORT and 410 LONG windows): **0.099 GiB** of cleaned run files for one fit revision.

This projection covers retained run directories. Published products, latest acquisitions and additional revisions consume extra space; the free-space guard remains authoritative. The current dry run admits zero work without fresh snapshots and the required clocks/brackets.

### Remaining scope decisions

The earlier ASK_PI items remain: recipe validation, the pending LONG ruling, D50 and peak-based clocks. No LONG tuning or significance claims were introduced. Native GRB FINAL coverage is still outside the supplied photon archive; its mock maturity extension is explicitly disclosed.

## Round 4

Authority: [round-4 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round4_recipe.md) and the PI ruling at the end of [the analysis specification](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md). The ruling says: “freezes every nuisance: 4FGL sources at their catalog values and the diffuse norms at 1.” Earlier briefs remain in force elsewhere.

**497 tests passed / 0 failed**, running `engine/tests code/tests` together under `/Users/salim/anaconda3/bin/python`. [Combined test log](pytest_phase3_round4.txt). Real fits used the activated threeML environment. No network, project commits, live scheduling or launchd changes.

### Recipe, QC and replanning

| Duration | Recipe / release | Behavior |
|---|---|---|
| ≤100000 s | SHORT / GRB-r3 | Unchanged |
| 100000 < duration ≤2592000 s | MEDIUM / SN-r3-frozen | SN-r3 geometry, catalog shapes, energies, dispersion and thresholds; diffuse norms fixed at 1, free radius 0, no named free field sources |
| >2592000 s | LONG / SN-r3 | Unchanged; NOT_VALIDATED |

MEDIUM carries exactly `NOT_VALIDATED: frozen-nuisance recipe (PI 2026-10-26); no reference reproduction`. The empty `free_sources` tuple is stored as its JSON equivalent `[]`; this keeps a persisted plan equal to a freshly generated plan.

Only `engine/r5_policy.py` and `engine/r5_recipes.py` changed in the execution set. All nine protected science files match the pre-round-4 baseline. The shared QC code already enumerates only free parameters; a direct regression exercises that code with a frozen nuisance on a bound and then with the same nuisance freed. No QC gate changed.

The R5 adapter had disabled optional index refinement. MEDIUM now gates it at the inherited `free_index_refit_ts=10`: first retain the Γ=2 fit and profile UL, then request the shared kernel’s free-index fit without repeating the UL scan. Only free-fit diagnostics and index values are copied back. SHORT and LONG retain their existing R5 behavior. Regression cases cover below/exactly/above threshold and preserve Γ=2 outputs.

The round-3 `R5State.replan` / P3 refresh path is reused unchanged. A regression starts with old LONG plans and published diagnostics at 200000 and 864000 s, records both LONG and MEDIUM plans, queues FINAL reruns, and verifies the old record bytes survive. A second replan is idempotent.

New tests: `engine/tests/test_r5_round4.py` (15 cases). Existing tests updated: `test_recipe_duration` now expects MEDIUM at 100001 s; `test_long_prep_own_bounds_no_floor` moves its LONG case above 30 d; the preview cost-cache fixture includes MEDIUM. No tests removed. The first combined run exposed tuple/list instability; this was fixed before any C4 fit.

### C4 real fits

The same copied SN archive supplies both synthetic CCSNe at RA 186.609°, Dec 8.394°, each with a 500-s qualifying optical bracket. Mock FSSC preserves original FITS column definitions and SAA gaps, clips photons/GTIs by query and clock, and delivers overlapping FT2 rows. HTTP and socket connections are blocked. One live `fermitools.lock` is held around the entire serial replay.

There are 22 preparation/measurement calls: the requested 13 MEDIUM and one LONG, plus eight supporting SHORT bins for (a), allowing the ordinary runner publication, FINAL promotion, D17 and cleanup path. Every fit has tool arguments, photon count, in-view livetime, model freedoms, cube counts, timings, raw likelihood/QC and code identity in [the C4 receipt](phase3_round4_progress.json) and its `real_fit_receipt.json`. [Tool log](replay_phase3_round4.log).

#### (a) T0 = 813000000: cumulative fits versus round-2 LONG diagnostics

Flux and profile UL95 are photon fluxes in 100 MeV–100 GeV (ph cm⁻² s⁻¹). Failed-QC estimates remain diagnostic. Fit status is the optimizer return code.

| t_k (s) | MEDIUM TS_g2 | Flux | UL95 | QC | Fit status | Old LONG TS_g2 | Flux | UL95 | QC | Fit status |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---:|
| 200000 | 0 | 9.7629e-12 | 5.972858e-08 | PASS | 0 | 0 | 7.200729e-14 | 6.683304e-08 | FAIL | 0 |
| 300000 | 0 | 3.416608e-11 | 6.27458e-08 | PASS | 0 | 0 | 1.203651e-11 | 5.351506e-08 | FAIL | 0 |
| 400000 | 0 | 3.394207e-12 | 4.715241e-08 | PASS | 0 | 0 | 2.047143e-16 | 4.546842e-08 | FAIL | 0 |
| 500000 | 0 | 2.918212e-11 | 4.519019e-08 | PASS | 0 | 0 | 4.621107e-14 | 3.821572e-08 | FAIL | 0 |
| 600000 | 0 | 2.883028e-12 | 3.309832e-08 | PASS | 0 | 0 | 1.173579e-13 | 2.756721e-08 | FAIL | 0 |
| 700000 | 0 | 6.830324e-13 | 2.949557e-08 | PASS | 0 | 0 | 2.87075e-13 | 2.278606e-08 | FAIL | 0 |
| 800000 | 0 | 4.612228e-12 | 2.329272e-08 | PASS | 0 | 0 | 1.428823e-13 | 2.08059e-08 | FAIL | 0 |
| 864000 | 0 | 1.45809e-12 | 2.008996e-08 | PASS | 0 | 0 | 5.547814e-19 | 1.821224e-08 | FAIL | 0 |

#### (b) T0 = 810000000: 30-day boundary

| t_k (s) | Role | Duration (s) | Recipe | TS_g2 | Flux | UL95 | QC | Fit status |
|---:|---|---:|---|---:|---:|---:|---|---:|
| 1000000 | bin | 136000 | MEDIUM | 1.106769 | 5.187047e-08 | 1.599321e-07 | PASS | 0 |
| 1000000 | cum | 1000000 | MEDIUM | 0 | 1.934312e-12 | 2.323113e-08 | PASS | 0 |
| 2000000 | bin | 1000000 | MEDIUM | 0 | 7.395055e-10 | 4.315415e-08 | PASS | 0 |
| 2000000 | cum | 2000000 | MEDIUM | 0 | 2.553307e-11 | 1.928556e-08 | PASS | 0 |
| 2678400 | bin | 678400 | MEDIUM | 0 | 9.939682e-12 | 2.47948e-08 | PASS | 0 |
| 2678400 | cum | 2678400 | LONG | 0 | 1.928975e-15 | 4.657294e-09 | FAIL | 0 |

MEDIUM QC: **13/13 PASS**. No MEDIUM failures.

The 31-day LONG fit returned optimizer status 0 but failed the unchanged QC gate: `IsoDiffuse:Normalization` is at its lower bound (0.010004434 versus 0.01), and the errors of `4FGL J1215.1+0731:Prefactor` and `4FGL J1226.7+0637:norm` exceed the allowed relative-error threshold. These estimates and the UL remain diagnostics; the event page does not present them as accepted measurements.

No recipe or bound was adjusted after examining fit outcomes. QC success on these fields does not supply reference reproduction or trial calibration.

SN_field_C4: 9 mock FSSC submits; all 8 requested checkpoints reached FINAL; 0 extra fits during FINAL. [Event page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round4_replay/r5_products/da7bcd410fbeab5cc09e61eb/index.html).

SN_boundary_C4: 4 mock FSSC submits; all 3 requested checkpoints reached FINAL; 0 extra fits during FINAL. [Event page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round4_replay/r5_products/e3c7ae654d77c81e999b5832/index.html).

### Execution provenance and preservation

All 22 calls and published C4 measurements use final execution `dep_set_sha=7b30b804be5618e8f4bc33c88cd26384b8ad090fbace4f3b7b9129979e9fa992`. The full source snapshot and identity are in `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round4_replay/execution/7b30b804be5618e8f4bc33c88cd26384b8ad090fbace4f3b7b9129979e9fa992/`. The harness checks the execution identity immediately before and after each fit and at completion. No execution-set file changed after a C4 fit; no diff exception is needed.

All 5053 protected round-3 evidence files remain byte-identical, including the replay tree, JSON receipts, pytest output and replay source/log. The live ledger remains `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`. [Preservation checks](phase3_round4_invariants.json).

Final artifact verification passes for all 22 FINAL summaries: immutable-record and model hashes, analytic XML flux/error checks, and reconstruction of the profile UL crossing. The existing analytic validator includes Fermitools' documented 100-node logarithmic quadrature factor; a bare exact integral differs by 0.04055%. The old LONG diagnostics also appear as SUPERSEDED in the replanning fixture's rendered history. [Artifact verification](phase3_round4_artifact_validation.json).

Review files: [execution/test diff from round 3](phase3_round4.patch), [new regression tests](../../engine/tests/test_r5_round4.py), [C4 harness](replay_phase3_round4.py), and [report/cost collector](summarize_phase3_round4.py).

### Measured costs, cleanup and forecast

| Recipe | Fits | Mean prep+fit (s) | Median (s) | Total (s) | Mean retained bytes / fitted window |
|---|---:|---:|---:|---:|---:|
| SHORT | 8 | 119.15 | 118.18 | 953.17 | 28621 |
| MEDIUM | 13 | 328.11 | 327.02 | 4265.46 | 155648 |
| LONG | 1 | 352.73 | 352.73 | 352.73 | 159042 |

All C4 samples are retained in [phase3_costs.json](phase3_costs.json) under `round4`; [compact costs](phase3_round4_costs.json). The active forecast retains C3 SHORT/LONG/IMAGE means and adds the mean of all 13 C4 MEDIUM fits. It excludes transfer time, deep products and future changed-input refits.

| Event | Checkpoint (s) | Recipes (bin / cum) | Run bytes before cleanup | Run bytes after cleanup |
|---|---:|---|---:|---:|
| SN_field_C4 | 200000 | SHORT / MEDIUM | 489855614 | 184217 |
| SN_field_C4 | 300000 | SHORT / MEDIUM | 490803176 | 184263 |
| SN_field_C4 | 400000 | SHORT / MEDIUM | 491782402 | 184289 |
| SN_field_C4 | 500000 | SHORT / MEDIUM | 492781747 | 184274 |
| SN_field_C4 | 600000 | SHORT / MEDIUM | 493786875 | 184282 |
| SN_field_C4 | 700000 | SHORT / MEDIUM | 494771848 | 184295 |
| SN_field_C4 | 800000 | SHORT / MEDIUM | 495745284 | 184291 |
| SN_field_C4 | 864000 | SHORT / MEDIUM | 496384647 | 184294 |
| SN_boundary_C4 | 1000000 | MEDIUM / MEDIUM | 950022084 | 311242 |
| SN_boundary_C4 | 2000000 | MEDIUM / MEDIUM | 960079079 | 311279 |
| SN_boundary_C4 | 2678400 | MEDIUM / LONG | 967092426 | 314708 |

D17 ran normally: 11 completed acquisition manifests reclaimed 56,260,131 bytes, with the latest acquisition of each event retained. Run cleanup produced 22 manifests and removed 6,820,732,800 bytes. The receipt enumerates all paths, SHA256s and deleted byte counts. Outside `r5_data/` and `r5_runs/`, the scratch-tree hash was unchanged across the final cleanup pass: `294777cdba6fc7b807e2e638348fce62189aec4a33f4857a870eb6865718db6a`.

Copied-live-ledger dry-run: 0.000 admitted lane-hours; 110.336 conditional mapped/unmerged lane-hours. The 1309-checkpoint conditional workload has 2208 SHORT, 397 MEDIUM, 13 LONG windows. One revision retains approximately 0.118 GiB in cleaned run directories; published products, PFILES, latest acquisitions and further revisions add space. [Full backlog and hold-scenario forecast](schedule_phase3_round4_dry_run.json).

### Remaining scope

The PI ruling resolves the pending ≤30-day nuisance choice. MEDIUM retains its NOT_VALIDATED stamp; LONG remains NOT_VALIDATED, and any LONG QC failures remain diagnostic. D50, peak-based clocks and trial calibration remain outside this round. The separate round-3 review was not awaited or incorporated.

## Round 5

Authority: [round-5 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round5_fixes.md). Earlier briefs remain in force. The frozen-nuisance recipes, selection cuts and protected likelihood kernel are unchanged. This round adds lifecycle fixes, result provenance and Sun diagnostics.

**567 tests passed, zero failed**, running `engine/tests code/tests` together. [Combined test log](pytest_phase3_round5.txt). Real fits used activated `threeML`, mock FSSC, blocked HTTP/socket connections, and serial sessions holding the live `fermitools.lock`. No live scheduling, project commit, launchd change or `.env` access occurred.

### Review reproduction and dispositions

The supplied repros were retargeted to the initial round-4 worktree before implementation; logs are in [before/](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/before). The documentation-only refit-storm repro was additionally run against the saved round-4 source: it queued all 27 FINAL checkpoints over four cycles. The nine required majors each have an expected assertion failure on the original round-3 snapshot (12 parameterized failures, zero import failures), and all pass on the final source. [Major-fix negative controls](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/major_regressions_original_round3.txt).

The table uses underscore-normalized finding IDs in test names. The C3 correction item is checked by the real `c5` harness, with its numerical assertions and immutable receipts. Every entry below is fixed; none is rejected.

| id | status | test / evidence | file:line |
|---|---|---|---|
| disk-1 | fixed | `test_disk_1_enospc_waits_without_incident` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_disk.py:67)) | [engine/r5_runner.py:70](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:70) |
| disk-2 | fixed | `test_disk_2_interrupted_running_prep_reclaimed_before_low_guard` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_disk.py:331)) | [engine/r5_daemon.py:264](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:264) |
| disk-3 | fixed | `test_disk_3_measurement_waits_without_attempt` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_disk.py:111)) | [engine/r5_runner.py:70](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:70) |
| disk-4 | fixed | `test_disk_4_deletion_3_single_reprepare_actual_run` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_disk.py:196)) | [engine/r5_runner.py:262](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:262) |
| disk-5 | fixed | `test_disk_5_startup_validation` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_disk.py:230)) | [engine/r5_daemon.py:250](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:250) |
| disk-6 | fixed | `test_disk_6_cleanup_pfiles_and_published_duplicates` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_disk.py:255)) | [engine/r5_safety.py:266](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:266) |
| deletion-1 | fixed | `test_deletion_1_partial_cleanup_reprepares` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_deletion.py:115)) | [engine/r5_recipes.py:12](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:12) |
| deletion-2 | fixed | `test_deletion_2_deletion_4_symlink_configuration_error` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:133)) | [engine/r5_safety.py:27](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:27) |
| deletion-3 | fixed | `test_deletion_3_one_repreparation` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_deletion.py:110)) | [engine/r5_runner.py:262](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:262) |
| deletion-4 | fixed | `test_deletion_2_deletion_4_symlink_configuration_error` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:133)) | [engine/r5_safety.py:27](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:27) |
| deletion-5 | fixed | `test_deletion_5_pinned_directory_survives_parent_swap` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_deletion.py:147)) | [engine/r5_safety.py:161](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:161) |
| state-coinc-deep-withdrawn-at-final | fixed | `test_state_coinc_deep_withdrawn_at_final` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:82)) | [engine/r5_runner.py:198](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:198) |
| state-offgrid-extension-reverted-next-poll | fixed | `test_state_offgrid_extension_reverted_next_poll` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:12)) | [engine/r5_state.py:189](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:189) |
| state-coincidence-trigger-moves-later | fixed | `test_state_coincidence_trigger_moves_later` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:50)) | [engine/r5_runner.py:238](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:238) |
| state-render-failure-reclassifies-final | fixed | `test_state_render_failure_reclassifies_final` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:133)) | [engine/r5_products.py:188](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_products.py:188) |
| state-gap-delivery-reopens-final | fixed | `test_state_gap_delivery_reopens_final` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:182)) | [engine/r5_runner.py:164](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:164) |
| state-carry-from-unexposed-cum | fixed | `test_state_carry_from_unexposed_cum` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:212)) | [engine/r5_runner.py:207](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:207) |
| state-carried-row-wrong-finality | fixed | `test_state_carried_row_wrong_finality` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:236)) | [engine/r5_render.py:47](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_render.py:47) |
| state-recipe-change-then-anchor-change-resets-final | fixed | `test_state_recipe_change_then_anchor_change_resets_final` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_state.py:260)) | [engine/r5_state.py:216](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:216) |
| acquisition-dead-pending-forever-starves-final | fixed | `test_acquisition_dead_pending_forever_starves_final_fairness` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_dead_pending_starves_final.py:10)) | [engine/r5_data.py:437](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:437) |
| acquisition-final-uses-older-delivery-than-provisional | fixed | `test_acquisition_final_uses_older_delivery_than_provisional_runner` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_final_older_runner.py:19)) | [engine/r5_data.py:391](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:391) |
| acquisition-dataconflict-delivery-wedges-event | fixed | `test_acquisition_dataconflict_delivery_wedges_event` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_dataconflict.py:21)) | [engine/r5_data.py:401](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:401) |
| acquisition-sibling-checkpoints-duplicate-submits | fixed | `test_acquisition_sibling_checkpoints_duplicate_submits` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_dup_submit.py:10)) | [engine/r5_data.py:424](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:424) |
| acquisition-content-error-drops-pending-truncated-fits-code-incident | fixed | `test_acquisition_content_error_drops_pending_truncated_fits_code_incident` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_download_error.py:23)) | [engine/r5_data.py:64](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:64) |
| acquisition-hard-kill-loses-pending | fixed | `test_acquisition_hard_kill_loses_pending` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_kill.py:6)) | [engine/r5_data.py:424](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:424) |
| acquisition-abandoned-pending-dirs-never-reclaimed | fixed | `test_acquisition_abandoned_pending_dirs_never_reclaimed` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_orphan_pending.py:26)) | [engine/r5_safety.py:229](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:229) |
| acquisition-budget-shortened-timeout-misclassified | fixed | `test_acquisition_budget_shortened_timeout_misclassified` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/round5_acquisition/test_repro_budget_timeout.py:16)) | [engine/r5_data.py:125](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:125) |
| daemon-1 | fixed | `test_daemon_1_policy_reread_saved_environment_explicit` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:15)) | [engine/r5_daemon.py:111](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:111) |
| daemon-2 | fixed | `test_daemon_2_gcn_and_source_round_robin` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:40)) | [engine/r5_daemon.py:58](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:58) |
| daemon-3 | fixed | `test_daemon_3_environment_identity_bounded_P3` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:56)) | [engine/r5_identity.py:35](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_identity.py:35) |
| daemon-4 | fixed | `test_daemon_4_operational_doc_change_only_restarts` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:79)) | [engine/r5_identity.py:14](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_identity.py:14) |
| daemon-5 | fixed | `test_daemon_5_autofix_holds_behavior` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:86)) | [engine/r5_autofix.py:11](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_autofix.py:11) |
| daemon-6 | fixed | `test_daemon_6_real_missing_credentials` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:111)) | [engine/r5_daemon.py:238](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:238) |
| daemon-7 | fixed | `test_daemon_7_zero_TTL_no_cache_write` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:118)) | [engine/orcus.py:118](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/orcus.py:118) |
| daemon-8 | fixed | `test_daemon_8_nonfinite_interval` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_daemon.py:126)) | [engine/r5_daemon.py:247](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:247) |
| C3-correction-inert | fixed | `c5` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/audits/orcus_pipeline_2026-10-23/replay_phase3_round5.py:92)) | [engine/r5_runner.py:84](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:84) |
| R4-1 | fixed | `test_R4_1_free_index_refit_preserves_Gamma2_XML` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_science.py:13)) | [engine/r5_recipes.py:128](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:128) |
| R4-2 | fixed | `test_R4_2_three_hand_checked_FT2_epochs` ([test](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round5_science.py:27)) | [engine/r5_data.py:343](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:343) |

Operational behavior now enforced: saved/environment policies are re-read each cycle; GCN polling precedes a persisted source round-robin cursor; startup configuration errors exit 78 before polling. Pending FSSC queries have a six-hour age bound, a 120-second per-item poll cap, durable event/geometry sharing and lower retry priority than FINAL/P3 work. Invalid/truncated/conflicting deliveries cannot poison future reuse. Disk exhaustion waits without an incident or consumed attempt.

Cleanup runs at startup and between cycles, independently for acquisitions and prepared runs. Recovery precedes the low-space guard. Any cleanup manifest or missing recipe input invalidates reuse; `prep_meta.json` determines binned mode. The sentinel is deleted first, and pinned directory descriptors prevent a parent-symlink swap from redirecting unlink. Shared cumulative re-preparation occurs once per claim. PFILES and already-published duplicate product directories are reclaimed. Symlinked `r5_data`/`r5_runs` are configuration errors.

Records and pointers persist relative paths; the loader rebases older R5 paths after relocation. Rendering errors are logged without changing checkpoint state. Coincidence identity follows the GCN event, retaining its earlier trigger while that match survives. First-trigger cumulative/deep products survive FINAL/P3/delivery reruns, including unexposed bins. Recipe-only replanning preserves FINAL state and the prior result.

Existing test adaptations: the missing-credentials daemon test now expects exit 78; a persisted-pointer assertion resolves its relative path; the round-4 catalog fixture selects its actual catalog through `RUBINLAT_FGL`. One empty placeholder test from the reviewer package was removed. No substantive existing test was removed. [Source and test diff from round 4](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/changes_from_round4.patch).

### C5: in-view FT2 correction and FINAL refits

The GRB replay uses all 17 checkpoints from 1000 to 80000 s. Original GRB photons and in-window GTIs/FT2 are preserved. Later global GTI/FT2 rows from the copied SN archive demonstrate FINAL maturity only; no photons are added and all GRB fits end by 80000 s. Two mock submits cover the initial backlog; a third acquisition plants the correction.

The corrected FT2 row is MET **813357294.600000** (START 813357279.600000, STOP 813357309.600000), inside the 4000–5000 s bin. Its source off-axis angle is **58.799824°**, zenith angle **47.170410°**, LIVETIME **26.663770929 s**, and FT1-GTI overlap **30.000000000 s**. It passes θ <65° and the SHORT ROI-zenith limit of 93°. Changing DATA_QUAL from 1 to 0 removes **26.663770929 s** of prorated in-view livetime.

Unlike the earlier C3 row at MET 813356664.6 (83.9° off-axis), this correction changes both measured livetime and exposure. Values below come from the before/after published records; exposure has units cm² s. All affected cumulative windows and the 5000-s bin lose exactly the independently integrated row livetime within 1 μs.

| t_k (s) | role | revision | livetime before → after (s) | exposure before → after |
|---|---|---|---|---|
| 5000 | bin | 2 → 3 | 466.143827452 → 439.480056523 | 1243890.34308 → 1188114.85441 |
| 5000 | cum | 2 → 3 | 982.567623455 → 955.903852526 | 3447150.85781 → 3391349.3764 |
| 6000 | cum | 2 → 3 | 1872.476910352 → 1845.813139423 | 7453128.39158 → 7397306.45653 |
| 7000 | cum | 2 → 3 | 1948.705030813 → 1922.041259883 | 7753746.58148 → 7697924.79241 |
| 10000 | cum | 2 → 3 | 1948.705030813 → 1922.041259883 | 7809100.24499 → 7753279.4762 |
| 20000 | cum | 2 → 3 | 5108.852229298 → 5082.188458368 | 19952965.2253 → 19897146.014 |
| 30000 | cum | 2 → 3 | 8334.358209138 → 8307.694438209 | 32803880.4495 → 32748060.9592 |
| 40000 | cum | 2 → 3 | 11446.634522285 → 11419.970751355 | 45230539.7429 → 45174718.939 |
| 50000 | cum | 2 → 3 | 13524.012894586 → 13497.349123657 | 53039364.1475 → 52983544.0779 |
| 60000 | cum | 2 → 3 | 16598.182337479 → 16571.518566550 | 65593916.0595 → 65538093.2789 |
| 70000 | cum | 2 → 3 | 19890.429594019 → 19863.765823089 | 78750262.0813 → 78694441.383 |
| 80000 | cum | 2 → 3 | 23180.707802036 → 23154.044031107 | 91617102.6696 → 91561281.7297 |

Before the correction, all 23 first-pass GRB measurements exactly reproduce the round-3 photon counts, livetime, exposure, TS_g2, flux and profile UL95 on the same native inputs. [Unchanged-input comparison](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/initial_number_comparison.json).

Every carry resolves the current source record after the correction:

| carrying t_k (s) | source t_k (s) | current source revision | record |
|---|---|---|---|
| 2000 | 1000 | 2 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/73405e619ed2692feb0b2d11/1000_cum/SUMMARY/r2/record.json) |
| 3000 | 1000 | 2 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/73405e619ed2692feb0b2d11/1000_cum/SUMMARY/r2/record.json) |
| 4000 | 1000 | 2 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/73405e619ed2692feb0b2d11/1000_cum/SUMMARY/r2/record.json) |
| 8000 | 7000 | 3 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/73405e619ed2692feb0b2d11/7000_cum/SUMMARY/r3/record.json) |
| 9000 | 7000 | 3 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/73405e619ed2692feb0b2d11/7000_cum/SUMMARY/r3/record.json) |

All 17 requested checkpoints finish FINAL. C5 ran **35 real preparation/measurement calls**, totaling **4026.883 s**. QC: **35/35 PASS**. It used 3 mock FSSC submissions. The FINAL pass reuses unchanged numbers; the corrected delivery queues and executes the affected FINAL reruns.

| pass | checkpoints | fits | wall time (s, including products/state) |
|---|---|---|---|
| PROVISIONAL | 17 | 23 | 2775.213 |
| FINAL | 17 | 0 | 50.291 |
| delivery_changed | 13 | 12 | 1565.019 |

[GRB event page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/73405e619ed2692feb0b2d11/index.html) · [all tool arguments, measurements and model hashes](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science_progress.json) · [serial C5/initial-probe log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/replay.log) · [additional MEDIUM-probe log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/refinement.log).

### R4-1: real MEDIUM free-index refinement

The adapter writes the second kernel call into `index_refit/`, checks that the original fixed-Γ model hash is unchanged, and retains `model_free.xml` separately. The protected likelihood kernel is unchanged. Each trial is a cumulative MEDIUM adapter probe at the ordinary 2,000,000-s checkpoint. Other checkpoint jobs and optional deep products are not executed by this demonstrator; its SUMMARY, IMAGE and event page are published explicitly.

The suggested source and the first nearby alternative both fell below TS=10. Their results and the initial harness stop are preserved in [initial_two_probe_results.json](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/initial_two_probe_results.json). A separate [continuation harness](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/audits/orcus_pipeline_2026-10-23/replay_phase3_round5_refinement.py) adds brighter catalog targets/windows selected from >1 GeV photons after GTI, quality/config and ROI-zenith cuts. The selection search used conservative 90° photon-zenith and 75° source-zenith limits; the actual fits keep the unchanged MEDIUM 100° photon-zenith and 85° ROI-zenith limits. It leaves every engine file and earlier fit untouched. These data-selected trials are adapter checks, not detection claims.

Each synthetic target is at its catalog source position (0° offset, within the 0.1° exclusion radius). The archive is limited to a 15° circle about (186.609°, 8.394°). The missing ROI fraction is calculated by integrating the overlap of two equal spherical caps; these are adapter validation fits, not catalog flux measurements.

| catalog target | window MET start | TS_g2 | TS_free | Γ ± error | QC / free QC | ROI outside archive |
|---|---|---|---|---|---|---|
| 4FGL J1223.5+0818 | 802563136 | 0.412406657 | — | 2 (fixed) | PASS / None | 3.053734% |
| 4FGL J1223.0+1100 | 802347747 | 0.213137029 | — | 2 (fixed) | PASS / None | 11.545115% |
| 4FGL J1239.5+0443 | 807835611 | 568.961801 | 615.625899 | 2.44161721 ± 0.0680903987 | PASS / PASS | 20.596602% |

4FGL J1239.5+0443: `model_g2.xml` SHA256 before refinement `a48f9271b086a667a2520fca1891aecf0aab0ad2d65513064043903d0779e2eb`; after refinement `a48f9271b086a667a2520fca1891aecf0aab0ad2d65513064043903d0779e2eb`. The hashes are identical. `gamma_fixed=False`, `free_index_refit_requested=True`.

[SUMMARY record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/c792513feb033249f1523632/2000000_cum/SUMMARY/r1/record.json) · [fixed-Γ XML](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_runs/116/free_index_probe/cum/model_g2.xml) · [free-index XML](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_runs/116/free_index_probe/cum/model_free.xml) · [event page showing TS_free, Γ and its error](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/science/r5_products/c792513feb033249f1523632/index.html).

### R4-2: Sun diagnostics, with unchanged science

Every fitted window records the minimum and LIVETIME-weighted mean Sun–target separation from FT2 RA_SUN/DEC_SUN over FT1 GTIs, valid DATA_QUAL/LAT_CONFIG and the recipe ROI-zenith cut. FINAL recomputes both, including when measurement numbers are promoted without a new fit. No ephemeris transform, extra cut or solar model is introduced. `sun_flag_deg` defaults to 25 and can be changed through the policy layers.

The page warning is exactly: “Sun within N° of the target during this window; the background model omits solar emission.” Three hand-constructed FT2 epochs test 20°, 90° and 180°, plus partial-row weighting and a DATA_QUAL change. Three native archive rows are checked independently with scalar haversine/atan2 against the implementation’s dot-product/arccos:

| FT2 START MET | RA_SUN | DEC_SUN | manual separation (deg) | recorded min / mean (deg) | warning |
|---|---|---|---|---|---|
| 812087608.6 | 182.49704 | -1.0814898 | 10.324023545 | 10.324033737 / 10.324033737 | yes |
| 810560586.6 | 166.633438 | 5.72305155 | 19.999905997 | 19.999898911 / 19.999898911 | yes |
| 797485660.6 | 18.3987999 | 7.7903471 | 159.999938872 | 159.999923706 / 159.999923706 | no |

The largest difference is 0.0545987108 arcsec, consistent with native float32 FT2 coordinates and far below the warning’s 0.1° rounding. [Native-epoch check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/sun_epoch_validation.json).

### Provenance, preservation and cleanup

All reported fits use final `dep_set_sha=91d20a8738827b99d3353425ca58dba74660d187e775da96caf12c277c0780bf`. The identity includes catalog/diffuse content hashes, all 583 CALDB entries, the Fermitools conda version/build (2.2.0, py39h5f0296b_0; fermitools-data 0.18). Each record carries these values; changes follow the existing bounded eight-item P3 path. Operational approval/patch modules remain restart-sensitive but are excluded from science identity.

Before the final replay, one 1000-s trial exposed an additional startup-recovery ordering issue. Its 110.532-s fit and aborted run are preserved in [superseded_startup_probe/](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/superseded_startup_probe). The fix was completed and the entire final replay restarted from a fresh root. That trial is excluded from the reported fit count; every affected fit was repeated under final source. No execution-set file changed during the final replay.

All 6865 round-3/round-4 evidence files and all protected science files remain byte-identical. The live ledger remains `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`. 111 immutable records pass file/model hash checks; 61 fixed-Γ summaries pass independent analytic XML flux/error checks. Persisted R5 records and pointers contain no absolute paths into the scratch data root. [Preservation checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/invariants.json) · [Artifact checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/artifact_validation.json). All replay event pages also render after copying the complete data root, with every local link resolved. [Real-product relocation check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/relocation_validation.json).

Measured preparation/fit costs (individual samples remain in the receipt):

| recipe | calls | total (s) | mean (s) | median (s) |
|---|---|---|---|---|
| MEDIUM | 3 | 1003.121 | 334.374 | 337.842 |
| SHORT | 35 | 4026.883 | 115.054 | 114.919 |

Completed run manifests: 93; reclaimed run-file bytes: 699,376,766. Actual current storage is 1,436,895,888 bytes in `r5_runs` (1,429,874,520 excluding harness-only fit receipts), 50,275,819 in published products, and 39,400,040 in acquisitions. These totals include the MEDIUM adapter probe’s retained validation inputs. The earlier 0.099/0.118-GiB projections were run-directory subtotals, not full operational disk requirements. Product revisions, provenance, current acquisitions and validation inputs must also be counted; PFILES and published output duplicates are now cleaned by the normal runner. [Measured costs/storage](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/costs.json). The existing forecast model is preserved; the bright-source refinement sample is recorded separately rather than silently changing its meaning.

### Updated run-storage projection

Current cleanup was run on copies of the real C5/MEDIUM runs and the round-4 LONG run. The adapter-only copied checkpoints were retired to make their verified products eligible for cleanup; no bin measurements were invented and the actual replay roots were untouched. This measures retained models, preparation metadata and cleanup manifests, including role PFILES and duplicate-product manifests. Harness-only fit receipts are excluded.

| Recipe | Samples | Logical bytes / fitted window | Allocated bytes / fitted window | Conditional backlog windows | Projected allocated GiB |
|---|---:|---:|---:|---:|---:|
| SHORT | 35 | 22399 | 39556 | 2208 | 0.081341 |
| MEDIUM | 3 | 211979 | 232107 | 397 | 0.085818 |
| LONG | 1 | 148724 | 163840 | 13 | 0.001984 |

The mapped/unmerged conditional backlog has 1309 checkpoints, counted by bin/cumulative window so mixed recipes are handled correctly. One fit revision projects to **0.169142 GiB** of allocated cleaned run storage. This is a subtotal: published products, state/log/site files, current acquisitions, source snapshots and archives require separate capacity. The existing admission holds remain unchanged. [Projection and measured samples](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/disk_projection.json).

### Live-command footprint on copied roots

These commands ran against separate copies of the live data root, with HTTP blocked and dummy credentials. The live root and git index were not modified. SQLite sidecar creation/removal was observed at statement/commit/close boundaries, in addition to durable file hashes.

| command | created | modified | deleted | blocked network attempts |
|---|---|---|---|---|
| schedule --dry-run --live | none | none | none | 0 |
| schedule --live | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 |
| daemon --once --live | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/daemon_heartbeat.json<br>state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 |

[Full footprint, transient writes and hashes](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round5_replay/footprint.json). All three exit 0. The successful-response TTL=0 regression separately verifies that Orcus creates no cache directory; blocked network alone would not establish that.

MEDIUM and LONG retain their NOT_VALIDATED stamps. The new Sun warning records the known frozen-background limitation; any solar-model or nuisance-policy change still requires the separate PI ruling. No science recipe was adjusted to obtain a passing fit.

## Round 6

Authority: [Round-6 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round6.md) and [Round-5 verification](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round5_verify.json). PI rulings dated 2026-10-26: “Cut now, template later”; LONG uses the “Same rule as MEDIUM”.

**589 tests passed / 0 failed**, with `engine/tests code/tests` run together. All **22 Round-6 regression cases fail on the untouched Round-5 snapshot and pass on the final source**; none fails at import/collection. [Combined tests](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/pytest_final.txt) · [New regressions](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/pytest_new_final.txt) · [Round-5 negative controls](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/pytest_negative_round5_final.txt) · [Snapshot SHA and 181 unchanged original code files](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/negative_snapshot_validation.json).

| id | status | test name | file:line |
|---|---|---|---|
| R5-1 | done | [test_R5_1_live_catalog_error_exit_and_heartbeat](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round6.py:36) | [engine/r5_daemon.py:239](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:239) |
| R5-2 | done | [test_R5_2_only_explicit_saved_default_evolves_and_legacy_is_explicit](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round6.py:56) | [engine/r5_daemon.py:126](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:126) |
| R5-3 | done | [test_R5_3_medium_CLI_cut_reaches_record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round6.py:191) | [engine/r5_runner.py:113](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:113) |
| P1 | done | [test_P1_runner_final_recomputes_exclusion_and_page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round6.py:140) | [engine/r5_recipes.py:49](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:49) |
| P2 | done | [test_P2_LONG_real_adapter_threshold_and_isolated_XML](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round6.py:173) | [engine/r5_recipes.py:133](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:133) |

### Configuration, policy and recipe identity

`RUBINLAT_FGL` is explicit in the plist and the Exact live commands above. Mutating `schedule --live` and `daemon --live` open and verify the resolved FITS catalog before polling or schema changes. Missing or unreadable catalogs produce exit 78 and `configuration_error` in `state/daemon_heartbeat.json`. Dry-run remains read-only. The plist was not loaded.

`state/r5_policies.json` now saves only previously saved keys and CLI-explicit keys. Environment values remain cycle-local. The merged order is CLI > environment > saved > code defaults; the daemon gives its effective view to the runner. A Round-5 flat file has no provenance, so **every existing saved value is treated as explicit, including values equal to Round-5 defaults**. The live root has no policy file to migrate.

Each window records `sun_flag_deg` and `sun_cut_deg` in its recipe settings. MEDIUM defaults to a 25° cut; SHORT/LONG record a null cut and retain the flag. Recipe settings enter both the plan fingerprint and cached science digest. Source/policy changes take the existing bounded eight-item P3 path and preserve FINAL status while queuing reruns. FINAL recomputes the pre-cut Sun diagnostics and removed livetime, including promotion without another fit.

The protected likelihood kernel and nine protected science files are unchanged. Existing test expectations were updated only for sparse policy saves, the additional recipe keys, a realistic FT2 Sun fixture, and the decided LONG refit. No prior test was removed.

### P1: real MEDIUM positive controls

The control target is 4FGL J1239.5+0443 at (189.885406°, 4.72840023°), using the same data-selected bright-source epoch as Round 5. These are adapter checks, not detection or catalog-flux claims. The MEDIUM interval is MET 807835611–809835611 (2,000,000 s).

The final recipe actually executed `gtmktime` with `&& ANGSEP(RA_SUN,DEC_SUN,ra,dec)>25`. The output GTIs feed the events, livetime cube, exposure and likelihood. Independent NumPy haversine/atan2 separation was evaluated for **every FT2 row** and compared with output-GTI row membership and prorated overlap; production uses dot-product/arccos. This differs at the primitive, as required by bug B-39.

| control | FT2 rows | rows overlapping pre-cut selected GTIs | NumPy kept | gtmktime kept | mismatches | overlap mismatches | within 1e-6° of cut |
|---|---:|---:|---:|---:|---:|---:|---:|
| medium_native | 64571 | 57201 | 57201 | 57201 | 0 | 0 | 0 |
| medium_partial | 64571 | 57201 | 54096 | 54096 | 0 | 0 | 0 |
| medium_all | 64571 | 57201 | 42883 | 42883 | 0 | 0 | 0 |

| control | edited in-view rows | edited MET range | expected removed livetime (s) | recorded removed livetime (s) | fraction removed |
|---|---:|---|---:|---:|---:|
| medium_partial | 3105 | 808338782.600000–808827922.600000 | 84885.591664872 | 84885.591664872 | 21.614848% |
| medium_all | 14318 | 807835593.600000–809835638.600000 | 392718.886412874 | 392718.886412873 | 100.000000% |

Only RA_SUN/DEC_SUN changed in copied window FT2 files, placing the Sun about 10° from the target. All other decoded columns compare byte-for-byte at the array level. The partial edit selects in-view rows in the middle-quarter MET block; the all edit covers every in-view row. Native archive and unedited window files remain intact. Removed-livetime sums agree to better than 3×10⁻¹⁰ s; the residual is floating-point summation. [Column-byte, edited-row and page-link checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/sun_edit_validation.json). [Every partial-edit row and prorated livetime](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/partial_edited_rows.json) · [Every all-edit row](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/all_edited_rows.json).

The native control contains 6988 selected photons; the partial control contains 5711. **1277 photons were removed**, exactly matching the 1277 FT1 events in the edited row times after the other cuts. The comparison uses gtselect's FT1 events, their GTIs and exact RUN_ID/EVENT_ID sets; it does not estimate counts from livetime. Integrated target exposure changes from 1.48151082e+09 to 1.2002849e+09 cm² s (18.982374% removed).

| control | photons | in-view livetime (s) | pre-cut Sun min / mean (deg) | TS_g2 | TS_free | Γ ± error | flux / UL95 (ph cm⁻² s⁻¹) | QC / free QC |
|---|---:|---:|---|---:|---:|---|---|---|
| medium_native | 6988 | 392718.886413 | 30.8788025 / 41.7367309 | 568.962063 | 615.626234 | 2.44161749 ± 0.0680903919 | 3.03578895e-07 / 3.10781403e-07 | PASS / PASS |
| medium_partial | 5711 | 307833.294748 | 10.0000036 / 39.8665433 | 491.069481 | 532.044271 | 2.44948671 ± 0.0750594648 | 3.18876058e-07 / 3.60706529e-07 | PASS / PASS |

The all-in-view edit produces **`excluded_sun`**, zero surviving in-view livetime and no TS, flux or upper limit. It remains distinct from `no_exposure`. Some out-of-view GTIs can remain; they do not justify an upper limit. The page shows “excluded: Sun” and the required removal sentence. The runner regression also starts with a fitted PROVISIONAL result, changes the FT2, then verifies FINAL exclusion, stale-product retirement and preservation of the old immutable record.

A fractional-livetime regression prevents a false positive exposure of roughly 6e-11 s when all rows are removed: surviving livetime is summed directly, rather than obtained by subtracting two large sums.

### P2: real LONG index refit

The SN_field FT1 GTIs span MET 797139160.899349–814503291.098353, or 17364130.199004 s. They cover the real **3,000,000-s LONG** control at the same target and start time. Its ROI falls **20.596602% outside** the 15° archive circle centred at (186.609°, 8.394°); the target offset is 4.901786198°. The missing fraction uses equal spherical-cap overlap integration. This limitation applies to the MEDIUM controls too.

| TS_g2 | TS_free | Γ | Γ error | fixed QC | free QC |
|---:|---:|---:|---:|---|---|
| 442.331311 | 478.08301 | 2.38042012 | 0.0641472349 | FAIL | FAIL |

LONG's native Sun minimum/mean are 20.324290373° / 36.330090310°. Its warning is retained, `sun_cut_deg=null`, and removed livetime is 0.0 s, as required by the MEDIUM-only ruling.

LONG now uses the same TS≥10 threshold and isolated `index_refit/` call as MEDIUM. `model_free.xml` is copied into the run directory, and the event page shows TS_free, Γ and its error. The fixed-Γ=2 XML hashes are:

- Before refit: `6107d4e529780b3abeee9ea4ddf68655e2cd4ecf04beb48a826a16dc014cb968`.
- After refit: `6107d4e529780b3abeee9ea4ddf68655e2cd4ecf04beb48a826a16dc014cb968`.
- Retained free model: `4102e7fbf1d50082e451e23078fab32fc3a2af47f288fa65cdf2d24af217b2ab`.

The LONG fixed and free fits both fail the unchanged QC gate because the errors for `4FGL J1241.9+0636:Prefactor` and `4FGL J1245.8+0232:norm` are invalid. The values above are diagnostics, not an accepted science measurement. This still exercises the requested threshold, isolated refit, preserved fixed-model hash and page fields.

MEDIUM and LONG retain their NOT_VALIDATED stamps. The control does not tune nuisance parameters or change QC requirements.

### Fits, wall times and evidence

| control | real fitted windows | likelihood adapter calls | wall time (s) | record / page |
|---|---:|---:|---:|---|
| medium_native | 1 | 2 | 359.277 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/079779b27352f05aa08a1ce2/2000000_cum/SUMMARY/r1/record.json) · [page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/079779b27352f05aa08a1ce2/index.html) |
| medium_partial | 1 | 2 | 356.254 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/a23d796e1e83c4be911b3490/2000000_cum/SUMMARY/r1/record.json) · [page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/a23d796e1e83c4be911b3490/index.html) |
| medium_all | 0 | 0 | 0.782 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/01cb3d46c76211fa5f25c710/2000000_cum/SUMMARY/r1/record.json) · [page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/01cb3d46c76211fa5f25c710/index.html) |
| long_native | 1 | 2 | 399.603 | [record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/69acc12b7048d4ae3c2a5043/3000000_cum/SUMMARY/r1/record.json) · [page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_products/69acc12b7048d4ae3c2a5043/index.html) |

Final-source totals: **3 real fitted windows**, **6 likelihood adapter calls** (fixed plus isolated free-index calls), and one all-cut preparation ending before exposure/likelihood. Preparation/measurement wall time totals 1115.915 s; adapter calls total 330.311 s. Exact commands and individual times are in [science receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/science_progress.json) and [serial replay log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/replay.log).

One native-control trial began before the fractional-livetime correction was discovered. Its products, log and receipt are retained in [superseded_numeric_probe/](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/superseded_numeric_probe). It is excluded from the final totals and repeated from a fresh root. Every final control ran under the same final source, checked before/after each control and before each kernel call; no execution-set file changed during the final replay.

The superseded trial accounts for 1 additional fitted window, 2 adapter calls and 364.037 s. Including it, the session ran 4 fitted windows and 8 adapter calls; the final-source tables above contain only the repeated, verified controls.

The final dependency hash is `0d59056538591aaf12a1ae6de562ac3a78799a41e39c7f3cd32d7031abf748d7`. All 50922 prior evidence files, all nine protected science files, and the live ledger remain byte-identical. The ledger SHA256 is `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`. All four new SUMMARY records pass input/model hash checks; all three fitted records pass independent analytic XML flux/error checks. [Preservation and artifact verification](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/invariants.json).

Fits used activated threeML, local copied data and blocked HTTP/socket connections; Fermitools ran serially under the existing live lock. Unit tests used base Python because threeML lacks pytest. No project commit, real live scheduling, launchd load, credential-file read or network transfer occurred.

### Live-command footprint on copied roots

| command | created | modified | deleted | blocked HTTP attempts | exit |
|---|---|---|---|---:|---:|
| `schedule --dry-run --live` | none | none | none | 0 | 0 |
| `schedule --live` | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |
| `daemon --once --live` | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/daemon_heartbeat.json<br>state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |

All commands used independent copies of the operational root, the explicit catalog path, dummy credentials and blocked networking. The receipt includes durable before/after hashes, Python write/rename/unlink paths and SQLite WAL/SHM changes observed at connection boundaries. The saved policy files contain `{}` because these probes supplied no explicit policies. [Full footprint](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/footprint.json).

### Current decisions and open items

- Sun ruling — **decided (PI, 2026-10-26)**: MEDIUM 25° time cut now; retain pre-cut diagnostics and flag; template later.
- LONG ruling — **decided (PI, 2026-10-26)**: free the index at TS≥10, using the same rule and isolation as MEDIUM.
- **Extend the Sun cut to SHORT/LONG?** Open PI question; neither is cut in this round.
- **SUN_TEMPLATE** — deferred. The local threeML installation contains `gtltcubesun`, `gtexpcubesun`, `gtexphpsun` and `gtsuntemp`. Its [gtsuntemp help](/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtsuntemp.txt) names `solar_profile_v2r0.fits`; no matching profile was found in the local conda, project or Downloads trees. The supplied brief records it absent from this machine. No fetch was attempted; revisit after FSSC returns and the profile is available.
- **AWS weekly-file fallback: not now (PI, 2026-10-26).**
- MEDIUM/LONG reference validation, D50, peak-based clocks and trial calibration remain open as previously recorded. Earlier round sections are historical; this list supersedes their pending Sun/LONG policy decisions.


## Round 7

Authority: [Round-7 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round7.md) and [Round-6 verification](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round6_verify.json). All five items are fixed; R6-5 is accepted and fixed. No real fit was needed.

| id | status | test name or rejection evidence | file:line |
|---|---|---|---|
| R6-1 | done | [test_R6_1_excluded_sun_final_reclaims_acquisitions_and_runs](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:37); [test_R6_1_carried_excluded_sun_is_verified](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:83) | [engine/r5_safety.py:126](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:126) |
| R6-2 | done | [test_R6_2_reanchor_preserves_retry_and_claim_priority](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:102); [test_R6_2_timing_revision_fetches_once_at_due](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:135) | [engine/r5_daemon.py:400](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:400) |
| R6-3 | done | [test_R6_3_page_masks_failed_fit_and_free_refit](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:167) (MEDIUM/LONG; both QC failures and either failure alone) | [engine/r5_render.py:116](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_render.py:116) |
| R6-4 | done | [test_R6_4_catalog_pinned_before_credentials_schema_check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:205); existing missing/invalid-catalog exit-78 tests retained | [engine/tests/conftest.py:14](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/conftest.py:14) |
| R6-5 | done | [test_R6_5_digest_migration_uses_bounded_refresh](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:214) (Round-5 recipe/formula, future code/formula, policy change); [test_R6_5_same_execution_delivery_correction_still_propagates](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round7.py:260) | [engine/r5_runner.py:99](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:99) |

### Reproduction and regression results

Before editing production code, the starting worktree's 155 source/configuration files matched the supplied Round-6 archive. Its SHA256 is `fa7b8c9c1148676643b0413c7de4cd7147945954cb361ef89fed92ec014d0241`. The unmodified suite reproduced **588 passed / 1 failed** with `RUBINLAT_FGL` unset: `test_credentials_before_schema`. [Original full-suite result](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/pytest_baseline_unset.txt).

All **17 defect cases fail on the untouched Round-6 source and pass after the fixes**. The eighteenth new case is a positive control for actual delivery corrections and passes both versions. None of the final negative-control failures is a collection/import error. An initial scratch probe omitted the cost-table fixtures for three cases; the final negative run supplies unchanged copies of both tables. [Final Round-6 negative controls](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/pytest_negative_round6_final.txt) · [18 passing Round-7 cases](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/pytest_new.txt).

The reviewer scripts were copied into new scratch directories and repointed at separate before/after copies of this worktree. All 15 invocations completed in both runs. [Before receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/review_repros_before.json) · [After receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/review_repros_after.json) · [Replay driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/run_review_repros.py).

The timing-revision skeptic originally reported “fetches 9 (premature 8); measured at due+6960 s”; the fixed source reports “fetches 1 (premature 0); measured at due+0 s”, with `rerun_pending=0`. The moved-position repro now leaves all three reset items at their reconcile due times and claims the early checkpoints first. [Timing before](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/repros_before/shift_latency.txt) · [Timing after](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/repros_after/shift_latency.txt) · [Moved-anchor claim order](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/repros_after/sunlens_r3_moved_priority.txt).

| full suite (`engine/tests code/tests`) | passed | failed | elapsed (s) |
|---|---:|---:|---:|
| `RUBINLAT_FGL` unset | 607 | 0 | 226.31 |
| `RUBINLAT_FGL` set to the operational catalog path | 607 | 0 | 226.30 |

Both shells use the same valid scratch FITS catalog through the autouse fixture. Tests needing a missing, invalid or specialized catalog explicitly override it. The schedule/daemon missing-catalog exit-78 checks remain in the full suite. [Unset suite log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/pytest_unset.txt) · [Set suite log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/pytest_set.txt).

### Resulting behavior

Verified `excluded_sun` cumulative records now satisfy both direct and carried cleanup checks. The acquisition regression drives a real acquisition manager through PROVISIONAL and FINAL with a fake delivery service: the non-latest acquisition and heavy run files are reclaimed, the latest acquisition remains, and cleanup is idempotent. A corrupted carried record still blocks cleanup.

`refresh_code` first requires the record's anchor revision to match the item's current revision. It then compares execution identity and recipes, leaving reconcile's reset state, retry time, backoff and priority intact. Changes on an unchanged anchor retain the bounded P3 path and FINAL status; reruns now record `code_changed` or `settings_changed` explicitly.

The page masks TS_free, Γ and its error whenever fixed-fit QC fails; independently failed free-fit QC masks those three fields while preserving accepted fixed-fit fields. Free-fit QC and its reason appear in the page. Immutable records retain all raw diagnostic values, including for MEDIUM and LONG.

Delivery propagation now compares digests only for matching current plans, code and recipes. Digest-formula code is part of the execution identity, so changes are handled by `refresh_code`'s bound. The review's 19-checkpoint migration now requeues **zero** checkpoints through `propagate_delivery`; regression tests then verify a limit-three refresh, while existing tests retain the default-eight bound. Real FT1/FT2 corrections under matching execution still produce `delivery_changed`. The older real-FT2 test now records the runner's actual code stamp instead of a fabricated different stamp; its correction and assertions are unchanged. [Migration replay](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/repros_after/sunlens_r4_propagate_migration.txt) · [Complete Round-7 source/test diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/source_changes.diff).

### Live-command footprint on copied roots

Each command used an independent copy of the operational root, an explicit catalog, dummy credentials and blocked HTTP/socket connections. Python write operations and SQLite WAL/SHM changes were observed as in Round 6.

| command | created | modified | deleted | blocked HTTP attempts | exit |
|---|---|---|---|---:|---:|
| `schedule --dry-run --live` | none | none | none | 0 | 0 |
| `schedule --live` | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |
| `daemon --once --live` | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/daemon_heartbeat.json<br>state/r5_policies.json | state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |

Dry-run produced no durable or observed transient writes and made no HTTP attempt. The two mutating probes saved empty explicit-policy maps (`{}`) on their copied roots. [Full footprints, hashes and SQLite observations](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/footprint.json) · [Footprint driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/footprint_phase3_round7.py).

### Preservation

All **166529 earlier evidence files** and all **nine protected science files** remain byte-identical. All 155 original source/configuration files in the extracted Round-6 negative-control snapshot remain unchanged. The live ledger SHA256 remains `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`, and the project git index is unchanged. [Preservation receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round7_replay/invariants.json).

New scratch output is confined to `RubinLAT_data/test_tmp_phase3/round7_replay/`. No Fermitools process, real fit, network transfer, project commit, launchd load, or live-root scheduling occurred. All builds/tests used scratch data roots. Earlier report sections are retained verbatim below the replaced verdict line.


## Round 8

Authority: [Round-8 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round8.md). PI ruling, 2026-10-26: **“LONG too, SHORT flag-only.”** The current live scheduling baseline is the 2026-10-26 ledger, SHA256 `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.

| id | status | test | file:line |
|---|---|---|---|
| P3 | done | [`test_P3_recipe_boundary_and_flag`](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round8.py:19); [`test_P3_filter_and_excluded_sun`](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round8.py:34); [`test_P3_short_gtmktime_uncut`](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round8.py:52); [`test_P3_long_settings_fingerprint_digest`](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round8.py:65); [`test_P3_long_final_recomputes_and_page`](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round8.py:81); [`test_P3_scheduled_without_record_replans_at_fetch`](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round8.py:102) | [engine/r5_policy.py:108](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:108); [engine/r5_policy.py:166](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:166); [engine/r5_recipes.py:47](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:47); [engine/r5_data.py:342](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:342) |

**618 tests passed / 0 failed**, with `engine/tests code/tests` together, base Python and blocked networking. The 11 P3 cases pass on current code. On the untouched Round-7 snapshot, **6 LONG defect cases fail and 5 SHORT/MEDIUM controls pass**, without collection/import failures. The snapshot SHA256 is `a2f45bc28d229f935f8e114fe4305e07d029c375136f9a6aed4981f12f749c49`; its 156 original source/configuration files match the starting worktree. [Full suite](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/pytest_final.txt) · [Focused suite](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/pytest_new.txt) · [Round-7 negative controls](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/pytest_negative_round7.txt) · [Snapshot check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/snapshot_check.json).

The first full run had 617 passes and one old assertion requiring a null LONG cut. That assertion and the earlier SHORT/LONG-uncut expectation were updated to the PI ruling; no prior test was removed. Production changes are confined to three modules and four MEDIUM-only gates. One `sun_cut_deg` key, default 25°, now applies to MEDIUM and LONG; SHORT records null. Recipe settings affect both plan fingerprints and science digests. Existing runner logic handles FINAL recomputation, `excluded_sun`, and the page note without changes. [Source/test diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/source_changes.diff).

### Native LONG control

The fresh scratch replay uses the Round-6 target 4FGL J1239.5+0443 at (189.885406494°, 4.728400230°), MET **807835611–810835611**, exactly **3,000,000 s**. Native FT1/FT2 copies are hash-identical to the retained archive: no Sun columns or other rows were edited. Activated threeML ran serially under the existing live `fermitools.lock`, opened read-only. The protected likelihood kernel, nuisance recipe and QC criteria are unchanged.

The actual `gtmktime` filter includes `ANGSEP(RA_SUN,DEC_SUN,189.885406494141,4.72840023040771)>25`. Output GTIs feed photon selection, livetime cube, exposure and likelihood.

| quantity | Round 6, uncut | Round 8, 25° cut |
|---|---|---|
| selected photons | 9920 | 8598 |
| in-view livetime (s) | 587057.7273 | 515210.9418 |
| removed in-view livetime (s) | 0 | 71846.7855 |
| removed in-view fraction | 0 | 12.23845325% |
| integrated exposure (cm² s) | 2092468547 | 1832160526 |
| pre-cut Sun min / weighted mean (deg) | 20.324290373 / 36.330090310 | 20.324290373 / 36.330090310 |
| TS, fixed Γ=2 | 442.3313114 | 352.7251878 |
| TS, free Γ | 478.0830102 | 385.1210218 |
| Γ ± error, free fit | 2.380420118 ± 0.064147235 | 2.409387728 ± 0.072235422 |
| fixed photon flux / profile UL95 (ph cm⁻² s⁻¹) | 2.377774845e-07 / 2.496536435e-07 | 2.18515958e-07 / 2.396666876e-07 |
| fixed / free QC | FAIL / FAIL | PASS / FAIL |

Independent float64 haversine/atan2 separation was evaluated over **all 93,258 FT2 rows**, using a different primitive from production's dot-product/arccos and Fermitools' ANGSEP. The recount includes FT1 GTI overlap, fractional-row LIVETIME, quality/configuration, 65° in-view and the recipe zenith cut. It finds 2,627 cut rows with positive in-view livetime. The independently summed removal agrees with production within 10⁻⁶ s. The output-GTI comparison has **0 membership mismatches and 0 overlap mismatches**, with no row within 10⁻⁶° of the boundary. [Every-row arrays](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/independent_ft2_rows.npz).

**1,322 photons were removed.** Exact `(RUN_ID, EVENT_ID)` set subtraction matches the independently selected native photons in the cut FT2 rows; every removed photon has a recorded row start/stop and Sun separation, and no new photon appears. The pre-gtmktime selected event arrays are identical. Exposure falls by **260308021 cm² s (12.44023579%)**. [Photon identity and cut-row receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/removed_photons.json) · [Full numbers, commands and recount](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/science_progress.json).

Nuisance values below are fitted parameter values ± errors, with their XML scale factored out. The two 4FGL parameters were the Round-6 invalid-error flags; they are shown for both fits in both rounds.

| parameter | Round 6 fixed | Round 6 free | Round 8 fixed | Round 8 free |
|---|---|---|---|---|
| 4FGL J1241.9+0636:Prefactor | 0.00024640651 ± 0.0379864976 (invalid error) | 0.00019725054 ± 0.0274027145 (invalid error) | 0.000102956762 ± 0.00533635476 | 0.000113944616 ± 0.0104378936 |
| 4FGL J1245.8+0232:norm | 0.000199676258 ± 0.0223976631 (invalid error) | 0.000117249856 ± 0.012526588 (invalid error) | 0.000164020972 ± 0.015600646 | 0.000166901504 ± 0.018911746 (invalid error) |
| GalDiffuse:Prefactor | 2.02848725 ± 0.412173413 | 1.84261049 ± 0.384227089 | 1.7412442 ± 0.455578436 | 1.53390353 ± 0.434163185 |
| IsoDiffuse:Normalization | 0.0783875512 ± 0.591138921 | 0.14491181 ± 0.548505199 | 0.501435241 ± 0.654844266 | 0.586709247 ± 0.623542143 |

**QC improves from FAIL/FAIL to PASS/FAIL: the free-fit failure persists.** The fixed fit now has no bad-error flags; the free fit still flags `4FGL J1245.8+0232:norm`. Both originally flagged 4FGL normalisations remain of order 10⁻⁴, comparable to their 10⁻⁴ lower limits. The unchanged QC rule rejects errors above 100 times the fitted value: J1245.8+0232 moves from about 112× to 95× in the fixed fit, while its free-fit ratio remains about 113×. Thus the fixed-fit improvement is a threshold crossing, not recovery of a well-constrained nuisance source. The ROI remains **20.596602% outside the archive**. Removing near-Sun time does not cure the free fit, consistent with a residual missing-ROI/background limitation; the mixed outcome does not establish a unique Sun-versus-ROI cause. The control remains NOT_VALIDATED and is not a catalog-flux or detection measurement. The page displays the QC-passing fixed fields, masks the failed free-fit TS/Γ/error and retains the Sun removal note. Immutable records retain all diagnostic numbers.

Real-fit count: **1 fitted LONG window, 2 likelihood adapter calls** (fixed and isolated free-index); preparation/measurement elapsed 409.238 s. The independent XML flux/error check accounts for Fermitools' documented 100/1000-point log-trapezoid integration and passes to 2×10⁻⁶ relative tolerance. The fixed-model SHA256 before and after refinement is `52bdd8750342a96d8cf7802721ac9c03f5b7863ea386c196bafaa2afb10c23fb`. The final execution stamp is `17952976b21238a7b90c6341ee0feaaf05e7d1b2359eb5e3af14e7ab78316ec3` and remained constant throughout the replay. [SUMMARY record](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/science/r5_products/3fee34553d283396a0c7d3ef/3000000_cum/SUMMARY/r1/record.json) · [Event page](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/science/r5_products/3fee34553d283396a0c7d3ef/index.html) · [Replay log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/replay.log) · [Replay harness](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/replay.py) · [Artifact checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/artifact_validation.json).

### Already-scheduled live state

A complete operational-root clone contains 48 active events, 1,292 waiting checkpoints and 17 already-merged checkpoints. `refresh_code` queues **zero P3 reruns** and leaves all table contents unchanged because no checkpoint has a record. The claim probe advances readiness only on the clone, exercises real `state.claim` and `R5Runner.one` for all 1,292 checkpoints, and stops at the fetch boundary. The driver then restores its artificial claim state/timestamps so every remaining difference is checked. No data acquisition or fit occurs in this probe.

| window role / recipe | scheduled windows | cut setting before → after claim | changed windows |
|---|---|---|---|
| cum / SHORT | 895 | null → null | 0 |
| cum / MEDIUM | 386 | 25° → 25° | 0 |
| cum / LONG | 11 | null → 25° | 11 |
| bin / SHORT | 1279 | null → null | 0 |
| bin / MEDIUM | 11 | 25° → 25° | 0 |
| bin / LONG | 2 | null → 25° | 2 |

Exactly **11 checkpoints** acquire new plans: 11 cumulative LONG windows, including 2 whose bins are also LONG (13 changed windows total). Their only science-setting change is null → 25° for LONG, plus the resulting fingerprint; 22 immutable old/new plan-revision rows are added. All non-plan checkpoint fields, attempt counts, rerun flags, anchor revisions, legacy rows, merged checkpoints and other tables remain unchanged. SHORT and MEDIUM window recipes are identical. The remaining 1,281 waiting checkpoint plans are unchanged. [Counts and invariants](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/interplay.json) · [Claim probe](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/interplay.py).

### Current-live-root command footprints

Each command used an independent clone of the **current, already-scheduled** live root, the explicit catalog, dummy credentials and blocked HTTP/socket connections. Fermitools imports were forbidden; daemon locking was redirected to the copied lock. The Python write audit and SQLite observations include transient operations; durable changes are listed below.

| command | created | modified | deleted | blocked HTTP attempts | exit |
|---|---|---|---|---|---|
| `schedule --dry-run --live` | none | none | none | 0 | 0 |
| `schedule --live` | logs/r5_poll.jsonl<br>logs/r5_poll.lock | none | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |
| `daemon --once --live` | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/daemon_heartbeat.json<br>state/host_quota.json<br>state/host_quota.lock | logs/pipeline_events.jsonl<br>state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 24 | 0 |

The daemon used its default cycle budget and ended with 86 claims / 18 processed attempts; `claim_budget_exhausted=true`. These are blocked-network/rate-admission outcomes on the instrumented clone, not fits or a throughput benchmark. The current live-root state already contains the policy file, so schedule does not create it or modify the ledger. [Copied daemon heartbeat](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/footprints/daemon/state/daemon_heartbeat.json).

`logs/r5_poll.jsonl` is an **error log written only on poll failures**. Its appearance in the offline copied-root runs reflects deliberately blocked networking. The successful 2026-10-26 live schedule created no `logs/r5_poll.*`; it created 47 clock receipts instead. This is not a prediction that each successful live poll creates an error log. [Exact footprints and transient writes](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/footprint.json) · [Footprint driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/footprint.py) · [Actual live schedule receipt](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/live_schedule_2026-10-26/summary.json).

### Current decisions and open items

- **Extend the Sun cut to SHORT/LONG? — decided (PI, 2026-10-26): LONG yes, SHORT flag-only.** MEDIUM retains its 25° cut. This supersedes the historical Round-6 open question.
- **SUN_TEMPLATE — retained, deferred.** The local solar-profile input remains unavailable as recorded in Round 6; no network fetch or template change was attempted.
- **Trigger-clock cache growth — open, recorded only.** `state/trigger_clocks/` contains 47 full-response receipts for 47 distinct events: **106,122,704 bytes (101.206 MiB)**. Each event currently has one notice set, so observed additional sets per event are zero. The cache key includes event identity and sorted notice IVORNs; every changed notice set for an event requiring detail resolution adds another full response, with no eviction. Current mean cost is **2.153 MiB per additional notice set** (median 2.054; range 0.713–4.874). One more set for each of these 47 events adds approximately **101.206 MiB**, at unchanged response sizes. For event-specific change rates λᵢ sets/day, projected growth is Σ λᵢ × response_sizeᵢ bytes/day; a hypothetical one change/event/day yields 101.2 MiB/day, 2.97 GiB/30 days. A calendar rate cannot be measured from this first poll alone; enlarged later responses can cost more. [Per-event sizes and notice-set inventory](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/trigger_clock_growth.json); [engine/r5_daemon.py:42](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:42).
- MEDIUM/LONG reference validation, missing-ROI control limitations, D50, peak-based clocks and trial calibration remain open. AWS weekly-file fallback remains “not now” per the earlier PI decision.

### Preservation

All **216,616 earlier evidence files**, all **9 protected science files**, the original Round-7 snapshot sources, live state/log files and the project git index remain unchanged. The live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Earlier report text is retained verbatim below the replaced verdict line. New replay receipts are confined to `RubinLAT_data/test_tmp_phase3/round8_replay/`; source/test edits and this requested report update are the deliverables. No project commit, live scheduling, launchd action or network transfer occurred. Disposable fixture repositories retain the existing tests' local commits. [Preservation receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round8_replay/invariants.json).


## Round 9

Authority: [Round-9 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round9.md). **M1 is implemented; the Sun experiments are complete. The requested close-Moon experiment is unavailable in this archive, so the round is PARTIAL.** The 25° Sun-cut default, SHORT flag-only ruling, likelihood recipes, nuisance settings and QC criteria are unchanged. Only the Part-A scratch policy sets `sun_cut_deg: 0`. No network or project commit was used.

| id | status | tests | implementation |
|---|---|---|---|
| M1 | done | 26 new cases; 644 full-suite passes / 0 failures; 26/26 fail on Round 8 without collection failures | [Moon geometry](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_moon.py), [shared good time and digest](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py), [policy](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py), [FINAL recomputation](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py), [page/history](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_render.py) |

[Combined engine/tests + code/tests](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/pytest_final.txt) · [Focused tests](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/pytest_new_final.txt) · [Untouched Round-8 negative control](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/pytest_negative_round8.txt) · [Complete source/test diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/source_changes.diff). The existing Round-4 exact-settings test now expects the Moon flag for all three recipes; no prior test was removed.

### Test position and selection

- Blank position: **RA 186.95000°, Dec 8.50000° (ICRS)**, 0.353564° from the archive centre; its closest 4FGL source is 1.073527° away (4FGL J1223.5+0818).
- The closest source above the catalog median `Flux1000` (2.77073975e-10 ph cm⁻² s⁻¹) is 3.044851° away; spherical-cap integration gives **1.491961%** of the 15° ROI outside the archive, below 10%.

Selection used geometry and livetime only, before inspecting photons or fitted TS. Part A uses a 6-hour start grid, one 864000-s window in each broad bin, two in each 25–50° bin, and three >100° references. Narrow-bin windows overlap and are not independent replicates. Part B uses six non-overlapping 100000-s windows per group, requires ≥10000 s in-view livetime, keeps the near Sun <25° throughout good time and the far Sun >90°, and jointly minimizes absolute livetime mismatches on the available candidate grid. Far controls also keep the Moon >30°. [Exact windows and selection](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/windows.json) · [Catalog and coverage receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/position.json).

### Part A: MEDIUM Sun measurements

Angles use the pre-cut FT1 GTIs, FT2 quality/configuration and recipe ROI zenith rule; means weight each row by its overlapping LIVETIME. In-view livetime additionally requires target boresight angle <65°. All windows are 864000 s. The MEDIUM nuisance model is frozen at catalog source values and Galactic/isotropic normalizations 1; the test-source normalization is fitted at Γ=2. The released-diffuse comparison frees only the two diffuse normalizations, retaining the fixed source index.

The recipe likelihood uses its original 200×200, 0.05° counts square. Full-circle predictions are an **evaluation of the same fitted frozen model**, using auxiliary 320×320, 0.1° response maps, a wider 700×700 auxiliary exposure grid at 0.1°, the same energy bins/dispersion/IRF, and 5×5 subpixel aperture weights. These auxiliary maps are never fitted. Their central-square predictions agree with the native recipe predictions within 0.262%; changing aperture boundary sampling from 5×5 to 9×9 changes predictions by at most 0.00348%. Observed aperture counts use exact selected-photon separations. The archive lacks 1.49% of the full 15° circle; the inner 5° is fully contained. This constant geometry limitation remains in the count-ratio comparison.

| window / MET start | Sun min / mean (°) | Moon min (°) | 15° predicted / observed (ratio) | 5° predicted / observed (ratio) |
|---|---|---|---|---|
| A_10_15_1 / 812700000 | 12.486 / 15.781 | 12.641 | 2389.76 / 2577 (0.9273) | 276.14 / 316 (0.8739) |
| A_15_20_1 / 810000000 | 17.534 / 21.634 | 13.326 | 2848.88 / 3094 (0.9208) | 338.38 / 426 (0.7943) |
| A_20_25_1 / 809481600 | 22.435 / 26.791 | 86.523 | 2839.51 / 2935 (0.9675) | 336.73 / 373 (0.9028) |
| A_25_30_1 / 809071200 | 26.557 / 31.057 | 79.689 | 3000.37 / 3234 (0.9278) | 354.89 / 447 (0.7939) |
| A_25_30_2 / 808898400 | 28.331 / 32.862 | 57.002 | 3137.52 / 3511 (0.8936) | 371.35 / 465 (0.7986) |
| A_30_40_1 / 808423200 | 33.285 / 37.863 | 12.625 | 3255.11 / 3642 (0.8938) | 386.02 / 496 (0.7783) |
| A_30_40_2 / 808099200 | 36.708 / 41.294 | 12.625 | 3303.06 / 3565 (0.9265) | 393.83 / 477 (0.8256) |
| A_40_50_1 / 807472800 | 43.390 / 48.055 | 30.238 | 3672.44 / 3722 (0.9867) | 442.09 / 496 (0.8913) |
| A_40_50_2 / 807170400 | 46.635 / 51.266 | 78.666 | 3546.16 / 3544 (1.0006) | 426.26 / 463 (0.9207) |
| A_50_70_1 / 805939200 | 59.907 / 64.596 | 13.250 | 2826.53 / 2919 (0.9683) | 336.50 / 386 (0.8718) |
| A_70_100_1 / 803628000 | 84.942 / 89.607 | 12.365 | 4494.50 / 5193 (0.8655) | 540.80 / 624 (0.8667) |
| A_100_181_1 / 800388000 | 120.145 / 124.863 | 28.178 | 2837.66 / 2735 (1.0375) | 337.20 / 319 (1.0570) |
| A_100_181_2 / 798508800 | 140.512 / 145.154 | 11.944 | 2883.48 / 2644 (1.0906) | 341.53 / 329 (1.0381) |
| A_100_181_3 / 797148000 | 154.879 / 159.358 | 60.793 | 2849.45 / 2723 (1.0464) | 341.93 / 333 (1.0268) |

| window | 2ΔlnL | Gal / Iso fitted norm | TS (Γ=2) | flux | UL95 | fixed / diffuse QC |
|---|---|---|---|---|---|---|
| A_10_15_1 | 10.033 | 2.105 / 0.010005 | 0.077705 | 4.81246e-09 | 3.84926e-08 | PASS / FAIL |
| A_15_20_1 | 26.019 | 2.2863 / 0.010112 | 0 | 1.68581e-11 | 2.14474e-08 | PASS / PASS |
| A_20_25_1 | 9.5258 | 2.0133 / 0.12699 | 0 | 4.7117e-12 | 1.26999e-08 | PASS / PASS |
| A_25_30_1 | 23.307 | 2.2554 / 0.010249 | 0 | 3.12152e-12 | 1.73105e-08 | PASS / PASS |
| A_25_30_2 | 27.385 | 2.2952 / 0.010274 | 0 | 8.57653e-12 | 2.29373e-08 | PASS / PASS |
| A_30_40_1 | 27.107 | 2.3065 / 0.010517 | 0 | 1.14401e-12 | 2.34279e-08 | PASS / PASS |
| A_30_40_2 | 18.753 | 2.2009 / 0.013477 | 0 | 2.04775e-11 | 1.76889e-08 | PASS / PASS |
| A_40_50_1 | 9.0941 | 2.0284 / 0.013844 | 0 | 4.08375e-11 | 2.02573e-08 | PASS / PASS |
| A_40_50_2 | 1.9062 | 1.3064 / 0.77999 | 0 | 5.44558e-13 | 1.22014e-08 | PASS / PASS |
| A_50_70_1 | 13.867 | 2.1664 / 0.01266 | 0.010871 | 2.17823e-09 | 3.39144e-08 | PASS / PASS |
| A_70_100_1 | 27.37 | 2.172 / 0.010019 | 0 | 4.06945e-11 | 2.23976e-08 | PASS / PASS |
| A_100_181_1 | 1.472 | 0.75456 / 1.1447 | 1.4367 | 6.2189e-09 | 2.44207e-08 | PASS / PASS |
| A_100_181_2 | 0.25444 | 1.2532 / 0.65861 | 0 | 1.28376e-11 | 2.64829e-08 | PASS / PASS |
| A_100_181_3 | 1.3016 | 1.2524 / 0.5571 | 0 | 5.54781e-18 | 9.01511e-09 | PASS / PASS |

Fluxes and profile UL95 are in ph cm⁻² s⁻¹ over 100 MeV–100 GeV. QC-failed entries, if any, are diagnostic only; the engine page retains its existing QC masking. Each window’s stop is start +864000 s. [All per-window values](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/measurements.csv) · [Fit values, errors, commands, records and provenance](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/science_progress.json).

![Sun metrics](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_metrics.png)

Each point is plotted at its minimum Sun separation; the horizontal bar ends at its livetime-weighted mean. Shading is the min–max range of the three >100° windows, not a confidence band. The dotted line is the unchanged 25° default. Red crosses mark fits that fail QC and are diagnostic only. [Combined figure PDF](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_metrics.pdf). Separate PNG/PDF figures: [15° counts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_ratio15.png), [5° counts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_ratio5.png), [2ΔlnL](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_two_dlogL.png), [Galactic norm](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_gal.png), [isotropic norm](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_iso.png), [TS](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_TS.png), [flux](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_flux.png), [UL95](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_UL95.png), [Moon minimum](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/figures/sun_moon_min_deg.png).

**Measured separation statement:** the two count ratios are below the observed far-Sun range in **11/11 windows with minimum Sun separation 12.49–84.94°**, compared with **three references at 120.15–154.88°**. The largest sampled separation showing this departure is **84.94°**; the next sample, at **120.15°**, belongs to the reference set. Thus the sampled contrast is bracketed by **84.94–120.15°**, with no observations in that gap. This is an empirical sample boundary, not an estimated physical Sun-contamination radius or a calibrated safe-cut threshold. There is **no sharp or monotonic transition near 25°** in these measurements.

The three-reference ranges are 1.0375–1.0906 for the full-15° predicted/observed ratio and 1.0268–1.0570 for the inner-5° ratio. All eleven closer windows have ratios 0.8655–1.0006 and 0.7783–0.9207, respectively. In the specifically requested 25–50° interval, **6/6 windows** (two per bin) lie below both ranges. Those windows overlap substantially; six windows are not six independent trials.

The far-Sun 2ΔlnL range is 0.2544–1.4720. All eleven closer windows exceed it (1.9062–27.3845), including all **10/10 closer windows whose diffuse fit passes QC**. The 12.49° window has diffuse QC FAIL because its isotropic normalization is at the lower bound, so its 2ΔlnL=10.0331 is diagnostic only. Galactic normalizations exceed the far range 0.7546–1.2532 in 11/11 closer windows; isotropic normalizations fall below the far range 0.5571–1.1447 in 10/11, with the 46.64° window inside. The frequent near-zero isotropic normalization and compensating Galactic normalization show background-model tension and parameter degeneracy; they do not identify its physical cause.

The source result behaves differently: **all 14 fixed-index source fits pass QC**, and every closer-window TS and flux remains inside the three-reference ranges (TS 0–1.4367; flux 5.55×10⁻¹⁸–6.22×10⁻⁹ ph cm⁻² s⁻¹). Only **2/11** closer-window UL95 values exceed the far range 9.02×10⁻⁹–2.65×10⁻⁸: the windows at 12.49° and 59.91°. The Moon minima span different lunar passages, with no monotonic relation to Sun separation; they provide a confounder diagnostic, not a Sun-cut criterion.

The reference min–max ranges are descriptive, not confidence intervals. Time, exposure and background behavior vary together in this single field and season, so departure at 84.94° cannot by itself establish solar contamination there. The experiment measures background-model differences but does not validate a unique Sun threshold or establish a blank-source false-detection excess. The **25° default remains unchanged for PI review**.

**Scope:** one field and one season. The overlapping windows, varying exposure, missing outer-ROI area and frozen-background model limit a universal threshold inference. No default, recipe or selection threshold was tuned to these fit results.

### Part B: SHORT near versus far Sun

| pair / group | MET start | Sun min / mean (°) | TS | flux | UL95 | in-view live (s) | QC |
|---|---|---|---|---|---|---|---|
| 1 / near | 810100000 | 23.893 / 24.395 | 1.0898 | 6.81116e-08 | 2.21678e-07 | 23330.869 | PASS |
| 1 / far | 800950000 | 122.342 / 122.905 | 8.6689 | 1.09488e-07 | 2.4698e-07 | 23445.308 | PASS |
| 2 / near | 810875000 | 16.563 / 16.998 | 1.4261 | 8.12086e-08 | 2.45179e-07 | 18148.725 | PASS |
| 2 / far | 802525000 | 105.218 / 105.722 | 1.1498 | 5.54078e-08 | 1.79592e-07 | 18147.735 | PASS |
| 3 / near | 811750000 | 10.965 / 11.110 | 0 | 2.19731e-12 | 7.70768e-08 | 13469.282 | PASS |
| 3 / far | 800450000 | 127.776 / 128.329 | 0 | 8.77012e-13 | 6.27825e-08 | 12808.690 | PASS |
| 4 / near | 812450000 | 11.235 / 11.446 | 0.00013592 | 7.19156e-10 | 1.41941e-07 | 20902.176 | PASS |
| 4 / far | 802725000 | 103.050 / 103.586 | 0.27069 | 2.37308e-08 | 1.31366e-07 | 20460.837 | PASS |
| 5 / near | 813225000 | 16.464 / 16.901 | 0 | 2.80149e-11 | 1.08695e-07 | 22172.785 | PASS |
| 5 / far | 799425000 | 138.873 / 139.395 | 0 | 3.09018e-12 | 1.19433e-07 | 22358.014 | PASS |
| 6 / near | 814000000 | 23.925 / 24.435 | 0 | 1.78916e-12 | 1.34485e-07 | 21227.562 | PASS |
| 6 / far | 799525000 | 137.810 / 138.336 | 0 | 4.32953e-12 | 5.79465e-08 | 21322.080 | PASS |

| group (n=6) | metric | mean | sample SD | maximum |
|---|---|---|---|---|
| near | TS | 0.419324 | 0.658209 | 1.42605 |
| near | flux | 2.50119e-08 | 3.86807e-08 | 8.12086e-08 |
| near | UL95 | 1.54842e-07 | 6.53996e-08 | 2.45179e-07 |
| near | livetime | 19875.2 | 3581.08 | 23330.9 |
| far | TS | 1.68156 | 3.45192 | 8.66886 |
| far | flux | 3.14392e-08 | 4.40234e-08 | 1.09488e-07 |
| far | UL95 | 1.33017e-07 | 7.19895e-08 | 2.4698e-07 |
| far | livetime | 19757.1 | 3851.82 | 23445.3 |

**This sample does not show an upward near-Sun bias in blank-position TS or fitted flux.** For six windows per group, near-Sun TS has mean 0.4193, sample SD 0.6582 and maximum 1.4261; far-Sun TS has mean 1.6816, SD 3.4519 and maximum 8.6689. Mean fitted flux is 2.50×10⁻⁸ near versus 3.14×10⁻⁸ ph cm⁻² s⁻¹ far. All twelve source fits pass QC; none reaches the recipe’s TS≥10 free-index-refit trigger.

The mean paired TS difference (near minus far) is −1.2622. An exploratory exact two-sided sign-flip calculation over the six pairs gives p=0.75, under the assumption that paired differences are sign-exchangeable under the null. It is a descriptive small-sample check, not a calibrated solar-bias test. The far-group mean is dominated by one TS=8.6689 window, and a non-significant result cannot establish absence of bias.

Mean profile UL95 is **1.55×10⁻⁷ near versus 1.33×10⁻⁷ far**, about **16.4% higher near the Sun**. Thus this sample has somewhat weaker mean near-Sun limits even though TS and fitted flux are not elevated; the twelve windows do not establish that solar emission caused this difference. Mean in-view livetimes are 19875.2 and 19757.1 s, with maximum absolute pair mismatch 4.90%. Livetime matching does not exactly match energy-dependent exposure or background conditions. The sample covers one position and one season, and cannot rule out a small bias or a rare tail. SHORT remains flag-only.

Flux/UL95 units are ph cm⁻² s⁻¹; every interval is exactly 100000 s. [Group statistics and exact pair mismatches](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/group_statistics.json).

### Part C: Moon flag and unavailable close-Moon sample

Every recipe now records `moon_min_deg`, `moon_mean_deg`, `moon_status`, the ephemeris, threshold and warning. The shared Sun/Moon weight helper uses the same good time **before any Sun cut**. At each FT2 START the code computes the geocentric Moon in GCRS using explicit `get_body("moon", ..., ephemeris="builtin")`, subtracts the J2000 spacecraft `SC_POSITION` converted from the FT2 length unit, and compares vectors with the target at infinity transformed into GCRS. Astropy uses **builtin ERFA moon98**; no external ephemeris was downloaded.

`moon_flag_deg` defaults to **10° provisionally**, with the same finite numeric [0,180] validation as `sun_flag_deg`. Below it, the page says: “Moon within N° of the target during this window; the background model omits lunar emission.” There is **no Moon cut**. FINAL promotion recomputes the values even with an unchanged science digest. Spacecraft position, effective time/unit/frame metadata and the policy enter the digest/fingerprint paths; the Moon module and Astropy/ERFA versions enter the execution identity.

The independent primitive uses the leading 20 Meeus ch.47 longitude/distance and 20 latitude periodic terms, mean obliquity and ch.21 precession, plus the same spacecraft parallax. It imports neither Astropy nor ERFA and uses spherical haversine separation. Over **all 24,610 FT2 rows** of `A_10_15_1`, absolute disagreement is **maximum 0.012907600°, median 0.004029731°**. The truncated calculation is expected to be accurate to about **0.05° conservatively** over these epochs; it omits nutation, aberration and light time and is not an occultation ephemeris. [Every-row cross-check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/moon_ephemeris_crosscheck.npz).

| JD (TT) | reference lon / lat (°) | distance (km) | independent / Astropy spacecraft angle (°) | parallax shift (°) |
|---|---|---|---|---|
| 2448724.5 | 133.164304 / -3.234089 | 368399.191 | 116.652004498 / 116.654691184 | 0.571147881 |
| 2451545.0 | 223.318823 / 5.167056 | 402459.513 | 146.773356371 / 146.770554645 | -0.725857690 |
| 2461330.5 | 275.438742 / -4.057407 | 404640.127 | 102.679676482 / 102.683574445 | -0.031623486 |

These regression epochs use an ICRS target (10°,20°) and spacecraft vector (0,7000000,0) m. The 1992-04-12 worked-example gate checks the truncated longitude, latitude and distance against Meeus’s full-series example. New tests promote Astropy coordinate warnings to errors and check both the parallax correction and unit conversion. [Epoch calculations](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/hand_checked_epochs.json) · [Independent reference code](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/moon_reference.py).

**There are no eligible Moon-within-3° windows.** Across all **496,125 native FT2 rows**, the minimum spacecraft Moon separation is **11.943610°** at the chosen blank position and **11.691465°** at the archive centre. Any position within the allowed 2° disk therefore remains above approximately **9.69°** at these rows. This excludes the requested 3° conjunctions even before the Sun >90° and good-time restrictions. [Complete archive geometry](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/archive_moon_rows.npz).

| Moon group; Sun >90° | N windows | TS mean / SD / max | flux or UL95 mean / SD / max | 3° counts mean / SD / max |
|---|---|---|---|---|
| Moon <3° | 0 | — | — | — |
| matched Moon >30° | 0 | — | — | — |

**Does the Moon bias SHORT results? Not measurable from this archive under the specified criteria.** Zero close-Moon windows imply zero matched controls; no substitute geometry or threshold was used. The 3° counts are nevertheless retained for every completed SHORT window in the measurement CSV. A first close-Moon comparison requires another field or season.

### Fit counts, wall times and source freeze

| quantity | value |
|---|---|
| fitted windows | 26 (14 MEDIUM + 12 SHORT) |
| real likelihood adapter calls | 28 |
| additional free-index adapter calls included above | 0 |
| additional two-diffuse-normalization optimizer fits | 16 |
| total adapter/diagnostic fit calls | 44 |
| completed fits retained from failed window attempts | 4 |
| failed window attempts | 2 |
| interrupted auxiliary tool attempts | 1 |
| preparation + recipe measurements (s) | 6100.08658 |
| recipe likelihood adapter wall time (s) | 1484.35142 |
| diffuse diagnostic wall time (s) | 92.3537393 |
| all windows including auxiliary maps (s) | 10143.5154 |
| resumed driver elapsed (s) | 8961.5926 |

Fits ran serially in activated threeML, under the existing live `fermitools.lock` opened read-only. The protected production source was finished before the first fit and stayed constant, with identity assertions before every likelihood adapter call. Execution digest: `ce0d80fd43e9f68a7b9b0794e05bd2b90b2396a5820b75678c09f1b079327004`. Native archive copies are hash-identical. A pre-fit adapter check found a last-row horizon short of the requested stop; adding 6000 s of native FT2 acquisition padding fixed it before any fit. The analysis bounds did not change. The first auxiliary count-map attempt exceeded the native exposure-map footprint; the wider auxiliary exposure grid fixed this. That attempt and its two real fits are retained under `failed_aux_attempt/` and included in the total fit-call count and likelihood wall times. A later model-capacity interruption killed session 68074 during the A_20_25_1 auxiliary gtsrcmaps, after one native and one diffuse fit had completed. Its run, data, progress and log are preserved under `failed_capacity_attempt/`; both completed fits remain in the totals. The interrupted tool is counted as a failed attempt, not as a completed optimizer call. Resume skipped the two already completed windows and retried A_20_25_1. Completed-window timings exclude both failed attempts, while likelihood timings include their completed fits. Resumed-driver elapsed starts at the restart; the earlier driver durations were not checkpointed, so a total elapsed time for all attempts is unavailable. [Timing breakdown](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/fit_counts_and_wall_times.json) · [Full replay log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/replay.log) · [Replay driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/replay.py) · [Completed-window preservation and exact retry reproduction](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/resume_validation.json) · [Final-source receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/final_source_before_fits.json).

### Current-live-root command footprints

Each command used an independent copy of the current operational root, an explicit catalog, dummy credentials and blocked HTTP/socket connections. Fermitools imports were forbidden; the daemon lock was redirected to its copied root. Python write operations and SQLite sidecar changes were observed as in Round 8.

| command | created | modified | deleted | blocked HTTP | exit |
|---|---|---|---|---|---|
| schedule --dry-run --live | none | none | none | 0 | 0 |
| schedule --live | logs/r5_poll.jsonl<br>logs/r5_poll.lock | none | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |
| daemon --once --live | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/daemon_heartbeat.json<br>state/host_quota.json<br>state/host_quota.lock | logs/pipeline_events.jsonl<br>state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 26 | 0 |

`schedule --dry-run --live` made no durable or observed transient writes and no HTTP attempt. Poll error logs in the mutating copies result from deliberately blocked networking. Copied-root daemon outcomes are not a live throughput benchmark. [Exact footprints and SQLite/write observations](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/footprint.json) · [Driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/footprint.py).

### Current decisions and open items

- **Sun threshold: measured; PI to confirm 25° or change**.
- **moon_flag_deg provisional 10°: PI to confirm**.
- **Moon cut: PI to decide after Part C**. The requested close-Moon Part-C comparison needs another archive; this round supplies no empirical Moon-cut recommendation.
- MEDIUM/LONG reference validation, missing-ROI control limitations, SUN_TEMPLATE, trigger-clock cache growth, D50, peak-based clocks and trial calibration remain open. SHORT remains flag-only; the existing 25° cut remains on MEDIUM and LONG.

### Preservation

All **256,639 earlier evidence files**, all **9 protected science files**, the original Round-8 snapshot sources, live state/log files and the project git index remain unchanged. The live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. All new replay evidence is under `RubinLAT_data/test_tmp_phase3/round9_replay/`. Earlier report text is retained verbatim after its replaced verdict line. No network transfer, live scheduling, launchd action or project commit occurred. Existing tests use disposable toy-repository commits. [Preservation receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/invariants.json) · [Output/source validation](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/artifact_validation.json).

## Round 10

Authority: [Round-10 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round10.md), PI rulings dated 2026-10-27, and [independent Round-9 verification](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify/VERIFY_round9.md). **Six of seven items are complete; P7 is implemented but its requested late-September real-recipe check is unavailable because the retained 25° Sun cut removes the entire window.** All feasible checks are complete. No Sun-cut relaxation was made to obtain a fit. A separately labeled late-August blank control supplements the four feasible requested windows.

| id | status | test | file:line |
|---|---|---|---|
| P4 | done; 25° retained, unmeasured conservative PI choice | `test_P5_moon15_no_cut_and_Sun25` | [engine/r5_policy.py:15](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:15); correction below |
| P5 | done; default Moon flag 15°, no cut | `test_P5_moon15_no_cut_and_Sun25`; bounded P3 test | [engine/r5_policy.py:15](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:15); [engine/r5_moon.py:48](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_moon.py:48) |
| P6 | done; relative OR 1σ bound QC, including free-index and saved SPECTRUM fits | `test_P6_*`; all stored real QC rescored | [engine/r5_qc.py:6](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_qc.py:6); [engine/r5_recipes.py:160](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:160); [engine/r5_runner.py:49](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:49) |
| P7 | implemented; real validation partial (late-September blank excluded by Sun) | `test_P7_*`; five fitted windows plus one exclusion | [engine/r5_neighbours.py:20](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_neighbours.py:20); [engine/r5_runner.py:246](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:246); [engine/r5_render.py:50](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_render.py:50) |
| R9V-1 | done; Round-9 inference corrected without changing historical text | verification evidence and P4 correction | [engine/r5_policy.py:15](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:15); Corrections to round 9 below |
| R9V-2 | done; near-floor example fails the new QC | `test_P6_R9V_2_round9_near_floor_values` | [engine/r5_qc.py:6](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_qc.py:6); [engine/tests/test_r5_round10.py:29](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round10.py:29) |
| R9V-3 | done; effective FT2 metadata checked before joining | `test_R9V_3_*`; native archive split/rejoin passes | [engine/r5_data.py:222](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:222); [engine/r5_moon.py:9](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_moon.py:9) |

Combined `engine/tests code/tests`: **684 passed / 0 failed with RUBINLAT_FGL explicitly unset; 684 passed / 0 failed with it explicitly set**. The suite uses the existing pytest-equipped base interpreter; real Fermitools use activated threeML. **40/40 new tests pass and 40/40 fail on the unchanged Round-9 snapshot, with no collection errors.** Earlier exact-default assertions were updated for the approved settings; no prior test was removed. Disposable toy repositories may commit; the project repository did not. [Unset suite](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/pytest_final_unset.txt) · [Set suite](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/pytest_final_set.txt) · [New tests](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/focused_final.txt) · [Round-9 negative control](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/negative_final_round9.txt) · [Source/test diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/source_changes.diff).

### Corrections to round 9

**“Sun threshold: measured; PI to confirm 25° or change” is corrected.** The verifier states: “Time-dependent source variability is supported; a solar threshold is not identified.” Its [R9V-1 evidence](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify/findings.json) puts the inner-5° rate jump at +24.4±3.1% on 15 June 2026, with the Sun about 99° away. The >1 GeV apertures around 3C 273 and MG1 J123931+0443 brightened by factors 2.34±0.42 and 3.94±1.20; residuals follow those sources. The Round-9 angle contrast is confounded by time and neighbour flares. On **2026-10-27 the PI retained 25° as a conservative value that was not measured**. The historical section remains verbatim; this correction supersedes its open-item wording.

**“moon_flag_deg provisional 10°” is decided:** the PI set the default to **15°**, the MEDIUM/LONG selection radius, on 2026-10-27. **Moon cut is decided: no cut; revisit with an ecliptic field.** SHORT also receives the 15° flag. Explicit policy overrides remain explicit; the empty current-live policy file picks up the new default on claim.

The Round-9 near-floor PASS labels are corrected by P6. A converged optimizer is insufficient when a fitted free parameter is within one reported error of a limit. The prior diffuse-normalization contrasts remain diagnostics of model tension, not a Sun metric. R9V-3 also closes the mixed-header hole in the prior M1 completion claim; native FSSC geometry was unaffected.

### QC and FT2 changes

The R5 layer applies P6 after the protected likelihood kernel returns, leaving optimized values, likelihoods, nuisance freedoms and fit decisions unchanged. Each free parameter records `at_bound_rules` (`lower_relative`, `upper_relative`, `lower_1sigma`, `upper_1sigma`, or `error_unreliable`) and `bound_exempt`. The relative tolerance stays 0.001. A target `Prefactor` touching only the lower bound remains exempt. Missing, nonfinite, zero or negative errors fail closed: without a reliable error, separation from either finite limit cannot be established. This ambiguity does not receive a lower-only exemption. Existing optimizer, covariance and bad-error failures remain failures. Both fixed and free-index output QC, and saved deep-product band QC, use the same adapter.

FT2 joining compares effective EQUINOX, RADESYS/RADECSYS, TIMESYS, TIMEREF, MJDREF, TIMEUNIT, TIMEZERO and SC_POSITION units before concatenation or output creation. Extension metadata inherits primary-header values; scalar/split MJDREF forms normalize to the same epoch. Conflicting frame aliases and mixed conventions fail clearly. Native archive chunks still join with their decoded columns preserved. [Native FT2 proof](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/native_ft2.json).

### P6 re-scoring of rounds 4–9

No historical fit was rerun or modified. The census traversed saved real-science JSON and progress receipts, including free-index, incomplete and superseded attempts. Exact duplicate QC payloads within each round/recipe/diagnostic class are counted once; every occurrence is linked in the receipt. Historical comparison copies from another round are not double-counted. Analytic zero-count estimates and optimizer/profile steps without saved parameter/error/limit QC are excluded.

| class / recipe | distinct saved QC | PASS before | PASS after | verdicts changed | saved occurrences checked |
|---|---:|---:|---:|---:|---:|
| recipe / SHORT | 54 | 54 | 54 | 0 | 472 |
| recipe / MEDIUM | 35 | 35 | 35 | 0 | 273 |
| recipe / LONG | 5 | 1 | 0 | 1 | 30 |
| diffuse diagnostic / MEDIUM | 14 | 13 | 2 | 11 | 51 |

The only recipe flip is the Round-8 LONG fixed-index fit: its near-floor catalog normalizations and isotropic normalization satisfy the 1σ rule. The free fit already failed. Separately, **11 of 14 distinct Round-9 released-diffuse diagnostic verdicts flip**; one already failed and two remain PASS. All parameter values, limits, errors, fired rules and source references are in [rescoring.json](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/rescoring.json); the read-only driver is [rescore.py](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/rescore.py).

### P7 method and identity

Selection uses sources within 5° whose `Flux1000` exceeds the finite catalog median, OR whose `Variability_Index` exceeds the catalog’s own `VARMIN`. The actual local **gll_psc_v35.fit** header supplies **VARMIN = 27.68824961053616** (`LAT_Point_Source_Catalog`, `VERSION=v35`); the median Flux1000 is **2.77073975×10⁻¹⁰ ph cm⁻² s⁻¹**. This is a catalog threshold read from the file, not a hard-coded variability criterion. [Local catalog](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit).

The aperture is **1° at ≥1 GeV**. Raising the energy suppresses broad low-energy PSF contamination; a compact aperture fits within the actual 10° fitted square for more neighbours. Predicted and observed counts use the same aperture, so no PSF-containment correction is required for this residual test. Predicted counts integrate the in-process model cube with 9×9 subpixels per boundary pixel; observed counts use exact selected-photon separations. Only fully contained apertures are used, with an additional one-pixel edge margin. Sources absent from the recipe model, including the target exclusion, are reported as skipped.

A separate evaluator opens the fitted Γ=2 XML and resets catalog spectral parameters to their original catalog-model values; it does not optimize. MEDIUM was already frozen. LONG retains its existing likelihood freedoms; only this separate warning evaluator resets catalog values. Diffuse and target fitted values are retained. No extra Fermitools process or fit is run for the warning. For zero-count analytic windows, the evaluator uses target normalization zero.

For an excess, the significance uses P(Poisson(μ)≥n); for a deficit, P(Poisson(μ)≤n). Inclusive exact tails are converted to a signed one-sided normal equivalent and warn at |z|>3. This is conservative for discrete small counts and is a per-source warning, without multiple-window/source correction. The aperture includes diffuse emission and overlapping-source contributions: the required “brighter/fainter than its catalog flux” sentence describes a residual against the total catalog-background prediction, not a deblended flux measurement.

Per-source selection, counts, prediction, significance, p-value, warning and skip reason enter immutable records and history. Recipe settings enter plans and science digests; the new modules enter the static execution closure, and the catalog content already enters environment identity. FINAL promotion checks retained-input hashes and recomputes aperture integration, exact counts and significance from the saved cube/photons; changed delivery, settings or catalog identity takes the normal bounded P3 path. The small diagnostic inputs survive normal run cleanup. Real PROVISIONAL→FINAL promotion reproduced the diagnostics without a fit.

### P7 real-data checks

All windows have duration **864000 s** and use the native SN_field archive. The Round-6 target is (189.885406494141°, 4.72840023040771°); the Round-9 blank is (186.95°, 8.5°). Dates were selected before inspecting these fits.

| window | UTC start | MET start | Sun min (°) | surviving in-view livetime (s) | outcome | fixed / free QC | adapter calls | prep + measurement (s) |
|---|---|---:|---:|---:|---|---|---:|---:|
| target_april | 2026-04-10 | 797472005 | 156.249 | 132837.034 | ok | PASS / PASS | 2 | 352.997 |
| target_june | 2026-06-25 | 804038405 | 84.618 | 188013.980 | ok | PASS / PASS | 2 | 350.935 |
| target_august | 2026-08-20 | 808876805 | 31.913 | 159131.421 | ok | PASS / PASS | 2 | 371.315 |
| blank_april | 2026-04-10 | 797472005 | 151.542 | 141041.354 | ok | PASS / — | 1 | 337.398 |
| blank_september | 2026-09-20 | 811555205 | 10.557 | 0.000 | excluded_sun | — / — | 0 | 0.036 |
| blank_august_supplement | 2026-08-20 | 808876805 | 28.568 | 158704.458 | ok | PASS / — | 1 | 340.126 |

**Late-September feasibility:** the September 20–30 blank window has Sun minimum 10.557° and the required cut removes all 103754.326 s of pre-cut in-view livetime. The attempted native `gtmktime` preparation returned “Zero rows returned from FT2 file for this filter” and wrote no photon file. The production runner already short-circuits this case before preparation; the resumed harness uses that exclusion path. Table counts of zero follow from zero surviving good time, not a generated photon file. No fitted region or model exists, so no likelihood fit or variability verdict is claimed. All 11 daily starts September 20–30 likewise have zero surviving livetime (september_geometry.json). The late-August blank window is explicitly supplemental, not a substitute labeled as September. This is the remaining P7 validation gap. [All late-September daily starts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/september_geometry.json).

Every selected catalog source is listed below, including skipped apertures. Positive z means brighter; negative z means fainter. The stored warning contains the exact requested sentence.

| window | catalog source / association | distance (°) | observed ≥1 GeV | predicted | signed σ | warning or skip |
|---|---|---:|---:|---:|---:|---|
| target_april | 4FGL J1222.5+0414 / 4C +04.42 | 4.273 | — | — | — | aperture outside fitted region (including one-pixel edge margin) |
| target_april | 4FGL J1225.0+0330 / 4C +03.23 | 3.823 | 2 | 1.8052 | 0.0000 | quiet |
| target_april | 4FGL J1226.7+0637 / 1RXS J122645.2+063906 | 3.707 | 2 | 1.1550 | 0.4648 | quiet |
| target_april | 4FGL J1229.0+0202 / 3C 273 | 3.745 | 8 | 4.4299 | 1.3989 | quiet |
| target_april | 4FGL J1239.4+0728 / PKS 1236+077 | 2.743 | 0 | 1.3886 | -0.6763 | quiet |
| target_april | 4FGL J1239.5+0443 / MG1 J123931+0443 | 0.000 | — | — | — | catalog source absent from recipe model (target exclusion or unsupported spectrum) |
| target_april | 4FGL J1245.8+0232 / NVSS J124533+022825 | 2.701 | 1 | 1.5119 | -0.0000 | quiet |
| target_april | 4FGL J1250.6+0217 / PKS 1247+025 | 3.685 | 1 | 1.4951 | -0.0000 | quiet |
| target_april | 4FGL J1253.8+0327 / MG1 J125348+0326 | 3.781 | 1 | 1.7017 | -0.0182 | quiet |
| target_june | 4FGL J1222.5+0414 / 4C +04.42 | 4.273 | — | — | — | aperture outside fitted region (including one-pixel edge margin) |
| target_june | 4FGL J1225.0+0330 / 4C +03.23 | 3.823 | 4 | 2.8635 | 0.4615 | quiet |
| target_june | 4FGL J1226.7+0637 / 1RXS J122645.2+063906 | 3.707 | 1 | 1.7173 | -0.0304 | quiet |
| target_june | 4FGL J1229.0+0202 / 3C 273 | 3.745 | 51 | 7.3273 | 10.4631 | YES, brighter |
| target_june | 4FGL J1239.4+0728 / PKS 1236+077 | 2.743 | 0 | 2.0409 | -1.1268 | quiet |
| target_june | 4FGL J1239.5+0443 / MG1 J123931+0443 | 0.000 | — | — | — | catalog source absent from recipe model (target exclusion or unsupported spectrum) |
| target_june | 4FGL J1245.8+0232 / NVSS J124533+022825 | 2.701 | 6 | 2.4401 | 1.7727 | quiet |
| target_june | 4FGL J1250.6+0217 / PKS 1247+025 | 3.685 | 2 | 2.3741 | -0.0000 | quiet |
| target_june | 4FGL J1253.8+0327 / MG1 J125348+0326 | 3.781 | 5 | 2.6178 | 1.1498 | quiet |
| target_august | 4FGL J1222.5+0414 / 4C +04.42 | 4.273 | — | — | — | aperture outside fitted region (including one-pixel edge margin) |
| target_august | 4FGL J1225.0+0330 / 4C +03.23 | 3.823 | 4 | 2.3273 | 0.8196 | quiet |
| target_august | 4FGL J1226.7+0637 / 1RXS J122645.2+063906 | 3.707 | 0 | 1.4241 | -0.7040 | quiet |
| target_august | 4FGL J1229.0+0202 / 3C 273 | 3.745 | 13 | 5.7836 | 2.4761 | quiet |
| target_august | 4FGL J1239.4+0728 / PKS 1236+077 | 2.743 | 3 | 1.7886 | 0.6240 | quiet |
| target_august | 4FGL J1239.5+0443 / MG1 J123931+0443 | 0.000 | — | — | — | catalog source absent from recipe model (target exclusion or unsupported spectrum) |
| target_august | 4FGL J1245.8+0232 / NVSS J124533+022825 | 2.701 | 4 | 2.1433 | 0.9556 | quiet |
| target_august | 4FGL J1250.6+0217 / PKS 1247+025 | 3.685 | 1 | 2.0002 | -0.2380 | quiet |
| target_august | 4FGL J1253.8+0327 / MG1 J125348+0326 | 3.781 | 1 | 2.1874 | -0.3647 | quiet |
| blank_april | 4FGL J1215.1+0731 / 1ES 1212+078 | 3.279 | 0 | 1.2034 | -0.5239 | quiet |
| blank_april | 4FGL J1216.1+0930 / TXS 1213+097 | 3.045 | 1 | 1.2576 | -0.0000 | quiet |
| blank_april | 4FGL J1216.2+0537 | 4.060 | 0 | 1.1730 | -0.4974 | quiet |
| blank_april | 4FGL J1222.5+0414 / 4C +04.42 | 4.459 | — | — | — | aperture outside fitted region (including one-pixel edge margin) |
| blank_april | 4FGL J1226.7+0637 / 1RXS J122645.2+063906 | 1.890 | 2 | 1.1575 | 0.4622 | quiet |
| blank_april | 4FGL J1230.8+1223 / M 87 | 3.960 | 3 | 2.7350 | 0.0000 | quiet |
| blank_april | 4FGL J1239.4+0728 / PKS 1236+077 | 3.062 | 0 | 1.3943 | -0.6808 | quiet |
| blank_april | 4FGL J1239.5+0443 / MG1 J123931+0443 | 4.767 | 1 | 4.5963 | -1.5852 | quiet |
| blank_september | 4FGL J1215.1+0731 / 1ES 1212+078 | 3.279 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1216.1+0930 / TXS 1213+097 | 3.045 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1216.2+0537 | 4.060 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1222.5+0414 / 4C +04.42 | 4.459 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1226.7+0637 / 1RXS J122645.2+063906 | 1.890 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1230.8+1223 / M 87 | 3.960 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1239.4+0728 / PKS 1236+077 | 3.062 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_september | 4FGL J1239.5+0443 / MG1 J123931+0443 | 4.767 | 0 | — | — | excluded_sun: no fitted region or model |
| blank_august_supplement | 4FGL J1215.1+0731 / 1ES 1212+078 | 3.279 | 1 | 1.4041 | -0.0000 | quiet |
| blank_august_supplement | 4FGL J1216.1+0930 / TXS 1213+097 | 3.045 | 1 | 1.4061 | -0.0000 | quiet |
| blank_august_supplement | 4FGL J1216.2+0537 | 4.060 | 0 | 1.4306 | -0.7090 | quiet |
| blank_august_supplement | 4FGL J1222.5+0414 / 4C +04.42 | 4.459 | — | — | — | aperture outside fitted region (including one-pixel edge margin) |
| blank_august_supplement | 4FGL J1226.7+0637 / 1RXS J122645.2+063906 | 1.890 | 0 | 1.3861 | -0.6744 | quiet |
| blank_august_supplement | 4FGL J1230.8+1223 / M 87 | 3.960 | 6 | 2.8448 | 1.4827 | quiet |
| blank_august_supplement | 4FGL J1239.4+0728 / PKS 1236+077 | 3.062 | 3 | 1.6314 | 0.7561 | quiet |
| blank_august_supplement | 4FGL J1239.5+0443 / MG1 J123931+0443 | 4.767 | 11 | 5.5292 | 1.9416 | quiet |

[Machine-readable table](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/source_apertures.csv) · [All source values](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/source_apertures.json) · [Plans, records, pages, command receipts and raw adapter outputs](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/science_progress.json).

**Empirical warning behaviour:**
- target_april: no warning.
- target_june: Catalog source 3C 273 (3.75° from the target) is 10.46 σ brighter than its catalog flux in this window; the frozen background model does not follow its variability.
- target_august: no warning.
- blank_april: no warning.
- blank_september: no warning (excluded by Sun; no test)
- blank_august_supplement: no warning.

**Would this catch the Round-9 problem? Only partially.** A separate retrospective evaluation of all 14 retained Round-9 frozen-model cubes produces one warning: MG1 J123931+0443 in A_30_40_2, 15 photons against 5.88574 predicted, **3.04474σ**. The other 13 windows, including all three far-Sun references, are quiet. This evaluation crops the original 0.1° auxiliary cube to the native fitted square and uses the original selected photons; it performs no fit and retains the original test-only Sun cut of 0°. It is labeled historical and does not replace the requested new real-recipe check. 3C 273 is about 6.5° from the blank position, outside the 5° rule, so P7 cannot warn about its contribution there. Aggregate source variability can also fail to reach 3σ in an individual 10-day aperture. The rule would have raised a limited caution, not diagnosed or reliably prevented the Round-9 confound. [Historical per-window records](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/historical_p7.json) · [Historical per-source table](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/historical_p7.csv).

Independent verification uses Cartesian cross/dot angles for photon recounts, explicit Poisson-probability summation and an independent normal quantile, and **13×13** aperture quadrature. All 35 usable aperture counts/significances match; maximum prediction change is **0.014920%**. [Independent checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/artifact_validation.json) · [Validation driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/validate_artifacts.py).

### Fits, timing and final source

The first September preparation attempt is preserved in `science/runs/blank_september/` and `replay.log`; it made zero likelihood calls. The harness was corrected to honor the existing production exclusion path, then resumed without rerunning the four completed fitted windows. `replay_initial.py` and `science_progress_before_sun_resume.json` retain the original harness/state. No production source changed. The resumed log is `replay_resume.log`. [Preserved completed-fit hashes and source identity](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/resume_validation.json).

| quantity | value |
|---|---:|
| fitted windows | 5 |
| requested windows | 5 |
| requested windows fitted | 4 |
| excluded requested windows | 1 |
| supplemental windows | 1 |
| likelihood adapter calls | 8 |
| fixed index calls | 5 |
| free index calls | 3 |
| likelihood wall seconds | 492.868 |
| preparation measurement seconds | 1752.807 |
| all windows seconds | 1766.685 |
| driver seconds | 1805.610 |
| extra diagnostic fits | 0 |
| failed zero good time preparations | 1 |

All fits used the final source, frozen before the first real call: **163 source/test files**, execution digest `b7677f1dc72fe0102641eb675569edba5d753dc6e1cf9863a611369233980b4c`. The harness verifies both file hashes and execution identity before each adapter call and after each window. The live lock is opened read-only and held throughout serial activated-threeML execution. Profile/null evaluations internal to an adapter are not counted as separate adapter calls. [Frozen source](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/final_source_before_fits.json) · [Timing receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/fit_counts_and_wall_times.json) · [Initial replay log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/replay.log) · [Resumed replay log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/replay_resume.log) · [Environment entry point](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/run_fits.sh).

### Live-state interplay

**1,292 waiting checkpoints, no current records: zero P3 reruns.** A complete operational-root clone starts with the required ledger SHA. `refresh_code` changes no tables. The probe advances only the copied readiness clock, claims every waiting checkpoint through real `state.claim` and `R5Runner.one`, and stops at the fetch boundary. New settings are picked up on claim; artificial claim state/timestamps are restored for comparison.

| role / recipe | scheduled windows | settings refreshed on claim | reruns |
|---|---:|---:|---:|
| cum / SHORT | 895 | 895 | 0 |
| cum / MEDIUM | 386 | 386 | 0 |
| cum / LONG | 11 | 11 | 0 |
| bin / SHORT | 1279 | 1279 | 0 |
| bin / MEDIUM | 11 | 11 | 0 |
| bin / LONG | 2 | 2 | 0 |

All 1292 plans change, adding 2584 immutable old/new revision rows. Moon 15° and P6 enter all recipes; P7 enters MEDIUM/LONG, with SHORT explicitly excluded. The clone still starts before Round 8, so LONG also picks up its already-approved 25° Sun cut. SHORT stays flag-only. Attempts, rerun flags, anchor revisions, other non-plan checkpoint fields, 17 merged checkpoints, legacy rows and all other tables remain unchanged. [Counts and invariants](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/interplay.json) · [Claim probe](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/interplay.py).

A separate comparison against plans regenerated by the actual Round-9 snapshot confirms that the Round-9→10 transition changes only Moon flag, P6 QC and P7 diagnostic settings plus their fingerprints. Sun settings and every other plan field are identical for all 1,292 checkpoints. [Round-9 versus Round-10 comparison](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/round9_to10_interplay.json).

### Current-live-root command footprints

Each command uses an independent copy of the current live operational root, dummy credentials and blocked HTTP/socket connections. Fermitools imports are forbidden; daemon locking points to its copied root. Python write operations and SQLite sidecar changes are recorded as in Round 9.

| command | created | modified | deleted | blocked HTTP attempts | exit |
|---|---|---|---|---:|---:|
| schedule --dry-run --live | none | none | none | 0 | 0 |
| schedule --live | logs/r5_poll.jsonl<br>logs/r5_poll.lock | none | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 6 | 0 |
| daemon --once --live | logs/r5_poll.jsonl<br>logs/r5_poll.lock<br>state/daemon_heartbeat.json<br>state/host_quota.json<br>state/host_quota.lock | logs/pipeline_events.jsonl<br>state/ledger.sqlite3 | state/ledger.sqlite3-shm<br>state/ledger.sqlite3-wal | 26 | 0 |

The copied daemon reports 264 claims and 20 processed attempts; claim_budget_exhausted=True. These are offline/rate-admission outcomes, not fits or a live throughput benchmark. Poll-error logs appear because networking is deliberately blocked. The dry run creates no files and attempts no HTTP. [Complete footprint](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/footprint.json) · [Driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/footprint.py).

### Current decisions and open items

- **Sun cut 25° — decided (PI, 2026-10-27), conservative and unmeasured.** SHORT remains flag-only; MEDIUM/LONG cut.
- **Sun threshold: unmeasured (confounded); a measurement needs independent fields or seasons.** This supersedes Round 9’s “measured” label.
- **moon_flag_deg provisional 10° — decided (PI, 2026-10-27): default 15°.**
- **Moon cut — decided (PI, 2026-10-27): no cut; revisit with an ecliptic field.**
- **SHORT neighbour-flare check — open.** SHORT has no catalog sources in its model and is excluded from P7.
- **P7 late-September blank validation — unavailable under the retained real-recipe Sun cut.** Supplemental August results do not close it.
- **SUN_TEMPLATE — retained, deferred.** No input fetch or template change.
- MEDIUM/LONG reference validation, missing-ROI control limitations, trigger-clock cache growth, D50, peak-based clocks and trial calibration remain open.

### Preservation

All **346,620 earlier evidence files**, all **nine protected science files**, the original Round-9 snapshot sources, live state/logs and project git index are unchanged. The only report changes are this appended section and the requested first-line replacement; earlier report body text is byte-for-byte preserved. The live ledger SHA remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. No network transfer, live-root build/test, project commit, live scheduling or launchd change occurred. Test-suite commits were confined to disposable toy repositories. New evidence is confined to `round10_replay/`. [Preservation receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/invariants.json) · [Resumable work state](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round10_replay/WORK_STATE.txt).

## Round 11

Authority: [Round-11 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round11.md) and [Round-10 independent verification](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round10_verify/VERIFY_round10.md). **Both Round-11 items are done.** The first-line BUILT verdict describes this round's two requested repairs; it does not upgrade historical validations or change the accepted September Sun exclusion. No real fits were needed or run.

| id | status | test | file:line |
|---|---|---|---|
| R10V-1 | done; each extension keyword family overrides the primary family; same-scope contradictions rejected | `test_R10V_1_verifier_epoch_probes`, `test_R10V_1_extension_family_precedence`, `test_R10V_1_primary_family_fallback`, `test_R10V_1_same_scope_contradictions_rejected`, position-unit and Moon regressions | [engine/r5_moon.py:9](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_moon.py:9); [engine/r5_moon.py:44](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_moon.py:44); [engine/r5_data.py:222](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:222); [engine/tests/test_r5_round11.py:39](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round11.py:39) |
| R10V-2 | done; record and page warning describe the aperture count residual against the frozen-model prediction | `test_R10V_2_warning_record_FINAL_history_page[above/below]`; unchanged-statistic comparison | [engine/r5_neighbours.py:99](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_neighbours.py:99); [engine/tests/test_r5_round11.py:144](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_r5_round11.py:144) |

### Corrected R9V-3 status

**R9V-3 is done now, as a result of R10V-1.** The Round-10 claim that it was already done was premature: its header merge allowed a primary scalar epoch to mask the extension's split epoch, and allowed primary frame aliases to conflict with authoritative extension aliases. The verifier's finding is confirmed by pre-edit reproductions, not merely accepted from its report. Both mandatory epoch probes now have the correct outcome. This paragraph supersedes the earlier R9V-3 completion statements; all earlier report text after the first line remains byte-for-byte intact.

### FT2 resolution and native-data proof

The shared resolver normalizes the MJDREF scalar/split family and RADESYS/RADECSYS aliases within each HDU, then selects extension values before primary values. EQUINOX, TIMESYS, TIMEREF, TIMEUNIT, TIMEZERO and the SC_POSITION column's TUNITn follow the same precedence. A missing split-epoch component is zero within that scope; components are never borrowed from another HDU. With no epoch family in either scope, the existing native Fermi default is retained. Contradictory scalar/split epochs or frame aliases in either scope raise ConfigError before a joined file is written; consistent encodings are accepted, with one floating-point-MJD rounding unit allowed for scalar/split equivalence.

The join compares the effective SC_POSITION unit while preserving every other column-definition check and the first chunk's output headers. This accepts an inherited unit when it agrees with an explicit extension unit and rejects incompatible units. `join_spacecraft`, the canonical science digest, and Moon diagnostics use `geometry_metadata`; no separate Moon inheritance rule was introduced.

The verifier's primary-equal/extension-different case (51910.25 versus 51911.25) now rejects without output. Its primary-different/extension-equal case now joins. All six original FT2 probes pass, including the cross-HDU frame-alias case. The native FSSC archive splits and rejoins with **496,125 rows and all 31 decoded columns exactly equal**; effective geometry and the original archive's SHA256 are unchanged. [Pre-fix reproductions](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/before_probes.json) · [Post-fix probes and native proof](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/after_probes.json) · [Probe driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/scripts/verify_probes.py).

### Neighbour warning and identity

The emitted sentence is now: “Counts around catalog source NAME (D° from the target) are N σ above|below the frozen-model prediction in this window; variability of that source is a likely cause, and the frozen background model does not follow it.” The existing `neighbour_check`, per-source `warning`, and `neighbour_warnings` fields retain their names. Both signs pass through immutable record publication, FINAL recomputation, promotion, history JSON and the local HTML page. The promotion preserves the science digest and fit reference; the tests also replace a forged stale warning by recomputing retained inputs.

The statistic, 1° aperture, energy selection at or above 1 GeV, 5° source radius and strict >3σ warning threshold are unchanged. Re-evaluation of the exact pre-fix synthetic inputs gives identical values in every non-wording field, including observed counts, predictions, signed significance, tail probability, source selection and settings. Earlier scientific records and pages were not rewritten. [Warning parity receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/warning_parity.json) · [Parity driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/scripts/verify_warning_parity.py).

### Tests and preservation

Combined `engine/tests code/tests`: **717 passed / 0 failed with RUBINLAT_FGL explicitly unset; 717 passed / 0 failed with it explicitly set**. Both runs retain the existing two dependency warnings. All **33 new cases pass**. On the actual Round-10 archive (`1d224af4d2489c37bf8e64d9618be3a1e620895ac23055835942ca598c8bd166`), **14 defect cases fail and 19 compatibility controls pass**, with zero collection errors or skips. The 14 failing IDs exactly match the pre-fix worktree run. R10V-1 and R10V-2 therefore each have regressions that fail before the fixes and pass afterward. The Round-10 snapshot's original 163 source/input files remain unchanged; only the new test file was added to the disposable extracted tree.

[Unset suite](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/tests_unset.log) · [Set suite](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/tests_set.log) · [Round-10 negative control](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/tests_negative.log) · [Test summary and failing IDs](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/tests_summary.json) · [Reproducible test launcher](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/scripts/run_tests.sh) · [Environment](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/environment.json).

An initial implementation attempted to deepcopy live Astropy column definitions; the focused suite exposed a BufferedReader copy error. The implementation now copies public column metadata. The failed attempt and initial probe log are retained; the subsequent focused run passed all 99 Round-9/10/11 cases, and both full suites above ran on the final source. [Initial focused log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/focused.log) · [Passing focused log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/focused_v2.log).

Only three production files and the new regression file changed. All **nine protected science files**, **67 live state/log files**, and **461,775 earlier file metadata entries** remain unchanged, apart from the explicitly authorized report update. Project HEAD and index are unchanged. The live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Tests and verification probes ran under the saved no-network/output-write guard; RUBINLAT_DATA always pointed to Round-11 scratch space (individual tests use their own scratch fixtures). No project commit, live-root build/test, network transfer or real fit occurred; commits were confined to the test suite's disposable toy repositories.

[Preservation receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/preservation.json) · [Source and test diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/source_changes.diff) · [Final source hashes](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/final_source.json) · [Current work state](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round11_replay/WORK_STATE.txt).


## Round 12

Authority: [Round-12 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round12.md) and [Round-11 verification](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round11_verify/VERIFY_round11.md). **All three Round-12 deliverables are done:** the R11V-1 repair, the GET-only probe, and the commit plan. “Done” for the third item means the requested plan is complete; no project commit has been made. Earlier report body text is preserved.

### Recommendations (Part A)

| Next step | Recommendation | Reason |
|---|---|---|
| R11V-1 test race | Do now; completed | A lost test result caused a false suite failure despite correct capacity enforcement. Fixing its reporting channel improves verification without changing the scheduler. |
| Commit rounds 6–11 | Later; plan completed now | The brief prohibits commits. The cumulative worktree also contains uncommitted earlier prerequisites, ignored external test fixtures and two pre-existing protected-file deltas that the PI should review in the concrete plan. |
| FSSC watcher | Do now as a one-shot read-only probe; completed | It can report TLS/HTTP availability without submitting a query or triggering any work. No background watcher, service or launchd job was installed. |

### Status

| id | status | test | file:line |
|---|---|---|---|
| R11V-1 | done; separate child result files, child exit checks and one-attempt DB assertion | `test_R11V_1_two_process_cap_race`; forced old/new interleaving; 200 repetitions | [code/tests/test_store_scheduler.py:217](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/code/tests/test_store_scheduler.py:217); [code/tests/test_store_scheduler.py:228](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/code/tests/test_store_scheduler.py:228) |
| FSSC-PROBE | done; single GET, verified TLS, no redirect/body/state access, bounded deadline | `test_probe_local_tls_and_http`, `test_probe_total_deadline_includes_trickling_headers`, resolver/configuration/unsafe-endpoint controls | [engine/fssc_probe.py:53](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fssc_probe.py:53); [engine/r5_data.py:92](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:92); [engine/rubinlat_orcus.py:68](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/rubinlat_orcus.py:68); [engine/tests/test_fssc_probe.py:114](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_fssc_probe.py:114) |

### R11V-1 proof (Part B)

The pre-edit source at lines 221 and 223 used `write_text(read_text() + outcome)` on one shared file, while line 244 read that file after joining children without checking their exit codes. The saved verifier claimed “Two correct transaction outcomes are lost by unsynchronized read_text + write_text in the test”; this was confirmed locally before drawing the conclusion.

The reproduction calls the actual `_racer` helpers from the saved pre-edit source and the fixed source. In the old helper, both children read the empty shared file before either writes; OK writes first and BP overwrites it. Both processes exit 0, the independently recorded outcomes are BP and OK, and the database contains one attempt, but the shared file retains only BP. In the fixed helper, both children reach publication together and OK again writes first; each has its own path, so both outcomes remain. No scheduler or store code changed and no scheduler defect was found.

The actual fixed test function was then invoked in a loop on **200 fresh scratch directories**, with the catalog environment set: **200 passed / 0 failed**, including both exit-code assertions and the DB check on every iteration. It also passes in all four final full-suite runs. [Forced results](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/race_results.json) · [200-run receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/race_repeat.json) · [Driver calling the original/fixed helpers](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/scripts/race_proof.py) · [Log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/race_check.log).

### Probe behavior and command (Part C)

`fssc-probe` uses `FSSC().session` and the shared `FSSC.query_endpoint()` helper. The helper reads `astroquery.fermi.FermiLATClass.request_url`; the daemon’s submit subclass now explicitly uses that same helper. No URL or CA path is copied into the probe. Requests retains the daemon’s certificate verification, CA-bundle environment and proxy behavior. The deployed interpreter’s default CA bundle was read as `/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/certifi/cacert.pem`; `REQUESTS_CA_BUNDLE` / `CURL_CA_BUNDLE` keep their normal Requests precedence. There is no verification override.

Each valid call performs at most one GET, with redirects disabled and response streaming enabled; it closes the response after headers without reading the body. No query submission, data download, fallback host, plain HTTP, AWS mirror, daemon, fetch, rate-ledger or pipeline-ledger access occurs. A POSIX wall deadline bounds DNS, TLS and response headers as well as Requests’ timeout; the CLI runs on the main thread. The accepted timeout is finite, greater than 0 and no more than 60 seconds. Invalid numeric bounds return the “other” record without a request.

The four required cases passed against local TLS stubs using both the test interpreter and the actual threeML command interpreter. The wrong-subject certificate was signed by the same trusted local CA as the valid certificate, so its failure proves hostname/IP verification. Additional tests cover DNS and resolver timeouts, trickling headers, HTTP redirects, invalid CA configuration, unsafe configured endpoints and prevention of ledger/pipeline calls. [Runtime and local-stub receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/probe_runtime_check.json) · [Runtime driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/scripts/probe_runtime_check.py).

**Claude’s exact command outside this sandbox** (one observation, no watcher installation):

```bash
cd /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
env -u PYTHONPATH \
  PYTHONDONTWRITEBYTECODE=1 \
  PYTHONWARNINGS='ignore:Experimental:UserWarning:astroquery.fermi' \
  RUBINLAT_DATA="$PWD/RubinLAT_data/test_tmp_phase3/round12_replay/probe_unused" \
  /Users/salim/anaconda3/envs/threeML/bin/python -B -m engine.rubinlat_orcus fssc-probe --timeout 10
```

Keep the daemon’s normal TLS/CA/proxy environment when running it; do not add an alternate CA or bypass flag to obtain a success. The `RUBINLAT_DATA` value above is scratch and is not accessed by this command. The warning filter suppresses Astroquery’s known import-time experimental notice, leaving one JSON line on stdout. Each line has `time` (UTC), `endpoint`, `outcome` and `detail`. Exception details contain classes or fixed descriptions, never raw proxy/credential-bearing exception text.

| Exit | Outcome | Meaning |
|---:|---|---|
| 0 | reachable | Verified TLS and HTTP 2xx at the daemon’s configured query endpoint. |
| 10 | tls_error | TLS handshake/certificate verification failure; subject/IP mismatch is identified in detail. |
| 11 | dns_failure | DNS resolution failed. |
| 12 | timeout | Connect, resolver, response-header or whole-call timeout. |
| 13 | http_error | Non-2xx HTTP, including 503 and unfollowed redirects. |
| 14 | other | Other transport/configuration error, including an unusable CA path or invalid numeric timeout. |

This environment made **no external network request**, so the current FSSC outage/recovery was not rechecked. Exit 0 establishes TLS/HTTP reachability only; a GET cannot prove that a future POST, queued query or file delivery will succeed. Success never authorizes `daemon --once --live`. The shared-helper source change also changes the existing code identity on a later authorized run; no live plan or record was refreshed here.

### Commit plan (Part D)

[COMMIT_PLAN.md](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/COMMIT_PLAN.md) proposes branch `orcus-phase3-round12-reviewed` and two commits: ignore rules, then one coherent cumulative pipeline/source/test snapshot through Round 12. This includes prerequisites from before Round 6 because the current worktree has never committed those dependencies. It classifies all **314** changed/untracked nonignored paths (**90 commit, 215 exclude, 9 ask PI**), enumerates ignored paths separately, pins the 92 proposed core files (90 plus two conditional protected-file deltas), and supplies exact approval commands. Data, caches, FITS and generated audit evidence are excluded; optional narratives and the machine-specific plist are held for the PI. Four ignored real FITS fixtures are an explicit external prerequisite for testing a fresh clone. The 99 proposed/optional candidates were scanned for secret patterns; only three redaction/test-code locations matched, reported by file:line and class with no values. The existing ignore rules have credential/evidence gaps, so a patch is provided but not applied. The allowed dry-run add was denied when Git tried to create `index.lock`; read-only inventory and the unchanged-index hash cover the completed plan.

### Tests and preservation

Final combined `engine/tests code/tests`: **734 passed / 0 failed with RUBINLAT_FGL unset**; **734 passed / 0 failed in each of three catalog-set runs** (worst: **734 / 0**). All runs have zero errors/skips and the same two existing dependency warnings. [Unset log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/tests_unset.log) · [Set 1](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/tests_set1.log) · [Set 2](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/tests_set2.log) · [Set 3](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/tests_set3.log) · [JUnit summary](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/tests_summary.json) · [Reproducible launcher](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/scripts/run_tests.sh).

Retained preliminary evidence is explained: the initial focused run had one fixture expectation failure because a bound but non-listening macOS socket timed out instead of refusing the connection; that “other” control was replaced by a deterministic missing-CA configuration case, and all focused tests passed. The first unset run passed 732 tests before the two unsafe-endpoint cases were added; it is superseded by the final 734-case run. No production defect was hidden by either harness correction. The full-suite cases use real local TLS servers plus injected resolver/configuration failures; no Internet or Fermitools call was made. Test-suite commits occur only in disposable toy repositories under this round’s scratch output.

Only three existing source/test files changed and two new files were added; [the saved Round-11→12 diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/source_changes.diff) records them. All **nine protected science files**, **67 live state/log files**, project HEAD/refs/index and `.gitignore` remain unchanged. The **524,798** earlier file metadata entries are unchanged except for this authorized report update; the Round-11 archive hash is unchanged. The earlier report body is byte-for-byte retained, with only the first line replaced and this section appended. The live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. All new evidence stays under `round12_replay/`. [Preservation checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/preservation.json) · [Preservation driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_replay/scripts/check_preservation.py).


## Round 13

Authority: [Round-13 brief](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round13.md) and [Round-12 verification](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round12_verify/VERIFY_round12.md) (findings R12V-1 to R12V-3). **Three of three Round-13 items are done.** Each defect was reproduced on the Round-12 snapshot (SHA256 `5f155de92cf7fbe03c486cb96a7e3d43442653fa96d254e12646237a7231cb82`) before its fix was accepted. The new [round13_replay/COMMIT_PLAN.md](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/COMMIT_PLAN.md) **supersedes `round12_replay/COMMIT_PLAN.md`**, which is unchanged. No project commit, staging or `git add` of any kind occurred.

This round was started by codex, cut off by a usage limit (about 11:46 CDT) before it wrote this section, and finished by a Claude agent on 2026-10-27. [Codex log](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round13.log) · [Work state](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/WORK_STATE.txt).

### Status

| id | status | test | file:line |
|---|---|---|---|
| R12V-1 | done; the probe sends the prepared GET through the session's adapter, so Requests never builds `Response.next` and reads no body | `test_R12V_1_no_response_body` (7 statuses × finite/stalled body = 14 cases); `test_R12V_1_daemon_transport_settings` (4 cases) | [engine/fssc_probe.py:64](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fssc_probe.py:64)–70; [engine/tests/test_fssc_probe.py:222](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_fssc_probe.py:222); [engine/tests/test_fssc_probe.py:270](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/test_fssc_probe.py:270) |
| R12V-2 | done; plist listed as a required external test prerequisite (not committed), plus a sixth prerequisite found by the full-tree run; a fresh clone of HEAD + the commit set + the six listed files passes the full suite | `build_R12V_2` + full suite on `candidate_round13_final`: 752/0 unset, 752/0 set; the old plan's tree fails `test_plist_guard` and `test_R5_1_plist_catalog_explicit` | [COMMIT_PLAN.md:18](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/COMMIT_PLAN.md:18) (prerequisites), :31 (plist reason); [plan_checks.py:38](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/scripts/plan_checks.py:38); unchanged `engine/tests/test_r5.py:391`, `engine/tests/test_r5_round6.py:52` |
| R12V-3 | done; all 18 locations listed with a recommendation each; no code change | `check_R12V_3`: Round-12 plan misses 18/18, Round-13 plan covers 18/18 | [COMMIT_PLAN.md:37](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/COMMIT_PLAN.md:37); rows :45 (`engine/askpi.py:7`) and :46 (`engine/pipeline_config.py:7`); [plan_checks.py:21](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/scripts/plan_checks.py:21) |

### Corrections to Round 12

**"Response body not read" was false for redirects.** Round 12 stated that the probe "closes the response after headers without reading the body" (line 1709 above) and listed "no redirect/body/state access" (line 1695). With Requests 2.32.3, `Session.send()` builds `Response.next` even when `allow_redirects=False`, and `resolve_redirects()` reads the redirect body to do so. On the Round-12 snapshot, the new regression fails all **10 redirect cases** (301, 302, 303, 307, 308; finite and stalled) with "Response body read attempted"; the four 200/503 controls pass. A separate check that uses a different hook (it counts stdlib `http.client` body-read calls, runs the real CLI `main()`, and verifies TLS against the real FSSC host name mapped to loopback) agrees. On the Round-12 tree, all 8 redirect cases read the body, and a redirect whose body stalls waits for the whole deadline (3.00 s) and returns **12 (timeout) instead of 13**. On the current tree, every case makes zero body reads and one GET; redirects return 13 within 0.005 s, finite or stalled. The CLI detail text "HTTP N; response body not read" is now accurate and is unchanged. [Negative control](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/R12V_1_negative/tests.log) · [Independent check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/claude_checks/r12v1_independent.json) · [its driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/scripts/claude_r12v1_check.py).

**"Done" for the commit plan was premature.** Round 12 stated that all three deliverables were done (line 1680) and listed four FITS files as the only external prerequisite (line 1739). HEAD plus the exact 92-path proposal and those four files fails both plist tests with `FileNotFoundError` for `ops/org.rubinlat.daemon.plist`. Running the *full* suite on the reconstructed tree, rather than only the two failing tests, exposed a second undeclared prerequisite: without `audits/orcus_pipeline_2026-10-23/phase3_costs.json`, `cost_model()` (`engine/r5_policy.py:199`) falls back to an absent phase-2 file, and 21 tests fail in each environment. Neither the Round-12 plan nor the Round-12 verifier found this, because the verifier ran only the two selected tests. [Old-plan negative results](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/plan_negative_exact_results.json) · [five-file candidate, 21 failures](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/candidate_unset/tests.log).

The earlier report text is left as written; this section corrects it.

### R12V-1: probe repair

The probe prepares the GET with the daemon client's own session (`session.prepare_request`), merges settings with `session.merge_environment_settings(url, {}, True, None, None)` exactly as `Session.request` does, and calls `session.get_adapter(url).send(...)`. TLS verification, CA-bundle precedence (`REQUESTS_CA_BUNDLE` over `CURL_CA_BUNDLE` over the session default), proxies, client certificates and `trust_env` are therefore the daemon's. The four transport-parity cases compare the actual adapter arguments and headers from the probe with those from the ordinary `Session.request` path and find them identical. The regression runs a real local TLS server that sends 200, 503 or redirect headers and then either a finite body or no body at all, keeping the connection open. It asserts zero urllib3 body-read calls, a return within 0.6 s with a 1.2 s timeout, exit 0 or 13, one GET, the unchanged one-line JSON record, no pipeline-state access, and restoration of the earlier SIGALRM handler, remaining timer and interval. The command line and exit codes 0/10/11/12/13/14 are unchanged, so the 30-minute watcher needs no change.

All **35 focused probe tests pass**. Codex's **28 local runtime checks** (base Python and the threeML interpreter: reachable, wrong subject, DNS, timeout, 503, finite and stalled 302/301, missing CA, resolver timeout, trickling headers, plain HTTP, other host) give the expected exit codes, with zero body reads and no state or SQLite access. No request reached the real FSSC. [Focused log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/focused/tests.log) · [Runtime receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/probe_results.json) · [Source diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/source_changes.diff).

### R12V-2 and R12V-3: the superseding commit plan

The commit set is unchanged: the `.gitignore` patch, then exactly 92 pinned core paths (90 commit + the two pre-existing protected-file deltas for PI review). Six external files are now **required** prerequisites, each with its size and SHA256 pinned: the four FITS fixtures, `ops/org.rubinlat.daemon.plist`, and `audits/orcus_pipeline_2026-10-23/phase3_costs.json`. **Plist decision: a required external prerequisite, not committed.** Reason: the two tests deliberately check this deployment's interpreter, catalog, autofix and shutdown settings. A hash-pinned external copy satisfies them unchanged without publishing a machine-specific launch configuration. A portable template would change what the tests check, so it is left as a separate PI decision. Neither test was weakened or skipped. The cost-model file stays generated evidence outside the commit, and its values are unchanged. Note for the PI: production code (`engine/r5_policy.py:199`) reads this uncommitted audit file. Committing it, or a copy, is a separate decision.

Proof: a fresh `git clone` of HEAD `d13b1107…` with its own Git metadata, the 92 core paths overlaid, the ignore patch applied and only the six listed files added (272 files, byte-identical to codex's earlier `candidate_round13_isolated` tree, whose suites the usage limit interrupted). It passes `engine/tests code/tests` with **752 passed / 0 failed / 0 errors / 0 skipped with RUBINLAT_FGL unset and 752 / 0 / 0 / 0 set**. After both runs the tree still equals HEAD plus the pinned files: no changed or extra files, its own HEAD, an unchanged baseline index and nothing staged. The current non-ignored Git status still matches the plan's 314-path inventory (90 commit, 215 exclude, 9 ask PI). [Candidate results](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/plan_positive_results_final.json) · [Manifest](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/candidate_round13_final_manifest.json) · [Integrity](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/candidate_integrity.json) · [Unset log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/candidate_final_unset/tests.log) · [Set log](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/candidate_final_set/tests.log) · [Driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/scripts/claude_finish.py).

The plan's ask-PI table lists all 18 absolute-path locations from the verifier's `machine_paths.json`, each with a recommendation. A fresh scan finds the same 18. They are two executable defaults, named explicitly as the private-memory default `engine/askpi.py:7` and the credential-file default `engine/pipeline_config.py:7`; three test locations; and thirteen documentation locations. No code change was made: disclosure meets the brief, and changing memory lookup or credential discovery would change operational policy. No memory or credential contents appear in the plan.

### Tests, race loop and preservation

`engine/tests code/tests` on the worktree, same runner, interpreter and scratch environment for each run: **752 passed / 0 failed with RUBINLAT_FGL unset** and **752 / 0 in each of three set runs** (worst 752/0), with zero errors and skips throughout. Codex ran the unset run and set run 1 (11:32 and 11:36 CDT, after the last source edit at 11:31). Its set run 2 was interrupted. The Claude agent deleted that partial run and reran set runs 2 and 3 (14:57 and 15:01 CDT). The R11V-1 test passed **200/200** on fresh directories. [Suite receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/suite_results.json) · [Unset](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/unset/tests.log) · [Set 1](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/set1/tests.log) · [Set 2](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/set2/tests.log) · [Set 3](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/set3/tests.log) · [Race receipt](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/race_repeat.json).

Among source and test files, only `engine/fssc_probe.py` and `engine/tests/test_fssc_probe.py` changed, and none was added. All nine protected science files, the 66 live state/log files, the Round-12 archive, project HEAD, refs and index, and `.gitignore` are unchanged. The 681,474 earlier file-metadata entries recorded when codex started the round are unchanged apart from this report, which keeps its earlier body byte for byte, with only the first line replaced and this section appended. The live ledger SHA256 is `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8` at the start and end of the round. Tests used scratch data roots under `round13_replay/` and a guard that allows loopback networking only and Python writes only under `round13_replay/`. No external network, fit or Fermitools run took place. The only commits were the suite's own disposable toy repositories. The concurrent EBL study and `fermitools.lock` were left alone. Partial runs from the cut-off session (`candidate_isolated_unset/`, `candidate_complete_set/`) and preliminary candidates are kept and not counted. [Preservation checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/preservation.json) · [Final source hashes](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round13_replay/final_source.json).

## Parallel round P1

Authority: [BRIEF_phase3_parallel_r1.md](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_parallel_r1.md) (PI ruling 2026-11-03: run follow-up checkpoints in parallel, first on this machine's cores). **A Claude agent built this round under the codex-quota ruling** (codex out of quota until 2026-11-06); a separate Claude agent verifies it and codex re-checks later. **Status: PARTIAL.** P1–P7 are built and tested, and the real-data identity check is done. The N=12 timing test is pending: it started when the 1-minute load fell to 3.77 (06:32Z), but another project's 8-worker fits started at about 06:43Z and the load rose to 160–260. On the orchestrator's instruction the timing outputs are unused (marked `CONTAMINATED.json`), the interrupted N=1 timing run was stopped, and the rerun command is given below.

Starting point: before any edit, `engine/ code/ ops/ skills/` were byte-identical to `phase3_round13_worktree.tar.gz`. Round 14 was not built. No commit, staging or `git add`; no network; the live ledger was read only through a copy; nothing written under the live root. Evidence root: [parallel_p1/](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/).

### Status

| id | status | test (engine/tests/test_r5_parallel.py) | file:line |
|---|---|---|---|
| P1 | done. `daemon --workers N`, `RUBINLAT_R5_WORKERS`, `pipeline_config.R5_WORKERS = 1`; invalid values give exit 78. Default 1 runs the existing serial loop (no worker process). `daemon --once --workers N` is the one-shot form; the legacy `run` command (non-R5 items) is unchanged. | `test_P1_workers_cli_and_config` :136, `test_P1_invalid_workers_is_configuration_error` :157 (3 cases), `test_P1_default_one_is_the_serial_path` :163 | [pipeline_config.py:26](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/pipeline_config.py:26) (`r5_workers` :43); [rubinlat_orcus.py:41](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/rubinlat_orcus.py:41), :95; [r5_daemon.py:276](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:276), `_parallel` :372 |
| P2 | done. Spawn context; picklable worker factory; claims exclude in-flight events, so each event's checkpoints keep the serial order. | `test_P2_per_event_order_under_four_workers` :181 (8 events × 5 items, N=4), `test_P2_spawn_context_and_picklable_factory` :200, `test_P2_N1_equivalence_of_ledger_end_state` :212 | [r5_parallel.py:136](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_parallel.py:136) (`worker_main`), :321 (`claim_batch`); [r5_state.py:287](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:287) (`claim(exclude_orcus=)`); [r5_runner.py:368](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:368) (`process`) |
| P3 | done. Claims stay in `R5State.claim` (`BEGIN IMMEDIATE`) under `supervisor.lock`. A dead worker's item returns to `queued`; after a coordinator crash, restart waits for the workers to die, then runs the unchanged `recover_running`. SQLite model below. | `test_P3_claims_atomic_across_processes` :231 (6 claimer processes), `test_P3_kill_worker_mid_item_requeues_once` :252, `test_P3_kill_coordinator_mid_cycle_then_restart` :279, `test_P3_serial_runner_refuses_while_workers_alive` :311, `test_P3_mixed_daemons_excluded` :331 | [r5_parallel.py:47](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_parallel.py:47) (`workers_alive`), :272 (`lost`), :511 (`run_parallel`); [r5_state.py:303](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:303) (`release`); [r5_runner.py:332](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:332) (serial guard); [r5_daemon.py:299](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:299), :316 |
| P4 | done, as preferred. Workers hold `LOCK_SH`; every existing user keeps `LOCK_EX`. A waiting exclusive user goes before new sharers. | `test_P4_shared_lock_gate_orders_exclusive_before_new_sharers` :345, `test_P4_exclusive_user_arrives_while_workers_measure` :365 | [pipeline_common.py:46](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/pipeline_common.py:46)–66; [r5_runner.py:202](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:202) |
| P5 | done. Default 2 concurrent FSSC queries (`FSSC_CONCURRENCY`, `RUBINLAT_FSSC_CONCURRENCY`, `--fssc-concurrency`), separate from N, enforced across processes. Submit quota and query-pending handling are unchanged and apply per worker. | `test_P5_fssc_concurrency_bound_separate_from_workers` :399 (bound 2 and 3 with N=4; the peak equals the bound), `test_P5_busy_slots_defer_as_rate_limited` :417 | [fssc_rate.py:37](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fssc_rate.py:37); [r5_data.py:486](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:486)–496 |
| P6 | done. Run directories and PFILES are per attempt and per process. The coordinator never reconciles or sweeps an in-flight event. Autofix merges wait until nothing is in flight. The heartbeat has a per-worker list. SIGINT/SIGTERM drain; a second signal aborts and requeues. | `test_P6_run_directories_and_pfiles_never_collide` :440, `test_P6_sigterm_drains_in_flight_and_claims_nothing_new` :453, `test_P6_second_signal_aborts_and_requeues` :465, `test_P6_cleanup_sweep_skips_in_flight_events` :496, `test_P6_reconcile_skips_and_later_runs_in_flight_events` :508, `test_P6_autofix_merge_waits_for_quiescence` :520 | [r5_parallel.py:364](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_parallel.py:364) (heartbeat), :388 (`dispatch_phase`), :406 (`drain`), :489 (`autofix_tick`); [r5_safety.py:35](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_safety.py:35), :191, :253; [r5_daemon.py:131](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:131) (`reconcile_events`), :428 |
| P7 | done. A code change (coordinator check before each claim batch, or a worker's report after an item) stops claims; in-flight items finish; exit 75. Disk-low stops claims for the cycle; in-flight items finish or defer as `disk_low`. | `test_P7_code_change_stops_claims_and_in_flight_finish` :537, `test_P7_disk_low_stops_claims_and_in_flight_finish` :552 | [r5_parallel.py:316](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_parallel.py:316) (`allowed`), :321, :255 (`finish`) |

The tests use stub stages in real `R5Runner` workers (no Fermitools), from [parallel_stubs.py](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/tests/parallel_stubs.py). **26 new tests: 26 pass on this tree; 25 fail on the round-13 snapshot** with the test files copied in ([negative run](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/negative_round13/tests.log)). The 26th, `test_P3_claims_atomic_across_processes`, passed there in its first form, because round-13 claims were already atomic. It now also checks per-event exclusion (`exclude_orcus`) across six claimer processes, and on round 13 its claimer processes fail on that argument ([re-run](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/negative_round13_claim/tests.log)).

### Concurrency design

- **Coordinator and workers.** The daemon process remains the coordinator. It does polling, reconcile, cleanup sweeps, claims, recovery, autofix ticks and the heartbeat. With N>1 it spawns N long-lived worker processes (`multiprocessing` spawn). Each worker builds a production `R5Runner`, whose `load_execution` imports the whole closure at start. Each worker runs one claimed item at a time through `R5Runner.process`, the per-item body of `run()`. In-flight items continue across cycle boundaries. Claims stop while the coordinator polls Orcus.
- **SQLite: per-process connections with a busy timeout.** Every process opens a connection per operation (`Ledger.connect`: WAL, `timeout=30`, short transactions); claims and reconciles use `BEGIN IMMEDIATE`. Making the coordinator the only writer was rejected: the per-item path writes the ledger in about twenty places, and routing them through the coordinator would rewrite the science path. At most one item per event is in flight, and the coordinator never reconciles, refreshes or sweeps an in-flight event, so every event's rows and files have one writer at a time. The only cross-event writes, `ready()` and `claim()`, touch queued or waiting rows. A reconcile skipped for an in-flight event runs when that item finishes, before the event's next claim. The parallel heartbeat reads through a live connection, because a file copy of the database can be torn while workers commit.
- **Recovery.** Workers hold `LOCK_SH` on `state/r5_workers.lock` for life. Each worker is its own process group, ignores SIGINT/SIGTERM, and kills its group when the coordinator dies (watchdog on the parent sentinel). For a dead worker, the coordinator kills that worker's group, returns its one item from `running` to `queued` (the `recover_running` update for one row) and respawns the slot. The serial `run()` refuses to claim or recover while any worker lives. `state/r5_daemon.lock` stops mixed daemons on one root: serial daemons and `schedule` take it shared, the coordinator exclusive.
- **Fermitools.** At most N workers share `fermitools.lock`. `product_science.py:408` is protected and not edited; it calls `pipeline_common.file_lock`, which still takes `LOCK_EX`. So do `products.py:122,261,282` and `supervisor.py:133`. For this lock name, every request first passes `fermitools.lock.gate` and holds it while waiting. A waiting exclusive user therefore gets the lock when the running sharers finish, and new sharers queue behind it. Without the gate, flock lets a stream of sharers starve the exclusive user.
- **FSSC.** A network acquisition holds one of K exclusive slot files beside the per-user submit-quota file. Cached receipts need no slot. If no slot frees within the item's polling budget, the item is deferred as `rate_limited` and keeps any pending query. A worker's fetch budget is one claim window, `min(interval, max_cycle_seconds)`, because a worker does not delay polling.
- **With the default `--workers 1`.** The serial loop and its numbers are unchanged. It also holds the shared daemon lock, runs one no-op wait for workers before `recover_running`, makes a no-op check in `run()`, and takes one FSSC slot (one of two) per network acquisition. Exclusive `fermitools.lock` users now create a `fermitools.lock.gate` file. New files: `state/r5_daemon.lock`, `state/r5_workers.lock` (parallel only), `logs/r5_parallel.jsonl` (parallel only), and `fssc_rate_slots/slot_*.lock` beside the quota file (`~/.rubinlat/` by default).

### Tests

`engine/tests code/tests`, the round-13 recipe (base Python with pytest, offline guard, scratch data roots), RUBINLAT_TEST_PYTHON unset as in rounds 10–13: **778 passed / 0 failed with RUBINLAT_FGL unset; 778 / 0 in each of three set runs** (752 existing + 26 new; 0 errors, 0 skipped). [Unset](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/final_unset/tests.log) · [Set 1](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/final_set1/tests.log) · [Set 2](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/final_set2/tests.log) · [Set 3](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/final_set3/tests.log).

**Environment caveat:** these four runs add 100 GiB to the free space reported by `shutil.disk_usage` ([guard_disk](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/guard_disk/sitecustomize.py)). The shared volume has 14–25 GB free, below the 50 GB R5 default, mostly because of earlier rounds' retained scratch, which was not touched. Tests that patch `disk_usage` or set `RUBINLAT_R5_MIN_FREE_GB` override the shim. Without it, the **untouched round-13 tree gives 676 / 76** and **this tree 702 / 76, with the same 76 tests** (all from `disk_low` at 25 GB free): [baseline raw](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/baseline_unset2/result.json), [final raw](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/final_unset_rawdisk/result.json). The untouched tree with the shim gives 752 / 0 ([baseline shim](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/baseline_unset_diskshim/result.json)).

The brief asks for RUBINLAT_TEST_PYTHON set to the threeML python. That interpreter has no pytest, so 8 of 31 autofix tests fail with "Verifier produced no test receipt" ([check](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/suites/testpython_threeml_autofix/tests.log)). This predates the round and is unrelated to it, and rounds 10–13 left the variable unset; the counts above do the same.

### Real-data identity (Fermitools, N=1 vs N=2)

The cached GRB 261010A archive from rounds 5 and 10 (`round5_replay/science/archive/GRB_FINAL_mock_extension`, copied with identical SHA256) was served by the offline `MockFSSC`. **4 events** at the round-5 T0, positions offset 0–1.1° inside the 15° cone (SHORT radius 12°), production `FollowupStages` (prepare, two likelihood fits, IMAGE). One `--once` cycle; due checkpoints t_k = 1000–5000 s. **20 checkpoints per run: 8 fitted, 12 no exposure.** Same frozen source for both runs (no source edit after the freeze). Both ran together under `nice -n 10` at load 27–240 from other jobs. [Driver](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/scripts/real_replay.py) · [comparison](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/identity_comparison.json) · [classification](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/identity_analysis.json).

**Result: same.** All 36 product records (SUMMARY bin/cum, IMAGE) have equal science digests, outcomes, finality, plans and numbers. All 108 ledger rows have the same states and outcomes. Every difference falls in one of these groups:
- **Run paths.** `numbers.models[].path` holds the per-attempt directory `r5_runs/<item>/<uuid>/`, and the record fingerprint includes it. Raw fingerprints therefore match in 12 of 36 records, the no-exposure ones. Recomputing each stored fingerprint reproduces it (36/36). With run paths normalised, all 36 match. `run_dir` differs in 24 records.
- **Header timestamps.** `psf_1gev.fits` in the IMAGE products, and the archive-double FT1/FT2 copies: data and headers are identical apart from DATE/CHECKSUM/DATASUM.
- **Timestamps and mock identifiers.** `generated_utc` (36), `updated_at` (20); mock query URLs (random per acquisition), acquisition directory names, and `ph_list.txt` (absolute acquisition paths).

### Timing at 12 workers: pending

The machine never stayed quiet. The contaminated outputs (`real/timing_n12`, `real/timing_n1`, `timing/`) are labelled `CONTAMINATED.json` and not reported as measurements. Indicative figures from the identity runs, not timing: a fitted SHORT checkpoint took 271–565 s wall (about 479 CPU-s) depending on contention; a no-exposure checkpoint took 3–6 s; peak RSS per worker was 2.2 GB (process) and 1.5 GB (Fermitools children). Twelve workers therefore need about 27–45 GB of the 64 GB. **Rerun command** (waits up to 6 h for the 1-minute load to fall below 4, then runs N=12 and N=1 on the same 12 events, sampling load every 30 s; the prefix must be new):

```
/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/scripts/timing_when_quiet.sh timing2
```

Results land in `parallel_p1/real/timing2_n12/receipt.json`, `parallel_p1/real/timing2_n1/receipt.json`, `parallel_p1/real/timing2_n12/data/logs/r5_parallel.jsonl` (per-item wall, CPU, peak RSS per worker) and `parallel_p1/timing2/`.

### Backlog estimate (1284 checkpoints past the data horizon)

From a copy of the live ledger (SHA256 `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`, equal to the live file): 1309 R5 items. 1284 are not done and their window ended more than 12 h ago, all `waiting_data` and PROVISIONAL, across 48 events (20–27 each). By recipe: 895 SHORT/SHORT, 379 SHORT/MEDIUM, 8 MEDIUM/LONG, 2 MEDIUM/MEDIUM.

The cost model (`phase3_costs.json`: SHORT 118 s, MEDIUM 328 s, LONG 345 s, IMAGE 1.5 s per window) gives **108 lane-hours at N=1**, assuming every window has exposure. No-exposure checkpoints take seconds, so this is an upper bound; the fitted fraction of the backlog is unknown. **At N=12 the ideal is 108/12 ≈ 9.0 h.** Because only one item per event runs at a time, the floor is the longest event chain, 3.0 h. Measured scaling is pending; under these contended conditions, fitted checkpoints ran up to 2.4× slower than the model. FSSC download time is excluded. **Download bound:** about one acquisition per event (later checkpoints reuse a covering receipt; windows long past mature at the first pass), so about 48 queries. The shared submit quota allows at most 60 submits/h, 30 s apart, so at least 0.8 h. At most 2 queries run at once, each with at most 120 s of polling per attempt before deferral. Query latency and transfer volume were not measured here (no network).

### Files changed

Changed: `engine/pipeline_common.py`, `pipeline_config.py`, `r5_state.py`, `r5_safety.py`, `r5_runner.py`, `r5_data.py`, `fssc_rate.py`, `r5_daemon.py`, `rubinlat_orcus.py` ([diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/source_changes.diff)). New: `engine/r5_parallel.py`, `engine/tests/parallel_stubs.py`, `engine/tests/test_r5_parallel.py` ([diff](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/source_added.diff)). `r5_parallel.py` joins the R5 import closure, and source changes alter `dep_set_sha`, so `refresh_code` will queue bounded P3 reruns as after any code round. `ops/org.rubinlat.daemon.plist` is unchanged (serial); `--workers 12` is a deployment decision.

### Open items

- The parallel heartbeat's last write comes before workers are told to exit, so it still shows them alive and idle. `worker_stopped` in `logs/r5_parallel.jsonl` records each exit.
- A checkpoint that deterministically kills its worker is requeued every cycle and never parked. That costs one slot per cycle; serial mode would instead crash-loop the whole daemon.

### Preservation

The nine protected science files, the live state directory (the ledger SHA256 `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8` is unchanged at the start, at the source freeze and at the end), project HEAD `d13b1107…` and the index are unchanged; nothing is staged. This report keeps its first line and earlier body byte for byte: a second line is inserted and this section appended. Earlier evidence was not modified. The round-13 snapshot was extracted into `parallel_p1/round13_snapshot` for the negative control, and the two new test files were copied into it. Scratch `rm -r` of an earlier label was refused by the permission system; that label was left in place and is unused. No other project's processes were touched. The interrupted N=1 timing run (PID 79973 and its `gtexpmap` children, all started by this round) was stopped with SIGTERM by explicit PID. [Receipts](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/parallel_p1/baseline/).


## Parallel round P2 (2026-11-04)

Codex built this round. Independent verification belongs to a separate session.
Evidence: `RubinLAT_data/test_tmp_phase3/parallel_p2/`; source diff: `source_changes.diff`.

### Findings and evidence

The P1 verifier's `VERIFY_P1.md`, `findings.json` and scripts were read before editing. The relevant evidence was quoted before each fix:

- **V-P1-01:** “parallel N=4 (runs/kt4_n4) ran items 30,31,32,33 before retrying 29”; “3000_carry.json carried_from 2000 -> null” and “two extra POSITION/SPECTRUM records at 4000”. The coordinator now blocks the released item's entire event until the next cycle. This applies to worker death, an unfinished worker result, abort and abnormal shutdown. The block is cleared once at the beginning of the next cycle, before collecting worker exits. Other events continue. A deterministic crash gets at most one attempt in a cycle.
- **V-P1-02:** “Item 29 went running -> queued while its orphan worker (pid 28575) was still alive.” Serial startup now returns without recovery or cleanup if the worker wait is interrupted.
- **V-P1-03:** the refused daemon wrote “configuration_error=true and no workers list, overwriting the ACTIVE daemon's heartbeat.” A daemon-lock refusal now appends its own PID, worker count, error, timestamp and exit code to `logs/daemon_refusals.jsonl`; it does not write the shared heartbeat.
- **V-P1-info-lock (verifier V-P1-06):** “R5Runner's lock path is REPO-relative” while product callers lock “<data root>/state/fermitools.lock”. The runner now defaults to its state's data root; its gate follows the same path. Query slots default to `<data root>/state/fssc_rate_slots/`; acquisition passes its own root explicitly, even if `RUBINLAT_DATA` differs. Explicit lock/slot path overrides remain supported. Query concurrency is now per data root; the separate per-user submit quota in `reserve()` is unchanged.
- **Optional V-P1-info-refusal (verifier V-P1-05):** the second daemon “waited 51 s for supervisor.lock before being refused”. Both daemon and schedule now acquire and retain the daemon lock before initialization takes `supervisor.lock`. This is an acquisition, not a check followed by release, so there is no check/use gap. Preflight configuration checks remain first; the handle closes in `finally`, including initialization failures. The test holds `supervisor.lock` and proves refusal never calls initialization; no timing benchmark was run.

### Status

| id | status | test / evidence | file:line |
|---|---|---|---|
| V-P1-01 | fixed | `test_V_P1_01_worker_crash_blocks_event_once_per_cycle`; `test_V_P1_01_unfinished_worker_result_blocks_successors`; targeted scenario below | `engine/r5_parallel.py:232`, `:342`, `:458`; tests `:425`, `:458` |
| V-P1-02 | fixed | `test_V_P1_02_serial_stop_waits_without_recovering_live_worker` | `engine/r5_daemon.py:318`; test `:479` |
| V-P1-03 | fixed | `test_V_P1_03_refusal_preserves_active_heartbeat` (serial→parallel, parallel→serial, parallel→parallel) | `engine/r5_daemon.py:301`; test `:507` |
| V-P1-04 | corrected below; P1 text preserved | verifier's identity evidence; no new real-data replay | `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md:1896` |
| V-P1-info-lock | fixed | `test_V_P1_info_lock_runner_gate_follow_state_root` (serial/shared); `test_V_P1_info_lock_query_slots_follow_selected_root`; `test_V_P1_info_lock_acquisition_uses_own_root` | `engine/r5_runner.py:69`; `engine/fssc_rate.py:37`; `engine/r5_data.py:491`; tests `:536`, `:553`, `:566` |
| V-P1-info-refusal (optional) | fixed | `test_V_P1_info_refusal_checks_lock_before_initialize` (daemon/schedule) | `engine/r5_daemon.py:246`, `:299`, `:307`; test `:522` |

**V-P1-04 correction:** the verifier reports **“28/36”** equal fingerprints after run-path normalization alone and **“36/36”** after also normalizing the timestamp/checksum-only headers (`DATE`, `CHECKSUM`, `DATASUM`) of `psf_1gev.fits`. Reproducing stored fingerprints also requires re-absolutizing stored paths against the original data roots. The original P1 sentence is preserved. Source: P1 `findings.json`, V-P1-04, and `VERIFY_P1.md`, “Real-data identity”.

### Tests

**790 passed / 0 failed / 0 errors / 0 skipped** in `engine/tests code/tests`, with `RUBINLAT_FGL` unset and in **each of three set runs** (778 existing + 12 new cases). Final logs/JUnit: `suites/final_unset_pass/`, `suites/final_set1/`, `suites/final_set2/`, `suites/final_set3/`.

**Negative control: all 12 new cases fail on P1, and all 12 pass here.** The P1 source snapshot is unchanged except for the copied final test file; failures are behavioral/path assertions, not missing imports (`suites/negative_final_form/`, `suites/targeted_final/`).

The existing P1 worker-kill test initially read the heartbeat before the coordinator's throttled update: its busy list was empty. The first full run was **789 passed / 1 failed** (`suites/final_unset/tests.log`). The test now waits for the same busy-PID assertion and always releases/joins the blocked run in `finally`; production heartbeat cadence is unchanged. The final four full runs use that synchronized test. Development/failed runs remain as evidence.

Same free-disk adjustment as P1: the copied `guard_disk/sitecustomize.py` adds **100 GiB** to `shutil.disk_usage().free` (and total), without allocating space. Tests that patch disk usage or set the minimum still override it. Base Python runs pytest with `RUBINLAT_TEST_PYTHON` unset, matching P1's passing recipe; the threeML interpreter is used only by the verifier stub harness. `RUBINLAT_FGL` is unset once and set to the existing catalog three times. The engine tests supply their own offline catalog fixture. No Fermitools replay, network access or timing benchmark was performed. Suites run sequentially; the six-claimer test uses eight Python processes including pytest and its spawn tracker, with no extra Python suite-driver process.

The copied verifier write guard needed one P2-only compatibility correction: `os.fsdecode(args[0])` instead of `str(args[0])` for SQLite audit paths, which Python 3.9 supplies as bytes here. The original guard falsely rejected an in-scratch ledger path. Confinement and network checks remain enabled; the failed launch is retained in `verifier/driver_b4_n1.log` and `guard_blocked.log`. The scenario scripts themselves are unchanged.

### Verifier targeted scenario

The verifier scripts were copied byte-for-byte into `verifier/scripts/`; their equality is recorded in `verifier/comparison_full.json`. Four events, seed 2, target `gcn:v01|2000|bin`, 20 s stub delay, N=1/N=4; repeated `--once` until quiet. All measurement/product stages are stubs.

**Unchanged N=4 attempt: incomplete as a kill test.** `verifier/runs/kt4_n4_unchanged/result.json` records zero target kills. The killer thread raises `PermissionError: [Errno 1] Operation not permitted: ps` while checking the worker's parent PID (`verifier/driver_kt4_n4_unchanged.log`). This session's sandbox denies even `ps` for a child it started. A normal completion with no kill is not counted as crash validation. This is the reason for the P2 **PARTIAL** header.

**Supplemental target replay: PASS.** `scripts/supplemental_target.py` uses the same verifier scenario and stages but obtains the explicit worker PID from this run's own coordinator `worker_started` records instead of invoking `ps`. This is separately labeled `kt4_n4_ownpid`; it is not presented as an unchanged harness run. The serial target kill uses the unchanged verifier helper (`kt4_n1`, whose target PID is its own subprocess PID). Item 29 is retried before items 30–33. There are no overtakes, no duplicate completed items, no rows left running and no monitor violations.

The full stored-field comparison (`scripts/compare_target.py`, `verifier/comparison_full.json`) gives equality for **108 item rows, 4 event rows, 76 revision records and all 177 product/pointer/carry JSON files** between the parallel kill and the serial kill. It normalizes only attempts, metadata timestamps and generated data-root/run-directory names; science values, code, plans, result fields, fingerprints and the complete record set remain compared. The serial kill also equals the no-crash serial baseline with the same normalization. Carry provenance at 3000 remains 2000, and there are no extra POSITION/SPECTRUM records at 4000.

To repeat the unchanged N=4 kill in a session that permits `ps` (new output label; still offline and scratch-only):

```sh
/Users/salim/anaconda3/bin/python -B RubinLAT_data/test_tmp_phase3/parallel_p2/scripts/verifier_check.py kill_target kt4_n4_external 4 4 2 gcn:v01 2000 bin 20 b4_n1_ready
```

### Preservation and delivery

The live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. All live-state file hashes, the nine protected science-file hashes, HEAD and index match the starting receipt (`baseline/start.json`, `baseline/end.json`). No staging or commits were made in this worktree; existing tests use their disposable toy repositories. Earlier evidence is unchanged. Removing the new third line and appended P2 section reproduces `baseline/REPORT_before.md` byte-for-byte.

Snapshot: `W/phase3_parallel_p2_worktree.tar.gz`, containing code/configuration/tests/audits and this report, excluding `.git`, caches and `RubinLAT_data`, as for P1. The parent project's audit folder is outside this session's writable workspace. The archive SHA256 and content check are in `snapshot_receipt.json`. Scratch remains below 5 GB; `preservation.json` records its size. No other project's processes were touched.


## Round P3 (TS maps)

2026-11-04, resumed under the orchestrator's baseline decision. **PARTIAL: implementation and offline checks complete; priority-constrained real checks pending.** Codex built this round. Independent verification remains assigned to a separate Codex session.

Evidence root: `RubinLAT_data/test_tmp_phase3/tsmaps_p3/`. The separate P2 verifier states, “No major or blocker finding was found in the tested P2 behavior.” Its minor V-P2-01 is fixed below. The original stopped attempt is preserved as a dated subsection at the end of this section.

### T1–T6 status

| id | status | test / evidence | file:line |
|---|---|---|---|
| T1 | done | `test_T1_flux_boundary_and_QC_fail` (TS=4 and 5.66; TS=12/QC FAIL and TS=3.999 controls); `test_T1_corrected_QC_withdraws_only_bin_map` | `engine/r5_render.py:12`; `engine/r5_policy.py:183`; `engine/r5_runner.py:329` |
| T2 | done | `test_T2_quiet_decade_and_stop`; `test_T2_optical_merged_mark_has_map_without_flux_measurement`; `test_T2_no_exposure_mark_records_unavailable_map` | `engine/r5_policy.py:183`; `engine/r5_runner.py:312`; `engine/r5_runner.py:363` |
| T3 | done | `test_T3_triggered_SPECTRUM_schedule_unchanged`; P2/P3 AST equality of `deep_due` and `compute_trigger` | `engine/r5_policy.py:179`; `engine/r5_runner.py:316` |
| T4 | done | `test_T4_record_page_index_and_lightcurve_link`: record/window, revision page, index, CSV/history paths, clickable SVG point, relocated-link checks | `engine/r5_products.py:15`; `engine/r5_render.py:92` |
| T5 | done against authorized P2 baseline | 1292/1292 plan fingerprints equal; `test_T5_measurements_plans_and_retries_unchanged`; `test_T5_FINAL_promotes_both_maps_without_measurement_reruns`; `migration_p2.json`, `migration_p3.json`, `backlog.json` | `engine/r5_policy.py:160`; `engine/r5_state.py:146`; unchanged measurement loop at `engine/r5_runner.py:227` |
| T6 | done | `test_T6_shared_lock_distinct_paths_and_retention`; `test_T6_eight_workers_preserve_per_event_order` (8 events × 2 checkpoints; 16 bin maps) | `engine/r5_runner.py:214`; `engine/r5_runner.py:335`; `engine/r5_safety.py:113` |

The policy imports `flux_point()` from the light-curve renderer. The renderer itself calls that same helper; no second TS threshold is maintained in the scheduler. POSITION requests are per role. Cumulative trigger-onset maps are retained, and cumulative decade/stop maps now apply without a trigger. SPECTRUM keeps the original first-trigger/then-decade/stop rule. A disappearing trigger retires its obsolete spectrum, but does not remove a still-required decade map or a qualifying bin map.

The bin product uses `bin_POSITION/` in the checkpoint attempt and `<t_k>_bin/POSITION/rN/` in the product store. Cumulative paths remain separate. POSITION records explicitly store `window.kind`, elapsed start/stop and MET start/stop, in addition to the existing role and interval. Every active map has a local revision page; the event index labels its window. Flux cells and plotted SVG points link to the corresponding bin page. Map requirements participate in product verification and cleanup; FINAL promotion and retries reuse measurements and map products when their identities match.

One active optical event, `ZTF26aaujcck`, has a 10000-s decade mark suppressed by its bracket merge into 90000 s. The first retained checkpoint now builds this additional cumulative map under the same event worker and Fermitools lock. It uses the ordinary P2 recipe reconstruction and does not unmerge the light curve or create a new flux measurement/SPECTRUM. With no retained exposure (including Sun-excluded windows), the POSITION record explicitly states that the map is unavailable; no likelihood or fictitious TS image is produced.

### Authorized P2 migration and P3 identity

The resume addendum authorizes the pre-measurement migration: “None of the 1292 items has been measured, so no measurement is invalidated.” A fresh copy of the live state was made under the evidence root. Unmodified P2 `R5State.replan()` reconstructed the baseline in `live_copy_p2/`; that migrated state was copied to `live_copy_p3/` and replanned by P3. Every compared plan, including its fingerprint, measurement windows, recipes and settings, is identical to P2's reconstruction. Every other waiting-row field is unchanged. A normal `refresh_code()` pass with a changed dependency identity queued zero reruns. The live root has no `r5_products`, `r5_runs` or `r5_data` tree; its complete R5 metadata is in the copied state directory (`live_metadata_copy_scope.json`). Unrelated legacy archives were not duplicated. No live SQLite connection or live scheduler was used.

| Bin / cumulative recipe | Waiting rows | Authorized P2 plan migration | P3 plan changes | P3 measurement reruns | P3 invalidations | New mandatory cumulative POSITION requests | Flux-bin map upper bound |
|---|---:|---:|---:|---:|---:|---:|---:|
| SHORT / SHORT | 895 | 895 | 0 | 0 | 0 | 95 | 895 |
| SHORT / MEDIUM | 384 | 384 | 0 | 0 | 0 | 48 | 384 |
| MEDIUM / MEDIUM | 2 | 2 | 0 | 0 | 0 | 0 | 2 |
| MEDIUM / LONG | 9 | 9 | 0 | 0 | 0 | 2 | 9 |
| LONG / LONG | 2 | 2 | 0 | 0 | 0 | 0 | 2 |
| **Total waiting** | **1292** | **1292** | **0** | **0** | **0** | **145** | **1292** |

The additional bracket-merged SHORT decade map is outside these waiting rows, bringing cumulative requests to **146**. Bin requests are conditional on future QC-passing flux results: none is asserted to be an already observed flux point. The 1292 waiting rows contain no measurement records; there are no existing TS/flux/UL values to numerically refit or invalidate. The checkpoint measurement loop is byte-identical to P2, and `recipe`, `checkpoint_plan`, `deep_due` and `compute_trigger` are AST-identical (`source_review.json`). The new map schedule does **not** enter a plan fingerprint.

The source dependency digest changes normally with the edited runner/policy/product modules. No source exclusion, digest override, or compatibility bypass was added to production. The existing bounded code-refresh behavior for previously measured roots remains in force; the zero-rerun claim here is specifically for the 1292 unmeasured live waiting items and for same-identity retries/promotions in the regression tests.

### V-P2-01

Verifier evidence: “P2 returned 78 but replaced the sentinel heartbeat with configuration_error=true; the active owner remained alive and daemon_refusals.jsonl was absent.” The preflight exception path now records the refusal, including PID, worker request, error and exit code, in `logs/daemon_refusals.jsonl`. It can publish a configuration heartbeat only while holding an exclusive, nonblocking daemon lock. Both existing serial/shared and parallel/exclusive owners therefore retain their heartbeat bytes. The standalone-invalid-configuration heartbeat behavior remains supported.

Tests: `test_V_P2_01_invalid_preflight_preserves_active_heartbeat[False/True]`, `engine/tests/test_r5_tsmaps_p3.py:171`; implementation `engine/r5_daemon.py:295`.

### Tests and execution constraints

**804 passed / 0 failed / 0 errors / 0 skipped** in each of the four full runs: unset once, set three times (790 existing cases + 14 new cases). Logs and JUnit are in `suites/final_unset/`, `suites/final_set1/`, `suites/final_set2/`, and `suites/final_set3/`.

**Negative control: 14/14 new tests fail on the original P2 snapshot; 14/14 pass on P3.** Failures are behavioral assertions, without import/collection errors. All 495 originally archived P2 files remain byte-identical; only the new test module was added for this control. See `suites/negative_p2/`, `suites/focused_final/` and `source_review.json`.

The final suite uses the P1/P2 free-disk adjustment (+100 GiB to reported total/free, allocating no disk). It uses base Python, with `RUBINLAT_TEST_PYTHON` unset, `RUBINLAT_FGL` unset once and set to the existing catalog three times. Tests still provide their own offline catalog. External networking is blocked; the suite’s local loopback TLS fixtures are permitted, as in P2. All suite writes are confined to this round's evidence root. Toy-repository git operations are allowed there. Incidental production `code_stamp(config.REPO)` calls receive explicitly labeled static git metadata from the harness, **without executing git on W or its index**; actual source/environment hashes are still computed, and git/change tests use real disposable repositories. The intercepted requests are recorded in `offline_git_metadata.jsonl`.

The first development suite was 783 passed / 17 failed: 15 failures followed the strict W git prohibition and 2 retained superseded map expectations. The final harness supplies the static metadata described above. Two old map assertions were updated for the new PI rule while preserving SPECTRUM checks; the existing MockStages fixture gained preparation support for merged maps. No previous test was removed. The focused development retry failure was a fixture attempt to run a FINAL phase with only provisional evidence; the final retry test explicitly requests the same provisional acquisition, and a separate test verifies genuine FINAL promotion.

The N=8 test uses eight spawned workers, the pytest coordinator and its resource tracker (10 Python processes). It runs without any simultaneous replay or suite. No sub-agent verification was performed by the builder.

### Real-data check

**Accepted real fits: 0; accepted TS maps: 0.** `/usr/bin/nice -n 10` was attempted, but the sandbox reported `nice: setpriority: Operation not permitted`. The launcher continued at inherited nice **5**, detected in the run receipt. The replay was stopped with the execution tool’s Ctrl-C (exit 130) while preparing the first window. No measurement or map completed. A direct SIGTERM to this run’s recorded PID was also rejected by the sandbox; no unrelated PID was targeted.

The incomplete attempt and its commands are retained in `real/`, `real_replay.log` and `real_blocker.json`. It is not presented as a compliant real-data check. The launcher now checks the actual priority before importing science or creating a run. `scripts/real_replay.py` is ready to replay the cached GRB 261010A first bin and its quiet 10000-s cumulative window in a session that permits nice 10. The archive was copied from `parallel_p1/real/archive/`; it was never edited. No new TS at the GRB position, map peak or map runtime is claimed.

### Backlog count and cost

| Recipe | Decade maps | Additional stop-only maps | Total cumulative requests | Flux-bin upper bound |
|---|---:|---:|---:|---:|
| SHORT | 96 | 0 | 96 | 1279 |
| MEDIUM | 48 | 0 | 48 | 11 |
| LONG | 1 | 1 | 2 | 2 |
| **Total** | **145** | **1** | **146** | **1292** |

`backlog.json` lists each cumulative request and its exact window and parent checkpoint. The SHORT count includes the bracket-merged mark. The bin bound assumes every waiting bin ultimately passes the flux-point predicate. Counts precede exposure/data/QC decisions; unavailable windows produce a disposition record rather than a map. Some future triggered-event cumulative maps would already have been requested by P2, so treating all 146 cumulative maps as incremental is conservative.

The requested estimate from **new P3 measured costs remains pending**. For planning only, using the spec’s earlier SHORT-map calibration (94 s) and the recorded binned POSITION times in `audits/orcus_pipeline_2026-10-23/phase2_costs.json` (SN 2017egm: 5728.538 s; AT 2026nlu: 7802.584 s), the map-only scenario is:

- Mandatory cumulative requests: **82.1–110.9 Fermitools hours**.
- All flux-bin candidates passing: **54.1–61.6 additional hours**.
- Combined candidate workload: **136.2–172.4 hours**, or **5.67–7.19 single-lane days**.

This transfers two historical long-window map timings to both MEDIUM and LONG; it is a planning range, not a measured recipe-specific P3 benchmark or a strict runtime bound. It excludes preparation/repreparation, transfers, FINAL revisions, and spectra. Real bin counts may be far lower; triggered-event overlap also reduces the increment. Parallel speedup is not assumed. See `cost_estimate.json`.

| Recipe | Cumulative map hours | Flux-bin candidate hours |
|---|---:|---:|
| SHORT | 2.5–2.5 | 33.4–33.4 |
| MEDIUM | 76.4–104.0 | 17.5–23.8 |
| LONG | 3.2–4.3 | 3.2–4.3 |


### Preservation and handoff

Live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Every top-level live-state file, all nine protected science files, and the worktree's HEAD/index files match the starting hashes. No external network access or git operation on W was performed. All edits and scratch writes remain in W, and the accepted scratch footprint is 1.261 GiB (below 5 GB). Only this session's replay was interrupted.

The report's first three lines and all prior-round body text are unchanged. The stopped first attempt is retained below, with its now-resolved baseline question explicitly historical. Snapshot: `W/phase3_tsmaps_p3_worktree.tar.gz`; receipt: `W/phase3_tsmaps_p3_worktree.receipt.json`. The snapshot contains source/configuration/tests/audits, excluding `.git`, runtime scratch, and caches, as in P2. The receipt includes the 1292 authorized migrations, all 1292 P2/P3 comparisons, the map-request inventory, suite counts, protected/live hashes and archive manifest. The orchestrator moves both files to the audit folder.


### Stopped first attempt — 2026-11-04 (preserved)

The following is the first session’s historical handoff. Its baseline stop was resolved by the resume addendum; its text and evidence are retained. The original archive and receipt are now in the parent audit folder as `phase3_tsmaps_p3_partial_worktree.tar.gz` and `phase3_tsmaps_p3_partial_receipt.json`; the historical W filenames below refer to that first attempt.

2026-11-04. **PARTIAL: stopped at the T5 plan-digest gate before implementation.** Codex was the assigned builder for this round; no P3 production code was built. Independent verification remains assigned to a separate session.

The P3 brief says: **“If a plan digest must change, explain why and stop before applying it.”** The unchanged P2 source would change all **1292 waiting checkpoint plans** before measuring them. No such change was applied. The separate P2 verifier reports “No major or blocker finding was found in the tested P2 behavior”; its minor V-P2-01 remains open because this build stopped at the subsequent T5 gate.

#### Preflight evidence and reason for stopping

All **495 archived files** in the supplied P2 snapshot matched W byte-for-byte before this report edit. P2 archive SHA256: `151e34e96ec54055c8ca4bf80c65ebae37b6762efdb9930f80fe30300640b9cc`. This proves the detected drift predates P3. The receipt is `W/phase3_tsmaps_p3_worktree.receipt.json`; it records every affected item, both plan fingerprints, and all changed fields.

The ledger was streamed into memory, not opened by SQLite at its live path. Its WAL was empty. A private byte-array copy had only SQLite header bytes 18–19 changed from WAL to rollback mode so `sqlite3.deserialize()` could query it without a filesystem WAL; `PRAGMA integrity_check` returned `ok`. The initial attempt to query an unadjusted in-memory WAL copy failed with “unable to open database file” and wrote nothing. The subsequent comparison called the existing pure `checkpoint_plan()` function using each stored anchor, prior bin edge, anchor revision, and the live policy file (`{}`). This is a **read-only preflight on a memory copy**, not the requested full fresh-root migration/identity run; that run was not reached.

Verifying source: `engine/r5_runner.py:139` executes `item=self.ledger.replan(item,policies=effective)` before fetching. `engine/r5_state.py:151` reconstructs the plan; if it differs, line 158 updates the stored plan. `engine/r5_policy.py:175` computes `plan['fingerprint'] = digest(plan)`. The following existing recipe additions change that digest:

- All recipes: `moon_flag_deg=15`, `qc_bound_sigma=1`, `qc_bound_tol_rel=0.001`, and `neighbour_check` are absent from the waiting plans but present in P2 (`engine/r5_policy.py:107`). For SHORT, `neighbour_check` is null; for MEDIUM/LONG it specifies the existing Poisson aperture check.
- LONG: `sun_cut_deg` changes from null to **25 degrees** when the effective policy is supplied (`engine/r5_policy.py:167`). This can change selected good times; it must not be treated as harmless metadata.

Example: item 1, `gcn:293`, 1000 s, has stored plan fingerprint `f8d83785cd73bfb121f263d9447867991a5be205574ffc5aaa34652341b80f7e`; unmodified P2 reconstructs `34a800ff2113d4aa94299b7e9f30275d1e550732bfc0b2934a81d74eac64a80f`.

| Bin / cumulative recipe | Waiting rows | P2 would change plan | Applied reruns | Applied invalidations | Applied plan changes | New POSITION products scheduled |
|---|---:|---:|---:|---:|---:|---:|
| SHORT / SHORT | 895 | 895 | 0 | 0 | 0 | 0 |
| SHORT / MEDIUM | 384 | 384 | 0 | 0 | 0 | 0 |
| MEDIUM / MEDIUM | 2 | 2 | 0 | 0 | 0 | 0 |
| MEDIUM / LONG | 9 | 9 | 0 | 0 | 0 | 0 |
| LONG / LONG | 2 | 2 | 0 | 0 | 0 | 0 |
| **Total** | **1292** | **1292** | **0** | **0** | **0** | **0** |

“Applied” is zero because the stop gate prevented execution; these zeros are **not** evidence that a completed P3 implementation satisfies measurement identity. None of the 1292 waiting ledger rows has `result.records` or `rerun_pending`. No scheduler, `replan()`, `refresh_code()`, daemon, or Fermitools stage was run. Existing measurements and the live ledger were not changed.

#### Status T1–T6

| id | status | test / evidence | file:line |
|---|---|---|---|
| T1 | not built | P2 first-bin record verified: TS_g2 5.658351623002034, QC PASS, no bin POSITION; new boundary/QC tests not run | `engine/r5_render.py:93`; `engine/r5_runner.py:298` |
| T2 | not built | P2 still gates POSITION with SPECTRUM; quiet-event test not run | `engine/r5_policy.py:179`; `engine/r5_runner.py:298` |
| T3 | not built | Existing SPECTRUM code unchanged; new regression test not run | `engine/r5_runner.py:298` |
| T4 | not built | Window records and links not changed; new test not run | `engine/r5_products.py:68`; `engine/r5_render.py:108` |
| T5 | **STOP: existing plan drift** | 1292/1292 in-memory comparisons differ; per-item evidence in snapshot receipt; no changes applied | `engine/r5_policy.py:107`; `engine/r5_policy.py:167`; `engine/r5_state.py:146`; `engine/r5_runner.py:139` |
| T6 | not built | Parallel ordering/locks unchanged; new collision/parallel tests not run | `engine/r5_runner.py:206`; `engine/r5_runner.py:319` |

V-P2-01 is unmodified: the preflight refusal at `engine/r5_daemon.py:294` still writes the heartbeat before acquiring the daemon lock. The P2 verifier's `findings.json` supplies its reproduction. No claim of a fix or new passing test is made.

#### Tests and real data

**No P3 tests were run:** 0/0 in the header means not run, including all three requested set runs. No T1–T6 test file or P2 negative control was created. The prior P2 test claims remain in their original section and are not presented as new P3 results.

**Real fits: 0.** The stored GRB 261010A replay record was read at `RubinLAT_data/test_tmp_phase3/round5_replay/science_relocated/r5_products/73405e619ed2692feb0b2d11/1000_bin/SUMMARY/current.json`. Its TS_g2 is 5.658351623002034, photon flux is 7.482494012179292e-7, and fit QC is PASS; the bin has no POSITION record. No new GRB map or quiet-event map was computed, so run time, map TS at the GRB position, and map peak are unmeasured.

#### Backlog count and cost status

Among the 1292 waiting ledger rows, there are **144 decade-mark candidates**: 95 SHORT, 48 MEDIUM, 1 LONG. There is one additional LONG stop-time candidate not already a decade mark. The per-bin upper bound is **1292 maps**: 1279 SHORT, 11 MEDIUM, 2 LONG, before any exposure, QC, or TS selection. These are arithmetic counts of existing waiting rows, not newly scheduled products or a complete policy migration across bracket-merged checkpoints. The receipt records these counts.

No extra Fermitools time estimate is claimed: the requested new measured costs were not obtained because of the stop gate. Prior rounds' times have not been relabeled as P3 measurements.

#### Preservation and handoff

Live ledger SHA256 remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. All live-state file hashes and all nine protected-file hashes equal the P2 baseline. No production code, test, acquisition, measurement, or existing evidence file was edited. No git, network, or Fermitools command was run, and no other project's process was touched. At most one child Python process ran at a time.

Only this report was changed: the fourth top line was inserted and this section appended. Removing those additions restores the prior report byte-for-byte. The partial snapshot is `W/phase3_tsmaps_p3_worktree.tar.gz`, with `W/phase3_tsmaps_p3_worktree.receipt.json`; it contains the usual source/configuration/tests/audits set, excluding `.git`, caches, and `RubinLAT_data`. The orchestrator can move these two files to the audit folder.

**Decision needed before resuming:** establish the intended baseline for the 1292 stored plans—preserve their original recipe settings, or explicitly authorize and separately audit the existing P2 recipe migration. The LONG Sun-cut change must be addressed explicitly. A later P3 implementation must also separate scheduling changes from the current execution digest without masking real measurement-code changes; this round did not alter that identity mechanism.

## Round P4 (XRT-style pages)

2026-11-04. **PARTIAL; rendering and tests complete; the live ledger changed during a concurrent daemon run; browser screenshots unavailable under the sandbox restriction.** Codex built this round. Independent verification remains assigned to a separate Codex session. This round changes presentation only; it does not run scientific measurements or change the scheduler, records, plans, or science identity.

The starting gate was `tsmaps_p3_verify/VERIFY_P3.md`: “One minor presentation defect remains.” No blocker or major finding was listed. The supplied XRT layout was used without fetching the reference website. Evidence root: `RubinLAT_data/test_tmp_phase3/xrtpages_p4/`.

### X1–X10 status

| ID | Status | Implementation and evidence |
|---|---|---|
| X1 | done | `product_render.py:511`: newest-T0 catalogue, year links and All, one row per stored event identity, requested product columns, and separate no-LAT/scope-held list with reasons. Missing products include their reason and build command. UTC MJD-only snapshots are converted for display using the same SI-second conversion as `fetch.py:49`; no record is edited. `test_X1_index_years_order_and_held_reason`. |
| X2 | done | `product_render.py:289`: stored event/Orcus identity, checkpoint, rN, Fermitools/pipeline metadata, and product UTC generation time. Legacy records without checkpoint metadata explicitly say not recorded. `test_X2_header_uses_record_revision_and_versions`. |
| X3 | done | Shared related-pages navigation on event, product and retained map revision pages. Orcus and GCN links are constructed from stored identity/URLs; no remote service is contacted. `test_X3_related_bar_stored_source_and_gcn`. |
| X4 | done | `product_render.py:330`: current bin windows and reasons for no LAT view, Sun exclusion, QC failure, waiting data, Moon proximity and neighbouring-source flare flags. Failed fits remain diagnostic downloads and are omitted from light-curve plots. `test_X4_quality_notices_windows_reasons`. |
| X5 | done | `product_render.py:349`: flux/95% UL and TS_g2 panels, CSV/JSON for each, per-bin windows/TS/flux-or-UL/livetime/flags, and links to applicable P3 bin maps. Missing historical bin maps are explicitly not built; none was computed for this round. `test_X5_lightcurve_panels_table_downloads_and_bin_link`. |
| X6 | done | Current cumulative and bin maps have their recorded windows, estimator/provenance and explicit non-localization notices where appropriate. Systematics documentation is linked. Historical map revision pages retain their own stored numbers. `test_X6_position_windows_estimator_and_systematics`. |
| X7 | done | `product_render.py:409`: deterministic tar.gz/zip bundles made only from retained files and presentation exports; individual files, manifest and both bundles have SHA256 checksums. Every bundle member was checked against both archive formats. `test_X7_bundles_and_individual_sha256`. |
| X8 | done | One `site/about.html` provides all eight requested anchors. The systematics paragraph identifies the LAT localization-systematics project and quotes no adopted numerical systematic error. `test_X8_all_docs_anchors_and_no_adopted_systematic_number`. |
| X9 | done | The shared catalogue is serialized under a presentation-only file lock so parallel event workers cannot overwrite newer catalogue entries. Pages follow stored checkpoint/product revisions; pure re-rendering keeps their rN. Current plot caching depends on current rows and renderer source. Revision and withdrawal regressions cover replacements. `test_X9_regeneration_follows_stored_revision`. |
| X10 | done | Only the two already-excluded presentation modules changed in production. The 39-file science execution set and the `flux_point` predicate are unchanged. Copied live tables/plans, retained replay records, science digests and numerical payloads are unchanged; zero measurement reruns and zero plan changes. `test_X10_render_changes_no_records_plans_or_identity`, `stored_render_receipt.json`, `page_validation.json`. |

### V-P3-01 and revision applicability

Verifier source: `VERIFY_P3.md` states that the prior event page “still embeds the byte-identical old SVG.” The renderer now replaces the plot when its current rows change, including an empty plot after the last point is withdrawn. It selects bin maps only when they match the current plan, flux eligibility and measurement science digest. A newer flux measurement awaiting a map cannot retain the previous map link. Historical map and measurement record bytes are preserved.

The verifier's unchanged `final_to_empty_plot` function was run from copied verifier scripts with its own stub stages and the P4 renderer. Result: **PASS**, `current_outcome=no_exposure`, `svg_unchanged=false`, `obsolete_flux_links=[]`; the event page embeds the new empty SVG. This is a builder-run reproduction, not a claim of independent P4 verification. Evidence: `verifier_scenario/result.json`, `verifier_scenario.log`. Two additional regression tests cover withdrawal and a replacement measurement whose map is pending. X9 also includes a controlled two-writer catalogue regression: it fails before the publication lock (`concurrent_before/`) and passes with the lock (`concurrent_after/`).

### Real stored outputs and preservation

Open [the generated index](../../RubinLAT_data/test_tmp_phase3/xrtpages_p4/site/index.html). It includes SN 2017egm, AT 2026nlu and AT 2026kyv, plus the stored `GRB261010A_C5` follow-up replay and `GRB261010A_P3` real-map check. The replay names are retained so their provenance remains distinguishable. The AT 2026nlu on-demand check does not create a duplicate Orcus catalogue row.

The live root's complete state and retained product tree were byte-copied at the start to `site/data/live/`. The GRB replay and the orchestrator's `tsmaps_p3/real_checks/nice10_orchestrator/data/` were copied to separate roots inside `site/data/`. Rendering operates only on those copies. The accepted receipt checks **644**, **149** and **21** stored/state files respectively, and compares all copied SQLite tables before/after. Original source files are read only. P4 invoked no replan, refresh-code invalidation, acquisition, likelihood or TS-map build. Missing bin maps in the older replay remain explicitly unavailable. A concurrent live-daemon run and the preservation stop it caused are documented under Handoff.

The final export has **61 HTML pages**. All **8424 local links** resolve, including documentation fragments; **6 event bundle pairs** pass tar/zip member SHA256 checks. External links were enumerated but never contacted. See `page_validation.json`.

### Screenshots and layout inspection

**Browser screenshots are unavailable in this sandbox.** A local Playwright installation and Chromium headless executable were found, but Chromium exits before opening a page: `bootstrap_check_in ... Permission denied (1100)`. The launch log is `screenshots.log`; `scripts/screenshots.cjs` is ready to capture the index, event page, all eight product types, documentation and both R5 map/light-curve examples in a session that permits browser launch. No screenshot is claimed as captured or visually inspected. The configured browser makes no external page requests.

The following are descriptions of the generated HTML structure, not browser screenshot observations:

| Page | XRT-style structure in the generated output |
|---|---|
| Index | Year/All navigation, compact event table in descending T0 order, explicit product availability, followed by the separate held/no-LAT list and reasons. |
| Event / Summary | Identity and stored revision/software metadata, related-products bar, quality notices, overview/current measurements, downloads and documentation links. |
| Light curve | Quality notices precede the flux/95% UL and TS_g2 plots; each plot has PNG/PDF/SVG and CSV/JSON links, followed by the bin table. |
| Position | Current maps are grouped by their cumulative/bin windows; non-localizations and the stored estimator are explicit, with the systematic-error note linked. |
| Spectrum | Stored spectrum plot, energy-bin table and method/limitations, then the common download and documentation sections. |
| Image | Stored counts image and recorded source/PSF metadata, followed by the common sections. |
| Flash | Stored status/reason is visible; missing or inapplicable flash products do not become fabricated detections. |
| Coincidences | Stored query status, matches or pending reason, with raw response products available in the downloads. |
| Data | Event-wide tar.gz/zip archives, manifest and individual files with SHA256 checksums. |

The actual **plot PNGs** were inspected directly: SN 2017egm's light curve has two retained QC-passing flux points and a 95% upper limit; the GRB replay has its early flux point and later upper limits; the P3 TS_g2 panel retains its first-bin measurement; the first-bin P3 map is explicitly labelled “No localization” and shows the target marker and free-index TS colour bar. Plot inspection does not substitute for browser layout verification.

### Tests and environment

**816 passed / 0 failed / 0 errors / 0 skipped** in each of the four full runs (804 existing + 12 new):

| Run | Catalogue at invocation | Passed | Time [s] |
|---|---|---:|---:|
| `isolated_unset` | unset | 816 | 1720.94 |
| `isolated_set1` | set | 816 | 842.49 |
| `isolated_set2` | set | 816 | 1901.08 |
| `isolated_set3` | set | 816 | 752.58 |

**Negative control: all 12 new tests fail on the unchanged P3 source snapshot, with no collection/import errors.** Final full suites pass every X1–X10 test and both V-P3-01 regressions. Logs and JUnit are under `suites/`; the final negative control is `release_negative/`. The final focused P4 contract run passed 12/12, including the concurrent catalogue-writer check.

The existing local-link tests were updated to parse URL paths and verify fragment IDs, while allowing explicit HTTP(S) links. They continue to require every local target to exist. No earlier test was removed. Early interrupted development runs and a corrected fixture-year assertion are retained but are not counted as final suites. The first complete development suite had 814 passes and two failures because JSON serialization escaped the degree and sigma symbols in cumulative neighbour-warning history. The renderer now preserves those characters; both original warning-text tests passed in the focused correction check before the final suites.

The four final full suites run from `p4_snapshot/`, whose 126 Python source/test files match the frozen W files byte-for-byte (`baseline/isolated_source_identity.json`). Its default data-root state is copied from the original frozen live copy. This isolates the existing live-state-metadata assertions from the separate live daemon without changing the tests or their assertions. The worktree run `release_unset` is retained as diagnostic evidence; it encountered concurrent live-directory changes and was also affected by attempted interrupts that a daemon test consumed as stop requests.

The four full suites use base Python with `RUBINLAT_TEST_PYTHON` unset; `RUBINLAT_FGL` is unset once and set to the existing catalogue three times. The same P1–P3 free-disk adjustment adds exactly 100 GiB to reported total/free space without allocating it. Test-specific disk mocks still override it. The copied scratch guard blocks external network and writes outside P4 evidence; local loopback TLS fixtures and the suite's disposable toy Git repositories retain their prior permissions. Incidental Git metadata calls on W/the extracted snapshots are intercepted and logged, without running Git there. Suites run sequentially; the largest worker test has eight workers, its pytest coordinator and resource tracker.

### Handoff

**The live ledger preservation condition is not met.** Its starting SHA256 was `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`; its final SHA256 is `bdc694814d9c51f8c962470b98ffb72d5925c2edd25a7a273aef20b366f13949`. The live parallel log records coordinator PID 88426 and workers 88475/88476 from 22:47:56 to 22:55:10 UTC, with a real `gcn:2` checkpoint and new bin/cumulative/IMAGE records. This activity is outside the P4 Python guard, which permits writes only below the P4 evidence root. No live daemon or real fit was invoked by the P4 commands. That first run had stopped when inspected. A later daemon run also changed live state during testing; its coordinator events and log are retained in `concurrent_live_activity/later_observation.json` and `r5_parallel_later.jsonl`. Neither live run was interrupted or rolled back by P4. See `concurrent_live_activity/observation.json` and its copied live log/heartbeat.

The demonstration initially copied a later live R5 product arrival on a repeated invocation. Its preservation assertion stopped that invocation. That imported copy and descriptor were moved to `concurrent_live_activity/` for evidence, and the demonstrator was pinned to the original root: the starting live root had no R5 products. The original copied ledger still has SHA256 `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Its tables/plans and the retained product records remain unchanged; the two transient SQLite sidecars have been closed/removed. The accepted export contains only the original products and requested stored replays. No new live measurements were used in the accepted P4 pages. All X1–X10 rendering checks pass, but the round is conservatively marked PARTIAL because the whole-session live-ledger invariant cannot be claimed.

The **nine protected science files** and worktree HEAD/index hashes match the start. Only two production renderers, two URL-resolution test assertions and the new P4 test module changed. P4 used no Git writes on W or external network. All P4 writes stay under W/P4 scratch; scratch file bytes at finalization are **2,882,741,998**, below the 5 GB cap. `RUBINLAT_DATA` was always a scratch/copy root during P4 tests and renders. The unchanged science-source digest is `ede747a778cc87ba1ecbb606782e148b57a2b805eda1464905fede9a228914d7`.

The first four top lines and earlier report body are preserved byte-for-byte; top line five and this section are added. Snapshot: `W/phase3_xrtpages_p4_worktree.tar.gz`; receipt: `W/phase3_xrtpages_p4_worktree.receipt.json`. The archive contains the worktree source/configuration/tests/audits and report, excluding `.git`, caches and runtime data, as in earlier rounds. The receipt pins the archive manifest, source freeze, test results, copied-data checks and protected/live hashes. Browser layout verification remains an explicit environment limitation for the separate verifier.


## Round P4b

2026-11-05 UTC. **BUILT; V-P4-01 fixed. Codex built this round; independent verification remains assigned to a separate session.** Evidence root: `RubinLAT_data/test_tmp_phase3/p4b/`.

### Evidence and revision semantics

Before editing, the builder read and quoted `xrtpages_p4_verify/VERIFY_P4.md`: “AT 2026nlu's event, light-curve, and data pages: header `r4`, footer `Revision: 5`.” Its `findings.json` and retained checkpoint probe show checkpoint 1000 r1 → checkpoint 1000 r2 → checkpoint 2000 with header r1/footer 2. This was a presentation defect; the verifier found no measurement or record changes.

`page_revisions.json` is the authoritative per-event presentation state. **Product pages use their header product record's rN.** When a product page displays several checkpoint records, its header record is selected deterministically by checkpoint, generation time, revision, product and role. Both header and footer use that same record's revision. Historical map pages retain their own immutable record revision.

**Event and data pages use a persistent event-site revision.** Follow-up light curves assembled from SUMMARY records use that counter too; a legacy LIGHTCURVE page uses its own LIGHTCURVE record's rN. The event-site counter advances when the selected product-record identities change, including a new checkpoint, a revision to an older product, an added product, or withdrawal. It starts at the maximum current record revision when first installed, avoiding a migration drop from P4's footer. The fingerprint uses stored record bytes and logical identities, so copying a data root and re-rendering unchanged records preserve the counter. Missing product records retain an unavailable revision. Renderer-source changes and wall-clock rendering times do not advance event revisions.

This distinction is necessary because each checkpoint/product has its own immutable record counter; their maximum or the latest checkpoint's rN cannot be a monotonic event counter. The event counter is stored presentation metadata, not a scientific record revision. No existing scientific record is changed to manufacture a counter.

The same revision map supplies page headers/footers, catalogue descriptors and visible per-event/per-product catalogue labels, and `bundle_manifest.json` embedded in both archives. The existing `downloads.json` file-list format remains compatible and checksums both revision metadata files. The catalogue's overall footer retains its separate catalogue-publication counter; event rows show the corresponding event-site counter. Per-event rendering is serialized under a presentation-only lock inside its output directory.

### Status and locations

| Requirement | Status / test | File:line |
|---|---|---|
| One record revision per product page | Done; `test_V_P4_01_product_header_footer_choose_same_record` | `engine/product_render.py:294`; `engine/r5_render.py:111` |
| Persistent event counter across checkpoints and other product changes | Done; `test_V_P4_01_new_checkpoint_advances_event_counter`, `test_V_P4_01_any_product_change_and_withdrawal_advance_site` | `engine/product_render.py:301`; `engine/product_render.py:521` |
| Header, footer, index and bundle agreement | Done; `test_V_P4_01_manifest_and_catalogue_match_every_page`; all 56 actual product/event/map pages agree | `engine/product_render.py:455`; `engine/product_render.py:545`; `engine/product_render.py:626` |
| Stored horizon displayed honestly | Done; four `test_V_P4_01_header_uses_stored_horizon` cases | `engine/product_render.py:323` |
| Re-render/order/relocation stability | Done; `test_V_P4_01_pure_render_relocation_and_record_order_keep_counter`; six event revision files and six ZIP bundles byte-identical after repeated actual render | `engine/tests/test_p4b_revision.py:111` |
| Regression negative control and full suites | Done; 9 assertion failures on P4, 9 passes after; four full suites pass | `engine/tests/test_p4b_revision.py:32` |

Horizon source was checked in `engine/products.py` (`params=dict(coverage=c,...)`) and `engine/product_science.py:coverage`, which returns `met_start`, `met_stop`, `ft1_horizon`, and `ft2_horizon`. Legacy headers now show recorded coverage MET and its T0 offset when available. With both FT1 and FT2 horizons, the common horizon is their minimum; otherwise a recorded coverage stop or individually labelled horizon is shown. A horizon does not invent a checkpoint: absent checkpoints still read “not recorded for this product.” If neither horizon nor checkpoint is recorded, the original honest wording is retained. R5 checkpoint wording remains intact.

### Tests

| Run | RUBINLAT_FGL | Passed | Failed / errors / skipped | Time [s] |
|---|---|---:|---|---:|
| `unset` | unset | 825 | 0 / 0 / 0 | 1075.15 |
| `set1` | set | 825 | 0 / 0 / 0 | 1058.36 |
| `set2` | set | 825 | 0 / 0 / 0 | 2232.88 |
| `set3` | set | 825 | 0 / 0 / 0 | 1340.34 |


Each full run has **825 passed, 0 failed, 0 errors, 0 skipped** (816 existing plus 9 V-P4-01 regressions). The frozen candidate's 127 Python files match W byte-for-byte. Logs, JUnit and exact environment/argument receipts are in `suites/<run>/`. All full runs use base Python, `RUBINLAT_TEST_PYTHON` unset, plugin autoload/cache disabled, and exactly **100 GiB** added to reported total/free disk space; existing test-specific mocks retain precedence. Runs were sequential. Progress logging stays inside pytest, without an extra monitor process; the largest test uses eight workers plus pytest and its resource tracker, within the ten-process limit. The unset run's logging thread caused an additional Python fork deprecation warning; subsequent runs use synchronous logging hooks. Test sources and assertions are identical across all runs.

Negative control: **9 failed assertions, 0 collection/import errors** on the frozen P4 archive with only the new regression module added. Archive SHA256: `dcd3bbd64dcb0f5f24b17972fda05eba97b0d233f641ceba2fe493c6f1e5056d`. Focused candidate check: **22 passed**, covering all new tests, all existing P4 tests, and original page/link idempotency. No existing test assertions were relaxed. The verifier's original stub-stage probe was rerun with only its repository/output paths adapted: header/footer **r1 → r2 → r3**, with a different SVG at every step (`revision_probe.json`). These are builder-run checks, not a claim of independent P4b verification.

### Stored-data render and numerical preservation

Open [the P4b site](../../RubinLAT_data/test_tmp_phase3/p4b/site/index.html). It includes the original three events, the retained AT2026nlu check, the GRB261010A_C5 replay, and the P3 real check. Inputs were copied from the verifier's already-frozen `fresh/data/`, including its pre-live SQLite backup. The current live root was neither copied, opened as a database, nor locked.

`identity.json` verifies **644 + 149 + 21 = 814** unchanged retained/state files, with identical complete SQLite dump hashes and table counts across all three roots. Scientific/scheduler canaries block execution, publication, reconciliation and schema installation during the stored render. **Measurement reruns: 0; plan changes: 0.** `revision_checks.json` compares all **15,447** scientific numeric occurrences, keyed by page/event/field/value, against the P4 verifier's traces; every occurrence is unchanged. New revision labels and newly exposed horizon metadata are presentation changes, not changes to measurements.

The copied verifier HTML/archive checker reports **61 HTML pages**, **8,536 resolved local links**, **448 fragment checks**, **6,913 displayed checksums**, **six matching tar.gz/zip pairs**, **743 archive members**, **66 complete numeric payload checks**, and **2,064 numeric table cells**, with no failures. Its semantic checker passes **429** bin/window/notice/map checks. A second stored render keeps all six event revision metadata files and all six ZIP bundles byte-identical. AT2026nlu's event/data pages now agree at r5; its LIGHTCURVE page agrees on its own record revision. See `p4b_html.json`, `p4b_semantics.json`, `p4b_numbers.json`, and `revision_checks.json`.

### Preservation and delivery

Only `engine/product_render.py`, `engine/r5_render.py`, and the new `engine/tests/test_p4b_revision.py` differ from the P4 Python source baseline. All **nine protected files**, all **39 science-execution files**, and the recorded worktree Git HEAD/index files retain their baseline hashes. The prior report's first five lines and body are preserved byte-for-byte; only top line six and this section are added. No network or real Fermitools was used. The existing suite's loopback fixtures and disposable scratch Git repositories retain the P4 test allowances; no Git write was made to W or the source snapshots.

All runtime evidence is under `p4b/`; retained scratch bytes before final delivery: **2,057,407,886**, below the inherited 5 GB cap. No invariant is claimed for the live ledger over wall-clock time, since an unrelated live run may be active; this round never opens or locks it. The unchanged frozen reference ledger is `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.

Snapshot: `W/phase3_p4b_worktree.tar.gz`; receipt: `W/phase3_p4b_worktree.receipt.json`. The archive contains source/configuration/tests/audits and this report, excluding Git metadata, caches and runtime data. The receipt pins member hashes, source/test/environment evidence, protected-file hashes and numerical-preservation results. No browser-layout or external-link-reachability claim is made; this round checks the revision correction and preserves P4's rendering scope.

