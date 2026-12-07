# RubinLAT

<img class="home-banner" src="_static/logo.svg" alt="RubinLAT emblem and wordmark">

Optical surveys such as the Legacy Survey of Space and Time at the Vera C. Rubin Observatory and the Zwicky Transient Facility, together with high-energy alert streams, report new transients every night. Some of them may emit GeV gamma rays, for minutes in a gamma-ray burst or for months in some supernovae. The *Fermi* Large Area Telescope (LAT) surveys the whole sky every three hours, so LAT data exist for every one of these transients, but searching them by hand, event by event, is impractical.

RubinLAT follows the transients that reach it through [Orcus](https://orcusgate.org) automatically. It assigns each event a class and a reference time, schedules checkpoints from 1000 s after that time to the end of the class window, fits the LAT data at each checkpoint with the Fermitools, and publishes an event page with fluxes or upper limits, sky maps, light curves, spectra and the data files. Each page is revised as new LAT data arrive.

<a href="_static/rubinlat_workflow.svg"><img class="workflow-figure" src="_static/rubinlat_workflow.svg" alt="RubinLAT workflow from alert streams to event pages (click for full size)"></a>

All products are provisional: they are not calibrated for the number of trials, and some fitting recipes are still being validated (see [Validation](validation.md)). A flux point is shown when the test statistic at a fixed photon index of 2 reaches 4 and the fit passes its quality checks; maps and spectra start at 9, or when a coincident gamma-ray burst or neutrino alert is found.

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

Start with [Installation](installation.md) and the [Quickstart](quickstart.md), read the [product guide](products/index.md), then follow the examples below.

```{toctree}
:maxdepth: 2
:hidden:

installation
quickstart
using/pipeline
products/index
gallery
validation
citation
changelog
```

```{nbgallery}
:caption: Examples

examples/grb261010a_followup
examples/seeded-search
examples/package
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
