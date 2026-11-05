(products)=
# Product guide

Each event page follows the pipeline's XRT-style layout. Use its Summary first. Read the flags and data maturity before interpreting a flux point or a limit. The Data page gives the files behind each result.

```{toctree}
:maxdepth: 1

summary
image
position
lightcurve
spectrum
flash
coincidences
data
checkpoints
../guides/recipes
../guides/quality
../guides/ebl
../guides/provenance
```

(not-in-lat-view)=
## Not in LAT view

`no_exposure` means the window has no retained LAT livetime at the target. The page prints “not in LAT view”. It provides neither a flux nor an upper limit. `waiting_data` means coverage has not reached the window; `excluded_sun` means the Sun cut removed the usable exposure. These outcomes are distinct. See [quality flags](../guides/quality.md).

(upper-limits)=
## Upper limits

The follow-up products display a 95% profile-likelihood limit at fixed photon index Γ=2. The kernel finds the first converged crossing at a log-likelihood decrease of 1.355 above the maximum. It interpolates in log flux. The grid has 80 points from 10⁻¹¹ to 10⁻³ ph cm⁻² s⁻¹. `NO_CROSSING` is “UL above grid”, not the grid endpoint.

For an exposed window with zero selected photons, R5 uses the analytic limit `2.9957 / exposure`. The exposure integrates the Γ=2 spectrum across the energy band. Zero exposure gives no limit. The separately stored Bayesian diagnostic and the legacy regression's Bayesian limit use different estimators; do not interchange them.

(ts-map-estimator)=
## TS map estimator

The map uses a free index over Γ∈[1,3.5], labelled as descriptive two-degree-of-freedom TS. It differs from the fixed-Γ=2 TS used for flux decisions. The pipeline detects isolated low pixels, refits them from several starting points, and saves the raw map, repaired map and masks. Read the [Position guide](position.md) before using contours.

(quality-flags)=
## Quality flags

A flux point requires TS_g2 ≥ 4, fixed-index QC PASS and no `fit_failed` outcome. Sun and Moon proximity and neighbour warnings describe possible contamination; a fit can pass its optimizer checks and still need review. At-bound nuisance parameters can fail QC. The [flag guide](../guides/quality.md) distinguishes warnings, exclusions, unavailable results and failures.

(ebl-labelling)=
## EBL labelling

These products do not apply an extragalactic-background-light attenuation correction. Round 14 will add the wording “observed, not EBL-corrected” and finer Spectrum bins. Those page changes are **briefed, not built** at this baseline. See [EBL labelling](../guides/ebl.md).

(systematics)=
## Systematics

The product pages do not adopt a numerical LAT localization systematic. The PI has not adopted a value for these pages. A statistical contour alone does not include that uncertainty. Older regression reports can contain historical `sigma_sys_deg` values; they are not an adopted product-page correction.

(revisions)=
## Revisions

`rN` identifies a revision, not a significance. Individual product and immutable map pages use the selected product record's revision. Event and Data pages, and assembled R5 light curves, use a persistent event-site counter. These counters can differ. PROVISIONAL and FINAL describe the retained acquisition evidence; FINAL in an archival replay does not make it a live result. See [provenance and revisions](../guides/provenance.md).
