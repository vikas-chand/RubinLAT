# Brief, phase 3 parallel round P2: fix the verified findings of round P1 (2026-11-04)

Same worktree and rules as round P1 (`BRIEF_phase3_parallel_r1.md` in this folder, which you should read):
W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Starting point.** Round P1 is built (report line 2 and the "Parallel round P1" section of
  `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`). Its snapshot is
  `phase3_parallel_p1_worktree.tar.gz` in this folder.
- **Verification.** A separate session verified P1: CONFIRMED_WITH_FINDINGS. The findings are in
  `W/RubinLAT_data/test_tmp_phase3/parallel_p1_verify/VERIFY_P1.md` and `findings.json`, with that session's
  scripts in `parallel_p1_verify/scripts/`. Read them in full; quote each finding's evidence before fixing it.
- **Who.** Codex builds this round; a separate codex session verifies it.

## Fix
| id | finding | what must hold after |
|---|---|---|
| V-P1-01 (major) | A worker crash breaks per-event order: `Coordinator.lost()` requeues the item, but its event is no longer counted as in flight, so later checkpoints of that event are claimed in the same cycle (`engine/r5_parallel.py:336-338`, `:272-282`, `:265-267`). | After any worker death, no later checkpoint of that event runs before the requeued one. The end state after a mid-item worker kill equals the serial daemon killed at the same point (all fields except attempts and timestamps), including carry provenance and the set of product records. A crash-looping item must not crash repeatedly within one cycle; the verifier's suggestion is to block the event for the rest of the cycle. Add a regression test that fails on the P1 snapshot and passes now. Also run the verifier's own targeted scenario (gcn:v01, t_k=2000) from `parallel_p1_verify/scripts/` unchanged, and report its result. |
| V-P1-02 (minor) | The serial daemon ignores the result of `wait_for_workers()` (`r5_daemon.py:316`). | Serial recovery never resets an item while a worker that may hold it is alive. Test. |
| V-P1-03 (minor) | A refused daemon (exit 78) overwrites the active daemon's `daemon_heartbeat.json` (`r5_daemon.py:299-302`). | A refusal writes its own record and leaves the active heartbeat untouched. Test. |
| V-P1-04 (minor) | The P1 report sentence on identity normalisation omits the `psf_1gev.fits` header-timestamp normalisation. | Do not edit the P1 text. Add a correction line in the P2 section that quotes the verifier's 28/36 and 36/36 counts. |
| V-P1-info-lock | The runner's Fermitools lock path is relative to the repo, not the data root, so a scratch run with the default path would touch the live state directory. | Lock, gate and slot paths all derive from the data root in use. Test that a scratch data root creates nothing under the live `W/RubinLAT_data/state/`. |
| V-P1-info-refusal | Refusal is delayed behind `supervisor.lock` (51 s seen). | Optional: check the daemon lock before `initialize()` if that is safe. Explain the choice. |

## Rules
Rules as in P1:
- Scratch only, under `W/RubinLAT_data/test_tmp_phase3/parallel_p2/`, and no network.
- No commits or staging.
- Never point `RUBINLAT_DATA` at the live root.
- Live ledger sha stays `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- The nine protected science files stay unchanged.
- Do not modify earlier evidence or earlier report text.
- Kill only processes you start, by explicit PID.

Disk and machine:
- The disk has only about 55 GB free, so keep scratch under 5 GB. No real Fermitools replays in this round: the
  fixes are in orchestration, and the stub harnesses cover them.
- Another project's jobs share the machine; use at most 8 processes.
- No timing test in this round.

## Tests
- All existing tests pass (778 at P1). Run `engine/tests code/tests` together, with `RUBINLAT_FGL` unset once and set
  three times, using the same free-disk adjustment as P1 (describe it).
- New tests are named after the finding ids. They must fail on the P1 snapshot and pass after.

## Report
- Append a "Parallel round P2" section to `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`. Include:
  - a status table (id, status, test, file:line);
  - the verifier-scenario result;
  - the V-P1-04 correction line;
  - one line saying codex built this round.
- Add a third line at the top: `PARALLEL P2: BUILT|PARTIAL; tests N passed / M failed (unset) and N' / M' (set, worst of 3); findings fixed D of 5 (+ optional); live ledger sha unchanged: yes|no`.
- Snapshot the worktree to `phase3_parallel_p2_worktree.tar.gz` in this folder.
