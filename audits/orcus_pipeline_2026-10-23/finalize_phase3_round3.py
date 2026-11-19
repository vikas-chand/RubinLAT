"""Sequential local finalization after the serial real-fit harness releases its lock."""
from pathlib import Path
import hashlib,json,os,shutil,subprocess,time
A=Path(__file__).resolve().parent;ROOT=A.parents[1]
C=ROOT/'RubinLAT_data/test_tmp_phase3/round3_patch_candidate'
PY='/Users/salim/anaconda3/bin/python3'
STATUS=A/'phase3_round3_finalize.json'
def status(step,**extra):
    STATUS.write_text(json.dumps(dict(step=step,utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),**extra),indent=2)+'\n')
    print(step,extra,flush=True)
def run(command,log):
    with (A/log).open('w') as out:
        result=subprocess.run(command,cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=out,stderr=subprocess.STDOUT)
    if result.returncode:raise RuntimeError(log+' exit '+str(result.returncode))
try:
    status('waiting for serial C3 replay')
    while True:
        try:progress=json.loads((A/'phase3_round3_progress.json').read_text())
        except (FileNotFoundError,json.JSONDecodeError):time.sleep(5);continue
        if progress.get('error'):raise RuntimeError('C3 replay failed: '+progress['error'])
        if progress.get('status')=='complete':break
        time.sleep(10)
    assert all(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha for name,sha in progress['execution']['source_files'].items()),'Replay source changed before completion'
    names=['r5_autofix.py','r5_data.py','r5_runner.py','r5_safety.py','r5_state.py','r5_policy.py','tests/test_r5_round2.py','tests/test_r5_round3.py']
    status('applying separately tested final guards',files=names)
    for name in names:shutil.copyfile(C/'engine'/name,ROOT/'engine'/name)
    status('verifying disk resume, terminal rows, retention, measured costs')
    run(['/bin/zsh','-c','source /Users/salim/anaconda3/etc/profile.d/conda.sh\nconda activate threeML\npython -B audits/orcus_pipeline_2026-10-23/finish_phase3_round3.py'],'finish_phase3_round3.log')
    status('running combined final test suite')
    run([PY,'-B','-m','pytest','engine/tests','code/tests','-q','--disable-warnings','--basetemp=/private/tmp/rubinlat_round3_final_main'],'pytest_phase3_round3.txt')
    status('recording final copied-root CLI footprints')
    run([PY,'-B',str(A/'footprint_phase3_round3.py')],'footprint_phase3_round3_final.log')
    status('refreshing final report')
    run([PY,'-B',str(A/'summarize_phase3_round3.py')],'summarize_phase3_round3_final.log')
    assert (A/'REPORT_phase3.md').read_text().startswith('VERDICT: BUILT;')
    status('complete')
except BaseException as exc:
    status('failed',error=repr(exc));raise
