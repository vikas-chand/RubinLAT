from pathlib import Path
import json,csv,math,collections
import numpy as np
from scipy.integrate import simpson
from scipy.optimize import brentq
from ebltable.tau_from_model import OptDepth
S=Path(__file__).resolve().parents[1];O=S/'outputs'
def load(n):return json.loads((O/n).read_text())
def save(n,d): (O/n).write_text(json.dumps(d,indent=2)+'\n')
def csvout(name,rows):
 with (O/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
f=load('fermi_grid.json');a=load('ebltable_grid.json');e=np.array(f['energy_GeV']);zs=f['redshifts'];agreements={};horizon=[];taurows=[]
for model in f['models']:
 x=np.array(f['models'][model]['tau']);y=np.array(a['models'][model]['tau']);mask=y>=.01
 agreements[model]=dict(max_abs_tau=float(abs(x-y).max()),max_abs_transmission=float(abs(np.exp(-x)-np.exp(-y)).max()),max_rel_tau_above_001=float((abs(x[mask]-y[mask])/y[mask]).max()),median_rel_tau_above_001=float(np.median(abs(x[mask]-y[mask])/y[mask])))
 for j,z in enumerate(zs):
  horizon.append(dict(model=model,z=z,fermitools_GeV=f['models'][model]['tau1_GeV'][j],ebltable_GeV=a['models'][model]['tau1_GeV'][j],in_pipeline_band=a['models'][model]['tau1_GeV'][j]<=100))
  for i,E in enumerate(e):taurows.append(dict(model=model,z=z,energy_GeV=E,tau_fermitools=x[j,i],tau_ebltable=y[j,i]))
csvout('optical_depth.csv',taurows);csvout('tau1_horizon.csv',horizon);save('implementation_agreement.json',agreements)
# Physical flux integrals use a dense log-energy quadrature of the Fermitools grid,
# not like.flux's 100-point quadrature (whose unabsorbed offset can be 0.04%).
x=np.linspace(np.log(.1),np.log(100.),12001);E=np.exp(x)
allrows=[]
for key in ['short','medium']:
 for r in load('response_'+key+'.json'):
  j=zs.index(r['z']);tau=np.interp(x,np.log(e),f['models'][r['model']]['tau'][j]);g=r['gamma']
  pfrac=simpson(E**(1-g)*np.exp(-tau),x=x)/simpson(E**(1-g),x=x)
  efrac=simpson(E**(2-g)*np.exp(-tau),x=x)/simpson(E**(2-g),x=x)
  r.update(observed_photon_fraction=float(pfrac),observed_energy_fraction=float(efrac),fixed_gamma_reported_to_observed=r['fixed_gamma_reported_to_intrinsic']/pfrac,
   intrinsic_photon_conversion=1/pfrac,intrinsic_energy_conversion=1/efrac)
  allrows.append(r)
csvout('response_and_bias.csv',allrows);save('response_and_bias.json',allrows)
thresholds=[]
for model in ['dominguez','gilmore','saldana-lopez']:
 t=OptDepth.readmodel(model=model)
 for g in [1.8988692643,2.,2.441617489,3.317427783]:
  for energy in [False,True]:
   weight=E**((2 if energy else 1)-g)
   def change(z):return 1-simpson(weight*np.exp(-t.opt_depth(z,E/1000)),x=x)/simpson(weight,x=x)
   for label,level in [('5pct',.05),('short_earlier_norm_error',477.4975553262191/7007.993889029016),('medium_earlier_flux_error',2.190023605409683e-8/3.035786705184036e-7)]:
    at4=change(4.);cross=float(brentq(lambda z:change(z)-level,.0001,4)) if at4>level else None
    thresholds.append(dict(model=model,gamma=g,quantity='energy_flux' if energy else 'photon_flux',comparison=label,fraction=level,redshift_crossing=cross,loss_at_z4=float(at4),definition='(intrinsic-observed)/intrinsic'))
csvout('physical_flux_thresholds.csv',thresholds)
summary=dict(agreement=agreements,photon_counts_gamma2={},thresholds_gamma2=[r for r in thresholds if r['gamma']==2.])
for key in ['short','medium']:
 summary['photon_counts_gamma2'][key]={m:max(r['count_loss'] for r in allrows if r['window']==key and r['gamma']==2 and r['model']==m) for m in ['dominguez','gilmore']}
save('numerical_summary.json',summary)
print(json.dumps(summary,indent=2))
