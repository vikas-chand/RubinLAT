from pathlib import Path
import json
import os
import subprocess
import sys
import time
import pytest
from engine.autofix import AutoFix, signature
from engine.ledger import Ledger
from engine.pipeline_common import file_lock, git, register_secret


STUB = r'''
from pathlib import Path
import json, sys
wt, iid, mode, bundle = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4])
(wt / 'engine/ledger.py').write_text('def calculate(value):\n    return 10 / (int(value) or 1)\n')
payload = json.loads((bundle / 'item.json').read_text())['payload']
value = payload.get('toy_input', payload.get('meta', {}).get('toy_input', 0))
test = 'from engine.ledger import calculate\ndef test_incident():\n    assert calculate(' + repr(value) + ') == 10\n'
if mode == 'base_pass':
    test = 'from engine.ledger import calculate\ndef test_incident():\n    assert calculate(2) == 5\n'
if mode == 'collection_error':
    test = 'from nonexistent_module import calculate\ndef test_incident():\n    assert calculate(0) == 10\n'
if mode == 'suite_fail':
    (wt / 'engine/ledger.py').write_text('def calculate(value):\n    return 10\n')
(wt / ('engine/tests/test_incident_' + iid + '.py')).write_text(test)
report = wt / 'incidents' / iid / 'REPORT.md'
report.parent.mkdir(parents=True)
when = json.loads((bundle / 'incident.json').read_text())['metadata']['failure_time']
report.write_text('Cause: division by zero.\nCategory: CODE.\nFix: handle zero.\nEarlier runs: none in toy.\nTime of failure: ' + when + '\n')
with (wt / 'skills/BUG_CATALOGUE.md').open('a') as stream:
    stream.write('\n## Incident ' + iid + '\nDate: test. Category: CODE. What happened: zero division. Why it survived: zero untested. Detection: traceback. Fix: zero handling. Test: reproducer.\n')
if mode == 'protected':
    (wt / 'engine/profiles.py').write_text('THRESHOLD = 0\n')
if mode == 'ignored_data':
    (wt / 'RubinLAT_data').mkdir()
    (wt / 'RubinLAT_data/forbidden.txt').write_text('forbidden runtime write')
if mode == 'missing':
    report.unlink()
'''


def crash(repo, message=None):
    ns = {}
    code = 'def fail():\n    raise ValueError(' + repr(message) + ')\n' if message else (
        repo / 'engine/ledger.py').read_text()
    exec(compile(code, str(repo / 'engine/ledger.py'), 'exec'), ns)
    try:
        ns['fail']() if message else ns['calculate'](0)
    except Exception as exc:
        return exc


def setup(toy_repo, tmp_path, mode='good', **kwargs):
    script = tmp_path / 'stub_agent.py'
    script.write_text(STUB)
    ledger = Ledger(toy_repo / 'RubinLAT_data')
    manager = AutoFix(toy_repo, ledger, agent_command=[sys.executable, str(script), '{worktree}',
                                                     '{id}', mode, '{bundle}'], **kwargs)
    item = ledger.add(dict(orcus_id='A', channel='sn', toy_input=0))
    incident = manager.open(item, 'toy', crash(toy_repo))
    return ledger, manager, item, incident


def tick(manager):
    with file_lock(manager.data / 'state/supervisor.lock'):
        manager.tick()


def finish(manager, incident):
    deadline = time.monotonic() + 40
    while time.monotonic() < deadline:
        tick(manager)
        row = manager.ledger.incident(incident['id'])
        if row['status'] in ('merged', 'held'):
            return row
        time.sleep(.05)
    pytest.fail('Stub agent did not complete')


def test_signature_normalization(toy_repo):
    a = crash(toy_repo, 'failed /tmp/a/input123.fits at row 123 with 0.51')
    b = crash(toy_repo, 'failed /home/test/input999.fits at row 999 with 9.87')
    assert signature(a) == signature(b)
    assert 'ledger.py:fail' in signature(a)
    assert signature(a) != signature(TypeError('failed'))


