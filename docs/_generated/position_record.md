<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [SN2017egm POSITION r3](../_static/gallery/data/live/products/SN2017egm/POSITION/POSITION.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `peak_TS` | float | `31.192` |
| `localized` | bool | `true` |
| `seed_map_TS` | float | `30.939` |
| `seed_direct_TS` | float | `32.194` |
| `seed_delta` | float | `-1.2548` |
| `dropout_pixels` | int | `484` |
| `refitted_pixels` | int | `499` |
| `remaining_dropouts` | int | `0` |
| `estimator` | str | `"free index, Gamma in [1,3.5]; descriptive 2-dof TS"` |
| `radius_method` | str | `"maximum angular extent of Delta-TS contours; not gtfindsrc"` |
| `gtfindsrc_status` | str | `"not available for binned likelihood; contour extents only"` |
| `best_ra` | float | `154.92` |
| `best_dec` | float | `46.353` |
| `R68_contour_deg` | float | `0.14142` |
| `R90_contour_deg` | float | `0.22361` |
| `edge` | bool | `false` |
| `seed_validation` | str | `"MISMATCH: map and multistart seed differ"` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| tsmap_raw.fits | `tsmap_raw.fits` | `9364550699f67d0c6e8831d507e08695b1ca969088cab5bb00562f90a58a6233` |
| tsmap.fits | `tsmap.fits` | `91c91014a6b5d1008f8f37a2fd4b20428b65131dbe6e5213f10d9952c4047d2a` |
| dropout_mask.fits | `dropout_mask.fits` | `f82d16b432f8f95bda6ccc9f2c082c801971afeef6cd28eadd635c32444fa44f` |
| model_null.xml | `model_null.xml` | `db18678dc7863509101cd90bff3713e5f18601dbf9ab799f2c59e3d57b852379` |
| dropout_refits.json | `dropout_refits.json` | `aef7c6568b2ac9847108e85cfde60278e5fb239718e90f7042b29bdbe0209cff` |
| data JSON | `values.json` | `77c637f274e0081994259afb650546b1594559c618a92fcba3a7c13d3624ceb0` |
| figure png | `position.png` | `31ea487a8bfbadd533f29c077ada93dfc35eb421833c8312abfe48e906cf3aef` |
| figure pdf | `position.pdf` | `fdcdd83be2dcfe25e3c37a8705222501dd0a3f2dff33c802a52e60c44fc37029` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
