# Brief, phase 3: EBL absorption study (read-only on source)

The PI asked whether the pipeline includes an absorption model, meaning attenuation of the target's gamma rays by the
extragalactic background light (EBL). Find out, measure what it would change, and set out options. Do not implement.

- **Worktree (W):** `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Write only** under `W/RubinLAT_data/test_tmp_phase3/ebl_study/`.
- **Read-only:** source, tests, report, earlier evidence, the live root.
- **Concurrency:** a separate codex session (round 12) is working in the same worktree right now. Do not touch its
  files (`round12_replay/`, the report, `code/tests/test_store_scheduler.py`, any new probe code), and do not run the
  full test suite.
- No network. No commits.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Fermitools:** one process at a time, under the live `fermitools.lock`, in activated threeML, on scratch copies only.
  Spectral-function evaluation, a few refits of saved windows and the E3b bin fits; keep the total under about
  90 minutes.
- A first attempt at this brief was stopped after a few minutes to add E3b. Its notes are in `ebl_study/`; reuse or
  replace them.

## Claude's quick reading (confirm or refute it from your own reading)
- No EBL, absorption or opacity term appears anywhere in `engine/`, `code/`, `ops/` or `skills/`.
- The target spectrum is a plain `PowerLaw` (`engine/prep.py:53`, `:71`). The R5 band is 100 MeV–100 GeV
  (`engine/r5_policy.py:173`).
- The Orcus redshift is read and stored (`engine/orcus.py:175`, `engine/connector.py:67`) but not used in any fit.

## E1: current state
For SHORT, MEDIUM, LONG, the free-index refit, the upper-limit path and the reported fluxes, state with file:line
whether the target spectrum includes absorption, and what the reported flux therefore means (observed, not intrinsic).
Say whether any of this lies in the nine protected science files.

## E2: optical depth
- Compute τ(E, z) for E from 0.1 to 100 GeV and z in {0.03, 0.1, 0.3, 0.5, 1, 2, 3, 4}, for at least two EBL models
  available locally (for example Domínguez et al. 2011 and Saldana-Lopez et al. 2021, or whatever is installed).
- **Different primitives:** evaluate with two independent implementations, for example Fermitools `EblAtten::`
  spectra and astromodels or `ebltable`, if present. Report their agreement. If only one is available, say so.
- Give the energy where τ = 1 for each z, a table and one figure. Use the figure style in
  `~/Desktop/Projects/reference_general_figure_style.md`.

## E3: impact on pipeline outputs
- Use the exposure and response of saved real windows from earlier rounds: one SHORT window and one MEDIUM window.
- For a target power law with index 2.0, and over the range of fitted indices seen in earlier rounds, at the E2 redshift
  grid, compute:
  - the fraction of expected target counts removed in each recipe's band;
  - the bias in the reported 0.1–100 GeV flux and upper limit when absorption is ignored (observed versus intrinsic);
  - the shift in the fitted index.
- Find the redshift above which ignoring absorption changes the flux or upper limit by more than 5%, and above which the
  change exceeds the typical statistical error in the earlier-round fits.
- If you refit any saved window with an `EblAtten` target to check, give the fit count and wall time.

## E3b: spectrum with fine energy bins overlaid (PI request, 2026-10-27)
- For saved real windows, plot the fitted target spectrum (E²dN/dE) with flux points in fine energy bins overlaid, and
  draw the model both without and with EBL absorption on the same axes.
- **Bins:** choose and justify the binning, for example about 4–5 per decade across 0.1–100 GeV, merged where a bin has
  too few counts. Each bin is a likelihood fit with the window's own background model (frozen as the recipe freezes it)
  and the target index fixed at the window's fitted value. Use a 95% upper limit where TS < 4, by the recipe's
  upper-limit method.
- **Windows:** one SHORT and one MEDIUM, with the target detected if any saved window has a detection. Also do a bright
  catalog source with a known redshift in a saved field, for example 3C 273 (z ≈ 0.158; confirm the value from local
  material or flag it), as a check where the signal is strong.
- **Redshift:** the event's own if known; otherwise draw the absorbed model at z = 0.5, 1 and 2 and say so.
- Say whether the fine bins can tell absorbed from unabsorbed in each window: compare the two models' likelihoods
  and state the high-energy counts available.
- Fermitools budget for this round rises to about 90 minutes in total, still one process at a time.

## E4: live events with redshift
On a scratch copy of the live state, count how many of the 48 active events have an Orcus redshift, by class, with
values and `redshift_origin`. Read-only.

## E5: options for the PI (do not implement)
Give the cost and consequences of each option:
- (a) no change, but label every flux and upper limit "observed, not EBL-corrected";
- (b) an `EblAtten` target when the redshift is known, plain when unknown;
- (c) keep the observed fit and add an intrinsic-flux conversion as a derived quantity.

For each option, cover:
- the default EBL model and why;
- whether it must sit in the R5 layer because the protected files cannot change;
- how the redshift enters the science identity and digest;
- what happens when Orcus later adds or changes a redshift;
- whether the frozen 4FGL backgrounds need anything. Their catalog spectra are fitted to observed data; confirm this
  from local material or flag it as unverified.

## Output
- **`EBL_STUDY.md`**, at most about two pages, first line:
  `EBL: PRESENT|ABSENT; flux bias >5% above z = Z (SHORT) and Z' (MEDIUM); live events with redshift N of 48; live ledger sha unchanged: yes|no`.
- **`scripts/`**, **`figures/`**, **`outputs/`**, each referenced from `EBL_STUDY.md`.
- **`WORK_STATE.txt`**, kept current.
