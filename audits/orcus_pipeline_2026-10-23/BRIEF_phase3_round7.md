# Brief, phase 3 round 7: four fixes from Claude's round-6 verification

Same worktree and rules as rounds 1–6:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 6 is complete ("Round 6" section of `REPORT_phase3.md`; snapshot `phase3_round6_worktree.tar.gz`, sha prefix
  `fa7b8c9c1148676643b0413c7de4cd7147945954`). Build on it.
- Scratch root, no network, no commits.
- One Fermitools process at a time, under the live `fermitools.lock`. No real fits should be needed this round.
- The live ledger sha must stay `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- Do not modify evidence from earlier rounds. Put output under `round7_replay/`.

## Inputs
- `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round6_verify.json`, findings
  R6-1 to R6-5.
- Repro scripts in `claude_phase3_round6_verify/review_repros/` beside it.
  - They import `engine` from a scratch copy of the round-6 source. Re-point them at a copy of this worktree.
  - Confirm each defect before fixing it.

## Required fixes
Each fix needs a regression test named after its id, built from the repro. The test must fail on the round-6
snapshot and pass after the fix.

| # | What must hold after the fix |
|---|---|
| R6-1 | A checkpoint whose cum outcome is `excluded_sun` counts as complete for cleanup, exactly as `no_exposure` does. This applies both directly and when a bin is carried from such a cum (`engine/r5_safety.py:126,129`). Once it is FINAL and closed, its non-latest acquisitions and the heavy files of its run directory are reclaimed like any other closed item's. |
| R6-2 | `refresh_code` queues a P3 rerun only when the current record belongs to the item's current anchor revision and its `dep_set_sha` or recipe settings differ from today's. An item that `reconcile` has just reset for a new anchor revision (moved or timing) keeps the `retry_at`, `rerun_pending=0` and claim priority that reconcile gave it, as in round 5. The repros in `review_repros/sunlens/r2_*`, `r3_*` and `review_repros/skeptic_reanchor/` must show round-5 behaviour for re-anchored items. A policy or recipe change on an unchanged anchor must still rerun through the bounded path. |
| R6-3 | When a fit fails QC, the page masks TS_free, Γ and Γ error the same way it already masks TS_g2, flux and UL95. This applies to the free-index refit of MEDIUM and LONG alike. The record keeps the raw values. |
| R6-4 | The suite result does not depend on the shell. Pin the catalog for tests, e.g. through the autouse fixture in `engine/tests/conftest.py`, so `engine/tests code/tests` give the same counts with `RUBINLAT_FGL` unset and set. Keep at least one test that checks the missing-catalog exit 78. Run the suite both ways and report both counts. |

## Disposition required
R6-5: adding the recipe to the science digest makes `propagate_delivery` requeue every done round-5 checkpoint of an
event as `delivery_changed` in one call. This bypasses the bounded P3 path and records the wrong reason. The live root
has no R5 records yet, so today this only matters for future digest-formula changes. Either:
- fix it, so that a digest-formula or code change is never classified as a delivery change and always goes through
  `refresh_code`'s bound; or
- reject it in one line with evidence.

## Report
- Append a "Round 7" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with a table of R6-1 to R6-5.
  Columns: id, status, test name or rejection evidence, file:line.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set); round-7 items done D of 5; live ledger sha unchanged: yes|no`.
- Regenerate the live footprint table for the three live commands on copied roots, as in round 6.
