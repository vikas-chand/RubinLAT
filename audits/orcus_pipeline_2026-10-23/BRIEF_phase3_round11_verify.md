# Brief, phase 3 round 11 verification (independent session)

You are verifying round 11. A different codex session built it; you did not. Try to refute its claims.

- **Worktree (W):** `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Brief:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round11.md`.
- **Report:** the "Round 11" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- **Evidence:** `W/RubinLAT_data/test_tmp_phase3/round11_replay/`.
- **Round-10 snapshot:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round10_worktree.tar.gz`. Extract it to scratch.
- **The defects being fixed** are described in `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round10_verify/` (findings R10V-1, R10V-2).

## Rules
- **Read-only:** source, tests, report, evidence, live root.
- **Write only** under `W/RubinLAT_data/test_tmp_phase3/round11_verify/`.
- No network.
- No commits to the project repository. The suite's disposable toy-repository commits are fine.
- No Fermitools runs are needed.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Independent probes.** Do not reuse round-11 probe scripts (`round11_replay/scripts/*`). Write your own probes with different FITS layouts.

## Checks
1. **R10V-1: FT2 header resolution.** Build your own FT2 probe files, including cases the builder did not test:
   - extension-only keywords and primary-only keywords;
   - a scalar MJDREF in one HDU and split MJDREFI/MJDREFF in the other;
   - RADECSYS versus RADESYS in different HDUs;
   - TIMEZERO differences;
   - `SC_POSITION` units of m versus km, or a missing unit;
   - three or more chunks where only the last disagrees.

   For each case:
   - confirm that `join_spacecraft` and the Moon geometry resolve the same effective values;
   - confirm that incompatible chunks fail before any output file exists;
   - confirm that compatible ones join.

   Confirm that native FSSC FT2 chunks still split and rejoin identically.
2. **R10V-2: warning wording.** The page and record text must match the brief's sentence exactly, for both signs. The statistic, aperture, threshold and source selection must be unchanged: compare with the round-10 snapshot on identical inputs. Check the identity, digest, FINAL and history paths for the warning.
3. **Code review** of `round11_replay/source_changes.diff` against the round-10 snapshot:
   - correctness bugs;
   - regressions in other FT2 column checks;
   - whether the nine protected files are untouched.
4. **Tests.** Run `engine/tests code/tests` in a clean shell with `RUBINLAT_FGL` unset and then set. Run the new round-11 tests on the round-10 copy: defect cases should fail and compatibility controls should pass.
5. **Report audit.** Trace every number in the Round 11 section to an artifact.

## Output
Write to `W/RubinLAT_data/test_tmp_phase3/round11_verify/`:
- **`VERIFY_round11.md`**, at most about one page:
  - first line: `VERIFY: CONFIRMED|CONFIRMED_WITH_FINDINGS|REFUTED; findings N (blocking B); live ledger sha unchanged: yes|no`;
  - a findings table with columns id, severity, claim, evidence, file:line.
- **`findings.json`**.
- **`scripts/`**.
- **`WORK_STATE.txt`**.
