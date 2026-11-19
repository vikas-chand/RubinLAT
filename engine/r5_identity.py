"""Protected import closure and identities of the code actually executed by R5."""
import ast
import importlib
import importlib.metadata
import json
import os
import sys
from pathlib import Path
from engine.pipeline_common import git
from engine.product_store import digest, sha256

# These modules only present or dispatch results. They still require a restart.
# Everything else reachable can affect a number, window, maturity or record ID.
SCIENCE_EXCLUSIONS = frozenset(('engine/r5_render.py', 'engine/product_render.py',
                              'engine/rubinlat_orcus.py','engine/askpi.py',
                              'engine/autofix.py','engine/r5_autofix.py'))
# Approval receipts and patch orchestration remain restart-sensitive, but do not
# determine measurements. Shared state, acquisition and rate admission remain science.
_ASSET_HASHES = {}


def asset(path):
    path=Path(path).expanduser().resolve()
    if not path.is_file(): return dict(path=str(path),status='unavailable')
    st=path.stat();key=(str(path),st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
    if key not in _ASSET_HASHES: _ASSET_HASHES[key]=sha256(path)
    return dict(path=str(path),bytes=st.st_size,sha256=_ASSET_HASHES[key])


def catalog_path():
    from engine.pipeline_config import data_root
    return Path(os.environ.get('RUBINLAT_FGL',data_root()/'catalogs/gll_psc_v35.fit')).expanduser()


def environment_identity():
    prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix)).expanduser()
    fd=prefix/'share/fermitools';caldb=fd/'data/caldb'
    tools=[]
    for p in sorted((prefix/'conda-meta').glob('fermitools*.json')):
        d=json.loads(p.read_text());tools.append(dict(name=d['name'],version=d['version'],build=d['build'],manifest=asset(p)))
    packages={}
    for name in ('numpy','astropy','pyerfa','fermitools','pyLikelihood'):
        try: packages[name]=importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError: packages[name]='unavailable (see conda manifests)'
    calibration=[asset(p) for p in sorted(caldb.rglob('*')) if p.is_file() and
                 (p.suffix.lower() in ('.fits','.fit','.indx') or p.name=='caldb.config')]
    return dict(catalog=asset(catalog_path()),diffuse=[asset(fd/'refdata/fermi/galdiffuse'/n) for n in
                    ('gll_iem_v07.fits','iso_P8R3_SOURCE_V3_v1.txt')],
                irf='P8R3_SOURCE_V3',caldb=calibration,fermitools=tools,packages=packages,
                likelihood_library=asset(prefix/f'lib/python{sys.version_info.major}.{sys.version_info.minor}/site-packages/_pyLikelihood.so'))
ENTRY_POINTS = ('engine/r5_daemon.py', 'engine/r5_runner.py')


def import_closure(repo):
    repo = Path(repo); pending = list(ENTRY_POINTS); found = set()
    while pending:
        name = pending.pop()
        if name in found or not (repo/name).is_file(): continue
        found.add(name)
        tree = ast.parse((repo/name).read_text())
        for node in ast.walk(tree):  # includes imports inside functions
            modules = []
            if isinstance(node, ast.Import): modules = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ''
                if node.level: module = 'engine' + ('.'+module if module else '')
                modules = [module] + [module+'.'+a.name for a in node.names]
            for module in modules:
                path = module.replace('.', '/')+'.py'
                if not module.startswith('engine.'):
                    path = 'engine/'+path  # supported script-mode imports
                if (repo/path).is_file() and path not in found: pending.append(path)
    return tuple(sorted(found))


RESTART_SET = import_closure(Path(__file__).resolve().parents[1])
EXECUTION_SET = tuple(p for p in RESTART_SET if p not in SCIENCE_EXCLUSIONS)


def code_stamp(repo):
    repo = Path(repo)
    restart = sorted(set(RESTART_SET) | set(import_closure(repo)))
    files = {name:sha256(repo/name) for name in restart if (repo/name).exists()}
    science = {k:v for k,v in files.items() if k not in SCIENCE_EXCLUSIONS}
    diff = git(repo, '--no-optional-locks', 'diff', 'HEAD', '--binary', '--', *restart)
    tracked = set(git(repo, '--no-optional-locks', 'ls-files').splitlines())
    environment=environment_identity()
    # Physical location is provenance, not science: a root relocation preserves identity.
    def content(value):
        if isinstance(value,dict): return {k:content(v) for k,v in value.items() if k!='path'}
        if isinstance(value,list): return [content(v) for v in value]
        return value
    env_sha=digest(content(environment))
    return dict(git_commit=git(repo, '--no-optional-locks', 'rev-parse', 'HEAD'),
                dep_set_sha=digest(dict(source=science,environment=env_sha)), runtime_sha=digest(dict(source=files,environment=env_sha)),
                environment=environment,environment_sha256=env_sha,
                diff_sha256=digest(dict(tracked_diff=diff, source_files=files)),
                source_files=files, exec_set_sha=digest(sorted(science)),
                restart_set=restart, science_exclusions=sorted(SCIENCE_EXCLUSIONS),
                exec_set_status='static engine import closure minus documented presentation exclusions',
                tree_dirty=bool(diff) or bool(set(files)-tracked))


def load_execution(repo):
    before = code_stamp(repo)
    for path in RESTART_SET:
        importlib.import_module(path[:-3].replace('/', '.'))
    after = code_stamp(repo)
    if not same_execution(before, after):
        raise RuntimeError('Execution changed during startup imports; restart required')
    return after


def same_execution(left, right):
    return all(left.get(k)==right.get(k) for k in ('git_commit','diff_sha256','runtime_sha','dep_set_sha'))
