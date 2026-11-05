# An Orcus event package: AT 2026nlu

The stored test package links Summary, Image, Position, Light curve, Spectrum, Flash, Coincidences and Data. Availability is product-specific: a status panel is not a completed measurement. The Flash record is not applicable to this SN-channel package. Several Spectrum bands fail QC. The assembled light curve suppresses its failed final bin.

<a href="../_static/gallery/AT2026nlu/index.html">Open the pipeline event page</a>. Each product page links its record, figure and downloads. This is the retained phase-2 demonstration, not a live follow-up result.

The CLI can build products for an existing event identity in a separate prepared root. This is an operational example; it may invoke Fermitools and is not executed by the docs:

```bash
python -m engine.rubinlat_orcus products AT2026nlu --products auto
```

Use `build --help` for an explicit position/time with `--run-dir` pointing to compatible prepared data. Prepared data alone do not make product calculation a read-only action. For reading only, use the copied gallery and notebook.

```{figure} ../_static/examples/at2026nlu_lightcurve.png
:alt: AT 2026nlu P4b assembled light curve

AT 2026nlu P4b assembled light curve. The stored test package includes two limits and a failed final bin, which is omitted from the plot. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/AT2026nlu/lightcurve.png`. Frozen P4b export; no live result.
```
