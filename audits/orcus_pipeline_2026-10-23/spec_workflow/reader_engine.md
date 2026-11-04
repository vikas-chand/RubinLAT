# RubinLAT engine inventory, as of 2026-10-23 16:34 CDT

**Scope and reading basis.** Paths are relative to `/Users/salim/Desktop/Projects/RubinLAT/` unless written in full.

- **Read in full:** all 13 files in `engine/*.py`, `notes/HANDOFF_2026-10-03.md`, `notes/sn2017egm_regression_target.md`, `AUDIT_PROTOCOL.md`, `PROJECT_BRIEF.md`, and these files in `audits/M1b_engine/run4/`: `KNOWN_LIMITS.md`, `MANIFEST.md`, `SPEC.md`, `RERUN.sh`, `make_manifest.sh`.
- **Read in part:** `run4/codex_findings.md` (only the final verdict, lines about 10060–10245); `code/vendor/lat_loc/lat_sigma_sys/core.py:1-88`; `code/vendor/PROVENANCE.md`; `code/vendor/VENDOR_SHA256.txt`; `code/manifests/PROFILE_GRB-r1.yaml:1-49`; `code/schemas/report.schema.json`; several outputs under `RubinLAT_data/runs/`; the memory note `gttsmap-silent-dropouts.md`.
- **Literature:** I read no papers. arXiv IDs below are quoted from local notes only.
- **Code state:** git HEAD is `d13b110`. The tree is dirty: `engine/prep.py`, the three `engine/regress_*.py` and `.gitignore` are modified, and that is the in-flight phase-0 codex job. The `prep.py` diff moves `apply_edisp="false"` from `<source>` to `<spectrum>`; it is now at `prep.py:88`. Line numbers below are for this working tree.
- **Numbers marked (computed)** I calculated here. Every other number was read from the cited file.

---

## (1) What each analysis computes

### 1.A Upstream steps that every analysis depends on

**Alert to target: `connector.resolve`** (`connector.py:268-281`)
- Brokers: fink, fink-lsst, fink-ztf, alerce, lasair (`:263-265`). There is **no Orcus/SkyPortal client**.
- It returns an `AlertTarget` with name, ra, dec, t0_mjd, channel, broker, classification, epoch_scale and meta (`:54-64`).
- t0 is the earliest finite epoch in the rows (`:123-124`). The position comes from the newest row with a finite ra/dec (`:129-134`).
- Channel is chosen by substring heuristic, and an unknown class defaults to `"sn"` (`:42-43, 72-78`). In the archived replay an empty class went to sn (`RubinLAT_data/runs/_replay_AT2026qhy/replay.log:1`). Substring matching also misfires: "variable" contains "ia", so it routes to sn (computed).
- The target is only printed (`rubinlat_run.py:64-65`), never saved.

**Time conversion.** `mjd_to_met` uses astropy SI seconds from the 2001-01-01 UTC epoch (`fetch.py:33-51`). LSST epochs are treated as TAI (`connector.py:63-69, 114`).

**Windows** (`rubinlat_run.py`)
- GRB: [T0−300 s, T0+1000 s] (`:76-77`; `profiles.py:25`). The run exits with code 2 if now−12 h is earlier than the window end (`:79-83`).
- SN: [T0, min(T0 + 365 d, now−12 h)] (`:85-87`; `profiles.py:68`). It exits with code 2 if less than 1 d of data is available (`:89-91`).
- The 12 h latency is a hard-coded constant (`:37`), not a measured data horizon.

**Fetch** (`fetch.py`)
- Submits an astroquery `FermiLAT.query_object_async` with the profile radius, the MET window, 100–1e5 MeV (hard-coded) and photon plus spacecraft data (`:76-89`).
- Polls every 45 s for up to 45 min (`:92-133`).
- Downloads all PH chunks but **only `sc_urls[0]`** as the FT2 file (`:116-121`).
- The cache reuses any fetch directory whose manifest says status "ok", without checking the query parameters (`:98-101, 141-145`).

**`prep_grb`** (`prep.py:104-169`), in order:
1. gtselect: rad = roi, 100–1e5 MeV, zmax 105, evclass 128, evtype 3 (`:121-124`).
2. gtmktime: `(DATA_QUAL>0)&&(LAT_CONFIG==1)`, roicut yes (`:128-129`).
3. `ft1.fits` is a copy of the gtmktime output (`:130-133`).
4. FAIL if fewer than 5 events (`:135-136`).
5. gtltcube: dcostheta 0.025, binsz 1, zmax 105 (`:140-141`).
6. Writes `model.xml` (target power law plus Galactic and isotropic diffuse) and `model_nogrb.xml` (`:143-149`). **No 4FGL field sources.**
7. gtdiffrsp (`:151-155`).
8. gtexpmap: srcrad roi+10, 120×120 pixels, 20 energies (`:157-161`).

