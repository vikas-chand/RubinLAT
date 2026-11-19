# Quick start

## Read a stored follow-up

Open the <a href="_static/gallery/data/grb_replay/r5_products/73405e619ed2692feb0b2d11/index.html">GRB 261010A replay</a> from the gallery. Read its light curve, the table's no-view intervals and its FINAL label as an archival replay. Then inspect the <a href="_static/gallery/data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/index.html">P3 first-bin map</a>. The [notebook](examples/grb261010a_followup.ipynb) joins these stored examples without running Fermitools.

## Inspect the CLI

From the repository root:

```bash
python3 -m engine.rubinlat_orcus --help
python3 -m engine.rubinlat_orcus schedule --help
```

## Preview a prepared scratch ledger

Set an existing disposable data root that contains the snapshots you want to inspect. The path below is the frozen P4b source's copied legacy state, not the live root. These examples are not run by D1.

```bash
export RUBINLAT_DATA="$PWD/RubinLAT_data/test_tmp_phase3/p4b/site/data/live"
python3 -m engine.rubinlat_orcus schedule --dry-run
python3 -m engine.rubinlat_orcus status
```

The preview reads stored snapshots; it does not poll Orcus or run a fit. Do not use a documentation export for subsequent scheduling or a daemon. For actual operation, choose a separate writable root and follow [Running the pipeline](using/pipeline.md).

## Read a seeded regression

The [GRB 090902B example](examples/seeded-search.md) reads its corrected cached regression report. It shows the actual TS, flux and null upper-limit field, alongside the empty-field UL regression. It also gives the prepared-input CLI syntax for later authorized science runs.
