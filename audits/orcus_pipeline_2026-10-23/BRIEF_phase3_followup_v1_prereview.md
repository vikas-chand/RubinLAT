# Brief, phase 3: R5 follow-up scheduler, the real-time Orcus poller, and the precise GRB T0

You work in the git worktree /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
(branch `orcus-pipeline`). The phase-1 and phase-2 work is uncommitted on top of d13b110, and that is expected.
Data root: RUBINLAT_DATA=<worktree>/RubinLAT_data. Claude took a baseline snapshot before you started:
`audits/orcus_pipeline_2026-10-23/phase3_baseline*` in the main RubinLAT tree.

## Read first (absolute paths; they are outside your worktree)
1. `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`:
   - the whole closing section "PI rulings after revision 2", above all **R5**;
   - the block "PI rulings on R5 and phase 3 (2026-10-25, via ask-pi)" at the very end;
   - §3 (the class windows that set t_stop, D54), §4.6 (data maturity), §4.7 (rerun triggers) and D9.
2. `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_timescales_R3_2026-10-24.md` (the per-class clock zero
   and bracket).
3. `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/FINDINGS_phase2_live_2026-10-24.md`,
   finding 1 (the rounded GCN T0).
4. `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/followup_R5/coverage.json` (the
   measured in-view livetime per window).
5. In your worktree: `audits/orcus_pipeline_2026-10-23/REPORT_phase2.md`, `PLAN_phase2.md`, `phase2_costs.json`
   and `skills/BUG_CATALOGUE.md`.
6. The live Orcus fixture Claude captured for this phase (GET only):
   `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_fixtures/` (read its README).

## The PI's decisions this phase implements (do not reopen them)
- **R5:** "like XRT the events should be followed up". The checkpoints are measured from T0:
  - every 1e3 s from 1e3 to 1e4 s;
  - every 1e4 s to 1e5 s;
  - every 1e5 s to 10 d, where the last checkpoint is 8.64e5 s (27 checkpoints in all);
  - beyond 10 d, every 1e6 s to 1e7 s and then every 1e7 s, until t_stop.
