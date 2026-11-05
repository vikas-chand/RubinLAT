import csv,sys
from primitives import *
v=json.loads((B/'outputs/v1_windows.json').read_text());cv=json.loads((B/'outputs/v4_covariance.json').read_text());prov=json.loads((B/'outputs/provenance.json').read_text())
summary={'max_sun_min_delta_deg':max(abs(x['sun_min_report_delta']) for x in v),'max_sun_mean_delta_deg':max(abs(x['sun_mean_report_delta']) for x in v),'max_moon_min_delta_deg':max(abs(x['moon_report_delta']) for x in v),'max_livetime_delta_s':max(abs(x['livetime_report_delta']) for x in v),'max_predicted_fraction_delta':max(abs(x[k]) for x in v for k in ['pred5_fraction_delta','pred15_fraction_delta'] if k in x),'max_square_fraction_delta':max(abs(x.get('square_fraction_delta',0)) for x in v),'counts_mismatches':[x['label'] for x in v if any(x.get(k,0)!=0 for k in ['count3_report_delta','obs5_delta','obs15_delta'])]}
rows=[]
for x in cv:
 iso=x['original_norms']['IsoDiffuse'];rows.append(dict(label=x['label'],isotropic=iso['value'],error=iso['error'],distance_from_floor_sigma=x['iso_distance_in_reported_sigma'],physical_covariance_correlation=x['physical_gal_iso_correlation'],refit_MINUIT_correlation=x.get('minuit_gal_iso_correlation'),refit_logL_change=x.get('refit_logL',0)-x['original_logL']))
with (B/'outputs/v4_table.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (B/'outputs/v1_table.csv').open('w') as f:
 fields=list(dict.fromkeys(k for row in v for k in row));w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(v)
late=[x for x in rows if '100_181' not in x['label']]
summary['V4']={'rows':rows,'late_within_3percent_floor':sum(x['isotropic']<=.0103 for x in late),'late_within_6percent_floor':sum(x['isotropic']<=.0106 for x in late),'late_within_40percent_floor':sum(x['isotropic']<=.014 for x in late),'late_within_1sigma_floor':sum(x['distance_from_floor_sigma']<1 for x in late),'physical_correlation_range':[min(x['physical_covariance_correlation'] for x in rows),max(x['physical_covariance_correlation'] for x in rows)]}
headers={}
for w,files in prov.items():
 for name,hdus in files.items():
  for hd in hdus:
   for k,val in hd.items():
    if not k.startswith(('DSTYP','DSVAL')):headers.setdefault(name+':'+k,set()).add(str(val))
summary['provenance_header_values']={k:sorted(v) for k,v in headers.items()}
dump('verification_summary.json',summary);print(json.dumps(summary,indent=2))
