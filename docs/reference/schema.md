# Product record formats

Saved JSON records are the machine-readable source for measurements, provenance and retained files. Check `schema_version` before reading a record: the on-demand product format and checkpoint format have different field names and structures.

| Format | Used for | Main interpretation fields |
|---|---|---|
| `1.0` | On-demand products | `status`, `finality`, `parameters`, `numbers`, `limitations`, `files`. |
| `r5.1` | Checkpoint products | `role`, `interval`, `plan`, `finality`, `outcome`, `coverage_status`, `qc`, `numbers`, `files`. |

A `built` status or a `FINAL` maturity label does not establish fit quality. Read the product-specific values and [quality flags](../guides/quality.md), then check the file identities before combining records. JSON `null` represents an unavailable value; do not convert it to zero.

## On-demand product records (`1.0`)

The [JSON schema](../_static/source/engine/product.schema.json) defines required fields, allowed values and types. It disallows additional top-level fields. The contents of `numbers` are product-specific; individual [product pages](../products/index.md) explain them.

The table below reproduces the formal schema. The lightweight runtime `validate_record` helper checks a subset of these constraints; it is not a replacement for validation against the full JSON schema.

<details><summary>Show the complete top-level JSON schema</summary>

| Field | Required | Definition |
|---|---|---|
| `schema_version` | True | `{"const": "1.0"}` |
| `event` | True | `{"type": "object", "required": ["name", "ra", "dec", "t0_met", "channel"]}` |
| `product` | True | `{"enum": ["SUMMARY", "IMAGE", "POSITION", "LIGHTCURVE", "SPECTRUM", "FLASH", "COINCIDENCES", "DATA"]}` |
| `revision` | True | `{"type": "integer", "minimum": 1}` |
| `created_utc` | True | `{"type": "string", "format": "date-time"}` |
| `content_sha256` | True | `{"type": "string", "pattern": "^[a-f0-9]{64}$"}` |
| `status` | True | `{"enum": ["built", "failed", "pending", "not_applicable"]}` |
| `finality` | True | `{"enum": ["PROVISIONAL", "FINAL", "WAITING_DATA"]}` |
| `parameters` | True | `{"type": "object"}` |
| `numbers` | True | `{"type": "object"}` |
| `method` | True | `{"type": "string", "minLength": 1}` |
| `files` | True | `{"type": "array", "items": {"type": "object", "required": ["role", "path", "sha256", "bytes"], "properties": {"role": {"type": "string"}, "path": {"type": "string"}, "sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$"}, "bytes": {"type": "integer", "minimum": 0}}}}` |
| `provenance` | True | `{"type": "string"}` |
| `limitations` | True | `{"type": "array", "items": {"type": "string"}}` |

</details>

## Checkpoint records (`r5.1`)

Checkpoint records are constructed by the [checkpoint record writer](../_static/source/engine/r5_products.py). The `1.0` JSON schema does not validate this format. Read the named fields according to their role:

| Field group | Purpose |
|---|---|
| `event`, `t_k`, `role`, `interval`, `plan` | Identify the event, checkpoint and bin or cumulative time window, including the chosen recipe. |
| `finality`, `evidence` | Describe data maturity and the acquisition evidence supporting it. |
| `outcome`, `coverage_status`, `qc`, `numbers` | Distinguish usable measurements, failed fits, missing exposure and unavailable results. |
| `inputs`, `science_digest`, `code`, `fingerprint` | Bind results to their data, analysis settings and execution identity. |
| `revision`, `supersedes`, `record_path`, `fit_reference` | Identify a revision, its predecessor and any reused fit. |
| `files` | List retained files with their checksums and byte counts. |

See [Provenance and revisions](../guides/provenance.md) for record selection and the complete maturity contract.

### Stored example inventory

This checked-in inventory describes a stored POSITION example. It is an observed field list, **not a formal schema**. Types are shown as Python names: `dict` is a JSON object, `list` an array and `NoneType` a JSON `null`. An observed `NoneType` does not require that field to be null in every record. In particular, later records can identify predecessors and reused fits, while an unavailable measurement can have no run directory.

The example JSON is distributed with the complete gallery export, which is absent from the public source checkout. A build without that export retains this inventory without checking it against the unavailable example.

| Field | Observed type |
|---|---|
| `schema_version` | str |
| `event` | dict |
| `logical_id` | str |
| `product` | str |
| `t_k` | int |
| `role` | str |
| `revision` | int |
| `generated_utc` | str |
| `interval` | dict |
| `plan` | dict |
| `inputs` | list |
| `evidence` | dict |
| `science_digest` | str |
| `code` | dict |
| `finality` | str |
| `outcome` | str |
| `coverage_status` | str |
| `qc` | dict |
| `numbers` | dict |
| `files` | list |
| `fingerprint` | str |
| `fit_reference` | NoneType |
| `run_dir` | str |
| `supersedes` | NoneType |
| `record_path` | str |
| `window` | dict |

Example: [bin POSITION record](../_static/gallery/data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/record.json), available with the complete gallery export.
