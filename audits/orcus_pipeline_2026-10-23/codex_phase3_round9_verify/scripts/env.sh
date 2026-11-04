#!/bin/bash
set -eo pipefail
source /Users/salim/anaconda3/etc/profile.d/conda.sh
conda activate threeML
set -u
export VOUT=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_verify
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$VOUT/scratch/matplotlib"
export XDG_CACHE_HOME="$VOUT/scratch/cache"
export TMPDIR="$VOUT/scratch/tmp"
export PFILES="$VOUT/scratch/pfiles;$CONDA_PREFIX/share/fermitools/syspfiles"
export RUBINLAT_DATA="$VOUT/scratch/data"
export RUBINLAT_OFFLINE=1
export RUBINLAT_ENV_FILE="$VOUT/scratch/absent.env"
export RUBINLAT_FSSC_RATE_STATE="$VOUT/scratch/quota.json"
mkdir -p "$TMPDIR" "$VOUT/scratch/pfiles" "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$RUBINLAT_DATA"
cd "$VOUT"
exec "$@"
