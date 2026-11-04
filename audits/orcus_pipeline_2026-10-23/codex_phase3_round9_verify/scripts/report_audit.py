"""Trace all numeric Round-9 paragraphs/tables; arithmetic distinct from replay."""
import re,decimal,math
from scipy.integrate import quad
from primitives import *
P=json.loads((R/'science_progress.json').read_text());measure={e['case']['label']:e for e in P['windows']};V=json.loads((B/'outputs/v1_part_b.json').read_text())
lines=(W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md').read_text().splitlines();checks=[];mismatch=[]
num=re.compile(r'(?<![A-Za-z_])[-−]?\d+(?:\.\d*)?(?:e[-+]?\d+)?')
def compare(line,text,values,artifact):
 toks=num.findall(text);assert len(toks)==len(values),(line,toks,values)
 for token,v in zip(toks,values):
  token=token.replace('−','-');d=decimal.Decimal(token);tolerance=float(decimal.Decimal(10)**d.as_tuple().exponent)/2+abs(v)*1e-12
  ok=abs(float(d)-v)<=tolerance
  row=dict(line=line,printed=token,artifact_value=v,tolerance=tolerance,status='match' if ok else 'mismatch',artifact=artifact);checks.append(row)
  if not ok:mismatch.append(row)
for ln,line in enumerate(lines,1):
 if not 1252<=ln<=1429 or not line.startswith('|'):continue
 cols=[x.strip() for x in line.strip('|').split('|')]
 if 1277<=ln<=1290:
  label=cols[0].split('/')[0].strip();e=measure[label];n=e['numbers'];roi=e['roi']['apertures'];expect=[e['case']['start'],n['sun_min_deg'],n['sun_mean_deg'],n['moon_min_deg']]
  for r in ['15','5']:expect.extend([roi[r]['predicted'],roi[r]['observed'],roi[r]['pred_over_obs']])
  compare(ln,cols[0].split('/')[1]+' '+' '.join(cols[1:]),expect,'science_progress.json/windows/'+label)
 elif 1294<=ln<=1307:
  e=measure[cols[0]];n=e['numbers'];d=e['diffuse'];compare(ln,' '.join(cols[1:6]),[d['two_dlogL'],d['norms']['GalDiffuse']['value'],d['norms']['IsoDiffuse']['value'],n['TS_g2'],n['photon_flux'],n['ul95_profile']],'science_progress.json/windows/'+cols[0])
 elif 1331<=ln<=1342:
  pair,group=cols[0].split('/');label=f'B_{group.strip()}_{pair.strip()}';e=measure[label];n=e['numbers'];compare(ln,' '.join(cols[1:7]),[e['case']['start'],n['sun_min_deg'],n['sun_mean_deg'],n['TS_g2'],n['photon_flux'],n['ul95_profile'],n['livetime']],'science_progress.json/windows/'+label)
 elif 1346<=ln<=1353:
  s=V['stats'][cols[0]][cols[1]];compare(ln,' '.join(cols[2:]),[s[k] for k in ['mean','sd','max']],'independently recomputed v1_part_b.json')
 elif 1373<=ln<=1375:
  e=json.loads((R/'hand_checked_epochs.json').read_text())['epochs'][ln-1373];compare(ln,' '.join(cols),[e[k] for k in ['jd_tt','reference_longitude_deg','reference_latitude_deg','reference_distance_km','expected_spacecraft_sep_deg','astropy_sep_deg','parallax_shift_deg']],'hand_checked_epochs.json/epochs/'+str(ln-1373))
timing=[len(P['windows']),len(P['kernel_calls']),sum(bool(c['free_index']) for c in P['kernel_calls']),len(P['nuisance_calls']),len(P['kernel_calls'])+len(P['nuisance_calls']),sum(c['kernel_calls']+c['diffuse_fits'] for c in P['failed_attempts']),len(P['failed_attempts']),sum(c.get('interrupted_tools',0) for c in P['failed_attempts']),math.fsum(w['fit_preparation_wall_seconds'] for w in P['windows']),math.fsum(w['wall_seconds'] for w in P['kernel_calls']),math.fsum(w['wall_seconds'] for w in P['nuisance_calls']),math.fsum(w['wall_seconds'] for w in P['windows']),P['driver_wall_seconds']]
for ln,val in zip(range(1392,1405),timing):
 cell=lines[ln-1].strip('|').split('|')[1]
 if ln==1392:compare(ln,cell,[val,14,12],'science_progress.json counts')
 else:compare(ln,cell,[val],'science_progress.json raw timing/call sums')
foot=json.loads((R/'footprint.json').read_text())['commands'];footout={k:{'blocked_HTTP':len(v['network_calls']),'exit':v['exit_code'],'created':v['created'],'modified':v['modified'],'deleted':v['deleted']} for k,v in foot.items()}
for ln,key in zip(range(1414,1417),foot):compare(ln,' '.join(lines[ln-1].strip('|').split('|')[-2:]),[len(foot[key]['network_calls']),foot[key]['exit_code']],'footprint.json/commands/'+key)
# Independent cap intersection integral, avoiding the selector's numerical grid.
d=float(separation(RA,DEC,186.609,8.394));r=np.radians(15);delta=np.radians(d)
def missing(theta):
 z=(np.cos(r)-np.cos(theta)*np.cos(delta))/(np.sin(theta)*np.sin(delta))
 return (2*np.pi-2*np.arccos(np.clip(z,-1,1)))*np.sin(theta)
fraction=quad(missing,r-delta,r,epsabs=1e-13)[0]/(2*np.pi*(1-np.cos(r)))
with fits.open(CAT) as h:c=h[1].data.copy()
cs=separation(c['RAJ2000'],c['DEJ2000']);median=float(np.median(c['Flux1000']))
position=dict(offset=d,closest=float(cs.min()),closest_name=str(c['Source_Name'][cs.argmin()]),bright_closest=float(cs[c['Flux1000']>median].min()),median_flux=median,outside_fraction=fraction)
A=[e for e in P['windows'] if e['case']['part']=='A'];refs=[e for e in A if e['numbers']['sun_min_deg']>100];late=[e for e in A if e not in refs]
metrics={'ratio15':lambda e:e['roi']['apertures']['15']['pred_over_obs'],'ratio5':lambda e:e['roi']['apertures']['5']['pred_over_obs'],'two_dlogL':lambda e:e['diffuse']['two_dlogL'],'gal':lambda e:e['diffuse']['norms']['GalDiffuse']['value'],'iso':lambda e:e['diffuse']['norms']['IsoDiffuse']['value'],'TS':lambda e:e['numbers']['TS_g2'],'flux':lambda e:e['numbers']['photon_flux'],'UL95':lambda e:e['numbers']['ul95_profile']}
ranges={}
for k,f in metrics.items():
 lo,hi=min(map(f,refs)),max(map(f,refs));ranges[k]=dict(reference=[lo,hi],late=[min(map(f,late)),max(map(f,late))],late_below=sum(f(e)<lo for e in late),late_above=sum(f(e)>hi for e in late))
cross=np.load(R/'moon_ephemeris_crosscheck.npz');cross_desc={k:dict(shape=cross[k].shape,min=float(cross[k].min()),max=float(cross[k].max()),median=float(np.median(cross[k]))) for k in cross.files if np.issubdtype(cross[k].dtype,np.number)}
trace=[]
for ln in range(1252,len(lines)+1):
 line=lines[ln-1];clean=re.sub(r'\]\([^)]*\)',']',line)
 if not re.search(r'\d',clean):continue
 if ln<=1260:art=['pytest_final.txt','pytest_new_final.txt','pytest_negative_round8.txt','source_changes.diff','outputs/test_runs.json','outputs/supplemental_tests.json'];assessment='Historical log supported; current pristine runs restricted by no-commit rule; supplemental 26-case test and negative control reproduce.'
 elif ln<=1267:art=['position.json','windows.json','select_windows.py (read only)','outputs/report_audit.json#independent_position'];assessment='Selection constants/receipt; independent spherical geometry agrees within displayed precision except catalogue float rounding at ~4e-6 deg.'
 elif ln<=1273:art=['science_progress.json/window plan and commands','artifact_validation.json','outputs/v1_windows.json'];assessment='Dimensions/cuts from recipes and FITS; independent manual STG 13x13 counts. Original 9x9 error is artifact-traced, not recomputed using its primitive.'
 elif ln<=1313:art=['science_progress.json/windows','outputs/v1_windows.json'];assessment='All numeric table cells checked against raw artifact; independent numerical checks in V1.'
 elif ln<=1325:art=['science_progress.json/windows','outputs/report_audit.json#independent_ranges','outputs/v2_lightcurve.json'];assessment='Descriptive ranges reproduce. No causal Sun threshold established; date/source confounding addressed by verifier.'
 elif ln<=1361:art=['science_progress.json/windows','outputs/v1_part_b.json'];assessment='Arithmetic reproduces; exact 48/64 sign-flip tail gives p=.75; 16.4082% is group contrast, not causal solar degradation.'
 elif ln<=1377:art=['engine/r5_moon.py','engine/tests/test_r5_round9.py','moon_ephemeris_crosscheck.npz','hand_checked_epochs.json','outputs/v3_code_review.json'];assessment='Implementation/epoch values traced, warning fixture tested. Current independent Moon primitive is local DE405, not this reference.'
 elif ln<=1386:art=['archive_moon_rows.npz','outputs/v1_archive.json'];assessment='Archive minimum independently confirmed to <.001 deg; zero close-Moon pairs follows.'
 elif ln<=1406:art=['science_progress.json','final_source_before_fits.json','failed_aux_attempt/','failed_capacity_attempt/','resume_validation.json'];assessment='Raw call/timing sums independently aggregated; historical session/padding facts are log provenance, not new scientific measurements.'
 elif ln<=1418:art=['footprint.json'];assessment='Every command outcome/HTTP count traced to stored footprint; not rerun (V5 requests report audit).'
 elif ln<=1425:art=['engine/r5_policy.py','outputs/v2_lightcurve.json'];assessment='25deg remains unchanged; "Sun threshold: measured" overstates what the confounded experiment establishes.'
 else:art=['invariants.json','baseline.json','outputs/preservation.json'];assessment='Historical preservation numbers traced to receipt; verifier separately checks its baseline unchanged.'
 trace.append(dict(report_line=ln,numeric_tokens=num.findall(clean),claim=clean,artifacts=art,assessment=assessment))
dump('report_audit.json',dict(table_checks=checks,mismatches=mismatch,line_trace=trace,independent_position=position,independent_ranges=ranges,moon_crosscheck_array_statistics=cross_desc,independent_fit_timing_values=timing,footprints=footout))
print('table cells',len(checks),'mismatches',mismatch,'position',position,'numeric lines',len(trace))
