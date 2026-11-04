from pathlib import Path
import json,collections
V=Path(__file__).resolve().parents[1]
a=json.loads((V/'identity_round11.json').read_text());b=json.loads((V/'identity_round12.json').read_text())
ids={str(i) for i in b['waiting_ids']};assert len(ids)==1292
out=dict(total_rows=b['checkpoints'],pending_checkpoints=len(ids),other_rows=b['checkpoints']-len(ids),round11_round12_final_plans_identical=a['final_plans']==b['final_plans'],original_plans_identical=a['original_plans']==b['original_plans'],round12_reconcile_changes=len(b['reconcile_deltas']),round12_code_refresh_reruns=b['refresh_scheduled'],nonplan_deltas=len(b['nonplan_deltas']),claimed=b['claimed'],fetch_boundary_stops=b['fetch_stops'],plan_changes_on_claim=b['plan_changed_on_claim'],unchanged_other_rows=all(b['original_plans'][i]==b['final_plans'][i] for i in b['original_plans'] if i not in ids),identities={r['label']:{k:r['stamp'][k] for k in ('dep_set_sha','runtime_sha','environment_sha256')} for r in (a,b)},code_files_changed=[k for k in a['stamp']['source_files'].keys()&b['stamp']['source_files'].keys() if a['stamp']['source_files'][k]!=b['stamp']['source_files'][k]],code_files_new=sorted(b['stamp']['source_files'].keys()-a['stamp']['source_files'].keys()),counts_by_recipe={})
for role in ('bin','cum'):
 counter=collections.Counter(p['windows'][role]['recipe']['name'] for i,p in b['original_plans'].items() if i in ids)
 changed=collections.Counter(c['recipes'][role]['before']['name'] for c in b['changes'] if str(c['id']) in ids and role in c['recipes'])
 out['counts_by_recipe'][role]={name:dict(checkpoints=n,settings_updated_on_claim=changed[name],r12_specific_plan_changes=sum(a['final_plans'][i]!=b['final_plans'][i] for i,p in b['original_plans'].items() if i in ids and p['windows'][role]['recipe']['name']==name),reruns=0,invalidated=0) for name,n in counter.items()}
assert out['round11_round12_final_plans_identical'] and out['claimed']==1292 and out['unchanged_other_rows']
(V/'identity_summary.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
