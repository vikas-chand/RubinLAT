# EBL study: definitions, evidence and reproducibility

## Scope and data identity

All writes are inside `RubinLAT_data/test_tmp_phase3/ebl_study/`. The live ledger was byte-copied before SQLite was opened; all queries used that private copy. No network, production action, source edit, commit, or full test-suite run was performed. `windows.json` contains original paths, SHA256 hashes and copied input sizes. `baseline.json`, `protected_before.json` and `preservation.json` establish preservation. The separate round-12 workspace, test file and report were not edited.

The SHORT window is the 1300 s GRB 090902B `GRB090902B_r6_isoedisp` regression, with the GRB-r3 response/selection. It is a legacy free-index detection used to study the same SHORT response; R5’s reported summary flux remains fixed Γ = 2. MEDIUM is round 6’s `medium_native/cum`, a 2,000,000 s window centered at RA 189.88540649°, Dec 4.72840023°, matching the bright MG1 J123931+0443 field source. The 3C 273 control uses round 10’s `target_june`, June 25–July 5, 2026.

## E1 source trace and protection

`source_evidence.md` supplies numbered verbatim excerpts and `source_evidence_hashes.json` pins the files. Every target construction reaches `prep._target_block` (plain PowerLaw). The Galactic diffuse PowerLaw is a normalization multiplier, not target absorption. All R5 recipes use 100–100000 MeV. Free-index refinement changes Index, not spectral family, and leaves the fixed-index flux and limits intact. R5’s zero-count branch uses 2.9957 divided by the Γ = 2 exposure integral; no redshift enters it.

The nine protected files are `engine/{pipeline_stages,product_likelihood,product_science,prep,rubinlat_search,profiles,regress_emptyfield,regress_grb090902b,regress_sn2017egm}.py`. Model construction, fitting, spectrum products, profiles and legacy reporting intersect this set. The R5 adapters/renderers are outside the nine-file legacy set, although themselves protected against unapproved science changes. No option here is authorized for implementation.

## EBL primitives and units

Fermitools `EblAtten::PowerLaw2` was evaluated with model IDs 10 (Domínguez 2011) and 14 (Gilmore 2012 fiducial), `tau_norm=1`. Spectral-function arguments are MeV. τ is recovered as minus the logarithm of attenuated/unattenuated spectra with otherwise identical parameters. The locally installed `ebltable` primitive uses `OptDepth.readmodel` and energies in TeV. It was run with base Anaconda Python, independently of the threeML Fermitools environment. No package installation occurred.

The common grid is 601 logarithmically spaced energies, 0.1–100 GeV, at the eight specified redshifts. `fermi_grid.json` and `ebltable_grid.json` include table/code hashes and versions. Roots at τ = 1 were found within the supported energy tables; horizons above 100 GeV are explicitly outside the pipeline band. Saldana-Lopez is an additional Python-only model. Neither independent interpolation nor agreement proves the physical EBL model correct. Transmission disagreement is more informative than relative τ near zero.

## What “flux bias” means

Let the intrinsic shape be φ(E), transmission T = exp(−τ), and the saved response operator be R. We tabulate:

- counts lost: 1 − ∑R[φT]/∑R[φ];
- physical photon transmission: P = ∫φT dE / ∫φ dE;
- physical energy transmission: Q = ∫EφT dE / ∫Eφ dE;
- intrinsic conversion factors: 1/P and 1/Q.

`PowerLaw2.Integral` is the unattenuated photon integral in 100–100000 MeV. This remains an intrinsic normalization when the decorator is active. Its `like.flux` result integrates the **attenuated** spectrum. These must not be interchanged.

For actual fixed-Γ fits, let A₀ be the plain-PL normalization and Aₜ the absorbed-fit intrinsic normalization. Intrinsic photon-flux bias is 1 − A₀/Aₜ; observed photon-flux bias is A₀/(AₜP) − 1. Observed energy-flux bias is A₀/(AₜQ) − 1. UL ratios use the corresponding profile endpoints. These definitions explain why a small photon/count correction can coexist with a substantial energy-flux difference.

## Counts and expected index shifts

