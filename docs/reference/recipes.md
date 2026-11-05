# Recipe settings

Generated from `engine/profiles.py` and `engine/r5_policy.py::recipe`. The columns evaluate representative durations; SHORT validation changes above 1300 s. These are recipe settings, not a claim that every legacy product used R5.

| Setting | SHORT | MEDIUM | LONG |
|---|---|---|---|
| Duration | ≤100000 s | >100000 s and ≤2592000 s | >2592000 s |
| release | GRB-r3 | SN-r3-frozen | SN-r3 |
| validation | GRB-r3 reference duration domain | NOT_VALIDATED: frozen-nuisance recipe (PI 2026-10-26); no reference reproduction | NOT_VALIDATED: LONG reproduction failed (spec:368,753) |
| `binsz_deg` | `"not set"` | `0.05` | `0.05` |
| `bound_tol_frac` | `0.001` | `0.001` | `0.001` |
| `channel` | `"grb"` | `"sn"` | `"sn"` |
| `detection_ts` | `25.0` | `25.0` | `25.0` |
| `edisp_bins` | `"not set"` | `-2` | `-2` |
| `emax_mev` | `100000.0` | `100000.0` | `100000.0` |
| `emin_mev` | `100.0` | `100.0` | `100.0` |
| `enumbins` | `"not set"` | `24` | `24` |
| `evclass` | `128` | `128` | `128` |
| `evtype` | `3` | `3` | `3` |
| `fgl_exact_shapes` | `"not set"` | `true` | `true` |
| `fgl_exclude_radius_deg` | `"not set"` | `0.1` | `0.1` |
| `fgl_radius_deg` | `"not set"` | `15.0` | `15.0` |
| `field_sources` | `false` | `"not set"` | `"not set"` |
| `free_index_refit_ts` | `"not set"` | `10.0` | `10.0` |
| `free_radius_deg` | `"not set"` | `0.0` | `3.0` |
| `free_sources` | `"not set"` | `[]` | `[]` |
| `gal_norm` | `1.0` | `1.0` | `null` |
| `irf` | `"P8R3_SOURCE_V3"` | `"P8R3_SOURCE_V3"` | `"P8R3_SOURCE_V3"` |
| `iso_norm` | `1.0` | `1.0` | `"not set"` |
| `mktime_filter` | `"(DATA_QUAL>0)&&(LAT_CONFIG==1)"` | `"(DATA_QUAL>0)&&(LAT_CONFIG==1)"` | `"(DATA_QUAL>0)&&(LAT_CONFIG==1)"` |
| `monitor_days` | `"not set"` | `365.0` | `365.0` |
| `moon_flag_deg` | `15.0` | `15.0` | `15.0` |
| `neighbour_check` | `null` | `{"radius_deg": 5.0, "aperture_deg": 1.0, "emin_mev": 1000.0, "sigma": 3.0, "subpixels": 9, "method": "poisson_exact_v1"}` | `{"radius_deg": 5.0, "aperture_deg": 1.0, "emin_mev": 1000.0, "sigma": 3.0, "subpixels": 9, "method": "poisson_exact_v1"}` |
| `npix` | `"not set"` | `200` | `200` |
| `proj` | `"not set"` | `"STG"` | `"STG"` |
| `qc_bound_sigma` | `1.0` | `1.0` | `1.0` |
| `qc_bound_tol_rel` | `0.001` | `0.001` | `0.001` |
| `release` | `"GRB-r3"` | `"SN-r3-frozen"` | `"SN-r3"` |
| `roicut` | `"yes"` | `"no"` | `"no"` |
| `select_radius_deg` | `12.0` | `15.0` | `15.0` |
| `srcprob_min` | `0.9` | `"not set"` | `"not set"` |
| `sun_cut_deg` | `null` | `25.0` | `25.0` |
| `sun_flag_deg` | `25.0` | `25.0` | `25.0` |
| `target_index_free` | `true` | `"not set"` | `"not set"` |
| `tsmap_binsz_deg` | `0.02` | `"not set"` | `"not set"` |
| `tsmap_half_deg` | `0.5` | `"not set"` | `"not set"` |
| `tstart_rel_s` | `-300.0` | `"not set"` | `"not set"` |
| `tstop_rel_s` | `1000.0` | `"not set"` | `"not set"` |
| `ul_method` | `"bayesian_calc_int_95"` | `"bayesian_calc_int_95"` | `"bayesian_calc_int_95"` |
| `zmax_deg` | `105.0` | `100.0` | `100.0` |

`ul_method` is an inherited legacy profile setting. R5 measurements call the product kernel: the displayed UL uses `ul95_profile`; the Bayesian result is a separate diagnostic. MEDIUM freezes nuisances. LONG retains SN-r3 freedoms. See [Recipes and validation](../guides/recipes.md).

## Class horizons

| Family | Stored policy |
|---|---|
| F1 | `{"label": "GRB", "t_stop_s": 864000, "spec_line": 229}` |
| F2 | `{"label": "FXT", "t_stop_s": 864000, "spec_line": 230}` |
| F3 | `{"label": "afterglow/orphan", "t_stop_s": 1000000, "spec_line": 231}` |
| F4 | `{"label": "SLSN", "t_stop_s": 31536000, "spec_line": 232}` |
| F5 | `{"label": "IIn", "t_stop_s": 31536000, "spec_line": 233, "clock": "t_fd; peak-30d unresolved"}` |
| F6 | `{"label": "CCSN", "t_stop_s": 2678400, "spec_line": 234}` |
| F7 | `{"label": "TDE", "t_stop_s": 11232000, "spec_line": 235, "pending": "D50"}` |
| F8 | `{"label": "LFBOT", "t_stop_s": 69811200, "spec_line": 236, "pending": "missing peak/label clock"}` |
| F9 | `{"label": "nova", "t_stop_s": 3024000, "spec_line": 237, "pending": "missing t_peak"}` |

Source: [engine/r5_policy.py](../_static/source/engine/r5_policy.py).
