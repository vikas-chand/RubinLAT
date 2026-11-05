# Brief, phase 3 round P3: TS maps for every flux bin and at decade marks (PI ruling 2026-11-04)

The PI asked: "for each event there should be TS maps for each time-intervals, right?" The answer was no, and the PI
ruled "Every flux bin + decade marks". The ruling is recorded at the end of
`/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`.

Worktree and rules as in rounds P1–P2: W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Starting point.** Round P2, plus its verification in `W/RubinLAT_data/test_tmp_phase3/parallel_p2_verify/`. If the
  verification lists a blocker or major finding, stop and report it; do not build this round on top of it.
- **Who.** Codex builds; a separate codex session verifies.

## Current behaviour (verify before changing)
- `engine/r5_policy.py:179` `deep_due()` builds deep products (POSITION = TS map, SPECTRUM) only when the current
  checkpoint triggers (TS_g2 ≥ 9 with QC PASS, or a coincidence: `compute_trigger`). After the first trigger it also
  builds them at `DECADE_MARKS` (`r5_policy.py:13`) and at the stop time.
- A light-curve bin shows a flux point at TS_g2 ≥ 4 (status report r1, §4). So a bin can show a flux with no TS map.
  Example: the GRB 261010A replay, first bin to 1000 s, TS_g2 5.66 (`round5_replay/science_relocated/r5_products/73405e619ed2692feb0b2d11/`).
- The TS map itself is computed in the protected `product_science.py` (`position()`, gttsmap 51×51 at 0.1° plus
  repair). Do not edit it; change only the scheduling.

## What must hold after this round
| id | requirement |
|---|---|
| T1 | Every checkpoint whose per-bin result [t_{k−1}, t_k] shows a flux point gets a POSITION product for that bin window. A flux point means TS_g2 ≥ 4 and fit QC PASS: use exactly the light curve's own flux-point condition, imported from where the light curve decides it, not re-typed. |
| T2 | Every active event, triggered or not, gets the cumulative POSITION product at each DECADE_MARK that is ≤ its stop time, and at the stop time. |
| T3 | SPECTRUM keeps its current rule (trigger, then decade marks and stop after the trigger). POSITION and SPECTRUM scheduling are separated without changing when SPECTRUM is built. |
| T4 | POSITION records say which window they cover (bin or cumulative, start and stop) in the record, on the product page and in the event index. A bin map links from its light-curve point. |
| T5 | Identity: the measurements (TS_g2, flux, UL) of the 1292 waiting live checkpoints are unchanged. On a fresh copy of the live root, report counts by recipe: reruns, invalidations, plan changes, and newly scheduled POSITION products. Expect zero measurement reruns. If a plan digest must change, explain why and stop before applying it. |
| T6 | Parallel safety: the new products go through the same per-event ordering, the shared Fermitools lock and the deep-product flow as now. A bin map and a cumulative map for one checkpoint must not collide in paths or records. |

## Tests
- All existing tests pass (790 at P2). Run `engine/tests code/tests` with `RUBINLAT_FGL` unset once and set three
  times, using the same free-disk adjustment.
- New tests named T1–T6 fail on the P2 snapshot and pass after. Include:
  - a TS_g2 = 4 boundary;
  - a QC-fail bin with TS ≥ 4 (no map);
  - a quiet event reaching 1e4 s (map);
  - a triggered event (unchanged SPECTRUM schedule).

## Real-data check (Fermitools, scratch copies only; the disk has about 50 GB free, so keep this round under 5 GB)
- Replay GRB 261010A from the cached archive: the first bin (TS_g2 5.66) must now get a bin TS map. Give its
  run time, its TS at the GRB position and its peak.
- Build one quiet-event decade-mark map (any cached window) and give its run time.
- From the measured costs, estimate the extra Fermitools time this ruling adds to the live backlog. Use the copy of
  the live ledger: the number of decade-mark maps by recipe, plus an upper bound for flux-bin maps.
- One Fermitools process at a time for these checks, `nice -n 10`; other projects share the machine.

## Report
- Append a "Round P3 (TS maps)" section to `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
  - a status table T1–T6 (id, status, test, file:line);
  - the real-data results;
  - the backlog cost estimate;
  - one line saying codex built this round.
- Add a fourth top line: `ROUND P3: BUILT|PARTIAL; tests N/M (unset), N'/M' (set, worst of 3); T1–T6 done D of 6; real fits K; live ledger sha unchanged: yes|no`.
- Snapshot the worktree to `W/phase3_tsmaps_p3_worktree.tar.gz`, with a receipt; the orchestrator moves it to the
  audit folder.
- Rules as in P2: no network, no git, never the live root, the nine protected files unchanged, kill only your own
  processes, at most 8 processes.

## Also in this round
- **V-P2-01 (minor, from the P2 verification).** A daemon refused at preflight with an invalid configuration (e.g.
  workers=0) while another daemon holds `r5_daemon.lock` still replaces the shared heartbeat with
  configuration_error=true. See `engine/r5_daemon.py:294-296`, `:299-303` and
  `parallel_p2_verify/findings.json`. Fix it: a refusal that does not own the daemon lock must not touch the shared
  heartbeat; record it in `logs/daemon_refusals.jsonl`. Add a test.
- **Process cap.** Up to 10 processes, so N=8 workers plus a coordinator and resource tracker fit.
- **Git.** The suite's disposable toy repositories under its own temporary directories are allowed, as in earlier
  rounds. No git operation on W or its index.
