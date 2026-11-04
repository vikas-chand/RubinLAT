import os,sys,subprocess,pathlib,json
B=pathlib.Path(__file__).resolve().parents[1];env=os.environ.copy();env['PYTHONPATH']=str(B/'scripts');env['PYTEST_DISABLE_PLUGIN_AUTOLOAD']='1';env['GIT_OPTIONAL_LOCKS']='0'
rr=[]
for label,root,paths,cat in [('m1_current','current',['engine/tests/test_r5_round9.py'],None),('m1_round8','round8',['engine/tests/test_r5_round9.py'],None),('fixture_reuse_unset','current',['engine/tests','code/tests'],None),('fixture_reuse_set','current',['engine/tests','code/tests'],'/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit')]:
 if cat:env['RUBINLAT_FGL']=cat
 else:env.pop('RUBINLAT_FGL',None)
 cmd=[sys.executable,'-B','-m','pytest',*paths,'-q','--tb=short','-p','no:cacheprovider','-p','no_commit_fixture','--basetemp',str(B/'scratch'/label)]
 with (B/'outputs'/f'pytest_{label}.log').open('w') as f:r=subprocess.run(cmd,cwd=B/'scratch'/root,env=env,stdout=f,stderr=subprocess.STDOUT)
 rr.append(dict(label=label,returncode=r.returncode,command=cmd));(B/'outputs/supplemental_tests.json').write_text(json.dumps(rr,indent=2));print(label,r.returncode,flush=True)
