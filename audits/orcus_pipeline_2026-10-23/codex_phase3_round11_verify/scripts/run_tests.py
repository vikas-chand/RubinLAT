"""Independent clean-environment suite launcher. No builder harness imports."""
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

OUT = Path(__file__).resolve().parents[1]
W = OUT.parents[2]
PY = '/Users/salim/anaconda3/bin/python'
base = dict(PATH='/Users/salim/anaconda3/bin:/usr/bin:/bin:/usr/sbin:/sbin',
            HOME='/Users/salim', USER='salim', LOGNAME='salim', LANG='en_US.UTF-8',
            PYTHONDONTWRITEBYTECODE='1', PYTEST_DISABLE_PLUGIN_AUTOLOAD='1',
            R11_VERIFY_ROOT=str(OUT), TMPDIR=str(OUT/'tmp'),
            XDG_CACHE_HOME=str(OUT/'cache'), MPLCONFIGDIR=str(OUT/'cache/matplotlib'),
            ASTROPY_CACHE_DIR=str(OUT/'cache/astropy'), GIT_OPTIONAL_LOCKS='0',
            RUBINLAT_FSSC_RATE_STATE=str(OUT/'test_rate.json'))
old = OUT/'round10_snapshot'
# Only the explicitly required new regression file is added to the scratch copy.
shutil.copyfile(W/'engine/tests/test_r5_round11.py', old/'engine/tests/test_r5_round11.py')
results = []
for label, root, fgl, paths in [
    ('unset', W, None, ['engine/tests','code/tests']),
    ('set', W, '/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit', ['engine/tests','code/tests']),
    ('negative', old, None, ['engine/tests/test_r5_round11.py']),
]:
    label += '_v2'
    env = dict(base, PYTHONPATH=str(OUT/'scripts')+':'+str(root),
               RUBINLAT_DATA=str(OUT/('data_'+label)))
    if fgl is not None:
        assert Path(fgl).is_file()
        env['RUBINLAT_FGL'] = fgl
    args = [PY,'-B','-m','pytest',*paths,'-q','--basetemp='+str(OUT/('pytest_'+label)),
            '-o','cache_dir='+str(OUT/'cache'/label),'--junitxml='+str(OUT/(label+'.xml'))]
    (OUT/'WORK_STATE.txt').write_text('IN PROGRESS: independent '+label+' suite running.\n'
        'Baseline recorded; Round-10 extracted. FT2/warning/report checks in progress.\n'
        'Writes confined to '+str(OUT)+'; no network or Fermitools.\n')
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with (OUT/('tests_'+label+'.log')).open('w') as log:
        # A fresh noninteractive shell with a constructed environment, no shell startup files.
        proc = subprocess.run(['/bin/zsh','-f','-c','exec "$@"','r11',*args], cwd=root, env=env, stdout=log, stderr=subprocess.STDOUT)
    results.append(dict(label=label,root=str(root),command=args,environment=env,
                        started_utc=start,exit_code=proc.returncode))
    (OUT/'test_runs.json').write_text(json.dumps(results,indent=2))
    print(label, proc.returncode, flush=True)
