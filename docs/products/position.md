# Position (TS map)

The Position page shows how much a fitted test source improves the likelihood at each location in a window. Use it to inspect the spatial TS surface, its numerical diagnostics and any reported localization.

## Read the map

| Feature | Meaning |
|---|---|
| Color bar | Free-index TS, labelled “descriptive 2-dof TS”. |
| White plus | Supplied target position. |
| Orange cross, when present | Reported peak position. |
| Orange contour | Peak TS minus 2.30. |
| White contour | Peak TS minus 4.61. |

The map uses a free photon index within Γ∈[1,3.5]. Its TS differs from the fixed-Γ=2 `TS_g2` used to decide whether to display a flux point. The contours describe the map's statistical surface.

```{warning}
A map peak of TS ≥ 25 sets the record's `localized` flag, but this threshold does not check the seed-validation or dropout-repair results. Inspect `seed_validation`, `remaining_dropouts` and the refit diagnostics before using a localization. A flagged or unresolved map remains a diagnostic.
```

For binned likelihood, reported contour radii are maximum angular extents, not a `gtfindsrc` localization. The unbinned branch can run `gtfindsrc` when the map peak reaches TS=25; use that result only when `gtfindsrc_status` says `built`. No numerical localization systematic is adopted on these product pages.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

The calculation samples a 51×51 map at 0.1° spacing. It identifies a dropout when TS≤0.01 and the maximum within its 3×3 neighbourhood is ≥0.3. Each repair tries spectral-index parameters −2, −3 and −3.5, each with normalization starts 0.5 and 5. Among optimizer attempts with return code 0, the calculation retains the largest TS, with a floor of zero; the mask check then repeats for newly exposed dropouts. The repair does not additionally require the full fit-QC status to be PASS.

`dropout_mask.fits` retains the initial mask plus the `REMAINING` and `REFITTED` masks. `REFITTED` counts attempted pixels, not guaranteed successful repairs: if every optimizer attempt at a pixel fails, the current code writes TS=0 and still marks that pixel as refitted. Consult `dropout_refits.json` as well as the remaining mask. The direct multistart check at the supplied position should agree with the map to 10⁻³ TS.

A bin map is requested for every displayed flux bin (TS_g2 ≥ 4, QC PASS and no `fit_failed` outcome). Cumulative maps are requested at the designated [checkpoint marks](checkpoints.md), the final class checkpoint and the first compute trigger. Quiet cumulative windows can therefore have maps. A scheduled map can be unavailable when there is no retained exposure, including a fully Sun-excluded window.

## Examples

### A map with unresolved validation

The SN 2017egm panel reports 499 refitted pixels and a seed map–direct difference of approximately −1.25 TS. Its record says `MISMATCH: map and multistart seed differ`. Validation remains pending, so the contour is not a verified localization.

```{figure} ../_static/examples/position.png
:alt: SN 2017egm TS map, revision 3, with a seed-validation mismatch

SN 2017egm Position, revision 3, from an archival replay. The seed mismatch is retained in the example. No live result is shown.
```

### A flux-bin map and a quiet cumulative window

The GRB 261010A example contains a 0–1000 s bin map with peak TS≈6.16 and a 0–10000 s cumulative map with peak TS≈3.77. Both have zero dropout pixels. Their seed differences are approximately 3.13×10⁻⁶ and 9.20×10⁻⁶ TS, respectively. Neither reaches the map-localization threshold.

```{figure} ../_static/examples/p3_bin_tsmap.png
:alt: GRB 261010A bin TS map, 0–1000 s

GRB 261010A bin map, 0–1000 s, from a test on archival data. No live result is shown.
```

```{figure} ../_static/examples/p3_decade_tsmap.png
:alt: GRB 261010A quiet cumulative TS map, 0–10000 s

GRB 261010A quiet cumulative map, 0–10000 s. This map was scheduled independently of a compute trigger. It illustrates a quiet interval within the same event, not a separate quiet-event detection. No live result is shown.
```

A separate quiet-event example is not available in the selected gallery; the quiet cumulative interval above is the available demonstration.

## Files and record fields

```{include} ../_generated/position_record.md
```
