# Data

The Data page gives the retained files and settings behind an event's products. Use it to download results, inspect the file inventory and verify checksums.

## Read the page

The status panel summarizes the file inventory. The event's Data page provides individual downloads and SHA256 checksums. CSV and JSON plot data accompany PNG, PDF and SVG plots when those formats are available.

| Download | Contents |
|---|---|
| `products.zip` | Retained products and exports in ZIP format. |
| `products.tar.gz` | The corresponding compressed TAR bundle. |
| `downloads.json` | Download names, byte counts and SHA256 checksums. |
| `bundle_manifest.json` | Bundled file inventory and revision information. |

The Data page is an inventory, not an additional measurement. Its displayed revision uses the event-site counter; an individual on-demand DATA record has its own revision. Original absolute paths inside records identify the originating run. In a complete gallery export, download links resolve within the supplied copy.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is assembled

An on-demand DATA record inventories retained inputs and products with SHA256 hashes and file sizes. The event-page renderer collects stored files and creates the bundles; it does not rerun likelihood fits.

The documentation publication step can normalize provenance paths in records and FITS headers and rebuild TAR bundles. It preserves scientific numbers, FITS data arrays and figure bytes. Publication manifests record the original and published hashes, so use the hash associated with the file you downloaded. See [provenance and revisions](../guides/provenance.md) for the distinction.

```{note}
The example figure and field inventory are included in the public repository. Complete example event pages and their downloadable records and bundles require a separately supplied gallery export. The figure alone does not provide those downloads.
```

## Example

```{figure} ../_static/examples/data.png
:alt: AT 2026nlu Data inventory, revision 4

AT 2026nlu Data, revision 4, from a stored test analysis. In the complete gallery export, the event's Data page supplies the downloadable files. No live result is shown.
```

## Files and record fields

```{include} ../_generated/data_record.md
```
