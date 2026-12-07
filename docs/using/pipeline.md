# Running the pipeline

The checkpoint workflow polls Orcus, stores snapshots, creates plans and processes them into revisioned products. Use `schedule` to update the plan and `daemon` to poll and run it continuously. The older `poll` command populates the original registry; it is not the checkpoint scheduler.

## Before you start

Complete the [science installation](../installation.md#prepare-a-science-environment) and select an explicit, writable `RUBINLAT_DATA` directory. Normal scheduling needs Orcus credentials. Analysis also needs Fermitools, its diffuse files and the selected catalog. A daemon requires `RUBINLAT_AUTOFIX_COMMAND`, a JSON argument list for an installed repair worker; see [Repair and incident decisions](#repair-and-incident-decisions) before enabling it.

The commands below run from the repository root with the science environment active. Set `RUBINLAT_DATA` once in that shell, for example:

```bash
export RUBINLAT_DATA="$PWD/../RubinLAT_data_work"
```

The scheduler refuses the checkout's default `RubinLAT_data/` root unless you supply `--live`. This also applies to `schedule --dry-run`; a different root avoids that guard. `--live` authorizes use of the protected root and enables early catalog verification. It is not a switch between network and offline operation.

## Preview a plan

Use an existing prepared ledger copy for a meaningful preview:

```bash
python -m engine.rubinlat_orcus schedule --dry-run
python -m engine.rubinlat_orcus status
```

The preview reads stored snapshots without polling Orcus, changing the ledger or running science. It reports classes, holds, proposed checkpoint counts and estimated lane-hours. Missing snapshots, unresolved trigger clocks and missing timing evidence remain pending. Hold-scenario costs are conditional estimates, not invented trigger times or optical brackets. An empty data root contains nothing useful to preview.

## Poll and schedule

Once the operational data root and credentials are ready:

```bash
python -m engine.rubinlat_orcus schedule
```

This command performs Orcus GET requests, writes fresh snapshots and reconciles checkpoint plans in the ledger. It does not process the planned fits. Credential loading precedes schema initialization. In `--live` mode, catalog verification also precedes polling and schema changes. Unknown classes or unresolved brackets and clocks can hold an event; a held event is not an upper limit.

## Run one daemon cycle

After configuring the repair worker, a bounded example is:

```bash
python -m engine.rubinlat_orcus daemon --workers 2 --max-per-cycle 2 --once
```

This polls Orcus and can download LAT data, run fits, write products and perform cleanup. `--once` stops after one cycle and drains work already in flight. `--max-per-cycle 2` limits checkpoint claims in that cycle; it does not promise two completed results or impose a two-fit limit, because each checkpoint can include bin and cumulative work. Remove `--once` for repeated cycles.

| Control | Default | Meaning |
|---|---|---|
| `--workers` | `RUBINLAT_R5_WORKERS`, otherwise **1** | One worker uses the serial loop; higher values spawn checkpoint workers. Valid range: **1–256**. |
| `--fssc-concurrency` | `RUBINLAT_FSSC_CONCURRENCY`, otherwise **2** | Separate limit on concurrent FSSC queries, shared within the data root. Valid range: **1–16**. |
| `--interval` | **600 s** | Cycle interval. Must be finite and positive. |
| `--max-cycle-seconds` | **1800 s** | Each polling or claim phase has a budget of `min(interval, max_cycle_seconds)`. This is not a hard timeout for a running fit. Must be finite and positive. |
| `--max-per-cycle` | No count limit | Maximum claims per cycle; a supplied value must be nonnegative. |
| `RUBINLAT_R5_MIN_FREE_GB` | **50 GiB** | Free-space floor for new claims; the code multiplies the configured value by 1024³. |

Explicit worker and FSSC-concurrency flags take precedence over their environment variables. More checkpoint workers do not raise the FSSC-query limit. The development Mac was memory constrained; choose concurrency for the actual host rather than treating this two-worker example as a measured capacity recommendation.

## Monitor progress

The coordinator owns scheduling and claims. In parallel mode, child processes run checkpoint workers. Inspect these files beneath the selected data root:

| Output | What it tells you |
|---|---|
| `state/daemon_heartbeat.json` | Cycle progress, queue state, errors, disk admission and restart status. |
| `logs/r5_parallel.jsonl` | Parallel-worker lifecycle and coordination events. |
| `logs/daemon_refusals.jsonl` | Daemon configuration or ownership refusals. |
| `logs/r5_cleanup.jsonl` | Cleanup activity and disk-related events. |

`python -m engine.rubinlat_orcus status` reports original-registry counts, checkpoint counts, event states and a backlog lane-hour estimate. For data containing only the original registry, the CLI retains its earlier status format. Backlog costs are estimates, not measured throughput.

## Stop, restart and recover

Use SIGINT or SIGTERM to request a stop. In parallel mode, the first signal stops new claims and lets in-flight work drain. A second signal kills workers and requeues their claims. Restart the same command against the same data root to resume.

Live workers hold a shared worker lock, preventing a second coordinator from performing blanket recovery while those workers exist. Crashed claims are recovered only after the relevant worker is gone. Do not remove lock files or edit ledger rows as a recovery shortcut.

After inspecting and resolving an item's incident or configuration problem, requeue it with:

```bash
python -m engine.rubinlat_orcus requeue ITEM_ID --r5
```

Replace `ITEM_ID` with the integer checkpoint item ID. Only `held_config`, `held`, `failed_infra` and `waiting_data` items can be requeued by this command.

## Understand refusals and holds

Startup can refuse a protected root without `--live`, invalid worker or FSSC limits, a missing or malformed repair command, invalid intervals or policies, unsafe data layouts, or conflicting coordinator ownership. Live-mode startup also refuses an unreadable catalog. Missing science assets can fail later preflight or analysis on a separate root; choosing that root does not establish that its configuration is valid.

Low disk space pauses new claims. Class, clock and bracket decisions can leave individual events on hold. Inspect the reported reason before retrying; neither a refusal nor a hold is a science measurement.

## Repair and incident decisions

`RUBINLAT_AUTOFIX_COMMAND` is a JSON argument list, not a shell command. The supervisor supports `{worktree}`, `{brief}`, `{bundle}`, `{id}` and `{base_sha}` substitutions for the configured worker. `{brief}` expands to the brief's text, not a filename. Select the actual worker executable and arguments for your deployment; a placeholder command does not provide a repair service.

The worker proposes permitted plumbing edits in an isolated worktree. Science thresholds, protected checkpoint integration and existing tests are protected. The supervisor checks paths and verifies the candidate before integration. The current `AUTO_APPROVE = True` configuration permits automatic integration of allowed repairs after verification; it does not require a fresh approval for every repair. Limits are **one active agent**, **two attempts per signature** and **ten launches per UTC day**.

Configuration and science questions can produce local decision receipts. Inspect `incidents`, then use `approve ID` or `reject ID` for a held incident when appropriate. Approval does not bypass verification or create a science ruling. Scientific changes require the relevant scientific decision and evidence.

See the [CLI reference](../reference/cli.md) for parser defaults and the [configuration reference](../reference/configuration.md) for environment settings.