**`prep_sn`** (`prep.py:174-255`), in order:
1. gtselect and gtmktime with roicut no (`:194-202`).
2. FAIL if fewer than 50 events (`:204-205`).
3. gtltcube (`:209-210`).
4. CCUBE of 200×200×24 bins at 0.05°, STG projection (`:214-218`). That is a 10°×10° map with 8 bins per decade (computed).
5. gtexpcube2 at 700×700 pixels (35°) with `edisp_bins` (`:224-228`).
6. Model: target power law with Γ = 2 frozen, Galactic diffuse, isotropic diffuse (free), and 4FGL from `fgl_xml.build_blocks` (`:230-240`).
7. gtsrcmaps with `edisp_bins` and ptsrc yes (`:244-247`).

**`fgl_xml.build_blocks`** (`fgl_xml.py:65-94`)
- Takes every 4FGL-DR4 source within fgl_radius.
- **Drops any source within 0.1° of the seed** (`:77-78`; `prep.py:237`).
- Uses native PowerLaw, LogParabola and PLSuperExpCutoff4 shapes (`:82-89`).
- Frees only normalizations, and only within free_radius or for named sources (`:80`).
- **Writes every source as a PointSource** (`:91`), so extended templates are never used.

**Model bounds** (`prep.py`)
- Target Prefactor: [1e-6, 1e6] × 1e-12. Index: [−5, −1]. Pivot: 1000 MeV (`:54-56`).
- Galactic Prefactor: [0.1, 10] (`:72`).
- Isotropic Normalization: [0.01, 100] (`:89`).

### 1.1 GRB unbinned likelihood: `seeded_likelihood` (`rubinlat_search.py:252-304`)

- **Inputs:** `diffrsp.fits`, `ft2.fits`, `expmap.fits`, `ltcube.fits`, `model.xml` (`:261-264`).
- **Tool chain:**
  1. `UnbinnedAnalysis` with NewMinuit (`:261-264`), then `_fit_with_status` (`:265`).
  2. `like.Ts(name)` **without reoptimize** (`:266`), and `NpredValue` (`:267`).
  3. Detected if TS ≥ `DETECTION_TS` (`:268`). That constant is a hard-coded 25.0 (`:114`).
  4. Read Index and its error (`:272-276`).
  5. If detected: photon flux and its error, 0.1–100 GeV (`:277-282`). Otherwise the upper-limit path (1.3).
  6. Write `model_fitted.xml` (`:301`).
- **Parameters:** window, radius, energy, zmax, class, IRF, filter, diffuse norms 1.0 frozen, no field sources, target index free, detection TS 25 (profile lines `profiles.py:25-28, 36-38, 40`). The code takes only the window and radius from the profile; everything else is a literal in `prep.py:121-161` and `rubinlat_search.py:114`.
- **Report keys:** `likelihood.{ts, detected, index, index_err, flux, flux_err, upper_limit, npred, fit_status, ul_method, ul_status, fit_quality, ul_diagnostics, ul_reference_index}` (`:71-86`; confirmed in `RubinLAT_data/runs/GRB090902B_r5/rubinlat_report/report.json`).
- **Known limits:**
  - The comment at `:114` calls TS 25 a "5-sigma gate". With 2 free parameters, P(χ²₂ > 25) = 3.73e-6, which is **4.63σ** two-sided; 5σ at 2 dof needs **TS 28.74** (computed).
  - Unbinned TS is not reoptimized (`:266, :293`). Codex run 4 flagged this as a minor finding and it is still open.
  - On the upper-limit path, `npred` comes from the free-index fit, before the Γ = 2 refit (`:267` versus `:291`).
  - Freeing the diffuse norms changes the GRB 090902B TS by 42% (`KNOWN_LIMITS.md:98-104`). The off-window diffuse anchor is not implemented (`:115-118`).
  - Only photon flux is computed (`energyFlux=False`, `:278`).

### 1.2 SN binned likelihood and index refit: `seeded_binned_likelihood` (`:309-366`)

