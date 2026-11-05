# Running the pipeline

## Schedule from Orcus

`poll` is the legacy registry ingestion command. The R5 `schedule` command handles admission and checkpoint plans. `schedule --dry-run` previews stored snapshots without polling. A normal schedule can query Orcus, write state and create plans; it is not a dry run.

Select an independent prepared data root with `RUBINLAT_DATA` before any operational command. On the configured live root, schedule and daemon refuse without `--live`. D1 never uses that override.

```bash
python -m engine.rubinlat_orcus schedule --dry-run
python -m engine.rubinlat_orcus status
```

## Start a daemon

Once a writable scratch root, catalog, credentials and approved repair command are configured, the CLI accepts:

```bash
python -m engine.rubinlat_orcus daemon --workers 2 --max-per-cycle 2 --once
```

This command can download and fit data; it is not an offline tutorial command. The default worker count is 1. The `--workers` value overrides `RUBINLAT_R5_WORKERS`. FSSC query concurrency is a separate setting, default 2. This machine is memory-tight; account for the coordinator and child processes, not just worker slots. D1 runs no daemon.

The coordinator owns scheduling and claims. Workers run checkpoint jobs in separate processes. The heartbeat is `state/daemon_heartbeat.json`; parallel logs are `logs/r5_parallel.jsonl`. `status` reports legacy/R5 states and backlog estimates. An estimate is not measured throughput.

## Stop, restart and recover

The daemon handles SIGINT and SIGTERM. In parallel mode, the first signal stops new work and drains active items. A second stop signal aborts workers and requeues their items. Start the same command against the same independent root to resume. The worker lock prevents blanket recovery while workers remain alive; crashed claims return to the queue after their worker is gone.

`requeue ITEM_ID --r5` is the explicit R5 recovery interface. Inspect the item and incident before using it. Remove neither lock files nor the ledger to force recovery.

## Refusals

The pipeline refuses the live root without its explicit flag, invalid worker counts, missing/unreadable catalog input, missing repair-command configuration, unsafe storage layouts and conflicting coordinator ownership. Low disk pauses new claims. Unknown classes, missing brackets and unresolved trigger clocks can hold individual events. Inspect the reason instead of turning a hold into an upper limit.

## Autofix and ask-PI

`RUBINLAT_AUTOFIX_COMMAND` is JSON argv, not a shell string. The configured worker may repair permitted plumbing in an isolated worktree. Science files and thresholds are protected. The supervisor verifies the candidate before integration. The current policy is automatic approval for allowed repairs, with one repair agent, two attempts per signature and ten launches per day.

Configuration and science-policy questions go through the local ask-PI receipt. `incidents`, `approve ID` and `reject ID` expose incident handling in the CLI. Keyword receipts point to evidence; they do not decide a scientific ruling. The D1 build neither launches a repair agent nor changes incident state.

See the [generated CLI](../reference/cli.md) for the full option set and defaults.