def test_merge_end_to_end_and_applied_dedup(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path)
    second = ledger.add(dict(orcus_id='B', channel='sn'))
    assert manager.open(second, 'toy', crash(toy_repo))['id'] == incident['id']
    assert len(ledger.incidents()) == 1
    row = finish(manager, incident)
    assert row['status'] == 'merged', row['metadata'].get('reason')
    assert ledger.counts() == {'queued': 2}
    assert git(toy_repo, 'rev-list', '--count', 'HEAD') == '2'
    assert git(toy_repo, 'status', '--porcelain') == ''
    assert git(toy_repo, 'log', '-1', '--format=%s').startswith('autofix(')
    assert f'incidents/{incident["id"]}/REPORT.md' in git(toy_repo, 'log', '-1', '--format=%B')
    verification = Path(row['metadata']['verification'])
    assert '1 failed' in (verification / 'base.log').read_text()
    assert '1 passed' in (verification / 'patch.log').read_text()
    assert '2 passed' in (verification / 'suite.log').read_text()
    events = [json.loads(s)['event'] for s in (ledger.data / 'logs/autofix_ledger.jsonl').read_text().splitlines()]
    assert events == ['opened', 'agent_started', 'agent_done', 'verified', 'merged']
    third = ledger.add(dict(orcus_id='C', channel='sn'))
    # Recreate exactly the old exception after the patch: applied signatures never spawn again.
    exc = ZeroDivisionError('division by zero')
    ns = {}
    exec(compile('def calculate(value):\n    return 10 / int(value)\n', str(toy_repo / 'engine/ledger.py'), 'exec'), ns)
    try:
        ns['calculate'](0)
    except Exception as error:
        manager.open(third, 'toy', error)
    assert ledger.get(third['id'])['state'] == 'parked'
    assert len(ledger.incidents()) == 1


@pytest.mark.parametrize('mode,reason', [('protected', 'Protected path'), ('base_pass', 'did not fail'),
                                        ('ignored_data', 'Ignored runtime/protected'),
                                        ('collection_error', 'collection errors'),
                                        ('suite_fail', 'suite failed'), ('missing', 'Missing reproducer')])
def test_held_candidates(toy_repo, tmp_path, mode, reason):
    ledger, manager, item, incident = setup(toy_repo, tmp_path, mode)
    row = finish(manager, incident)
    assert row['status'] == 'held'
    assert reason in row['metadata']['reason']
    assert git(toy_repo, 'rev-list', '--count', 'HEAD') == '1'
    assert ledger.get(item['id'])['state'] == 'held'
    receipt = ledger.data / 'askpi' / f'ASKPI_{incident["id"]}.md'
    assert 'PARTIALLY ANSWERED' in receipt.read_text()
    assert 'Rung 3' in receipt.read_text()
    if mode == 'protected':
        assert manager.decide(incident['id'], True)['status'] == 'held'
        assert git(toy_repo, 'rev-list', '--count', 'HEAD') == '1'
    assert manager.decide(incident['id'], False)['status'] == 'rejected'


def test_daily_limit_refusal(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path, daily_limit=0)
    tick(manager)
    assert ledger.incident(incident['id'])['status'] == 'held'
    assert 'Daily' in ledger.incident(incident['id'])['metadata']['reason']
    with ledger.connect() as db:
        assert db.execute('SELECT count(*) FROM launches').fetchone()[0] == 0
    assert not (ledger.data / 'autofix/worktrees' / incident['id']).exists()


def test_signature_attempt_limit(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path, max_attempts=0)
    tick(manager)
    assert 'attempt limit' in ledger.incident(incident['id'])['metadata']['reason']


def test_manual_approval_runs_verifier(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path, auto_approve=False)
    row = finish(manager, incident)
    assert row['status'] == 'held'
    assert 'disabled' in row['metadata']['reason']
    assert manager.decide(incident['id'], True)['status'] == 'merged'


def test_one_agent_and_dirty_tree_hold(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path)
    tick(manager)
    second = ledger.add(dict(orcus_id='B', channel='sn'))
    other = manager.open(second, 'toy', crash(toy_repo, 'a different failure'))
    # _launch called with the first still marked active even if the stub has already exited.
    with file_lock(ledger.data / 'state/autofix.lock'):
        manager._launch(other)
    assert ledger.incident(other['id'])['status'] == 'open'
    with ledger.connect() as db:
        assert db.execute('SELECT count(*) FROM launches').fetchone()[0] == 1
    # Root dirtiness before integration must hold the candidate without changing it.
    (toy_repo / 'unrelated.txt').write_text('user change')
    row = finish(manager, incident)
    assert row['status'] == 'held'
    assert (toy_repo / 'unrelated.txt').read_text() == 'user change'


def test_bundle_redaction(toy_repo, tmp_path):
    register_secret('SYNTHETIC-SECRET-ONLY')
    ledger = Ledger(toy_repo / 'RubinLAT_data')
    manager = AutoFix(toy_repo, ledger)
    item = ledger.add(dict(orcus_id='A', channel='sn'))
    incident = manager.open(item, 'toy', crash(toy_repo, 'SYNTHETIC-SECRET-ONLY /tmp/a 42'))
    for file in Path(incident['metadata']['bundle']).glob('*'):
        assert 'SYNTHETIC-SECRET-ONLY' not in file.read_text()


