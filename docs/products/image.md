# Image

## What it answers

Where do the selected LAT photons lie relative to the target and model sources?

## How it is computed

The pipeline sums a prepared counts cube over energy, or bins the selected events for an unbinned run. The default product band is 100–100000 MeV. It evaluates the 68% PSF radius at 1 GeV with `gtpsf`. The image shows counts, not source probabilities or a background-subtracted excess.

The checkpoint runner retains an IMAGE for exposed cumulative windows. An IMAGE does not establish the P3 requirement for a separate POSITION TS map.

## How to read it

The color bar gives counts. The white plus marks the target. Orange open circles mark 4FGL sources in the fitted model. The dashed white circle gives the 1 GeV PSF68 radius; it is not a localization error. AT 2026nlu's stored image contains 8425 counts.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/image_record.md
```

## Stored example

```{figure} ../_static/examples/image.png
:alt: AT 2026nlu Image r4, from the phase-2 test package

AT 2026nlu Image r4, from the phase-2 test package. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/AT2026nlu/IMAGE/revisions/r4/image.png`. Frozen P4b export; no live result.
```
