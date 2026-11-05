from independent_likelihood import *
from scipy.integrate import simpson
# Continuous fitted-index range check: 41-point sweep at the grid's largest effect, z=4.
rows=[]
for key,x in [('short',Short()),('medium',Binned('medium'))]:
 for m in ['dominguez','gilmore']:
  for g in np.linspace(1.8988692643,3.317427783,41):
   p=fit(x.llparts(g))[0];a=fit(x.llparts(g,4,m))[0]
   rows.append(dict(window=key,model=m,gamma=float(g),flux_bias=1-p['q']/a['q'],UL_bias=1-p['q_ul95_profile']/a['q_ul95_profile']))
(O/'index_range_sweep.json').write_text(json.dumps(rows,indent=2)+'\n')
# Independent dense integration directly from SHORT exposure FITS spatial pixels.
x=Short();r=[]
for g in [1.8988692643,2.,3.317427783]:
 e=np.geomspace(100,1e5,24001);lx=np.log(e);expo=np.exp(np.interp(lx,np.log(x.x),np.log(x.y)));phi=spectrum(e,g);n0=simpson(e*phi*expo,x=lx)
 for m in ['dominguez','gilmore']:
  for z in [1,2,4]:
   n=simpson(e*phi*expo*np.exp(-Table(m).tau(e/1000,z)),x=lx)
   r.append(dict(gamma=g,model=m,z=z,counts_loss_raw_expmap=1-n/n0,counts_loss_cached_exposure=1-x.count(g,z,m)/x.count(g)))
(O/'raw_exposure_crosscheck.json').write_text(json.dumps(r,indent=2)+'\n')
# Repeat source-only index projection with independent response folding.
proj=[]
for key,x in [('short',Short()),('medium',Binned('medium'))]:
 edges=np.geomspace(100,1e5,61) if key=='short' else x.e
 def vec(g,z=0,m='dominguez'):
  return np.array([x.count(g,z,m,lo=a,hi=b) for a,b in zip(edges[:-1],edges[1:])]) if key=='short' else x.model(g,z,m)[2]
 for g in [1.8988692643,2.,2.441617489,2.695492791,3.317427783]:
  for m in ['dominguez','gilmore']:
   v=vec(g,4,m)
   def objective(gg):
    p=vec(gg);return -np.dot(v,np.log(p/p.sum()))
   opt=minimize_scalar(objective,bounds=(1.,5.),method='bounded')
   proj.append(dict(window=key,gamma=g,model=m,z=4,shift=float(opt.x-g)))
(O/'source_only_index_shifts.json').write_text(json.dumps(proj,indent=2)+'\n')
# Re-sum study JSON numbers without executing its scripts; not independent evidence by itself.
a=json.loads((S/'binned_model_comparison.json').read_text());arithmetic={}
for k,v in a.items():
 arithmetic[k]=[dict(z=r['z'],sum_error=sum(r['bin_loglikes'])-r['sum_bin_loglike'],delta_error=2*(sum(r['bin_loglikes'])-sum(v[0]['bin_loglikes']))-r['delta_2logL_bins']) for r in v]
(O/'study_sum_arithmetic.json').write_text(json.dumps(arithmetic,indent=2)+'\n')
print('max raw/cached count-loss difference pp',100*max(abs(v['counts_loss_raw_expmap']-v['counts_loss_cached_exposure']) for v in r))
print('max shifts',{k:max(a['shift'] for a in proj if a['window']==k) for k in ['short','medium']})
print('maxima',[max((a for a in rows if a['window']==k),key=lambda r:r['flux_bias']) for k in ['short','medium']])
