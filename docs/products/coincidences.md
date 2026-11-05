# Coincidences

## What it answers

Does Orcus place this optical source in a stored transient localization during its T0 bracket?

## How it is computed

The query selects GCN-event dates within the measured optical bracket. For each localization it requests Orcus source membership at cumulative probability 0.9. It matches the exact source ID; it does not guess containment from a sky circle. Source-save dates are separate API filters from event dates.

The pipeline hashes every retained response. `complete` with an empty match list means the queried localizations returned no matches. `not_queried`, `no_bracket` and `incomplete` are not null results. A supported coincidence can activate deeper checkpoint products even without TS_g2≥9.

## How to read it

The panel lists the recorded query status, matches and bracket. The AT 2026nlu r4 record says `complete` with `matches=[]` and no unqueried localizations. It describes that saved query, not the current Orcus catalogue. AT 2026kyv also has a coincidence-only stored package.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/coincidences_record.md
```

## Stored example

```{figure} ../_static/examples/coincidences.png
:alt: AT 2026nlu Coincidences r4

AT 2026nlu Coincidences r4. This panel reproduces a stored query in a test package. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/AT2026nlu/COINCIDENCES/revisions/r4/coincidences.png`. Frozen P4b export; no live result.
```
