import os,sys,pathlib,subprocess,json
B=pathlib.Path(__file__).resolve().parents[1];env=os.environ.copy();env['PYTHONPATH']=str(B/'scripts');env['PYTEST_DISABLE_PLUGIN_AUTOLOAD']='1'
names=['test_merge_end_to_end_and_applied_dedup','test_manual_approval_runs_verifier','test_supervisor_to_agent_to_restart_to_result','test_rejected_items_are_not_requeued_by_a_later_fix']
cmd=[sys.executable,'-B','-m','pytest',*[f'engine/tests/test_autofix.py::{n}' for n in names],'-q','--tb=short','-p','no:cacheprovider','-p','no_commit_fixture','--basetemp',str(B/'scratch/commit_dependent')]
with (B/'outputs/pytest_commit_dependent.log').open('w') as f:r=subprocess.run(cmd,cwd=B/'scratch/current',env=env,stdout=f,stderr=subprocess.STDOUT)
(B/'outputs/commit_dependent_command.json').write_text(json.dumps(dict(command=cmd,returncode=r.returncode),indent=2))
