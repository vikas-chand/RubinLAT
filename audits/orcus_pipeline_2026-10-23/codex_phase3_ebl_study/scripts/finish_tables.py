from pathlib import Path
import json,csv,hashlib,collections,math
S=Path(__file__).resolve().parents[1];O=S/'outputs'
def load(n):return json.loads((O/n).read_text())
def save(n,d):(O/n).write_text(json.dumps(d,indent=2)+'\n')
def csvout(n,rows):
 with (O/n).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
response={(r['window'],r['model'],r['gamma'],r['z']):r for r in load('response_and_bias.json')}
rows=[]
for r in load('full_likelihood_grid.json'):
 t=response[(r['window'],r['model'],r['gamma'],r['z'])];p=t['observed_photon_fraction'];e=t['observed_energy_fraction'];b=r['unabsorbed'];a=r['absorbed']
 rows.append(dict(window=r['window'],model=r['model'],gamma=r['gamma'],z=r['z'],count_loss=t['count_loss'],intrinsic_flux_bias=1-r['ignored_to_intrinsic_flux'],intrinsic_UL_bias=1-r['ignored_to_intrinsic_UL'],observed_photon_flux_bias=r['ignored_to_intrinsic_flux']/p-1,observed_photon_UL_bias=r['ignored_to_intrinsic_UL']/p-1,observed_energy_flux_bias=r['ignored_to_intrinsic_flux']/e-1,observed_energy_UL_bias=r['ignored_to_intrinsic_UL']/e-1,stat_fraction_fixed_gamma=(b['q_hi68']-b['q_lo68'])/(2*b['q']),unabsorbed_loglike=b['loglike'],absorbed_loglike=a['loglike'],intrinsic_flux_absorbed_fit=a['q']*1e-7,intrinsic_UL_absorbed_fit=a['q_ul95_profile']*1e-7))
csvout('full_likelihood_bias.csv',rows);save('full_likelihood_bias.json',rows)
summary=[]
for key in ['short','medium']:
 for model in ['dominguez','gilmore']:
  rr=[r for r in rows if r['window']==key and r['model']==model];g2=next(r for r in rr if r['gamma']==2 and r['z']==4)
  summary.append(dict(window=key,model=model,all_indices_max_intrinsic_flux_bias=max(r['intrinsic_flux_bias'] for r in rr),all_indices_max_intrinsic_UL_bias=max(r['intrinsic_UL_bias'] for r in rr),gamma2_z4=g2))
fitcost={}
for p in O.glob('likelihood_timing_*.json'):
 d=json.loads(p.read_text());d['model_fit_cases']=d['counts']['scalar_fits']-d['counts']['free_index_fits'];fitcost[p.name]=d
save('costs.json',dict(runs=fitcost,total_fit_cases=sum(d['model_fit_cases'] for d in fitcost.values()),total_recorded_process_seconds=sum(d['wall_seconds'] for d in fitcost.values()),retained_fit_cases=sum(fitcost[n]['model_fit_cases'] for n in ['likelihood_timing_short_medium_catalog.json','likelihood_timing_refit_grid.json','likelihood_timing_final_checks.json']),note='Includes repeats and validation; source-only response projections are not data fits. Some recorded process time includes lock waits. Add about 10 s for spectral-grid/probe evaluations. All below 90 min.'))
save('headline_results.json',summary)
for r in summary:print(r['window'],r['model'],{k:v for k,v in r['gamma2_z4'].items() if 'bias' in k or k=='count_loss'})
