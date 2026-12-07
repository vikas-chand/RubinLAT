# Command-line reference

Use these commands from the repository root in a prepared [science environment](../installation.md#prepare-a-science-environment). Start with [Running the pipeline](../using/pipeline.md) for scheduling and recovery.

Help and defaults are extracted from the argument parsers without importing the engine or running a command. [Configuration](configuration.md) explains how environment values are resolved. Commands that acquire data or build products can write files and run Fermitools; `--help` only displays usage.

## rubinlat_orcus

Source: [rubinlat_orcus.py](../_static/source/engine/rubinlat_orcus.py).

### rubinlat_orcus

```text
usage: python -m engine.rubinlat_orcus [-h]
                                       {poll,run,status,fssc-probe,schedule,daemon,incidents,approve,reject,site,requeue,products,build}
                                       ...

Orcus CLI: python engine/rubinlat_orcus.py --help (or python -m
engine.rubinlat_orcus).

positional arguments:
  {poll,run,status,fssc-probe,schedule,daemon,incidents,approve,reject,site,requeue,products,build}
    fssc-probe          one read-only FSSC reachability GET

options:
  -h, --help            show this help message and exit
```


### rubinlat_orcus poll

```text
usage: python -m engine.rubinlat_orcus poll [-h] [--groups GROUPS]
                                            [--since SINCE]

options:
  -h, --help       show this help message and exit
  --groups GROUPS  comma-separated Orcus group ids
  --since SINCE    SkyPortal savedAfter timestamp (sources only)
```

| Argument | Default | Required |
|---|---|---|
| `--groups` | `'13'` | No |
| `--since` | `None` | No |

### rubinlat_orcus run

```text
usage: python -m engine.rubinlat_orcus run [-h] [--max MAXIMUM] [--dry-run]

options:
  -h, --help     show this help message and exit
  --max MAXIMUM
  --dry-run
```

| Argument | Default | Required |
|---|---|---|
| `--max` | `None` | No |
| `--dry-run` | `False` | No |

### rubinlat_orcus status

```text
usage: python -m engine.rubinlat_orcus status [-h]

options:
  -h, --help  show this help message and exit
```


### rubinlat_orcus fssc-probe

```text
usage: python -m engine.rubinlat_orcus fssc-probe [-h] [--timeout TIMEOUT]

options:
  -h, --help         show this help message and exit
  --timeout TIMEOUT  whole-call seconds, >0 and <=60
```

| Argument | Default | Required |
|---|---|---|
| `--timeout` | `10.0` | No |

### rubinlat_orcus schedule

```text
usage: python -m engine.rubinlat_orcus schedule [-h] [--dry-run] [--live]
                                                [--sun-flag-deg SUN_FLAG_DEG]
                                                [--sun-cut-deg SUN_CUT_DEG]

options:
  -h, --help            show this help message and exit
  --dry-run
  --live
  --sun-flag-deg SUN_FLAG_DEG
  --sun-cut-deg SUN_CUT_DEG
```

| Argument | Default | Required |
|---|---|---|
| `--dry-run` | `False` | No |
| `--live` | `False` | No |
| `--sun-flag-deg` | `None` | No |
| `--sun-cut-deg` | `None` | No |

### rubinlat_orcus daemon

```text
usage: python -m engine.rubinlat_orcus daemon [-h] [--interval INTERVAL]
                                              [--once]
                                              [--max-per-cycle MAX_PER_CYCLE]
                                              [--max-cycle-seconds MAX_CYCLE_SECONDS]
                                              [--live] [--workers WORKERS]
                                              [--fssc-concurrency FSSC_CONCURRENCY]
                                              [--sun-flag-deg SUN_FLAG_DEG]
                                              [--sun-cut-deg SUN_CUT_DEG]

options:
  -h, --help            show this help message and exit
  --interval INTERVAL
  --once
  --max-per-cycle MAX_PER_CYCLE
  --max-cycle-seconds MAX_CYCLE_SECONDS
  --live
  --workers WORKERS     parallel checkpoint worker processes (default
                        RUBINLAT_R5_WORKERS, else 1 = serial)
  --fssc-concurrency FSSC_CONCURRENCY
                        concurrent FSSC queries across workers (default
                        RUBINLAT_FSSC_CONCURRENCY, else 2)
  --sun-flag-deg SUN_FLAG_DEG
  --sun-cut-deg SUN_CUT_DEG
```

| Argument | Default | Required |
|---|---|---|
| `--interval` | `600` | No |
| `--once` | `False` | No |
| `--max-per-cycle` | `None` | No |
| `--max-cycle-seconds` | `1800` | No |
| `--live` | `False` | No |
| `--workers` | `None` | No |
| `--fssc-concurrency` | `None` | No |
| `--sun-flag-deg` | `None` | No |
| `--sun-cut-deg` | `None` | No |

### rubinlat_orcus incidents

```text
usage: python -m engine.rubinlat_orcus incidents [-h]

options:
  -h, --help  show this help message and exit
```


### rubinlat_orcus approve

```text
usage: python -m engine.rubinlat_orcus approve [-h] id

positional arguments:
  id

options:
  -h, --help  show this help message and exit
```

| Argument | Default | Required |
|---|---|---|
| `id` | `None` | Yes |

### rubinlat_orcus reject

```text
usage: python -m engine.rubinlat_orcus reject [-h] id

positional arguments:
  id

options:
  -h, --help  show this help message and exit
```

| Argument | Default | Required |
|---|---|---|
| `id` | `None` | Yes |

### rubinlat_orcus site

```text
usage: python -m engine.rubinlat_orcus site [-h]

options:
  -h, --help  show this help message and exit
```


### rubinlat_orcus requeue

```text
usage: python -m engine.rubinlat_orcus requeue [-h] [--r5] item_id

positional arguments:
  item_id

options:
  -h, --help  show this help message and exit
  --r5
```

| Argument | Default | Required |
|---|---|---|
| `item_id` | `None` | Yes |
| `--r5` | `False` | No |

### rubinlat_orcus products

```text
usage: python -m engine.rubinlat_orcus products [-h] [--products PRODUCTS]
                                                [--lc-bins LC_BINS]
                                                [--emin EMIN] [--emax EMAX]
                                                [--flash-cap FLASH_CAP]
                                                [--live-coincidences]
                                                [--keep-srcmaps]
                                                id

positional arguments:
  id

options:
  -h, --help            show this help message and exit
  --products PRODUCTS
  --lc-bins LC_BINS     fixed:SECONDS, log:N, n:N or N
  --emin EMIN           MeV
  --emax EMAX           MeV
  --flash-cap FLASH_CAP
  --live-coincidences   Enable GET-only Orcus membership queries
  --keep-srcmaps
```

| Argument | Default | Required |
|---|---|---|
| `id` | `None` | Yes |
| `--products` | `'auto'` | No |
| `--lc-bins` | `None` | No |
| `--emin` | `100.0` | No |
| `--emax` | `100000.0` | No |
| `--flash-cap` | `100.0` | No |
| `--live-coincidences` | `False` | No |
| `--keep-srcmaps` | `False` | No |

### rubinlat_orcus build

```text
usage: python -m engine.rubinlat_orcus build [-h] --name NAME --t0 T0 --ra RA
                                             --dec DEC [--run-dir RUN_DIR]
                                             [--classification CLASSIFICATION]
                                             [--tstart TSTART] [--tstop TSTOP]
                                             [--products PRODUCTS]
                                             [--lc-bins LC_BINS] [--emin EMIN]
                                             [--emax EMAX]
                                             [--flash-cap FLASH_CAP]
                                             [--live-coincidences]
                                             [--keep-srcmaps]

options:
  -h, --help            show this help message and exit
  --name NAME
  --t0 T0
  --ra RA
  --dec DEC
  --run-dir RUN_DIR     Cached prepared run (no download)
  --classification CLASSIFICATION
                        Explicit class for LC defaults, e.g. SLSN-I, SN IIb,
                        nova
  --tstart TSTART       Seconds relative to t0
  --tstop TSTOP         Seconds relative to t0
  --products PRODUCTS
  --lc-bins LC_BINS     fixed:SECONDS, log:N, n:N or N
  --emin EMIN           MeV
  --emax EMAX           MeV
  --flash-cap FLASH_CAP
  --live-coincidences   Enable GET-only Orcus membership queries
  --keep-srcmaps
```

| Argument | Default | Required |
|---|---|---|
| `--name` | `None` | Yes |
| `--t0` | `None` | Yes |
| `--ra` | `None` | Yes |
| `--dec` | `None` | Yes |
| `--run-dir` | `None` | No |
| `--classification` | `''` | No |
| `--tstart` | `None` | No |
| `--tstop` | `None` | No |
| `--products` | `'auto'` | No |
| `--lc-bins` | `None` | No |
| `--emin` | `100.0` | No |
| `--emax` | `100000.0` | No |
| `--flash-cap` | `100.0` | No |
| `--live-coincidences` | `False` | No |
| `--keep-srcmaps` | `False` | No |

## rubinlat_search

Source: [rubinlat_search.py](../_static/source/engine/rubinlat_search.py).

### rubinlat_search

```text
usage: python -m engine.rubinlat_search [-h] [--name NAME]
                                        [--channel {grb,sn}] [--theta THETA]
                                        [--emax-gev EMAX_GEV]
                                        [--r90-stat R90_STAT] [--out OUT]
                                        wd ra dec t0_met

Seeded Fermi-LAT search at a position.

positional arguments:
  wd                   working dir with prepared fermitools products
  ra
  dec
  t0_met

options:
  -h, --help           show this help message and exit
  --name NAME
  --channel {grb,sn}
  --theta THETA
  --emax-gev EMAX_GEV
  --r90-stat R90_STAT
  --out OUT
```

| Argument | Default | Required |
|---|---|---|
| `wd` | `None` | Yes |
| `ra` | `None` | Yes |
| `dec` | `None` | Yes |
| `t0_met` | `None` | Yes |
| `--name` | `'TARGET'` | No |
| `--channel` | `'grb'` | No |
| `--theta` | `None` | No |
| `--emax-gev` | `None` | No |
| `--r90-stat` | `None` | No |
| `--out` | `None` | No |

## rubinlat_run

Source: [rubinlat_run.py](../_static/source/engine/rubinlat_run.py).

### rubinlat_run

```text
usage: python -m engine.rubinlat_run [-h] [--alert ALERT]
                                     [--broker {fink,fink-lsst,fink-ztf,alerce,lasair}]
                                     [--name NAME] [--ra RA] [--dec DEC]
                                     [--t0-mjd T0_MJD] [--t0-met T0_MET]
                                     [--channel {grb,sn}] [--sn-days SN_DAYS]

Broker alert -> LAT search -> report.

options:
  -h, --help            show this help message and exit
  --alert ALERT         broker object ID (diaObjectId, TNS, or ZTF)
  --broker {fink,fink-lsst,fink-ztf,alerce,lasair}
  --name NAME           target name (with --ra/--dec)
  --ra RA
  --dec DEC
  --t0-mjd T0_MJD
  --t0-met T0_MET
  --channel {grb,sn}
  --sn-days SN_DAYS     SN monitoring window length in days (default: profile
                        monitor_days)
```

| Argument | Default | Required |
|---|---|---|
| `--alert` | `None` | No |
| `--broker` | `None` | No |
| `--name` | `None` | No |
| `--ra` | `None` | No |
| `--dec` | `None` | No |
| `--t0-mjd` | `None` | No |
| `--t0-met` | `None` | No |
| `--channel` | `None` | No |
| `--sn-days` | `None` | No |

## fetch

Source: [fetch.py](../_static/source/engine/fetch.py).

### fetch

```text
usage: python -m engine.fetch [-h] [--radius RADIUS] [--dest DEST] [--url URL]
                              name ra dec met_start met_stop

Fetch LAT FT1/FT2 for a position+window.

positional arguments:
  name
  ra
  dec
  met_start
  met_stop

options:
  -h, --help       show this help message and exit
  --radius RADIUS
  --dest DEST
  --url URL        poll an already-submitted query URL
```

| Argument | Default | Required |
|---|---|---|
| `name` | `None` | Yes |
| `ra` | `None` | Yes |
| `dec` | `None` | Yes |
| `met_start` | `None` | Yes |
| `met_stop` | `None` | Yes |
| `--radius` | `15.0` | No |
| `--dest` | `None` | No |
| `--url` | `None` | No |

## connector

Source: [connector.py](../_static/source/engine/connector.py).

### connector

```text
usage: python -m engine.connector [-h]
                                  [--broker {alerce,fink,fink-lsst,fink-ztf,lasair}]
                                  object_id

Resolve a broker object ID.

positional arguments:
  object_id

options:
  -h, --help            show this help message and exit
  --broker {alerce,fink,fink-lsst,fink-ztf,lasair}
```

| Argument | Default | Required |
|---|---|---|
| `object_id` | `None` | Yes |
| `--broker` | `None` | No |

