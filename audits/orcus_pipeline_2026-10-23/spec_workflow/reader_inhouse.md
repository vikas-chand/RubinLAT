Coverage: I read SKILL, FBOT CLAUDE.md, the whole bug catalogue (B-01 to B-51), PROT Part A (L1–1018) plus PROT B5–B6, the four memory files, and the GRB 261010A brief, report, adjudication, FIGURE_GATE, FACTS and the drivers listed below, all in full. I read `build_pdf_report.py` in part (L1–160 plus grep). I did not open PDFs, FITS files or logs. To give current file:line, I also read the live FBOT code (`stack_utils.py` in full; the rest in part) and `lat_sigma_sys/core.py` L1–100. All computation was done in Python, with no Fermitools and no edits. Paths:
- SKILL = /Users/salim/Desktop/Projects/FBOTs_LAT/SKILL_lat_transient_search.md
- FCL = /Users/salim/Desktop/Projects/FBOTs_LAT/CLAUDE.md
- CAT = /Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md
- PROT = /Users/salim/Desktop/Projects/FBOTs_LAT/notes/AUDIT_AND_WRITING_PROTOCOL.md
- PS = /Users/salim/Desktop/Projects/FBOTs_LAT/proper_stacking/
- TA = /Users/salim/Desktop/Projects/FBOTs_LAT/triplet_analysis/
- DD = /Users/salim/Desktop/Projects/FBOTs_LAT/lfbot_deepdive/
- NP = /Users/salim/Desktop/Projects/FBOTs_LAT/NUMBERS_PROVENANCE.md
- G = /Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/
- MEM = /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/
- LS = /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py

# (1) Products

## A. Population campaign (FXT → FBOT; tree of record PS/output_v2, FCL:24-31)

**A1. Per-event, per-window likelihood profile** (`output_v2/<event>/<window>/profile.npz`)
- **Definition:** ΔlnL on a flux grid of `logspace(-11,-3,80)` ph cm⁻² s⁻¹.
  - Transient: PowerLaw2 with the index fixed at −2.
  - Selection: 10° ROI, 100 MeV–100 GeV, zmax 100 (gtselect and gtltcube), SOURCE evclass 128, evtype 3, P8R3_SOURCE_V3, `SourceList(DR=4)`. The diffuse templates are matched by exact name (SKILL:494-509).
  - Status values: ok / ok_zero_counts / no_exposure / no_events / error.
- **Code** (FBOT_likelihood_windows.py):
  - `DR=4` at :138; freeze through `par_index` at :190; `DIFFUSE_NAMES` at :174.
  - Null optimized twice (:311-312) and re-evaluated after the scan (:335-336); profile saved at :338-341 with `diffuse_at_bound`.
  - The baseline-diffuse phase is still not implemented (:315 comment). SKILL:994 lists this as a Methods-vs-code mismatch.
- **TS convention:** referenced to the first grid point, not `logL_null` (stack_utils.py:10-11, 50-52).
- **QC gates:**
  - Free-parameter count asserted inside a live fit (SKILL:307-309).
  - Every ltcube must carry `ZENMAX==100` (SKILL:476-484).
  - Zero `no_events` left, and statuses close per window (SKILL:608-610).
  - Γ-index profile sets identical across indices (CAT B-26).

**A2. Zero-count analytic profile**
- **Definition:** ΔlnL = −F·E_int.
- **Code:**
  - E_int is an exact piecewise power-law quadrature (fill_zero_events.py:99-127). It replaced a linear trapezoid that was 2–13% anti-conservative (FCL:86-91).
  - Exposure is read at the source position through the WCS (:83-96).
  - Written for Γ = 2, 1.5 and 2.5 (:38). `E_int ≤ 0` gives `no_exposure` (:191-194).
- **UL:** `ul95_analytic = UL_DROP_ZERO/E_int`, with `UL_DROP_ZERO = −ln 0.05 = 2.9957` (stack_utils.py:21-30; fill_zero_events.py:205).
  - Doc drift: FCL:89-91 still says 1.355/E_int.
