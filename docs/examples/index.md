# Examples

These examples show how to read RubinLAT results before running an analysis. The notebook displays previously executed outputs; the worked pages use saved results and figures. Building the documentation does not download LAT data or run a likelihood fit.

| Example | What you will learn | What you need |
|---|---|---|
| [GRB 261010A follow-up](grb261010a_followup.ipynb) | Compare bin and cumulative measurements, inspect a TS map, and identify product revisions. | Nothing to read the rendered notebook; the associated data export to rerun it. |
| [A search at one position and time](seeded-search.md) | Read a detected GRB result and an empty-field upper limit; distinguish the two TS definitions. | The public checkout for the JSON-reading example. |
| [An event package: AT 2026nlu](package.md) | Navigate the eight products and recognize unavailable or failed measurements. | Nothing to inspect the bundled figure; the data export for the complete event page. |

```{note}
The public repository includes example figures, selected result files and the executed notebook. Complete event pages, FITS files and download bundles are supplied separately. See the [gallery](../gallery.md) for availability.
```

## Explore a specific question

- **Is this a flux measurement or an upper limit?** See [Summary](../products/summary.md) and [upper limits](../products/index.md#upper-limits).
- **Why is a time interval empty?** See [Light curve](../products/lightcurve.md) and [LAT visibility](../products/index.md#not-in-lat-view).
- **What does a bright map pixel mean?** See [Position](../products/position.md).
- **How is the event time chosen?** See [checkpoints and optical timing brackets](../products/checkpoints.md).
- **Which long-duration results can I use?** See [recipe validation](../guides/recipes.md).
- **When does a photon-triplet search apply?** See [Flash](../products/flash.md).

```{toctree}
:maxdepth: 1
:hidden:

grb261010a_followup
seeded-search
package
```

