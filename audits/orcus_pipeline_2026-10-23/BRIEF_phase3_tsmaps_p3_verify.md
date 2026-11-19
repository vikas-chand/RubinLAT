# Brief: independent verification of round P3, TS maps for every flux bin and at decade marks (2026-11-04)

You are verifying RubinLAT round P3. Another codex session built it; you did not. Try to refute its claims with
primitives different from the builder's.

- **Worktree:** W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`. It is committed
  locally as `99414d6` on branch orcus-pipeline. Do not run git commands that write; reading is fine, e.g.
  `git diff d13b110 -- engine/`.
- **Read first** (in `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/`):
  - `BRIEF_phase3_tsmaps_p3.md`, its "Also in this round" section, and `BRIEF_phase3_tsmaps_p3_resume.md`
    (the orchestrator's baseline decision);
  - the "Round P3 (TS maps)" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`;
  - the PI ruling at the end of `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`.
- **Evidence:** `W/RubinLAT_data/test_tmp_phase3/tsmaps_p3/`.
- **Snapshots:** `phase3_parallel_p2_worktree.tar.gz` (P2) and `phase3_tsmaps_p3_worktree.tar.gz` (P3; receipt next
  to it). Extract them only under your scratch root.

## Check
1. **The ruling as code.** With your own reading of the P2 → P3 diff, check:
   - **Flux bins:** every bin whose light-curve point is a flux (the same predicate the renderer uses) gets a bin
     POSITION.
   - **Quiet events:** every event, triggered or not, gets cumulative POSITION at each DECADE_MARK ≤ stop and at
     stop.
   - **SPECTRUM:** its schedule is unchanged.
   - **Gaps:** look for cases the tests miss, e.g. a bin that turns from flux to UL on a FINAL refetch, an event whose
     stop falls between marks, the optical bracket merge, no-exposure and Sun-excluded windows, retries, and
     revisions.
2. **Identity (T5).** On your own fresh copy of the live root, under your scratch root:
   - reproduce "1292/1292 plan fingerprints equal between P2-replanned and P3-replanned";
   - reproduce zero measurement reruns, using your own comparison code;
   - recount the 146 cumulative requests by recipe.
3. **Parallel safety (T6).** With your own stub-stage harness, not the builder's tests:
   - N=4 and N=8 with bin and cumulative maps scheduled on the same checkpoint;
   - check per-event ordering, path and record separation, and the shared lock;
   - include a worker kill mid-POSITION.
4. **V-P2-01.** Reproduce the original failure on the P2 snapshot and show it is gone on P3.
5. **Pages (T4).** Render one event's index, product page and light curve from a stub run. Confirm that the bin-map
   link from the flux point resolves and that the window labels are right.
6. **Official suite.** Run it once with `RUBINLAT_FGL` unset and the same free-disk adjustment (describe it). Report
   the counts.
7. **Live ledger.** Its sha must still be `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Hash it
   only.

## Limits
- Write only under `W/RubinLAT_data/test_tmp_phase3/tsmaps_p3_verify/`, at most 3 GB.
- No network, no real Fermitools, never point RUBINLAT_DATA at the live root, and edit nothing outside your scratch
  root.
- Up to 10 processes (N=8 plus coordinator and tracker). The suite's toy git repositories in its temporary
  directories are allowed; no git writes on W.
- In this sandbox `ps`, `nice` and signals to some children may be denied. Get PIDs from the coordinator's own records
  or from handles you create, and kill only your own processes.
- A real-data replay of the GRB 261010A first-bin map is being run separately by the orchestrator under
  `tsmaps_p3/real_checks/`. Do not touch it; you may read its result.json if it exists.

## Output
`tsmaps_p3_verify/VERIFY_P3.md`, with first line `VERDICT: CONFIRMED | CONFIRMED_WITH_FINDINGS | REFUTED`, then
findings (id, severity, claim, evidence, file:line), what you could not test and why, and test counts. Also write
`findings.json`.
