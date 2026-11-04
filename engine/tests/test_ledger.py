from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys
import pytest
from engine.ledger import Ledger
from engine.pipeline_common import file_lock


def target(oid='A', channel='sn'):
    return dict(orcus_id=oid, channel=channel)


def test_idempotent_and_durable(tmp_path):
    ledger = Ledger(tmp_path)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(lambda _: ledger.add(target()), range(20)))
    assert len({r['id'] for r in rows}) == 1
    ledger.add(target(channel='grb'))
    ledger.add(target(), 'other-window')
    assert Ledger(tmp_path).counts() == {'new': 3}
    ledger.ready()
    with ThreadPoolExecutor(max_workers=4) as pool:
        claimed = list(pool.map(lambda _: ledger.claim(), range(10)))
    assert len([r for r in claimed if r]) == 3
    assert len({r['id'] for r in claimed if r}) == 3
    ledger.update(rows[0]['id'], 'done', result={'TS': 0})
    ledger.add(target())
    assert ledger.get(rows[0]['id'])['state'] == 'done'


def test_retry_clock_and_recovery(tmp_path):
    ledger = Ledger(tmp_path)
    row = ledger.add(target())
    ledger.update(row['id'], 'failed_infra', retry_at=100)
    ledger.ready(now=99)
    assert ledger.claim() is None
    ledger.ready(now=100)
    assert ledger.claim()['attempts'] == 1
    with file_lock(tmp_path / 'state/supervisor.lock'):
        ledger.recover_running()
    assert ledger.claim()['attempts'] == 2


def test_process_lock(tmp_path):
    path = tmp_path / 'fermitools.lock'
    script = ('import fcntl,sys; f=open(sys.argv[1],"a"); '
              'fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)')
    with file_lock(path):
        blocked = subprocess.run([sys.executable, '-c', script, str(path)], capture_output=True)
    assert blocked.returncode != 0 and b'BlockingIOError' in blocked.stderr
    assert subprocess.run([sys.executable, '-c', script, str(path)], capture_output=True).returncode == 0
