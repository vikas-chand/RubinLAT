# Brief, phase 3 round 10: PI rulings after the round-9 verification, and its fixes

Same worktree and rules as rounds 1–9:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Starting point.** Round 9 is complete ("Round 9" section of `REPORT_phase3.md`; snapshot `phase3_round9_worktree.tar.gz`, sha prefix `bce0c50c76ea0508`). Build on it.
- **Inputs from the independent verification:**
  - `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify/VERIFY_round9.md`;
  - `findings.json` and the outputs beside it (findings R9V-1 to R9V-3).
- **Isolation.**
  - Scratch root and no network.
  - No commits to the project repository. The suite's own disposable toy-repository commits in temp directories are fine.
  - Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- **Fermitools:** one process at a time, under the live `fermitools.lock`, in activated threeML.
- **Ledger:** the live sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Evidence:**
  - Do not modify evidence from earlier rounds, including the text of earlier report sections.
  - Put output under `round10_replay/`.
  - Finish code changes before the real fits, and run every fit under the final source.
- **Protected files.** Do not change the nine protected science files. Where a fix touches their behaviour, implement it in the R5 layer and say how.

## Background (verification result)
The round-9 Sun "threshold" was confounded by time:
- **The jump:** the inner 5° rate at the blank position rose 24±3% on 15 June 2026, with the Sun about 99° away.
- **The cause:** neighbours flared, not the Sun. Above 1 GeV, 3C 273 (about 6.5° away) brightened ×2.3 and MG1 J123931+0443 (about 4.8° away) ×3.9.
- **Residual maps:** the excess sits on those sources, not on the Sun-facing side.
- **The frozen MEDIUM model** holds all 4FGL sources at catalog values and cannot follow such flares.

## PI rulings (2026-10-27)
| id | ruling | what must hold after this round |
|---|---|---|
| P4 | Sun cut stays at 25° | No change to `sun_cut_deg`. In the Round 10 section, mark the round-9 open item "Sun threshold: measured" as corrected: the measurement was confounded by neighbour flares (R9V-1), and the PI kept 25° on 2026-10-27 as a conservative value that was not measured. |
| P5 | Moon flag at 15°, no cut | `moon_flag_deg` defaults to 15 (the ROI radius), set by the PI on 2026-10-27 and no longer provisional. There is no Moon cut. The change takes the bounded P3 path like any settings change. |
| P6 | 1σ at-bound QC | A free parameter also counts as at-bound when it is within 1× its fitted error of a limit, in addition to the existing 0.1% relative tolerance. Keep the target-Prefactor lower-bound exemption (the upper-limit case). The record shows which rule fired. It applies to every recipe's fit QC, including the free-index refit, and takes the bounded P3 path. |
| P7 | Neighbour-flare warning, fits unchanged | MEDIUM and LONG warn when a nearby catalog source is off its catalog flux. Details below. Nuisances stay frozen and the likelihood is unchanged. |

### P6 details
- **Unreliable errors.** When the fitted error is missing, not finite or zero, treat the parameter as at-bound if any QC rule would otherwise need the error. Explain the choice.
- **Re-scoring past fits.** Re-score every real fit stored from rounds 4–9 with the new rule, using the saved value, error and limits, with no refitting. Report how many QC verdicts change, by recipe. Expect the round-9 freed-diffuse diagnostics near the isotropic floor to flip. Those are diagnostics, not recipe fits; report them separately.

### P7 details
- **Which sources.** 4FGL sources within 5° of the target whose catalog `Flux1000` is above the catalog median, plus any source flagged variable in the catalog's own variability test. Read the threshold from the catalog version in use and cite it.
- **What to compare.**
  - Observed counts against frozen-model predicted counts, in a PSF-appropriate aperture around each source. For example, at least 1 GeV within 1°, taken from the fitted model cube in-process with no extra Fermitools run.
  - Choose and justify the energy cut and radius.
  - Only use apertures that lie inside the fitted region. Report sources skipped for that reason.
- **When to warn.** Either direction, when |obs − pred| exceeds 3σ, using a Poisson significance appropriate for small counts.
- **What the page says:** "Catalog source NAME (D° from the target) is N σ brighter|fainter than its catalog flux in this window; the frozen background model does not follow its variability."
- **Records and identity.** Per-source values go into the record. The check goes through FINAL recomputation and the identity and digest paths, like the Sun and Moon diagnostics.
- **SHORT** has no catalog sources in its model. Leave it out, and add the gap to the open list.

### Real-data checks (P7)
Use the SN_field archive and the real MEDIUM recipe at 864000 s:
1. **Round-6 MEDIUM target** (RA 189.885406494141, Dec 4.72840023040771), about 3.7° from 3C 273:
   - one window in April 2026, before the June jump;
   - one window that starts in late June 2026, during the 3C 273 flare;
   - one window in August–September 2026.
2. **Round-9 blank position** (RA 186.95, Dec 8.5): one April window and one late-September window. MG1 J123931+0443 is the candidate there.

Report every source considered, with its aperture counts, prediction, significance and warning, for each window.
- Does the warning fire where the verification saw flares, and stay quiet in April?
- Would it have caught the round-9 problem? 3C 273 is about 6.5° from the blank position, outside the 5° rule.

Give fit counts and wall times.

## Required fixes from the verification
Each fix needs a regression test named after its id. The test must fail on the round-9 snapshot and pass after.

| # | What must hold after the fix |
|---|---|
| R9V-3 | Before FT2 chunks are joined (`engine/r5_data.py` `join_spacecraft`), the effective geometry and time metadata must agree across chunks: EQUINOX/RADESYS, TIMESYS/TIMEREF/MJDREF/TIMEUNIT, and the `SC_POSITION` unit. A mismatch fails with a clear error and no joined file is written. Native FSSC files must still pass. |
| R9V-2 | Covered by P6, plus a test using the round-9 near-floor values (isotropic 0.01002 with its error) that fails today and passes after. |
| R9V-1 | Covered by P4's report correction. |

## Live-state interplay
- Copy the live root (ledger plus state) to scratch.
- Show what rounds 9–10 do to the 1292 scheduled checkpoints:
  - checkpoints with no record are not turned into reruns;
  - new settings (Moon flag 15°, P6, P7) are picked up when a checkpoint is claimed;
  - nothing else changes.
- Give counts by recipe.

## Tests
- All existing tests pass. Run `engine/tests` and `code/tests` together, with `RUBINLAT_FGL` unset and then set.
- New tests are named after P5, P6, P7 and R9V-3. They must fail on the round-9 snapshot and pass after.

## Report
- Append a "Round 10" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` containing:
  - a status table with columns id, status, test, file:line, covering P4–P7 and R9V-1 to R9V-3;
  - a "Corrections to round 9" subsection;
  - the P6 re-scoring counts;
  - the P7 real-data table;
  - the live-state interplay counts.
- In the open list:
  - mark "moon_flag_deg provisional 10°" decided (PI, 2026-10-27: 15°);
  - mark "Moon cut" decided (PI, 2026-10-27: no cut; revisit with an ecliptic field);
  - add "SHORT neighbour-flare check" and "Sun threshold: unmeasured (confounded); a measurement needs independent fields or seasons";
  - keep SUN_TEMPLATE.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set); round-10 items done D of 7; real fits K; live ledger sha unchanged: yes|no`.
- Regenerate the live footprint table on copies of the current live root, as in round 9.
