# Position (TS map)

## What it answers

Where does a fitted test source improve the likelihood within this window?

## How it is computed

The product samples a 51×51 map at 0.1° spacing. At each position it uses a free index within Γ∈[1,3.5]. The label “descriptive 2-dof TS” distinguishes this estimator from TS_g2.

A dropout has TS≤0.01 with a 3×3 neighbourhood maximum ≥0.3. The repair tries indices −2, −3 and −3.5, each with normalization starts 0.5 and 5. It retains the best converged TS and repeats the mask check for newly exposed dropouts. `dropout_mask.fits` stores initial, remaining and refitted masks. The direct multistart seed check should agree with the map to 10⁻³ TS.

P3 requests a bin map for every displayed flux bin (TS_g2 ≥ 4, QC PASS). It requests cumulative maps at decade marks, the final class checkpoint and the first compute trigger. Quiet cumulative windows can therefore have maps. A map may remain unavailable when the window has no exposure.

For binned likelihood, contours give maximum angular extents. They are not a `gtfindsrc` localization. The unbinned branch may run `gtfindsrc` when the map peak reaches 25; its record must say it was built. No numerical systematic correction is adopted on these product pages.

## How to read it

The white plus marks the input position. An orange cross marks the reported peak when present. Orange and white contours lie at peak TS minus 2.30 and 4.61. They describe the map's statistical surface. The color bar is the free-index TS.

The SN 2017egm panel reports 499 refitted pixels and a seed map–direct difference of −1.25. Its record says `MISMATCH: map and multistart seed differ`; the figure remains a diagnostic with validation pending. Do not treat its contour as a verified localization.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/position_record.md
```

## Stored example

```{figure} ../_static/examples/position.png
:alt: SN 2017egm Position r3, archival replay

SN 2017egm Position r3, archival replay. The retained seed mismatch is part of the example. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/SN2017egm/POSITION/revisions/r3/position.png`. Frozen P4b export; no live result.
```

### A flux-bin map and a quiet decade window

The P3 real check stores a 0–1000 s bin map (peak TS 6.1574597359) and a 0–10000 s cumulative map (peak TS 3.7742245197). Both have zero dropout pixels. Their seed differences are 3.13×10⁻⁶ and 9.20×10⁻⁶ TS. Neither reaches the map localization threshold.

```{figure} ../_static/examples/p3_bin_tsmap.png
:alt: GRB261010A_P3 bin map, 0–1000 s

GRB261010A_P3 bin map, 0–1000 s. Test on archival data; source lineage: `tsmaps_p3/real_checks/nice10_orchestrator/`. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/position.png`. Frozen P4b export; no live result.
```

```{figure} ../_static/examples/p3_decade_tsmap.png
:alt: GRB261010A_P3 quiet cumulative window, 0–10000 s

GRB261010A_P3 quiet cumulative window, 0–10000 s. It illustrates an unconditional decade map, not a separate quiet-event detection. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/real_p3/r5_products/bc5b6d27cce71644cae163de/10000_cum/POSITION/r1/position.png`. Frozen P4b export; no live result.
```

No separate quiet-event decade-map fixture appears in the selected P4b export. This quiet cumulative interval is the available example.
