"""Small durable I/O primitives; credentials never enter persisted diagnostics."""
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import fcntl
import json
import os
import re
import subprocess
import tempfile

_SECRETS = set()


def register_secret(value):
    if value:
        _SECRETS.add(value)


def redact(value):
    text = str(value)
    secrets = _SECRETS | {v for k, v in os.environ.items()
                          if re.search(r'TOKEN|SECRET|PASSWORD|API_KEY', k, re.I) and v}
    for secret in sorted(secrets, key=len, reverse=True):
        text = text.replace(secret, '[REDACTED]')
    text = re.sub(r'(?i)(authorization[\s\"\x27:=]+)(?:token|bearer)\s+[^\s\"\x27,}]+',
                  r'\1[REDACTED]', text)
    text = re.sub(r'(?i)((?:\w*token|\w*secret|\w*password|\w*api_key)[\s\"\x27:=]+)[^\s\"\x27,}]+',
                  r'\1[REDACTED]', text)
    return re.sub(r'(https?://)[^/\s:@]+:[^/\s@]+@', r'\1[REDACTED]@', text)


def clean_env():
    return {k: v for k, v in os.environ.items()
            if not re.search(r'TOKEN|SECRET|PASSWORD|API_KEY|ENV_FILE', k, re.I)
            and k not in ('PYTHONPATH', 'PYTEST_ADDOPTS') and not k.startswith('GIT_')}


def utcnow():
    return datetime.now(timezone.utc).isoformat()


# Readers/writer locks: parallel R5 workers share fermitools.lock (LOCK_SH); every other
# user keeps LOCK_EX. A request on such a lock passes `<name>.gate` first and holds it
# while it waits, so a waiting exclusive user is not starved by a stream of new sharers.
RW_LOCK_NAMES = frozenset(('fermitools.lock',))


@contextmanager
def file_lock(path, blocking=True, shared=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | (0 if blocking else fcntl.LOCK_NB)
    with path.open('a') as handle:
        if shared or path.name in RW_LOCK_NAMES:
            with path.with_name(path.name + '.gate').open('a') as gate:
                fcntl.flock(gate, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
                try:
                    fcntl.flock(handle, mode)
                finally:
                    fcntl.flock(gate, fcntl.LOCK_UN)
        else:
            fcntl.flock(handle, mode)
        try:
            yield handle
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def atomic_text(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.writing-')
    try:
        with os.fdopen(fd, 'w') as stream:
            stream.write(redact(text))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def write_json(path, value):
    atomic_text(path, json.dumps(value, indent=2, default=str) + '\n')


def append_jsonl(path, value):
    path = Path(path)
    with file_lock(path.with_suffix('.lock')):
        with path.open('a') as stream:
            stream.write(redact(json.dumps(value, default=str)) + '\n')
            stream.flush()
            os.fsync(stream.fileno())


def git(repo, *args, check=True, input=None):
    result = subprocess.run(['git', '--no-optional-locks', '-C', str(repo), *args], input=input,
                            text=True, capture_output=True, env=clean_env())
    if check and result.returncode:
        raise RuntimeError('git operation failed: ' + redact(result.stderr.strip()))
    return result.stdout.strip()


class InfraError(Exception):
    """Retryable infrastructure failure, never sent to an agent."""


class LatencyError(InfraError):
    pass


class ConfigError(Exception):
    """Missing environment/configuration input; requires an explicit requeue."""
