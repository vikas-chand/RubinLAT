from pathlib import Path
import json,hashlib,datetime,csv
V=Path(__file__).resolve().parents[1];O=V/'outputs';S=V.parent/'ebl_study';W=V.parents[2]
def save(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
finding=dict(id='EBL-V1',severity='low',blocking=False,claim='The first-line 5% flux threshold is stated without its photon-flux and two-window scope.',evidence='EBL_STUDY.md:1 says "not reached through 4 (SHORT)" and "not reached through 4 (MEDIUM)". Lines 3, 22 and 29 correctly qualify photon flux, two saved windows, five tested indices and two models; those qualifications should travel with the headline. Independent grid maxima are 1.509/1.514% SHORT and 3.832/3.695% MEDIUM photon flux/profile UL, while physical energy-flux loss crosses 5% at z=1.17594/0.83812.',file_line='RubinLAT_data/test_tmp_phase3/ebl_study/EBL_STUDY.md:1',evidence_files=['outputs/numerical_summary.json','outputs/native_python_tables_thresholds.json'],recommendation='Say: photon-flux/profile-UL bias <5% at the tested z<=4, for these two saved windows and tested Gamma values. Do not imply a recipe-wide or universal redshift bound.')
save(V/'findings.json',dict(verdict='CONFIRMED_WITH_FINDINGS',findings_count=1,blocking_count=0,findings=[finding]))
# Pin the actually consumed copied inputs; no live SQLite is opened.
cfg=json.loads((S/'outputs/windows.json').read_text());manifest={}
for k,c in cfg.items():
 for name,v in c['manifest'].items():
  p=O/'windows'/k/name;h=hashlib.sha256(p.read_bytes()).hexdigest();assert h==v['sha256'];manifest[str(p.relative_to(V))]=dict(sha256=h,source=str(S/'outputs/windows'/k/name),matches_saved_original=True)
save(O/'input_manifest.json',manifest)
# Concise z=1,2,4 validation table in percent; all 160 grid cases remain in CSV/JSON.
grid=json.loads((O/'likelihood_grid_independent.json').read_text());rows=[r for r in grid if r['gamma']==2 and r['z'] in [1,2,4]]
lines=['# Independent Gamma=2 bias check','', 'All entries are percent. Raw-table interpolation in log energy/linear redshift accounts for the small deviations from Fermitools. Flux and UL columns are positive intrinsic underestimates.','', '| Window | Model | z | Counts lost | Photon flux bias | Profile UL bias |','|---|---|---:|---:|---:|---:|']
for r in rows:lines.append('| '+r['window']+' | '+r['model']+' | '+str(r['z'])+' | '+' | '.join(f"{100*r[k]:.4f}" for k in ['count_loss','intrinsic_flux_underestimate','intrinsic_UL_underestimate'])+' |')
(O/'bias_check_table.md').write_text('\n'.join(lines)+'\n')
# Collect scientific numerical acceptance checks without silently grading unrelated work.
fine=json.loads((O/'fine_bins_independent.json').read_text());summary=json.loads((O/'numerical_summary.json').read_text());pres=json.loads((O/'preservation_after.json').read_text());fig=json.loads((O/'figure_pixel_check.json').read_text());census=json.loads((O/'census.json').read_text());rec=json.loads((O/'redshift_reconciliation_probe.json').read_text())
checks=dict(grid_cases=len(grid),grid_max_bias_difference_pp=summary['grid_max_errors_percentage_points'],fine_bin_counts={k:len(v['bins']) for k,v in fine.items()},minimum_predicted_merged_counts=min(r['predicted_for_merge'] for v in fine.values() for r in v['bins']),PNG_max_pixel_error=fig['maximum_pixel_error'],live_active=census['total'],live_with_redshift=len(census['with_redshift']),redshift_changes_snapshot_not_anchor=rec['snapshot_hash_changed'] and not rec['redshift_changed_anchor'],preservation_unchanged=not pres['changed'])
assert len(grid)==160 and max(summary['grid_max_errors_percentage_points'].values())<.01
assert checks['fine_bin_counts']=={'short':10,'medium':8,'catalog':8} and checks['minimum_predicted_merged_counts']>=3
assert checks['PNG_max_pixel_error']<2 and checks['live_active']==48 and checks['live_with_redshift']==1 and checks['redshift_changes_snapshot_not_anchor']
assert checks['preservation_unchanged'] and pres['live_ledger_sha']=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8'
save(O/'acceptance_checks.json',checks)
print(checks)
