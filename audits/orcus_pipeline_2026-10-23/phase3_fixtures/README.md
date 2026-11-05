# Phase-3 Orcus fixtures (captured by Claude, 2026-10-25, GET only, token never written)

| file | what it is |
|---|---|
| `gcn_event_2026-10-24T16-23-01.json` | The full `/api/gcn_event/2026-10-24T16:23:01` response, GRB 261024A (GBM trigger bn261024683), 4.2 MB. The localizations hold the HEALPix sky maps, 3.2 MB. That call took about 10 min wall time on 2026-10-25. |
| `gcn_event_GRB261024A_slim.json` | The same event with each localization reduced to id/name/dateobs/notice_id. lightcurve, comments, users and history were removed (marked in place). The `gcn_notices[].content` VOEvent text is kept. Use this one in tests. |
| `gcn_event_list_row_2026-10-24T16-23-01.json` | The same event as a row of the paged list `/api/gcn_event?numPerPage=100` (0.7 s per page). The list rows carry `gcn_notices[].ivorn` but **no `content`**. |
| `gcn_eligible_list_rows_examples.json` | One list row per distinct stream set among the events `gcn_target` accepts today: WXT, AMON, CHIME, SWIFT, Fermi, fsc. |
| `gcn_eligible_dateobs.json` | The dateobs of all 158 events `gcn_target` accepts today, out of 285. |

## Where the precise trigger time lives (GRB 261024A)
- **The Orcus `dateobs` is rounded:** `2026-10-24T16:23:01` on the event and on every notice.
- **VOEvent content** (single-event endpoint only), in all 6 FERMI_GBM notices:
  - `<ISOTime>2026-10-24T16:23:00.79</ISOTime>`;
  - Param `TrigID` = `814551785`, the integer MET, truncated;
  - `Burst_TJD` 21337 and `Burst_SOD` 58980.79.
- **The IVORN in list rows** carries the same values:
  `ivo://nasa.gsfc.gcn/Fermi#GBM_Gnd_Pos_2026-10-24T16:23:00.79_814551785_3-194`.
- **The truth (GBM, GCN 46019):** trigger MET 814551785.78892 = 16:23:00.789 UTC. The ISOTime is good to 0.01 s.
- **The format depends on the stream:**
  - AMON IVORNs embed a time with 0.01 s precision (`…Event2026-10-20T03:58:53.39_…`).
  - Swift IVORNs embed none (`SWIFT#XRT_Pos_1519536-042`).
  - The WXT and CHIME ivorns are bare `WXT-<dateobs>` and `CHIME-<dateobs>` strings with JSON content
    (notice_format `json`).
  - 168 of the 462 notices are JSON. Inspect the content of the examples before you assume a key name.

## Streams among today's 158 eligible events (≤ 1° circles)

Counted from the ledger rows, which were all queued by the phase-1 poll:

| stream | count |
|---|---|
| CHIME FRBs | 105 |
| EP-WXT | 27 |
| Swift | 9 |
| SVOM | 9 |
| Fermi GBM | 2 |
| IceCube via AMON | 2 |
| unlabelled | 3 |

All of them sit in the `grb` channel today.

## Three more full events (single-event endpoint, 2–14 s each; contour/probdensity/uniq removed)
- **`gcn_event_WXT_2026-10-25T07-19-57.json`:** `einstein_probe.wxt.alert`, JSON.
  - `"trigger_time": "2026-10-25T07:19:57.400Z"`, given to 1 ms.
- **`gcn_event_CHIME_2026-10-19T07-27-17.json`:** `chime.frb`, JSON.
  - `"trigger_time": "2026-10-19T07:27:17.398034"`.
  - It also carries `trigger_time_inf_freq`, the arrival time corrected for dispersion.
  - Which of the two is T0, and whether FRBs are followed at all, is a PI decision.
- **`gcn_event_SWIFT_2026-10-17T16-05-05.json`:** VOEvent.
  - SWIFT_BAT_GRB_POS_ACK has `ISOTime 2026-10-17T16:05:05.47`. **This is the trigger.**
  - The two SWIFT_XRT_POSITION notices have `ISOTime 16:06:26.43` and `16:08:12.00`. **Those are XRT observation
    times, not T0.** A rule of "take the ISOTime of a notice" would give a T0 that is 81–187 s late.
