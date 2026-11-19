# Python API index

Generated signatures and docstrings from the source AST. These internal interfaces are not a stable external API. Science calls require prepared inputs and the pipeline locking contract.

## r5_policy

Source: [engine/r5_policy.py](../_static/source/engine/r5_policy.py).

```python
def ladder(t_stop_s)
```

```python
def finite(value)
```

```python
def optical_bracket(points, t_fd=None)
```

```python
def merge_for_bracket(checkpoints, delta_s, optical=True)
```

```python
def class_row(target)
```

```python
def recipe(duration, policies=None)
```

```python
def valid_policies(values)
```

```python
def anchor_for(target, snapshot_sha, policies=None)
```

```python
def checkpoint_plan(anchor, tk, previous, revision, policies=None)
```

```python
def deep_due(tk, stop, current_trigger, first_trigger_tk)
```

```python
def position_due(tk, stop, role, numbers=None, *, first_trigger_tk=None)
```

Separate map cadence; never enters a measurement plan or recipe.

```python
def compute_trigger(results, coincidence=False)
```

```python
def wall_from_met(met)
```

```python
def met_from_wall(wall)
```

```python
def cost_model(path=None)
```

```python
def plan_cost(plan, model=None)
```

## r5_maturity

Source: [engine/r5_maturity.py](../_static/source/engine/r5_maturity.py).

```python
def maturity(evidence, stop)
```

## r5_render

Source: [engine/r5_render.py](../_static/source/engine/r5_render.py).

```python
def flux_point(numbers)
```

The R5 light curve's flux/UL decision, also used by POSITION scheduling.

```python
def applicable_position(data, oid, item, role, record)
```

Only link a map belonging to the current measurement, including revisions.

```python
def qc_reason(qc)
```

```python
def history(data, state, oid)
```

```python
def anchor_revision(state, oid)
```

```python
def position_page(record, *, event_base=None, files=(), site=None)
```

A revision page describes its stored map, while navigation leads to current pages.

```python
def render(data, state, oid, *, plot=True, update_index=True, site=None)
```

## r5_products

Source: [engine/r5_products.py](../_static/source/engine/r5_products.py).

```python
def position_window(plan, role)
```

```python
def resolve_path(data, value)
```

```python
def path_tree(data, value, *, relative=False, key=None)
```

```python
def save(data, path, value)
```

```python
def event_root(data, oid)
```

```python
def current(data, oid, tk, role, product='SUMMARY')
```

```python
def publish(data, event, plan, role, product, numbers, *, evidence, inputs, science_digest, stamp, finality, files=(), fit_reference=None, run_dir=None)
```

```python
def matches_plan(record, item)
```

```python
def matches_position(record, item)
```

```python
def reconcile_pointers(data, state, oid)
```

```python
def retire(data, oid, tk, product, role='cum')
```

```python
def coincidence_info(data, oid)
```

Read the phase-2 product; do not invent an empty successful query.

```python
def coincidence(data, oid)
```

```python
def first_trigger(data, state, oid, tk, current_trigger)
```

```python
def promote(data, record, evidence, stamp, *, numbers=None)
```

```python
def carry(data, oid, tk, prior_tk)
```

```python
def resolve(data, identifier, label)
```

```python
def history(data, state, oid)
```

```python
def render(data, state, oid, *, plot=True)
```

```python
def safe_render(data, state, oid, **kwargs)
```

## product_likelihood

Source: [engine/product_likelihood.py](../_static/source/engine/product_likelihood.py).

```python
def open_likelihood(wd, model='model.xml', emin=100.0, emax=100000.0)
```

```python
def fit_quality(like, name, tol=0.001)
```

```python
def profile_crossing(flux, loglike, peak, threshold=1.355, fit_status=None)
```

First downward crossing above the fitted/grid maximum; never an endpoint UL.

```python
def recover_profile(flux, loglike, codes, peak, best_flux, evaluate)
```

Retry failed fits needed for the UL, preserving the original attempts.

```python
def fit_normalization(like, name)
```

Retry optimizer failures without changing freedoms, bounds or QC gates.

```python
def fit_g2(like, name, *, emin=100.0, emax=100000.0, out=None, free_index=True, limits=True)
```

## product_science

Source: [engine/product_science.py](../_static/source/engine/product_science.py).

```python
def run_gt(tool, **params)
```

```python
def workspace(source, out)
```

Reference immutable inputs; copy mutable source maps and XML before loading.

```python
def regenerate_srcmaps(wd)
```

```python
def coverage(run)
```

```python
def image_data(wd, event, out, emin=100.0, emax=100000.0)
```

```python
def flagged(ts)
```

```python
def position(wd, event, out, emin=100.0, emax=100000.0)
```

```python
def time_edges(start, stop, t0, choice, channel, classification='')
```

```python
def is_ccsn(classification)
```

```python
def slsn_neighbor_policy(like, target, emin, emax)
```

P15 product-only census; parent profiles and shape freedoms are preserved.

```python
def prepare_time_bin(source, event, out, start, stop, emin=100.0, emax=100000.0)
```

Use cached GTI events, preserving the original model/nuisance and selection.

```python
def lightcurve(source, event, out, choice, emin, emax, prepared=None)
```

```python
def spectrum(wd, event, out, summary, emin, emax)
```

```python
def flash(source, event, cap=100.0)
```

```python
def parse_gtfindsrc(text)
```

Parser ported from the vendored validated localizer, lines 171-176.

## products

Source: [engine/products.py](../_static/source/engine/products.py).

```python
def event_from_target(target, plan, source_name=None)
```

```python
def ledger_items(data)
```

```python
def resolve_event(data, identifier, r5_label=None)
```

```python
def parse_products(value)
```

```python
def summary_for_window(record, window)
```

Bind spectral metadata to the window whose events are being fitted.

```python
def csv_rows(out, rows)
```

```python
def build_event(data, event, source, *, products=None, lc_bins=None, emin=100.0, emax=100000.0, automatic=False, client=None, live_coincidences=False, lock_held=False, retain=None, flash_cap=100.0, prepared_lc=None)
```

```python
def on_demand_event(args, data)
```

```python
def build_unavailable_event(data, event, source, reason)
```

A science/preparation outcome remains an outcome, never an autofix incident.

```python
def refresh_artifacts(data, event_name)
```

Re-render retained fits and recalculate UL crossings; preserve raw grids.

This is also a repair for pre-publication artifact layout changes. It never
reinterprets failed computations as successful ones or invokes Fermitools.

```python
def re_bin_fit(role)
```

