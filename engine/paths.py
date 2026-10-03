"""rubinlat filesystem locations — the ONE place the engine learns where things live.

Code and run products are split (NITRATES-style): the git repo holds code only;
FT1/FT2 fetches, run directories and catalogs live under the data root, which
is never version-controlled. Override any location with an environment variable:

  RUBINLAT_DATA          data root               default: <repo>/RubinLAT_data
  RUBINLAT_CONDA_PREFIX  env holding fermitools  default: the running interpreter's prefix
  RUBINLAT_FGL           4FGL catalog (FITS)     default: $RUBINLAT_DATA/catalogs/gll_psc_v35.fit

Analysis parameters do NOT belong here — they live in profiles.py, whose hash
the audit MANIFEST pins. Moving data changes a path, never a result.
"""
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

DATA = Path(os.environ.get("RUBINLAT_DATA", REPO / "RubinLAT_data")).expanduser()
FETCH = DATA / "fetch"
RUNS = DATA / "runs"

# The engine must run under the fermitools interpreter (it imports GtApp and
# pyLikelihood), so that interpreter's prefix is the right default env.
CONDA_PREFIX = Path(os.environ.get("RUBINLAT_CONDA_PREFIX", sys.prefix)).expanduser()
FERMI_DIR = CONDA_PREFIX / "share" / "fermitools"

FGL_CATALOG = Path(os.environ.get(
    "RUBINLAT_FGL", DATA / "catalogs" / "gll_psc_v35.fit")).expanduser()

# Vendored copy of the validated localization calibration (lat_sigma_sys),
# byte-identical to the LAT_Localization_Systematics source at the split.
VENDOR = REPO / "code" / "vendor" / "lat_loc"
