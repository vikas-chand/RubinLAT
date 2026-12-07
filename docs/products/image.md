# Image

The Image page shows where selected LAT photons fall relative to the target and the sources in the fitted model. It is a counts image; use the [Position page](position.md) for the likelihood TS map.

## Read the image

| Feature | Meaning |
|---|---|
| Color bar | Number of selected photon counts. |
| White plus | Supplied target position. |
| Orange open circles | 4FGL sources included in the fitted model. |
| Dashed white circle | 68% point-spread-function radius at 1 GeV. |

The counts have not been background-subtracted and are not source probabilities. The dashed PSF circle describes the instrument response at 1 GeV; it is not a localization error for the target.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

The pipeline sums a prepared counts cube over energy, or bins the selected events for an unbinned run. The default product band is 100–100000 MeV. It evaluates the 68% PSF radius at 1 GeV with `gtpsf`.

The checkpoint runner retains an IMAGE for exposed cumulative windows with a prepared analysis. IMAGE and POSITION are separate products: an available image does not satisfy a scheduled TS-map request.

## Example

AT 2026nlu's stored image contains 8425 counts.

```{figure} ../_static/examples/image.png
:alt: AT 2026nlu counts image, revision 4

AT 2026nlu Image, revision 4, from a stored test analysis. No live result is shown.
```

## Files and record fields

```{include} ../_generated/image_record.md
```
