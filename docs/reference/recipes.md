# Recipe settings

Each bin and cumulative window receives a recipe according to its own duration. Use this reference to inspect the numerical settings; [Analysis recipes and validation limits](../guides/recipes.md) explains their scientific scope.

## Recipe selection

| Recipe | Window duration | Validation scope |
|---|---|---|
| SHORT | ≤100000 s | GRB reference duration domain through 1300 s; longer windows are `NOT_VALIDATED` because the model has no 4FGL field sources. |
| MEDIUM | >100000 s and ≤2592000 s (30 d) | `NOT_VALIDATED`: no reference reproduction with fixed nuisance parameters. |
| LONG | >2592000 s (30 d) | `NOT_VALIDATED`: the reference reproduction failed. |

## Numerical settings

The table evaluates representative durations of **1000 s**, **864000 s** and **31536000 s**. Values are extracted from the analysis profiles and recipe selector during the documentation build. `"not set"` means a key is absent; `null` is an explicit stored value. They are not interchangeable.

The primary checkpoint measurement fixes **Γ=2** even where an inherited profile contains `target_index_free=true`. Its displayed upper limit is `ul95_profile`; `ul_method=bayesian_calc_int_95` is an inherited profile value, and the Bayesian result is a separate diagnostic. MEDIUM fixes nuisance parameters; LONG retains free diffuse normalizations and catalog normalizations within 3°.

<details><summary>Show all numerical settings and stored profile identifiers</summary>

| Setting | SHORT | MEDIUM | LONG |
|---|---|---|---|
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

</details>

Source: [analysis profiles](../_static/source/engine/profiles.py), [recipe selector](../_static/source/engine/r5_policy.py) and [measurement implementation](../_static/source/engine/r5_recipes.py).

## Class horizons

The class determines the planned follow-up stop. A stored stop does not make an event eligible on its own: its classification, time origin and optical bracket must also meet the admission rules.

| Class | Planned stop (s) | Scheduling status |
|---|---|---|
| GRB | 864000 | Eligible with a supported trigger and resolved time origin. |
| FXT | 864000 | Eligible with a supported trigger and resolved time origin. |
| afterglow/orphan | 1000000 | Eligible when the optical admission rules are met. |
| SLSN | 31536000 | Eligible when the optical admission rules are met. |
| IIn | 31536000 | Uses first detection; a peak-minus-30 d clock remains unresolved. |
| CCSN | 2678400 | Eligible when the optical admission rules are met. |
| TDE | 11232000 | Held: required class policy remains unresolved. |
| LFBOT | 69811200 | Held: peak or classification clock is missing. |
| nova | 3024000 | Held: peak time is missing. |

GCN routing recognizes WXT as FXT and GBM, Swift or SVOM as GRB. Optical routing recognizes afterglow/orphan, SLSN, IIn and core-collapse supernova families; the held classes above retain their planned values for reference. Multiple recognized optical families cause a classification-conflict hold. Broker probabilities are not combined into a mixed cadence.

Unknown streams, unknown classes and missing optical brackets default to `hold`. Explicit policy options allow a `10 d floor` or a `365 d generic ladder` for those cases. They do not override a conflicting classification, a missing or conflicting trigger time, or the held class policies above. See [Configuration](configuration.md).

Source: [class selection, admission and scheduling](../_static/source/engine/r5_policy.py).
