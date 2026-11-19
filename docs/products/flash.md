# Flash (photon triplets)

## What it answers

Do three selected photons arrive close together near the supplied position?

## How it is computed

The Flash product applies to the GRB channel. It selects photons within 1° and 100–100000 MeV, sorts arrival times and takes the minimum `t[i+2] − t[i]`. A hit requires that interval to be no larger than the configured cap, 100 s by default.

This is an observed GTI photon separation. The record sets `calibrated=False`; it claims neither null significance nor a dead-time correction. Phase-2 SN packages return `not_applicable`. P3 controls POSITION timing, not a new Flash schedule.

## How to read it

A status-only panel is a real product output. Here AT 2026nlu says `not_applicable` because its package uses the SN channel. Neither the C5 replay nor the P3 real check contains a built Flash product in the selected gallery. A successful GRB Flash figure is therefore unavailable in this gallery; none is fabricated.

The older GRB 090902B regression has a separate legacy triplet record. It is not a phase-2 Flash record and should not be substituted for one.

For Sun, Moon, neighbour, at-bound, no-view, maturity and revision labels, use the [quality guide](../guides/quality.md) and [revision guide](../guides/provenance.md). A missing flag in an older record is not evidence that the check passed.

## Files and record fields

```{include} ../_generated/flash_record.md
```

## Stored example

```{figure} ../_static/examples/flash.png
:alt: AT 2026nlu Flash r3

AT 2026nlu Flash r3. The test package records non-applicability, not a null GRB triplet search. Source: `RubinLAT_data/test_tmp_phase3/p4b/site/data/live/products/AT2026nlu/FLASH/revisions/r3/flash.png`. Frozen P4b export; no live result.
```
