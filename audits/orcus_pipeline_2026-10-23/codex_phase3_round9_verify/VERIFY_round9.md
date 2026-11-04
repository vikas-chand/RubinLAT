VERIFY: CONFIRMED_WITH_FINDINGS; findings 3 (blocking 1); confound verdict: time; live ledger sha unchanged: yes

The measurements mostly reproduce. **Time-dependent source variability is supported; a solar threshold is not identified.** The blocking finding applies to using this experiment to select a Sun cut, not to retaining the existing 25° policy.

| id | severity | claim | evidence | file:line |
|---|---|---|---|---|
| R9V-1 | high; blocking | “Sun threshold: measured” | 15 June rate change and localized variable-source excess confound the 84.94–120.15° bracket. | REPORT_phase3.md:1422;1315 |
| R9V-2 | medium | Diffuse QC misses near-floor solutions | Nine late estimates lie within 0.033σ of the isotropic floor; physical covariance correlations are −0.969 to −0.983. | product_likelihood.py:42; REPORT_phase3.md:1319 |
| R9V-3 | medium | “M1 done” covers valid geometry handling | Joining FT2 chunks silently replaces a later 1950 frame with the first chunk’s 2000 frame. Native archive unaffected. | r5_data.py:224;245 |

**V2.** In 201 daily bins, the inner 5° rate changes from (6.017±0.126)×10⁻⁷ to (7.484±0.101)×10⁻⁷ cm⁻²s⁻¹: **+24.4±3.1% at 15 June 2026**, with a conditional step-fit interval 15–16 June and Sun≈99°. A scanned constant-rate Poisson null has no exceedances in 3000 simulations (finite-simulation p=1/3001). These are aperture rates, not isolated-source fluxes. [Daily counts/exposures](outputs/daily_lightcurve.csv) · [Fits and uncertainty assumptions](outputs/v2_lightcurve.json).

The >1 GeV, 1° source apertures brighten by **2.34±0.42 for 3C 273** and **3.94±1.20 for MG1 J123931+0443**; M87 is 0.981±0.253. Masking 3° neighborhoods of the two variable sources reduces the inner jump to 9.8±3.2%, so they do not uniquely explain every excess count. In the June window, inner excess is 75.0 counts opposite the Sun versus 8.4 sunward. The spatial residuals follow fixed sources. All nine qualifying nearby catalog sources plus 3C 273/279 are tabulated; 3C 279’s 1° aperture is outside this archive. [Source apertures by window](outputs/source_apertures.csv) · [Source curves](figures/source_lightcurves.png) · [Spatial sectors](outputs/spatial_sectors.json).

The annulus’s fitted increase is 15.0±1.3% on 19 May with eight-direction exposure averaging, versus 12.3±1.0% on 15 June with central exposure: its date is exposure-weighting sensitive. Native FT1/FT2 use one 24 October download batch, PROC_VER 305/310, FT1 P8R3; no processing/class/batch change was found. For the three windows with greatest Sun motion, closer/farther-half inner-rate ratios are 1.099±0.124, 1.154±0.093 and 0.978±0.100; none establishes a solar rise. [Provenance](outputs/provenance_extra.json) · [Every window split](outputs/within_window_splits.csv). A smaller solar component remains possible.

**V1.** Every requested observed aperture count matches. Independent solar angles differ from FT2 by ≤0.01002°; DE405 gives Moon minima (blank/centre)  11.94289°/11.69085° and a 2°-disk lower bound 9.69085°. Manual STG 13×13 integration differs by ≤0.00537%; the central-square maximum is 0.261881%. Livetimes agree within 3×10⁻¹¹ s. Independent 64-sign enumeration gives 48/64=0.75; mean UL contrast is 16.4082%, descriptively. [Per-window checks](outputs/v1_table.csv) · [Moon/archive](outputs/v1_archive.json) · [Part B statistics](outputs/v1_part_b.json).

**V3–V5.** M1’s parallax sign, time/unit handling on native inputs, FINAL recomputation, policy, digest and warnings checks pass; recipes and Sun cut are unchanged. All 26 new tests pass and all 26 fail on round 8. Both full-suite environment runs reach 640 passes with copied pre-existing fixture baselines; four commit-dependent cases are blocked by the explicit no-commit rule. The untouched-fixture runs have 479 passes/165 blocked setups. [Code review](outputs/v3_code_review.json) · [Test evidence and methods](outputs/DETAILS.md).

Every diffuse floor/error distance and both covariance reconstructions are in the [V4 table](outputs/v4_table.csv) and [matrices](outputs/v4_covariance.json). These columns measure background-model tension at b=70.55°, not solar emission. All 374 numeric table cells match their artifacts; 106 numeric report lines are traced. “No sharp or monotonic transition near 25°” is descriptive, not exclusion of a solar effect; the bracket, 16.4% and p=0.75 cannot establish causation. [Report audit](outputs/report_audit.json).

![Daily aperture rates against date and Sun separation](figures/archive_lightcurve.png)

![Observed minus frozen model: reference, June and overlapping late stack](figures/spatial_residuals.png)

Figures: dashed date line marks the inner step; dotted angle line marks 25°. Spatial colors show count residuals; the overlapping stack has no independent-trials significance.

All scripts and outputs: [scripts](scripts/) · [complete output index](outputs/INDEX.md) · [findings.json](findings.json). [Preservation](outputs/preservation.json): 750 file hashes and 306821 pre-existing evidence file metadata checks unchanged; ledger SHA256 `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. Serial scratch Fermitools wall time 1287.4 s; no network, commits or pipeline edits.
