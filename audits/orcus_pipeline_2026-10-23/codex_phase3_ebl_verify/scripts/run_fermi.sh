#!/bin/zsh
set -e
VERIFY_DIR=${0:A:h:h}
source /Users/salim/anaconda3/etc/profile.d/conda.sh
conda activate threeML
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$VERIFY_DIR/outputs/mplconfig"
export NUMBA_CACHE_DIR="$VERIFY_DIR/outputs/numba_cache"
export TMPDIR="$VERIFY_DIR/outputs/tmp"
export PFILES="$VERIFY_DIR/outputs/pfiles;$CONDA_PREFIX/share/fermitools/syspfiles"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
mkdir -p "$MPLCONFIGDIR" "$NUMBA_CACHE_DIR" "$TMPDIR" "$VERIFY_DIR/outputs/pfiles"
cd "$VERIFY_DIR/outputs"
python -Bu "$VERIFY_DIR/scripts/extract_response.py"
