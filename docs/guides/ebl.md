# Observed spectra and EBL

RubinLAT's displayed fluxes are **observed, not EBL-corrected**. The current product likelihood uses a target power-law model and does not apply an extragalactic background light (EBL) attenuation correction. Do not interpret a Spectrum page as an intrinsic, de-absorbed spectrum.

## Energy bands in the released examples

The stored Spectrum examples contain **six logarithmic bands from 0.1 to 100 GeV**. Always use the band boundaries and quality flags in the selected record; no attenuation value or source redshift is inferred by this guide. See [Spectrum](../products/spectrum.md) for the individual band measurements and limits.

The [spectrum implementation](../_static/source/engine/product_science.py) defines the bands and fixed-index fits; the [likelihood implementation](../_static/source/engine/product_likelihood.py) calculates their measurements.

## Current limits

The current product pages may omit an explicit EBL label. Finer energy bins and consistent product-page labelling are not implemented in the reviewed source. The interpretation above applies to the existing products.

Separate EBL study figures are not released Spectrum products and must not be substituted for a stored Spectrum result.
