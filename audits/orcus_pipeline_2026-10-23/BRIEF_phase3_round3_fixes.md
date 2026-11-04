# Brief, phase 3 round 3: lifecycle, deletion and disk safety before the live daemon

You work in the same worktree as rounds 1 and 2:
/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline. Everything in
`BRIEF_phase3_followup.md` (v2) and `BRIEF_phase3_round2_fixes.md` still holds unless this brief overrides it:
- the scratch-root rule, the `--live` guard and the unchanged live ledger sha
  (`4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`);
- no network, no commits, one Fermitools process at a time under the live `fermitools.lock`;
- protected science (profiles, prep, product_likelihood, product_science, rubinlat_search, pipeline_stages,
  regress_*). **Do not change the LONG recipe** (`r5_recipes.py` LONG / SN-r3 settings): a PI ruling on it is
  pending;
- the autofix rules.

## What round 2 achieved, and what was verified independently
Claude re-derived the replay:
- **Photon counts and in-view livetime:** recomputed in NumPy from the original archive files for all 73 fits.
  All 73 match.
- **Likelihood:** three windows were refit from raw data, with Claude's own gtselect/gtmktime/gtltcube/gtexpmap
  products, model XML and TS/profile-UL code. TS agrees within 0.003 and UL95 within 1.1%.
- **Tests:** 397 pass.

The science path is sound. What remains is lifecycle, deletion and operational safety, found by two independent
reviews:
- **Codex:** `codex_phase3_round2_review.md` (this directory). Findings 1–9; this brief calls them X1–X9.
- **Claude:** `claude_phase3_round2_verify.json` (this directory). These are 41 findings, each with the finder's
  repro, the skeptic's evidence and a fix, plus 8 partial dispositions. The IDs are `W-<area>-<n>`.
  - `verdict` CONFIRMED or PLAUSIBLE: fix it.
  - `UNVERIFIED_CAPPED`: not skeptic-checked. Verify it yourself, then fix it or state why it is not real.
- **Repro scripts** for both reviews:
  - Codex: `/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3r2verify/codex_review/repro.py`.
  - Claude: under `.../p3r2verify/wf/`.

**Fix every item below and every X and W item.** Where this brief prescribes a fix, it wins over a reviewer's
suggested fix.

## 1. BLOCKERS

### B1. D17 retention must be provably safe (X1, X9, W-acquisition-3, W-acquisition-7, W-state-7, W-state-8)
- **Confinement.** Delete only regular files whose resolved path lies inside that acquisition's own directory,
  which lies inside `<data>/r5_data/`. Refuse any other path and log it. Never follow symlinks.
- **Relocatable receipts.** Receipts store file paths relative to the data root. An older absolute path is used
  only if it resolves inside the current root's `r5_data/`. Otherwise the file counts as missing, which means a
  re-fetch, never a delete.
- **Every user is closed before deletion.** That means FINAL, state `done`, `rerun_pending == 0`, not held, and on
  a non-held event. If any user is open, keep the files.
- **Complete products.** Every current product record (SUMMARY, IMAGE, POSITION and SPECTRUM, for **bin and cum**)
  of every user must exist and hash correctly. A missing or corrupt artifact blocks deletion.
- **Orphans.** Acquisitions orphaned by an anchor revision, or used only by `not_applicable` or `no_exposure`
  users, become reclaimable under the same rules.
- **Manifest-driven.** Write the manifest, then delete, then mark the manifest `completed`. On restart, finish any
  manifest that is not `completed`, adapter included, even when all raw files are already gone.
- **Isolation.** A retention error never changes the state of the checkpoint that triggered it (W-state-7). Log it
  and continue.
- **Cost.** Retention may not rescan every receipt against every item on each FINAL claim (W-acquisition-8). Index
  by acquisition.

### B2. Disk: run-directory cleanup and a free-space guard (W-acquisition-4, plus Claude's measurement)
- **Why.** Measured in the round-2 replay:
  - `r5_runs/` holds 4.7 GB for two events.
  - One LONG cumulative run directory is 449 MB, of which 400 MB is `srcmaps.fits`.
  - The disk has 116 GB free and is 94% full.
  - A live backlog of about 50 events would fill it.
