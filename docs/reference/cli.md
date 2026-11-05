# CLI reference

Generated on every Sphinx build from the actual argparse construction statements. The extractor stops before argument parsing and command dispatch. No engine module is imported. Defaults below are parser defaults; environment-dependent resolution is described in [Configuration](configuration.md).

## rubinlat_orcus

Source: [engine/rubinlat_orcus.py](../_static/source/engine/rubinlat_orcus.py).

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

| Argument | Default | Required |
|---|---|---|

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
| `--groups` | `'13'` | False |
| `--since` | `None` | False |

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
| `--max` | `None` | False |
| `--dry-run` | `False` | False |

### rubinlat_orcus status

```text
usage: python -m engine.rubinlat_orcus status [-h]

options:
  -h, --help  show this help message and exit
```

| Argument | Default | Required |
|---|---|---|

### rubinlat_orcus fssc-probe

```text
usage: python -m engine.rubinlat_orcus fssc-probe [-h] [--timeout TIMEOUT]

options:
  -h, --help         show this help message and exit
  --timeout TIMEOUT  whole-call seconds, >0 and <=60
```

| Argument | Default | Required |
|---|---|---|
| `--timeout` | `10.0` | False |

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
| `--dry-run` | `False` | False |
| `--live` | `False` | False |
| `--sun-flag-deg` | `None` | False |
| `--sun-cut-deg` | `None` | False |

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
| `--interval` | `600` | False |
| `--once` | `False` | False |
| `--max-per-cycle` | `None` | False |
| `--max-cycle-seconds` | `1800` | False |
| `--live` | `False` | False |
| `--workers` | `None` | False |
| `--fssc-concurrency` | `None` | False |
| `--sun-flag-deg` | `None` | False |
| `--sun-cut-deg` | `None` | False |

### rubinlat_orcus incidents

```text
usage: python -m engine.rubinlat_orcus incidents [-h]

options:
  -h, --help  show this help message and exit
```

| Argument | Default | Required |
|---|---|---|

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
| `id` | `None` | True |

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
| `id` | `None` | True |

### rubinlat_orcus site

```text
usage: python -m engine.rubinlat_orcus site [-h]

options:
  -h, --help  show this help message and exit
```

| Argument | Default | Required |
|---|---|---|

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
| `item_id` | `None` | True |
| `--r5` | `False` | False |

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
| `id` | `None` | True |
| `--products` | `'auto'` | False |
| `--lc-bins` | `None` | False |
| `--emin` | `100.0` | False |
| `--emax` | `100000.0` | False |
| `--flash-cap` | `100.0` | False |
| `--live-coincidences` | `False` | False |
| `--keep-srcmaps` | `False` | False |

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
| `--name` | `None` | True |
| `--t0` | `None` | True |
| `--ra` | `None` | True |
| `--dec` | `None` | True |
| `--run-dir` | `None` | False |
| `--classification` | `''` | False |
| `--tstart` | `None` | False |
| `--tstop` | `None` | False |
| `--products` | `'auto'` | False |
| `--lc-bins` | `None` | False |
| `--emin` | `100.0` | False |
| `--emax` | `100000.0` | False |
| `--flash-cap` | `100.0` | False |
| `--live-coincidences` | `False` | False |
| `--keep-srcmaps` | `False` | False |

## rubinlat_search

Source: [engine/rubinlat_search.py](../_static/source/engine/rubinlat_search.py).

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
| `wd` | `None` | True |
| `ra` | `None` | True |
| `dec` | `None` | True |
| `t0_met` | `None` | True |
| `--name` | `'TARGET'` | False |
| `--channel` | `'grb'` | False |
| `--theta` | `None` | False |
| `--emax-gev` | `None` | False |
| `--r90-stat` | `None` | False |
| `--out` | `None` | False |

## rubinlat_run

Source: [engine/rubinlat_run.py](../_static/source/engine/rubinlat_run.py).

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
| `--alert` | `None` | False |
| `--broker` | `None` | False |
| `--name` | `None` | False |
| `--ra` | `None` | False |
| `--dec` | `None` | False |
| `--t0-mjd` | `None` | False |
| `--t0-met` | `None` | False |
| `--channel` | `None` | False |
| `--sn-days` | `None` | False |

## fetch

Source: [engine/fetch.py](../_static/source/engine/fetch.py).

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
| `name` | `None` | True |
| `ra` | `None` | True |
| `dec` | `None` | True |
| `met_start` | `None` | True |
| `met_stop` | `None` | True |
| `--radius` | `15.0` | False |
| `--dest` | `None` | False |
| `--url` | `None` | False |

## connector

Source: [engine/connector.py](../_static/source/engine/connector.py).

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
| `object_id` | `None` | True |
| `--broker` | `None` | False |

