# An event package: AT 2026nlu

An event page brings together **Summary, Image, Position, Light curve, Spectrum, Flash, Coincidences and Data**. Use the Summary to find the measurement and quality status, then inspect the corresponding plots and records.

The AT 2026nlu example is a demonstration on stored data. Product availability varies: a status panel is not a completed measurement, and the existence of an event page does not mean every fit succeeded.

## Read the example

<a href="../_static/gallery/AT2026nlu/index.html">Open the AT 2026nlu event page</a> when the complete data export is installed. The public checkout includes the light-curve figure below; see the [gallery](../gallery.md) for download availability.

| Product | What to notice |
|---|---|
| Light curve | The plotted result contains two upper limits. The failed final bin is omitted. |
| Spectrum | Several energy bands fail the fit-quality checks; inspect their diagnostics before interpreting the spectrum. |
| Flash | The photon-triplet search is not applicable to this supernova-channel package. |
| Data | Follow the product records and checksums to identify the inputs and revisions associated with each output. |

```{figure} ../_static/examples/at2026nlu_lightcurve.png
:alt: AT 2026nlu light curve with two upper limits

The assembled AT 2026nlu light curve contains two upper limits. A failed final bin is omitted from the plot. This is a saved demonstration, not a live follow-up result.
```

## Build products for a prepared event

Once the event identity and compatible inputs exist in your selected data root, the pipeline can build the requested products:

```bash
python -m engine.rubinlat_orcus products AT2026nlu --products auto
```

This is an operational command: it can invoke Fermitools and write new products. For an explicit position and time, inspect `build --help` and use `--run-dir` to select the prepared inputs. See [Installation](../installation.md) and the [CLI reference](../reference/cli.md) for prerequisites and arguments.

To inspect results without computing them, read the example figures, event pages or [follow-up notebook](grb261010a_followup.ipynb).
