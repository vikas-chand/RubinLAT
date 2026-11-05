#!/bin/zsh
set -e
STUDY_DIR=${0:A:h:h}
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$STUDY_DIR/outputs/mplconfig"
BASE_PY=/Users/salim/anaconda3/bin/python3
$BASE_PY "$STUDY_DIR/scripts/preflight.py"
$BASE_PY "$STUDY_DIR/scripts/setup_study.py"
$BASE_PY "$STUDY_DIR/scripts/source_evidence.py"
$BASE_PY "$STUDY_DIR/scripts/ebltable_grid.py"
zsh "$STUDY_DIR/scripts/run_fermi.sh" "$STUDY_DIR/scripts/fermi_grid.py"
zsh "$STUDY_DIR/scripts/run_fermi.sh" "$STUDY_DIR/scripts/likelihood_study.py" short medium catalog
zsh "$STUDY_DIR/scripts/run_fermi.sh" "$STUDY_DIR/scripts/refit_grid.py"
zsh "$STUDY_DIR/scripts/run_fermi.sh" "$STUDY_DIR/scripts/final_likelihood_checks.py"
$BASE_PY "$STUDY_DIR/scripts/summarize_results.py"
$BASE_PY "$STUDY_DIR/scripts/finish_tables.py"
zsh "$STUDY_DIR/scripts/run_fermi.sh" "$STUDY_DIR/scripts/export_spectra.py"
$BASE_PY "$STUDY_DIR/scripts/plot_results.py"
$BASE_PY "$STUDY_DIR/scripts/verify_artifacts.py"
