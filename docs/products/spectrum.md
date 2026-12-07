# Spectrum

The Spectrum page shows which energy bands contain a flux measurement, an upper limit or an unusable fit. Check each band's quality before using it in a spectral interpretation.

## Read the spectrum

The horizontal axis is energy in GeV. The vertical axis is E²dN/dE in erg cm⁻² s⁻¹, evaluated at the geometric-mean energy of each band.

| Feature | Meaning |
|---|---|
| Horizontal bars | Energy-band edges. |
| Vertical bars | Stored flux uncertainties. |
| Downward arrows | Profile upper limits. |
| Grey symbols labelled “QC failed” | Diagnostic fits that must not be used as science points. |

A flux point requires TS_g2 ≥ 4 and QC PASS. A valid lower-TS band uses its 95% profile upper limit when one is available. Inspect the band rows when a fit or limit is unavailable; a missing result is not a zero flux.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

The product uses two logarithmic bins per energy decade. The default 100–100000 MeV range therefore contains six bands. Each band is fitted at Γ=2 with the product likelihood calculation. The integrated photon flux is converted to E²dN/dE at the band's geometric-mean energy.

In checkpoint follow-up, a Spectrum is scheduled at the first compute trigger and at later designated marks or the final class checkpoint after that trigger. The independent TS-map cadence does not require a Spectrum at every map checkpoint.

```{note}
Finer energy bins and explicit “observed, not EBL-corrected” product-page labels are planned but not implemented. The current product applies no EBL attenuation correction. See [EBL labelling](../guides/ebl.md).
```

## Example

The SN 2017egm example preserves the six-band results of its on-demand analysis, including failed-fit diagnostics.

```{figure} ../_static/examples/spectrum.png
:alt: SN 2017egm six-band Spectrum, revision 5

SN 2017egm Spectrum, revision 5, from an archival replay. This is the current six-band product; no live result is shown.
```

## Files and record fields

```{include} ../_generated/spectrum_record.md
```
