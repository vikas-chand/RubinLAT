# Brief, phase 3: EBL study verification (independent session)

You are verifying the EBL study. A different codex session wrote it; you did not. Try to refute its claims.

- **Worktree (W):** `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Study brief:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_ebl_study.md`.
- **Study:** `W/RubinLAT_data/test_tmp_phase3/ebl_study/EBL_STUDY.md` with `outputs/`, `figures/`, `scripts/`.

## Rules
- **Read-only:** source, tests, report, all earlier evidence including `ebl_study/`, the live root.
- **Write only** under `W/RubinLAT_data/test_tmp_phase3/ebl_verify/`.
- No network. No commits.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Fermitools:** one process at a time, under the live `fermitools.lock`, in activated threeML, on scratch copies only.
  Keep the total under about 45 minutes.
- **Concurrency:** a separate codex session (round 13) is changing `engine/fssc_probe.py`, tests and the report in the
  same worktree, writing evidence under `round13_replay/`. Leave those alone and exclude them from your preservation checks.
- **Different primitives.** Do not import or run the study's scripts to compute anything. Read them, then check with a
  different primitive. The study used Fermitools `EblAtten` and `ebltable` for τ and pyLikelihood fits for the bias.
  - **τ:** read the model tables themselves and interpolate with your own code.
  - **Bias:** fold the saved exposure and response with your own numerical integration. Then do an independent
    likelihood check with your own Poisson likelihood on the saved counts and model cubes, where they exist.

This follows the FALSE CORROBORATION note in `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`.

## Checks
1. **E1.** Confirm that no fitted or reported quantity includes absorption. List every place that reports an energy
   flux (the R4 products in `engine/product_*.py` do) as well as the photon flux.
2. **E2.** Reproduce the τ = 1 energies for Domínguez 2011 and Gilmore 2012 at the z grid.
3. **E3.** Reproduce:
   - the photon-flux and upper-limit bias at z = 1, 2 and 4 for Γ = 2 in both windows;
   - the maximum over the study's Γ range;
   - the energy-flux thresholds (5% at z ≈ 1.18 Domínguez and 0.84 Gilmore).

   Check that the "observed versus intrinsic" sign conventions are stated correctly.
4. **E3b.**
   - Check the fine-bin points in `figures/spectra_with_fine_bins.png` against `outputs/*_spectrum_points.json`.
   - Check the binning rule (4 per decade, merged to at least 3 predicted target counts).
   - Check the TS < 4 upper limit.
   - Check the summed 2ΔlnL values and the counts above 10 GeV within 1°.
   - Check that GRB 090902B z = 1.822 comes from local material.
5. **E4.** Recount redshifts among the 48 active events on your own copy of the live state.
6. **E5.** Check the stated implementation facts:
   - the `EblAtten::PowerLaw2` parameter names;
   - the protected kernel's expectation of `Prefactor`;
   - that reconciliation ignores a redshift change.
7. **Overstatement.** Flag any, in particular the claim that the 5% threshold is "not reached through z = 4" when it
   rests on two windows.

## Output
Write to `W/RubinLAT_data/test_tmp_phase3/ebl_verify/`:
- **`VERIFY_ebl.md`**, at most about two pages:
  - first line: `VERIFY: CONFIRMED|CONFIRMED_WITH_FINDINGS|REFUTED; findings N (blocking B); live ledger sha unchanged: yes|no`;
  - a findings table with columns id, severity, claim, evidence, file:line.
- **`findings.json`**.
- **`scripts/`**.
- **Outputs**, each referenced from `VERIFY_ebl.md`.
- **`WORK_STATE.txt`**, kept current.
