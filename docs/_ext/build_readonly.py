"""Run the original docs with read-only modes and output-only write enforcement.

Usage: python -B docs/_ext/build_readonly.py docs/_build/d1b-readonly/html
Restores every source permission in finally; never chmods engine or audit files.
"""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import hashlib
import json
import os
import shutil
import stat
import tempfile

W = Path(__file__).resolve().parents[2]
DOCS = W / 'docs'


def main():
    from sphinx.cmd.build import main as sphinx_main
    output = Path(sys.argv[1]).resolve()
    if not output.is_relative_to(DOCS / '_build'):
        raise ValueError('Scratch output must be under docs/_build/')
    output.mkdir(parents=True, exist_ok=True)
    temporary = output / '.tmp'
    temporary.mkdir(exist_ok=True)
    tempfile.tempdir = str(temporary)
    os.environ['TMPDIR'] = str(temporary)
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    paths = [DOCS] + [p for p in DOCS.rglob('*') if '_build' not in p.relative_to(DOCS).parts]
    modes = {p: stat.S_IMODE(p.stat().st_mode) for p in paths if not p.is_symlink()}
    before = {str(p.relative_to(W)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in modes if p.is_file()}
    active, blocked = [False], []

    def allowed(path):
        if isinstance(path, int) or path is None:
            return
        resolved = Path(os.fsdecode(path)).resolve()
        if resolved == Path(os.devnull):
            return  # A subprocess output sink, not a filesystem mutation.
        if not resolved.is_relative_to(output):
            blocked.append(str(resolved.relative_to(W)) if resolved.is_relative_to(W) else resolved.name)
            raise PermissionError('Read-only verification blocked write outside output: ' + str(path))

    def audit(event, args):
        if not active[0]: return
        if event == 'open':
            path, mode, flags = args
            if (isinstance(mode, str) and any(c in mode for c in 'wax+')) or (
                    isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)):
                allowed(path)
        elif event in {'os.mkdir', 'os.remove', 'os.rmdir', 'os.chmod', 'os.chown', 'os.utime', 'os.truncate'}:
            # shutil.rmtree can use fd-relative paths; disallow that mode below
            # so every audited path has an unambiguous absolute interpretation.
            allowed(args[0])
        elif event in {'os.rename', 'os.link'}:
            allowed(args[0]); allowed(args[1])
        elif event == 'os.symlink': allowed(args[1])
        elif event.startswith('socket.') and event not in {'socket.__new__'}:
            raise PermissionError('Network is disabled for this verification')
        elif event == 'subprocess.Popen':
            command = args[1]
            if not isinstance(command, (list, tuple)) or Path(command[0]).name != 'pandoc':
                raise PermissionError('Only the local Pandoc subprocess is allowed')

    sys.addaudithook(audit)
    shutil._use_fd_functions = False
    code = 1
    try:
        for path, mode in modes.items(): path.chmod(mode & ~0o222)
        assert all(not stat.S_IMODE(p.stat().st_mode) & 0o222 for p in modes)
        active[0] = True
        code = sphinx_main(['-W', '--keep-going', '-b', 'html', str(DOCS), str(output)])
    finally:
        active[0] = False
        for path, mode in modes.items(): path.chmod(mode)
        shutil.rmtree(temporary)
    after = {str(p.relative_to(W)): hashlib.sha256(p.read_bytes()).hexdigest()
             for p in modes if p.is_file()}
    changed = [p for p in before if before[p] != after[p]]
    receipt = dict(exit_code=code, readonly_source_files=len(before), source_bytes_changed=changed,
                   blocked_writes=blocked, modes_restored=all(stat.S_IMODE(p.stat().st_mode) == m for p, m in modes.items()),
                   output=str(output.relative_to(W)), enforcement='read-only filesystem modes plus Python output-only audit hook')
    (output.parent / 'readonly_build.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))
    return code or int(bool(changed or blocked or not receipt['modes_restored']))


if __name__ == '__main__':
    sys.exit(main())
