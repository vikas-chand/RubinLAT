# Brief, phase 3 round 9 verification (independent session)

You are verifying round 9. A different codex session built it; you did not. Try to refute its claims.

- Worktree: `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline` (W).
- Round-9 brief: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round9.md`.
- Round-9 report: the "Round 9" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` (from line 1252).
- Round-9 evidence: `W/RubinLAT_data/test_tmp_phase3/round9_replay/`.

## Rules
- **Read-only:** engine source, tests, the report, round-9 evidence, earlier evidence, the live root.
- **Write only** under `W/RubinLAT_data/test_tmp_phase3/round9_verify/`.
- No network and no commits.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Fermitools:**
  - one process at a time, under the live `fermitools.lock`, in activated threeML;
  - only on scratch copies;
  - keep the total Fermitools wall time under about 3 hours.
- **Independent primitives.** Do not import or run round-9 scripts (`replay.py`, `summarize.py`, `validate_artifacts.py`, `engine/tests/moon_reference.py`) to compute anything. Read them to learn which primitive they used, then use a different one. Two checks that agree while sharing a primitive prove nothing (bug catalogue `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`, B-39 and the FALSE CORROBORATION note).
- If you use astropy for separations, the body goes first: `get_sun(t).separation(src)`.

## V1: re-derive the numbers
1. **Sun separations.**
   - Compute the Sun's position yourself at each FT2 row time, with a low-precision solar formula (Meeus ch. 25 or the Astronomical Almanac). Do not read the FT2 `RA_SUN`/`DEC_SUN` columns.
   - Recompute each window's minimum and livetime-weighted mean over the same good time round 9 used.
   - Report the largest disagreement per window, and the disagreement with the FT2 columns.
2. **Observed counts.**
   - Recount the 5° and 15° aperture counts for every Part A window, and the 3° counts for every SHORT window.
   - Use the photons the recipe actually selected, and a separation primitive that differs from round 9's.
   - Counts should match exactly. List any mismatch.
3. **Predicted counts.**
   - Sum the round-9 model maps inside each aperture with your own pixel geometry, using a subsampling other than 5×5.
   - Compare with the reported predictions. Check the claimed 0.262% agreement between the auxiliary and native maps in the central square.
4. **Part B.**
   - Recompute the group means, standard deviations and maxima, and the pair livetime mismatches.
   - Recompute the exact sign-flip p by enumerating all 64 sign assignments.
5. **Moon.** Re-derive the archive minimum Moon separation:
   - 11.944° at the blank position;
   - 11.691° at the archive centre;
   - at least 9.69° anywhere in the 2° disk.

   Use a third primitive. Prefer a JPL DE ephemeris already on disk: search the astropy cache and any jplephem or skyfield data, but download nothing. Otherwise use an analytic series other than Meeus ch. 47 and state its accuracy; about 1° is enough for the 3°-versus-11.7° question.
   - Check the parallax sign: the direction from the spacecraft is the geocentric Moon vector minus `SC_POSITION`.
   - Compare production `moon_min_deg` with your primitive for every Part A window.

## V2: is the Part A result driven by the Sun or by time? (main item)
Claude sorted round 9's own numbers by date, below. These are the inner 5° ratios: predicted/observed counts from the frozen model.

| dates (2026) | windows | Sun min | 5° ratio |
|---|---|---|---|
| 6 Apr – 13 May | the three >100° references | 155°, 141°, 120° | 1.03–1.06 |
| 20 Jun – 3 Oct | the 11 other windows, in date order | 85° down to 12.5° | 0.78–0.92 |

- **The pattern.** Within the later group the ratio shows no visible trend with Sun separation. The 85° window is as low as the 12.5° window.
- **Same ordering in Part B.** The far group falls in May–June and the near group in September–October.
- **Same ordering in round 4.** The round-4 windows that motivated the 25° cut were also ordered this way.
- **Hypothesis:** the round-9 statement "departure in 11/11 windows at 12.5–85°" may reflect a change over time between mid-May and mid-June 2026, not the Sun.

Test this hypothesis. Do not assume it is right.

a. **Light curve over the whole archive** (MET 797139160–814503291), in 1-day bins (2-day if counts are too few):
   - Measure counts within 5° of the blank position, counts in the 5–15° annulus, and exposure, for example with `gtbin` LC plus `gtexposure` using the recipe's event selection and a Γ=2 spectrum.
   - The Sun moves about 1° a day. A solar effect therefore grows smoothly as the Sun approaches, while a jump on a particular date points to another cause.
   - Report the date and size of any jump, with uncertainties, and plot the rate against both date and Sun separation.
b. **Spatial residuals** (observed minus frozen model) for one reference window, one late window and the stacked late windows. Is the excess on the Sun-facing side, around particular 4FGL sources, or spread evenly?
c. **Source apertures** per Part A window, compared with the prediction where available:
   - every 4FGL source within 6° of the blank position whose `Flux1000` is above the catalog median;
   - 3C 273 (about 6.5° away);
   - 3C 279.

   Does any of them brighten after May?
d. **Data provenance.** Read the FT1/FT2 header keywords (processing or pass version, IRF, creator, file date and origin) for the files covering early and late windows. Report any change in processing version, event class or download batch.
e. **Within-window split.** For the windows whose Sun separation changes most, compare the closer-Sun half with the farther-Sun half.

**Conclusion:** state which cause the evidence supports: the Sun, time or source variability, a processing change, or undetermined. Give the numbers behind that conclusion. Change nothing in the pipeline.

## V3: M1 code review
- Review `round9_replay/source_changes.diff` against the round-8 snapshot (`/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round8_worktree.tar.gz`, sha prefix `eb659119`). Extract it to scratch.
- Look for correctness bugs, including:
  - B-39 ordering;
  - the parallax sign;
  - `SC_POSITION` units and frame;
  - the time scale used at FT2 START;
  - FINAL recomputation;
  - the digest and fingerprint paths;
  - policy validation;
  - whether the new tests really turn warnings into errors.
- Confirm that nothing outside the Moon flag changed in the recipes or the Sun cut.
- Run `engine/tests code/tests` in a clean shell, with `RUBINLAT_FGL` unset and then set. Run the 26 new tests against the round-8 copy; they should fail there.

## V4: QC of the freed-diffuse diagnostic
- The isotropic normalisation sits within a few percent of its 0.01 floor in 9 of 11 non-reference windows. Only one is flagged at bound, because the tolerance is 0.1% relative.
- For each window, report the distance from the floor in units of the fit error, and the Galactic–isotropic correlation from the covariance.
- Say whether the 2ΔlnL, Galactic and isotropic columns can be read as a Sun metric in a 10°×10° square at this latitude.

## V5: report audit
- Trace every number in the Round 9 section to an artifact and list mismatches.
- Check these wording claims for overstatement:
  - "no sharp or monotonic transition near 25°";
  - the "84.94–120.15°" bracket;
  - "16.4% higher near the Sun";
  - "p=0.75";
  - "M1 done".

## Output
Write to `W/RubinLAT_data/test_tmp_phase3/round9_verify/`:
- **`VERIFY_round9.md`**, at most about two pages:
  - first line: `VERIFY: CONFIRMED|CONFIRMED_WITH_FINDINGS|REFUTED; findings N (blocking B); confound verdict: sun|time|processing|undetermined; live ledger sha unchanged: yes|no`;
  - a findings table with columns id, severity, claim, evidence, file:line;
  - the V2 figure(s).
- **`findings.json`**.
- **`scripts/`**, with every script you ran.
- **Outputs**, each referenced from `VERIFY_round9.md`.
