<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [AT2026nlu IMAGE r4](../_static/gallery/data/live/products/AT2026nlu/IMAGE/IMAGE.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `counts` | int | `8425` |
| `psf68_1gev_deg` | float | `0.88678` |
| `catalog_sources` | array | `87 entries` |
| `catalog_sources[0].name` | str | `"4FGL J0000.5+0743"` |
| `catalog_sources[0].ra` | float | `0.1375` |
| `catalog_sources[0].dec` | float | `7.7273` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| counts.fits | `counts.fits` | `81655449648223f878023da537ab23d7a7e4b27197bd43d3f62fbd6daa44d7c5` |
| psf_1gev.fits | `psf_1gev.fits` | `0ffb11a51389fa7b2c457bdffa63826d52d296cb95f25228fc8d20dbf75a47be` |
| data JSON | `values.json` | `f9e02c625074f981da4026763aeae5464ad36a01bfcd0577502cb3af239c9069` |
| figure png | `image.png` | `f722a84ba53bc6304745160942f8c29cec59384808d9c70e7dc2c1d8cd8a82d0` |
| figure pdf | `image.pdf` | `71f6c35650b6ee897647456faad86366180848dabb93cacec243c5b2801a95c5` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
