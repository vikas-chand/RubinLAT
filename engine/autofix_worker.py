"""Detached agent launcher. Atomic completion marker survives supervisor exits.

No shell evaluation. stdout/stderr are redacted before persistence. The supervisor,
not this process or the agent, runs all verification and merge decisions.
"""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
from engine.pipeline_common import atomic_text, clean_env, file_lock, redact, write_json


def main():
    spec = json.loads(Path(sys.argv[1]).read_text())
    # Inherited lock descriptor also protects a surviving agent if this wrapper dies.
    with file_lock(spec['agent_lock']) as lock:
        run(spec, lock.fileno())


def run(spec, lock_fd):
    bundle = Path(spec['bundle'])
    code = -1
    try:
        proc = subprocess.Popen(spec['argv'], cwd=spec['worktree'], env=clean_env(),
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, start_new_session=True,
                                pass_fds=(lock_fd,))
        write_json(bundle / 'agent_process.json', {'pid': proc.pid})
        def timeout():
            try:
                os.killpg(proc.pid, signal.SIGTERM)
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        timer = threading.Timer(spec['timeout'], timeout)
        timer.start()
        try:
            with (bundle / 'agent.log').open('a') as log:
                for line in proc.stdout:
                    log.write(redact(line))
                    log.flush()
            code = proc.wait()
        finally:
            timer.cancel()
    except Exception as exc:
        atomic_text(bundle / 'agent_error.txt', f'{type(exc).__name__}: {exc}\n')
    write_json(bundle / 'agent_done.json', {'returncode': code})


if __name__ == '__main__':
    main()
