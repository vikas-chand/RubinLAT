#!/bin/zsh
set -e
STUDY_DIR=${0:A:h:h}
source /Users/salim/anaconda3/etc/profile.d/conda.sh
conda activate threeML
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$STUDY_DIR/outputs/mplconfig"
export NUMBA_CACHE_DIR="$STUDY_DIR/outputs/numba_cache"
export TMPDIR="$STUDY_DIR/outputs/tmp"
export PFILES="$STUDY_DIR/outputs/pfiles;$CONDA_PREFIX/share/fermitools/syspfiles"
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
mkdir -p "$MPLCONFIGDIR" "$NUMBA_CACHE_DIR" "$TMPDIR" "$STUDY_DIR/outputs/pfiles"
cd "$STUDY_DIR/outputs"
python -u "$@"
