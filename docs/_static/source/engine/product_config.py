"""Configuration validation, kept outside the autofix plumbing allow-list."""
from pathlib import Path
import os
import sys
from engine.pipeline_common import ConfigError


def preflight(channel,data):
    prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix))
    required=[prefix/'bin/gtselect',prefix/'share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits',
              prefix/'share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt']
    if channel=='sn':required.append(Path(os.environ.get('RUBINLAT_FGL',Path(data)/'catalogs/gll_psc_v35.fit')))
    for p in required:
        if not p.is_file():raise ConfigError('Required input is missing or not a file: '+str(p))
