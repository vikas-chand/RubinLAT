# Python API reference

The command-line interface is the supported entry point for running analyses. These Python interfaces are useful for developers inspecting scheduling, records and product construction; they are internal and may change.

Signatures below are extracted from the source without importing the engine. Science functions require prepared inputs and the pipeline locking contract. Calling a function directly does not replace acquisition, quality, maturity or publication checks. Start with the [CLI reference](cli.md) for supported commands and [record formats](schema.md) for reading saved results.

## Scheduling and recipe selection

Build checkpoint ladders, select class horizons and recipes, and decide when extra products are due.

Module: `engine.r5_policy`. [View source](../_static/source/engine/r5_policy.py).

### `r5_policy.ladder`

```python
def ladder(t_stop_s)
```

### `r5_policy.finite`

```python
def finite(value)
```

### `r5_policy.optical_bracket`

```python
def optical_bracket(points, t_fd=None)
```

### `r5_policy.merge_for_bracket`

```python
def merge_for_bracket(checkpoints, delta_s, optical=True)
```

### `r5_policy.class_row`

```python
def class_row(target)
```

### `r5_policy.recipe`

```python
def recipe(duration, policies=None)
```

### `r5_policy.valid_policies`

```python
def valid_policies(values)
```

### `r5_policy.anchor_for`

```python
def anchor_for(target, snapshot_sha, policies=None)
```

### `r5_policy.checkpoint_plan`

```python
def checkpoint_plan(anchor, tk, previous, revision, policies=None)
```

### `r5_policy.deep_due`

```python
def deep_due(tk, stop, current_trigger, first_trigger_tk)
```

### `r5_policy.position_due`

```python
def position_due(tk, stop, role, numbers=None, *, first_trigger_tk=None)
```

Separate map cadence; never enters a measurement plan or recipe.

### `r5_policy.compute_trigger`

```python
def compute_trigger(results, coincidence=False)
```

### `r5_policy.wall_from_met`

```python
def wall_from_met(met)
```

### `r5_policy.met_from_wall`

```python
def met_from_wall(wall)
```

### `r5_policy.cost_model`

```python
def cost_model(path=None)
```

### `r5_policy.plan_cost`

```python
def plan_cost(plan, model=None)
```

## Data maturity

Classify a window as waiting for data, provisional or final from its acquisition evidence.

Module: `engine.r5_maturity`. [View source](../_static/source/engine/r5_maturity.py).

### `r5_maturity.maturity`

```python
def maturity(evidence, stop)
```

## Checkpoint histories and pages

Assemble checkpoint measurements into histories and pages, including the flux/upper-limit display rule.

Module: `engine.r5_render`. [View source](../_static/source/engine/r5_render.py).

### `r5_render.flux_point`

```python
def flux_point(numbers)
```

Defines the checkpoint light curve’s flux/upper-limit decision; also used to schedule bin maps.

### `r5_render.applicable_position`

```python
def applicable_position(data, oid, item, role, record)
```

Only link a map belonging to the current measurement, including revisions.

### `r5_render.qc_reason`

```python
def qc_reason(qc)
```

### `r5_render.history`

```python
def history(data, state, oid)
```

### `r5_render.anchor_revision`

```python
def anchor_revision(state, oid)
```

### `r5_render.position_page`

```python
def position_page(record, *, event_base=None, files=(), site=None)
```

A revision page describes its stored map, while navigation leads to current pages.

### `r5_render.render`

```python
def render(data, state, oid, *, plot=True, update_index=True, site=None)
```

## Checkpoint records and revisions

Read, publish, retire and promote revisioned checkpoint products.

Module: `engine.r5_products`. [View source](../_static/source/engine/r5_products.py).

### `r5_products.position_window`

```python
def position_window(plan, role)
```

### `r5_products.resolve_path`

```python
def resolve_path(data, value)
```

### `r5_products.path_tree`

```python
def path_tree(data, value, *, relative=False, key=None)
```

### `r5_products.save`

```python
def save(data, path, value)
```

### `r5_products.event_root`

```python
def event_root(data, oid)
```

### `r5_products.current`

```python
def current(data, oid, tk, role, product='SUMMARY')
```

### `r5_products.publish`

```python
def publish(data, event, plan, role, product, numbers, *, evidence, inputs, science_digest, stamp, finality, files=(), fit_reference=None, run_dir=None)
```

### `r5_products.matches_plan`

```python
def matches_plan(record, item)
```

### `r5_products.matches_position`

```python
def matches_position(record, item)
```

### `r5_products.reconcile_pointers`

```python
def reconcile_pointers(data, state, oid)
```

### `r5_products.retire`

```python
def retire(data, oid, tk, product, role='cum')
```

### `r5_products.coincidence_info`

```python
def coincidence_info(data, oid)
```

Read the saved coincidence result; an unavailable result is not a successful empty query.

### `r5_products.coincidence`

```python
def coincidence(data, oid)
```

### `r5_products.first_trigger`

```python
def first_trigger(data, state, oid, tk, current_trigger)
```

### `r5_products.promote`