`response_and_bias.csv` covers Γ = 1.898869, 2, 2.441617, 2.695493, 3.317428, both EBL models, all eight z values, and both responses (160 cases). The endpoints span saved free-index results: GRB 090902B’s gate file and round 10’s target_june. MEDIUM retains the 24 native energy bins, PSF integration and `edisp_bins=-2`. SHORT uses 60 bins in the likelihood’s source-count integral, retaining its saved unbinned response and exposure.

Expected index shifts minimize a **source-only energy-spectrum Poisson expectation**, profiling normalization analytically. They omit spatial background competition and are explicitly projections, not actual pipeline refits. `full_likelihood_grid.json` separately supplies 160 actual absorbed fixed-index flux/UL fits (plus ten unabsorbed reference fits). Domínguez and Gilmore free-index refits use the full event/spatial likelihood. Their differences from the projections are expected.

## Stable integrals and statistical comparisons

Raw `response_short.json` and `response_medium.json` preserve Fermitools integrals, including a small unabsorbed quadrature offset (about 0.04% for Γ = 2). Do not use those raw fractions as precise physical transmission. `summarize_results.py` recomputes P and Q with 12001 log-energy quadrature nodes and interpolated native Fermitools τ; corrected values are in `response_and_bias.csv`. The response counts and fitted normalizations do not use this correction.

`physical_flux_thresholds.csv` solves continuous-z spectral-conversion thresholds using `ebltable`. The definition is (intrinsic − observed)/intrinsic, not (intrinsic/observed − 1). No photon threshold is crossed on the tested redshift interval. The saved error benchmarks are 477.4976/7007.9939 = 6.8136% for the SHORT Prefactor and 2.1900e−8/3.0358e−7 = 7.2139% for MEDIUM photon flux. The former is a normalization benchmark, not a reconstructed free-index integrated-flux covariance. Individual fixed-index profile uncertainties are also exported in `full_likelihood_bias.csv`.

## Full likelihood fitting and null validation

All non-target parameters are frozen at their saved window values. A bounded scalar likelihood optimization estimates normalization; profile endpoints use ΔlnL = 0.5 and 1.355. Free-index fits optimize normalization and Γ within 1–5, followed by the scalar/profile calculation at the optimum. No field source or diffuse normalization was allowed to absorb EBL curvature.

The installed binned DRM cache has a discontinuity at **exactly zero** target normalization. A zero-valued model gives an invalid null likelihood; approaching zero continuously agrees with source deletion. `likelihood_validation.json` records both primitives. Final fits use `like.Ts(..., reoptimize=False, approx=False)` source deletion to establish the null and avoid exact-zero numerical evaluation elsewhere. The original PowerLaw and zero-attenuation PowerLaw2 peaks agree to better than 6.2e−5 in log likelihood. MEDIUM’s reproduced TS is 615.626, matching the saved result. Initial affected products are segregated under `superseded_zero_norm/` and are not scientific results.

## Fine energy bins and the control source

Candidate bins are four per decade; MEDIUM pairs its native eight-per-decade bins so all selections use actual cached edges. Starting at high energy, adjacent bins merge until the broadband model predicts at least three source counts. Binning uses predicted counts, not observed fluctuations. This yields 10 SHORT, 8 MEDIUM and 8 control bins; there is no claim of four usable measurements per decade at high energy. Target Γ is fixed at the window’s broadband fitted value in each bin. Vertical detection errors are 68% likelihood-profile intervals; horizontal bars show actual bin widths.

For 3C 273, `gll_psc_v35.fit` identifies `4FGL J1229.0+0202`, ASSOC1 = `3C 273`, with a catalog LogParabola. In this scratch control it is promoted to the fitted target and modeled with a broadband PL, then PL×EBL; every other component, including the original field target, is frozen. This control does not reattenuate a frozen background source. The spectrum figure uses spectral evaluations exported directly from Fermitools, not an approximate plotted template.

## Upper limits and likelihood comparisons

