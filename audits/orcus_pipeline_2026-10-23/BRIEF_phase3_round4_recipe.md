# Brief, phase 3 round 4: the frozen-nuisance recipe for windows from 1e5 s to 30 d (PI ruling 2026-10-26)

Same worktree and rules as rounds 1–3:
/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline. Start only after round 3 is
complete, and build on it. Scratch root, no network, no commits, one Fermitools process at a time under the live
`fermitools.lock`. The live ledger sha must stay `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`.

## The ruling
The ruling is at the end of `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`
("PI ruling on the R5 LONG recipe").

| Window duration | Recipe | Settings |
|---|---|---|
| ≤ 1e5 s | SHORT | GRB-r3, as now |
| 1e5 s < duration ≤ 2592000 s (30 d) | **new MEDIUM recipe** | below |
| > 2592000 s | LONG | SN-r3, as now; still NOT_VALIDATED |

The MEDIUM recipe takes `PROFILE_SN_R3` unchanged, except:
- `gal_norm = 1.0` and `iso_norm = 1.0`, both fixed;
- `free_radius_deg = 0.0` and `free_sources = ()`, so every 4FGL source is frozen at its catalog values.

Only the target is fitted. The SN-r3 rule that frees the index when the fixed-Γ TS is at least
`free_index_refit_ts` is unchanged.
- Give it its own name and release, e.g. `MEDIUM` / `SN-r3-frozen`.
- Stamp it `NOT_VALIDATED: frozen-nuisance recipe (PI 2026-10-26); no reference reproduction`.
- Build it in R5 code (`r5_recipes.py`, `r5_policy.py`). `profiles.py` and the other protected science files stay
  unchanged.
- QC applies to the free parameters only. A frozen nuisance can never be "at bound".

## Re-planning
Plans built under the old rule (LONG at ≤ 30 d) are revised through the round-3 recipe-change replanning
(brief item M6; report item X3, `engine/r5_state.py`). The new plan revision records both recipes. Earlier LONG
records stay in history as diagnostics. Test it.

## Provenance (lesson from round 3)
Round 3 ran its fits under execution snapshot `d83b65e1…`, then changed six R5 files afterwards. Those changes
were plumbing, but each fit should carry the code that produced it.
- Finish all code changes before the C4 fits, and run every C4 fit under the final round-4 source.
- If you must change an execution-set file after a fit, rerun the affected fits. If instead you argue a change
  cannot alter any fit input or number, list the file and show the diff hunk in the report.
- Do not modify round-3 evidence: `phase3_round3_*.json`, `pytest_phase3_round3.txt`, `replay_phase3_round3.*`
  and `RubinLAT_data/test_tmp_phase3/round3_replay/`. Put round-4 replay output under `round4_replay/`.
- An independent review of the round-3 code runs at the same time on a separate copy. Do not wait for it; its
  findings go into a later round.

## Step C4: real-fit replay (mock FSSC as before, scratch root)
- **(a)** The round-2 synthetic CCSN, SN field, T0 = 813000000: re-run the cumulative windows at 2e5, 3e5 … 8e5
  and 864000 s (8 fits, now MEDIUM).
  - Report for each: TS_g2, flux, the profile UL95, QC and the fit status.
  - Compare with the round-2 LONG diagnostics in one table.
- **(b) The 30-d boundary.** A second synthetic CCSN in the same field at T0 = 810000000 (same position and
  class, bracket < 1e3 s). Run the checkpoints at 1e6, 2e6 and 2678400 s, bin and cum.
  - The cum at 2678400 s is LONG; everything else is MEDIUM.
  - Report the same columns.
- **QC.** If any MEDIUM fit still fails QC, report why from the fit outputs. Do not change the recipe to make it
  pass.
- **Costs.** Record wall times and add MEDIUM to the measured cost model and the backlog forecast.
- **Cleanup.** The round-3 run-directory cleanup and D17 run as normal. Report the bytes per MEDIUM checkpoint
  after cleanup.

## Tests
- Recipe selection at the boundaries: exactly 1e5, 1e5 + 1, exactly 2592000 and 2592000 + 1 s.
- The MEDIUM model XML has no free nuisance.
- QC ignores frozen parameters.
- Re-planning of existing LONG ≤ 30 d plans.
- All existing tests still pass. Run `engine/tests` and `code/tests` together.

## Report
- Append a "Round 4" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- Replace its first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed; C4 MEDIUM fits K (QC PASS P); live ledger sha unchanged: yes|no`.