- **Inputs:** `srcmaps.fits`, `ltcube.fits`, `bexpmap.fits`, `model.xml`, and `prep_meta.json` for edisp (`:318-326`).
- **Tool chain:**
  1. `BinnedAnalysis`, using `BinnedConfig(edisp_bins)` when the value is nonzero (`:325-333`).
  2. Fit with Γ = 2 frozen (`:334`), then `Ts(reoptimize=True)` (`:335`).
  3. **If TS ≥ 10:** free the Index, refit and recompute TS (`:343-349`). An exception here sets fit_status = −2 (`:350-351`).
  4. `npred` (`:352`). Detected if TS ≥ 25 (`:353`).
  5. Flux or upper limit (`:354-362`), then `model_fitted.xml` (`:363`).
- **Routing:** `run_search` uses the binned path only when channel is "sn" **and** `srcmaps.fits` exists. Otherwise it falls back to the unbinned path (`:556-560`).
- **Parameters:**

| Parameter | Value | `profiles.py` line |
|---|---|---|
| select radius, energy range, zmax | 15°, 100 MeV–100 GeV, 100° | 55 |
| class, type, IRF | 128, 3, P8R3_SOURCE_V3 | 56 |
| filter, roicut | standard, no | 57 |
| map pixels, bin size, energy bins, projection | 200, 0.05°, 24, STG | 58 |
| edisp_bins | −2 | 59 |
| 4FGL radius, exact shapes, exclude radius | 15°, true, 0.1° | 60 |
| Galactic norm, free radius, free sources | free, 3°, none | 62 |
| detection TS | 25 | 63 |
| index-refit threshold | 10 | 65 |
| monitor days | 365 | 68 |
| regression override (paper recipe) | Gal norm 0.89, free radius 0, free J1015.0+4926 | 74-81 |

  The command-line tool passes only select radius, zmax, edisp_bins, Galactic norm, free radius and free sources (`rubinlat_run.py:109-114`). The refit threshold is the literal `10.0` at `:343`.
- **Report keys:** the same `likelihood.*` keys. `ul_reference_index` is None on this path (`:364-366`).
- **Known limits:**
  - When 10 ≤ TS < 25, the upper limit is computed with the **index free**; when TS < 10 it uses Γ = 2. So the channel mixes two upper-limit hypotheses.
  - `target_norm_lower_exempt` is never set on this path (`:334, :346`), so a null target sitting at zero is flagged as a nuisance at its bound.
  - It is a single-component fit with no PSF split and one zmax (`KNOWN_LIMITS.md:6-9`), run on fermitools 2.2.0 where the paper used 2.4.0 (`:79-84`).
  - The isotropic `apply_edisp` question is unresolved. `KNOWN_LIMITS` #29 called it a no-op (`:214-237`). Codex run 4 found the flag moves Γ to 2.989 (`codex_findings.md`, run-4 major finding 1). The phase-0 result is unknown; that job is still running.
  - The run-4 SN gate gave TS 28.87, Γ −2.488 (`MANIFEST.md:176`).
  - The SN channel does **no localization, light curve, SED or Bayesian blocks**. The paper's analysis has all of these (`sn2017egm_regression_target.md:30-32, 92-101, 215-222`).

### 1.3 Upper limit: `_upper_limit_95` (`:117-160`)

- **Inputs:** the fitted likelihood object.
  - GRB path: the index is first frozen at −2 and the model refit with `target_norm_lower_exempt` (`:284-298`).
  - SN path: whatever index state the fit was left in (see 1.2).
- **Tool chain:** `IntegralUpperLimit.calc_int(like, name, cl=0.95, emin=100, emax=100000)` (`:124-126`), followed by validation (`:130-157`). Any exception returns (None, "failed: …") (`:159-160`). There is no fallback estimator.
- **Report keys:**
  - `upper_limit`, in ph cm⁻² s⁻¹ over 0.1–100 GeV.
  - `ul_method` = "bayesian_calc_int_95".
  - `ul_status`.
  - `ul_reference_index` (2.0, GRB path only).
  - `ul_diagnostics`. The keys observed are all_frozen, flux_emin, flux_emax, peak_fitstatus, peak_value, peak_dvalue, peak_loglike, prof_ul_{frac,dlogL,value}{1,2}, ul_flux, ul_frac, ul_spl, ul_trapz and ul_value (`RubinLAT_data/runs/EMPTYFIELD2_r5/rubinlat_report/report.json`).