R5 currently **displays** profile limits, while recipe metadata names Bayesian `calc_int` and the kernel stores both. This inconsistency is described, not changed. The only weak fine bin is 3C 273’s 5.62–100 GeV bin. Its plotted 95% limit uses the named Bayesian recipe; the profile alternative remains in the output.

`calc_int` was rerun with an immaterial positive normalization floor to avoid the exact-zero DRM issue. It returned optimizer status 0 and the correct likelihood peak. Independent scipy quadrature of the same likelihood gives q₉₅ = 8.64863 versus 8.64529 from `calc_int` (0.039% difference); q is in units of 1e−7 photon cm⁻² s⁻¹ over the reference band. The profile endpoint is q = 3.91187.

`binned_model_comparison.json` evaluates each broadband optimum in every fine bin, without fitting each hypothesis to already-compressed points. Binned sums equal full-band likelihoods to numerical precision. SHORT’s energy integration shifts the absolute sum by about 0.008, but changes 2ΔlnL by only 0.0011. Fixed-z PL and EBL models have equal parameter counts and are not treated as a nested Wilks test.

## Redshift evidence and high-energy statistics

GRB 090902B’s local HEASARC catalog row, `LAT_Localization_Systematics/data/heasarc_fermilgrb.csv:165`, states `gcn_name=GRB090902B, redshift=1.822`; its hash and extracted fields are in `redshift_evidence.json`. The MEDIUM field target has no verified local redshift in the inspected material. The 3C 273 value 0.158 is supplied by the brief and remains independently unverified here. Unknown/redshift-assumed values are never inserted into the live state.

Above 10/30/50 GeV, counts within 1° are SHORT 6/0/0, MEDIUM 0/0/0, and 3C 273 0/0/0. The full selected-event ROI has respectively 7/1/0, 32/8/3, and 14/1/0. These are aperture counts, not source-membership probabilities; selected MEDIUM ROIs extend outside the smaller binned likelihood image. The fine-bin fits themselves use the proper likelihood footprint.

## Options, identity and catalog background provenance

The recommended engineering boundary for a future decision is R5. Option (a) is presentation-only. Option (b) needs a new R5 fit/export adapter because protected `fit_g2` assumes Prefactor and hard-codes a PL energy/photon conversion; wrapping the XML alone is insufficient. Option (c) adds versioned derived fields, with explicit intrinsic-shape and redshift assumptions and no claim to an absorbed-fit likelihood limit.

Today the snapshot hash includes redshift indirectly, but `r5_state.py:186–201` triggers new anchors only for position, timing, class or scheduling changes. A redshift-only update does not force a science rerun. Option (b) must carry effective z/provenance and table/model hashes into the plan/science digest and invalidate fitted products deliberately. Option (c) updates the derived-product digest while retaining the observed parent fit.

The catalog converter copies measured catalog shape parameters without redshift. No local authoritative catalog-paper excerpt establishing “observed, not intrinsic” was found. The usual observed-spectrum convention is therefore an explicit unverified premise for the advice not to attenuate frozen catalog backgrounds again.

## Reproduction, runtime and limitations

Run `zsh scripts/RERUN.sh` from any directory. It resolves paths from its own location, keeps temporary/PFILES/matplotlib/numba storage inside this study, activates threeML for Fermitools, and uses the existing live `fermitools.lock` opened read-only with an exclusive flock. No lock-file content is changed. EBL Python interpolation runs with the separately installed base Anaconda environment. Response cache sidecars bind input/table/function hashes; final manifests hash all relevant artifacts.

The recorded scientific sessions total 561.67 seconds; spectral probes/grids add only several seconds. There were 319 model-fit cases including discarded first passes and validation, 251 retained cases, one extra Bayesian global optimization, and 160 source-only response projections. “Model-fit case” counts a free-index optimization plus its normalization/profile steps as one case; raw optimizer counters are in `costs.json`. These are repeated fits of three saved windows, not 319 independent observations.

Conclusions are conditional on these responses, frozen backgrounds, modeled Γ range and z ≤ 4. In particular, a late-time variable catalog neighbor can affect a frozen-background field independently of EBL. No universal redshift cutoff, robust EBL detection, or intrinsic flux for a redshift-unknown event is claimed.
