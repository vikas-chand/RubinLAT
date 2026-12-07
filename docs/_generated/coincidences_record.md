<!-- availability -->
```{note}
The complete product record requires the separate data export. The field inventory below is retained with the documentation.
```
<!-- /availability -->

Example record: [AT2026nlu COINCIDENCES r4](../_static/gallery/data/live/products/AT2026nlu/COINCIDENCES/COINCIDENCES.json). Record status: `built`; maturity: `PROVISIONAL`. This is a previously computed example, not a live follow-up result.

<details><summary>Inspect fields and associated files</summary>

| Number field | Type | Example value (rounded) |
|---|---|---|
| `status` | str | `"complete"` |
| `matches` | array | `0 entries` |
| `unqueried_localizations` | array | `0 entries` |
| `bracket` | array | `2 entries` |
| `queries` | array | `3 entries` |
| `queries[0].endpoint` | str | `"/api/gcn_event"` |
| `queries[0].params.numPerPage` | int | `100` |
| `queries[0].params.pageNumber` | int | `1` |

Arrays show their length and the fields of the first object. The complete product record retains all elements and full numerical precision.

| Retained file role | Filename | SHA256 |
|---|---|---|
| HTTP response | `301c77bc93e95951d7b9a583f273f00d6bc648314b32f9c5b2510c7132768391.json` | `c6479bc1427dcce4c778aebc46c617beb09e2854297c598c01a4160c25764f94` |
| HTTP response | `e5b4f5810f9812505ba562e6ac9930ac4cd9579bfac7dc8726b90baf7d8a29f1.json` | `a0a6139ac06fe61a5499e7ae1e056bbe7254f692f4fac319d038a6217bab7e31` |
| HTTP response | `8520ba282895f228174eaff2018d2ff3b275aef0f4b857ffbb5e28da33f28aaa.json` | `82c9dc2e20bdd3930d0d3ee4e70e001ce065256b4dda50beea5669368cd7e3bb` |
| figure png | `coincidences.png` | `f2839530f9de88607e637c7993c6259931f47ad945a0bcc8c9ee8fe9f748b183` |
| figure pdf | `coincidences.pdf` | `169457cfd3fe8ba3454ce6b424b894be432a2262129db94cea1324a5e7bd30ec` |
| data JSON | `values.json` | `bc0283a37f2b67ce241738ebe404b670dbd7b08e2bff9f4a95262faad2263361` |

The product record retains file locations, byte counts and SHA256 checksums. Original-input checksums and publication-copy checksums have different roles; see [provenance](../guides/provenance.md).

</details>
