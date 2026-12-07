# Quality flags and usable measurements

Read the stored recipe, fit quality and coverage together before using a flux or upper limit. A plotted point alone does not establish a counterpart. Older records can predate some quality checks; use the checks recorded for that measurement.

## Start with the fit and coverage

| Label or field | Meaning | How to use it |
|---|---|---|
| `fit_qc.status=PASS` | The primary fixed-index result passes its applicable quality checks. For an optimized fit these include optimizer, covariance, parameter-error and bound checks. | Check contamination warnings as well. The analytic zero-count path also records `PASS`; it does not perform an optimizer fit. |
| `QC_FAIL`, `fit_failed` | The measurement failed its fit or quality checks. | Diagnostics are retained, but the assembled light curve suppresses its scientific flux and upper limit. |
| `free_fit_qc.status=FAIL` | The separate free-index refinement failed. | The independently checked fixed-index result can remain usable. |
| `not in LAT view` | No retained in-view LAT livetime. | No flux or upper limit is available. |
| `waiting_data` | The acquisition has not covered the interval. | Wait for coverage; this is not a non-detection. |
| `excluded_sun` | The Sun exclusion removed the usable interval. | Do not interpret it as a flux limit. |
| `UL above grid` | No converged profile crossing was found. | The last sampled grid point is not an upper limit. |

For the checkpoint light curve, a flux point requires `TS_g2 ≥ 4`, `fit_qc.status=PASS` and an outcome other than `fit_failed`. This is a display rule, not a calibrated discovery threshold. See [Light curve](../products/lightcurve.md) for fluxes, limits and explicit gaps.

### Parameters near a bound

The checkpoint analysis fails a free nuisance parameter within **0.001 relative distance** or **one reliable parameter error** of a finite bound. An error is reliable only if it is finite and positive; missing, nonfinite or nonpositive errors fail closed when a finite bound is present. The target's lower normalization bound alone is exempt. The exemption does not cover its upper bound or an unreliable error.

Source: [quality-check implementation](../_static/source/engine/r5_qc.py). The analytic zero-count path and fixed/free-index separation are defined in the [measurement implementation](../_static/source/engine/r5_recipes.py).

## Sun, Moon and neighbouring sources

| Diagnostic | Default policy | Interpretation |
|---|---|---|
| Sun proximity | Warn when the minimum separation is **<25°**. SHORT flags proximity without removing times; MEDIUM and LONG remove times with separation **≤25°**. | The cut fraction refers to the window's **pre-Sun-cut in-view livetime**. |
| Moon proximity | Warn when the minimum separation is **<15°**; apply no Moon time cut. A local built-in ephemeris supplies the Moon position. | Inspect the status when an angle is unavailable. |
| Neighbour residual | MEDIUM/LONG only; select catalog sources within 5° whose `Flux1000` exceeds the catalog median or whose variability index exceeds the catalog threshold. | A warning identifies a possible background-model problem; it does not change the recipe or refit the likelihood. |

Sun and Moon angles use good-time coverage **before the Sun cut**, without the target in-view restriction. Mean angles are livetime weighted. An unavailable diagnostic does not establish an absence of contamination; inspect its status field. See the [Sun-angle calculation](../_static/source/engine/r5_data.py) and [Moon-angle calculation](../_static/source/engine/r5_moon.py).

The neighbour check compares counts in a **1° aperture at energies ≥1 GeV** with a separate model evaluation. It resets catalog-source parameters to their original values and retains the fitted target and diffuse components. In LONG, the diffuse normalizations can therefore remain fitted. The fitted likelihood object, XML and recipe remain unchanged.

Inclusive one-sided Poisson tails provide a signed normal-equivalent residual. Either an excess or a deficit **strictly beyond 3σ** can warn. Only fully contained apertures in the native model footprint are evaluated. A missing catalog source or unsupported aperture is skipped; it cannot establish a quiet neighbour. This is a residual of the total model, not a deblended source-flux measurement, and it is not corrected for trials across sources or windows. See [the neighbour implementation](../_static/source/engine/r5_neighbours.py).

## Maturity and revision labels

`PROVISIONAL` and `FINAL` describe data maturity, independently of whether a result comes from live operation or an archival replay. `rN` identifies either a product-record revision or an event-site revision, as labelled in the header. Neither label replaces the fit-quality checks.

See [Position](../products/position.md) for dropout and map-seed flags, and [Provenance and revisions](provenance.md) for record history and maturity evidence.
