"""Independent table reader: numpy search/interpolation, no EblAtten/ebltable imports."""
from pathlib import Path
import numpy as np,json,csv,hashlib
from scipy.integrate import simpson
from scipy.optimize import brentq
V=Path(__file__).resolve().parents[1];O=V/'outputs';S=V.parent/'ebl_study/outputs'
TD=Path('/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/eblAtten')
class Table:
 def __init__(self,model,coordinate='log'):
  self.path=TD/('opdep_DOMINGUEZetal_2011.dat' if model=='dominguez' else 'opdep_fiducial_Gilmore2012.dat')
  self.z=np.array([float(v) for v in self.path.read_text().splitlines()[0].split('z=')[1].split(',')]);a=np.loadtxt(self.path)
  self.e=a[:,0]*(1 if model=='dominguez' else .001);self.t=a[:,1:];self.coordinate=coordinate
  assert self.t.shape==(len(self.e),len(self.z))
 def tau(self,e,z):
  e=np.asarray(e);j=np.clip(np.searchsorted(self.z,z)-1,0,len(self.z)-2);w=(z-self.z[j])/(self.z[j+1]-self.z[j]);v=self.t[:,j]*(1-w)+self.t[:,j+1]*w
  return np.interp(np.log(e) if self.coordinate=='log' else e,np.log(self.e) if self.coordinate=='log' else self.e,v,left=0)
 def fractions(self,g,z):
  x=np.linspace(np.log(.1),np.log(100),24001);e=np.exp(x);t=np.exp(-self.tau(e,z))
  return [float(simpson(e**(k-g)*t,x=x)/simpson(e**(k-g),x=x)) for k in (1,2)]
class PythonDataTable(Table):
 def __init__(self,model):
  self.path=Path('/Users/salim/anaconda3/lib/python3.12/site-packages/ebltable/data')/('tau_dominguez11_cta.out' if model=='dominguez' else 'opdep_fiducial.dat')
  a=np.loadtxt(self.path);self.z=a[0,1:];self.e=a[1:,0]*(1000 if model=='dominguez' else .001);self.t=a[1:,1:];self.coordinate='log'
if __name__=='__main__':
 f=json.loads((S/'fermi_grid.json').read_text());a=json.loads((S/'ebltable_grid.json').read_text());rows=[];checks={};th=[]
 for m in ['dominguez','gilmore']:
  t=Table(m);checks[m]={'path':str(t.path),'sha256':hashlib.sha256(t.path.read_bytes()).hexdigest()}
  for coordinate in ['log','linear']:
   tt=Table(m,coordinate);calc=np.array([tt.tau(f['energy_GeV'],z) for z in f['redshifts']]);old=np.array(f['models'][m]['tau']);checks[m][coordinate+'_max_transmission_diff']=float(abs(np.exp(-calc)-np.exp(-old)).max())
  for i,z in enumerate(f['redshifts']):
   root=np.exp(brentq(lambda x:t.tau(np.exp(x),z)-1,np.log(t.e[0]),np.log(t.e[-1])))
   rows.append(dict(model=m,z=z,own_GeV=root,study_fermi_GeV=f['models'][m]['tau1_GeV'][i],study_python_GeV=a['models'][m]['tau1_GeV'][i]))
  for g in [1.8988692643,2.,2.441617489,2.695492791,3.317427783]:
   for qi,q in enumerate(['photon','energy']):
    for level in [.05,477.4975553262191/7007.993889029016,2.190023605409683e-8/3.035786705184036e-7]:
     end=1-t.fractions(g,4)[qi];cross=brentq(lambda z:1-t.fractions(g,z)[qi]-level,.03,4) if end>level else None
     th.append(dict(model=m,gamma=g,quantity=q,level=level,threshold_z=cross,loss_z4=end))
 with (O/'tau1_independent.csv').open('w') as h:w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 (O/'raw_table_checks.json').write_text(json.dumps(checks,indent=2)+'\n');(O/'thresholds_independent.json').write_text(json.dumps(th,indent=2)+'\n')
 out=[]
 for m in ['dominguez','gilmore']:
  t=PythonDataTable(m);out.append(dict(model=m,path=str(t.path),sha256=hashlib.sha256(t.path.read_bytes()).hexdigest(),energy_5pct_z=brentq(lambda z:1-t.fractions(2.,z)[1]-.05,.03,4)))
 (O/'native_python_tables_thresholds.json').write_text(json.dumps(out,indent=2)+'\n')
 print(out)
