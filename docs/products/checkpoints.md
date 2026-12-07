# Follow-up checkpoints

Checkpoints define which time intervals receive LAT measurements and when those measurements can be updated. Each checkpoint pairs a new time bin with a cumulative window from the event's reference time, T0.

## How the schedule is computed

The schedule ends at the admitted class horizon and always includes that class's stop time. Checkpoint times are measured in seconds since T0:

| Checkpoint range | Spacing or extra boundary |
|---|---|
| 1000–10000 s | 1000 s steps. |
| 20000–100000 s | 10000 s steps. |
| 200000–800000 s | 100000 s steps. |
| 864000 s | Additional boundary at 10 days. |
| 1000000–10⁷ s | Million-second steps for longer horizons. |
| 2×10⁷ s onward | Ten-million-second steps for longer horizons. |
| Class stop | Always included; later checkpoints are omitted. |

At each checkpoint, the **bin** starts at the previous retained boundary and the **cumulative window** starts at T0. Each window's recipe depends on its own duration, so the paired fits can use different recipes. See the [recipe table](../reference/recipes.md).

### Optical timing uncertainty

For optical events, the first detection and a qualifying prior non-detection define a T0 uncertainty bracket. The prior point must use the same filter and have a limiting magnitude at least as deep as the detection magnitude. Early bins are merged at the first ladder boundary at or after the bracket's uncertainty. Missing or conflicting clocks can hold an event instead of scheduling it with an assumed reference time.

### Maps and additional products

POSITION is requested for every displayed flux bin: TS_g2 ≥ 4, QC PASS and no `fit_failed` outcome. Cumulative maps are requested at 10000, 100000, 864000, 10000000 and 100000000 s when those times lie within the class horizon, at the class stop and at the first compute trigger. These are the exact designated marks; the list includes the 10-day boundary.

The current compute trigger is TS_g2 ≥ 9 with QC PASS, or a supported [coincidence](coincidences.md). A [Spectrum](spectrum.md) is requested at the first trigger and at subsequent designated marks or the class stop. A map request alone does not request a Spectrum.

## Read the checkpoint status

| Status | Meaning |
|---|---|
| `WAITING_DATA` | Data coverage has not reached the window. This is not an upper limit. |
| `PROVISIONAL` | The window is covered, but the acquisition evidence does not yet satisfy all FINAL requirements. |
| `FINAL` | The required later acquisition evidence has been retained. This status does not certify scientific validation or identify a result as live. |

For FINAL, both the photon-data and spacecraft-data horizons must reach at least **72 h beyond the window stop**. The spacecraft-data refetch must also be at least that late, and the source snapshot must be strictly later than that boundary. A full-window refetch query must cover T0 through the window stop. Both its URL and the provisional query URL must be nonempty and different.

A cumulative result carried across an unexposed bin retains the source record from the earlier checkpoint. It is not a new fit for the later checkpoint.

```{note}
The current event-page header shows a checkpoint lower bound but can omit a later available data horizon. Use the retained acquisition evidence to establish the actual horizon and maturity.
```

## Example

The GRB 261010A archival replay reaches a FINAL checkpoint at 80000 s. FINAL describes that replay's acquisition evidence; it does not make the result live.

The [GRB 261010A notebook](../examples/grb261010a_followup.ipynb) displays the current checkpoint table and plots the first flux bin beside its TS map. The checkpoint replay and the map example come from separate runs. The notebook checks that their first-bin TS and flux agree before showing them together. Re-execution requires the complete gallery records.

```{figure} ../_static/examples/lightcurve.png
:alt: GRB 261010A checkpoint follow-up replay

GRB 261010A follow-up replay on archival data. Use the interval table to distinguish no-view gaps from waiting intervals. No live result is shown.
```

## Files and record fields

Checkpoint follow-up saves `history.json`, `lightcurve.csv`, per-window `SUMMARY/rN/record.json`, `current.json` pointers, and POSITION records with a `window` object. Fields include `t_k`, `role`, `interval`, `plan`, `evidence`, `science_digest`, `finality`, `numbers`, `files` and `supersedes`. The [schema reference](../reference/schema.md) describes the record structure.
