import os, sys, subprocess, tempfile, shutil
from pathlib import Path
SNAP = Path('/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3r6verify/r6snap')
HERE = Path(__file__).resolve().parent

def setup(name):
    work = HERE/'work'/name
    if work.exists(): shutil.rmtree(work)
    work.mkdir(parents=True)
    os.environ['RUBINLAT_DATA'] = str(work/'data')
    os.environ['RUBINLAT_FSSC_RATE_STATE'] = str(work/'fssc_rate.json')
    os.environ['RUBINLAT_R5_MIN_FREE_GB'] = '1'
    os.environ.pop('ORCUS_TOKEN', None); os.environ.pop('RUBINLAT_R5_POLICIES', None)
    os.environ['RUBINLAT_FGL'] = str(work/'nocat.fits')
    sys.path.insert(0, str(SNAP))
    import requests
    def blocked(*a, **k): raise AssertionError('network forbidden')
    requests.sessions.Session.request = blocked
    import builtins
    orig = builtins.__import__
    def guarded(name, *a, **k):
        if name.split('.')[0] in {'pyLikelihood','GtApp','BinnedAnalysis','UnbinnedAnalysis','IntegralUpperLimit'}:
            raise AssertionError('Fermitools forbidden')
        return orig(name, *a, **k)
    builtins.__import__ = guarded
    repo = work/'repo'
    (repo/'engine/tests').mkdir(parents=True); (repo/'skills').mkdir()
    (repo/'.gitignore').write_text('RubinLAT_data/\n__pycache__/\n*.pyc\n.pytest_cache/\n')
    (repo/'engine/ledger.py').write_text('def calculate(value):\n    return 10 / int(value)\n')
    (repo/'engine/profiles.py').write_text('THRESHOLD = 25\n')
    (repo/'engine/tests/test_existing.py').write_text('from engine.ledger import calculate\ndef test_existing():\n    assert calculate(2) == 5\n')
    for n in ('BUG_CATALOGUE.md','ASK_PI.md','AUTOFIX_BRIEF.md'):
        (repo/'skills'/n).write_text((SNAP/'skills'/n).read_text())
    for args in (['init','-q'],['config','user.name','t'],['config','user.email','t@example.invalid'],['add','.'],['commit','-qm','toy']):
        subprocess.run(['git','-C',str(repo),*args],check=True,capture_output=True)
    return work, repo
