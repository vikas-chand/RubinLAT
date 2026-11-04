# Brief, phase 3 round 11: two fixes from the round-10 verification

Same worktree and rules as rounds 1–10:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 10 is complete ("Round 10" section of `REPORT_phase3.md`; snapshot `phase3_round10_worktree.tar.gz`, sha prefix
  `1d224af4d2489c37`). Build on it.
- Inputs: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round10_verify/VERIFY_round10.md`,
  `findings.json`, `code_probes.json` and `scripts/code_probes.py` beside it (findings R10V-1, R10V-2). Confirm each defect
  before fixing it.
- Scratch root, no network. No commits to the project repository; the suite's disposable toy-repository commits are fine.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- Do not change the nine protected science files, earlier evidence or earlier report text. Output goes under
  `round11_replay/`. No real fits are needed.

## Required fixes
Each fix needs a regression test named after its id that fails on the round-10 snapshot and passes after.

| # | What must hold after the fix |
|---|---|
| R10V-1 | FT2 geometry and time metadata resolve in the extension first, then fall back to the primary header, for every keyword family: MJDREF scalar versus MJDREFI/MJDREFF, EQUINOX, RADESYS/RADECSYS, TIMESYS, TIMEREF, TIMEUNIT, TIMEZERO and the `SC_POSITION` unit. Contradictory encodings in the same scope (for example, an extension MJDREF scalar that disagrees with its own MJDREFI+MJDREFF) are rejected. The verifier's two probes must behave correctly: chunks whose extension epochs differ (51910.25 and 51911.25) are rejected even when their primary scalars agree, and chunks whose extension epochs agree are accepted even when their primary scalars differ. Native FSSC chunks still split and rejoin identically. The same resolver serves `join_spacecraft` and the Moon geometry. |
| R10V-2 | The neighbour warning describes what it measures. Page and record text: "Counts around catalog source NAME (D° from the target) are N σ above\|below the frozen-model prediction in this window; variability of that source is a likely cause, and the frozen background model does not follow it." Rename record fields only if needed; if a field is renamed, carry both through the identity path consistently. The statistic, aperture and threshold stay the same. |

## Tests
- All existing tests pass. Run `engine/tests code/tests` together with `RUBINLAT_FGL` unset and set.
- New tests are named after R10V-1 and R10V-2.

## Report
- Append a "Round 11" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
  - a table of R10V-1 and R10V-2 (id, status, test, file:line);
  - the corrected R9V-3 status. Round 10 claimed R9V-3 done; mark it done now only if R10V-1 is fixed.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set); round-11 items done D of 2; live ledger sha unchanged: yes|no`.
