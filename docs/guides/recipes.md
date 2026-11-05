# Recipe choice and long windows

The current R5 policy selects SHORT for durations ≤100000 s, MEDIUM for longer windows through 30 d, and LONG above 30 d. The [settings table](../reference/recipes.md) is generated from the code on each documentation build.

SHORT uses an unbinned target-plus-diffuse model. Its reference domain is 1300 s; longer SHORT intervals carry a validation warning. MEDIUM uses a binned model and freezes catalog sources at their catalog values and Galactic/isotropic normalizations at 1. LONG retains the SN-r3 model freedoms: Galactic and isotropic normalizations are free, and catalog normalizations within 3° can vary. LONG is **not a frozen-nuisance recipe** at `2026263`.

The main D1 brief described LONG as frozen. The implementation and the round-10 report disagree with that description: “LONG retains its existing likelihood freedoms”. This guide follows the source. The frozen-nuisance recipe applies to MEDIUM.

MEDIUM and LONG use the 25° Sun cut by default. SHORT remains flag-only. All three use Γ=2 for the primary measurement. MEDIUM/LONG request a separate free-index refinement at TS_g2≥10. That refinement does not overwrite the Γ=2 model or its flux and UL.

## SN 2017egm regression

The phase-0 isotropic energy-dispersion correction leaves the GRB and empty-field gates passing. It does not restore the SN reference gate: the corrected SN run has TS=32.1915763111 and Γ=2.9887986802, outside the frozen Γ interval [1.7,2.6]. A stored product marked built is not evidence that this reference reproduction passed.

The gallery SN light curve belongs to a legacy on-demand product. It is useful for reading fluxes and limits, but it does not validate the current R5 LONG recipe. MEDIUM has no reference reproduction; LONG remains labelled NOT_VALIDATED in the policy.

```{figure} ../_static/examples/sn2017egm_lightcurve.png
:alt: SN 2017egm stored light curve, archival replay

SN 2017egm stored light curve, archival replay. The current page suppresses invalid bins; it does not establish LONG reference validation. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/SN2017egm/lightcurve.png`. Frozen P4b export; no live result.
```
