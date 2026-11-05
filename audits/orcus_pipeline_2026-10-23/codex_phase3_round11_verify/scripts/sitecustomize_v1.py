"""Verifier-owned containment; inherited by Python child processes."""
import os
import sys
from pathlib import Path

BOUND = Path(os.environ['R11_VERIFY_ROOT']).resolve()
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND

def writable(path):
    if isinstance(path, int) or path is None:
        return
    p = Path(os.fsdecode(path)).resolve()
    if p == Path('/dev/null'):
        return
    if not p.is_relative_to(BOUND):
        raise PermissionError('Verifier write boundary: '+str(p))

def audit(event, args):
    if event == 'open':
        path, mode, flags = args
        if (isinstance(mode, str) and any(c in mode for c in 'wax+')) or (flags or 0) & WRITE_FLAGS:
            writable(path)
    elif event in ('os.remove','os.rmdir','os.mkdir','os.chmod','os.chown','os.truncate','os.utime'):
        writable(args[0])
    elif event in ('os.rename','os.link','os.symlink'):
        writable(args[0]); writable(args[1])
    elif event == 'sqlite3.connect' and args[0] != ':memory:':
        writable(args[0])
    elif event in ('socket.connect','socket.connect_ex','socket.getaddrinfo','socket.sendto'):
        raise PermissionError('Verifier forbids network: '+event)
    elif event == 'import' and args[0].split('.')[0] in {'pyLikelihood','GtApp','BinnedAnalysis','UnbinnedAnalysis','IntegralUpperLimit'}:
        raise PermissionError('Verifier forbids Fermitools imports')
    elif event == 'subprocess.Popen':
        executable, argv, cwd, env = args
        name = Path(os.fsdecode(executable)).name
        if name.startswith('gt') or name in ('curl','wget','ssh','scp','rsync'):
            raise PermissionError('Verifier forbids command: '+name)
        if name == 'git':
            argv = list(argv)
            if any(x in argv for x in ('push','pull','fetch','clone')):
                raise PermissionError('Verifier forbids network git')
            if any(x in argv for x in ('init','config','add','commit','reset','checkout','worktree','apply','update-index')):
                directory = argv[argv.index('-C')+1] if '-C' in argv else cwd or os.getcwd()
                writable(directory)

sys.addaudithook(audit)
