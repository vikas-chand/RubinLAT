# Quick start

Start with the stored examples to learn what RubinLAT reports. This walkthrough does not require a live data root, Orcus credentials or a new LAT fit.

## 1. Read a stored follow-up

Open the [GRB 261010A notebook](examples/grb261010a_followup.ipynb). Its pre-executed outputs join an archival light-curve replay and a first-bin test-statistic map. Read the light curve, the no-view intervals in the checkpoint table and the replay's FINAL label together. FINAL describes the stored acquisition evidence; this is an archival replay.

The public checkout includes the notebook's rendered outputs and the [light-curve](products/lightcurve.md) and [position](products/position.md) guide figures. The [gallery](gallery.md) describes the separate export needed to open full per-event pages, inspect all records or download the original map files. Re-executing the notebook requires those stored inputs; simply reading it runs no Fermitools.

## 2. Inspect a cached regression

The [seeded GRB 090902B example](examples/seeded-search.md) reads a corrected cached regression report included in the checkout. It shows the actual TS, flux and null upper-limit field, alongside the empty-field upper-limit regression. Its Python snippet reads stored JSON only.

That example also documents the prepared-input CLI syntax for a later science rerun. Such a rerun requires the original prepared LAT inputs and a science environment; the cached report alone is not a prepared analysis directory.

## 3. Inspect the command interface

Use the [CLI reference](reference/cli.md) to read the available commands without installing science software. If you have prepared the [science environment](installation.md#prepare-a-science-environment), you can also inspect help from the repository root:

```bash
python -m engine.rubinlat_orcus --help
python -m engine.rubinlat_orcus schedule --help
```

Help does not poll Orcus or run fits. It still imports the CLI's Python dependencies; the documentation-only environment is not a substitute for the pipeline environment.

## 4. Preview an existing ledger, if available

This optional step requires an independent prepared copy of the ledger and snapshots you want to inspect. Replace the example directory below with that copy. A fresh public clone does not supply a populated ledger.

```bash
export RUBINLAT_DATA="$PWD/../RubinLAT_preview"
python -m engine.rubinlat_orcus schedule --dry-run
python -m engine.rubinlat_orcus status
```

The dry run reads stored snapshots, reports class and hold counts, and estimates checkpoint workload. It does not poll Orcus, schedule work or run a fit. Missing snapshots or unresolved clocks remain pending. `status` reports stored states; an absent ledger produces empty status rather than demonstrating a working deployment.

Do not use a documentation export for subsequent scheduling or a daemon. For operation on a writable data root, continue to [Running the pipeline](using/pipeline.md).
