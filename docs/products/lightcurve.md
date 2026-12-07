# Light curve

The Light curve page shows how the LAT flux or its upper limit changes across follow-up intervals. Read the interval table alongside the plot to distinguish measurements, limits and gaps.

## Read the light curve

The assembled checkpoint plot uses seconds since T0 on the horizontal axis and photon flux in ph cm⁻² s⁻¹ on the vertical axis. Each point is placed at its checkpoint's end time. Blue circles show flux points; magenta downward triangles show 95% upper limits. The companion TS panel and table refer to the same intervals.

| Interval result | What appears in the assembled plot |
|---|---|
| TS_g2 ≥ 4, QC PASS and no `fit_failed` outcome | A flux point. |
| Valid lower-TS fit with an available profile limit | A 95% upper-limit marker. |
| Failed fit, no retained exposure or waiting data | A gap, with the reason retained in the table. |

An interval labelled “not in LAT view” is a gap, not an upper limit or a zero-valued measurement. On-demand LIGHTCURVE figures can show grey QC-failed diagnostic points; the assembled checkpoint light curve suppresses them. The [stored-data notebook](../examples/grb261010a_followup.ipynb) adds interval bars and flux uncertainties from the records.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

### Checkpoint follow-up

The light curve is assembled from the current bin SUMMARY records. Each interval uses a recipe selected by its own duration. A valid lower-TS measurement contributes its 95% profile upper limit; failed or unavailable values are not replaced with zeros. Each eligible flux bin links to its own current TS map when that map is available.

### On-demand LIGHTCURVE

The on-demand product uses separate cadence options. Its GRB default starts with eight logarithmic bins and merges them until each contains at least three photons with source probability >0.9. If fewer than three such photons exist over the whole interval, the product remains `pending` with no eligible bin. The CLI also accepts fixed-width or numbered bins.

This photon-based binning is separate from the [checkpoint ladder](checkpoints.md). On-demand LIGHTCURVE figures use days from the reference time and place points at bin centres; check the axis label when comparing them with checkpoint plots.

## Example

The GRB 261010A archival replay has a first-bin flux at TS_g2≈5.66. Several later intervals are labelled “not in LAT view”.

```{figure} ../_static/examples/lightcurve.png
:alt: GRB 261010A assembled checkpoint light curve

GRB 261010A assembled light curve from an archival replay. No live result is shown.
```

[Run the stored-data notebook](../examples/grb261010a_followup.ipynb) to reproduce the light curve and inspect the corresponding first-bin TS map. Re-execution requires the complete gallery records.

## Files and record fields

```{include} ../_generated/lightcurve_record.md
```
