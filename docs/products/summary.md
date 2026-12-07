# Summary

The Summary page reports the LAT measurement at the supplied position for each stored window. Use it to check the fixed-index TS, flux or upper limit before opening the other products.

## Read the result

The fixed-index result uses photon index Γ=2. Its interpretation depends on both TS and fit quality:

| Result | Interpretation |
|---|---|
| TS_g2 ≥ 4 and QC PASS | Display a flux point. |
| TS_g2 < 4 and QC PASS | Display the 95% profile upper limit when a valid limit is available. |
| Failed fit or unavailable exposure/data | Read the recorded status; do not treat a missing measurement as a flux or limit. |
| TS_g2 ≥ 9 and QC PASS | The on-demand verdict says “LAT excess; watch”; checkpoint follow-up also uses this threshold to trigger additional computation. |

The Summary figure shows one blue bar per stored window, with a dashed line at TS=9. That line is a product flag, not a discovery significance. The TS and trigger are not trial-calibrated. A supported [coincidence](coincidences.md) provides a separate route to the compute trigger.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

The likelihood fit fixes the target at Γ=2 and reoptimizes the null likelihood. It stores `TS_raw` and clips negative values to zero in `TS_g2`. The record retains the flux, profile upper limit, separate Bayesian-limit diagnostic and fit diagnostics. The [upper-limit guide](index.md#upper-limits) explains why the two limit estimators must not be interchanged.

A free-index refinement is a separate result with its own diagnostics; it does not replace the fixed-index fit. Checkpoint follow-up builds SUMMARY for each eligible cumulative window and bin. Its TS maps follow a separate [map cadence](checkpoints.md).

## Example

The AT 2026nlu record below has TS_g2≈3.51 and a profile upper limit of approximately 6.09×10⁻⁹ ph cm⁻² s⁻¹. The single bar represents the stored SN-channel window in a test analysis.

```{figure} ../_static/examples/summary.png
:alt: AT 2026nlu Summary, revision 5

AT 2026nlu Summary, revision 5. This figure shows a stored test result; no live result is shown.
```

## Files and record fields

The inventory below describes the stored example. Exact recorded values are retained in the source record when the complete gallery export is available.

```{include} ../_generated/summary_record.md
```