- **Cleanup.** After a checkpoint's SUMMARY records and any deep products that need that run are published and
  hash-verified, delete the heavy intermediates from that run directory:
  - `srcmaps`, `bexpmap`, `expmap`, `ltcube`, `ccube`, `diffrsp`;
  - the `ft2.fits` copy, `selected.fits`, `gtmktime.fits`;
  - TS-map rasters.

  Keep model XMLs, `prep_meta.json`, receipts, logs and small figures. Record each deleted file's SHA256 and bytes
  in `run_manifest.json` in that directory. Apply the same confinement rule as B1.
  - It is on by default. `RUBINLAT_R5_KEEP_RUN_INTERMEDIATES=1` keeps them.
  - Deep products for a checkpoint are built before its intermediates go. A later deep build needing them re-runs
    preparation.
- **Superseded runs.** Run directories of superseded revisions and of interrupted preparations are cleaned the
  same way. `fit_failed` diagnostics keep their small files.
- **Free-space guard.** Before any acquisition or preparation, check free space on the data root's volume.
  - Below `RUBINLAT_R5_MIN_FREE_GB` (default 50): claim nothing, write `disk_low` and the free bytes into the
    heartbeat, and log an INFRA line.
  - No incident and no agent.
  - Work resumes on its own when space returns.

## 2. MAJOR

- **M1. The PROVISIONAL query stop advances (W-acquisition-0).** Use `met_stop = max(W_end + 6000,
  now_met − LATENCY_S)`.
  - This removes the stall when `W_end` falls in an FT1 gap longer than 6000 s. 12 of the 3045 GTI gaps in the
    200-day SN field exceed 6000 s (6104–7427 s; measured by Claude).
  - It also means a backlog event, whose windows are all in the past, is served by a few acquisitions instead of
    one per checkpoint.
  - Keep the reuse rule: horizons ≥ the window's requirement.
  - An acquisition that yields `ft2_gap` is never reused. It is re-queried on the normal backoff (W-runner-6,
    W-acquisition-1).
- **M2. The FSSC rate limiter never blocks the daemon (W-daemon-0, W-daemon-9).**
  - In the daemon, `reserve` is non-blocking. It returns the earliest permitted time. The item waits as
    `rate_limited`, with `retry_at` set to that time, no attempt increment and no backoff escalation.
  - Legacy CLIs may still block.
  - The quota file is host-wide, so every data root shares it: default `~/.rubinlat/fssc_rate.json`, overridable
    by `RUBINLAT_FSSC_RATE_STATE`.
  - Tests and harnesses must redirect it into scratch. Add a conftest guard that fails any test touching the home
    path.
- **M3. Cycle wall time is bounded (X6, W-daemon-1).**
  - Orcus polling and claims get separate budgets. At least one claim is attempted in every cycle, even after a
    slow poll.
  - FSSC result polling is bounded by the remaining cycle budget. A query that is not ready when the budget runs out
    stores its result URL in the item. The next cycle resumes polling that URL, with no new submit.
  - The heartbeat is refreshed during long acquisitions.
  - SIGTERM is honoured within one polling interval.
- **M4. Policy configuration is validated and merged, never shadowed (W-daemon-2, W-orcus_autofix-1, W-daemon-8,
  W-daemon-10).**
  - Validate every key and value against the known policy schema before writing. Invalid input raises
    `ConfigError` and nothing is written.
  - The daemon exits with a distinct configuration code. Make the plist's `ThrottleInterval` keep launchd from a
    crash loop.
  - Precedence, top to bottom:
    1. explicit `policies` argument;
    2. `RUBINLAT_R5_POLICIES` (when set);
    3. the saved `state/r5_policies.json`;
    4. defaults.

    Each update merges into the saved file and is persisted. `schedule --dry-run` applies the same merge without
    writing.
