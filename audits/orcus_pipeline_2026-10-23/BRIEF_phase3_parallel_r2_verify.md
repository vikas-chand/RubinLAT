# Brief: independent verification of parallel round P2 (2026-11-04)

You are verifying RubinLAT parallel round P2. Another codex session built it; you did not. Try to refute its claims
with primitives different from the builder's.

- **Worktree:** W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Read first:**
  - `BRIEF_phase3_parallel_r1.md` and `BRIEF_phase3_parallel_r2.md` (both in
    `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/`);
  - the "Parallel round P1" and "Parallel round P2" sections and the first three lines of
    `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`;
  - the P1 verification: `W/RubinLAT_data/test_tmp_phase3/parallel_p1_verify/` (VERIFY_P1.md, findings.json, scripts/).
- **P2 evidence:** `W/RubinLAT_data/test_tmp_phase3/parallel_p2/`.
- **Snapshots** (same audit folder): `phase3_parallel_p1_worktree.tar.gz` and `phase3_parallel_p2_worktree.tar.gz`
  (sha256 151e34e9…). Extract them only under your scratch root.

## Check
1. **Diff P1 → P2.** Review every changed line for new races, deadlocks, starvation and lost updates, and for changes
   in serial behaviour. Confirm the nine protected science files are byte-identical.
2. **V-P1-01 (the major finding).** Write your own harness; do not reuse the builder's `supplemental_target.py` or
   `compare_target.py`.
   - Kill a worker mid-item at several positions (early, middle and last checkpoint of an event) at N=4 and N=8.
   - Confirm that no later checkpoint of that event runs before the retried one.
   - Confirm the end state equals a serial run killed at the same point. Compare every stored field except attempts
     and timestamps, including carry provenance and the set of product records.
   - Also test a crash-looping item: it must not crash repeatedly within one cycle and must not starve other events.
3. **V-P1-02, V-P1-03, V-P1-info-lock, V-P1-info-refusal.** Reproduce each original failure on the P1 snapshot with
   your own scenario, and show it no longer happens on P2. For info-lock: run with a scratch data root and confirm
   nothing is created or locked under the live `W/RubinLAT_data/state/`.
4. **Regression of P1 claims.**
   - Repeat a short no-crash stress run at N=4 and N=8 and compare with N=1.
   - Check the shared/exclusive Fermitools lock with its gate.
   - Check that serial and parallel daemons exclude each other.
   - Check the FSSC concurrency bound.
5. **Official suite.** Run `engine/tests code/tests` once with `RUBINLAT_FGL` unset, using the same free-disk
   adjustment (describe it), and report the counts.
6. **Live ledger.** Its sha must still be `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Hash it only.

## Sandbox note
In the builder's sandbox `ps` was denied, even for its own child processes. Get worker PIDs from the coordinator's
own records (heartbeat or worker_started log), or from `os`/`multiprocessing` handles you create. Kill only processes
you started, by explicit PID.

## Rules
- Write only under `W/RubinLAT_data/test_tmp_phase3/parallel_p2_verify/`, at most 3 GB.
- No network, no real Fermitools, no git, never point RUBINLAT_DATA at the live root, and edit nothing outside your
  scratch root.
- At most 8 processes (the machine is shared). No `rm` with shell variables.

## Output
`parallel_p2_verify/VERIFY_P2.md`, with first line `VERDICT: CONFIRMED | CONFIRMED_WITH_FINDINGS | REFUTED`, then
findings (id, severity blocker/major/minor/info, claim, evidence, file:line), what you could not test and why, and test
counts. Also write `findings.json`.