- **D31 repair:**
  - Cause: gtltcube `binsz=1.0` applies the zenith cut per pixel centre. This gave a 0 s livetime pixel and a fake TS of 12.28.
  - Fix: a `binsz=0.25` cube with bilinear exposure; 28 windows repaired (FCL:77-85).

**A3. Per-event 95% UL (photon and energy flux)**
- **Definition:** first downward crossing of max − 2.71/2 after the peak, log-linearly interpolated. It returns `inf` when the profile never crosses (stack_utils.py:55-74).
- **Conversion:** `eflux_conv(Γ)` is the band-mean energy over 0.1–100 GeV (:89-100; value at Γ=2 is 1.1077e-3 erg/ph, NP:9). It is valid only at the Γ of the profile (SKILL:628-629).
- **Conventions:** one-sided 95% profile likelihood (Wilks).
- **Gates:** no script may recompute a UL (SKILL:618-620); a railed limit is written as the `NO_CROSSING` sentinel (FBOT_stack.py:196-200).

**A4. Stacked flux limits** (`stacks_<window>.npz` is the numeric truth; `stacking_results.csv` is pre-rounded, PROT:91-96)
- **Definition:** sum of member ΔlnL profiles (stack_utils.py:77-86).
  - Groups G1, G1G2, B1, B2, RET (FBOT_stack.py:96-102). These are not disjoint (PROT A8.2:505-539).
  - Timing gate `in_window` (FBOT_stack.py:81-86).
  - Census of eligible / stacked / no_exposure / missing (:105-152), with a "DO NOT quote" alarm (:181-187, :262-271).
- **UL rule:** a stack of only zero-count members uses 2.9957/ΣE_i (:192-194). Any mixed stack falls back to the 1.355 asymptotic drop. This is a convention discontinuity to declare.
- **Gates:**
  - `n_missing = 0` (SKILL:722).
  - Railed rows flagged.
  - One tree per document (SKILL:942-953).
  - Pre-trigger control stack (PROT A8.3; NP row `pre_trigger_control_ts` ≤ 0.1).

**A5. Luminosity stack** (`lumstack_results.csv`)
- **Definition:** `L = 4π d_L² · eflux_conv(2.0) · F` (FBOT_stack.py:155-162), flat ΛCDM with H0 = 67.4, Ωm = 0.315 (NP:10).
  - Leave-one-out drops the member with the largest 1/d_L² weight; N_eff is also reported (:215-251).
- **Open issues:**
  - No K-correction, which is exact only at Γ=2 (CAT B-37).
  - `is_spec_z` still uses the classification flag (FBOT_stack.py:76-78; CAT B-10).
  - The flat `np.interp` clamp at the grid edges (:160; CAT B-29).

**A6. Source-exposure audit**
- **Definition:** exposure-map value at the source over the exact interval. Coverage and convergence are kept as independent flags (SKILL:574-593; CAT B-01).
- Whether the FBOT CSV exists: UNKNOWN (not checked).

**A7. Triplets with FAR calibration**
- **Data:** rad 1°, 0.1–100 GeV, zmax 100.
- **Statistic:** minimum `dt = t3_corr − t1_corr` (dead-time corrected).
  - Erlang-2 CDF F = 1 − e^{−R·dt}(1 + R·dt); within-window trials 1 − (1−F)^n_trip; Šidák population correction (SKILL:736-750).
  - Strict mask: `t1 > trig` and `t3 ≤ trig + YEAR` (fbot_triplet_config.py:34-42).
