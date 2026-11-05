# XRT-style follow-up checkpoints

## What it answers

Which time intervals have LAT measurements, and what can change when more data arrive?

## How it is computed

The ladder ends at the admitted class horizon. It steps by 1000 s through 10000 s, by 10000 s through 100000 s, then by 100000 s through 800000 s, with a 864000 s checkpoint. Longer horizons add million-second steps through 10⁷ s and ten-million-second steps thereafter. The class stop is always included.

Each checkpoint has a cumulative window from T0 and a bin from the preceding boundary. The recipe depends on each window's duration, so a bin and its cumulative partner can use different recipes. See the [generated table](../reference/recipes.md).

P3 builds POSITION for every displayed flux bin. Cumulative maps are due at 10000, 100000, 864000, 10000000 and 100000000 s when within the class horizon, at the class stop and at the first compute trigger. These are the literal `DECADE_MARKS` values, including the 10-day checkpoint. The current trigger is TS_g2≥9 with QC PASS or a supported coincidence.

For optical events, the first detection and a qualifying prior non-detection define a T0 uncertainty bracket. The prior point must use the same filter and reach at least the detection magnitude. The scheduler merges early bins at the first ladder boundary at or after that uncertainty. Missing or conflicting clocks can hold an event.

## How to read it

PROVISIONAL means the initial covered window has a result. FINAL requires both data horizons beyond the stop by 72 h, a sufficiently late FT2 refetch and snapshot, and a distinct full-window refetch query. `WAITING_DATA` is not an upper limit. A cumulative result carried across an unexposed bin retains its source record and is not a new fit.

The C5 replay reaches a FINAL 80000 s checkpoint. FINAL applies to this replay's evidence. It is not a live result. P4b's R5 headers show the checkpoint lower bound but omit an available later data horizon (V-P4b-01).

## Files and record fields

R5 saves `history.json`, `lightcurve.csv`, per-window `SUMMARY/rN/record.json`, `current.json` pointers, and POSITION records with a `window` object. Fields include `t_k`, `role`, `interval`, `plan`, `evidence`, `science_digest`, `finality`, `numbers`, `files` and `supersedes`. The [schema reference](../reference/schema.md) inventories the actual record shape.

## Stored example

The [GRB 261010A notebook](../examples/grb261010a_followup.ipynb) prints the current checkpoint table from the round-5 replay and plots the first flux bin with its P3 map. C5 and P3 are separate runs; the notebook verifies their first-bin TS and flux agree before placing them together.

```{figure} ../_static/examples/lightcurve.png
:alt: GRB 261010A round-5 follow-up replay

GRB 261010A round-5 follow-up replay. Use the table to distinguish no-view gaps from waiting intervals. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/grb_replay/r5_products/73405e619ed2692feb0b2d11/lightcurve.png`. Frozen P4b export; no live result.
```
