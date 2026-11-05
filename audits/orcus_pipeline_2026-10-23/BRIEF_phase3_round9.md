# Brief, phase 3 round 9: measure the Sun threshold, add a Moon flag

Same worktree and rules as rounds 1–8:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 8 is complete ("Round 8" section of `REPORT_phase3.md`; snapshot `phase3_round8_worktree.tar.gz`, sha prefix
  `eb659119f31df034`). Build on it.
- Scratch root, no network, no commits.
- One Fermitools process at a time, under the live `fermitools.lock`.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- Do not modify evidence from earlier rounds. Put output under `round9_replay/`.
- Finish code changes before the real fits, and run every fit under the final source.

**Do not change the 25° Sun-cut default or any recipe.** Parts A and B produce measurements for a PI decision.

## Background
- Claude measured four SN_field windows in round 4. With the frozen MEDIUM model, predicted/observed counts were:
  - 1.03 with the Sun ≥154° away;
  - 1.07 at ≥105°;
  - 0.93 at 14.5–22.5°;
  - 0.74 at 10.3–12.0°.
- Freeing the Galactic and isotropic normalisations improved the fit by 2ΔlnL 0.6, 2.9, 5.4 and 33.9.
- Nothing was measured between 25° and 105°, so the 25° threshold is a judgement call.
- The SN_field archive holds photons within 15° of RA 186.609, Dec 8.394, over MET 797139160–814503291. In that span
  the Sun–field separation runs from about 180° down to about 10° (early October 2026).

## Part A: Sun threshold for MEDIUM (measurement only)
- **Test position:**
  - Choose one blank position within 2° of the archive centre.
  - It must be at least 2° from every 4FGL source brighter than the catalog's median flux, and at least 1° from any
    4FGL source.
  - Report the fraction of the 15° ROI outside the archive circle. It must be at most 10%.
  - Justify the choice in two lines.
- **Windows:**
  - 864000-s windows covering pre-cut minimum Sun separations in these bins: 10–15, 15–20, 20–25, 25–30, 30–40,
    40–50, 50–70, 70–100 and >100°.
  - Take at least two windows per bin between 25 and 50°, where the archive allows, and one elsewhere.
  - Run the real MEDIUM recipe with the cut disabled (`sun_cut_deg: 0` through the policy path, not a code edit).
- **Per window, report:**
  - minimum and livetime-weighted mean Sun separation;
  - predicted/observed counts for the whole ROI and within 5° of the test position, from the frozen model;
  - 2ΔlnL when the Galactic and isotropic normalisations are freed, with the fitted values;
  - the blank-position test-source TS, flux and UL95;
  - the minimum Moon separation (see Part C).
- **Summary:**
  - a table and one figure of each metric against Sun separation;
  - the separation below which the metrics leave their far-Sun range, stated with the window counts behind it.
- **Limits:** this is one field and one season. State that plainly. Do not tune anything.

## Part B: Sun near a SHORT window (measurement only)
SHORT (≤1e5 s) is flag-only by PI ruling. Use the same blank position and the real SHORT recipe:
- six 1e5-s windows with the Sun within 25°;
- six with the Sun beyond 90°, matched as far as possible in in-view livetime.

Report, per window and per group (mean, standard deviation, maximum):
- the blank-position TS;
- the flux or UL95;
- the in-view livetime.

Does a nearby Sun bias SHORT results at a blank position?

## Part C: Moon flag (code) and a first Moon measurement
**Flag:**
- Record `moon_min_deg` and `moon_mean_deg` for every window and every recipe. The mean is livetime-weighted over the
  same good time as the Sun diagnostics.
- Use the Moon's direction as seen from the spacecraft: the geocentric Moon position minus FT2 `SC_POSITION`, which
  removes the roughly 1° lunar parallax.
- Add a policy key `moon_flag_deg`, default 10°. Mark it provisional in the report, since the PI has not set it, and
  validate it like `sun_flag_deg`.
- Below the threshold the page shows: "Moon within N° of the target during this window; the background model omits
  lunar emission."
- Recompute at FINAL.
- The flag goes into the records and the page, and through the identity and digest paths like the Sun diagnostics.
- No cut.

**Correctness:**
- If astropy is used, the Moon goes first: `get_body('moon', t).separation(src)`, or vector arithmetic in GCRS. The
  reverse order is wrong (bug B-39, `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`).
- Make astropy coordinate warnings errors in the new tests.
- Cross-check with a different primitive: an astropy-free low-precision lunar ephemeris (Meeus, Astronomical
  Algorithms ch. 47, main periodic terms), combined with the same `SC_POSITION` parallax. Report the maximum and
  median disagreement over every FT2 row of one window. State the expected accuracy of the truncated series.
- Use no network ephemeris download. Report which ephemeris astropy used.
- Write regression tests on three hand-checked epochs.

**Measurement, using the real SHORT recipe at the Part A blank position:**
- 1e5-s windows in which the Moon passes within 3° of the position;
- an equal number of matched windows with the Moon beyond 30°, with the Sun beyond 90° in both groups.

Report, per window and per group, the blank-position TS and flux or UL95, and the counts within 3° of the position.
Does the Moon bias SHORT results?

## Tests
- All existing tests pass. Run `engine/tests` and `code/tests` together.
- New tests are named after M1 (the Moon flag), together with the ephemeris cross-check. They must fail on the round-8
  snapshot and pass after.

## Report
Append a "Round 9" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
- Part A's table, figure and threshold statement;
- Part B's and Part C's group statistics;
- the Moon cross-check numbers;
- an M1 status row;
- fit counts and wall times.

In the open list, add:
- "Sun threshold: measured; PI to confirm 25° or change";
- "moon_flag_deg provisional 10°: PI to confirm";
- "Moon cut: PI to decide after Part C".

Replace the report's first line with:
`VERDICT: BUILT|PARTIAL; tests N passed / M failed; M1 done: yes|no; real fits K; live ledger sha unchanged: yes|no`.

Regenerate the live footprint table on copies of the current live root, as in round 8.