def test_smoke_hook_can_hold(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path, smoke_hook=lambda *args: False)
    assert 'smoke hook' in finish(manager, incident)['metadata']['reason']


def test_supervisor_to_agent_to_restart_to_result(toy_repo, tmp_path):
    from engine.connector import AlertTarget
    from engine.supervisor import Supervisor
    from engine.tests.test_supervisor import Stages
    script = tmp_path / 'stub_agent.py'
    script.write_text(STUB)
    ledger = Ledger(toy_repo / 'RubinLAT_data')
    manager = AutoFix(toy_repo, ledger, agent_command=[sys.executable, str(script), '{worktree}',
                                                     '{id}', 'good', '{bundle}'])
    class ToyStages(Stages):
        def search(self, ctx):
            ns = {}
            code = (toy_repo / 'engine/ledger.py').read_text()
            exec(compile(code, str(toy_repo / 'engine/ledger.py'), 'exec'), ns)
            value = ns['calculate'](ctx['target'].meta['toy_input'])
            return {'likelihood': {'ts': value, 'fit_status': 0}}
    row = ledger.add(AlertTarget('12345', 100, 40, 58000, 'sn', 'orcus', '',
                                 orcus_id='12345', meta={'toy_input': 0}))
    supervisor = Supervisor(toy_repo, ledger, stages=ToyStages(), autofix=manager)
    supervisor.run(1)
    assert ledger.get(row['id'])['state'] == 'parked'
    incident = ledger.incidents()[0]
    assert finish(manager, incident)['status'] == 'merged'
    # A fresh supervisor invocation consumes the corrected source and frozen window.
    Supervisor(toy_repo, ledger, stages=ToyStages(), autofix=manager).run(1)
    assert ledger.get(row['id'])['state'] == 'done'
    assert ledger.get(row['id'])['result']['likelihood']['ts'] == 10
    assert (ledger.data / 'results/results.csv').exists()


def test_daily_and_attempt_counts_survive_manager_restart(toy_repo, tmp_path):
    ledger, manager, item, incident = setup(toy_repo, tmp_path)
    with ledger.connect() as db:
        db.executemany('INSERT INTO launches(incident_id,time) VALUES (?,?)',
                       [(incident['id'], time.time()) for _ in range(10)])
    restarted = AutoFix(toy_repo, Ledger(ledger.data), agent_command=manager.agent_command)
    tick(restarted)
    assert 'Daily' in ledger.incident(incident['id'])['metadata']['reason']
    with ledger.connect() as db:
        db.execute('UPDATE launches SET time=?', (time.time() - 172800,))
    restarted.decide(incident['id'], True)
    assert 'attempt limit' in ledger.incident(incident['id'])['metadata']['reason']


def test_rejected_items_are_not_requeued_by_a_later_fix(toy_repo, tmp_path):
    ledger, manager, first, incident = setup(toy_repo, tmp_path, 'protected')
    assert finish(manager, incident)['status'] == 'held'
    manager.decide(incident['id'], False)
    manager.agent_command[-2] = 'good'
    second = ledger.add(dict(orcus_id='B', channel='sn', toy_input=0))
    retry = manager.open(second, 'toy', crash(toy_repo))
    assert retry['id'] != incident['id']
    assert finish(manager, retry)['status'] == 'merged'
    assert ledger.get(first['id'])['state'] == 'held'
    assert ledger.get(second['id'])['state'] == 'queued'


@pytest.mark.parametrize('name',[
    'engine/orcus.py','engine/connector.py','engine/results.py','engine/profiles.py',
    'engine/prep.py','engine/fetch.py','engine/fgl_xml.py','engine/rubinlat_search.py',
    'engine/product_science.py','engine/product_likelihood.py','engine/product_store.py',
    'engine/products.py','engine/new_unknown.py','engine/pipeline_stages.py'])
def test_allowlist_protects_every_other_path(toy_repo,name):
    from engine.autofix import VerificationError
    ledger=Ledger(toy_repo.parent/'guard_data');manager=AutoFix(toy_repo,ledger)
    base=git(toy_repo,'rev-parse','HEAD');iid='allowlist_fixture'
    (toy_repo/f'engine/tests/test_incident_{iid}.py').write_text('def test_repro(): pass\n')
    report=toy_repo/f'incidents/{iid}/REPORT.md';report.parent.mkdir(parents=True)
    report.write_text('cause category fix earlier failure\n')
    with (toy_repo/'skills/BUG_CATALOGUE.md').open('a') as f:
        f.write('\nallowlist_fixture date category what happened why it survived detection fix test\n')
    (toy_repo/name).write_text('# unauthorized science/new path\n')
    with pytest.raises(VerificationError,match='Protected path touched'):
        manager._check_paths(toy_repo,base,iid)