- **Known limits:**
  - **The confidence-level check never runs.** It looks for a `"cl"` key (`:152-154`), but calc_int returns `ul_frac`, not `cl` (key list above and `MANIFEST.md:178`).
  - There is no energy-flux upper limit and only one energy band.
  - It is validated by a single injection realization (`KNOWN_LIMITS.md:43-47`).

### 1.4 Fit-quality record: `_fit_with_status` (`:166-247`)

- **What it records** for each free parameter: source, param, value, error, min, max, at_bound and error_ok (`:222-224`). It also records `ret_code`, `nuisance_at_bound`, `bad_errors`, `covariance_available` and `bound_tol_rel` (`:243-246`).
- **Thresholds:**
  - The bound tolerance is `max(bound_tol_frac, 1e-2)` (`:194`), so the effective value is 0.01. The profile's 1e-3 (`profiles.py:44, 66`) never takes effect.
  - Normalization errors must satisfy |err| ≤ 100|v| (`:218-219`). Shape-parameter errors must satisfy |err| ≤ 10 (`:221`).
  - The only exemption is the target normalization at its lower bound on the upper-limit path (`:226-227`).
- **Known limits:**
  - **Fit quality is never enforced on the per-alert path.** The verdict (`:595-604`) depends only on `detected`. Only the regression drivers gate on fit quality (`regress_grb090902b.py:55-58`, `regress_sn2017egm.py:71-74`, `regress_emptyfield.py:132-135`).
  - `minuit_ok` is set to True in both branches and never used (`:238-242`).
  - There is no goodness-of-fit test on residuals (`KNOWN_LIMITS.md:191`), although `PROJECT_BRIEF.md:128-129` requires one.

### 1.5 TS map and position refinement: `refine_position` (`:393-416`) and `_fit_r90` (`:373-390`)

- **Trigger:** GRB channel, detected, and `model_nogrb.xml` present (`:580-581`).
- **Inputs:** `ft2`, `diffrsp`, `ltcube`, `expmap` and `model_nogrb.xml` (`:404-406`).
- **Tool chain:**
  1. gttsmap, unbinned, MINUIT with ftol 1e-3, a 50×50 grid at 0.02° (half-width 0.5°), CEL coordinates, AIT projection, centred on the seed (`:401-409`).
  2. Best position is the brightest pixel (argmax).
  3. R90 and R68 are the largest pixel distance with TS ≥ TS_max − 4.61 and − 2.30 respectively (`:385-386`).
  4. An edge flag is set if R90 > 0.9 × half-width (`:387-390`), and the offset from the seed is computed (`:413-415`).
- **Parameters:** the half-width and pixel size are defaults at `:394`. The profile values at `profiles.py:41` are not read.
- **Report keys:** `refined.{best_ra, best_dec, ts_max, r90_stat_deg, r68_stat_deg, map_half_width_deg, r90_at_map_edge, offset_from_seed_deg}`, or `refined.{error}` on failure (`:587`).
- **Known limits:**
  - The radii are pixel-quantized. Run 4 gave R90 = 0.0400° (2 pixels) and R68 = 0.0283° (`MANIFEST.md:174`).
  - There is no gtfindsrc step. The vendoring note binds PROFILE_GRB-r1 to `localize_validated.py` (`code/vendor/PROVENANCE.md:8-10`), and the YAML specifies gtfindsrc (`code/manifests/PROFILE_GRB-r1.yaml:30-35`). The engine never imports it; the name appears only in a docstring (`rubinlat_search.py:12`).
  - In fermitools 2.2.0, gttsmap's test source has its index floored at −3.5 and can silently return TS = 0 at some pixels (memory note `gttsmap-silent-dropouts.md:3, 11, 17-20`). The engine does not detect these dropouts.
  - A cached `tsmap_nogrb.fits` is reused with no check of its parameters (`:400`).
  - The SN channel has no TS map at all.

### 1.6 Triplet / multiplet search: `triplet_search` (`:500-527`)

