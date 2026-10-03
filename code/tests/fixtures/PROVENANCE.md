# Fixture provenance — Rubin/LSST alert packet samples

All "real" fixtures below are verbatim copies of the official sample data shipped in the
[`lsst/alert_packet`](https://github.com/lsst/alert_packet) repository (Rubin Observatory's
canonical alert-schema package). No modifications were made to the real packets; the one
derived fixture is documented as such. SHA256 computed with `shasum -a 256`.

Latest published schema at retrieval time: **v11.1** (per
`python/lsst/alert/packet/schema/latest.txt` on `main`, retrieved 2026-07-18).

---

## rubin_alert_sample_v11_1.json  (REAL, verbatim)

- **Schema version:** lsst.v11_1 (alert schema 11.1 — current latest)
- **Source URL (branch):** https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/sample_data/alert.json
- **Source URL (pinned commit):** https://raw.githubusercontent.com/lsst/alert_packet/9a6884c9b7d4cbd9cad15d26d61043bce04bc166/python/lsst/alert/packet/schema/11/1/sample_data/alert.json
  (commit 9a6884c "Update schema to v11.1", committed 2026-06-25; pinned copy is byte-identical to the `main` copy)
- **Retrieval date:** 2026-07-18
- **SHA256:** `9b9227785ae1e06286c7411843b4ac96ef7101b617bbacd84cadfa17d8bce7db`
- **Size:** 2,252 bytes (matches GitHub-reported blob size)
- **Modifications:** none.
- **Contents:** top-level `diaSourceId`, `diaSource`, `prvDiaSources` (2 entries), `diaObject`.
  Optional fields `observation_reason`, `target_name`, `prvDiaForcedSources`, `ssSource`,
  `mpc_orbits`, `cutoutDifference`, `cutoutScience`, `cutoutTemplate` are **absent** (all are
  nullable-with-default-null in the Avro schema, so their omission is schema-consistent in
  JSON form).

### Field-name mapping for the eligibility trio (v11.1)

The v11.1 `diaSource` record **does** use the exact names we need — no renaming required:

