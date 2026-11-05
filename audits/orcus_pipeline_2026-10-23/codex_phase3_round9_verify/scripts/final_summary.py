import csv,datetime
from primitives import *
lc=json.loads((B/'outputs/v2_lightcurve.json').read_text());spl=json.loads((B/'outputs/v2_splits.json').read_text());v=json.loads((B/'outputs/v1_windows.json').read_text());sector=json.loads((B/'outputs/spatial_sectors.json').read_text());ap=json.loads((B/'outputs/source_apertures.json').read_text())
vs={x['label']:x for x in v}
for x in spl:x['full_sun_span_deg']=vs[x['label']]['sun_max']-vs[x['label']]['sun_min']
sources_out=[dict(assoc=x['assoc'],name=x['name'],ratio=x['1000']['ratio'],error=x['1000']['ratio_error'],p=x['1000']['constant_rate_conditional_p'],N=[x['1000']['n_before'],x['1000']['n_after']],complete=x['1000']['complete_aperture']) for x in lc['sources']]
for r in ap:
 r['archive_centre_separation']=float(separation(r['ra'],r['dec'],186.609,8.394));r['aperture1_fully_covered']=r['archive_centre_separation']+1<=15;r['aperture3_fully_covered']=r['archive_centre_separation']+3<=15
 for rad in [1,3]:r[f'pred{rad}_over_obs100']=r[f'pred{rad}_100']/r[f'counts{rad}_100'] if r[f'counts{rad}_100'] else None
with (B/'outputs/source_apertures.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=list(ap[0]));w.writeheader();w.writerows(ap)
with (B/'outputs/within_window_splits.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['window','full_sun_span_deg','half_sun_span_deg','closer_farther_rate_ratio','counting_error']);w.writerows((x['label'],x['full_sun_span_deg'],x['sun_difference'],x['near_far_ratio'],x['error']) for x in sorted(spl,key=lambda x:-x['full_sun_span_deg']))
out=dict(inner=lc['inner'],annulus=lc['annulus'],annulus_center_sensitivity=lc['annulus_with_center_exposure_sensitivity'],masked_inner=lc['inner_excluding_variable_source_3deg_circles'],sources=sources_out,largest_sun_splits=sorted(spl,key=lambda x:-x['full_sun_span_deg'])[:5],june_sectors=[r for r in sector if r['label']=='A_70_100_1'],fermitools_seconds=sum(x['seconds'] for x in json.loads((B/'outputs/fermi_lc_calls.json').read_text()))+sum(x['wall_seconds'] for x in json.loads((B/'outputs/v4_covariance.json').read_text())))
dump('final_numbers.json',out);print(json.dumps(out,indent=2))
