# Product record schema

## Legacy product records (1.0)

Generated from [the JSON schema](../_static/source/engine/product.schema.json). The schema disallows additional top-level fields. Nested `numbers` is product-specific.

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

## R5 records (r5.1)

R5 has a separate record shape, constructed by [engine/r5_products.py](../_static/source/engine/r5_products.py). The legacy JSON schema does not validate it. This table is an inventory of an actual P3 POSITION record, not an invented schema.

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

Source: [P3 bin POSITION record](../_static/gallery/data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/record.json).
