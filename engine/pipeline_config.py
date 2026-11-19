"""Operational policy only. Analysis settings remain in profiles.py."""
from pathlib import Path
import os
import sys

REPO = Path(__file__).resolve().parents[1]
DEFAULT_ENV_FILE = Path('/Users/salim/Desktop/Projects/RubinLAT/.env')
# PI 2026-10-23: 'I think at first auto approve'
AUTO_APPROVE = True
MAX_AGENTS = 1
MAX_ATTEMPTS_PER_SIGNATURE = 2
MAX_LAUNCHES_PER_DAY = 10
RETRY_BASE_SECONDS = 60
RETRY_MAX_SECONDS = 21600
CACHE_TTL_SECONDS = 900
HTTP_WORKERS = 4
HTTP_ATTEMPTS = 3
AGENT_TIMEOUT_SECONDS = 3600
TEST_TIMEOUT_SECONDS = 600
# Default to the incident environment. Phase-1 unit-only verification may explicitly
# select a pytest-equipped interpreter; the choice is recorded with the check logs.
TEST_PYTHON = os.environ.get('RUBINLAT_TEST_PYTHON', sys.executable)
# PI 2026-11-03: follow-up checkpoints run in parallel worker processes, first on this
# machine's cores ("we can first just test on running in 12 cores"). 1 keeps the serial
# daemon exactly as before. A cluster backend is a later, separate step.
R5_WORKERS = 1
# Concurrent FSSC queries per data root, across workers and processes (separate from R5_WORKERS).
FSSC_CONCURRENCY = 2


def _count(name, value, default, limit):
    try:
        from engine.pipeline_common import ConfigError
    except ImportError:  # legacy script mode
        from pipeline_common import ConfigError
    raw = os.environ.get(name, default) if value is None else value
    text = str(raw).strip()
    if isinstance(raw, bool) or not text.isdigit() or not 1 <= int(text) <= limit:
        raise ConfigError(f'{name} must be an integer from 1 to {limit}')
    return int(text)


def r5_workers(value=None):
    """daemon --workers N, else RUBINLAT_R5_WORKERS, else R5_WORKERS."""
    return _count('RUBINLAT_R5_WORKERS', value, R5_WORKERS, 256)


def fssc_concurrency(value=None):
    """daemon --fssc-concurrency K, else RUBINLAT_FSSC_CONCURRENCY, else FSSC_CONCURRENCY."""
    return _count('RUBINLAT_FSSC_CONCURRENCY', value, FSSC_CONCURRENCY, 16)


def data_root():
    return Path(os.environ.get('RUBINLAT_DATA', REPO / 'RubinLAT_data')).expanduser().resolve()
