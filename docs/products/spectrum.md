# Spectrum

## What it answers

Which energy bands contain measured flux, limits or unusable fits?

## How it is computed

The current product uses two logarithmic bins per energy decade. The default 100–100000 MeV range therefore has six bands. Each band fits Γ=2 with the product likelihood kernel. The code converts integrated photon flux to E²dN/dE at the geometric-mean energy; the vertical unit is erg cm⁻² s⁻¹.

Flux display requires TS_g2 ≥ 4 with QC PASS. Lower-TS bands use the profile UL. Grey failed-fit diagnostics in the stored legacy figure are not science points. R5 deep-product scheduling follows the compute trigger and later decade/final checkpoints after that trigger. P3's independent map cadence does not force a Spectrum at every map checkpoint.

Fine energy bins and explicit EBL labels are **not yet built** under round 14.

## How to read it

The horizontal axis is energy in GeV. Horizontal bars mark energy-band edges. Vertical bars show the stored flux errors, while downward arrows denote limits. Grey symbols and “QC failed” identify diagnostic fits. Read each band row before using the spectrum. The SN example preserves the band results of its legacy product recipe.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/spectrum_record.md
```

## Stored example

```{figure} ../_static/examples/spectrum.png
:alt: SN 2017egm Spectrum r5, archival replay

SN 2017egm Spectrum r5, archival replay. This is the stored six-band product, not a round-14 fine-bin product. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/SN2017egm/SPECTRUM/revisions/r5/spectrum.png`. Frozen P4b export; no live result.
```
