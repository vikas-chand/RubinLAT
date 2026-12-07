# Analysis and operating policies

This page collects the behavior that affects how an automatic follow-up is interpreted and operated. The linked guides explain the scientific consequences; the source links provide exact implementation details.

## Analysis policy

| Area | Current behavior | Details |
|---|---|---|
| Recipe selection | SHORT for windows ≤100000 s; MEDIUM above 100000 s through 30 d; LONG above 30 d. MEDIUM fixes nuisance parameters; LONG retains free diffuse and nearby catalog normalizations. | [Recipes](../guides/recipes.md) |
| Primary measurement | Fixed Γ=2. A flux point requires `TS_g2 ≥ 4` and passing fit quality. The display rule is not a calibrated discovery threshold. | [Light curve](../products/lightcurve.md) |
| Compute trigger | `TS_g2 ≥ 9` with passing fit quality in a measurement, or a recorded coincidence. This schedules extra analysis; it is not a trials-calibrated detection claim. | [Scheduling policy](../_static/source/engine/r5_policy.py) |
| Sun | Warn when minimum separation is <25° by default. MEDIUM/LONG remove times with separation ≤25°; SHORT remains flag-only. | [Quality flags](../guides/quality.md) |
| Moon | Warn when minimum separation is <15° by default; apply no time cut. An ecliptic-field assessment remains needed. | [Quality flags](../guides/quality.md) |
| Fit bounds | Apply the 0.001 relative-distance and one-parameter-error checks; the target's lower normalization bound alone is exempt. | [Quality checks](../_static/source/engine/r5_qc.py) |
| Neighbours | Evaluate the catalog-source aperture residual without changing the fitted likelihood or recipe. The warning is not corrected for multiple trials. | [Neighbour checks](../guides/quality.md#sun-moon-and-neighbouring-sources) |
| Position maps | Make bin maps for flux points and cumulative maps at the selected decade/end checkpoints and first trigger. Map scheduling is separate from the spectrum trigger. | [Position](../products/position.md) |
| Spectrum | Report observed fluxes without EBL correction. Finer energy bins and consistent EBL labelling on product pages are not implemented. | [Observed spectra and EBL](../guides/ebl.md) |

The current implementation uses TS maps. A changed compute threshold or a switch to PS maps is not implemented. MEDIUM/LONG reference validation, trials calibration and localization-systematic calibration remain incomplete; see [Validation](../validation.md).

## Operation and publication

| Area | Current behavior | Details |
|---|---|---|
| Parallel execution | Checkpoints can run in parallel worker processes. The default is one worker; a cluster backend is a separate deployment task. | [Configuration](configuration.md) |
| Repairs | Eligible operational repairs may be auto-approved by the supplied configuration after checks. Science code remains protected; failed checks or restricted changes are held. | [Repair controller](../_static/source/engine/autofix.py) |
| Product pages | Each event has product pages and an About-products guide. Two known presentation limits concern available data horizons and a missing demonstration index entry. | [Provenance](../guides/provenance.md#known-presentation-gaps) |
| Distribution | BSD-3-Clause; copyright 2026 Vikas Chand and RubinLAT contributors. | [Citation and acknowledgements](../citation.md) |

AI-assisted implementation and documentation are disclosed on the [citation page](../citation.md). Operational defaults and scientific validity are separate: a successful build or an automatically repaired run does not establish a scientific reference check.
