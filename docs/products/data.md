# Data

## What it answers

Which files and settings produced the visible result?

## How it is computed

The legacy DATA record inventories retained inputs and products with SHA256 hashes and sizes. P4 event pages also offer `products.zip`, `products.tar.gz`, `downloads.json` and `bundle_manifest.json`. The renderer collects stored files; it does not rerun likelihood fits.

The P4b copy preserves these bundle bytes. Documentation-only provenance banners change HTML, so the build report separately hashes the source HTML and its documentation copy.

## How to read it

The status panel summarizes the file inventory. Use the event Data page for individual downloads and checksums. CSV and JSON plot data accompany PNG, PDF and SVG plots when available. Original absolute paths in records name the original run; links in the copied gallery point inside the snapshot.

DATA is an inventory, not a new measurement. Its revision on an event page uses the event-site counter. An individual legacy DATA record has its own revision.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/data_record.md
```

## Stored example

```{figure} ../_static/examples/data.png
:alt: AT 2026nlu Data r4 from the test package

AT 2026nlu Data r4 from the test package. The gallery Data page supplies the downloadable files. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/AT2026nlu/DATA/revisions/r4/data.png`. Frozen P4b export; no live result.
```