- **D52:** the cheap package runs automatically for every event; the full package only for flagged events.
- **D53:** keep both the cumulative [T0, T0+t_k] result and the per-bin [t_{k−1}, t_k] result.
- **D54:** t_stop = max(10 d, the end of the class's last §3 window). Take the per-class values from the spec and
  put them in one table in code. Each value cites its spec line.
- **D55:** for optical transients, checkpoints shorter than the T0 bracket merge into the first checkpoint
  beyond it.
- **D56:** the TS map and SED run only at decade marks (1e4 s, 1e5 s, 10 d, and so on), at t_stop, or when a
  checkpoint has TS_g2 ≥ 9.
- **Approved fix to a protected file:** take the GRB T0 from the instrument's trigger notice, not from the
  rounded Orcus `dateobs`.
- **NOT approved:** the localization ranking by notice type, and the ±1 s dateobs list-match. Do not build them,
  and do not change how `gcn_target` picks the localization circle.
- Data still come from the FSSC only. Today the FSSC is down: since about 2026-10-24 its hostnames point to
  nasa.gov, and HTTPS fails with a hostname mismatch. Nothing in this phase may need the network.

## Step A: the design memo, before any code
Write `audits/orcus_pipeline_2026-10-23/PLAN_phase3.md` (≤ 2 pages):
- the module layout;
- the checkpoint record schema;
- the state machine;
- how follow-up items sit in the ledger;
- the daemon loop;
- the test plan;
- an **Objections** section.

Then proceed with the safest reading of the brief. Do not stop to wait for answers.

## Step B: build

### B1. The checkpoint ladder (a new module, e.g. `engine/followup.py`, pure functions)
- `ladder(t_stop_s)` returns the R5 checkpoint times. Up to 10 d it returns exactly 27 values, ending at 864000 s.
  Beyond that it follows the continuation rule up to t_stop. If t_stop is not on the grid, t_stop itself is
  the last checkpoint.
- `t_stop_for(class)` reads the D54 table.
- `merge_for_bracket(ladder, bracket_s)` applies D55. Keep a record of which checkpoints were merged into which,
  so the event page can show it.
- `due(checkpoint, data_horizon_met)` is true once the data horizon passes T0 + t_k. Use the existing latency
  logic for the first estimate, then confirm from the fetched FT2 TSTOP.
- Floats: checkpoint times are integers in seconds. MET values carry the T0 fraction, so never round T0.

### B2. Follow-up items in the ledger
- Each (event, checkpoint) becomes one ledger item, through the existing `Ledger.add` with a `window_label` such
  as `r5:0001000s`. The UNIQUE key already allows this. Do not change the schema destructively. An additive
  column or table is fine, recorded in the memo.
- A checkpoint that is not yet due waits in `waiting_data` with `retry_at` set to its expected due time.
  `Ledger.ready()` already releases such items.
- **Not in LAT view:** if the per-bin interval adds zero in-view livetime (θ < 65° from the FT2), record "not in
  LAT view" for the bin and run no fit. Never show an upper limit for it. The cumulative result is still
  reported when the cumulative window has livetime.
- **Data reuse:** a later checkpoint must not re-download data that the event already holds. Fetch only the
  increment past the event's current horizon and append it, through the photon file list and the FT2. Record each
  increment's sha256 in the provenance. The fetch code is protected, so add new functions, do not edit existing
  ones, and list every hook.
- **Maturity (§4.6, D9):** each checkpoint is PROVISIONAL when first run. It is due for FINAL at its window end
  + 72 h. At FINAL, re-fetch and compare the order-invariant digest. If the inputs are unchanged, promote the
  result without refitting. If they changed, refit and bump the revision.
- **Priority:** run the earliest-due work first, and at equal due time the GRB channel first. `status` reports the
  follow-up backlog in estimated lane-hours, using the per-window cost from `phase2_costs.json` and the spec's
  119.76 s per short window.
- At t_stop, the event gets its final products and is marked ENDED. No further checkpoints are scheduled.

### B3. What each checkpoint delivers (R5, D53, D56)
- The **result** for the cumulative window: TS_g2, flux or UL95, exposure and livetime. Reuse the phase-2 SUMMARY
  functions.
- A **light-curve point** for the per-bin window. The light curve grows by one bin per checkpoint, and the bin
  edges are the checkpoints.
- An **image**: the counts map of the cumulative window.
- **TS map and SED** only under D56.
- The **event page** gets a checkpoint history table: t_k, status (PROVISIONAL, FINAL, not in LAT view, or
  merged), TS_g2, flux/UL, livetime, and the revision. Each checkpoint that changes a product is a new revision
  rN with its own true generation time. Never overwrite an earlier revision.

### B4. The real-time poller (a `daemon` command in `engine/rubinlat_orcus.py`)
- `daemon [--interval 600] [--once] [--max-per-cycle N]` loops over three steps:
  1. **poll:** the existing sources poll plus the GCN events poll;
  2. **schedule:** create the R5 checkpoints for every new event;
  3. **run:** the existing supervisor `run`, under its lock.
- After each cycle it writes a heartbeat JSON to `$RUBINLAT_DATA/state/daemon_heartbeat.json`: UTC time, cycle
  number, counts and the last error.
- It stops cleanly on SIGINT/SIGTERM and never leaves a row `running`, using the existing `recover_running`
  contract.
- **The FSSC outage is infrastructure, not a code bug.** A fetch failure from DNS, TLS, timeouts or HTTP 5xx is
  `failed_infra` with exponential backoff capped at 1 h. It must never open an incident for autofix. Add a test
  that simulates the current failure (an SSL hostname mismatch) and shows the item ends in `failed_infra` with no
  incident.
- **The machine sleeps.** The daemon must tolerate wall-clock jumps: use the wall clock for `retry_at`, so a jump
  only advances work, and use the monotonic clock for durations.
- Write a launchd plist **file** (`ops/org.rubinlat.daemon.plist`) for Claude to review. Do not load it, and do not
  install anything into ~/Library.

### B5. The approved T0 fix (a protected file, PI-approved)
- In `engine/orcus.py`, `gcn_target` must take T0 from the instrument's **trigger** time, not from the rounded
  Orcus `dateobs`. The fixture README says where the time lives. Read it, because the format depends on the
  stream.
- Put the time extraction in a new pure function, e.g. `trigger_time(event)`, and call it from `gcn_target`.
  Eligibility does not change, so the GBM fixture still returns None from `gcn_target` (its smallest circle is
  1.41°, above the 1° cut). Test `trigger_time` directly.
- **The rule goes by notice type.** Use an explicit allow-list of trigger-notice types:
  - FERMI_GBM_*: VOEvent ISOTime;
  - SWIFT_BAT_GRB_POS*: VOEvent ISOTime;
  - einstein_probe.wxt.alert: JSON `trigger_time`;
  - SVOM ECLAIRs/GRM: read the content and say in the memo which field you used;
  - AMON/IceCube: ISOTime.

  Never take the time from a follow-up position notice. A SWIFT_XRT_POSITION ISOTime is the time of the XRT
  observation, 81–187 s after the trigger in the fixture.
- The list endpoint carries no notice content. The single-event endpoint does, but it took about 10 min when the
  event had a HEALPix map, against 2–14 s without one.
  - Use the IVORN-embedded time where the stream has one (Fermi, AMON).
  - Otherwise make one cached single-event call per new event, outside the poll's hot path.
- Keep the Orcus `dateobs` as a cross-check: \|T0_trigger − dateobs\| must be ≤ 1 s, or the target is held with a
  message.
- If no allow-listed notice gives a sub-second time, fall back to `dateobs` with `t0_precision_s = 0.5`. Under that
  fallback the FLASH product must say its T0 is imprecise.
- Record `t0_source` (the notice ivorn and type, or `dateobs`) and `t0_precision_s` in the target meta and the
  provenance.
- Tests, all from the fixtures:
  - GRB 261024A gives MET 814551785.79 ± 0.01 (truth: 814551785.78892, GCN 46019);
  - the Swift event gives 16:05:05.47 and not an XRT time;
  - WXT gives 07:19:57.400;
  - the fallback path is covered.
- Do not change the localization choice, the channel rule or the ≤ 1° cut.

### B6. Which events R5 follows (stream → class map)
Today `classify_channel(gcn=True)` puts every GCN event of ≤ 1° into the `grb` channel. That includes 105 CHIME
FRBs and 2 IceCube alerts already queued (fixture README). Do not change that routing; it is science. For R5
scheduling only, add an explicit map from stream to R5 class:
- Fermi GBM, Swift BAT/XRT, SVOM ECLAIRs/GRM → GRB;
- EP-WXT → FXT;
- Orcus sources → their class from the existing classification, with the D54 table giving t_stop.
- Every other stream gets **no** R5 schedule: CHIME FRBs, AMON/IceCube (spec D21: consume the LAT team's GCNs),
  SNEWS, and anything unknown. It shows in `schedule --dry-run` as `unmapped stream: PI decision`, with counts.

The PI decides these later. Do not guess a class for them.

## Step C: demonstrate (no network, Fermitools one process at a time)
- Take `$RUBINLAT_DATA/state/fermitools.lock` through the existing `file_lock` for every Fermitools call.
- **The replay:** take the cached SN 2017egm run data (read only, as in phase 2) and replay the follow-up for one
  synthetic event, so that its ladder crosses at least one decade mark and includes a "not in LAT view" bin.
  - The data horizon is advanced artificially, by setting the clock or the horizon in the test harness.
  - Use the cached photons only. Do not download anything.
  - Record the per-checkpoint wall times in `audits/orcus_pipeline_2026-10-23/phase3_costs.json`.
- Run `daemon --once` against mocked Orcus and mocked FSSC HTTP, and show the heartbeat.

## Tests
- Run pytest on everything:
  - the ladder: 27 values to 10 d, the continuation, and t_stop off the grid;
  - the D54 table;
  - the D55 merge;
  - due/not-due;
  - not in LAT view;
  - incremental fetch with no re-download;
  - PROVISIONAL → FINAL with unchanged inputs (no refit) and with changed inputs (refit and revision bump);
  - priority order;
  - the daemon cycle, signal stop, the heartbeat and the clock jump;
  - the FSSC SSL-mismatch path to `failed_infra` with no incident;
  - the T0 notice and fallback;
  - the event page's history table;
  - the revision immutability.
- All 211 phase-2 tests must still pass. No test may call Fermitools or the network.

## Rules
- No network. Do not touch `.env`. Never print secrets. Never `pkill`. Do not commit.
- **Science stays put** except for the approved T0 change. Do not change:
  - profiles.py, the gate thresholds or the existing channel windows;
  - the likelihood conventions;
  - regress_*.py;
  - the localization choice in `gcn_target`.
  R5 windows are new and additive. List every hook you add to an existing module.
- Do not modify or re-plan the 309 existing ledger rows. Build and test against a copy of the ledger, or against
  a test data root. Scheduling R5 checkpoints for the existing events is a command Claude runs live after review.
  Provide it as `schedule --dry-run` and `schedule`.
- Keep `RUBINLAT_AUTOFIX_COMMAND` behaviour unchanged. Claude keeps it at `/usr/bin/true` for live runs.

## Report
Write `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` in the worktree.
- Its first line is `VERDICT: BUILT|PARTIAL; tests N passed / M failed; replay <event> K checkpoints`.
- Then give:
  - the file list;
  - the hooks into existing modules;
  - the design decisions and how the objections were resolved;
  - where the precise T0 lives in Orcus;
  - the measured costs and the backlog estimate for the 298 queued items;
  - the exact commands Claude should run live (`schedule --dry-run`, `daemon --once`);
  - open questions, run through ASK_PI first.
