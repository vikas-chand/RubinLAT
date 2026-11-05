EBL: ABSENT; flux bias >5% above z = not reached through 4 (SHORT) and not reached through 4 (MEDIUM); live events with redshift 1 of 48; live ledger sha unchanged: yes

The headline concerns **0.1–100 GeV photon flux and photon-flux upper limits**, for Γ = 1.899–3.317 and the two tested EBL models. Energy flux behaves differently. This is a study, not an implementation.

**E1 — Current interpretation.** All three R5 recipes construct the target with `prep._target_block`, a plain `PowerLaw` (`engine/prep.py:50–56`; `engine/r5_recipes.py:59–74`). `prep.py:71` is Galactic diffuse normalization, not a second target spectrum. R5 summaries fix Γ = 2; MEDIUM/LONG additionally refit Γ above TS ≥ 10, retaining the Γ = 2 flux/UL (`r5_recipes.py:129–153`; `product_likelihood.py:122–155,224–247`). SHORT’s legacy regression fits Γ freely. Neither route introduces absorption. The displayed profile UL, supplementary Bayesian UL, and zero-count analytic UL are also unabsorbed-model estimates (`product_likelihood.py:157–223`; `r5_recipes.py:122–126`; `r5_render.py:42`). Fluxes are **observed, not EBL-corrected**, conditional on the fitted spectral shape; they are not intrinsic fluxes. The fit/model/product kernels and profiles lie among the nine protected files. Orcus stores redshift (`orcus.py:175–179`; `connector.py:67`) but no fitting code consumes it. [Quoted source evidence](outputs/source_evidence.md).

**E2 — Optical depth.** Fermitools and independently installed Python `ebltable` evaluated Domínguez 2011 and Gilmore 2012 fiducial. Maximum transmission disagreements are 0.56 and 0.33 percentage points; median relative τ differences where τ ≥ 0.01 are 0.28% and 0.48% (maxima 5.12%/3.73%, chiefly near onset). These are independent interpolation implementations, not independent measurements. Saldana-Lopez 2021 is an additional Python model comparison. [Figure](figures/ebl_optical_depth.pdf), [PNG](figures/ebl_optical_depth.png), [full τ grid](outputs/optical_depth.csv).

| z | τ = 1 energy, Domínguez (GeV) | Gilmore (GeV) |
|---:|---:|---:|
| 0.03 | 10025 | 10834 |
| 0.1 | 926 | 890 |
| 0.3 | 322 | 290 |
| 0.5 | 212 | 182 |
| 1 | 118 | 87.5 |
| 2 | 70.4 | 37.4 |
| 3 | 58.3 | 24.1 |
| 4 | 55.4 | 19.0 |

Values above 100 GeV are outside the pipeline band; no horizon was extrapolated beyond a model table. [Both implementations’ horizons](outputs/tau1_horizon.csv).

**E3 — Response and fits.** We reused the 1300 s GRB 090902B SHORT regression and a detected 2,000,000 s MEDIUM field target at MG1 J123931+0443. Counts include their saved exposure/PSF response and MEDIUM energy dispersion. At Γ = 2, z = 4, entries below are percentages, Domínguez / Gilmore:

| Window | Expected counts lost | Intrinsic photon-flux underestimate | Intrinsic profile-UL underestimate |
|---|---:|---:|---:|
| SHORT | 0.285 / 1.027 | 0.285 / 0.921 | 0.285 / 0.928 |
| MEDIUM | 0.352 / 1.241 | 0.733 / 2.540 | 0.707 / 2.451 |

The last two columns compare actual fixed-index fits to the same real data. Across all tested Γ and z, their maximum changes are 1.50%/1.51% (SHORT flux/UL) and 3.82%/3.69% (MEDIUM). Thus neither the 5% threshold nor the saved 6.8% SHORT normalization / 7.2% MEDIUM flux-error benchmarks is crossed through z = 4. This is not a universal redshift bound for other spectra or fields. Source-only response projections soften a fitted index by up to 0.047/0.053; actual EBL refits harden Γ by up to 0.051/0.018 (SHORT/MEDIUM). [Every grid point, including observed versus intrinsic biases](outputs/full_likelihood_bias.csv); [count/index projections](outputs/response_and_bias.csv).

