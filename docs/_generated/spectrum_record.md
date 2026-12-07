<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [SN2017egm SPECTRUM r5](../_static/gallery/data/live/products/SN2017egm/SPECTRUM/SPECTRUM.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `status` | str | `"built"` |
| `failed_bands` | int | `0` |
| `rows` | array | `6 entries` |
| `rows[0].TS_raw` | float | `1.122` |
| `rows[0].TS_g2` | float | `1.122` |
| `rows[0].ts_dof` | int | `1` |
| `rows[0].TS_free` | NoneType | `null` |
| `rows[0].photon_flux` | float | `6.6255e-09` |
| `rows[0].photon_flux_err` | float | `6.4392e-09` |
| `rows[0].energy_flux` | float | `1.7873e-12` |
| `rows[0].energy_flux_err` | float | `1.7371e-12` |
| `rows[0].npred` | float | `38.321` |
| `rows[0].gamma` | float | `2` |
| `rows[0].gamma_err` | float | `0` |
| `rows[0].gamma_fixed` | bool | `true` |
| `rows[0].fit_status` | int | `0` |
| `rows[0].fit_qc.ret_code` | int | `0` |
| `rows[0].fit_qc.free_params` | array | `4 entries` |
| `rows[0].fit_qc.free_params[0].source` | str | `"4FGL J1008.1+4706"` |
| `rows[0].fit_qc.free_params[0].param` | str | `"Prefactor"` |
| `rows[0].fit_qc.free_params[0].value` | float | `30.131` |
| `rows[0].fit_qc.free_params[0].error` | float | `74.579` |
| `rows[0].fit_qc.free_params[0].min` | float | `0.0001` |
| `rows[0].fit_qc.free_params[0].max` | float | `10000` |
| `rows[0].fit_qc.free_params[0].at_bound` | bool | `false` |
| `rows[0].fit_qc.free_params[0].error_ok` | bool | `true` |
| `rows[0].fit_qc.nuisance_at_bound` | array | `1 entries` |
| `rows[0].fit_qc.bad_errors` | array | `0 entries` |
| `rows[0].fit_qc.covariance_available` | bool | `true` |
| `rows[0].fit_qc.bound_tol_rel` | float | `0.001` |
| `rows[0].fit_qc.minuit.user_valid` | bool | `true` |
| `rows[0].fit_qc.minuit.has_covariance` | bool | `true` |
| `rows[0].fit_qc.minuit.covariance_status` | int | `3` |
| `rows[0].fit_qc.minuit.minimum_valid` | bool | `true` |
| `rows[0].fit_qc.minuit.covariance_accurate` | bool | `true` |
| `rows[0].fit_qc.minuit.edm` | float | `1.0232e-05` |
| `rows[0].fit_qc.status` | str | `"FAIL"` |
| `rows[0].fit_qc_status` | str | `"FAIL"` |
| `rows[0].normalization_fit_starts` | array | `1 entries` |
| `rows[0].normalization_fit_starts[0].target_norm_start` | float | `1` |
| `rows[0].normalization_fit_starts[0].nuisance_factor` | float | `1` |
| `rows[0].normalization_fit_starts[0].status` | int | `0` |
| `rows[0].emin_mev` | float | `100` |
| `rows[0].emax_mev` | float | `316.23` |
| `rows[0].ul95_profile` | float | `1.7583e-08` |
| `rows[0].ul95_bayesian` | float | `1.8379e-08` |
| `rows[0].ul_reference_gamma` | float | `2` |
| `rows[0].ul_cl` | float | `0.95` |
| `rows[0].profile_status` | str | `"ok"` |
| `rows[0].profile_flux` | array | `80 entries` |
| `rows[0].profile_loglike` | array | `80 entries` |
| `rows[0].profile_fit_status` | array | `80 entries` |
| `rows[0].TS_raw_after_scan` | float | `1.122` |
| `rows[0].profile_peak_delta` | float | `-0.00065361` |
| `rows[0].profile_peak_loglike` | float | `-16479` |
| `rows[0].profile_retry_attempts` | array | `0 entries` |
| `rows[0].profile_grid_status` | str | `"COMPLETE"` |
| `rows[0].profile_failed_indices` | array | `0 entries` |
| `rows[0].bayesian_status` | str | `"ok"` |
| `rows[0].bayesian_diagnostics.all_frozen` | bool | `false` |
| `rows[0].bayesian_diagnostics.ul_frac` | float | `0.95` |
| `rows[0].bayesian_diagnostics.ul_flux` | float | `1.8379e-08` |
| `rows[0].bayesian_diagnostics.ul_value` | float | `2.6878` |
| `rows[0].bayesian_diagnostics.ul_trapz` | float | `2.7294` |
| `rows[0].bayesian_diagnostics.ul_spl` | float | `2.6878` |
| `rows[0].bayesian_diagnostics.peak_fitstatus` | int | `0` |
| `rows[0].bayesian_diagnostics.peak_value` | float | `0.96888` |
| `rows[0].bayesian_diagnostics.peak_dvalue` | float | `0.94087` |
| `rows[0].bayesian_diagnostics.peak_loglike` | float | `-16479` |
| `rows[0].bayesian_diagnostics.prof_ul_frac1` | float | `0.95` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL1` | float | `-1.9207` |
| `rows[0].bayesian_diagnostics.prof_ul_value1` | float | `2.8974` |
| `rows[0].bayesian_diagnostics.prof_ul_frac2` | float | `0.9` |
| `rows[0].bayesian_diagnostics.prof_ul_dlogL2` | float | `-1.3528` |
| `rows[0].bayesian_diagnostics.prof_ul_value2` | float | `2.5788` |
| `rows[0].bayesian_diagnostics.flux_emin` | float | `100` |
| `rows[0].bayesian_diagnostics.flux_emax` | float | `316.23` |
| `rows[0].energy_ul95_profile` | float | `4.7433e-12` |
| `rows[0].energy_ul95_bayesian` | float | `4.958e-12` |
| `rows[0].display` | str | `"QC_FAIL"` |
| `rows[0].status` | str | `"built"` |
| `rows[0].bin` | int | `0` |
| `rows[0].energy_mev` | float | `177.83` |
| `rows[0].e2dnde` | float | `1.5525e-12` |
| `rows[0].e2dnde_err` | float | `1.5088e-12` |
| `rows[0].e2dnde_ul95` | float | `4.12e-12` |
| `edges_mev` | array | `7 entries` |
| `gamma` | float | `2.9979` |
| `gamma_err` | float | `0.38079` |
| `gamma_fixed` | bool | `false` |
| `TS_free` | float | `32.193` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| band 0 fitted model | `model_g2.xml` | `5c42848adeab930b0bf369c15ce615ca1b74b6350edb4582dfa78f5db92f6807` |
| band 1 fitted model | `3_model_g2.xml` | `9c259e154fa7e0f0eb18285e2603b68cccbaeac4f99af306a4ea2591ba9689f0` |
| band 2 fitted model | `5_model_g2.xml` | `0efcd95782765782e3c8f4a5d6dd6394ecc2c6cb062d9661a3a265a1d9eb42b5` |
| band 3 fitted model | `7_model_g2.xml` | `e93a84ee4fab5a9b28b32b508a0cb23a25b202ef8b70e088ad86e42e7dd9502f` |
| band 4 fitted model | `9_model_g2.xml` | `96eee406875126c4908c79130eeab7de1d3329459788270250f5cc3895d53221` |
| band 5 fitted model | `11_model_g2.xml` | `733fa624de45c396f931689495e307d8196e6e045cf41676b2f74b18ad44314e` |
| bin 0 fit | `fit_000.json` | `44b946f98e1384a78c49e2a487daccb56ac2bfe18ce25f7e4725559c80cbb0e5` |
| bin 1 fit | `fit_001.json` | `57ec112807c8c84a59ca32e8138f8a348a0da58ac88e00272eb01c6b82c866f8` |
| bin 2 fit | `fit_002.json` | `b16634bc3e114425e19cf217f76d7799b2e254f2cb1665ec0f077bea54ff8607` |
| bin 3 fit | `fit_003.json` | `03ff068d342fda59dc376fa96ca420788068610559539ce05a5eb9372af9b43e` |
| bin 4 fit | `fit_004.json` | `ff5602203a1f866b83a27b4f64407d73f4b4f31693d6ee7127cd84322326543b` |
| bin 5 fit | `fit_005.json` | `ec7773d63b1dc148ff6242fcb1969b60c0a83cafcb223aec9071911d58fbc9dd` |
| measurements.csv | `measurements.csv` | `0943e91c2c9e7515c5f222842ccacdb1463843683dd9b61ca318f5d41d3c1456` |
| data JSON | `values.json` | `36691ae0802bc744be682690b846146528b8044f0b5f74bd83113861d182da56` |
| figure png | `spectrum.png` | `63d777dafb0f0fbe1cccd2945f098fbef48a2a195ed6cb0f8b2a49a9d9902f06` |
| figure pdf | `spectrum.pdf` | `5071a0acf833bebb5d1370f7a17183bf1c36913d6ef6963952d7eb9d0162f05a` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