- **Trigger:** GRB channel only (`:562-563`). The one-off `search_at2026wki.py:55-57` runs it over a whole fetched span.
- **Inputs:** `wd/ft1.fits`, which is the GTI-filtered 12° ROI covering −300 to +1000 s (`prep.py:121-133`).
- **Algorithm:** keep photons within 1° of the seed, with E ≥ 100 MeV and |t − t0| ≤ 3 d (`:513-514`). Report the largest count in any [t_i, t_i + 100 s] window (`:519-522`), the maximum energy in the whole box (`:525`), and the first 50 photons (`:527`).
- **Parameters:** ±3 d window, 1° radius and 100 MeV floor (`:501-502`); the 100 s sub-window is hard-coded (`:521`); the verdict flags a multiplet of 3 or more (`:602`). **None of these are in `profiles.py`.**
- **Report keys:** `triplet.{n_photons, best_multiplet, max_energy_mev, window_s, radius_deg, photons[[met, energy_mev, sep_deg], …]}`.
- **Known limits:**
  - In the GRB channel the input covers only 1300 s, so the ±3 d window is never realized. The report still says `window_s: 259200.0` (GRB090902B_r5 report).
  - There is no false-alarm rate, background expectation, PSF or energy weighting, or trials correction (`:505-506`). The brief requires these (`PROJECT_BRIEF.md:178-189`), and milestones M2a/M2b have not started (`HANDOFF:11`).
  - The flag is raised only for non-detections (`:602-604`).
  - Photons beyond the first 50 are dropped from the list.
  - Observed results: GRB 090902B gave 149 photons with a 113-photon multiplet; the empty field gave 0 (r5 reports).

### 1.7 Covariates

**`theta_off_from_ft2`** (`:480-495`)
- Finds the FT2 interval containing t0, or the nearest interval midpoint if t0 falls in a gap (`:487-491`), and returns the angle to the boresight (RA_SCZ, DEC_SCZ).
- Any exception returns None.
- Used for the GRB channel only (`:571-572`). Output key: `theta_off_deg`.
- Limits: t0 is the optical alert epoch, while the calibration defines θ "at LAT trigger time" (`core.py:45-46`). The gap fallback silently returns an angle for a time with no data.

**`srcprob_covariates`** (`:447-477`)
- Runs only for a detected GRB when `emax_gev` was not given (`:573-576`).
- gtsrcprob on `model_fitted.xml` (`:458-465`). Photons with P > 0.90 give n_phot and emax_gev (`:470-475`).
- Any failure returns None, and σ_sys is then omitted (`:476-477`). A cached `srcprob.fits` is reused (`:457`).
- **n_phot and emax_gev are not written to the report**; `SearchReport` has no field for them (`:100-111`).
- **Bug:** passing `--emax-gev` skips srcprob (`:573`), but the σ_sys step requires srcprob (`:590-591`), so σ_sys is silently dropped.

### 1.8 σ_sys error region: `sigma_sys_region` (`:532-543`)

- **Tool chain:** loads the vendored `lat_sigma_sys` (`paths.py:34`; `:536-537`) and evaluates the median σ_sys at (θ, N_phot, E_max, Γ = fitted index or −2.0) (`:539, :593`). If R90 is available it also computes `r90_corrected`, where R_tot² = R90² + (2.146 σ)² (`core.py:18, 78-87`).
- **Calibration:** version 0.2.0, n = 50 bursts with TS ≥ 25 (`core.py:6-10, 17`).
- **Report keys:** `sigma_sys_deg` and `r90_total_deg`, medians only. The 16th and 84th percentiles are discarded (`:543`).
- **Known limits:**
  - The calibration was built on R90 from the gtfindsrc localizer (`core.py:7-9`). The engine feeds it the gttsmap pixel R90, which is a different definition.
  - θ is taken at the optical alert time, not a LAT trigger.
  - GRB channel only (`PROJECT_BRIEF.md:64`).
  - The vendored `core.py` hash equals the sibling-project hash in the audit manifest (`VENDOR_SHA256.txt:6` = `MANIFEST.md:45`), so `KNOWN_LIMITS` #11 is stale.
- **Run-4 values:** σ_sys 0.0368°, R90_total 0.0885° (`MANIFEST.md:174`).

### 1.9 `find_observable_t0` (`:421-444`)

- Finds the first contiguous FT2 stretch with the target within 40° of boresight for at least 1300 s, and returns START + 300 (`:422-443`).
- Used only by `regress_emptyfield.py:110-111` (with 65°). **The command-line tool never calls it.**
- It ignores DATA_QUAL, LAT_CONFIG, the SAA and data gaps, and has no NO_EXPOSURE output state. The brief requires that state (`PROJECT_BRIEF.md:71-73`).

### 1.10 Verdict and report