For a Γ = 2 spectrum, physical **energy-flux** loss exceeds 5% at z ≈ 1.18 (Domínguez), 0.84 (Gilmore), or 1.05 (Saldana-Lopez). It exceeds the two statistical benchmarks at z ≈ 1.50/1.58, 1.00/1.03, and 1.28/1.33 respectively. These are spectral conversions, not measured pipeline biases. In the real fits at z = 4, the plain-PL energy flux exceeds the absorbed observed energy flux by 13.4%/34.5% (SHORT) and 12.8%/32.3% (MEDIUM): extrapolating a PL across the absorbed tail matters. [Definitions and threshold table](outputs/METHODS.md).

**E3b — Fine spectra.** [Spectrum figure](figures/spectra_with_fine_bins.pdf) ([PNG](figures/spectra_with_fine_bins.png)) overlays genuine likelihood-bin measurements. Four bins/decade, merged using ≥3 predicted target counts, leave 10/8/8 bins for SHORT/MEDIUM/3C 273. Backgrounds remain frozen; each bin fixes Γ at its broadband fitted value. The one TS < 4 bin uses the recipe’s Bayesian 95% UL, with the R5 profile alternative retained. GRB z = 1.822 is locally verified; MEDIUM uses z = 0.5,1,2. For 3C 273, z = 0.158 comes from the brief and is **not independently verified offline**.

Summed-bin 2ΔlnL favoring EBL is 1.247 (SHORT), 0.025/0.096/0.264 (MEDIUM), and 0.0043 (3C 273). These are not significant model discriminations or calibrated TS significances. Counts above 10 GeV within 1° are only 6/0/0; above 30 GeV all are zero. [Likelihood comparisons](outputs/binned_model_comparison.json). Total: 319 model-fit cases including repeats/validation, 251 retained, plus one UL optimizer call; approximately 9.5 minutes recorded Fermitools time, serial under the live lock. [Costs](outputs/costs.json).

**E4 — Live census.** GRB: 0/19; FXT: 0/28; SLSN: 1/1. `ZTF26aaujcck` (II-SLSN / AT 2026kyv) has z = 0.03 and `redshift_origin = null`. Both normalized payload and raw source agree. [All 48 rows](outputs/live_redshifts.csv).

**E5 — PI options; nothing implemented.**

- **(a) Label observed fluxes/ULs.** Minimal presentation work; no fit model or science-identity change. Later redshift updates only metadata. No EBL default is applied.
- **(b) Fit absorption for known z.** Use Domínguez as the reproducible local default, Gilmore as model sensitivity. Requires R5 preparation/fitting/export adapters: installed `EblAtten::PowerLaw2` uses `Integral`, whereas the protected kernel expects `Prefactor`. Hash z, its provenance, model/table content, attenuation convention and recipe version into science identity. A later z addition/change must explicitly invalidate and refit affected windows, retaining earlier products; current reconciliation does not react to z alone. Cost: another spectral fit, usually reusable responses; no new free parameter if z/model are fixed.
- **(c) Keep observed fit; add derived intrinsic conversion.** Same default/model sensitivity, small numerical cost in R5 postprocessing. Version the derived result by parent fit plus z/model hashes; later z updates recompute only that result. Label the assumed intrinsic shape: a flux conversion is not an absorbed likelihood fit or a replacement likelihood UL.

All options leave protected files intact. Additional EBL attenuation of catalog backgrounds would double-count absorption **if** catalog spectra are observed fits; that convention was not independently documented in local material examined. The local converter copies catalog PL/LP parameters without redshift (`fgl_xml.py:31–62`); this provenance point remains flagged, not asserted as verified.

Reproduction: [scripts](scripts/RERUN.sh); [methods and limitations](outputs/METHODS.md); [preservation checks](outputs/preservation.json). No network, full test suite, commits, or pipeline edits.
