## Environment reads in the source

Generated from literal environment access and policy-name occurrences in `engine/*.py`. Expressions are quoted from the source; they are not evaluated during the build.

| Variable | Source | Expression |
|---|---|---|
| `RUBINLAT_AUTOFIX_COMMAND` | [autofix.py:48](../_static/source/engine/autofix.py) | `configured = os.environ.get('RUBINLAT_AUTOFIX_COMMAND')` |
| `LASAIR_TOKEN` | [connector.py:242](../_static/source/engine/connector.py) | `token = os.environ.get("LASAIR_TOKEN")` |
| `RUBINLAT_FSSC_RATE_STATE` | [fssc_rate.py:17](../_static/source/engine/fssc_rate.py) | `path=Path(os.environ.get('RUBINLAT_FSSC_RATE_STATE',str(Path.home()/'.rubinlat/fssc_rate.json')))` |
| `ORCUS_TOKEN` | [orcus.py:59](../_static/source/engine/orcus.py) | `token = os.environ.get('ORCUS_TOKEN')` |
| `RUBINLAT_ENV_FILE` | [orcus.py:61](../_static/source/engine/orcus.py) | `path = Path(os.environ.get('RUBINLAT_ENV_FILE', config.DEFAULT_ENV_FILE))` |
| `RUBINLAT_DATA` | [paths.py:20](../_static/source/engine/paths.py) | `DATA = Path(os.environ.get("RUBINLAT_DATA", REPO / "RubinLAT_data")).expanduser()` |
| `RUBINLAT_CONDA_PREFIX` | [paths.py:26](../_static/source/engine/paths.py) | `CONDA_PREFIX = Path(os.environ.get("RUBINLAT_CONDA_PREFIX", sys.prefix)).expanduser()` |
| `RUBINLAT_TEST_PYTHON` | [pipeline_config.py:22](../_static/source/engine/pipeline_config.py) | `TEST_PYTHON = os.environ.get('RUBINLAT_TEST_PYTHON', sys.executable)` |
| `RUBINLAT_R5_WORKERS` | [pipeline_config.py:45](../_static/source/engine/pipeline_config.py) | `return _count('RUBINLAT_R5_WORKERS', value, R5_WORKERS, 256)` |
| `RUBINLAT_FSSC_CONCURRENCY` | [pipeline_config.py:50](../_static/source/engine/pipeline_config.py) | `return _count('RUBINLAT_FSSC_CONCURRENCY', value, FSSC_CONCURRENCY, 16)` |
| `RUBINLAT_DATA` | [pipeline_config.py:54](../_static/source/engine/pipeline_config.py) | `return Path(os.environ.get('RUBINLAT_DATA', REPO / 'RubinLAT_data')).expanduser().resolve()` |
| `RUBINLAT_OFFLINE` | [pipeline_stages.py:104](../_static/source/engine/pipeline_stages.py) | `live_coincidences=os.environ.get('RUBINLAT_OFFLINE','0')!='1')` |
| `RUBINLAT_CONDA_PREFIX` | [product_config.py:9](../_static/source/engine/product_config.py) | `prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix))` |
| `RUBINLAT_FGL` | [product_config.py:12](../_static/source/engine/product_config.py) | `if channel=='sn':required.append(Path(os.environ.get('RUBINLAT_FGL',Path(data)/'catalogs/gll_psc_v35.fit')))` |
| `RUBINLAT_CONDA_PREFIX` | [product_store.py:70](../_static/source/engine/product_store.py) | `prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix))` |
| `RUBINLAT_FGL` | [product_store.py:85](../_static/source/engine/product_store.py) | `catalog=Path(os.environ.get('RUBINLAT_FGL',Path(repo)/'RubinLAT_data/catalogs/gll_psc_v35.fit'))` |
| `RUBINLAT_DATA` | [product_store.py:91](../_static/source/engine/product_store.py) | `RUBINLAT_DATA=str(Path(os.environ.get('RUBINLAT_DATA',Path(repo)/'RubinLAT_data')).resolve()),` |
| `RUBINLAT_RETAIN_SRCMAPS` | [products.py:215](../_static/source/engine/products.py) | `if retain is None:retain=os.environ.get('RUBINLAT_RETAIN_SRCMAPS','0')!='1'` |
| `RUBINLAT_R5_POLICIES` | [r5_daemon.py:120](../_static/source/engine/r5_daemon.py) | `env=validate(json.loads(os.environ['RUBINLAT_R5_POLICIES'])) if 'RUBINLAT_R5_POLICIES' in os.environ else {}` |
| `RUBINLAT_AUTOFIX_COMMAND` | [r5_daemon.py:285](../_static/source/engine/r5_daemon.py) | `if not os.environ.get('RUBINLAT_AUTOFIX_COMMAND'): raise ConfigError('daemon requires RUBINLAT_AUTOFIX_COMMAND JSON argv')` |
| `RUBINLAT_AUTOFIX_COMMAND` | [r5_daemon.py:286](../_static/source/engine/r5_daemon.py) | `argv=json.loads(os.environ['RUBINLAT_AUTOFIX_COMMAND'])` |
| `RUBINLAT_FGL` | [r5_identity.py:32](../_static/source/engine/r5_identity.py) | `return Path(os.environ.get('RUBINLAT_FGL',data_root()/'catalogs/gll_psc_v35.fit')).expanduser()` |
| `RUBINLAT_CONDA_PREFIX` | [r5_identity.py:36](../_static/source/engine/r5_identity.py) | `prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix)).expanduser()` |
| `RUBINLAT_R5_RETAIN_ACQUISITIONS` | [r5_safety.py:40](../_static/source/engine/r5_safety.py) | `if action is retain_acquisitions and os.environ.get('RUBINLAT_R5_RETAIN_ACQUISITIONS')=='1': continue` |
| `RUBINLAT_R5_MIN_FREE_GB` | [r5_safety.py:49](../_static/source/engine/r5_safety.py) | `try: minimum = float(os.environ.get('RUBINLAT_R5_MIN_FREE_GB', '50'))` |
| `RUBINLAT_R5_KEEP_RUN_INTERMEDIATES` | [r5_safety.py:258](../_static/source/engine/r5_safety.py) | `if os.environ.get('RUBINLAT_R5_KEEP_RUN_INTERMEDIATES')=='1': return []` |
| `RUBINLAT_FSSC_CONCURRENCY` | [rubinlat_orcus.py:96](../_static/source/engine/rubinlat_orcus.py) | `os.environ['RUBINLAT_FSSC_CONCURRENCY']=str(config.fssc_concurrency(args.fssc_concurrency))` |
