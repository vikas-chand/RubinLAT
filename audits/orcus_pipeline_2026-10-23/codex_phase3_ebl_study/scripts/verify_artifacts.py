from pathlib import Path
import json,hashlib,ast,re,datetime
import numpy as np
S=Path(__file__).resolve().parents[1];W=S.parents[2];O=S/'outputs'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def load(n):return json.loads((O/n).read_text())
base=load('baseline.json');protected=load('protected_before.json');windows=load('windows.json')
r=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),ledger_sha256=sha(W/'RubinLAT_data/state/ledger.sqlite3'),ledger_expected=base['ledger'],protected={p:dict(before=h,after=sha(W/p),unchanged=h==sha(W/p)) for p,h in protected.items()},source_input_changes=[],scratch_input_changes=[])
for key,cfg in windows.items():
 for name,entry in cfg['manifest'].items():
  if sha(Path(entry['source']))!=entry['sha256']:r['source_input_changes'].append(entry['source'])
  if sha(Path(cfg['run'])/name)!=entry['sha256']:r['scratch_input_changes'].append(key+'/'+name)
r['ledger_unchanged']=r['ledger_sha256']==r['ledger_expected'];r['all_nine_protected_unchanged']=len(protected)==9 and all(x['unchanged'] for x in r['protected'].values())
assert r['ledger_unchanged'] and r['all_nine_protected_unchanged'] and not r['source_input_changes']
checks={}
for p in (S/'scripts').glob('*.py'):ast.parse(p.read_text())
checks['python_scripts_parse']=True
census=load('live_redshifts.json');assert len(census)==48 and sum(x['redshift'] is not None for x in census)==1
checks['live_census']=True
rows=load('full_likelihood_grid.json');assert len(rows)==160
assert all(x['absorbed']['success'] and x['unabsorbed']['success'] for x in rows)
checks['160_full_likelihood_grid_cases_converged']=True
resp=load('response_and_bias.json');assert len(resp)==160 and all(0<=x['count_loss']<1 and 0<x['observed_photon_fraction']<=1.00000001 for x in resp)
checks['response_and_transmission_bounds']=True
points={key:load(key+'_spectrum_points.json') for key in windows}
assert {k:len(v) for k,v in points.items()}=={'short':10,'medium':8,'catalog':8}
assert sum(x['limit'] for v in points.values() for x in v)==1
for key,vals in points.items():
 assert abs(vals[0]['emin_MeV']-100)<.001 and abs(vals[-1]['emax_MeV']-1e5)<.01
 assert all(abs(a['emax_MeV']-b['emin_MeV'])<.001 for a,b in zip(vals[:-1],vals[1:]))
 assert all(v['TS']>=0 and v['q_ul95_profile']>v['q'] for v in vals)
checks['26_contiguous_likelihood_bins']=True
u=points['catalog'][-1];assert u['bayesian_diagnostics']['peak_fitstatus']==0 and abs(u['bayesian_q_calc_int']/u['bayesian_q_independent']-1)<.001
checks['bayesian_UL_independent_quadrature_within_0p1pct']=True
free=[]
for key in windows:
 free.append(load(key+'_baseline.json'))
 free.extend(x['free'] for x in load(key+'_actual_refits.json')['absorbed'])
free.extend(x['free'] for x in load('gilmore_free_refits.json'));free.append(load('short_own_redshift_fit.json')['free'])
checks['all_free_index_optimizers_converged']=all(x['free_success'] for x in free)
if not checks['all_free_index_optimizers_converged']:print('FREE_FAILURES',[x for x in free if not x['free_success']])
(O/'preservation.json').write_text(json.dumps(r,indent=2)+'\n')
for p in [S/'EBL_STUDY.md',O/'METHODS.md']:
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  assert (p.parent/target.split('#')[0]).exists(),(p,target)
checks['report_links_resolve']=True
assert len((S/'EBL_STUDY.md').read_text().split())<1150
checks['report_about_two_pages']=True
r['checks']=checks
(O/'preservation.json').write_text(json.dumps(r,indent=2)+'\n')
versions={}
for p in Path('/Users/salim/anaconda3/envs/threeML/conda-meta').glob('fermitools*.json'):
 d=json.loads(p.read_text());versions[p.name]={k:d.get(k) for k in ['name','version','build']}
(O/'environment.json').write_text(json.dumps(dict(fermitools=versions,ebltable_version=load('ebltable_grid.json')['version'],fermitools_python='/Users/salim/anaconda3/envs/threeML/bin/python',independent_python='/Users/salim/anaconda3/bin/python3'),indent=2)+'\n')
manifest={str(p.relative_to(S)):sha(p) for directory in ['scripts','figures','outputs'] for p in (S/directory).glob('**/*') if p.is_file() and p.suffix in ['.py','.sh','.md','.json','.csv','.pdf','.png'] and not any(x in p.parts for x in ['superseded_zero_norm','mplconfig','pfiles','tmp','numba_cache','windows']) and p.name!='artifact_manifest.json'}
manifest['EBL_STUDY.md']=sha(S/'EBL_STUDY.md')
(O/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
assert all(checks.values())
(S/'WORK_STATE.txt').write_text('COMPLETE: E1-E5 and E3b delivered in EBL_STUDY.md.\nAll writes confined to this study; no source/test/report/live edits, network, commits, or full test suite.\nLive ledger sha matches d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8; nine protected files and source input files unchanged.\n319 model-fit cases including repeats/validation; 251 retained plus one Bayesian UL optimizer call; about 9.5 min recorded Fermitools wall time.\n26 fine likelihood bins and both figures completed and visually reviewed. All numerical/artifact checks pass.\nLimits: 3C273 z=0.158 and observed catalog-spectrum provenance not independently verified locally; no threshold extrapolation past z=4.\nReproduce with scripts/RERUN.sh. Detailed raw outputs, numerical caveats, costs and manifest under outputs/.\n')
print(json.dumps({k:v for k,v in r.items() if k!='protected'},indent=2));print('Manifest entries',len(manifest))
