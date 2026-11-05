## Environment reads in the source

Generated from literal environment access and policy-name occurrences in `engine/*.py`. Expressions are quoted from the source; they are not evaluated during the build.

| Variable | Source | Expression |
|---|---|---|
| `RUBINLAT_AUTOFIX_COMMAND` | [engine/autofix.py:48](../_static/source/engine/autofix.py) | `configured = os.environ.get('RUBINLAT_AUTOFIX_COMMAND')` |
| `LASAIR_TOKEN` | [engine/connector.py:242](../_static/source/engine/connector.py) | `token = os.environ.get("LASAIR_TOKEN")` |
| `RUBINLAT_FSSC_RATE_STATE` | [engine/fssc_rate.py:17](../_static/source/engine/fssc_rate.py) | `path=Path(os.environ.get('RUBINLAT_FSSC_RATE_STATE',str(Path.home()/'.rubinlat/fssc_rate.json')))` |
| `ORCUS_TOKEN` | [engine/orcus.py:59](../_static/source/engine/orcus.py) | `token = os.environ.get('ORCUS_TOKEN')` |
| `RUBINLAT_ENV_FILE` | [engine/orcus.py:61](../_static/source/engine/orcus.py) | `path = Path(os.environ.get('RUBINLAT_ENV_FILE', config.DEFAULT_ENV_FILE))` |
| `RUBINLAT_DATA` | [engine/paths.py:20](../_static/source/engine/paths.py) | `DATA = Path(os.environ.get("RUBINLAT_DATA", REPO / "RubinLAT_data")).expanduser()` |
| `RUBINLAT_CONDA_PREFIX` | [engine/paths.py:26](../_static/source/engine/paths.py) | `CONDA_PREFIX = Path(os.environ.get("RUBINLAT_CONDA_PREFIX", sys.prefix)).expanduser()` |
| `RUBINLAT_TEST_PYTHON` | [engine/pipeline_config.py:22](../_static/source/engine/pipeline_config.py) | `TEST_PYTHON = os.environ.get('RUBINLAT_TEST_PYTHON', sys.executable)` |
| `RUBINLAT_FSSC_CONCURRENCY` | [engine/pipeline_config.py:50](../_static/source/engine/pipeline_config.py) | `return _count('RUBINLAT_FSSC_CONCURRENCY', value, FSSC_CONCURRENCY, 16)` |
| `RUBINLAT_DATA` | [engine/pipeline_config.py:54](../_static/source/engine/pipeline_config.py) | `return Path(os.environ.get('RUBINLAT_DATA', REPO / 'RubinLAT_data')).expanduser().resolve()` |
| `RUBINLAT_OFFLINE` | [engine/pipeline_stages.py:104](../_static/source/engine/pipeline_stages.py) | `live_coincidences=os.environ.get('RUBINLAT_OFFLINE','0')!='1')` |
| `RUBINLAT_CONDA_PREFIX` | [engine/product_config.py:9](../_static/source/engine/product_config.py) | `prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix))` |
| `RUBINLAT_FGL` | [engine/product_config.py:12](../_static/source/engine/product_config.py) | `if channel=='sn':required.append(Path(os.environ.get('RUBINLAT_FGL',Path(data)/'catalogs/gll_psc_v35.fit')))` |
| `RUBINLAT_CONDA_PREFIX` | [engine/product_store.py:70](../_static/source/engine/product_store.py) | `prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix))` |
| `RUBINLAT_FGL` | [engine/product_store.py:85](../_static/source/engine/product_store.py) | `catalog=Path(os.environ.get('RUBINLAT_FGL',Path(repo)/'RubinLAT_data/catalogs/gll_psc_v35.fit'))` |
| `RUBINLAT_DATA` | [engine/product_store.py:91](../_static/source/engine/product_store.py) | `RUBINLAT_DATA=str(Path(os.environ.get('RUBINLAT_DATA',Path(repo)/'RubinLAT_data')).resolve()),` |
| `RUBINLAT_RETAIN_SRCMAPS` | [engine/products.py:215](../_static/source/engine/products.py) | `if retain is None:retain=os.environ.get('RUBINLAT_RETAIN_SRCMAPS','0')!='1'` |
| `RUBINLAT_AUTOFIX_COMMAND` | [engine/r5_daemon.py:285](../_static/source/engine/r5_daemon.py) | `if not os.environ.get('RUBINLAT_AUTOFIX_COMMAND'): raise ConfigError('daemon requires RUBINLAT_AUTOFIX_COMMAND JSON argv')` |
| `RUBINLAT_AUTOFIX_COMMAND` | [engine/r5_daemon.py:286](../_static/source/engine/r5_daemon.py) | `argv=json.loads(os.environ['RUBINLAT_AUTOFIX_COMMAND'])` |
| `RUBINLAT_FGL` | [engine/r5_identity.py:32](../_static/source/engine/r5_identity.py) | `return Path(os.environ.get('RUBINLAT_FGL',data_root()/'catalogs/gll_psc_v35.fit')).expanduser()` |
| `RUBINLAT_CONDA_PREFIX` | [engine/r5_identity.py:36](../_static/source/engine/r5_identity.py) | `prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix)).expanduser()` |
| `RUBINLAT_FSSC_CONCURRENCY` | [engine/rubinlat_orcus.py:96](../_static/source/engine/rubinlat_orcus.py) | `os.environ['RUBINLAT_FSSC_CONCURRENCY']=str(config.fssc_concurrency(args.fssc_concurrency))` |
