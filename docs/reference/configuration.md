# Configuration and environment

Set the data root and analysis environment before launching the pipeline. Science settings belong to the [recipes](recipes.md); worker counts, query limits and disk admission control how those analyses are run. Parser defaults in the [CLI reference](cli.md) can differ from effective defaults resolved from the environment.

## Data, software and credentials

Use absolute paths when configuring a new installation. See [Installation](../installation.md) for the required Fermitools environment, diffuse models and catalog.

| Variable | Meaning and default |
|---|---|
| `RUBINLAT_DATA` | Data root. Defaults to `RubinLAT_data/` under the repository. |
| `RUBINLAT_CONDA_PREFIX` | Fermitools environment prefix. Defaults to the running Python interpreter's `sys.prefix`. |
| `RUBINLAT_FGL` | Catalog file. The checkpoint analysis defaults to `catalogs/gll_psc_v35.fit` under the data root. Set this explicitly when relocating data; see the provenance caveat below. |
| `ORCUS_TOKEN` | Orcus access token. Takes precedence over a token read from a file. |
| `RUBINLAT_ENV_FILE` | File containing `ORCUS_TOKEN` if it is not set directly. The built-in fallback is installation-specific; set an explicit file path on a new machine. |

The credential loader reads only `ORCUS_TOKEN` from the configured file. Do not include its value in logs, notebooks or reports. See the [credential loader](../_static/source/engine/orcus.py).

**Catalog provenance caveat:** the checkpoint analysis resolves its default catalog from the selected data root. The on-demand product provenance writer instead defaults to the repository's data directory. Set an absolute `RUBINLAT_FGL` value so that a relocated installation uses and records the same catalog. The two implementations are the [checkpoint environment identity](../_static/source/engine/r5_identity.py) and [on-demand provenance writer](../_static/source/engine/product_store.py).

## Workers, downloads and disk space

| Variable | Default and behavior |
|---|---|
| `RUBINLAT_R5_WORKERS` | **1** checkpoint worker. `--workers` takes precedence. Valid values are integers from **1 to 256**. |
| `RUBINLAT_FSSC_CONCURRENCY` | **2** concurrent FSSC queries per data root, shared across workers and processes. `--fssc-concurrency` takes precedence. Valid values are integers from **1 to 16**. |
| `RUBINLAT_FSSC_RATE_STATE` | Optional location for shared query-quota state. Use a separate location for isolated tests. |
| `RUBINLAT_R5_MIN_FREE_GB` | Disk admission threshold, default **50 GiB**. Despite the variable name, the code uses units of 1024³ bytes. Values must be finite and nonnegative. |
| `RUBINLAT_R5_RETAIN_ACQUISITIONS` | Set to `1` to skip automatic acquisition-file cleanup. This does not disable analysis-run cleanup. |
| `RUBINLAT_RETAIN_SRCMAPS` | Set to `1` to retain source maps during on-demand product cleanup. `--keep-srcmaps` provides the corresponding command-line choice. |

Worker count and FSSC query concurrency are independent limits. Increasing workers does not increase the query allowance. Choose a disk floor that leaves space for active analyses; values used by isolated tests are not production sizing guidance. See [Running the pipeline](../using/pipeline.md) for lifecycle and cleanup behavior, [operational defaults](../_static/source/engine/pipeline_config.py) for concurrency, and [disk/retention rules](../_static/source/engine/r5_safety.py) for cleanup.

## Scheduling policy overrides

`RUBINLAT_R5_POLICIES` accepts a JSON object with the following keys. Unknown keys and invalid values are rejected.

| Key | Default | Accepted values |
|---|---|---|
| `unmapped stream` | `hold` | `hold`, `10 d floor`, `365 d generic ladder` |
| `unmapped class` | `hold` | `hold`, `10 d floor`, `365 d generic ladder` |
| `no_bracket` | `hold` | `hold`, `10 d floor`, `365 d generic ladder` |
| `sun_flag_deg` | 25 | Finite angle from 0° to 180°. |
| `sun_cut_deg` | 25 | Finite angle from 0° to 180°. |
| `moon_flag_deg` | 15 | Finite angle from 0° to 180°. |

Effective policies combine built-in defaults, saved settings, environment overrides and explicit command options, in that order. Environment overrides apply to the current cycle; explicit command policy settings are saved. The fallback horizon options do not resolve conflicting classifications, missing/conflicting trigger times or the class-specific holds listed in [Class horizons](recipes.md#class-horizons).

Read [Checkpoints](../products/checkpoints.md) before changing the schedule. The [policy validator](../_static/source/engine/r5_policy.py) defines accepted values; the [configuration resolver](../_static/source/engine/r5_daemon.py) defines precedence.

## Repair worker and network scope

| Variable | Meaning |
|---|---|
| `RUBINLAT_AUTOFIX_COMMAND` | JSON argument vector for the configured repair worker. The daemon requires a nonempty list of nonempty strings. |
| `RUBINLAT_TEST_PYTHON` | Python interpreter used for repair verification. Defaults to the interpreter running the incident. |
| `RUBINLAT_OFFLINE` | Controls live coincidence lookup in the poll/run workflow. It is **not a global no-network switch**. |

The supplied configuration sets **`AUTO_APPROVE=True`**. Eligible repairs can therefore be tested and merged automatically; not every patch waits for manual approval. Protected science code, verification failures and other hold conditions still restrict that process. Setting the repair controller's `auto_approve=False` requires local approval after successful checks; this is a Python configuration option, not an environment variable. See [Running the pipeline](../using/pipeline.md) and the [repair controller](../_static/source/engine/autofix.py).

## Environment access reference

The source-derived inventory below shows each literal environment access. It preserves exact variable names and expressions for developers diagnosing configuration.

```{include} ../_generated/environment.md
```
