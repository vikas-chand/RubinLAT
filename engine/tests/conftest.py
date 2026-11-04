from pathlib import Path
import subprocess
import sys
import pytest

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@pytest.fixture(autouse=True)
def offline(monkeypatch, tmp_path, offline_catalog):
    monkeypatch.setenv('RUBINLAT_DATA', str(tmp_path / 'data'))
    monkeypatch.setenv('RUBINLAT_FGL', str(offline_catalog))
    monkeypatch.setenv('RUBINLAT_FSSC_RATE_STATE',str(tmp_path/'fssc_rate.json'))
    monkeypatch.delenv('ORCUS_TOKEN', raising=False)
    monkeypatch.delenv('RUBINLAT_AUTOFIX_COMMAND', raising=False)
    import requests
    def blocked(*args, **kwargs):
        raise AssertionError('Live HTTP forbidden in phase-1 tests')
    monkeypatch.setattr(requests.sessions.Session, 'request', blocked)


@pytest.fixture(scope='session')
def offline_catalog(tmp_path_factory):
    """A valid local FITS input, independent of the invoking shell and live data."""
    from astropy.io import fits
    path = tmp_path_factory.mktemp('catalog')/'catalog.fits'
    table = fits.BinTableHDU.from_columns([
        fits.Column(name='Source_Name', format='24A', array=['offline fixture'])],
        name='LAT_Point_Source_Catalog')
    fits.HDUList([fits.PrimaryHDU(), table]).writeto(path)
    return path


@pytest.fixture
def toy_repo(tmp_path):
    repo = tmp_path / 'repo'
    (repo / 'engine/tests').mkdir(parents=True)
    (repo / 'skills').mkdir()
    (repo / '.gitignore').write_text('RubinLAT_data/\n__pycache__/\n*.pyc\n.pytest_cache/\n')
    (repo / 'engine/ledger.py').write_text('def calculate(value):\n    return 10 / int(value)\n')
    (repo / 'engine/profiles.py').write_text('THRESHOLD = 25\n')
    (repo / 'engine/tests/test_existing.py').write_text(
        'from engine.ledger import calculate\ndef test_existing():\n    assert calculate(2) == 5\n')
    for name in ('BUG_CATALOGUE.md', 'ASK_PI.md', 'AUTOFIX_BRIEF.md'):
        (repo / 'skills' / name).write_text((ROOT / 'skills' / name).read_text())
    for args in (['init', '-q'], ['config', 'user.name', 'Pipeline test'],
                 ['config', 'user.email', 'offline@example.invalid'], ['add', '.'],
                 ['commit', '-qm', 'toy baseline']):
        subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True)
    return repo


@pytest.fixture(autouse=True)
def no_fermitools(monkeypatch):
    import builtins
    original=builtins.__import__
    def guarded(name,*args,**kwargs):
        if name.split('.')[0] in {'pyLikelihood','GtApp','BinnedAnalysis','UnbinnedAnalysis','IntegralUpperLimit'}:
            raise AssertionError('Fermitools forbidden in unit tests')
        return original(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',guarded)


@pytest.fixture(autouse=True)
def no_home_quota(monkeypatch):
    import builtins, io, os
    home=Path.home()/'.rubinlat'
    def guard(original):
        def checked(path,*args,**kwargs):
            if isinstance(path,(str,bytes,os.PathLike)) and Path(os.fsdecode(path)).absolute().is_relative_to(home):
                raise AssertionError('Tests must not touch ~/.rubinlat; redirect RUBINLAT_FSSC_RATE_STATE')
            return original(path,*args,**kwargs)
        return checked
    monkeypatch.setattr(builtins,'open',guard(builtins.open))
    monkeypatch.setattr(io,'open',guard(io.open))
    monkeypatch.setattr(os,'open',guard(os.open))
    monkeypatch.setattr(os,'mkdir',guard(os.mkdir))
    monkeypatch.setattr(os,'stat',guard(os.stat))
    monkeypatch.setattr(os,'lstat',guard(os.lstat))
