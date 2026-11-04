# Brief, phase 3 parallel round P1: run follow-up checkpoints in parallel (PI ruling 2026-11-03)

PI, 2026-11-03: "we should in general make it to run in parallel because it will be not very efficient in serial";
"we can first just test on running in 12 cores of our computer"; "code has to be written like that". A cluster
backend is a separate, later step. Do not build it.

Same worktree and rules as rounds 1–13:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline` (W below).
- **Starting point.** Round 13 is the last built round (its snapshot is `phase3_round13_worktree.tar.gz` in
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/`). Round 14 (EBL labels, fine bins) is
  briefed but NOT built; it is independent of this round. Do not build round 14 here.
- **Who does what.** Codex is out of quota until 2026-11-06. A Claude agent builds this round; a separate Claude agent
  verifies it; codex re-checks later.
- **Isolation:**
  - scratch root under `W/RubinLAT_data/test_tmp_phase3/parallel_p1/`, and no network;
  - no commits, no staging and no `git add` of any kind (the suite's disposable toy-repository commits are fine);
  - never point `RUBINLAT_DATA` at the live root for builds or tests, and write nothing under the live root;
  - never run `daemon --live`, `schedule --live` or any FSSC/Orcus query.
- **Ledger.** The live sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`
  (`W/RubinLAT_data/state/ledger.sqlite3`). Read it only through copies.
- **Protected files.** The nine protected science files stay unchanged (`pipeline_stages.py`,
  `product_likelihood.py`, `product_science.py`, `prep.py`, `rubinlat_search.py`, `profiles.py` and the three
  `regress_*.py`). Parallelism must not change any fit, number, science identity or digest.
- **Evidence.** Do not modify earlier evidence or earlier report text. Put output under
  `W/RubinLAT_data/test_tmp_phase3/parallel_p1/`.
- **Machine.** 16 cores, 64 GB, shared. Another project's Bayesian fits are running now (load average about 12). See
  "Real-data tests" for when real fits may run.

## How it runs today (verified 2026-11-03; re-check before changing)
- `engine/r5_daemon.py:261` `daemon()` loops `runner.run(maximum=1)` under `state/supervisor.lock`.
- `engine/r5_runner.py:230` `run()` claims one item (`R5State.claim`, `engine/r5_state.py:287`, `BEGIN IMMEDIATE`,
  sets `state='running'`) and calls `one(item)`; fetch, then measure under an exclusive `state/fermitools.lock`
  (`r5_runner.py:105`), then products.
- `FollowupStages.measure` already gives each run its own PFILES (`fermi_env(pfiles_dir=run.parent/(role+'_pfiles'))`),
  but `fermi_env` sets process-global environment variables, so threads are not safe; use processes.
- Checkpoints of one event depend on each other (`products.carry(...prior...)`, cumulative windows). Different events
  are independent.
- Only the Orcus polling is parallel today (thread pools at `rubinlat_orcus.py:112`, `orcus.py:189`).
- Other users of the exclusive Fermitools lock: `products.py:122,261,282`, `supervisor.py:133` and
  `product_science.py:408` (protected).

## What must hold after this round
| id | requirement |
|---|---|
| P1 | `daemon` (and any one-shot runner CLI) accepts `--workers N` (policy/config value too). Default 1 behaves exactly as today. |
| P2 | Different events run concurrently in separate processes (spawn-safe). At most one item per `orcus_id` is in flight; its checkpoints keep today's order. |
| P3 | Claiming stays atomic and single-ledger. Crash or kill of any worker or of the coordinator leaves no item stuck in `running`; restart recovers exactly as `recover_running` does today. No lost or duplicated ledger updates (state the SQLite concurrency model you chose and why: coordinator as only writer, or per-process connections with busy timeout). |
| P4 | Fermitools concurrency is bounded by N and still excludes the existing exclusive users. Preferred design: parallel workers hold a shared `flock` (LOCK_SH) on `state/fermitools.lock`, and the existing exclusive paths keep LOCK_EX unchanged, so an on-demand product build waits for running workers and vice versa. If you choose otherwise, explain how `product_science.py:408` stays correct without editing it. |
| P5 | FSSC fetching has its own bound (default 2 concurrent queries), separate from N. Rate-limit and query-pending handling keep their current behaviour for every worker. |
| P6 | Shared state stays consistent: per-run directories and PFILES never collide; autofix incidents, site/index rendering, reports and disk-space checks are serialized or safe; the heartbeat reports per-worker status. Stop signals (SIGINT/SIGTERM) drain cleanly. |
| P7 | Code-change restart (`restart_required`) and disk-low handling still stop new claims and let in-flight items finish or requeue cleanly. |

## Tests
- All existing tests pass. Run `engine/tests code/tests` together, with `RUBINLAT_FGL` unset once and set three times
  (as in earlier rounds; set `RUBINLAT_TEST_PYTHON` to the threeML python).
- New tests named after P1–P7, with stub stages (no Fermitools), must fail on the round-13 snapshot and pass after.
  Include: per-event ordering under N=4 with many events; kill a worker mid-item; kill the coordinator mid-cycle;
  an exclusive-lock user arriving while workers run; FSSC bound respected; N=1 equivalence of ledger end state.

## Real-data tests (Fermitools, scratch copies only)
1. **Identity.** On cached data already on disk (no downloads; reuse the bundles the earlier replays used, e.g. GRB
   261010A and the SN-field windows), process the same set of at least 4 events' checkpoints with N=1 and N=2.
   Science numbers and digests must be identical; only timestamps and run paths may differ. List any difference.
   This may run now, with N ≤ 2, `nice -n 10`.
2. **Timing at 12 workers.** Same set, larger if available, at N=1 and N=12: wall time, CPU time, peak RSS per worker,
   items per hour. Run this ONLY when the 1-minute load average is below 4 (the other project's fits have finished);
   wait for that with a Monitor loop, not polling sleeps. If it has not happened within 6 hours, stop and report the
   round as PARTIAL with everything else done.
3. From the measured rate, estimate the wall time for the 1284 checkpoints now past the data horizon in the live
   ledger (count from a copy), at N=1 and N=12, excluding FSSC download time, and say what the download bound is.

## Report
- Append a "Parallel round P1" section to `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with a status table
  for P1–P7 (id, status, test, file:line), the concurrency design in a few lines, the identity result, the timing
  table and the backlog estimate, and one line saying a Claude agent built this round under the codex-quota ruling.
- Do not replace the report's first line; add a second line:
  `PARALLEL P1: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set, worst of 3); identity: same|differs; timing N=12: done|pending; live ledger sha unchanged: yes|no`.
- Snapshot the worktree after the round to
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_parallel_p1_worktree.tar.gz`.
