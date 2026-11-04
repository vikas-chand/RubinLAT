import os,sys,json,ast,importlib.util,requests,signal,time
from pathlib import Path
V=Path(os.environ['R12_VERIFY']);W=V.parents[2]
from engine.r5_data import FSSC
from astroquery.fermi import FermiLATClass
oldpath=V/'phase3_round11/engine/r5_data.py';spec=importlib.util.spec_from_file_location('r11_data_verify',oldpath);old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
def canonical(path,is_new=False):
 t=ast.parse(path.read_text())
 for n in ast.walk(t):
  if isinstance(n,ast.ClassDef) and n.name=='FSSC' and is_new:n.body=[x for x in n.body if not isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) or x.name!='query_endpoint']
  if isinstance(n,ast.ClassDef) and n.name=='CheckedFermi' and is_new:n.body=[x for x in n.body if not isinstance(x,ast.Assign) or not any(isinstance(a,ast.Name) and a.id=='request_url' for a in x.targets)]
 return ast.dump(t,include_attributes=False)
assert canonical(oldpath)==canonical(W/'engine/r5_data.py',True)
query=dict(ra=100.,dec=40.,radius_deg=12.,met_start=100000.,met_stop=200000.,emin=100.,emax=100000.)
rows={}
for label,cls in [('round11',old.FSSC),('round12',FSSC)]:
 os.environ['RUBINLAT_FSSC_RATE_STATE']=str(V/f'endpoint_{label}_rate.json');session=requests.Session();calls=[]
 def capture(method,url,**kw):
  calls.append(dict(method=method,url=url,kwargs=kw));r=requests.Response();r.url=url;r.status_code=200
  r._content=b'The results of your query may be found at <a href="https://fermi.gsfc.nasa.gov/query_result">';return r
 session.request=capture
 out=cls(session=session,clock=lambda:10000000.).submit(query)
 rows[label]=dict(requests=calls,result=out,session_verify=session.verify,trust_env=session.trust_env)
assert rows['round11']==rows['round12']
from engine.fssc_probe import _deadline
cases=[]
for initial,interval,pause,exception in [(0,0,.015,False),(1.,.3,.015,False),(1.,.3,.015,True),(.01,.1,.03,False)]:
 fired=[]
 def handler(s,f):fired.append(time.monotonic())
 prev=signal.signal(signal.SIGALRM,handler);signal.setitimer(signal.ITIMER_REAL,initial,interval);start=time.monotonic()
 try:
  with _deadline(.2):
   time.sleep(pause)
   if exception:raise RuntimeError('independent exception control')
 except RuntimeError:pass
 after=signal.getitimer(signal.ITIMER_REAL);same=signal.getsignal(signal.SIGALRM) is handler;time.sleep(.005)
 cases.append(dict(initial=initial,interval=interval,elapsed=time.monotonic()-start,after=after,handler_restored=same,expired_prior_alarm_delivered=len(fired),exception_control=exception))
 signal.setitimer(signal.ITIMER_REAL,0);signal.signal(signal.SIGALRM,prev)
 assert same
 if initial==0:assert after==(0.,0.)
 elif initial>pause:assert abs(after[0]-(initial-pause))<.02 and after[1]==interval
 else:assert fired
out=dict(submit_ast_unchanged_except_endpoint_read=True,submissions=rows,endpoint=FSSC.query_endpoint(),astroquery_endpoint=FermiLATClass.request_url,timer_controls=cases,scheduler_store_unchanged={n:(W/n).read_bytes()==(V/'phase3_round11'/n).read_bytes() for n in ('code/rubinlat/store.py','code/rubinlat/scheduler.py','engine/r5_daemon.py','engine/r5_state.py','engine/r5_runner.py')})
(V/'endpoint_timer_results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
