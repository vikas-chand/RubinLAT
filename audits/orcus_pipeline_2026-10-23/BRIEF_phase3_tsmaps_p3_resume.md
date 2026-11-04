# Addendum: resume round P3 (2026-11-04)

Read `BRIEF_phase3_tsmaps_p3.md` (this folder) and the "Round P3 (TS maps)" section of
`W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`. The first P3 session stopped correctly at the T5 gate. Its
partial snapshot and its receipt with all 1292 plan comparisons are now in this folder as
`phase3_tsmaps_p3_partial_worktree.tar.gz` and `phase3_tsmaps_p3_partial_receipt.json`.

## Decision on the baseline (orchestrator, applying existing PI rulings)
- **Why the plans differ.** The 1292 waiting plans were stored by `schedule --live` on 2026-10-26. The recipe fields
  that differ in P2 implement later PI rulings, recorded in the spec's rulings section and in REPORT_phase3 rounds
  9–13:
  - the Sun cut of 25° for MEDIUM and **extended to LONG** (2026-10-26; SHORT stays flag-only);
  - `moon_flag_deg` 15, flag only (2026-10-27);
  - a free parameter within 1σ of a limit counts as at-bound, in addition to the 0.1% tolerance (2026-10-27);
  - the neighbour-flare warning for MEDIUM and LONG, warning only, nuisances frozen (2026-10-27).
- **The migration is authorized.** `replan()` before measurement is the intended path that applies those rulings.
  None of the 1292 items has been measured, so no measurement is invalidated. Report the migration as such, with the
  per-recipe counts you already have.
- **The new T5 baseline** is the plans as unmodified P2 `replan()` reconstructs them. P3 must:
  - leave those P2-reconstructed plan fingerprints unchanged, unless POSITION scheduling must enter the plan. In that
    case explain exactly which field and why, and keep measurement windows, recipes and settings identical;
  - cause zero measurement reruns.
  - Report counts by recipe against this baseline.

## Then
Carry out the whole P3 brief (T1–T6, V-P2-01, tests, real-data check, backlog cost estimate, report section, snapshot)
with the limits stated there and its "Also in this round" section (up to 10 processes; the suite's toy git
repositories allowed). Replace the P3 top line and the P3 section's status with the resumed results, and keep the
stopped first attempt as a dated sub-section. Do not delete it.
