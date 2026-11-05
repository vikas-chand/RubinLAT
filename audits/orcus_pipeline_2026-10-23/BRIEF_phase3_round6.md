# Brief, phase 3 round 6: live-config fix, two policy fixes, two PI rulings

Same worktree and rules as rounds 1–5:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 5 is complete ("Round 5" section of `REPORT_phase3.md`; snapshot `phase3_round5_worktree.tar.gz`, sha
  prefix `5f082bf3caddd99e`). Build on it.
- Scratch root, no network, no commits.
- One Fermitools process at a time, under the live `fermitools.lock`.
- The live ledger sha must stay `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- The round-4 provenance rule applies: finish code changes before the real fits, and run every fit under the final
  source.
- Do not modify round-3, round-4 or round-5 evidence. Put replay output under `round6_replay/`.

## Inputs
- Claude's round-5 verification: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round5_verify.json`
  and the scripts and outputs in `claude_phase3_round5_verify/` beside it (findings R5-1 to R5-5).
- PI rulings of 2026-10-26, quoted under P1 and P2 below.
- The bug catalogue `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`, entry B-39 (Sun goes
  first in any astropy separation).

## Required: fixes from the round-5 verification
Each fix needs a regression test named after its id. The test must fail on the round-5 snapshot and pass after the fix.

| # | What must hold after the fix |
|---|---|
| R5-1 | The live configuration names the 4FGL catalog explicitly. Add `RUBINLAT_FGL=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit` to `ops/org.rubinlat.daemon.plist` (do not load the plist) and to the "Exact live commands" block of the report. `schedule --live` and `daemon --live` validate at startup that the resolved catalog exists and is a readable FITS file. If not, they exit 78 with a `configuration_error` heartbeat. Today the live root has no `catalogs/` directory, so the default path fails and the SN-channel MEDIUM/LONG preparation would fail on the first such window. |
| R5-2 | Saving the policy file never writes a value that came from a code default. `state/r5_policies.json` holds only values that a person set (CLI, environment or an earlier explicit save). Changing a default in code changes the merged view on the next cycle. The live root has no `r5_policies.json` yet, so no migration is needed. Still, a file written by round-5 code must be read safely: values equal to round-5 defaults are treated as explicit, and the report says so. |
| R5-3 | The runner uses the same merged policy view as the daemon cycle, with CLI-explicit values first, then the environment, then the saved file, then the code defaults. A `sun_flag_deg` given on the command line reaches the record. Today `engine/r5_runner.py:215` re-reads with `policy_config(self.data, persist=False)` and drops the CLI value. The same applies to the new `sun_cut_deg` key. |

## Required: PI ruling P1, Sun time cut (MEDIUM), template later
Ruling: "Cut now, template later". Drop the times when the Sun is within 25° of the target and keep the flag.
A window that loses all its time is reported as "excluded: Sun", with no upper limit. A solar template comes in a
later round, once the FSSC is back and the solar profile file is available.

- **Policy:** add the key `sun_cut_deg`, default 25, applied to MEDIUM only. SHORT and LONG keep the flag and get no
  cut; extending the cut to them is an open PI question. Validate the key like `sun_flag_deg`.
- **Cut:** use the FT2 `RA_SUN`/`DEC_SUN` columns relative to the target position, inside the gtmktime filter. For
  example, add `&& ANGSEP(RA_SUN,DEC_SUN,<ra>,<dec>)><sun_cut_deg>` to the existing filter, so the events, GTIs,
  livetime cube and exposure all follow from one selection.
  - Confirm that the expression is supported by running it.
  - Cross-check it with a different primitive. Recompute the separation of every FT2 row with your own numpy
    spherical formula, and check that gtmktime keeps exactly the rows the numpy check keeps. A disagreement is
    allowed only for rows within 1e-6° of the threshold. Report the counts.