- **Verdict** (`:595-604`): "LAT DETECTION … candidate GeV counterpart" or "No LAT detection … 95% UL", plus the multiplet flag.
- It ignores fit_status, nuisance_at_bound, ul_status, Sun/Moon proximity, a competing-source test and trials. None of those three checks is implemented anywhere in `engine/` (grep).
- `write_report` writes `report.json` and `report.md` (`:616-644`).
- **Top-level `report.json` keys:** `ra_deg, dec_deg, t0_met, channel, theta_off_deg, likelihood, triplet, sigma_sys_deg, r90_total_deg, verdict, refined` (`:100-111`).
- The report has **no target name, timestamp, version, profile release or hashes.**

### 1.11 Other code paths

- **Regression drivers:** GRB 090902B gate (`regress_grb090902b.py:55-68`), SN 2017egm gate plus paper-recipe crosscheck (`regress_sn2017egm.py:39-87`), and empty field plus gtobssim injection at 3× the upper limit with Γ = 2 and seed 20260731 (`regress_emptyfield.py:139-197`).
- **`diffuse_sensitivity.py`:** compares 3 diffuse treatments on the r3 products and writes its result into `audits/M1b_engine/` (`:17, 44-55`).
- **`search_at2026wki.py`:** a one-off orphan-afterglow search. It uses the shared `/tmp` PFILES (`:47`).

### 1.12 Which profile keys the code actually reads

- **Read** (`rubinlat_run.py:76-114`, `regress_sn2017egm.py:44-47, 83`):
  - GRB: tstart_rel_s, tstop_rel_s, select_radius_deg.
  - SN: select_radius_deg, zmax_deg, edisp_bins, gal_norm, free_radius_deg, free_sources, monitor_days, release.
- **Never read:** every other key (energy, class, IRF, filter, roicut, GRB zmax, diffuse norms, target_index_free, detection_ts, the TS-map keys, bound_tol_frac, ul_method, srcprob_min, npix, binsz, enumbins, proj, the fgl_* keys, free_index_refit_ts). The code duplicates them as literals.
- `KNOWN_LIMITS` #15 and #27a (`:86-90, 186-190`) disclose only the energy, IRF and filter duplicates. The real list is longer.

---

## (2) Provenance today

| Mechanism | What it records | Where |
|---|---|---|
| `fetch_manifest.json` | name, query_url, status, ph_files (absolute paths), ft2, n_ph_chunks, dest | `fetch.py:126-128` |
| `ph_list.txt` | list of PH chunks for gtselect | `fetch.py:125` |
| `prep_meta.json` (GRB) | status, n_events, wd, channel, roi, tstart/tstop_rel, zmax, evclass, evtype, irf, gal/iso norm, target_index_free | `prep.py:163-168` |
| `prep_meta.json` (SN) | status, n_events, n_4fgl, fgl_shape_counts, wd, channel, npix, binsz, enumbins, zmax, edisp_bins, gal_norm, free_radius, free_sources | `prep.py:249-254` |
| model XMLs | `model.xml`, `model_nogrb.xml`, `model_fitted.xml` | `prep.py:143-149, 240`; `rubinlat_search.py:301, 363` |
| PFILES | per-run `wd/pfiles`; `.par` files copied only if absent; not hashed | `rubinlat_search.py:45-51, 63, 554`; `rubinlat_run.py:102` |
| Profile release tag | "GRB-r3" and "SN-r3" are written only to the SN gate.json and printed by the SN command line | `profiles.py:21, 53`; `regress_sn2017egm.py:83`; `rubinlat_run.py:93` |
| `gate.json` (regressions) | gate values and fit quality | the three regression drivers (lines above) |
| Audit bundle | `MANIFEST.md` (environment builds, SHA256 of sources, CALDB/IRF, diffuse, 4FGL, fetch inputs, products, logs, verbatim gates, rerun commands) and `RERUN.sh` (binds the manifest SHA into the codex prompt) | `make_manifest.sh:12-105`; `MANIFEST.md:5-200`; `RERUN.sh:5-8`; `AUDIT_PROTOCOL.md:8-23` |
| Vendor pinning | SHA256 of the vendored files | `code/vendor/VENDOR_SHA256.txt` |

**Not recorded anywhere by the engine:**
- **Run-level identity:** no git SHA or dirty-tree flag. The engine makes no git or hashlib calls (grep).
- **Hashes and versions:** no input or product SHA256, sizes or data horizon, and no tool or package versions per run.
- **When and where:** no start/end time or host.
- **Alert context:** no target name in the report, and no broker response or `AlertTarget` metadata.
- **Analysis detail:** no srcprob covariates, no σ_sys percentiles, no query parameters in the fetch manifest.
- **Failures and environment:** no record of exceptions or failure states (a failed prep writes no `prep_meta`, `prep.py:135-136, 204-205`), and no effective PFILES hash (`make_manifest.sh:67` hashes only `*.fits`, `*.xml`, `*.json`).
- **Report format:** none of `schema_version`, `report_id` or `generated_utc`. The project's own `code/schemas/report.schema.json:89` requires them, and `:106` requires input SHA256s and the pipeline version.
- **Approvals:** nothing like APPROVALS.json, no action-event JSONL and no lesson IDs. This is per the task brief's description of Two_Breaks; I did not open those files.

