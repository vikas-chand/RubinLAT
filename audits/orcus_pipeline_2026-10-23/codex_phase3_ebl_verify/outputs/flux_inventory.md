# E1: complete flux/reporting inventory

Quoted source lines are in [source_evidence.md](source_evidence.md). Paths below are relative to W. A plain `PowerLaw` at `engine/prep.py:50` reaches SHORT/MEDIUM/LONG via `engine/r5_recipes.py:59`. No EBL/opacity/absorption term occurs in the science code search. The redshift-only source hits are ingestion/storage (`engine/orcus.py:175`, `engine/connector.py:67`). No source or report was edited.

| Producing or reporting surface | Photon quantity | Energy quantity | Source |
|---|---|---|---|
| Common fixed-Γ likelihood kernel | `photon_flux`, `photon_flux_err`; profile and Bayesian photon UL | `energy_flux`, `energy_flux_err` in erg cm⁻² s⁻¹ | `engine/product_likelihood.py:140` and `:148`; limits `:157` |
| R4 SUMMARY GRB/precursor/afterglow or SN/full rows | Kernel fluxes/ULs retained | Kernel integrated energy flux retained | `engine/products.py:131` |
| R4 LIGHTCURVE each time-bin `fit.json` and row | Kernel fluxes/ULs | Kernel integrated energy flux/errors | `engine/product_science.py:322` and `:326` |
| R4/R5 SPECTRUM each band `fit.json`, partial spectrum, rows | Kernel band fluxes/ULs | Integrated band energy flux/errors plus `e2dnde`, error, UL derived from photon flux | `engine/product_science.py:337`, `:343`, `:351`, `:358` |
| R4 `measurements.csv`, `values.json` | All row photon fields | All row energy fields | `engine/products.py:93`, `:188`, `:195`; rebuilt products `:362` |
| R4 current and revision product JSON | `numbers` and linked fit artifacts | Same full `numbers` | `engine/product_store.py:159` and `:163` |
| R4 PDF report summary | Photon flux/errors and both ULs | Energy flux and error explicitly printed | `engine/product_render.py:188` and `:191` |
| R4 HTML product pages | Tables, full numbers JSON, downloadable JSON/CSV | Same energy fields in tables and full diagnostics | `engine/product_render.py:255` and `:260` |
| R4 Orcus annotation payload file | Photon flux and both ULs | Explicit `energy_flux` | `engine/product_render.py:146` and `:149`; comment text only summarizes verdict |
| R4/R5 spectrum figures, and PDF embedding of them | Photon-derived spectral measurement | E²dN/dE and limits, **not** integrated band energy flux | `engine/product_render.py:105`, `:114`, `:200`; R5 adapter `engine/r5_runner.py:49` and `:59` |
| R5 immutable SUMMARY/SPECTRUM `record.json`, `current.json` | Returned kernel fields | Energy fields persist inside `numbers` when supplied | `engine/r5_products.py:63`, `:68`, `:72` |
| R5 measurement tables/site/lightcurve | Photon `flux` and profile `UL95` displayed | Integrated energy flux omitted from this summary display (still in record JSON) | `engine/r5_render.py:42`, `:65`, `:95`, `:102` |
| Legacy SHORT/free-index and SN likelihood result; Markdown, TSV/site result rows | `flux`, `flux_err`, `upper_limit` | No integrated energy flux field in this path | `engine/rubinlat_search.py:278`, `:355`, `:625`; `engine/results.py:22` |
| XML validation reconstruction (diagnostic) | Analytic PL photon flux/errors | Analytic PL energy flux/errors | `engine/product_validate.py:21` and `:38` |

The common fit returns Γ=2 photon **and energy** fluxes. The free-index branch (`product_likelihood.py:224`; `r5_recipes.py:144`) changes spectral index/characterization only, preserving those fixed-index outputs. Profile and Bayesian limits operate on the same unabsorbed target; the zero-count branch is `2.9957/exposure` (`r5_recipes.py:125`). There is no separately reported integrated **energy-flux UL** in this inventory; the spectral E²dN/dE UL is a conversion of a photon UL.

“Observed, not EBL-corrected” is the right interpretation, conditional on a plain-PL model. It does not guarantee an unbiased physical observed energy flux if the actual spectrum curves. For the study's fixed-index comparisons, with P and Q the photon and energy transmission fractions, respectively:

- Intrinsic photon underestimate = 1 − A_plain/A_EBL.
- Signed observed photon bias = A_plain/(A_EBL P) − 1; negative in the tested Γ=2 examples.
- Signed observed energy bias = A_plain/(A_EBL Q) − 1; positive in the tested Γ=2 examples.

These are the study's actual definitions; no sign reversal was found. Its 5% energy-loss threshold is 1−Q=0.05, **not** a measured fit/UL bias or Q⁻¹−1=0.05.

The nine protected files are `pipeline_stages.py`, `product_likelihood.py`, `product_science.py`, `prep.py`, `rubinlat_search.py`, `profiles.py`, and the three `regress_{emptyfield,grb090902b,sn2017egm}.py` files in `engine/`. Preparation, fit, spectral conversion and legacy reporting intersect that set. Reporting additions would also need the non-kernel R4/R5 surfaces listed above.
