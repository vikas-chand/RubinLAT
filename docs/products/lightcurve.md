# Light curve

## What it answers

How does the LAT flux or its limit change between follow-up intervals?

## How it is computed

R5 assembles its light curve from current bin SUMMARY records. Each interval uses its own duration-based recipe. A flux point requires TS_g2 ≥ 4 and QC PASS; a valid lower-TS fit contributes its 95% profile UL. QC failures, absent exposure and waiting data do not become zero-valued measurements.

The older on-demand LIGHTCURVE product has separate cadence options. Its GRB default starts with eight logarithmic bins and merges them until each has at least three photons with source probability >0.9. This is not the R5 checkpoint ladder. The CLI also accepts fixed or numbered bins. P3 links each eligible R5 flux bin to its own current map.

## How to read it

The P4b assembled plot uses seconds since T0 and photon flux in ph cm⁻² s⁻¹. Blue circles show flux points; magenta downward triangles show upper limits. The companion TS panel and table identify the same intervals. The pre-executed notebook adds interval bars and flux uncertainties from the records.

The round-5 replay has a first-bin flux at TS_g2=5.6583516230. Several later intervals say “not in LAT view”. They are gaps, not upper limits. Legacy LIGHTCURVE PNGs can show grey QC-failed diagnostic points; the P4b assembled light curve suppresses them.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/lightcurve_record.md
```

## Stored example

```{figure} ../_static/examples/lightcurve.png
:alt: GRB261010A_C5 assembled light curve

GRB261010A_C5 assembled light curve. Archival round-5 replay retained in the P4b export. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/grb_replay/r5_products/73405e619ed2692feb0b2d11/lightcurve.png`. Frozen P4b export; no live result.
```

[Run the stored-data notebook](../examples/grb261010a_followup.ipynb) to reproduce a light curve and inspect its matching P3 bin map.
