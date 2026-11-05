# Brief, phase 3 round 10 verification (independent session)

You are verifying round 10. A different codex session built it; you did not. Try to refute its claims.

- **Worktree (W):** `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Round-10 brief:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round10.md`.
- **Report:** the "Round 10" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`, from line 1431.
- **Evidence:** `W/RubinLAT_data/test_tmp_phase3/round10_replay/`.
- **Round-9 snapshot:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round9_worktree.tar.gz`, sha prefix `bce0c50c76ea0508`. Extract it to scratch.
- **Known and accepted:** the brief's late-September blank-position window is fully removed by the 25° Sun cut. That is a brief error, not a defect. Do not report it as a finding.

## Rules
- **Read-only:** source, tests, report, round-10 and earlier evidence, the live root.
- **Write only** under `W/RubinLAT_data/test_tmp_phase3/round10_verify/`.
- No network.
- No commits to the project repository. The suite's disposable toy-repository commits in temp directories are fine.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Fermitools:** one process at a time, under the live `fermitools.lock`, in activated threeML, on scratch copies only. Keep the total under about 1 hour. No new fits are expected.
- **Different primitives.** Do not import or run round-10 scripts (`replay*.py`, `rescore.py`, `validate_artifacts.py`, `interplay.py`, `footprint.py`) to compute anything. Read them, then check with a different primitive. Round 10's own validation used Cartesian cross/dot angles and 13×13 quadrature; use something else. This follows the FALSE CORROBORATION note in `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`.

## V1: P7 numbers
- For every row of the P7 real-data table and the historical round-9 table, recompute from the saved model cubes and selected photons:
  - the ≥1 GeV observed counts within 1°;
  - the predicted counts;
  - the signed σ.
- Use your own aperture geometry and your own Poisson-tail-to-σ conversion.
- Confirm that the source selection matches the rule: within 5°, and `Flux1000` above the median or `Variability_Index` above `VARMIN`, read from `gll_psc_v35.fit`.
- Confirm the skip reasons, in particular "aperture outside fitted region".
- Confirm that the evaluator neither changes fit outputs nor modifies model files: `model_g2.xml` sha before and after.

## V2: P6 re-scoring census
- Re-score the saved QC records of rounds 4–9 yourself, from the raw JSON, under the rule "0.1% relative OR within 1σ; target-Prefactor lower bound exempt; unreliable error fails closed".
- Reproduce the table: SHORT 54/0 changed, MEDIUM 35/0, LONG 5/1, diffuse diagnostics 14/11.
- Look for real fits the census missed or double-counted.
- Check that fail-closed does not wrongly fail a legitimate non-detection, where the target Prefactor sits at 0 with a valid error.

## V3: code review
Review `round10_replay/source_changes.diff` against the round-9 snapshot, focusing on:
- `engine/r5_qc.py`, `engine/r5_neighbours.py`, the FT2 join in `engine/r5_data.py`, `engine/r5_policy.py`, and the runner and render changes;
- that the nine protected science files are untouched;
- the identity and digest paths, and FINAL recomputation of the P7 values;
- that cleanup keeps the P7 inputs;
- that SHORT is excluded from P7;
- that the Moon default is 15° with no cut;
- that `sun_cut_deg` is unchanged.

Run `engine/tests code/tests` in a clean shell with `RUBINLAT_FGL` unset and then set. Run the 40 new tests against the round-9 copy; they should all fail there.

## V4: live-state interplay
- On your own fresh copy of the live root, check the claim that the 1292 checkpoints get zero reruns and pick up their settings on claim.
- Check the counts by recipe.
- Check that only Moon, P6 and P7 settings change relative to round-9 plans.
- Check the claim that the live ledger sha is unchanged.

## V5: report audit
- Trace every number in the Round 10 section to an artifact.
- Flag overstatement, in particular:
  - "would have raised a limited caution";
  - "6 of 7 done";
  - the description of the P7 warning as measuring a source's flux.

## Output
Write to `W/RubinLAT_data/test_tmp_phase3/round10_verify/`:
- **`VERIFY_round10.md`**, at most about two pages:
  - first line: `VERIFY: CONFIRMED|CONFIRMED_WITH_FINDINGS|REFUTED; findings N (blocking B); live ledger sha unchanged: yes|no`;
  - a findings table with columns id, severity, claim, evidence, file:line.
- **`findings.json`**.
- **`scripts/`**.
- **Outputs**, each referenced from `VERIFY_round10.md`.
- **`WORK_STATE.txt`**, kept current.
