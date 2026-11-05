#!/bin/bash
set -eu
W=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
V="$W/RubinLAT_data/test_tmp_phase3/round10_verify"
export VERIFY_ROOT="$V" PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$V/guard:$W:$W/engine"
export TMPDIR="$V/tmp" MPLCONFIGDIR="$V/matplotlib" XDG_CACHE_HOME="$V/cache"
export RUBINLAT_DATA="$V/test_data" RUBINLAT_ENV_FILE="$V/absent.env" RUBINLAT_FSSC_RATE_STATE="$V/quota.json"
export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 GIT_OPTIONAL_LOCKS=0
unset RUBINLAT_FGL ORCUS_TOKEN RUBINLAT_AUTOFIX_COMMAND
cd "$W"
set +e
/Users/salim/anaconda3/bin/python -B -m pytest engine/tests code/tests -q --basetemp="$V/final_unfinal_set_tmp" -o cache_dir="$V/final_unfinal_set_cache" --junitxml="$V/final_unfinal_set.xml" > "$V/final_tests_unset.log" 2>&1
u=$?
export RUBINLAT_FGL=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit
/Users/salim/anaconda3/bin/python -B -m pytest engine/tests code/tests -q --basetemp="$V/final_set_tmp" -o cache_dir="$V/final_set_cache" --junitxml="$V/final_set.xml" > "$V/final_tests_set.log" 2>&1
s=$?
cp "$W/engine/tests/test_r5_round10.py" "$V/round9_snapshot/engine/tests/test_r5_round10.py"
cd "$V/round9_snapshot"
export PYTHONPATH="$V/guard:$V/round9_snapshot:$V/round9_snapshot/engine"
/Users/salim/anaconda3/bin/python -B -m pytest engine/tests/test_r5_round10.py -q --basetemp="$V/final_negative_tmp" -o cache_dir="$V/final_negative_cache" --junitxml="$V/final_negative.xml" > "$V/final_tests_negative.log" 2>&1
n=$?
printf '{"unset_exit":%s,"set_exit":%s,"round9_negative_exit":%s}\n' "$u" "$s" "$n" > "$V/final_test_exits.json"
