Generated from [AT2026nlu SUMMARY r5](../_static/gallery/data/live/products/AT2026nlu/SUMMARY/SUMMARY.json). Record status: `built`; maturity: `PROVISIONAL`. This is a frozen demonstration record.

<details><summary>Inspect the generated field and file inventory</summary>

| Number field | Type | Stored example |
|---|---|---|
| `rows` | array | `1 entries` |
| `rows[0].TS_raw` | float | `3.5105979834188474` |
| `rows[0].TS_g2` | float | `3.5105979834188474` |
| `rows[0].ts_dof` | int | `1` |
| `rows[0].TS_free` | NoneType | `null` |
| `rows[0].photon_flux` | float | `2.4350953845234575e-09` |
| `rows[0].photon_flux_err` | float | `1.9102324415921643e-09` |
| `rows[0].energy_flux` | float | `2.696631952646947e-12` |
| `rows[0].energy_flux_err` | float | `2.1162469001847717e-12` |
| `rows[0].npred` | float | `22.742787300897085` |
| `rows[0].gamma` | float | `2.0` |
| `rows[0].gamma_err` | float | `0.0` |
| `rows[0].gamma_fixed` | bool | `true` |
| `rows[0].fit_status` | int | `0` |
| `rows[0].fit_qc.ret_code` | int | `0` |
| `rows[0].fit_qc.free_params` | array | `9 entries` |
| `rows[0].fit_qc.free_params[0].source` | str | `"4FGL J2314.0+1445"` |
| `rows[0].fit_qc.free_params[0].param` | str | `"Prefactor"` |
| `rows[0].fit_qc.free_params[0].value` | float | `0.5151622777252771` |
| `rows[0].fit_qc.free_params[0].error` | float | `0.2988363701847692` |
| `rows[0].fit_qc.free_params[0].min` | float | `0.0001` |
| `rows[0].fit_qc.free_params[0].max` | float | `10000.0` |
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
| `rows[0].fit_qc.minuit.edm` | float | `0.0002532959833738644` |
| `rows[0].fit_qc.status` | str | `"PASS"` |
| `rows[0].fit_qc_status` | str | `"PASS"` |
| `rows[0].normalization_fit_starts` | array | `1 entries` |
| `rows[0].normalization_fit_starts[0].target_norm_start` | float | `1.0` |
| `rows[0].normalization_fit_starts[0].nuisance_factor` | float | `1.0` |
| `rows[0].normalization_fit_starts[0].status` | int | `0` |
| `rows[0].emin_mev` | float | `100.0` |
| `rows[0].emax_mev` | float | `100000.0` |
| `rows[0].ul95_profile` | float | `6.09031225466276e-09` |
| `rows[0].ul95_bayesian` | float | `6.715274559999804e-09` |
| `rows[0].ul_reference_gamma` | float | `2.0` |
| `rows[0].ul_cl` | float | `0.95` |
| `rows[0].profile_status` | str | `"ok"` |
| `rows[0].profile_flux` | array | `80 entries` |
| `rows[0].profile_loglike` | array | `80 entries` |
| `rows[0].profile_fit_status` | array | `80 entries` |
| `rows[0].TS_raw_after_scan` | float | `3.5105979834188474` |
| `rows[0].profile_peak_delta` | float | `-0.010181660036323592` |
| `rows[0].profile_peak_loglike` | float | `-41377.629545552525` |
| `rows[0].profile_grid_status` | str | `"COMPLETE"` |
| `rows[0].profile_failed_indices` | array | `0 entries` |
| `rows[0].bayesian_status` | str | `"ok"` |
| `rows[0].bayesian_diagnostics.all_frozen` | bool | `false` |
| `rows[0].bayesian_diagnostics.ul_frac` | float | `0.95` |
| `rows[0].bayesian_diagnostics.ul_flux` | float | `6.715274559999804e-09` |
| `rows[0].bayesian_diagnostics.ul_value` | float | `0.671927066138952` |
| `rows[0].bayesian_diagnostics.ul_trapz` | float | `0.6892731146174892` |
| `rows[0].bayesian_diagnostics.ul_spl` | float | `0.671927066138952` |
| `rows[0].bayesian_diagnostics.peak_fitstatus` | int | `0` |
| `rows[0].bayesian_diagnostics.peak_value` | float | `0.24115476587871498` |
| `rows[0].bayesian_diagnostics.peak_dvalue` | float | `0.19067846177861023` |
| `rows[0].bayesian_diagnostics.peak_loglike` | float | `-41377.629319290005` |
| `rows[0].bayesian_diagnostics.prof_ul_frac1` | float | `0.95` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL1` | float | `-1.920729410347062` |
| `rows[0].bayesian_diagnostics.prof_ul_value1` | float | `0.7020994964104308` |
| `rows[0].bayesian_diagnostics.prof_ul_frac2` | float | `0.8999999999999999` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL2` | float | `-1.3527717270477064` |
| `rows[0].bayesian_diagnostics.prof_ul_value2` | float | `0.6177727428145104` |
| `rows[0].bayesian_diagnostics.flux_emin` | float | `100.0` |
| `rows[0].bayesian_diagnostics.flux_emax` | float | `100000.0` |
| `rows[0].energy_ul95_profile` | float | `6.747166210050175e-12` |
| `rows[0].energy_ul95_bayesian` | float | `7.439532113932497e-12` |
| `rows[0].display` | str | `"UL95"` |
| `rows[0].window` | str | `"sn"` |
| `rows[0].met_start` | float | `799502436.000315` |
| `rows[0].met_stop` | float | `814502729.975526` |

Arrays of objects show their first element below the array count. The linked JSON retains all elements.

| Retained file role | Filename | SHA256 |
|---|---|---|
| model_g2.xml | `model_g2.xml` | `83cf81ac4c8562d3eba14b6e29b7719173aed10763d7a2cae21e8a8bfcf22eab` |
| measurements.csv | `measurements.csv` | `b263f5a9d1d4f6dbdd3eae9c9fd8d58fcf0bc0f8f17db0c589a83f03e2565d0f` |
| data JSON | `values.json` | `0e907e73c3ee5417d62fa293d1b94d028a8083080247bf806c9745201cee784c` |
| figure png | `summary.png` | `e188a78120f0202a5be6b76e833c367765a3aa42c9c422aa906313feaa0fdef2` |
| figure pdf | `summary.pdf` | `5e0aec171c02e584ce57537d0fda362049af4c8c205c346245ecbac061814afa` |

The full record stores each original path, byte count and checksum. The gallery resolves downloads inside its frozen copy; original absolute paths are provenance.

</details>