```python
def promote(data, record, evidence, stamp, *, numbers=None)
```

### `r5_products.carry`

```python
def carry(data, oid, tk, prior_tk)
```

### `r5_products.resolve`

```python
def resolve(data, identifier, label)
```

### `r5_products.history`

```python
def history(data, state, oid)
```

### `r5_products.render`

```python
def render(data, state, oid, *, plot=True)
```

### `r5_products.safe_render`

```python
def safe_render(data, state, oid, **kwargs)
```

## Likelihood fits and upper limits

Evaluate fixed-index measurements, quality checks and profile or Bayesian upper limits.

Module: `engine.product_likelihood`. [View source](../_static/source/engine/product_likelihood.py).

### `product_likelihood.open_likelihood`

```python
def open_likelihood(wd, model='model.xml', emin=100.0, emax=100000.0)
```

### `product_likelihood.fit_quality`

```python
def fit_quality(like, name, tol=0.001)
```

### `product_likelihood.profile_crossing`

```python
def profile_crossing(flux, loglike, peak, threshold=1.355, fit_status=None)
```

First downward crossing above the fitted/grid maximum; never an endpoint UL.

### `product_likelihood.recover_profile`

```python
def recover_profile(flux, loglike, codes, peak, best_flux, evaluate)
```

Retry failed fits needed for the UL, preserving the original attempts.

### `product_likelihood.fit_normalization`

```python
def fit_normalization(like, name)
```

Retry optimizer failures without changing freedoms, bounds or QC gates.

### `product_likelihood.fit_g2`

```python
def fit_g2(like, name, *, emin=100.0, emax=100000.0, out=None, free_index=True, limits=True)
```

## Product calculations

Build counts images, position maps, light curves, spectra and photon-triplet diagnostics from prepared data.

Module: `engine.product_science`. [View source](../_static/source/engine/product_science.py).

### `product_science.run_gt`

```python
def run_gt(tool, **params)
```

### `product_science.workspace`

```python
def workspace(source, out)
```

Reference immutable inputs; copy mutable source maps and XML before loading.

### `product_science.regenerate_srcmaps`

```python
def regenerate_srcmaps(wd)
```

### `product_science.coverage`

```python
def coverage(run)
```

### `product_science.image_data`

```python
def image_data(wd, event, out, emin=100.0, emax=100000.0)
```

### `product_science.flagged`

```python
def flagged(ts)
```

### `product_science.position`

```python
def position(wd, event, out, emin=100.0, emax=100000.0)
```

### `product_science.time_edges`

```python
def time_edges(start, stop, t0, choice, channel, classification='')
```

### `product_science.is_ccsn`

```python
def is_ccsn(classification)
```

### `product_science.slsn_neighbor_policy`

```python
def slsn_neighbor_policy(like, target, emin, emax)
```

Applies the SLSN product normalization census while preserving the parent model’s spectral-shape freedoms.

### `product_science.prepare_time_bin`

```python
def prepare_time_bin(source, event, out, start, stop, emin=100.0, emax=100000.0)
```

Use cached GTI events, preserving the original model/nuisance and selection.

### `product_science.lightcurve`

```python
def lightcurve(source, event, out, choice, emin, emax, prepared=None)
```

### `product_science.spectrum`

```python
def spectrum(wd, event, out, summary, emin, emax)
```

### `product_science.flash`

```python
def flash(source, event, cap=100.0)
```

### `product_science.parse_gtfindsrc`

```python
def parse_gtfindsrc(text)
```

Parses the source-localization output of `gtfindsrc`.

## Product construction and commands

Resolve events, build requested products and refresh retained presentation artifacts.

Module: `engine.products`. [View source](../_static/source/engine/products.py).

### `products.event_from_target`

```python
def event_from_target(target, plan, source_name=None)
```

### `products.ledger_items`

```python
def ledger_items(data)
```

### `products.resolve_event`

```python
def resolve_event(data, identifier, r5_label=None)
```

### `products.parse_products`

```python
def parse_products(value)
```

### `products.summary_for_window`

```python
def summary_for_window(record, window)
```

Bind spectral metadata to the window whose events are being fitted.

### `products.csv_rows`

```python
def csv_rows(out, rows)
```

### `products.build_event`

```python
def build_event(data, event, source, *, products=None, lc_bins=None, emin=100.0, emax=100000.0, automatic=False, client=None, live_coincidences=False, lock_held=False, retain=None, flash_cap=100.0, prepared_lc=None)
```

### `products.on_demand_event`

```python
def on_demand_event(args, data)
```

### `products.build_unavailable_event`

```python
def build_unavailable_event(data, event, source, reason)
```

A science/preparation outcome remains an outcome, never an autofix incident.

### `products.refresh_artifacts`

```python
def refresh_artifacts(data, event_name)
```

Re-render retained fits and recalculate UL crossings; preserve raw grids.

This is also a repair for pre-publication artifact layout changes. It never
reinterprets failed computations as successful ones or invokes Fermitools.

### `products.re_bin_fit`

```python
def re_bin_fit(role)
```

