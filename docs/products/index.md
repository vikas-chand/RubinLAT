(products)=
# Product guide

RubinLAT presents each event through the same set of product pages. Start with **Summary**, check the result's quality and data maturity, then open the product that answers your question. **Data** provides the retained files and checksums behind the result.

| Product | Use it to |
|---|---|
| [Summary](summary.md) | Read the fixed-index TS, flux or upper limit for a window. |
| [Image](image.md) | See the selected photon counts, target and model sources. |
| [Position](position.md) | Inspect the TS surface and any reported localization. |
| [Light curve](lightcurve.md) | Follow fluxes, limits and gaps across time intervals. |
| [Spectrum](spectrum.md) | Compare measurements and limits across energy bands. |
| [Flash](flash.md) | Inspect the GRB photon-triplet diagnostic. |
| [Coincidences](coincidences.md) | Read the saved Orcus localization-membership query. |
| [Data](data.md) | Download available products and inspect their provenance. |

The [checkpoint guide](checkpoints.md) explains when these products are scheduled. Checkpoint follow-up and on-demand analysis have different scheduling and record formats; the relevant product pages explain both.

```{note}
The public repository includes example figures, generated field inventories and a pre-executed notebook. Complete example event pages, original records and downloadable bundles require a separately supplied gallery export. See the [gallery](../gallery.md) for availability.
```

## Product pages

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
```

(not-in-lat-view)=
## Not in LAT view

An interval without a plotted point is not necessarily an upper limit. Check its outcome:

| Outcome | Meaning | Scientific result |
|---|---|---|
| `no_exposure` | No retained LAT livetime at the target; the page says “not in LAT view”. | Neither a flux nor an upper limit. |
| `waiting_data` | Data coverage has not yet reached the requested window. | No completed measurement for that window. |
| `excluded_sun` | The Sun cut removed the usable exposure. | Neither a flux nor an upper limit. |

These outcomes are distinct from an exposed window with zero selected photons. See [quality flags](../guides/quality.md).

(upper-limits)=
## Upper limits

The follow-up products display a **95% profile-likelihood upper limit at fixed photon index Γ=2**. Above the flux at the likelihood maximum, the calculation finds the first converged crossing where the log likelihood has decreased by 1.355. It interpolates in log flux on a grid of 80 points from 10⁻¹¹ to 10⁻³ ph cm⁻² s⁻¹.

The fits along the grid from the maximum to the crossing must converge. A failed fit on that path gives `FIT_FAILED`; a failure after an established crossing does not invalidate that limit. `NO_CROSSING` is displayed as “UL above grid”. The grid endpoint is never substituted for an upper limit.

For an exposed window with zero selected photons, checkpoint follow-up uses the analytic limit `2.9957 / exposure`. The exposure integrates the Γ=2 spectrum across the energy band. Zero exposure gives no limit. The separately stored Bayesian diagnostic and the Bayesian limit in historical regression results use different estimators; do not interchange them with the displayed profile limit.

(ts-map-estimator)=
## TS map estimator

The map uses a free photon index over Γ∈[1,3.5], labelled as **descriptive two-degree-of-freedom TS**. Flux decisions use a separate fixed-Γ=2 TS. The pipeline detects isolated low pixels, attempts refits from several starting points, and saves the raw map, repaired map and masks. Read the [Position guide](position.md), including its validation caveats, before using contours.

(quality-flags)=
## Quality flags

A flux point requires **TS_g2 ≥ 4**, fixed-index **QC PASS**, and no `fit_failed` outcome. Sun and Moon proximity and neighbour warnings describe possible contamination: a fit can pass its optimizer checks and still need review. At-bound nuisance parameters can fail QC. A missing flag in an older record does not establish that the check passed. The [flag guide](../guides/quality.md) distinguishes warnings, exclusions, unavailable results and failures.

(ebl-labelling)=
## EBL labelling

These products do not apply an extragalactic-background-light attenuation correction. Explicit “observed, not EBL-corrected” labels on product pages and finer Spectrum bins are planned but **not implemented**. See [EBL labelling](../guides/ebl.md).

(systematics)=
## Systematics

No numerical LAT localization systematic is adopted on these product pages. A statistical contour alone does not include that uncertainty. Historical regression reports can contain `sigma_sys_deg` values; those values are not an adopted product-page correction.

(revisions)=
## Revisions

`rN` identifies a revision, not a significance. Individual product and immutable map pages use the selected product record's revision. Event and Data pages, and assembled checkpoint light curves, use a persistent event-site counter. These counters can differ.

**PROVISIONAL** and **FINAL** describe the retained acquisition evidence. FINAL in an archival replay does not make it a live result or establish that its science recipe is validated. See [provenance and revisions](../guides/provenance.md).