- **Calibration:**
  - (i) Fixed-count scramble, NREAL = 20000 (fbot_scramble_conventions.py:27-28, 52-61).
  - (ii) Same-position control null on non-overlapping 1-yr windows. Windows are count-matched at tolerances 0.35/0.55/0.80/3.0, and p_indep = (#≤obs + 1)/(N + 1) (fbot_control_position_null.py:85-106). The population correction is applied at :111-114.
- **Caveats:**
  - The analytic p is not calibrated: KS D = 0.45 (SKILL:766).
  - The control null has a floor of 1/(n_indep+1), about 1.5σ for about 17 windows. It must be computed per event (CAT B-36; PROT A14).
- **Gates:** energy-pairing check (SKILL:816-824); seeds survived the port (SKILL:815).

**A8. GeV-led photon-cluster search, v2** (Xing et al. method)
- **Definition:** n ∈ {2,3,4} with the first photon ≥ 1 GeV.
- **Selection:** zenith ≤ 90; GTIs from FT2; 68% PSF aperture; dedup; 26.5 µs deadtime.
- **Null:** exposure-preserving Monte Carlo (DD/photon_clusters_v2.py:12-60).
- **Result:** null; the smallest p is 6.2× above the Bonferroni threshold (FCL:95-101).

**A9. Light curves**
- Aperture photometry: 5-day bins, 3° aperture, E > 300 MeV, Γ = 2.1 (DD/aperture_lightcurve.py:5-13).
- Bayesian blocks: 1-day cells, Monte Carlo calibrated (DD/bayesian_blocks_v1.py:1-25). One false episode came from FT2 flags (CAT B-51).
- Delivered-product status: UNKNOWN.

**A10. Other products**
- **Binned fermipy cross-check** (mandatory): G1 and G1G2 at 1e5/1e6/1e7 s, evaluated at Γ = 1.5/2/2.5. Agreement at the tens-of-percent level passes (SKILL:1076-1079; FCL:153-162).
- **Multiwavelength ratio limits:** Bfac; Γ Monte Carlo with 20000 draws and seed 20260710; EBL with the Domínguez model (SKILL:835-864).
- **Number ledger and checker** (NP:12-22; VF = /Users/salim/Desktop/Projects/FBOTs_LAT/verify_fbot_numbers.py:1-26):
  - Each row carries an ID (bare, `ext_` or `sup_`).
  - Comparison is ROUND_HALF_UP at the printed significant figures; a check that cannot run fails.

## B. Per-alert report: GRB 261010A (RubinLAT engine d13b110)

**B1. Data audit**
- FT2 gaps must not overlap any FT1 GTI (assertion at G/lat/audit_data.py:89).
- FITS checksum (:33-34).
- EVENT_CLASS bits decoded before concatenation (:44-51).
- sha256 of each input and of each engine file, plus the engine commit (:79-86).
- Visibility table: θ, zenith, livetime and LAT_MODE (:53-60). θ = 65° crossings are taken only between contiguous samples (:61-68).

**B2. Fixed-position likelihood, W1–W4**
- **Setup:** unbinned SOURCE, 0.1–100 GeV, 12° ROI, zmax 105, `roicut=yes`. W3/W4 add 98 DR4 sources, all frozen; diffuse norms fixed at 1 (G/lat/analyze.py:33-68; G/CODEX_REPORT.md:104-106).
- **TS and UL:**
  - The decision TS uses the free index (analyze.py:76-93).
  - If TS < 9, refit at Γ=2 and compute the 95% Bayesian `calc_int` limit (:94-105; CODEX_REPORT:117).
  - If 9 ≤ TS < 25, rerun with free diffuse norms as a sensitivity test (:115-122, :152-153).
- **Significance:** detection rule declared in advance (G/BRIEF.md:25-30).
  - Convention: p = ½·P(χ²₂ ≥ TS), Bonferroni over the four windows (G/lat/build_report.py:20-23).
  - Computed here: TS = 25 is 4.626σ under this convention (4.480σ with the full χ²₂); 5σ needs TS = 28.74.
- **QC:**
  - Gates: fit_status, nuisance at bound, bad errors (refit_w4.py:26).
  - Optimizer retries are archived (:13-36).
  - Final checks in G/lat/final_qc.json.
- **Two TS values for W2:** the engine report gives 5.1 (fixed Γ); the brief fit gives 5.46 (free index) (G/lat/runs/W2/rubinlat_report/report.md:4; CODEX_REPORT:134, 210).

**B3. Luminosity ULs**
- `UL_ph · ln(E2/E1)/(1/E1 − 1/E2)` × MeV-to-erg, at Γ=2, with astropy Planck18 (G/lat/build_pdf_report.py:70-74). Planck18 is H0 = 67.66, Ωm = 0.30966 (computed), not the FBOT 67.4/0.315.
- The erg constant also differs: 1.602176634e-6 erg/MeV here (:31) against 1.602e-3 erg/GeV in stack_utils.py:91. The relative difference is 1.1e-4 (computed).

**B4. Photon table**
- Energy- and θ-dependent SOURCE PSF95 aperture (G/lat/photons.py:8-20, 41-53) and gtsrcprob P(GRB) per window (:28-35, :54-61).
- Checked independently with astropy (G/ADJUDICATION.md:9-11). The 15° data footprint is a stated limit (CODEX_REPORT:167).

**B5. Prompt background**
- Null-model gtmodel cube integrated over the PSF95 aperture, with a Poisson P(N≥n) (G/lat/prompt_background.py:15-72).
- Binned vs unbinned Npred agree to 0.38% (lat/background_crosscheck.json:4).

**B6. TRANSIENT020E W1 cross-check:** analyze.py:23, 39, 48-51.

**B7. TS maps** (descriptive only)
- gttsmap on the no-GRB model, 51×51 pixels of 0.1° (G/lat/tsmaps.py:21-41).
- The test source has a free index with a floor of −3.5 (G/report/FIGURE_GATE.md:9).
- Gate: the map value at the XRT pixel must match the likelihood TS (tsmaps.py:48-56).
- Dropout repair uses the smoothness rule and multi-start refits with the same index range (G/lat/repair_floor35.py:36-46, 69-95; MEM/gttsmap-silent-dropouts.md:26-35).
- Localization is refined only at TS ≥ 25 (analyze.py:138-139; BRIEF:60-61).

**B8. Multiplet diagnostic**
- Count within 1°, window_s 259200, best multiplet within 100 s, flagged `calibrated:false` (G/report/…_r1.json:247-262). There is no FAR.

**B9. Figures and report**
- Figures: plot_overview.py, plot_tsmaps.py.
- Report: tex, pdf and json sharing one `STEM`, with a status box and an sha256 provenance table (build_pdf_report.py:4-5, 32, 84, 155-184, 251-254).

## C. Localization error regions (σ_sys letter)
- **Formula:** R_tot² = R90² + (κ90·σ_sys)², with κ90 = √(−2 ln 0.1) (LS:18, 74-100).
- **Calibration:** n = 50 TS ≥ 25 SOURCE-class gtfindsrc positions (LS:6-10). σ_sys = 0.046–0.093° (MEM/paper_status.md:15).
- **Open:** a codex MAJOR REVISION is unaddressed, including SOURCE-class calibration applied to TRANSIENT radii (paper_status.md:27-28).
- Not run for GRB 261010A, because no window reached TS ≥ 25.

# (2) Verification gates and audit steps

1. **Phase gates and preflight.**
   - Every phase ends in a VERIFY command (SKILL Phase 0–8). `preflight.sh` re-derives the state instead of trusting docs (FCL:11-18).
   - Gates must be two-sided, and each gate is validated against a known-broken and a known-fixed file (CAT:1741-1746).
2. **Clock.** MET regression pair test, plus decoding a FITS DATE-OBS against the published UTC (SKILL:110-134; CAT B-50).
3. **Rules and data.** The detection rule is declared before the data are seen (BRIEF:25-30). No substitute data (BRIEF:70).
4. **PI number standard** (PROT:64-77).
   - Exact rounding of the full-precision value, never a tolerance.
   - Checkers derive their reference values; a ledger plus a cold checker.
   - The checker is mutation-tested and asserts tree identity and freshness (PROT:388-405).
5. **Pinned inputs.** sha256 of all inputs and tree digests, taken before and after the audit (PROT:416-439).
6. **Audit procedure.**
   - Dual-track blind audit with one shared brief; adjudication by re-derivation (PROT A2–A3).
   - Two opposed verifiers per finding. Terminal verdicts: CONFIRMED / REFUTED / PENDING_DECISION / COULD_NOT_VERIFY (PROT A4).
   - Work through the 12 question types (A9). Record PENDING decisions with exact numeric deltas (A12).
   - VERIFIED CLEAN and COULD NOT VERIFY sections are mandatory (A13). State the resolution ceiling of any empirical null (A14).
   - Stopping rule: "only nitpicks" (A15). Sequence: install the standard before any results (A16).
7. **Independence at the primitive.** A cross-check counts only if it uses a different method, not just a different agent (CAT:1646-1749). GRB example: G/ADJUDICATION.md:6-14.
8. **Figure gate.** A fresh-context verifier reviews each figure for rounds until PASS. Each finding is checked at a different primitive before acting (G/report/FIGURE_GATE.md).
9. **Codex audit-loop lessons** (MEM/rubinlat_audit_lessons.md):
   - Never write an unmeasured number (:20-27).
   - Model the edge cases before adding strictness checks (:29-36).
   - Verify an auditor's claim before escalating it (:38-48).
   - A code edit voids in-flight run provenance; freeze the code, then do a clean rerun (:58-63).
10. **Build integrity and captions.** Compile clean with 0 undefined references and pass the natbib check (PROT:799-815). Captions follow the 5-step protocol (PROT:1377-1396).

# (3) Naming and metadata conventions

- **Deliverable names:** `<event>_<instrument>_<type>_rN` with one stem constant shared by pdf, tex and json. Set PDF title, subject and keywords (both name spellings), run `latexmk -c`, and check with `mdfind` (MEM/discoverable-filenames.md:11-23; build_pdf_report.py:32, 251-254, 433).
- **Report JSON fields:** schema, revision, supersedes / superseded_by, generated_utc, status, outcome, attempt_outcome, data_horizon (query id, MET range, FT2 gaps), input_sha256, engine commit, trials (G/report/…_r1.json:1-101).
- **Run records:**
  - Per-run directories with `prep_meta.json`, every model XML, `initial_*`, retries and `optimization_retries.json`.
  - Superseded artefacts are kept under explicit names (FIGURE_GATE:16-17).
  - `commands.txt` and `run.sh` pin the environment.
- **FBOT layout:**
  - `output_v2/<sanitized>/<window>/profile.npz` plus `profile_idx15/25.npz`; per-index XML names (CAT B-20).
  - `sanitize()` must be injective (CAT B-16).
  - The tree of record is named, and superseded trees are labelled (FCL:24-31).
  - Ledger IDs use bare / `ext_` / `sup_` (NP:12-22).
  - `.tex` tables are generated from products only (CAT B-42).
  - `paper/figures/` is the only deployed figure location (CAT B-23); figures are lowercase-underscore PDF+PNG (PROT:1411-1413).
- **Stamps inside products:**
  - DSS cut keywords in the FITS headers (FCL:97-98).
  - Proposed `SYNTH=T` stamp for synthetic files (CAT B-05).
  - Tree tag in every stack (SKILL:951-953).
  - Producing script, git hash, seed and nreal inside each derived CSV (CAT B-34).

# (4) Bug-catalogue lessons for an automated multi-alert pipeline

- **Clock and time anchor**
  - B-50: import the MET converter, never re-type it.
  - B-03: check the MET round-trip and the FT1 interval midpoint.
  - B-11: Orcus t0 types (discovery / first detection / peak) must feed the timing gate.
- **Exposure**
  - B-01: source exposure, not the spacecraft GTI.
  - B-15: separate ok / ok_zero_counts / no_exposure.
  - B-05: never take timing from a file the pipeline synthesized.
  - B-51: FT2 GOOD flags must be cross-checked against FT1 GTIs; FT2 gaps already occurred for this event (CODEX_REPORT:15).
- **Silent loss**
  - B-24: an eligible-vs-processed census for every product.
  - B-14, B-25: one window list, one catalog, a `data_available` column.
  - B-16: never take N from a directory glob.
  - B-27: a documented safety branch must exist.
- **Likelihood correctness**
  - B-12 and D31: zmax in gtltcube, assert ZENMAX, watch pixel quantization.
  - B-17: freeze by `par_index` and assert the free-parameter count.
  - B-18: optimize the null twice and re-evaluate it after the scan.
  - B-21, B-48: one diffuse-bounds policy, with the Methods text generated from the XMLs.
- **Concurrency and provenance**
  - B-20: per-job XML files and PFILES.
  - B-13: pass `--outdir` explicitly, never through an environment variable.
  - B-22: one tree per document.
  - B-23: no stale copies.
  - B-34: quarantine superseded scripts together with their outputs.
- **Statistics**
  - B-28, B-29: one UL extractor, with a railed sentinel.
  - B-30: one TS convention. The GRB report already carries two (5.46 vs 5.1).
  - B-31: round only at print.
  - B-09: overlapping alerts can share photons. Survey-tiled Orcus alerts will hit this: run a `(RUN_ID, EVENT_ID)` intersection and fit them jointly.
- **Triplet and FAR**
  - B-32: strict window mask.
  - B-33: permute energies with times.
  - B-35: dead-time-corrected Li&Ma input.
  - B-36: per-event control-null ceiling.
  - Prompt context says the engine multiplet has no FAR; the report flags it `calibrated:false` (…_r1.json:247-262).
- **Catalog and broker fields**
  - B-02: peak vs average.
  - B-06: no silent coercion of error strings.
  - B-07: exclusions belong in data, not code.
  - B-08: a classifier's default branch must return UNCLASSIFIED (relevant to conflicting labels such as FLEET's).
  - B-10: gate on a redshift-provenance field.
  - B-41: one catalog.
  - B-42: no generator may read a manuscript.
  - B-45: suspect the parser first.
