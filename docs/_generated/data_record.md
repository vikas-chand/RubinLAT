<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [AT2026nlu DATA r4](../_static/gallery/data/live/products/AT2026nlu/DATA/DATA.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `files` | array | `6 entries` |
| `files[0].role` | str | `"selected.fits"` |
| `files[0].path` | str | `"/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/runs/225e816c90a073bd_sn_799502436_814502729/d13b1107b583_attemp…` |
| `files[0].sha256` | str | `"071a26197d3e773645ba33a130ddf890e838e4bedf087f032e6ef3ceaa95fc19"` |
| `files[0].bytes` | int | `6626880` |
| `files[0].copy` | bool | `false` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| selected.fits | `selected.fits` | `071a26197d3e773645ba33a130ddf890e838e4bedf087f032e6ef3ceaa95fc19` |
| gtmktime.fits | `gtmktime.fits` | `6f67c057d6bd1cafe4fdec461f1fc313db754712b08f311802511c5e93ccbaa3` |
| ft2.fits | `ft2.fits` | `689392fa8394149898743bf75e267754798b6b2051cdc2f65b67c874261e07a3` |
| model.xml | `model.xml` | `997942a8b2f86b745116c5f22632da3fb10e22df192409517b8c13621e16335e` |
| model_fitted.xml | `model_fitted.xml` | `a80aac76aac723e8a701af83cca146f8c6abe08d4efd7f2e5c82b567841477b6` |
| model_g2.xml | `model_g2.xml` | `83cf81ac4c8562d3eba14b6e29b7719173aed10763d7a2cae21e8a8bfcf22eab` |
| data JSON | `values.json` | `faf4feafacd379d1fb03356a628bdf57d389caf0581c55c2a82decf802d63364` |
| figure png | `data.png` | `924e4107edc6eea4003573ece4b08fb4906c539bee7a49a10c642f472fac5dde` |
| figure pdf | `data.pdf` | `191d70de9e4b0de6cc7d33ad3507d0a2cae2e35d64d6c9ea061d0bc7dad5ff3c` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
