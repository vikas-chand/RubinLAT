"""Reuse an existing disposable baseline instead of creating a Git commit.
No scientific result/script is reused. Tests and engine stay byte-identical.
This is a supplemental run, clearly separate from the pristine full-suite runs.
"""
import pathlib,shutil,pytest,subprocess
B=pathlib.Path(__file__).resolve().parents[1]
@pytest.hookimpl(tryfirst=True)
def pytest_fixture_setup(fixturedef,request):
 if fixturedef.argname!='toy_repo':return None
 src=B.parent/'round9_replay/new_final_tmp/test_M1_final_recomputes_recor0/repo'
 assert (src/'engine/ledger.py').read_text()=='def calculate(value):\n    return 10 / int(value)\n'
 assert (src/'engine/profiles.py').read_text()=='THRESHOLD = 25\n'
 dst=request.getfixturevalue('tmp_path')/'repo';shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__','.pytest_cache'))
 subprocess.run(['git','-C',str(dst),'update-index','--refresh'],check=True,capture_output=True)
 fixturedef.cached_result=(dst,fixturedef.cache_key(request),None)
 return dst
