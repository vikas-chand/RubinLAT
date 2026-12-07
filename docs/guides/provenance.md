# Provenance and revisions

Use the selected product record to establish which inputs, recipe and data revision produced a result. Product records retain the settings, creation time, hashes and file inventory. Checkpoint records also retain their plan, acquisition evidence, science digest and predecessor record. These identities matter when comparing or combining measurements from different recipes or deliveries.

## Select and identify a record

Checkpoint products use a `current.json` selector while keeping earlier `rN` record directories. On-demand products use their named product JSON selector and a `revisions/rN` history. Follow the selected record's file inventory and checksums instead of assuming that every file in an event directory belongs to the same revision.

The [record reference](../reference/schema.md) distinguishes the `1.0` and `r5.1` formats. See the [on-demand record writer](../_static/source/engine/product_store.py) and [checkpoint record writer](../_static/source/engine/r5_products.py) for their implementations.

## What does the page revision mean?

| Page | Revision shown |
|---|---|
| An individual product page | The selected product-record revision. |
| Event overview and Data page | A persistent event-site revision. |
| An assembled checkpoint light curve | The same event-site revision. |
| An on-demand LIGHTCURVE product | Its own product-record revision. |

Changing an older selected record, adding or withdrawing a product, or selecting new checkpoint records can advance the site counter. A pure re-render of the same selected record set leaves it unchanged. See `page_revisions` in the [page-rendering implementation](../_static/source/engine/product_render.py).

## Data maturity is evidence based

`PROVISIONAL` and `FINAL` are independent of whether an event is old, replayed or live. For checkpoint records, `WAITING_DATA` means at least one FT1/FT2 horizon has not reached the window stop. Reaching that stop makes the result eligible for `PROVISIONAL`, not automatically `FINAL`.

Checkpoint finality requires both data horizons and the FT2 refetch time to reach **window stop +72 h**, a snapshot strictly later than that point, and a full-window refetch. The full-window query must cover the anchor through the stop; both its URL and the provisional query URL must be nonempty and different. See the [checkpoint maturity gate](../_static/source/engine/r5_maturity.py). The `1.0` record format uses a less detailed maturity contract; do not apply the checkpoint contract retroactively to those records.

## Documentation examples

The documentation gallery contains stored demonstrations, with no live results. Some exported directories retain historical names referring to live data; those names do not identify an active live data source. The public source checkout does not contain the full gallery or its data. See [Gallery](../gallery.md) for what is available in the build you are reading.

The documentation export adds provenance banners, redirects About links and can normalize machine-specific paths in text, FITS history and archive members. Scientific numerical values, FITS data and figure bytes are preserved, but a published file or archive need not have the same checksum as its original.

The publication manifest records original and published hashes separately. Repacked tar archives contain a `PUBLICATION_MANIFEST.json` with their member identities. Use original record checksums for the original inputs and publication checksums for the downloadable copies. Gallery and figure manifests identify their source material; the {download}`build report <../_static/BUILD_REPORT.md>` contains the inventory. A build made from source alone cannot check unavailable gallery files.

## Known presentation gaps

| Limitation | What to read instead |
|---|---|
| Checkpoint headers show a lower bound rather than the full available data horizon. | Read `evidence.ft1_horizon` and `evidence.ft2_horizon` in the record. |
| The exported index omits the `AT2026nlu_check` demonstration, although its pages exist in the full export. | Use its separate gallery link when the full export is installed. |
