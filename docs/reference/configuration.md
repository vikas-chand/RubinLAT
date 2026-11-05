# Configuration and environment

`engine/profiles.py` defines legacy science profiles. `engine/r5_policy.py` selects the follow-up recipes and class horizons. `engine/pipeline_config.py` holds operational limits. `engine/r5_identity.py` records the science inputs. CLI defaults and effective environment defaults are different layers.

| Setting | Use |
|---|---|
| `RUBINLAT_DATA` | Explicit data root; fallback is repository `RubinLAT_data/`. |
| `RUBINLAT_CONDA_PREFIX` | Fermitools environment prefix; fallback is `sys.prefix`. |
| `RUBINLAT_FGL` | Catalog path; fallback is `catalogs/gll_psc_v35.fit` under the data root. |
| `ORCUS_TOKEN`, `RUBINLAT_ENV_FILE` | Token or file containing it. Never include the token in a report. |
| `RUBINLAT_R5_WORKERS` | Worker count, default 1; `--workers` takes precedence. |
| `RUBINLAT_FSSC_CONCURRENCY` | Concurrent FSSC queries, default 2; separate from worker count. |
| `RUBINLAT_AUTOFIX_COMMAND` | JSON argv for the configured repair worker. Required by the daemon. |
| `RUBINLAT_TEST_PYTHON` | Interpreter for repair verification; default is the incident interpreter. |
| `RUBINLAT_R5_MIN_FREE_GB` | Disk admission threshold, default 50 GiB (the code multiplies by 1024³). |
| `RUBINLAT_R5_POLICIES` | Validated JSON policy overrides. |
| `RUBINLAT_FSSC_RATE_STATE` | Shared query-quota state; redirect it for isolated tests. |
| `RUBINLAT_OFFLINE` | Phase-1 stage switch for live coincidence lookup. It is not a global no-network guarantee. |

Read [running the pipeline](../using/pipeline.md) before changing policies. Do not lower the live disk threshold to imitate an audit's synthetic disk adjustment.

```{include} ../_generated/environment.md
```