- **M5. Execution identity covers everything that runs (X2, W-daemon-3, W-daemon-4, the C05 partial).**
  - **Restart set:** the static closure of `engine.*` imports reachable from the daemon and runner entry points.
    Count every import statement, including those inside functions. Any change in this set means exit 75.
  - **Science set:** the restart set minus an explicit, documented exclusion list (renderers, CLI dispatch, docs).
    Only science-set changes alter `dep_set_sha` and schedule P3 reruns.
  - `product_store.py`, `ledger.py`, `pipeline_stages.py`, `pipeline_common.py` and `fssc_rate.py` must be in the
    restart set. Put a module in the science set if it can change a number, a window, a maturity decision or a
    record identity.
  - Import the whole restart set at startup.
  - Run git with `--no-optional-locks` (or `GIT_OPTIONAL_LOCKS=0`), so that identity checks never rewrite the git
    index.
- **M6. A P3 rerun after a code change re-plans (X3).** When the recipe or policy settings that a plan was built
  from have changed, the rerun builds a new plan revision from the current settings and records both. A rerun never
  prepares with stale frozen settings.
- **M7. A corrected delivery revises the earlier checkpoints it covers (X4).**
  - When any acquisition is used, compute the window digests of the earlier checkpoints whose windows it fully
    covers and that are done.
  - Where a digest differs from that checkpoint's recorded science digest, queue the checkpoint for refit (P3 if
    FINAL) with reason `delivery_changed`.
  - Compute each digest once per acquisition and window, and cache it.
- **M8. Deep-product retirement follows the first surviving trigger (X5).** Retire every deep product at
  checkpoints that are not the current first applicable trigger. That includes the products between an earlier,
  vanished trigger and a later surviving one.
- **M9. Coincidence fire-once is keyed on match content (W-state-0, W-runner-1, the C11 partial).** The key is the
  sorted match identities and their windows, not the product's `content_sha256`. Re-publishing unchanged matches
  never moves the trigger.
- **M10. `no_exposure` is not terminal at PROVISIONAL (W-runner-0, W-state-5, W-runner-2).**
  - At FINAL, re-check visibility from the FINAL acquisition. If exposure appears, measure. Otherwise record FINAL
    `no_exposure`.
  - A P3 rerun of a former `no_exposure` bin must reach a terminal state on an ENDED event.
- **M11. The legacy GCN hook resolves its own holds (W-orcus_autofix-0).**
  - Retry pending clocks on every poll.
  - Release only the rows that this hook itself held as `trigger detail pending`, with the resolved T0, and only
    while they are still `held_config` with that message and zero attempts.
  - Every other existing legacy row stays immutable.

## 3. MINOR
Fix every remaining X and W item:
- **X7:** `schedule --dry-run --live` must create no files. Read through an immutable SQLite URI when the WAL is
  empty or absent; otherwise read a temporary copy.
- **X8:** derive the visibility zenith limit from the recipe: `zmax − radius` when `roicut` is yes, no limb cut
  otherwise. The 65° in-view constant comes from brief B3 and stays.
- **W-acquisition-2:** visibility intersects good FT2 rows with FT1 GTIs.
- **W-acquisition-5:** `fetch.py` must keep working in script mode. The fallback import is the only allowed edit
  to `fetch.py`.
- **Holds and reconcile:**
  - W-daemon-5 (refresh_code must not pull FINAL-waiting rows forward);
  - W-daemon-6 and W-state-3 (releasing a hold re-ENDs an event with no open work);
  - W-daemon-7 (a reset window clears `rerun_pending` and `data_waits`);
  - W-state-1 and the C27/R5 partials (re-render after reconcile changes pointers or the horizon).
- **State size and cost:**
  - W-state-2 (store photometry once; prune superseded snapshots, keeping the latest per source plus every
    snapshot an anchor references);
  - W-state-4 (pointer reconcile must not decode the whole items table).
- **Rendering:** W-runner-3 (the cum fit and the deep package still run at decade marks and `t_stop` when only the
  bin is unexposed); W-runner-4 and W-state-6 (show the carried cumulative values, labelled as carried).
