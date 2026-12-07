# Installation

You can read the bundled examples and build this documentation without Fermitools or Orcus credentials. Running a LAT analysis requires a separate science environment and data directory.

| Your goal | What you need |
|---|---|
| Read stored results | The [quick start](quickstart.md), bundled figures, cached regression reports and pre-executed notebook. |
| Build the documentation | Python 3.12, Pandoc and `docs/requirements.txt`. |
| Run the pipeline | A working Fermitools environment, writable data root, required science assets and Orcus credentials. The daemon also requires a configured repair worker. |

## Get the source

```bash
git clone https://github.com/vikas-chand/RubinLAT.git
cd RubinLAT
```

Run the commands below from this repository directory. The source checkout does not include an installed conda environment, a live data root or credentials.

## Build the documentation

Use a documentation environment separate from the science environment. Python 3.12 is the version selected in `.readthedocs.yaml`; install Pandoc with your platform's package manager before building the notebook page.

```bash
python3.12 -m venv .venv-docs
source .venv-docs/bin/activate
python -m pip install -r docs/requirements.txt
pandoc --version
python -m sphinx -W --keep-going -b html docs docs/_build/html
```

Open `docs/_build/html/index.html` in a browser. Sphinx renders the notebook's stored outputs; `nbsphinx_execute = 'never'` prevents notebook execution. Building the documentation performs no LAT analysis.

The public source checkout includes figures, cached regression reports and the pre-executed notebook. The complete gallery is a separate export: `docs/_static/gallery/` and the original `RubinLAT_data/` analysis tree are not supplied by a fresh clone. A source-only build labels unavailable gallery records and downloads. Reading the stored notebook outputs is supported; re-executing its cells requires the separate stored inputs.

To check the build from a source-only checkout:

```bash
python -B docs/_ext/check_build.py docs/_build/html --allow-missing-gallery
```

Omit `--allow-missing-gallery` when the complete gallery is present and you want its records and downloads checked too. The checker covers local HTML links, Markdown evidence and downloads, SVG links, archive contents, and absolute local paths throughout the published output. It inventories external URLs without contacting them.

Sphinx stages inputs and generates the CLI reference under its output directory, then removes staging and doctree caches. The documentation source can be read-only. To check that the build writes only beneath its output directory:

```bash
python -B docs/_ext/build_readonly.py docs/_build/readonly/html
python -B docs/_ext/check_build.py docs/_build/readonly/html --allow-missing-gallery
```

See the [gallery](gallery.md) for the requirements to refresh a full export. The copy scripts require prepared source data and are not installation steps. `.readthedocs.yaml` and `docs/requirements.txt` describe a hosting build; they do not establish that a hosting service is connected.

## Prepare a science environment

The repository records the science environment in `env/threeML.conda-explicit.lock` and its pip layer in `env/pip-requirements.txt`. The conda lock pins **Python 3.9.20** and targets **osx-64**. It is an Intel macOS environment record, not a portable Linux or native Apple Silicon lock. A working Linux Fermitools installation is not established by these files.

With conda installed on a matching `osx-64` platform, open a separate shell at the repository root and use the recorded rebuild commands:

```bash
conda create --name threeML --file env/threeML.conda-explicit.lock
conda activate threeML
python -m pip install -r env/pip-requirements.txt
```

A clean rebuild and the availability of every recorded pip package have not been revalidated for this guide. Retain the resolved package list and environment evidence with a new science run. If a working `threeML` environment already exists, activate it rather than recreating it.

Run science commands with that environment's Python interpreter. `RUBINLAT_CONDA_PREFIX` overrides the asset prefix, whose default is `sys.prefix`; setting it does not switch Python interpreters or install Fermitools. The interpreter must be able to import `GtApp` and `pyLikelihood`.

Product preflight checks for these files beneath the selected prefix:

```text
bin/gtselect
share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits
share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
```

SN product preflight additionally checks for the catalog selected by `RUBINLAT_FGL`. The `schedule --live` and `daemon --live` paths open and verify the catalog before polling. Prepare a readable catalog for analysis even when using a separate data root; see [configuration](reference/configuration.md) for the complete settings.

## Select data and credential paths

Set paths explicitly before operating the pipeline. The following uses a new data directory alongside the checkout; choose a location with enough capacity for downloads and working files.

```bash
export RUBINLAT_DATA="$PWD/../RubinLAT_data_work"
mkdir -p "$RUBINLAT_DATA"
```

| Setting | Default and behavior |
|---|---|
| `RUBINLAT_DATA` | Falls back to `RubinLAT_data/` inside the checkout. This fallback is protected by the scheduler's `--live` guard; its name does not establish that it exists or contains live results. |
| `RUBINLAT_FGL` | Falls back to `catalogs/gll_psc_v35.fit` inside the data root. Supply that file or set this variable to your catalog's full path. |
| `RUBINLAT_CONDA_PREFIX` | Falls back to the running Python interpreter's `sys.prefix`. |
| `ORCUS_TOKEN` | Used first when nonempty. If absent or empty, Orcus reads the credential file. |
| `RUBINLAT_ENV_FILE` | Selects the credential file. The code's fallback is an absolute path on the original developer's machine, **not** a `.env` file discovered in your checkout. Set this explicitly on another machine. |

A credential file contains:

```text
ORCUS_TOKEN=REPLACE_WITH_YOUR_TOKEN
```

For example, after creating your own credential file at the chosen location:

```bash
export RUBINLAT_ENV_FILE="$PWD/../rubinlat-credentials.env"
```

The repository ignores `.env` and `.env.*`. Keep the token out of source control and reports. Merely viewing the stored examples or building the documentation requires no token. Continue with [Running the pipeline](using/pipeline.md) for scheduling, worker configuration and recovery.
