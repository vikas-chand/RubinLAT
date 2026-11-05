#!/bin/zsh
set -e
VERIFY_DIR=${0:A:h:h}
BASE_PYTHON=/Users/salim/anaconda3/bin/python3
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/preserve.py" start
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/raw_tables.py"
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/census_and_sources.py"
zsh "$VERIFY_DIR/scripts/run_fermi.sh"
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/run_checks.py"
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/supplement_checks.py"
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/check_figure.py"
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/reconcile_probe.py"
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/preserve.py" finish
"$BASE_PYTHON" -B "$VERIFY_DIR/scripts/finalize.py"
