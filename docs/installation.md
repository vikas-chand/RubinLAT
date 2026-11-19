# Installation

## Science environment

The pinned conda lock is `env/threeML.conda-explicit.lock`. It pins Python **3.9.20** and targets **osx-64**. `env/pip-requirements.txt` records the pip layer. The lock is not a portable Linux environment, and this documentation does not claim a working Linux Fermitools install.

Activate the existing `threeML` conda environment before science work:

```bash
conda activate threeML
```

The product preflight requires `bin/gtselect`, `share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits`, and `share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt` below the selected environment. SN products also require a readable catalog. `RUBINLAT_CONDA_PREFIX` overrides the default interpreter prefix. `RUBINLAT_FGL` selects the catalog; the default is `catalogs/gll_psc_v35.fit` beneath the data root.

No packages were installed for D1. For a future environment rebuild, use the repository lock and pip list with the appropriate platform; retain the resulting environment evidence with each run.

## Data and credentials

`RUBINLAT_DATA` selects the data root. Its fallback is the repository's `RubinLAT_data/`, which is the active live root on this worktree. Select a separate prepared scratch root before trying pipeline commands. The quick start sets one explicitly.

Orcus reads `ORCUS_TOKEN`, or an `ORCUS_TOKEN=` entry in the file selected by `RUBINLAT_ENV_FILE`. Its configured default is the parent RubinLAT checkout's `.env`; set `RUBINLAT_ENV_FILE` explicitly in another checkout. The token is not included in these docs. For a separate credential file, the syntax is:

```text
ORCUS_TOKEN=REPLACE_WITH_YOUR_TOKEN
```

`.env` and `.env.*` are ignored. Set `RUBINLAT_ENV_FILE` to your existing credential file when needed. Merely viewing the frozen documentation requires no token.

## Documentation environment

D1 used the base conda Python interpreter with the already installed Sphinx, MyST, Furo and nbsphinx packages. Build from the repository root:

```bash
python3 -m sphinx -W --keep-going -b html docs docs/_build/html
```

The notebook is pre-executed; Sphinx never executes it. `.readthedocs.yaml` and `docs/requirements.txt` describe a later hosting build. No hosting service is connected.

Sphinx stages inputs and generates the CLI reference under its output directory. It removes staging and doctree caches after the build. The source tree can be read-only. To reproduce that check with filesystem modes and an output-only write guard:

```bash
python3 -B docs/_ext/build_readonly.py docs/_build/d1b-readonly/html
python3 -B docs/_ext/check_build.py docs/_build/d1b-readonly/html
```

The checker covers HTML, Markdown evidence and downloads, SVG links, archive contents, and absolute local paths throughout the published output. External URLs are inventoried as references but are not contacted.
