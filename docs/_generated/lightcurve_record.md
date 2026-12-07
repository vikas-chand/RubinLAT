<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [AT2026nlu LIGHTCURVE r4](../_static/gallery/data/live/products/AT2026nlu/LIGHTCURVE/LIGHTCURVE.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `rows` | array | `3 entries` |
| `rows[0].TS_raw` | float | `0.19545` |
| `rows[0].TS_g2` | float | `0.19545` |
| `rows[0].ts_dof` | int | `1` |
| `rows[0].TS_free` | NoneType | `null` |
| `rows[0].photon_flux` | float | `1.267e-09` |
| `rows[0].photon_flux_err` | float | `2.9964e-09` |
| `rows[0].energy_flux` | float | `1.4031e-12` |
| `rows[0].energy_flux_err` | float | `3.3196e-12` |
| `rows[0].npred` | float | `4.9196` |
| `rows[0].gamma` | float | `2` |
| `rows[0].gamma_err` | float | `0` |
| `rows[0].gamma_fixed` | bool | `true` |
| `rows[0].fit_status` | int | `0` |
| `rows[0].fit_qc.ret_code` | int | `0` |
| `rows[0].fit_qc.free_params` | array | `9 entries` |
| `rows[0].fit_qc.free_params[0].source` | str | `"4FGL J2314.0+1445"` |
| `rows[0].fit_qc.free_params[0].param` | str | `"Prefactor"` |
| `rows[0].fit_qc.free_params[0].value` | float | `0.45502` |
| `rows[0].fit_qc.free_params[0].error` | float | `0.44988` |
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
| `rows[0].fit_qc.minuit.edm` | float | `0.00030419` |
| `rows[0].fit_qc.status` | str | `"PASS"` |
| `rows[0].fit_qc_status` | str | `"PASS"` |
| `rows[0].normalization_fit_starts` | array | `1 entries` |
| `rows[0].normalization_fit_starts[0].target_norm_start` | float | `1` |
| `rows[0].normalization_fit_starts[0].nuisance_factor` | float | `1` |
| `rows[0].normalization_fit_starts[0].status` | int | `0` |
| `rows[0].emin_mev` | float | `100` |
| `rows[0].emax_mev` | float | `1e+05` |
| `rows[0].ul95_profile` | float | `7.2523e-09` |
| `rows[0].ul95_bayesian` | float | `8.7951e-09` |
| `rows[0].ul_reference_gamma` | float | `2` |
| `rows[0].ul_cl` | float | `0.95` |
| `rows[0].profile_status` | str | `"ok"` |
| `rows[0].profile_flux` | array | `80 entries` |
| `rows[0].profile_loglike` | array | `80 entries` |
| `rows[0].profile_fit_status` | array | `80 entries` |
| `rows[0].TS_raw_after_scan` | float | `0.19545` |
| `rows[0].profile_peak_delta` | float | `-0.00032983` |
| `rows[0].profile_peak_loglike` | float | `-19874` |
| `rows[0].profile_grid_status` | str | `"COMPLETE"` |
| `rows[0].profile_failed_indices` | array | `0 entries` |
| `rows[0].bayesian_status` | str | `"ok"` |
| `rows[0].bayesian_diagnostics.all_frozen` | bool | `false` |
| `rows[0].bayesian_diagnostics.ul_frac` | float | `0.95` |
| `rows[0].bayesian_diagnostics.ul_flux` | float | `8.7951e-09` |
| `rows[0].bayesian_diagnostics.ul_value` | float | `0.88003` |
| `rows[0].bayesian_diagnostics.ul_trapz` | float | `0.90159` |
| `rows[0].bayesian_diagnostics.ul_spl` | float | `0.88003` |
| `rows[0].bayesian_diagnostics.peak_fitstatus` | int | `0` |
| `rows[0].bayesian_diagnostics.peak_value` | float | `0.12255` |
| `rows[0].bayesian_diagnostics.peak_dvalue` | float | `0.30032` |
| `rows[0].bayesian_diagnostics.peak_loglike` | float | `-19874` |
| `rows[0].bayesian_diagnostics.prof_ul_frac1` | float | `0.95` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL1` | float | `-1.9207` |
| `rows[0].bayesian_diagnostics.prof_ul_value1` | float | `0.8719` |
| `rows[0].bayesian_diagnostics.prof_ul_frac2` | float | `0.9` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL2` | float | `-1.3528` |
| `rows[0].bayesian_diagnostics.prof_ul_value2` | float | `0.73193` |
| `rows[0].bayesian_diagnostics.flux_emin` | float | `100` |
| `rows[0].bayesian_diagnostics.flux_emax` | float | `1e+05` |
| `rows[0].energy_ul95_profile` | float | `8.0345e-12` |
| `rows[0].energy_ul95_bayesian` | float | `9.7437e-12` |
| `rows[0].display` | str | `"UL95"` |
| `rows[0].met_start` | float | `799502436.000` |
| `rows[0].met_stop` | float | `804502533.992` |
| `rows[0].bin` | int | `0` |
| `rows[0].cadence` | str | `"n:3"` |
| `rows[0].nuisance_policy` | str | `"parent model freedoms"` |
| `rows[0].neighbor_census` | NoneType | `null` |
| `edges_met` | array | `4 entries` |
| `series_edges_met.n:3` | array | `4 entries` |
| `binning.specification` | str | `"n:3"` |
| `binning.default` | bool | `false` |
| `binning.anchor_met` | float | `799502436.000` |
| `binning.companion_fixed_seconds` | array | `0 entries` |
| `binning.default_note` | str | `"SLSN 15 d; unclassified SN fallback 15 d; nova daily; CCSN 1, 3 and 7 d; GRB log with probability-count merging"` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| bin 0 fitted model | `model_g2.xml` | `74de7921fc863c7483ffa62f0ecb3bab282a3853f8f9f5c8479122860c2f60c3` |
| bin 1 fitted model | `3_model_g2.xml` | `fe9e429c985d502434b3df346c88dc004b84131162ad6117e9e452e99019292a` |
| bin 2 fitted model | `5_model_g2.xml` | `50095c3a42ba4223937fdf2721e380665ea100be90e055e81952707f9283632b` |
| bin 0 fit | `fit_000.json` | `a1be09be565a7f5aa97f0c8adf726967c06c1308233d4fb50c5d3037ae86166c` |
| bin 1 fit | `fit_001.json` | `421b2901ff644bca0e7333addac2864199fffab970eaeb8dac673e8604336087` |
| bin 2 fit | `fit_002.json` | `6859100d506fe105bf747898348a06cf41e54aa163b433bf07c56718721bb6b0` |
| measurements.csv | `measurements.csv` | `3415f6be6c0e9cea07ada8af4977a4cd33f6c925dded9364e057be8be8a6b281` |
| data JSON | `values.json` | `b12b14c4f5a0dc8f0bbf2a4d9f9625e3f0b3b2bebee84010cf4f50faa7f670b8` |
| figure png | `lightcurve.png` | `6f2145c3ce3bc9beddded287165090d1005328e164311f9c8ef870742ed9eda4` |
| figure pdf | `lightcurve.pdf` | `0820320de63352e7c4536ed53e152ce2bf75b140aa4c5ab360a41cceefbd6bd4` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