**Ways the existing records can mislead:**
- **`prep_meta.json` can misdescribe the products.** Every step is skipped when its output exists (`prep.py:120, 127, 139, 152, 158, 193-243`), but `prep_meta.json` is rewritten from the current arguments.
- **Models and source maps can disagree.** `model.xml` is always rewritten (`:143, :240`) while `srcmaps.fits` and `diffrsp.fits` are cached.
- **The audited code is not the running code.** Run 4's verdict is **FAIL** (`codex_findings.md:10157`). Of the 12 engine files in the run-4 manifest, 9 now have different hashes; `paths.py` is new; only `connector.py`, `fgl_xml.py` and `profiles.py` match (computed `shasum` versus `MANIFEST.md:25-36`). There is no run-5 bundle under `audits/M1b_engine/`.
- **The audit's rerun commands no longer reproduce it.** They target `_r4` directories (`MANIFEST.md:196-198`), but the drivers now write `_r6_isoedisp` (`regress_grb090902b.py:29` and the others).

---

## (3) Run directories and file naming

- **Data root:** `$RUBINLAT_DATA`, by default `RubinLAT_data/` (`paths.py:20-22`). `data` is a symlink to it. Older JSON files contain absolute `.../RubinLAT/data/...` paths (the GRB090902B_r5 `prep_meta` and the DIA fetch manifest).
- **Command-line runs:** the slug is `{name}_{channel}_{int(met1)}_{int(met2)}` (`rubinlat_run.py:95`). Fetches go to `fetch/<slug>/` and runs to `runs/<slug>/`. All-digit names get a `DIA` prefix (`:58-61`).
  - Example: `runs/DIA170587117705494629_sn_804161276_807167094` (34.8 d window, computed).
  - An earlier aborted run without the prefix also exists: `runs/170587117705494629_sn_804161276_807166430`.
  - For the SN channel, met2 = now − 12 h, so **every rerun creates a new slug**, with a new fetch and a new run.
- **Regression runs** use fixed hand-edited suffixes: `GRB090902B_r{2..5}`, `SN2017egm_W2_r{2..5}[_paper]`, `EMPTYFIELD2_r{3..5}[_inj]`, and now `*_r6_isoedisp` (`regress_*.py` constants). Fetch fixtures are `GRB090902B_fresh`, `SN2017egm_W2_v2` and `EMPTYFIELD2_day`.
- **Fetch directory contents:** `ph_0000.fits…`, `ft2.fits`, `ph_list.txt`, `fetch_manifest.json` (`fetch.py:117-128`).
- **GRB run directory:** `ft2.fits`, `selected.fits`, `gtmktime.fits`, `ft1.fits`, `ltcube.fits`, `model.xml`, `model_nogrb.xml`, `diffrsp.fits`, `expmap.fits`, `prep_meta.json`, `model_fitted.xml`, `srcprob.fits`, `tsmap_nogrb.fits`, `pfiles/`, `rubinlat_report/report.{json,md}`. Regression runs add `gate.json` and `regress.log`; the code does not write that log, and how it is produced is unknown.
- **SN run directory:** `selected.fits`, `gtmktime.fits`, `ltcube.fits`, `ccube.fits`, `bexpmap.fits`, `model.xml`, `srcmaps.fits`, `prep_meta.json`, `model_fitted.xml`, `pfiles/`, `rubinlat_report/`.
- **Injection run:** adds `merged_raw.fits`, `sim_model.xml`, `srclist.txt`, `sim_events_0000.fits`.
- **Audits:** `audits/M<N>_<slug>/run<K>/{SPEC, KNOWN_LIMITS, MANIFEST}.md`, `make_manifest.sh`, `RERUN.sh`, `audit_prompt.txt`, `codex_findings.md`, `codex.pid` (`AUDIT_PROTOCOL.md:8-23`).

---

## (4) Gaps that matter at hundreds of alerts per day

