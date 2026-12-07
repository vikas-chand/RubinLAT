# Coincidences

The Coincidences page reports whether Orcus placed the optical source in a stored transient localization during the source's T0 uncertainty bracket. It describes a saved membership query, not the current Orcus catalogue.

## Read the result

The panel lists the query status, matches and time bracket.

| Status | Interpretation |
|---|---|
| `complete` with `matches=[]` | The queried localizations returned no matches. |
| `complete` with matches | The saved query found source-ID membership in the listed localizations. |
| `not_queried` | No query result is available. |
| `no_bracket` | The required optical time bracket is unavailable. |
| `incomplete` | Some event localizations could not be queried; inspect `unqueried_localizations`. |

The last three statuses are not null results. A supported coincidence can trigger additional checkpoint products even without TS_g2 ≥ 9. This membership result does not by itself establish a physical association.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

The query selects GCN-event dates within the measured optical bracket. For each localization, it requests Orcus source membership at cumulative probability **0.9** and matches the exact source ID. It does not estimate containment using a sky circle.

Source-save dates are separate API filters from event dates. The pipeline retains and hashes every response page, so the membership result can be traced to the saved query rather than a later catalogue state.

## Example

AT 2026nlu's revision-4 record says `complete`, with `matches=[]` and no unqueried localizations. AT 2026kyv also has a stored package containing coincidence results only.

```{figure} ../_static/examples/coincidences.png
:alt: AT 2026nlu Coincidences, revision 4

AT 2026nlu Coincidences, revision 4. This panel reproduces a saved query from a test analysis. No live result is shown.
```

## Files and record fields

```{include} ../_generated/coincidences_record.md
```
