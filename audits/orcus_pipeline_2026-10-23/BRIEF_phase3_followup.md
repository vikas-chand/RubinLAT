# Brief, phase 3 (v2): R5 follow-up, the real-time Orcus daemon, and the precise GRB T0

This is v2. v1 (`BRIEF_phase3_followup_v1_prereview.md`) was reviewed before launch by a codex critic
(`codex_phase3_brief_review.md`) and by three Claude critics plus an independent ladder oracle
(`claude_phase3_brief_review.json`, `phase3_fixtures/r5_ladder_oracle_claude.json`). Claude checked every cited
line. Where those reviews say more than this brief, this brief wins. Where this brief is silent, follow the
reviews' fixes.

You work in the git worktree /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
(branch `orcus-pipeline`). The phase-1 and phase-2 work is uncommitted on top of d13b110, and that is expected.

**The live data root is `<worktree>/RubinLAT_data`.** It holds 309 ledger rows: 298 queued and 11 done. Never
point RUBINLAT_DATA at it in this phase.
- Every build, test and demonstration uses a fresh scratch root, e.g. `<worktree>/RubinLAT_data/test_tmp_phase3/<run>/`.
- The new `daemon` and `schedule` commands refuse to run against the live root unless `--live` is passed. Claude
  passes `--live` after review.
