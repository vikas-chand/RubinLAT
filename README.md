<p align="center"><img src="assets/logo.svg" alt="RubinLAT follow-up products" width="520"></p>

<p align="center">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-BSD--3--Clause-blue" alt="License: BSD-3-Clause"></a>
<a href="env/threeML.conda-explicit.lock"><img src="https://img.shields.io/badge/science_Python-3.9.20-blue" alt="Science lock: Python 3.9.20"></a>
<a href="docs/index.md"><img src="https://img.shields.io/badge/docs-Sphinx_%2B_MyST-teal" alt="Docs: Sphinx and MyST"></a>
<a href="TESTING.md"><img src="https://img.shields.io/badge/tests-825_recorded_%7C_2026--11--05-informational" alt="P4b builder: 825 passes recorded, 2026-11-05 UTC"></a>
</p>

RubinLAT follows transient positions and times with Fermi-LAT measurements. It delivers per-event product pages with fluxes or upper limits, counts images, TS maps, spectra, photon-triplet diagnostics, coincidence records and downloadable data.

| [Summary](docs/products/summary.md) | [Image](docs/products/image.md) | [Position](docs/products/position.md) | [Light curve](docs/products/lightcurve.md) |
|---|---|---|---|
| ![Summary](docs/_static/examples/summary.png) | ![Image](docs/_static/examples/image.png) | ![Position](docs/_static/examples/position.png) | ![Light curve](docs/_static/examples/lightcurve.png) |
| [Spectrum](docs/products/spectrum.md) | [Flash](docs/products/flash.md) | [Coincidences](docs/products/coincidences.md) | [Data](docs/products/data.md) |
| ![Spectrum](docs/_static/examples/spectrum.png) | ![Flash status](docs/_static/examples/flash.png) | ![Coincidences](docs/_static/examples/coincidences.png) | ![Data](docs/_static/examples/data.png) |

These thumbnails come from the frozen P4b export. They include status-only products, archival replays and tests. Each linked guide gives the source path; [BUILD_REPORT](docs/BUILD_REPORT.md) records all hashes. No live result is shown.

## Quick start

Build the product guide and gallery with the existing base interpreter:

```bash
python3 -m sphinx -W --keep-going -b html docs docs/_build/html
```

Open `docs/_build/html/index.html`. Start with the [product guide](docs/products/index.md) or the [gallery](docs/gallery.md). The [pre-executed GRB 261010A notebook](docs/examples/grb261010a_followup.ipynb) reads stored records only.

![GRB 261010A stored follow-up and bin TS map](docs/_static/examples/grb261010a_notebook.png)

Left: round-5 C5 archival light curve. Right: P3 0–1000 s bin TS map. The notebook replots the stored P4b copies of `data/grb_replay/.../history.json` and `data/real_p3/.../1000_bin/POSITION/r1/tsmap.fits`; [the execution receipt](docs/notebook_receipt.json) gives full paths and hashes. These are separate runs with matching first-bin measurements, not live results.

## Features

- Eight product types with recorded settings, QC and downloadable files.
- Cumulative and bin follow-up at a class-dependent checkpoint ladder.
- Flux points at TS_g2≥4 with QC PASS; profile limits and explicit no-view gaps.
- P3 maps for flux bins and cumulative decade/final checkpoints.
- Revisioned records, checksums, acquisition evidence and a stored-data renderer.
- A checkpoint scheduler, parallel workers, heartbeat, recovery and a bounded plumbing-repair loop.

## Installation

The science environment lock is [env/threeML.conda-explicit.lock](env/threeML.conda-explicit.lock), Python 3.9.20 on osx-64. The pip layer is [env/pip-requirements.txt](env/pip-requirements.txt). This Mac already has the science environment:

```bash
conda activate threeML
```

Fermitools and its diffuse templates are required for new fits. `RUBINLAT_CONDA_PREFIX` selects their prefix. `RUBINLAT_DATA` selects the data root; its fallback is repository `RubinLAT_data/`, which is active live storage here. Use an independent prepared root for experiments. `RUBINLAT_FGL` selects the catalog.

Orcus uses `ORCUS_TOKEN` or an `ORCUS_TOKEN=` entry in the `.env` file selected by `RUBINLAT_ENV_FILE`. No real token is included. Viewing the frozen products needs no credentials. See [installation](docs/installation.md) and the [parser-generated CLI reference](docs/reference/cli.md).

No packages were installed for D1. `.readthedocs.yaml` and `docs/requirements.txt` prepare a later hosting build; no service is connected.

## Architecture

```text
Orcus (GET) → ledger and snapshots → checkpoint scheduler
                                        ↓
                                  parallel runner
                                        ↓
                         revisioned products and files
                                        ↓
                           per-event product pages
                                        ↓
                      frozen documentation gallery
```

The product guide explains the measurements. [Using RubinLAT](docs/using/index.md) covers scheduling, daemon operation, status, refusals and recovery. `examples/README.md` points to the single maintained notebook in `docs/examples/`.

## Validation and testing

P4b's builder recorded **825 passing tests on 2026-11-05 UTC**. Its independent verifier recorded **585 passed and 240 skipped** under stricter limits. D1's narrow data-free identity selection has **20 passes**. See [TESTING.md](TESTING.md) for commands and the audit's 100 GiB synthetic free-disk adjustment.

The corrected scientific regressions are GRB 090902B PASS, empty field PASS and SN 2017egm FAIL on the fixed photon-index reference gate. They are not interchangeable with software-test counts. [Validation](docs/validation.md) records the numbers and limits.

## Status and limitations

Baseline: `orcus-pipeline` at `2026263` (P4b). This snapshot is a guide and gallery of archival/test outputs. The live run has no FINAL result included here. MEDIUM and LONG reference validation remains incomplete; LONG retains SN-r3 nuisance freedoms. Flux display and the TS_g2≥9 compute trigger are not trial-calibrated discovery rules. The product pages adopt no numerical localization systematic.

Not yet built: round 14 EBL wording and fine Spectrum bins, V-P4b-01 data-horizon headers, and V-P4b-02 scratch-event index coverage. Trigger changes and PS maps remain under PI consideration. See [CHANGELOG.md](CHANGELOG.md).

## Contributing

Keep science settings and record identities traceable. Include relevant tests and stored-data evidence with changes. Review the product's QC and provenance before changing its presentation. Follow the audit rules in [AUDIT_PROTOCOL.md](AUDIT_PROTOCOL.md).

## License, citation and acknowledgements

BSD-3-Clause; copyright 2026 Vikas Chand and RubinLAT contributors. Vendored components retain their own notices.

Citation and acknowledgement placeholders await the PI's release details and approved wording. See [Citation](docs/citation.md); no DOI is invented.

GenAI: Codex assisted with implementation and documentation; D1's independent statement-by-statement review is pending in a separate session.