1. **Compute rate.** These timings are summed Fermitools tool time from `time -p` lines in the logs. They exclude fit and fetch time, and may include contention from concurrent runs.

   | Run | Window | Tool time | Max runs/day, one process |
   |---|---|---|---|
   | SN replay (`replay.log`) | 35 d | 405.9 s | ≈213 |
   | SN 2017egm W2 r5 (`regress.log`) | 112 d | 384.0 s | ≈225 |
   | GRB 090902B r5 (`regress.log`) | 1300 s | 254.6 s | ≈339 |

   The largest costs are gtsrcmaps (224–305 s), gtltcube (66–136 s), gttsmap (133 s) and gtexpmap (113 s). With one Fermitools process at a time, a few hundred alerts a day fills the machine. Nothing is shared across alerts; `HANDOFF:37-43` names this lever but it is not built.

2. **Disk.** An SN run directory is 509–605 k KiB (521–620 MB), so 100 SN alerts a day is about 52–62 GB/day (computed from `du`). `runs/` is already 7.78 GB.

3. **Data access.**
   - Each alert makes its own LAT Data Server query with up to a 45-minute poll (`fetch.py:93`). There is no mirror; `code/rubinlat/mirror.py` exists but the engine does not import it.
   - The SN slug changes on every rerun (section 3), so 365-day windows are fetched and processed again each time.
   - Only the first spacecraft (SC) file is downloaded (`fetch.py:121`).

4. **Orchestration.**
   - The command line handles one alert per call.
   - There is no Orcus connector, queue, deduplication or identity model. The M1a code exists (`code/rubinlat/identity.py`, `scheduler.py`, `store.py`), but the engine imports none of it (grep).
   - Unknown classes default to the most expensive path, the 365-day SN analysis (`connector.py:78`).

5. **Failure handling, which the PI wants to route to an agent.**
   - Many broad `except` blocks quietly turn errors into None or a status code with no recorded reason: `rubinlat_search.py:236, 241, 275, 281, 350, 358, 476, 494`.
   - A failed prep writes nothing to disk. A crash inside GtApp leaves no report.
   - Exit codes cannot be told apart, except code 2 for latency (`rubinlat_run.py:83, 91, 99, 117`).
   - There is no structured failure record for an agent to consume.

6. **Provenance under auto-patching.** Cached products are reused with no check of their inputs (fetch, prep, tsmap and srcprob caches above). A code patch could therefore sit on top of stale products. There is also no git SHA, no product hashes and no profile tag in reports (section 2), so an approval cannot be tied to a product version.

7. **Statistics.**
   - TS 25 is 4.63σ, not 5σ (computed).
   - At a nominal χ²₂ rate, 300 seeded tests a day give about 0.41 false detections a year (computed). Real null distributions can differ, so this rate must be measured.
   - There is no trials ledger.
   - The triplet flag has no false-alarm rate, and its rate at this volume is unknown.
   - There is no Sun/Moon check, competing-source test or residual goodness-of-fit.
   - The GRB model has no 4FGL sources, and the SN model drops any 4FGL source within 0.1° of the seed. Nuclear transients in blazar hosts are therefore at risk.
   - Extended 4FGL sources are modelled as points.

8. **Timescales.** Each channel has one window. The brief plans 4 GRB windows and 5 SN windows (`PROJECT_BRIEF.md:62`), and the PI wants several timescales. The SN T0 is the first detection, not an explosion estimate (`PROJECT_BRIEF.md:61`).

9. **Validation status.**
   - Run 4 is FAIL; the current code is not audited; the SN Γ gate depends on the isotropic edisp question, which is still under test.
   - There are only three fixtures (GRB 090902B, SN 2017egm, empty field), so no transient class has a published result reproduced.
   - The environment is fermitools 2.2.0 against the paper's 2.4.0 (`KNOWN_LIMITS.md:79-84, 232-237`).
   - The YAML manifests disagree with `profiles.py`: free diffuse with a prior versus frozen, a profile upper limit versus Bayesian, gtfindsrc versus gttsmap (`code/manifests/PROFILE_GRB-r1.yaml:25-39`).

10. **Latency.** The fixed 12 h assumption does not match the FSSC spec of up to 72 h (`PROJECT_BRIEF.md:28-30`). There is no PROVISIONAL/FINAL state.

11. **Defects that silently pass or drop results.** The upper-limit confidence-level check is dead code (1.3). `--emax-gev` silently disables σ_sys (1.7). The σ_sys R90 definition does not match its calibration (1.8). The triplet's `window_s` misreports the real window (1.6).