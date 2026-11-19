# Rubin–LAT follow-up products

RubinLAT follows transient positions and times with stored Fermi-LAT measurements. It delivers event pages with fluxes or upper limits, sky images, TS maps, spectra, photon-triplet diagnostics, coincidence records and downloadable data.

Start with the [product guide](products/index.md), then browse the [results gallery](gallery.md). Every gallery event is an archival replay, test or scratch run. This documentation contains no live results.

<div class="product-grid">
<a class="product-card" href="products/summary.html"><img src="_static/examples/summary.png" alt="Stored Summary example"><strong>Summary</strong><span>Read the window result and its quality.</span></a>
<a class="product-card" href="products/image.html"><img src="_static/examples/image.png" alt="Stored Image example"><strong>Image</strong><span>See the photon counts and nearby model sources.</span></a>
<a class="product-card" href="products/position.html"><img src="_static/examples/position.png" alt="Stored Position example"><strong>Position</strong><span>Inspect the TS surface and map diagnostics.</span></a>
<a class="product-card" href="products/lightcurve.html"><img src="_static/examples/lightcurve.png" alt="Stored Light curve example"><strong>Light curve</strong><span>Follow flux points, upper limits and gaps.</span></a>
<a class="product-card" href="products/spectrum.html"><img src="_static/examples/spectrum.png" alt="Stored Spectrum example"><strong>Spectrum</strong><span>Inspect energy bands and failed-fit diagnostics.</span></a>
<a class="product-card" href="products/flash.html"><img src="_static/examples/flash.png" alt="Stored Flash example"><strong>Flash</strong><span>Read the triplet search or its applicability status.</span></a>
<a class="product-card" href="products/coincidences.html"><img src="_static/examples/coincidences.png" alt="Stored Coincidences example"><strong>Coincidences</strong><span>Check stored Orcus localization membership.</span></a>
<a class="product-card" href="products/data.html"><img src="_static/examples/data.png" alt="Stored Data example"><strong>Data</strong><span>Retrieve files with checksums and provenance.</span></a>
</div>

These thumbnails reproduce stored products, including status-only panels. Each linked guide names the source file and explains its annotations.

## Follow-up over time

The [checkpoint guide](products/checkpoints.md) explains cumulative windows, independent bins, recipe changes and P3 map cadence. A [pre-executed notebook](examples/grb261010a_followup.ipynb) reads the frozen GRB 261010A replay and P3 real check.

## Current scope

The source baseline is P4b, commit `2026263`. The current compute trigger is TS_g2 ≥ 9 with fit QC PASS, or a supported coincidence. Flux display starts at TS_g2 ≥ 4 with QC PASS. Neither threshold is a trial-calibrated discovery rule.

Round 14 EBL labels and fine Spectrum energy bins are **not yet built**. The data-horizon header correction (V-P4b-01) and the scratch-event index correction (V-P4b-02) remain open. Trigger changes and PS maps remain under PI consideration.

```{toctree}
:maxdepth: 2
:hidden:

products/index
gallery
using/index
validation
changelog
citation
```
