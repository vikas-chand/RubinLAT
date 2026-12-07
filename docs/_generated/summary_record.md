<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [AT2026nlu SUMMARY r5](../_static/gallery/data/live/products/AT2026nlu/SUMMARY/SUMMARY.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `rows` | array | `1 entries` |
| `rows[0].TS_raw` | float | `3.5106` |
| `rows[0].TS_g2` | float | `3.5106` |
| `rows[0].ts_dof` | int | `1` |
| `rows[0].TS_free` | NoneType | `null` |
| `rows[0].photon_flux` | float | `2.4351e-09` |
| `rows[0].photon_flux_err` | float | `1.9102e-09` |
| `rows[0].energy_flux` | float | `2.6966e-12` |
| `rows[0].energy_flux_err` | float | `2.1162e-12` |
| `rows[0].npred` | float | `22.743` |
| `rows[0].gamma` | float | `2` |
| `rows[0].gamma_err` | float | `0` |
| `rows[0].gamma_fixed` | bool | `true` |
| `rows[0].fit_status` | int | `0` |
| `rows[0].fit_qc.ret_code` | int | `0` |
| `rows[0].fit_qc.free_params` | array | `9 entries` |
| `rows[0].fit_qc.free_params[0].source` | str | `"4FGL J2314.0+1445"` |
| `rows[0].fit_qc.free_params[0].param` | str | `"Prefactor"` |
| `rows[0].fit_qc.free_params[0].value` | float | `0.51516` |
| `rows[0].fit_qc.free_params[0].error` | float | `0.29884` |
| `rows[0].fit_qc.free_params[0].min` | float | `0.0001` |
| `rows[0].fit_qc.free_params[0].max` | float | `10000` |
| `rows[0].fit_qc.free_params[0].at_bound` | bool | `false` |
| `rows[0].fit_qc.free_params[0].error_ok` | bool | `true` |
| `rows[0].fit_qc.nuisance_at_bound` | array | `0 entries` |
| `rows[0].fit_qc.bad_errors` | array | `0 entries` |
| `rows[0].fit_qc.covariance_available` | bool | `true` |
| `rows[0].fit_qc.bound_tol_rel` | float | `0.001` |
| `rows[0].fit_qc.minuit.user_valid` | bool | `true` |
| `rows[0].fit_qc.minuit.has_covariance` | bool | `true` |
| `rows[0].fit_qc.minuit.covariance_status` | int | `3` |
| `rows[0].fit_qc.minuit.minimum_valid` | bool | `true` |
| `rows[0].fit_qc.minuit.covariance_accurate` | bool | `true` |
| `rows[0].fit_qc.minuit.edm` | float | `0.0002533` |
| `rows[0].fit_qc.status` | str | `"PASS"` |
| `rows[0].fit_qc_status` | str | `"PASS"` |
| `rows[0].normalization_fit_starts` | array | `1 entries` |
| `rows[0].normalization_fit_starts[0].target_norm_start` | float | `1` |
| `rows[0].normalization_fit_starts[0].nuisance_factor` | float | `1` |
| `rows[0].normalization_fit_starts[0].status` | int | `0` |
| `rows[0].emin_mev` | float | `100` |
| `rows[0].emax_mev` | float | `1e+05` |
| `rows[0].ul95_profile` | float | `6.0903e-09` |
| `rows[0].ul95_bayesian` | float | `6.7153e-09` |
| `rows[0].ul_reference_gamma` | float | `2` |
| `rows[0].ul_cl` | float | `0.95` |
| `rows[0].profile_status` | str | `"ok"` |
| `rows[0].profile_flux` | array | `80 entries` |
| `rows[0].profile_loglike` | array | `80 entries` |
| `rows[0].profile_fit_status` | array | `80 entries` |
| `rows[0].TS_raw_after_scan` | float | `3.5106` |
| `rows[0].profile_peak_delta` | float | `-0.010182` |
| `rows[0].profile_peak_loglike` | float | `-41378` |
| `rows[0].profile_grid_status` | str | `"COMPLETE"` |
| `rows[0].profile_failed_indices` | array | `0 entries` |
| `rows[0].bayesian_status` | str | `"ok"` |
| `rows[0].bayesian_diagnostics.all_frozen` | bool | `false` |
| `rows[0].bayesian_diagnostics.ul_frac` | float | `0.95` |
| `rows[0].bayesian_diagnostics.ul_flux` | float | `6.7153e-09` |
| `rows[0].bayesian_diagnostics.ul_value` | float | `0.67193` |
| `rows[0].bayesian_diagnostics.ul_trapz` | float | `0.68927` |
| `rows[0].bayesian_diagnostics.ul_spl` | float | `0.67193` |
| `rows[0].bayesian_diagnostics.peak_fitstatus` | int | `0` |
| `rows[0].bayesian_diagnostics.peak_value` | float | `0.24115` |
| `rows[0].bayesian_diagnostics.peak_dvalue` | float | `0.19068` |
| `rows[0].bayesian_diagnostics.peak_loglike` | float | `-41378` |
| `rows[0].bayesian_diagnostics.prof_ul_frac1` | float | `0.95` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL1` | float | `-1.9207` |
| `rows[0].bayesian_diagnostics.prof_ul_value1` | float | `0.7021` |
| `rows[0].bayesian_diagnostics.prof_ul_frac2` | float | `0.9` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL2` | float | `-1.3528` |
| `rows[0].bayesian_diagnostics.prof_ul_value2` | float | `0.61777` |
| `rows[0].bayesian_diagnostics.flux_emin` | float | `100` |
| `rows[0].bayesian_diagnostics.flux_emax` | float | `1e+05` |
| `rows[0].energy_ul95_profile` | float | `6.7472e-12` |
| `rows[0].energy_ul95_bayesian` | float | `7.4395e-12` |
| `rows[0].display` | str | `"UL95"` |
| `rows[0].window` | str | `"sn"` |
| `rows[0].met_start` | float | `799502436.000` |
| `rows[0].met_stop` | float | `814502729.976` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| model_g2.xml | `model_g2.xml` | `83cf81ac4c8562d3eba14b6e29b7719173aed10763d7a2cae21e8a8bfcf22eab` |
| measurements.csv | `measurements.csv` | `b263f5a9d1d4f6dbdd3eae9c9fd8d58fcf0bc0f8f17db0c589a83f03e2565d0f` |
| data JSON | `values.json` | `0e907e73c3ee5417d62fa293d1b94d028a8083080247bf806c9745201cee784c` |
| figure png | `summary.png` | `e188a78120f0202a5be6b76e833c367765a3aa42c9c422aa906313feaa0fdef2` |
| figure pdf | `summary.pdf` | `5e0aec171c02e584ce57537d0fda362049af4c8c205c346245ecbac061814afa` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
