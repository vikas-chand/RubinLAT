# Flash (photon triplets)

The Flash page reports whether three selected photons arrive close together near the supplied position. This diagnostic applies to the GRB channel.

## Read the result

A `hit` means the shortest selected three-photon interval is no larger than the configured cap, **100 s by default**. The record also reports the selected photons, their count, the shortest interval and the data coverage.

```{warning}
This is an observed separation between photons selected within the good-time intervals. The record sets `calibrated=False`: it supplies neither a calibrated null significance nor a dead-time correction. A triplet hit alone is not a detection significance.
```

A non-GRB analysis returns `not_applicable`. That status is different from a GRB search with no triplet hit. When fewer than three photons meet the selection, no three-photon interval can be measured.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## How it is computed

The calculation selects photons within **1°** of the supplied position and in the **100–100000 MeV** energy band. It sorts arrival times and finds the minimum `t[i+2] − t[i]`. A hit requires that interval to be no larger than the configured cap.

TS-map scheduling controls POSITION products; it does not add a Flash schedule.

## Example and availability

The AT 2026nlu panel records `not_applicable` because this analysis uses the SN channel. A status-only panel is a valid product output.

```{figure} ../_static/examples/flash.png
:alt: AT 2026nlu Flash, revision 3, marked not applicable

AT 2026nlu Flash, revision 3, from a stored test analysis. The status records non-applicability, not a null GRB triplet search. No live result is shown.
```

Neither the checkpoint replay nor the map example for GRB 261010A contains a built Flash product in the selected gallery. A successful GRB Flash figure is therefore unavailable here. The older GRB 090902B regression contains a separate triplet record with a different format; it must not be substituted for a Flash product record.

## Files and record fields

```{include} ../_generated/flash_record.md
```
