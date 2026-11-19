# Summary

## What it answers

Does this window contain a LAT excess at the supplied position?

## How it is computed

The product kernel fits the target at Γ=2 and reoptimizes the null likelihood. It stores `TS_raw` and clips negative values to zero in `TS_g2`. The Summary reports fluxes, profile and Bayesian limits, and fit diagnostics. The legacy verdict marks TS_g2 ≥ 9 with QC PASS as “LAT excess; watch”. R5 uses the same TS threshold for its compute trigger, with a separate coincidence route.

The fixed-index flux/UL decision uses TS_g2 ≥ 4 with QC PASS. A free-index refinement is a separate result. It does not replace the fixed-index fit. R5 builds SUMMARY for each eligible cumulative window and bin; P3 adds a separate map cadence.

## How to read it

The horizontal dashed line is the TS=9 product flag. Each blue bar is a stored window's fixed-index TS. The bar is not a discovery significance. Read the result's QC alongside it. The pictured AT 2026nlu record has TS_g2=3.5105979834 and a profile UL of 6.0903122547×10⁻⁹ ph cm⁻² s⁻¹.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/summary_record.md
```

## Stored example

```{figure} ../_static/examples/summary.png
:alt: AT 2026nlu Summary r5

AT 2026nlu Summary r5. The single bar represents the stored SN-channel window, a test run. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/AT2026nlu/SUMMARY/revisions/r5/summary.png`. Frozen P4b export; no live result.
```