- **Geometry:** B-39, Sun first in `.separation()`.
- **Physics conversions:** B-19 (d_L, stated cosmology) and B-37 (K-correction for Γ≠2).
- **AI fixer and auditor:**
  - B-40: a checker containing the answer verifies nothing; mutation-test it.
  - B-47: an adversarial brief and the stopping rule.
  - B-46: agent output is a hypothesis.
  - B-43, B-44: noisy checkers and ghost PDFs.
  - FALSE CORROBORATION (CAT:1646-1749): independence at the primitive.

**Live issues found while reading** (the first two are already in the GRB report or its generator):
1. `build_pdf_report.py:159` hard-codes `outcome="NOT_DETECTED"`, and `:91` hard-codes the photon ID. `build_report.py:18` derives the verdict instead. This is the B-40 class (generator contains the answer).
2. The cosmology (Planck18 vs 67.4/0.315) and the erg constant differ between campaigns.
3. Live B-31 double rounding: `fbot_scramble_conventions.py:130` writes `obs_dt=round(dt,2)`, and `make_fbot_triplet_table_scramble.py:43,67` reads it back and formats `.1f`. Computed: 147.5471 gives 147.6 this way vs 147.5 directly. Whether this table is in the manuscript: UNKNOWN.
4. FCL:89-91 describes the zero-count UL as 1.355/E_int, but the code uses 2.9957.
5. `fill_zero_events.py:33` still reads `fbot_catalog.csv` (B-41).
6. `FBOT_likelihood_windows.py:276` still has the literal `zmax=100` (B-12 residual).
7. FCL:67 says the catalogue runs B-01..B-49, but it actually runs to B-51 (CAT:1758, 1784).