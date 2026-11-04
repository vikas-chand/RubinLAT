import json, os, subprocess, sys
from pathlib import Path
from engine.tests.test_r5 import state_target
D = Path(__file__).parent

def test_acquisition_hard_kill_loses_pending(tmp_path, toy_repo):
    state = state_target(tmp_path)
    for x in state.items()[1:]: state.update(x['id'], 'done', finality='FINAL', outcome='merged')
    quota = tmp_path/'host_quota.json'
    env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[3]), RUBINLAT_FSSC_RATE_STATE=str(quota))
    for mode in ('kill', 'ok'):
        p = subprocess.run([sys.executable, str(D/'kill_worker.py'), str(state.data), str(toy_repo), mode],
                           env=env, capture_output=True, text=True)
        stamps = json.loads(quota.read_text())['submits']
        pend = sorted(str(q.relative_to(state.data)) for q in (state.data/'r5_data').rglob('pending.json'))
        print(mode, 'exit', p.returncode, '| stdout:', p.stdout.strip()[-200:], '| host-quota submits so far:', len(stamps),
              '| pending.json files:', pend, '| stderr:', p.stderr.strip()[-300:])
    assert len(stamps) == 1, 'pending.json on disk ignored after a hard kill; query resubmitted'
