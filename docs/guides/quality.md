# Recipes and quality flags

The stored recipe and QC fields govern interpretation. A blue point alone does not establish a counterpart. Older phase-2 records predate some R5 checks; retain their recorded scope.

| Label or field | Meaning and action |
|---|---|
| `fit_qc.status=PASS` | The fixed-index fit passes the applicable optimizer, covariance, error and bound checks. It is still subject to contamination warnings. |
| `QC_FAIL`, `fit_failed` | The page keeps diagnostics but does not display a scientific flux or UL in its assembled light curve. |
| `free_fit_qc=FAIL` | The free-index result fails. The separately evaluated fixed-index result can remain usable. |
| At-bound | R5 fails a nuisance within 0.001 relative distance or one reliable parameter error of a finite bound. Missing, nonfinite or nonpositive errors fail closed. The target's lower normalization bound alone is exempt. |
| Sun warning | The default warning angle is 25°. SHORT flags proximity without cutting times. MEDIUM and LONG remove times with Sun separation ≤25° by default. |
| Sun cut fraction | The removed fraction refers to the window's pre-cut good time. `excluded_sun` is not a flux limit. |
| Moon warning | The default warning angle is 15°. No Moon time cut is applied. R5 uses a local built-in ephemeris. |
| Neighbour warning | For MEDIUM/LONG, the diagnostic selects catalog sources within 5° that are above the catalog median Flux1000 or its variability threshold. It uses a 1° aperture above 1 GeV and inclusive one-sided Poisson tails; either a signed excess or deficit beyond 3σ can warn. It does not refit the likelihood or change the recipe. |
| `not in LAT view` | No retained in-view LAT livetime; no flux or UL. |
| `waiting_data` | The acquisition has not covered the interval. |
| `UL above grid` | No converged profile crossing; the grid endpoint is not a limit. |
| `PROVISIONAL` / `FINAL` | Data-maturity states, independent of whether the record is a replay or live. |
| `rN` | A product-record or event-site revision, as labelled in the header. |

The neighbour residual compares counts with the total frozen-model prediction, including diffuse emission and the fitted target. It is not a deblended source-flux measurement and is not corrected for trials. The neighbour diagnostic uses only contained apertures in the native model footprint. Missing model support cannot establish a quiet neighbour. The Sun and Moon angles use retained time coverage; inspect their status fields when unavailable. Warnings do not themselves calibrate a detection significance.

See [Position](../products/position.md) for dropout and map-seed flags, and [provenance](provenance.md) for revisions and historical diagnostics.
