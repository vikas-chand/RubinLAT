import sys,json,subprocess,shutil
from pathlib import Path
from run_suites import environment
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=W/'RubinLAT_data/test_tmp_phase3/round12_replay'
old=V/'phase3_round11';shutil.copyfile(W/'engine/tests/test_fssc_probe.py',old/'engine/tests/test_fssc_probe.py')
def run(repo,label,tests):
 env=environment(label,repo=repo)
 with (V/label/'tests.log').open('w') as f:
  rc=subprocess.call(['/Users/salim/anaconda3/bin/python','-B','-m','pytest',*tests,'-q','-p','no:cacheprovider',f'--basetemp={V}/{label}/pytest_tmp',f'--junitxml={V}/{label}/junit.xml'],cwd=repo,env=env,stdout=f,stderr=subprocess.STDOUT)
 return rc
rc=run(old,'negative_round11',['engine/tests/test_fssc_probe.py'])
# Exact proposed source tree, with only the explicitly documented external FITS prerequisite.
candidate=V/'candidate_commit';candidate.mkdir(exist_ok=True)
tracked=[n.decode() for n in subprocess.check_output(['git','--no-optional-locks','ls-files','-z'],cwd=W).split(b'\0') if n]
core=(R/'core_paths.txt').read_text().splitlines();fixtures=[f['path'] for f in json.loads((R/'external_fixture_manifest.json').read_text())]
for n in set(tracked+core+fixtures):
 p=candidate/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(W/n,p)
shutil.copyfile(V/'ignore_patch/.gitignore',candidate/'.gitignore')
rc2=run(candidate,'candidate_tests',['engine/tests/test_r5.py::test_plist_guard','engine/tests/test_r5_round6.py::test_R5_1_plist_catalog_explicit'])
out=dict(round11_probe_tests_exit=rc,candidate_tests_exit=rc2,candidate_files=len(set(tracked+core+fixtures)),external_fixture_files=fixtures,omitted_plist='ops/org.rubinlat.daemon.plist',plist_present=(candidate/'ops/org.rubinlat.daemon.plist').exists())
(V/'negative_candidate_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
