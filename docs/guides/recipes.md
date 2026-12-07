# Analysis recipes and validation limits

RubinLAT chooses an analysis recipe from the **duration of each measurement window**. A checkpoint has a bin window and a cumulative window, so the two can use different recipes. The event class sets the follow-up horizon; it does not directly select the likelihood recipe. See [Checkpoints](../products/checkpoints.md) for the schedule and [Recipe settings](../reference/recipes.md) for the complete generated values.

## Which recipe is used?

| Recipe | Window duration | Model and free parameters | Validation scope |
|---|---|---|---|
| SHORT | ≤100000 s | Unbinned target plus diffuse emission; no 4FGL field sources. | The GRB reference domain is 1300 s. Longer SHORT windows carry a validation warning. |
| MEDIUM | >100000 s through 30 d (2592000 s) | Binned model; catalog sources fixed at catalog values; Galactic and isotropic normalizations fixed at 1. | `NOT_VALIDATED`: no reference reproduction of this recipe with fixed nuisance parameters. |
| LONG | >30 d (2592000 s) | Binned model; Galactic and isotropic normalizations free; catalog normalizations within 3° can vary. | `NOT_VALIDATED`: the LONG reproduction failed. |

MEDIUM and LONG apply a **25° Sun cut** by default. SHORT only flags Sun proximity. All three use **Γ=2** for the primary measurement. At **`TS_g2 ≥ 10`**, MEDIUM/LONG request a separate free-index refinement. It does not overwrite the Γ=2 model, flux or upper limit. A failed refinement does not by itself invalidate a separately passing fixed-index result.

The generated settings include values inherited from the underlying analysis profiles. In particular, `ul_method=bayesian_calc_int_95` and SHORT's `target_index_free=true` do not describe the primary checkpoint measurement: the measurement explicitly fixes Γ=2 and displays `ul95_profile`. The Bayesian upper limit is retained as a separate diagnostic. See [the measurement implementation](../_static/source/engine/r5_recipes.py) and [quality flags](quality.md).

## Class horizons and held events

The [class-horizon table](../reference/recipes.md#class-horizons) retains the policy values for every recognized family. A listed horizon is not a promise that the family is active. TDE, LFBOT and nova entries remain held for unresolved policy or clock information. Multiple recognized optical families produce a classification-conflict hold; the current scheduler does not combine broker probabilities into a mixed cadence. Missing trigger times, conflicting clocks and missing optical brackets also require the applicable admission policy to be satisfied.

Source: [scheduling and recipe policy](../_static/source/engine/r5_policy.py), particularly `class_row`, `anchor_for`, `checkpoint_plan` and `recipe`.

## SN 2017egm reference check

After correcting the isotropic energy-dispersion treatment, the GRB and empty-field reference checks pass. The SN reference check still fails: the corrected result has **TS≈32.19** and **Γ≈2.99**, outside the required Γ interval **[1.7,2.6]**. A product marked `built` does not establish that the reference reproduction passed. The [validation page](../validation.md) links the result records with their full numerical precision.

The example SN light curve was produced on demand. It illustrates how to read fluxes and limits, but does not validate the current LONG checkpoint recipe. MEDIUM still has no reference reproduction, and LONG retains its `NOT_VALIDATED` label.

```{figure} ../_static/examples/sn2017egm_lightcurve.png
:alt: SN 2017egm stored light curve, archival replay

SN 2017egm light curve from stored data. Invalid bins are suppressed. This example does not establish LONG reference validation and is not a live result.
```
