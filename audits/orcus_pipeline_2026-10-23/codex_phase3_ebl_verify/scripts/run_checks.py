from independent_likelihood import *
import csv,hashlib
from scipy.optimize import minimize_scalar
from astropy.io import fits

def save(name,x):(O/name).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def freefit(x,z=0,model='dominguez'):
 opt=minimize_scalar(lambda g:-fit(x.llparts(g,z,model))[0]['loglike'],bounds=(1.1,4.8),method='bounded',options={'xatol':1e-7})
 r=fit(x.llparts(float(opt.x),z,model))[0];r['gamma']=float(opt.x);return r
models={k:(Short() if k=='short' else Binned(k)) for k in ['short','medium','catalog']}
old=json.loads((S/'full_likelihood_grid.json').read_text());grid=[];checks={};fine={};bases={};counts={}
for key,x in models.items():
 (V/'WORK_STATE.txt').write_text('RUNNING: own Poisson and fine-bin verification for '+key+'\nRaw-table horizons/thresholds and independent live census complete.\nInstrument/background response extracted under live lock; no Fermitools fits or EBL evaluations.\nNo network, source/study changes, or commits. All writes under ebl_verify.\n')
 base=freefit(x);bases[key]=base;print('BASE',key,base,flush=True)
 if key!='catalog':
  for gamma in sorted(set(r['gamma'] for r in old)):
   plain=fit(x.llparts(gamma))[0];n0=x.llparts(gamma)[3]
   for model in ['dominguez','gilmore']:
    for z in [.03,.1,.3,.5,1.,2.,3.,4.]:
     parts=x.llparts(gamma,z,model);r=fit(parts)[0];p,q=Table(model).fractions(gamma,z);ref=next(a for a in old if a['window']==key and a['gamma']==gamma and a['model']==model and a['z']==z)
     out=dict(window=key,gamma=gamma,model=model,z=z,count_loss=1-parts[3]/n0,intrinsic_flux_underestimate=1-plain['q']/r['q'],intrinsic_UL_underestimate=1-plain['q_ul95_profile']/r['q_ul95_profile'],observed_photon_overestimate=plain['q']/(r['q']*p)-1,observed_energy_overestimate=plain['q']/(r['q']*q)-1,q=r['q'],q_ul95=r['q_ul95_profile'],study_flux_underestimate=1-ref['ignored_to_intrinsic_flux'],study_UL_underestimate=1-ref['ignored_to_intrinsic_UL'])
     grid.append(out)
  save('likelihood_grid_independent.json',grid)
 # Own binning from own broadband fit and response.
 cand=np.geomspace(100,1e5,13) if key=='short' else x.e[::2]
 pred=[base['q']*x.llparts(base['gamma'],lo=a,hi=b)[3] for a,b in zip(cand[:-1],cand[1:])]
 bins=[];hi=float(cand[-1]);acc=0
 for j in range(11,-1,-1):
  acc+=pred[j]
  if acc>=3 or j==0:bins.append((float(cand[j]),hi,float(acc)));hi=float(cand[j]);acc=0
 bins=bins[::-1];pts=json.loads((S/(key+'_spectrum_points.json')).read_text());fr=[]
 # Keep study fixed index for point-by-point numerical comparison, independently validate the optimum above.
 for a,b,npred in bins:
  oldpt=next(v for v in pts if np.isclose(v['emin_MeV'],a,rtol=1e-5));g=oldpt['gamma'];r,ll=fit(x.llparts(g,lo=a,hi=b));mid=np.sqrt(a*b);conv=float(spectrum(mid,g)*mid**2*1.602176634e-6)
  row=dict(emin=a,emax=b,predicted_for_merge=npred,study_merge=oldpt['expected_source_for_merging'],own=r,study={k:oldpt[k] for k in ['q','TS','q_ul95_profile','q_lo68','q_hi68','e2dnde','limit']},e2dnde=r['q']*conv,conversion_relative_error=conv/(oldpt['e2dnde_ul95']/oldpt['q_ul95_profile'])-1)
  if r['TS']<4:
   peak=r['loglike'];h=max(10,r['q_ul95_profile']*20);den=quad(lambda t:np.exp(ll(t)-peak),0,h,epsabs=1e-10)[0];ul=brentq(lambda a:quad(lambda t:np.exp(ll(t)-peak),0,a,epsabs=1e-10)[0]/den-.95,0,h)
   row.update(bayesian_q=ul,bayesian_e2dnde=ul*conv,study_bayesian_q=oldpt.get('bayesian_q_calc_int'))
  fr.append(row)
 fine[key]=dict(bins=fr,candidate_edges=cand.tolist(),candidate_predictions=pred)
 # Fit spectra independently, then evaluate sum of fine-bin likelihoods at broadband parameters.
 zs=[1.822] if key=='short' else ([.5,1.,2.] if key=='medium' else [.158]);comparison=[]
 for z in [0]+zs:
  r=base if z==0 else freefit(x,z);ls=[]
  for a,b,_ in bins:
   _,ll=fit(x.llparts(r['gamma'],z,lo=a,hi=b));ls.append(ll(r['q']))
  comparison.append(dict(z=z,fit=r,bin_loglikes=ls,sum_loglike=sum(ls)))
 for r in comparison:r['two_delta_logL']=2*(r['sum_loglike']-comparison[0]['sum_loglike'])
 fine[key]['comparisons']=comparison
 # Spherical unit-vector dot product, independently of study's haversine code.
 cfg=json.loads((S/'windows.json').read_text())[key];s=ET.parse(O/'windows'/key/cfg['model']).getroot().find("source[@name='%s']"%cfg['target']);pos={p.get('name'):float(p.get('value'))*float(p.get('scale',1)) for p in s.find('spatialModel').findall('parameter')}
 with fits.open(O/'windows'/key/'gtmktime.fits') as h:
  d=h['EVENTS'].data;e=d['ENERGY'];ra=np.deg2rad(d['RA'].astype(float));dec=np.deg2rad(d['DEC'].astype(float));a,b=np.deg2rad([pos['RA'],pos['DEC']]);dot=np.cos(dec)*np.cos(b)*np.cos(ra-a)+np.sin(dec)*np.sin(b)
  counts[key]={str(t):dict(selected_ROI=int(np.sum(e>=t)),within_1deg=int(np.sum((e>=t)&(dot>np.cos(np.deg2rad(1)))))) for t in [10000,30000,50000]}
 save('fine_bins_independent.json',fine);save('free_fits_independent.json',bases);save('aperture_counts_independent.json',counts)
 print('FINE',key,len(bins),[r['two_delta_logL'] for r in comparison],flush=True)
checks['grid_max_errors_percentage_points']={q:max(abs(r[q]-r['study_flux_underestimate' if q=='intrinsic_flux_underestimate' else 'study_UL_underestimate'])*100 for r in grid) for q in ['intrinsic_flux_underestimate','intrinsic_UL_underestimate']}
checks['maxima']={key:{q:max(r[q]*100 for r in grid if r['window']==key) for q in ['count_loss','intrinsic_flux_underestimate','intrinsic_UL_underestimate']} for key in ['short','medium']}
checks['gamma2_selected']=[r for r in grid if r['gamma']==2 and r['z'] in [1,2,4]]
save('numerical_summary.json',checks)
with (O/'likelihood_grid_independent.csv').open('w') as h:w=csv.DictWriter(h,fieldnames=grid[0]);w.writeheader();w.writerows(grid)
print(checks,flush=True)