- **Classification:** W-orcus_autofix-4 and the R8 partial.
  - Unrecognized labels next to one supported family do not conflict.
  - Only two different supported families conflict.
  - `GRB` with the `afterglow` tag maps to F3, as in round 1.
- **Autofix:** W-orcus_autofix-2, W-orcus_autofix-3 and the C02/C05 partials.
  - Protect R5 behaviour at the level of definitions and call sites, not whole `if` chains.
  - Hold any change to a base class R5 inherits from (`Ledger.decode`, etc.).
  - Hold indirect module access in any form, `getattr(sys,'modules')` included.
  - Hold any change to `--live` defaults.
- **On-demand T0:** W-orcus_autofix-5 and W-state-9. A date-only `--t0` is rejected with a clear error.
  Minute-quoted times are recorded at 60 s precision.
- **Credentials before schema:** `schedule --live` loads and checks credentials before any DDL.
- **UNVERIFIED_CAPPED:** every remaining W item marked this way.

## 4. Step C3: real-fit replay (same mock FSSC as round 2, scratch root, Fermitools one at a time)
- **(a) GRB 261010A as a backlog event.** The harness clock starts after the FINAL time of every checkpoint.
  - Run all 17 checkpoints, with the disclosed mock extension as in round 2.
  - Report the number of FSSC submits. Expect a handful, not 17 or 34.
  - Every checkpoint must reach FINAL.
- **(b) SN field, checkpoints 1e3 to 3e5 s.** This covers at least the two LONG cumulative runs at 2e5 and 3e5 s.
  - Report run-directory bytes before and after cleanup, for one SHORT and one LONG run.
  - Show the free-space guard with an injected low threshold: nothing is claimed, and work resumes once the
    threshold is restored.
- **(c) Planted correction.** After the 5000-s checkpoint of (a) is FINAL, serve a delivery in which one FT2 row
  inside that window has its DATA_QUAL changed. A later acquisition sees it.
  - The 5000-s bin and cum, and every later cumulative window that contains the row, are queued with
    `delivery_changed` and refit.
  - Show the revisions.
- **(d) Gap stall.** In the SN field, place a PROVISIONAL `W_end` 500 s into the real 7427-s FT1 gap at
  MET 797491944.09. Show that it matures without repeated identical queries.
- **(e) `no_exposure` at FINAL.** Show a `no_exposure` bin re-checked and recorded FINAL.
- **(f) Retention.** Run D17 and the run-directory cleanup on (a) and (b). Show the manifests and that no file
  outside `r5_data/` or `r5_runs/` was touched (a before/after tree hash of the scratch root outside those two
  directories).

## 5. The live footprint
Update the report's footprint of `schedule --dry-run --live`, `schedule --live` and `daemon --once --live`. Run
each against a **copy** of the live root with the network blocked, and list every file created, modified or
deleted and every network call.
- After M5 and X7: the dry run creates nothing, and no command rewrites the git index.
- Also generate (do not install) a live plist that points `RUBINLAT_DATA` at the live root. Keep
  `RUBINLAT_AUTOFIX_COMMAND=["/usr/bin/true"]` and the M4 `ThrottleInterval`.

## Tests
- Add a regression test for every X and W item, named after it (`test_X1_...`, `test_W_daemon_0_...`).
- Use the real fixtures in `engine/tests/fixtures/phase3/real/` wherever FITS behaviour matters.
- No test calls Fermitools or the network, or touches `~/.rubinlat`.
- All existing tests still pass, or are updated, each with a reason listed.
- Run `engine/tests` and `code/tests` together.

## Report
- Append a "Round 3" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- Replace its first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed; C3 fits K; FSSC submits for the backlog GRB S; live ledger sha unchanged: yes|no`.
- The section contains:
  - a table of every X and W item, plus the 8 partials: status, test name, and the file:line of the fix;
  - the C3 results: per-checkpoint table for (a), the byte counts for (b), revisions for (c), and the evidence for
    (d)–(f);
  - the updated live footprint;
  - the new disk projection: bytes per SHORT and LONG checkpoint after cleanup, times the dry-run backlog.