- At the end, show that the sha256 of the live `state/ledger.sqlite3` equals the baseline in
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_baseline.sha256`.

## Read first (absolute paths)
1. `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`:
   - **R5** and the block "PI rulings on R5 and phase 3 (2026-10-25, via ask-pi)" at the end;
   - §2.1 (status vocabulary, the zero-count UL);
   - §2.2 (SHORT vs LONG);
   - §3.1 (family windows);
   - §3.2 (a no_exposure window is not a trial);
   - §4.5 (priorities);
   - §4.6 (maturity);
   - §4.7 (rerun triggers);
   - §4.9 (supervisor);
   - P1 (t_ln, line 199);
   - §6.9 (autofix protect-by-default);
   - D9.
2. The reviews named above. Each finding has a fix; apply them unless this brief overrides one.
3. `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_fixtures/README.md` and its
   files: live Orcus captures, GET only.
4. `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/FINDINGS_phase2_live_2026-10-24.md`,
   finding 1.
5. In the worktree: `audits/orcus_pipeline_2026-10-23/REPORT_phase2.md`, `PLAN_phase2.md`, `phase2_costs.json`,
   `skills/BUG_CATALOGUE.md`.

## The PI's decisions (final; do not reopen)
- **R5 checkpoints from T0:**
  - every 1e3 s from 1e3 to 1e4 s;
  - every 1e4 s to 1e5 s;
  - every 1e5 s to 864000 s (10 d);
  - then 1e6, 2e6, … to 1e7 s, then 2e7, 3e7, …, each ≤ t_stop;
  - then t_stop itself if it is off the grid.

  That gives 27 checkpoints to 10 d. The oracle file holds worked examples, e.g. CCSN = 30 checkpoints and
  SLSN = 40. Your `ladder()` must reproduce the oracle's lists.
- **D52:** the cheap package runs automatically for every followed event; the full package only for flagged
  events.
- **D53:** keep both the cumulative [T0, T0+t_k] and the per-bin [t_{k−1}, t_k] results. The R3 class windows
  in D53's default are **not** built in this phase, because R3 is not injection-validated (R3 note line 17). List
  this under Objections.
- **D54:** t_stop = max(10 d, the end of the class's last §3 window). The table is in B1.
- **D55:** checkpoints shorter than an optical T0 bracket merge into the first checkpoint beyond it.
- **D56:** the TS map and SED run only at decade marks, at t_stop, or when flagged. The exact rule is in B3.
- **Approved fix to a protected file:** the GRB T0 comes from the instrument's trigger notice, not from the
  rounded Orcus `dateobs` (B5).
- **NOT approved:** the localization ranking by notice type, and the ±1 s dateobs list-match. Do not build them.
  Do not change how `gcn_target` picks the circle, the channel rule or the ≤ 1° cut.
- **Data come from the FSSC only.** The FSSC has been down since about 2026-10-24: its hostnames resolve to
  nasa.gov and HTTPS fails on a hostname mismatch. Nothing in this phase uses the network.

**Claude's DESIGN choices,** made without a PI ruling. Label each one DESIGN in the memo and list it in ASK_PI:
- the decade marks for D56;
- the ±1 s T0 cross-check and the 0.5 s fallback;
- the default "hold" policies in B6;
- the recipe-by-duration rule's NOT_VALIDATED stamps.

## Step A: the design memo, before any code
Write `audits/orcus_pipeline_2026-10-23/PLAN_phase3.md` (≤ 3 pages):
- the modules;
- the tables and state machine;
- how R5 rows are kept apart from legacy rows;
- the daemon loop and locks;
- the fetch/merge design;
- the evidence receipts for maturity;
- the test plan;
- **Objections**.

Then proceed with the safest reading. Do not wait for answers.

## B1. The ladder, the class table and the bracket (a new protected module, pure functions)
- **`ladder(t_stop_s)`:** as above, with integer seconds. Never round T0, which carries a fraction in MET.
- **D54 table.** It is keyed on what the engine can see. t_stop is measured from the R5 T0, and each row cites its
  spec line.
  - GCN streams GBM, Swift, SVOM → F1 GRB: 864000 (spec:229, :998).
  - EP-WXT → F2 FXT: 864000 (spec:230).
  - Orcus sources tagged afterglow or orphan → F3: 1e6 s from t_fd (spec:231), giving 28 checkpoints.
  - CCSN labels (`product_science.is_ccsn`) → F6: 2678400 (spec:234).
  - SLSN labels → F4: 31536000 (spec:232).
  - IIn labels → F5: 31536000 from T0 = t_fd. Record the t_peak − 30 d reading (spec:233) as an Objection.
  - TDE → 11232000, PENDING D50 (the block anchor is unspecified, R3 note:124).
  - LFBOT (808 d) and nova (peak + 35 d) need t_peak or labels the engine does not have. List them, but they are
    not schedulable.
  - Anything else, and no class at all, goes to the B6 policy.
- **T0 for Orcus sources** = the existing first detection, `AlertTarget.t0_mjd`. Do not build any R3
  clock-zero estimator.
- **Bracket.** Δ = T0 − t_ln. Here t_ln follows the spec P1 rule (spec:199): the latest null-mag row before t_fd
  in t_fd's filter, with limiting_mag ≥ mag(t_fd).
  - Write a new function for this. `photometry_summary`'s t_last_nondet takes any filter and any depth, so do not
    use it.
  - With no qualifying t_ln, the event is NO_BRACKET and falls under the B6 policy.
- **`merge_for_bracket`.** D55 applies only to targets whose T0 comes from photometry (`meta.kind == 'source'`,
  in either channel), never to GCN targets.
  - Every t_k < Δ merges into the first t_k ≥ Δ. That checkpoint's per-bin window is then [T0, T0+t_k].
  - Keep the merge map, so the event page can show it.
  - Tests cover: an exact equality, a bracket that spans several rungs, a bracket that reaches beyond t_stop, and
    NO_BRACKET.

## B2. R5 state, kept strictly apart from legacy rows
- **The anchor.** When an event is first scheduled, freeze one R5 anchor for it in an additive table:
  - T0 MET, t0_source and t0_precision_s;
  - ra and dec;
  - the class row and its spec line;
  - Δ, t_stop, the ladder and the merge map;
  - the input snapshot sha256.

  Every checkpoint computes its MET window from the anchor, never from its own payload.
- **Anchor revisions (§4.7).** On every poll, compare a fresh target with the anchor.
  - A T0 change, or a position shift > 0.05°, writes anchor revision a+1. Every checkpoint, done ones included,
    then re-runs as a new revision of its own logical job.
  - A class change recomputes t_stop. A longer t_stop appends checkpoints and reopens an ENDED event. A shorter one
    marks the surplus checkpoints `not_applicable` and never deletes them.
- **Separation.**
  - Legacy `run`, `ready()` and `claim()` must never touch an R5 row, and the R5 runner must never touch a legacy
    row. A separate table is the simplest way to get this.
  - Polling for R5 never enqueues legacy jobs. The legacy `poll` command keeps its current behaviour.
  - Tests on a mixed ledger prove the separation both ways.
- **Plans.**
  - `schedule` writes each checkpoint's complete plan: the anchor revision, the cumulative and per-bin MET
    edges, the recipe, the radius and a plan fingerprint.
  - R5 rows run through a new R5 stages class, never through `plan_window`, `ExistingStages.prep`, `run_search`
    or `append_result`. `ExistingStages.prep` hard-codes GRB's [−300, 1000] s (pipeline_stages.py:74).
  - Readiness is recomputed from evidence and is never frozen into the plan.
  - A checkpoint claimed before its data exist goes back to waiting with a new retry_at. It must not raise
    LatencyError, and it must not increment attempts.
- **Inserting checkpoints.** A new Ledger method inserts the checkpoints directly in the waiting state, with
  retry_at = T0 + t_k + `rubinlat_run.LATENCY_S`, in one transaction.
- **`schedule --dry-run` and `status`** open SQLite read-only (`mode=ro`) and never construct `Ledger`, whose
  `__init__` runs DDL. Only `schedule` itself applies additive schema, and it takes supervisor.lock without
  nesting.
- **ENDED** is an event-level status, not an item state. At t_stop no new checkpoint is created. Pending FINAL
  promotions and the t_stop products still run. The event becomes ENDED only when every checkpoint is FINAL,
  no_exposure, merged or not_applicable.
- **Priority (§4.5)**, implemented in the R5 claim (legacy claim is unchanged):
  1. P0: checkpoints of GCN events at PROVISIONAL;
  2. then optical checkpoints at PROVISIONAL;
  3. then FINAL work, as P3.

  Within each level: earliest due first, then a stable tie-breaker. `status` reports the R5 backlog in
  lane-hours, using `phase2_costs.json` and 119.76 s per SHORT window.

## B3. What each checkpoint delivers
- **Recipe by duration (spec §2.2), never by channel.**
  - A window ≤ 1e5 s uses the SHORT unbinned recipe: the GRB-r3 prep settings with the window's own bounds
    passed in.
  - A window > 1e5 s uses the LONG binned recipe: the SN-r3 settings.
  - profiles.py is unchanged. Use additive adapters.
  - Stamp `NOT_VALIDATED: <reason>` on every SHORT window longer than 1300 s (the only validated SHORT length;
    the recipe has no 4FGL field sources) and on every LONG window (spec:368, :753). Each record names its recipe.
- **Automatic at every checkpoint** of a followed event (D52 cheap):
  - the cumulative fit and the per-bin fit (Γ = 2: TS_g2, flux or UL95, exposure, livetime);
  - the counts IMAGE of the cumulative window.

  The R5 light curve is the sequence of stored per-bin results. It is **not** the phase-2 LIGHTCURVE product, and
  earlier bins are never refit unless their own inputs changed.
- **R5 does not call `build_event(automatic=True)`.** That path escalates on the maximum TS over all rows
  (products.py:197) and refits every light-curve bin. Select products explicitly. FLASH stays on the legacy rows
  (R2).
- **Flagged, as a compute trigger only:** at this checkpoint, TS_g2 ≥ 9 with fit QC PASS in the cumulative or
  the per-bin fit, or a coincidence.
  - It is not the §5 FLAG level, and no page calls it a FLAG.
  - The full package (POSITION TS map and SPECTRUM SED, on the cumulative window) runs at the checkpoint that
    flags the event. After that it runs at each later decade mark and at t_stop.
  - The decade marks (DESIGN) are 1e4, 1e5 and 864000 s, then 1e7 and 1e8 s where they are ≤ t_stop.
  - An unflagged event never gets a TS map or an SED.
  - An earlier flag must not trigger deep products at an ordinary later checkpoint. Test it.
- **Not in LAT view (§3.2).**
  - The in-view livetime of an interval is the sum of FT2 LIVETIME, prorated to the interval edges, over rows that
    pass the recipe's GTI: `DATA_QUAL>0 && LAT_CONFIG==1`, θ < 65° at the row midpoint, and for SHORT also source
    zenith ≤ 105° − 12°. Compute it in numpy from the same FT2 the fit will use.
  - **Zero livetime:** the bin is `no_exposure` and is displayed as "not in LAT view". It gets no fit and no UL,
    and it is not a trial. The cumulative row is carried forward from the previous checkpoint with no new
    revision.
  - **Missing FT2 rows** inside the interval give `ft2_gap`, or waiting beyond the horizon, never "not in LAT
    view".
  - **Livetime > 0 is always a measurement.** Use a new R5 prep wrapper with no event floor (the old n<5 and n<50
    floors stay for the legacy channels).
    - With 0 events: `ok_zero_counts` and UL95 = 2.9957/E_int (spec:136).
    - Otherwise the normal Γ = 2 fit.
    - A profile UL with NO_CROSSING is shown as "UL above grid".
    - Test bins with livetime > 0 and 0, 1 and 3 events, and a bin with θ < 65° whose zenith exceeds 93°
      throughout.
- **No significance claims.**
  - R5 results are measurements. Until a P19 null library exists on the R5 ladder, no checkpoint, and no maximum
    over the ladder, gets a σ, a p or the "LAT excess; watch" label.
  - Keep checkpoint rows out of `SUMMARY.numbers.rows`, so `product_policy.verdict` never sees them.
  - The history table says "not trial-calibrated; K = <windows with exposure so far>".
- **Records.**
  - Each R5 window is its own logical job: `<event>:<product>:r5:<t_k>:<cum|bin>`. Its revisions count only
    re-runs of that same window: PROVISIONAL, FINAL, an input change or an anchor change.
  - Records are immutable. Each carries its own interval, plan, input digests, maturity evidence, coverage
    status, QC and true generation time.
  - The event's current SUMMARY and IMAGE point to the cumulative checkpoint with the latest t_k. Promoting an
    earlier checkpoint never moves that pointer back. Test it.
  - The event page's history table has separate finality and outcome columns:
    - finality: WAITING_DATA, PROVISIONAL, FINAL or SUPERSEDED;
    - outcome: ok, ok_zero_counts, no_exposure, ft2_gap, merged or not_applicable;
    - plus TS_g2, flux/UL, livetime, recipe, NOT_VALIDATED, revision and generation time.
  - `resolve_event` keeps selecting the legacy row unless an R5 label is asked for. Test an event that has both
    kinds of row.

## B4. Data: horizons, increments and maturity
- **The R5 fetch adapter** is new. fetch.py stays unedited.
  - Every submit runs under `astroquery.cache_conf.set_temp('cache_active', False)`.
  - It checks the HTTP status before accepting any content, and never caches an error page as FITS. fetch.py:118
    does this today, so record it as a legacy bug in BUG_CATALOGUE; do not fix it in fetch.py.
  - These all become InfraError:
    - a non-2xx response;
    - a redirect off fermi.gsfc.nasa.gov;
    - astroquery's "did not contain a result url" ValueError;
    - requests, urllib, ssl, socket and http.client errors.
- **Infrastructure classification.** Add raw `ssl.SSLError` to the INFRA set in `failure_category` (a listed hook).
  Keep the existing 60 s → 6 h backoff (§4.9, RETRY_MAX_SECONDS); do not add a 1 h cap. Tests mock three
  failures: requests.SSLError (hostname mismatch), a 503, and a 200 nasa.gov HTML page. Each must end in
  failed_infra with no incident and no agent launch.
- **Increments.**
  - Each event holds immutable per-acquisition directories. An increment is queried from h − 60 s, where
    h = min(last delivered FT1 GTI STOP, last FT2 row STOP). It is never queried from the previous requested stop.
  - Every increment uses the same position, radius and energy range. The fetch radius is the largest selection
    radius among the event's recipes.
  - The merge:
    - drops duplicate photons on (RUN_ID, EVENT_ID);
    - writes FT2 rows unique on START, sorted and non-overlapping, and fails with a conflict if two copies of the
      same row differ;
    - takes the union of the GTIs;
    - checks that FT2 is contiguous across every seam.
  - Write versioned photon lists and FT2 unions. Never rewrite a file whose sha256 an earlier revision recorded.
  - Each checkpoint, and each FINAL refit, gets a fresh run directory. The prep code reuses existing outputs.
  - Tests: overlapping increments leave the livetime unchanged, and prior revisions are preserved.
- **Horizons.**
  - The FT1 horizon is the last GTI STOP of the FT1 as delivered. It is never a header TSTOP, which echoes the
    requested tmax.
  - The FT2 horizon is the last SC_DATA STOP.
  - PROVISIONAL needs min(FT1, FT2) ≥ the window end.
- **FINAL (§4.6, D9).** Both horizons ≥ W_end + 72 h, an FT2 re-fetch made after that instant, and an Orcus
  snapshot newer than it.
  - The FINAL re-fetch covers the whole window [T0, T0+t_k]. It is the one allowed re-download of covered data.
  - It records its own query URL and its submit MET. FINAL is refused if the query URL equals the PROVISIONAL one.
  - Pass these receipts into `product_store.maturity` through a new `evidence=` hook. Do not reuse `coverage()`,
    whose ft1_horizon is the clipped stop.
- **Refit or promote.** The comparison key is one digest over:
  - the FT1 rows in the window, sorted by (RUN_ID, EVENT_ID);
  - the GTI clipped to the window;
  - the FT2 rows overlapping the window, sorted by START, with START, STOP, LIVETIME, RA/DEC_SCZ, RA/DEC_SCX,
    RA/DEC_ZENITH, DATA_QUAL and LAT_CONFIG;
  - PROC_VER;
  - the anchor;
  - the code dep_set_sha.

  If every part is identical, promote without a refit (a status revision that references the fit). Otherwise
  refit and bump the revision. A digest change in an earlier increment revises every checkpoint whose window
  contains it.
- **R5 overrides D9's "≥ 1 d windows run only at FINAL"**, so R5 checkpoints run at PROVISIONAL whatever their
  length. The F-family windows keep D9.

## B5. The approved T0 fix (protected; PI-approved)
- Add a new pure `trigger_time(event)` and call it from `gcn_target`. Neither may raise for a bad event.
- **Choose by notice type**, whichever notice supplied the circle:
  - FERMI_GBM_FLT/GND/FIN_POS → VOEvent ISOTime;
  - SWIFT_BAT_GRB_POS* → ISOTime;
  - einstein_probe.wxt.alert → JSON `trigger_time`;
  - SVOM ECLAIRs/GRM → read the content and name the field in the memo;
  - AMON → the event time from the content or the IVORN.

  Never use a SWIFT_XRT_POSITION or UVOT time. Those are 81–187 s late in the fixture. Every other stream falls
  back to dateobs.
- **Precision.** t0_precision_s is half the last quoted digit, e.g. 0.005 s for a two-decimal ISOTime. The
  fallback gets 0.5 s, and under it FLASH says its T0 is imprecise.
- **The content** exists only on the single-event endpoint.
  - Use the IVORN-embedded time where the stream has one (Fermi, AMON).
  - Otherwise make one call per newly eligible event, outside the poll hot path. Store the resolved T0,
    t0_source and the response sha256, so it is fetched once.
  - A timeout leaves the event pending and is retried. Transport failure is not evidence that no trigger time
    exists.
- **Cross-check (DESIGN).** If |T0 − dateobs| > 1 s, return the target with `meta.t0_conflict` set. The poll
  then sets held_config with a config_message.
- **The poll keeps going.** A per-event exception is logged and the loop continues. An InfraError from the Orcus
  list calls becomes the heartbeat's last_error.
- **Legacy rows.** The 157 queued legacy `grb` rows keep their rounded T0. `schedule` takes each R5 T0 from
  `trigger_time()` and never copies a legacy payload. `schedule --dry-run` lists the old T0, the new T0 and
  t0_source per event.
- **Tests (fixtures):**
  - GRB 261024A through `trigger_time` gives MET 814551785.79 ± 0.01 (truth 814551785.78892, GCN 46019), with
    precision 0.005. `gcn_target` still returns None for it, because no circle is ≤ 1°.
  - Swift end to end gives the BAT ACK, 16:05:05.47 = MET 813945910.47 ± 0.01, not an XRT time.
  - WXT gives MET 814605602.40 ± 0.01.
  - The fallback path, and a conflict > 1 s held.

## B6. Which events R5 follows (the PI decides the open rows later)
Do not change `classify_channel` routing. For R5 scheduling only, use the D54 table plus an explicit policy
table:
- CHIME FRBs (105 queued), AMON/IceCube (spec D21), SNEWS and unknown streams: `hold: unmapped stream`.
- Orcus sources with no class, or a class outside the table: `hold: unmapped class`. 151 of the 152 live `sn`
  rows have no classification.
- NO_BRACKET optical events: `hold: no_bracket`.

Each hold is a config value whose default is "hold". The other settings it can take are "10 d floor" and "365 d
generic ladder (spec:227)", so a PI ruling is a config change, not code. `schedule --dry-run` shows, per hold
reason, the count and the cost in lane-hours under each setting. The FRB T0 key (`trigger_time` or
`trigger_time_inf_freq`) goes to ASK_PI.

## B7. The daemon (`daemon [--interval 600] [--once] [--max-per-cycle N] [--live]`)
- **Each cycle:**
  1. poll into the snapshot and anchor registry;
  2. reconcile the R5 schedules, new and existing (B2);
  3. run the R5 runner one item at a time, checking the stop flag between items.
- **Locks.**
  - `file_lock` is not reentrant: a second flock in the same process deadlocks.
  - The daemon does not take supervisor.lock around a call that takes it again. R5 stage code inside the runner
    passes `lock_held=True` and never re-takes fermitools.lock.
  - Only standalone paths take a lock directly. Add a test with a timeout showing that one cycle over one R5 item
    completes.
- **Signals.** The SIGINT/SIGTERM handler only sets a flag; it never raises or calls sys.exit, because
  Supervisor.stage would classify a SystemExit as CODE. A row left running by SIGKILL is requeued by
  `recover_running` at the next start. Test that a SIGTERM during a stage opens no incident.
- **restart_required.** When the runner returns it after an autofix merge, write the heartbeat and exit with a
  distinct nonzero code, so launchd restarts on the new code.
- **Heartbeat.** Write `state/daemon_heartbeat.json` with the UTC time, cycle number, counts, backlog and
  last_error.
- **Clocks.** Use the wall clock for retry_at, so a sleep or clock jump only advances work, and the monotonic
  clock for durations.
- **Plist.** Write `ops/org.rubinlat.daemon.plist` as a file only. Do not load it and do not write to ~/Library.
  It sets:
  - EnvironmentVariables: RUBINLAT_AUTOFIX_COMMAND to the JSON argv `["/usr/bin/true"]`, and RUBINLAT_DATA
    explicitly;
  - ProgramArguments starting with `/Users/salim/anaconda3/envs/threeML/bin/python`;
  - ExitTimeOut;
  - KeepAlive on a nonzero exit.

  The daemon refuses to start if RUBINLAT_AUTOFIX_COMMAND is unset. A test parses the plist.

## Step C: demonstrate (scratch root only, no network, one Fermitools process at a time)
- For Fermitools work, take the **live** lock `<worktree>/RubinLAT_data/state/fermitools.lock` through
  `file_lock`, at the top level only, even though the data root is scratch. A scratch-root lock would not exclude
  the other Fermitools user on this machine: the GRB 261024A analysis, which may start when the FSSC returns.
  Opening that one lock file is the only permitted access to the live root.
- **The replay.** Use cached photons only, read only:
  - `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r6_isoedisp/`;
  - and/or the cached GRB 090902B data in the worktree.

  Replay a synthetic event whose ladder crosses at least one decade mark and includes a no_exposure bin. Advance
  the data horizon in the harness. If the cache cannot support SHORT re-selection, say so and report PARTIAL; do
  not download.
- Record the per-checkpoint wall times in `audits/orcus_pipeline_2026-10-23/phase3_costs.json`.
- Run `daemon --once` on the scratch root, against mocked Orcus and mocked FSSC (including the outage), and show
  the heartbeat.
- Run `schedule --dry-run` read-only against a **copy** of the live ledger, and save the output. It shows
  Claude the counts, holds and backlog that `schedule --live` would create.

## Tests
- Run pytest on everything above, plus all 211 phase-2 tests, which must still pass.
- No test may call Fermitools or the network.
- Every new daemon or supervisor test passes a stub autofix (`agent_command=['/usr/bin/true']`) and uses the
  toy_repo fixture. No test builds `Supervisor(config.REPO, …)` with the default AutoFix.

## Rules
- No network. Do not touch `.env`. Never print secrets. Never `pkill`. Do not commit.
- **Science stays put,** except for the approved T0 change. Do not change:
  - profiles.py, the gate thresholds or the legacy channel windows;
  - the likelihood conventions;
  - regress_*.py;
  - the localization choice;
  - `classify_channel`.

  R5 is new and additive. List every hook added to an existing module.
- **Autofix stays protect-by-default (§6.9).** New R5 modules (the ladder, class and policy tables, clock
  extraction, maturity, fetch/merge, recipes) are protected. Do not add them to the plumbing allow-list
  (autofix.py:205).
  - Keep policy out of the allow-listed plumbing modules (ledger, supervisor, CLI, renderer). Put only thin
    hooks there.
  - The approved T0 edit gives no autofix permission for orcus.py.
  - Add rejection tests.
  - Keep the `RUBINLAT_AUTOFIX_COMMAND` behaviour unchanged.
- Never modify the 309 live rows or the live products and site.

## Report
Write `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` in the worktree. Its first line is
`VERDICT: BUILT|PARTIAL; tests N passed / M failed; replay <event> K checkpoints; live ledger sha unchanged: yes|no`.

Then give:
- the file list;
- the hooks into existing modules;
- the design decisions and how the objections were resolved;
- where the precise T0 lives for each stream;
- the measured costs;
- the `schedule --dry-run` summary (counts per class and hold, lane-hours under each hold setting);
- the exact live commands for Claude (`schedule --dry-run --live`, `schedule --live`, `daemon --once --live`);
- ASK_PI questions.
