# RubinLAT

<img class="home-banner" src="_static/logo.svg" alt="RubinLAT emblem and wordmark">

RubinLAT automatically searches *Fermi* Large Area Telescope (LAT) data at the positions and times of transients received through [Orcus](https://orcusgate.org), including Rubin/LSST, ZTF and GCN alerts. It turns those searches into event pages with flux measurements or upper limits, sky maps, light curves, spectra and downloadable results.

For an admitted event, RubinLAT selects a reference time and an analysis window, schedules checkpoints, and fits the available LAT data with the Fermitools. Each checkpoint contains a result for the new time bin and a cumulative result. Products receive new revisions as the available data change. Admission, timing information and LAT exposure determine what can be computed; receiving an alert does not guarantee a measurement.

## Start here

- **Read an event page:** start with the [product guide](products/index.md), then use the product descriptions below.
- **Try the examples:** explore a [GRB follow-up notebook and worked results](examples/index.md).
- **Run the pipeline:** follow [Installation](installation.md), the [Quickstart](quickstart.md) and [Scheduling and recovery](using/pipeline.md).
- **Assess a result:** check the [quality rules](guides/quality.md) and [validation limits](validation.md).

```{important}
The results are **not calibrated for trials**. A plotted flux point requires a fixed-index test statistic, `TS_g2`, of at least **4** and quality status `PASS`. The additional-product trigger is `TS_g2 ≥ 9` with `PASS`, or a supported coincidence. Scheduled cumulative maps also have their own rules. These are computation and display rules, not discovery thresholds.

Some recipes carry `NOT_VALIDATED`. A product marked `FINAL` describes the maturity of its input data; it does not remove the scientific limitations. See [recipes](guides/recipes.md), [checkpoints](products/checkpoints.md) and [validation](validation.md).
```

## From an alert to an event page

<a href="_static/rubinlat_workflow.svg"><img class="workflow-figure" src="_static/rubinlat_workflow.svg" alt="Workflow showing alert intake, checkpoint scheduling, LAT analysis and event products"></a>

The diagram is an overview. The [pipeline guide](using/pipeline.md) explains admission and recovery; the [checkpoint guide](products/checkpoints.md) gives the exact scheduling and data-completeness conditions.

## What each event page contains

<div class="product-grid">
<a class="product-card" href="products/summary.html"><img src="_static/examples/summary.png" alt="Stored Summary example"><strong>Summary</strong><span>Read the window result and its quality.</span></a>
<a class="product-card" href="products/image.html"><img src="_static/examples/image.png" alt="Stored Image example"><strong>Image</strong><span>See the photon counts and nearby model sources.</span></a>
<a class="product-card" href="products/position.html"><img src="_static/examples/position.png" alt="Stored Position example"><strong>Position</strong><span>Inspect the TS surface and map diagnostics.</span></a>
<a class="product-card" href="products/lightcurve.html"><img src="_static/examples/lightcurve.png" alt="Stored Light curve example"><strong>Light curve</strong><span>Follow flux points, upper limits and gaps.</span></a>
<a class="product-card" href="products/spectrum.html"><img src="_static/examples/spectrum.png" alt="Stored Spectrum example"><strong>Spectrum</strong><span>Inspect energy bands and failed-fit diagnostics.</span></a>
<a class="product-card" href="products/flash.html"><img src="_static/examples/flash.png" alt="Stored Flash example"><strong>Flash</strong><span>Read the photon-triplet search or why it does not apply.</span></a>
<a class="product-card" href="products/coincidences.html"><img src="_static/examples/coincidences.png" alt="Stored Coincidences example"><strong>Coincidences</strong><span>Check which alert localizations contain the event.</span></a>
<a class="product-card" href="products/data.html"><img src="_static/examples/data.png" alt="Stored Data example"><strong>Data</strong><span>Retrieve files with checksums and provenance.</span></a>
</div>

```{toctree}
:caption: Getting started
:maxdepth: 1
:hidden:

installation
quickstart
using/index
```

```{toctree}
:caption: Products
:maxdepth: 2
:hidden:

products/index
```

```{toctree}
:caption: Examples
:maxdepth: 2
:hidden:

examples/index
gallery
```

```{toctree}
:caption: Science and interpretation
:maxdepth: 1
:hidden:

guides/quality
guides/recipes
guides/ebl
guides/provenance
validation
```

```{toctree}
:caption: Reference
:maxdepth: 1
:hidden:

reference/cli
reference/configuration
reference/schema
reference/recipes
reference/api
reference/rulings
```

```{toctree}
:caption: Project
:maxdepth: 1
:hidden:

citation
changelog
```