| Concept              | v11.1 field name (in `diaSource`)  | Avro type          |
|----------------------|-------------------------------------|--------------------|
| source id            | `diaSourceId`                       | `long`             |
| object id            | `diaObjectId`                       | `["null","long"]` (optional; **absent** in this sample's diaSource) |
| RA (deg)             | `ra`                                | `double`           |
| Dec (deg)            | `dec`                               | `double`           |
| observation epoch    | `midpointMjdTai`                    | `double` (MJD, TAI scale) |

Object id also appears as `diaObject.diaObjectId` (`long`, present in this sample = 281323062375219201).
Note: `diaSource.diaObjectId` is optional in the schema and is *not set* in this sample's
diaSource records — code should fall back to `diaObject.diaObjectId` (or treat as
solar-system candidate via `ssObjectId`) when absent.

Other useful v11.1 names: `band` (`["null","string"]`), `visit` (`long`),
`detector` (`int`), `psfFlux`/`psfFluxErr` (nJy), `timeProcessedMjdTai`.
Top-level packet has **no `alertId`** in v11.x; the packet identifier is the top-level
`diaSourceId` (the triggering DiaSource).

---

## rubin_alert_sample_v7_4.json  (REAL, verbatim)

- **Schema version:** lsst.v7_4 (alert schema 7.4 — kept as an older-generation fixture)
- **Source URL (branch):** https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/7/4/sample_data/alert.json
- **Source URL (pinned commit):** https://raw.githubusercontent.com/lsst/alert_packet/4c6323a9fb3f3aaabf0cd2940ff2497ae5c2d300/python/lsst/alert/packet/schema/7/4/sample_data/alert.json
  (commit 4c6323a "Add alert schema 7.4 with new nodata flags", committed 2025-02-18; pinned copy byte-identical to `main` copy)
- **Retrieval date:** 2026-07-18
- **SHA256:** `7683a9cb4709421bdefd475b1f9c94416758a282ff248e6cb912ee2dfc99c5bb`
- **Modifications:** none.
- **Contents:** top-level `alertId`, `l1dbId`, `diaSource`, `prvDiaSources`, `diaObject`, `ssObject`.
  diaSource uses the same trio names: `ra`, `dec`, `midpointMjdTai` (plus legacy
  `time_processed` instead of v11's `timeProcessedMjdTai`).
- **CAVEAT (upstream inconsistency):** this shipped sample contains a legacy top-level key
  `l1dbId` that does **not** exist in `lsst.v7_4.alert.avsc` (whose top-level fields are
  `alertId, diaSource, prvDiaSources, prvDiaForcedSources, prvDiaNondetectionLimits,
  diaObject, ssObject, cutoutDifference, cutoutScience, cutoutTemplate`). The sample JSON
  upstream is slightly stale relative to its own schema. Kept verbatim anyway; do not use it
  for strict schema-validation tests — use the v11.1 fixture for that.

---

## rubin_alert_sample_v11_1_nulled.json  (DERIVED — not a real upstream file)

- **Derived from:** `rubin_alert_sample_v11_1.json` (SHA256 above) on 2026-07-18.
- **SHA256:** `8386d4c167f5b0fd426e82f1557579b686255f3ad05a8f75507a62dfd0c523c5`
- **Purpose:** exercise the null-optional-field code path.
- **Exact modifications** (nothing else changed; `diaSource` and `diaObject` verbatim):
  1. `prvDiaSources`: array of 2 diaSources → `null`
  2. `prvDiaForcedSources`: absent → added explicitly as `null`
  3. `cutoutDifference`: absent → added explicitly as `null`
  4. `cutoutScience`: absent → added explicitly as `null`
  5. `cutoutTemplate`: absent → added explicitly as `null`
  (These are the current v11.1 names of the optional history/cutout fields; all are
  `["null", ...] default: null` in `lsst.v11_1.alert.avsc`. v11.1 has three cutouts —
  Difference/Science/Template — so all three are nulled.)
- **Serialization note:** re-emitted with `json.dump(indent=2)`; original key order
  preserved, appended null keys follow (`prvDiaForcedSources`, `cutoutDifference`,
  `cutoutScience`, `cutoutTemplate` after `diaObject`). Whitespace differs from the
  upstream file; values of untouched fields are bit-identical after JSON parsing.

---

## Notes for the pipeline

- Sample values are synthetic upstream test values (e.g. `ra=351.570546978`,
  `dec=0.126243049656`, `midpointMjdTai=60902.993…` ≈ 2025-08-15), generated by
  `sample_data/generate.py` in the same repo — real *format*, not real sky events.
- The corresponding Avro schemas live alongside the samples:
  `python/lsst/alert/packet/schema/11/1/lsst.v11_1.{alert,diaSource,diaObject,diaForcedSource,ssObject,ssSource,mpc_orbits}.avsc`.
- `fakeAlert.avro` (42,139 bytes) also exists in `11/1/sample_data/` if a binary Avro
  fixture is ever needed.

---

## Pinned Avro schema files — `avsc_v11_1/`  (REAL, verbatim)

The official `lsst.v11_1` Avro schema (`.avsc`) files, pinned to the same commit as the
v11.1 sample fixture. Fetched from `raw.githubusercontent.com` at commit
**9a6884c9b7d4cbd9cad15d26d61043bce04bc166** ("Update schema to v11.1", committed 2026-06-25).
**Retrieval date:** 2026-07-19. All files downloaded byte-verbatim via `curl` (no reformatting);
SHA256 via `shasum -a 256`. All six parse as valid JSON.

Set = every schema referenced by `lsst.v11_1.alert.avsc`. Its `fields` reference these five
record schemas: `diaSource`, `diaForcedSource`, `diaObject`, `ssSource`, `mpc_orbits`. (In
v11.1 the three cutouts are inline `["null","bytes"]` fields on `alert`, **not** separate
record schemas, and there is **no** `ssObject` record referenced by `alert.avsc`.)

Common pinned-commit raw-URL prefix:
`https://raw.githubusercontent.com/lsst/alert_packet/9a6884c9b7d4cbd9cad15d26d61043bce04bc166/python/lsst/alert/packet/schema/11/1/`

| File (in `avsc_v11_1/`)          | Bytes | SHA256 |
|----------------------------------|-------|--------|
| `lsst.v11_1.alert.avsc`          | 1322  | `f5b5966893abf392e0ae58e179e1ca48d49a86efe241685786c8caeb7b47777c` |
| `lsst.v11_1.diaSource.avsc`      | 20979 | `899811a2f369878d70d3698bf71f2c2c79b22c58c22f94c5c2219d51430419f6` |
| `lsst.v11_1.diaObject.avsc`      | 15214 | `0f6b21a7b124bfd883e2be3e91cf5a65e033e3ab9347e77c4a5dfd83a33ee582` |
| `lsst.v11_1.diaForcedSource.avsc`| 2551  | `c14abceaae2008636a33fc52b62d178ba524742632af98d8aa7f21073899f290` |
| `lsst.v11_1.ssSource.avsc`       | 7910  | `bb87e4d2ace9b53d7c46dd47a3ead4c0a317a0a43a80e4ee6973f5ed1839d01d` |
| `lsst.v11_1.mpc_orbits.avsc`     | 9376  | `c9a1f6b3c05c9dcb9389288d2d4963ada965ae7dee387b8954af0d2d66e5d133` |

Each file's exact pinned-commit raw URL is the prefix above + the filename column.

### Field-level nullability — eligibility trio (from `lsst.v11_1.diaSource.avsc`)

Directly parsed from the pinned schema. A field is **schema-required** when its `"type"` is a
plain scalar (e.g. `"double"`); it is **schema-nullable** when its `"type"` is a union array
containing `"null"` (e.g. `["null","long"]`).

| Field            | Avro `type` in diaSource | Required or nullable? |
|------------------|--------------------------|-----------------------|
| `ra`             | `"double"`               | **REQUIRED** (not nullable) |
| `dec`            | `"double"`               | **REQUIRED** (not nullable) |
| `midpointMjdTai` | `"double"`               | **REQUIRED** (not nullable) |
| `diaObjectId`    | `["null","long"]`        | **NULLABLE** (union-with-null, `default: null`) |
| `diaSourceId`    | `"long"`                 | REQUIRED (context) |
| `ssObjectId`     | `["null","long"]`        | NULLABLE (union-with-null, `default: null`) |

**Conclusion for the eligibility trio:** in the v11.1 schema, `ra`, `dec`, and
`midpointMjdTai` are **schema-required** (plain `double`, no null in the type, no default —
Avro will reject a packet missing/nulling them). `diaObjectId`, however, is **schema-nullable**
(`["null","long"] default: null`), so an eligibility rule that requires an object id cannot lean
on the schema to guarantee presence — it must handle the null case (fall back to
`diaObject.diaObjectId`, or treat as a solar-system candidate via `ssObjectId`, which is also
nullable). This matches the v11.1 sample, where `diaSource.diaObjectId` is absent.

For reference, `diaSource` has **102 fields total: 13 required, 89 nullable**. The 13 required
fields are: `diaSourceId, visit, detector, midpointMjdTai, ra, dec, x, y, psfNdata, trailNdata,
dipoleNdata, timeProcessedMjdTai, bboxSize`.
