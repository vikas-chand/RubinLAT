"""Incident isolation and supervisor-owned verification/one-commit integration."""
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import time
import traceback
import uuid
import xml.etree.ElementTree as ET

from engine import pipeline_config as config
from engine.askpi import receipt
from engine.pipeline_common import (append_jsonl, atomic_text, clean_env, file_lock, git,
                                    redact, utcnow, write_json)


def signature(exc):
    frames = traceback.extract_tb(exc.__traceback__)
    frame = next((f for f in reversed(frames) if 'engine' in Path(f.filename).parts), None)
    location = (Path(frame.filename).name + ':' + frame.name) if frame else '<outside-engine>'
    message = redact(str(exc))
    message = re.sub(r'(?:[A-Za-z]:)?[/~][^\s\"\x27,;]+', '<path>', message)
    message = re.sub(r'\b0x[0-9a-fA-F]+\b|[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?', '#', message)
    message = re.sub(r'\s+', ' ', message).strip()
    return f'{type(exc).__name__}|{location}|{message}'


def cached_data_smoke(candidate, incident):
    """Phase 2 hook. Phase 1 deliberately uses only the unit suite."""
    return True


class VerificationError(Exception):
    pass


class AutoFix:
    def __init__(self, repo, ledger, *, auto_approve=None, agent_command=None,
                 daily_limit=None, max_attempts=None, smoke_hook=cached_data_smoke):
        self.repo, self.ledger, self.data = Path(repo).resolve(), ledger, ledger.data
        self.auto_approve = config.AUTO_APPROVE if auto_approve is None else auto_approve
        # JSON argv (not a shell command), supporting {worktree}, {brief}, {bundle}, {id}.
        configured = os.environ.get('RUBINLAT_AUTOFIX_COMMAND')
        self.agent_command = agent_command or (json.loads(configured) if configured else None)
        self.daily_limit = config.MAX_LAUNCHES_PER_DAY if daily_limit is None else daily_limit
        self.max_attempts = config.MAX_ATTEMPTS_PER_SIGNATURE if max_attempts is None else max_attempts
        self.smoke_hook = smoke_hook

    def event(self, incident, event, **extra):
        append_jsonl(self.data / 'logs' / 'autofix_ledger.jsonl',
                     dict(time=utcnow(), incident=incident['id'], event=event,
                          category=incident['category'], signature=incident['signature'],
                          commit_sha=extra.pop('commit_sha', incident['metadata'].get('base_sha')), **extra))

    def hold(self, incident, reason):
        self.ledger.update_incident(incident['id'], 'held', reason=redact(reason))
        self.ledger.for_signature(incident['signature'], 'held')
        receipt(self.data, self.repo, incident, redact(reason))
        self.event(incident, 'held', reason=redact(reason))

    def open(self, item, stage, exc, input_paths=()):
        sig = signature(exc)
        with file_lock(self.data / 'state' / 'autofix.lock'):
            existing = next((i for i in self.ledger.incidents()
                             if i['signature'] == sig and i['status'] != 'rejected'), None)
            self.ledger.update(item['id'], 'parked', signature=sig)
            if existing:
                self.ledger.update(item['id'], incident_id=existing['id'])
                if existing['status'] == 'held':
                    self.ledger.update(item['id'], 'held')
                # Applied signatures are parked too: do not launch a repair loop.
                return existing
            incident_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '_' + uuid.uuid4().hex[:8]
            bundle = self.data / 'incidents' / incident_id
            sha = git(self.repo, 'rev-parse', 'HEAD')
            meta = dict(owner=self.ledger.owner, bundle=str(bundle), stage=stage, base_sha=sha, item_id=item['id'],
                        failure_time=utcnow(), input_paths=list(map(str, input_paths)))
            with self.ledger.connect() as db:
                db.execute('INSERT INTO incidents VALUES (?,?,?,?,?,?)',
                           (incident_id, sig, 'open', 'CODE', time.time(), json.dumps(meta)))
            incident = self.ledger.incident(incident_id)
            self.ledger.update(item['id'], incident_id=incident_id)
            atomic_text(bundle / 'traceback.txt', ''.join(
                traceback.format_exception(type(exc), exc, exc.__traceback__)))
            write_json(bundle / 'item.json', item)
            write_json(bundle / 'incident.json', {**incident, 'signature': sig})
            try:
                frozen = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True,
                                        text=True, env=clean_env(), timeout=60)
                atomic_text(bundle / 'pip_freeze.txt', frozen.stdout if frozen.returncode == 0
                            else 'pip freeze unavailable\n' + frozen.stderr)
            except (OSError, subprocess.TimeoutExpired):
                atomic_text(bundle / 'pip_freeze.txt', 'pip freeze unavailable\n')
            self.event(incident, 'opened')
            return incident

    def _launch(self, incident):
        active = [i for i in self.ledger.incidents(all_owners=True) if i['status'] in ('launching', 'agent_started', 'verifying')]
        if active:
            return  # stays open; one slot is global across signatures and supervisors
        day = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        with self.ledger.connect() as db:
            launched = db.execute('SELECT count(*) FROM launches WHERE time>=?', (day,)).fetchone()[0]
            attempts = db.execute('SELECT count(*) FROM launches l JOIN incidents i ON i.id=l.incident_id '
                                  "WHERE i.signature=? AND COALESCE(json_extract(i.metadata,'$.owner'),"
                                  "CASE WHEN json_extract(i.metadata,'$.r5') THEN 'r5' ELSE 'legacy' END)=?",
                                  (incident['signature'],self.ledger.owner)).fetchone()[0]
        if launched >= self.daily_limit:
            self.hold(incident, 'Daily agent launch limit reached (UTC day)')
            return
        if attempts >= self.max_attempts:
            self.hold(incident, 'Signature attempt limit reached')
            return
        if git(self.repo, 'status', '--porcelain'):
            self.hold(incident, 'Main working tree is dirty; cannot snapshot or merge an autofix')
            return
        if git(self.repo, 'rev-parse', 'HEAD') != incident['metadata']['base_sha']:
            self.hold(incident, 'Base commit changed before agent launch')
            return
        bundle = Path(incident['metadata']['bundle'])
        wt = self.data / 'autofix' / 'worktrees' / incident['id']
        wt.parent.mkdir(parents=True, exist_ok=True)
        self.ledger.update_incident(incident['id'], 'launching', worktree=str(wt))
        try:
            git(self.repo, 'worktree', 'add', '-b', 'autofix/' + incident['id'], str(wt),
                incident['metadata']['base_sha'])
            brief = (self.repo / 'skills' / 'AUTOFIX_BRIEF.md').read_text()
            values = dict(id=incident['id'], bundle=str(bundle), worktree=str(wt),
                          base_sha=incident['metadata']['base_sha'])
            for key, value in values.items():
                brief = brief.replace('{' + key + '}', value)
            atomic_text(bundle / 'BRIEF.md', brief)
            values['brief'] = brief
            argv = ([part.format_map(values) for part in self.agent_command] if self.agent_command else
                    ['codex', 'exec', '-m', 'gpt-6-astra', '-c', 'model_reasoning_effort=xhigh',
                     '-s', 'workspace-write', '-C', str(wt), brief])
            if not isinstance(argv, list) or not all(isinstance(p, str) for p in argv):
                raise ValueError('Agent command must be a JSON argv list')
            write_json(bundle / 'launch.json', dict(argv=argv, bundle=str(bundle), worktree=str(wt),
                                                    agent_lock=str(self.data / 'state/agent.lock'),
                                                    timeout=config.AGENT_TIMEOUT_SECONDS))
            # Count before spawn: a crash here conservatively consumes a launch, never exceeds the cap.
            with self.ledger.connect() as db:
                db.execute('INSERT INTO launches(incident_id,time) VALUES (?,?)', (incident['id'], time.time()))
            bootstrap = ('import sys; sys.path.insert(0, ' + repr(str(Path(__file__).resolve().parents[1])) +
                         '); from engine.autofix_worker import main; main()')
            proc = subprocess.Popen([sys.executable, '-c', bootstrap, str(bundle / 'launch.json')],
                                    cwd=self.repo, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, env=clean_env(), start_new_session=True)
            self.ledger.update_incident(incident['id'], 'agent_started', pid=proc.pid,
                                        launched_at=time.time(), worktree=str(wt))
            self.event(incident, 'agent_started', pid=proc.pid)
        except Exception as exc:
            self.hold(incident, f'Agent launch failed: {type(exc).__name__}: {exc}')

    def tick(self):
        """Reap/poll detached agents; cron calling `run` drives this durable loop."""
        with file_lock(self.data / 'state' / 'autofix.lock'):
            for incident in reversed(self.ledger.incidents()):
                if incident['status'] == 'agent_started':
                    bundle = Path(incident['metadata']['bundle'])
                    done = bundle / 'agent_done.json'
                    if not done.exists():
                        try:
                            os.kill(incident['metadata']['pid'], 0)
                        except ProcessLookupError:
                            self.hold(incident, 'Agent worker exited without a completion marker')
                        continue
                    code = json.loads(done.read_text())['returncode']
                    self.event(incident, 'agent_done', returncode=code)
                    if code:
                        self.hold(incident, f'Agent exited with status {code}')
                    else:
                        self.verify_and_merge(incident, merge=self.auto_approve)
                elif incident['status'] in ('launching', 'verifying'):
                    # A supervisor crash must not silently reopen an agent slot or double-merge.
                    committed = git(self.repo, 'log', '-1', '--format=%H%n%B')
                    if f'Autofix-Incident: {incident["id"]}' in committed:
                        sha = committed.splitlines()[0]
                        self.ledger.update_incident(incident['id'], 'merged', commit_sha=sha)
                        self.ledger.for_signature(incident['signature'], 'queued', incident['id'])
                        self.event(incident, 'merged', commit_sha=sha, recovered=True)
                    else:
                        self.hold(incident, 'Interrupted launch/verification; inspect bundle before approval')
            for incident in reversed(self.ledger.incidents()):
                if incident['status'] == 'open':
                    self._launch(incident)

    def _changed_paths(self, wt, base):
        changed = set(filter(None, git(wt, 'diff', '--name-only', '-z', base).split('\0')))
        changed.update(filter(None, git(wt, 'ls-files', '--others', '--exclude-standard', '-z').split('\0')))
        return changed

    def _check_paths(self, wt, base, incident_id):
        if git(wt, 'rev-parse', 'HEAD') != base:
            raise VerificationError('Agent committed or moved HEAD; leave a patch only')
        changed = self._changed_paths(wt, base)
        required = {f'engine/tests/test_incident_{incident_id}.py',
                    f'incidents/{incident_id}/REPORT.md', 'skills/BUG_CATALOGUE.md'}
        if not required <= changed:
            raise VerificationError('Missing reproducer, incident report, or BUG_CATALOGUE update')
        allowed_plumbing = {'engine/ledger.py', 'engine/supervisor.py',
                            'engine/rubinlat_orcus.py', 'engine/product_render.py'}
        baseline_files = set(git(wt, 'ls-tree', '-r', '--name-only', base).splitlines())
        ignored = git(wt, 'ls-files', '--others', '--ignored', '--exclude-standard', '-z').split('\0')
        for name in filter(None, ignored):
            if '__pycache__' not in PurePosixPath(name).parts and '.pytest_cache' not in PurePosixPath(name).parts:
                raise VerificationError('Ignored runtime/protected file written in worktree: ' + name)
        for name in changed:
            p = PurePosixPath(name)
            allowed = (name in required or name in allowed_plumbing
                       or (name.startswith('engine/tests/test_') and name.endswith('.py')
                           and name not in baseline_files))
            if (not allowed or p.name.startswith(('.env', 'regress_'))
                    or '..' in p.parts or (wt / name).is_symlink()
                    or (name.startswith('engine/tests/') and name in baseline_files)):
                raise VerificationError('Protected path touched: ' + name)
            # Directory symlinks must not redirect permitted files outside the worktree.
            if not (wt / name).resolve().is_relative_to(wt.resolve()):
                raise VerificationError('Path escapes worktree: ' + name)
        from engine.r5_autofix import protected_edit
        for name in changed & allowed_plumbing:
            before = git(wt, 'show', base + ':' + name, check=False)
            after = (wt / name).read_text() if (wt / name).exists() else ''
            if protected_edit(name,before,after):
                raise VerificationError('Protected R5 integration touched: ' + name)
        original = git(wt, 'show', base + ':skills/BUG_CATALOGUE.md')
        catalogue = (wt / 'skills/BUG_CATALOGUE.md').read_text()
        if not catalogue.startswith(original):
            raise VerificationError('BUG_CATALOGUE must be append-only')
        addition = catalogue[len(original):].lower()
        for field in (incident_id.lower(), 'date', 'category', 'what happened', 'why it survived',
                      'detection', 'fix', 'test'):
            if field not in addition:
                raise VerificationError('BUG_CATALOGUE entry missing ' + field)
        report = (wt / f'incidents/{incident_id}/REPORT.md').read_text().lower()
        for word in ('cause', 'category', 'fix', 'earlier', 'failure'):
            if word not in report:
                raise VerificationError('Incident report missing ' + word)
        return sorted(changed)

    def _snapshot_base(self, dest, base):
        dest.mkdir(parents=True, exist_ok=False)
        result = subprocess.run(['git', '-C', str(self.repo), 'archive', base], capture_output=True,
                                check=True, env=clean_env())
        with tarfile.open(fileobj=io.BytesIO(result.stdout)) as archive:
            archive.extractall(dest, filter='data')

    def _test(self, root, test, log, xml):
        env = {**clean_env(), 'RUBINLAT_DATA': str(root / 'RubinLAT_data'),
               'PYTEST_DISABLE_PLUGIN_AUTOLOAD': '1'}
        result = subprocess.run([config.TEST_PYTHON, '-m', 'pytest', test, '-q', '--tb=short',
                                 '-p', 'no:cacheprovider', '--junitxml=' + str(xml)],
                                cwd=root, env=env, capture_output=True, text=True,
                                timeout=config.TEST_TIMEOUT_SECONDS)
        atomic_text(log, 'Interpreter: ' + config.TEST_PYTHON + '\n' + result.stdout + result.stderr)
        if not Path(xml).exists():
            raise VerificationError('Verifier produced no test receipt; check pytest installation and test log')
        tree = ET.parse(xml)
        suites = list(tree.iter('testsuite'))
        counts = {k: sum(int(s.get(k, '0')) for s in suites) for k in ('tests', 'failures', 'errors', 'skipped')}
        return result.returncode, counts

    def verify_and_merge(self, incident, merge=True):
        """Called only by supervisor with both supervisor.lock and autofix.lock held."""
        self.ledger.update_incident(incident['id'], 'verifying')
        try:
            wt = Path(incident['metadata']['worktree'])
            base = incident['metadata']['base_sha']
            if git(self.repo, 'status', '--porcelain') or git(self.repo, 'rev-parse', 'HEAD') != base:
                raise VerificationError('Live tree is dirty or HEAD changed; rebase requires review')
            changed = self._check_paths(wt, base, incident['id'])
            # Isolated immutable snapshots, never execute tests in the live engine.
            verification = self.data / 'autofix' / 'verification' / (incident['id'] + '_' + uuid.uuid4().hex[:8])
            before, after = verification / 'base', verification / 'patch'
            self._snapshot_base(before, base)
            self._snapshot_base(after, base)
            test = f'engine/tests/test_incident_{incident["id"]}.py'
            for name in changed:
                source, dest = wt / name, after / name
                if source.exists():
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(source.read_bytes())
                elif dest.exists():
                    dest.unlink()
            (before / test).parent.mkdir(parents=True, exist_ok=True)
            (before / test).write_bytes((after / test).read_bytes())
            rc, counts = self._test(before, test, verification / 'base.log', verification / 'base.xml')
            if rc != 1 or counts['failures'] < 1 or counts['errors'] or not counts['tests']:
                raise VerificationError('Reproducer did not fail as a test on base (collection errors do not count)')
            rc, counts = self._test(after, test, verification / 'patch.log', verification / 'patch.xml')
            if rc or not counts['tests'] or counts['skipped']:
                raise VerificationError('Reproducer did not pass on patch')
            rc, counts = self._test(after, 'engine/tests', verification / 'suite.log', verification / 'suite.xml')
            if rc or not counts['tests']:
                raise VerificationError('Engine unit suite failed')
            if not self.smoke_hook(after, incident):
                raise VerificationError('Cached-data smoke hook failed')
            # Ensure tests/agent did not alter the candidate while checks ran.
            self._check_paths(wt, base, incident['id'])
            if set(changed) != self._changed_paths(wt, base):
                raise VerificationError('Candidate paths changed during verification')
            for name in changed:
                if (wt / name).exists() != (after / name).exists() or (
                        (wt / name).exists() and (wt / name).read_bytes() != (after / name).read_bytes()):
                    raise VerificationError('Candidate changed during verification')
            self.event(incident, 'verified', verification=str(verification), suite_tests=counts['tests'])
            self.ledger.update_incident(incident['id'], verification=str(verification))
            if not merge:
                self.hold(incident, 'AUTO_APPROVE is disabled; checks passed, local approval required')
                return
            git(wt, 'add', '--', *changed)
            patch = subprocess.run(['git', '-C', str(wt), 'diff', '--cached', '--binary', base],
                                   capture_output=True, check=True, env=clean_env()).stdout
            if git(self.repo, 'status', '--porcelain') or git(self.repo, 'rev-parse', 'HEAD') != base:
                raise VerificationError('Live tree changed during verification')
            for args in (['--check', '--index'], ['--index']):
                subprocess.run(['git', '-C', str(self.repo), 'apply', *args], input=patch,
                               capture_output=True, check=True, env=clean_env())
            report = f'incidents/{incident["id"]}/REPORT.md'
            title = f'autofix({incident["id"]}): repair {incident["metadata"]["stage"]} exception'
            git(self.repo, '-c', 'core.hooksPath=/dev/null', 'commit', '-m', title,
                '-m', f'Report: {report}\n\nAutofix-Incident: {incident["id"]}')
            sha = git(self.repo, 'rev-parse', 'HEAD')
            self.ledger.update_incident(incident['id'], 'merged', commit_sha=sha,
                                        verification=str(verification))
            self.ledger.for_signature(incident['signature'], 'queued', incident['id'])
            self.event(incident, 'merged', commit_sha=sha)
        except Exception as exc:
            self.hold(incident, f'Verification/merge failed: {type(exc).__name__}: {exc}')

    def decide(self, incident_id, approve):
        with file_lock(self.data / 'state' / 'supervisor.lock'):
            with file_lock(self.data / 'state' / 'autofix.lock'):
                incident = self.ledger.incident(incident_id)
                if not incident or incident['status'] != 'held':
                    raise ValueError('Only a held incident can be approved or rejected')
                if not approve:
                    self.ledger.update_incident(incident_id, 'rejected', decision_at=utcnow())
                    self.event(incident, 'rejected')
                elif not incident['metadata'].get('worktree'):
                    # Limits and cleanliness are enforced again; approval never bypasses them.
                    self.ledger.update_incident(incident_id, 'open', decision_at=utcnow())
                    self._launch(self.ledger.incident(incident_id))
                else:
                    bundle = Path(incident['metadata']['bundle'])
                    if (bundle / 'launch.json').exists() and not (bundle / 'agent_done.json').exists():
                        self.hold(incident, 'Agent has no completion marker; cannot verify a live candidate')
                    else:
                        self.verify_and_merge(incident)
                final = self.ledger.incident(incident_id)
                path = self.data / 'askpi' / f'ASKPI_{incident_id}.md'
                if path.exists():
                    atomic_text(path, path.read_text() + f'\n## Local disposition — {utcnow()}\n'
                                + ('approve' if approve else 'reject') + f': {final["status"]}.\n'
                                + 'This disposition does not waive checks or create a science ruling.\n')
                return final