- **Records and page:**
  - Keep `sun_min_deg`, `sun_mean_deg` and the flag. Compute them over the good time before the cut, so the page
    still shows how close the Sun came.
  - Add `sun_cut_deg`, `sun_cut_livetime_s` (in-view livetime removed by the cut) and `sun_cut_fraction`.
  - When the cut removes time, the page says: "Times with the Sun within N° of the target were removed (X% of the
    window's good time)."
  - When the cut removes all in-view livetime, set the outcome to `excluded_sun`, with no TS, flux or upper limit.
    Keep it distinct from `no_exposure`.
  - Recompute everything at FINAL.
- **Identity:** the recipe change must take the same bounded P3 path as any science-code change. Each record shows
  the recipe settings it used.
- **Real-data positive control.** No round-5 replay window came within 25° of the Sun (minimum 30.9°), so a cut on
  that replay removes nothing and proves nothing. Bug B-39's FXT case was vacuous in exactly this way. Build the
  control on a scratch root from the SN_field archive and a MEDIUM window:
  - Copy the window's FT2 and overwrite `RA_SUN`/`DEC_SUN` on a chosen block of in-view rows so the Sun sits about
    10° from the target. Leave all other columns untouched.
  - Run the real recipe with and without the edit.
  - Report:
    - the rows edited, with their MET range;
    - the in-view livetime removed (it must equal the prorated in-view livetime of those rows);
    - the photons removed (they must equal the FT1 events inside those rows' times that pass the other cuts);
    - the exposure change;
    - both fit results.
  - Also run one window where every in-view row is edited, and show `excluded_sun`.
  - Give fit counts and wall times.
- **Deferred, record only:** a `SUN_TEMPLATE` item in the open list. Fermitools in the threeML environment has
  `gtltcubesun`, `gtexpcubesun`, `gtexphpsun` and `gtsuntemp`. `gtsuntemp` needs a solar intensity profile file;
  its help names `solar_profile_v2r0.fits`. That file is not on this machine. Do not fetch it, since there is no
  network.

## Required: PI ruling P2, LONG refits the index on the same rule as MEDIUM
Ruling: "Same rule as MEDIUM". LONG also frees the index when TS ≥ 10.

- Today the refit is gated on `window['recipe']['name']=='MEDIUM'` (`engine/r5_recipes.py:119`). Apply the same
  `free_index_refit_ts` threshold (10) to LONG, with the same isolation as R4-1:
  - the refit goes to `index_refit/`;
  - the Γ=2 `model_g2.xml` sha256 is unchanged before and after;
  - `model_free.xml` is copied into the run directory;
  - the page shows TS_free, Γ and its error.
- The protected kernel stays unchanged.
- **Real data.** Exercise it with a real LONG fit where TS_g2 ≥ 10, if any scratch archive covers a window longer than
  2592000 s. Report:
  - TS_g2 and TS_free;
  - Γ and its error;
  - both shas;
  - the fraction of the ROI that falls outside the archive circle.
  
  If no archive covers such a window, say so and give the archive's time span. Then cover LONG with a test that
  runs the real adapter around a stub kernel.

## Tests
- All existing tests pass. Run `engine/tests` and `code/tests` together.
- New regression tests are named after R5-1, R5-2, R5-3, P1 and P2.

## Report
- Append a "Round 6" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- Include a table of R5-1, R5-2, R5-3, P1 and P2. Columns: id, status, test name, file:line.
- Give the P1 positive-control numbers, the gtmktime-vs-numpy row counts, and the P2 numbers or the reason they are
  missing.
- Update the "Exact live commands" block so it exports `RUBINLAT_FGL`.
- In the open-items list:
  - mark the Sun ruling and the LONG ruling as decided (PI, 2026-10-26);
  - add "extend the Sun cut to SHORT/LONG?" and `SUN_TEMPLATE`;
  - record "AWS weekly-file fallback: not now (PI, 2026-10-26)".
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed; round-6 items done D of 5; real fits K; live ledger sha unchanged: yes|no`.
- Regenerate the live footprint table for the three live commands on copied roots, as in rounds 3 and 5.
