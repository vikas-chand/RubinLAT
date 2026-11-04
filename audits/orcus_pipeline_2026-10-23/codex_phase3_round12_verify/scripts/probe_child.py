"""Observe the actual CLI through audit events and transport/body wrappers."""
import os,sys,json,time,socket,signal,ssl,contextlib,io
from pathlib import Path
V=Path(os.environ['R12_VERIFY']);case=json.loads(sys.argv[1]);access=[];network=[];sql=[]
def audit(event,args):
 if event in ('open','os.listdir','os.scandir') and isinstance(args[0],(str,bytes)):
  access.append([event,os.fsdecode(args[0])])
 if event=='sqlite3.connect':sql.append(str(args[0]))
 if event in ('socket.connect','socket.getaddrinfo'):network.append([event,str(args[-1] if event=='socket.connect' else args[0])])
sys.addaudithook(audit)
import requests,urllib3.response
from engine.rubinlat_orcus import main
from engine.r5_data import FSSC
from astroquery.fermi import FermiLATClass
original_endpoint=FSSC.query_endpoint()
FermiLATClass.request_url=case['url']
resolve=socket.getaddrinfo
def resolver(host,*args,**kw):
 if case['kind']=='dns':raise socket.gaierror(-2,'independent synthetic DNS failure')
 if case['kind']=='resolver_timeout':time.sleep(2)
 return resolve('127.0.0.1',*args,**kw)
socket.getaddrinfo=resolver
sends=[];reads=[];tls=[]
orig_send=requests.Session.send
def send(self,request,**kw):
 sends.append(dict(method=request.method,url=request.url,verify=kw.get('verify'),stream=kw.get('stream'),allow_redirects=kw.get('allow_redirects')))
 return orig_send(self,request,**kw)
requests.Session.send=send
orig_read=urllib3.response.HTTPResponse.read
def read(self,*a,**kw):
 row=dict(args=repr(a),kwargs=repr(kw));reads.append(row)
 try:
  result=orig_read(self,*a,**kw);row['returned_bytes']=len(result) if result else 0;return result
 except BaseException as exc:row['exception']=type(exc).__name__;raise
urllib3.response.HTTPResponse.read=read
orig_wrap=ssl.SSLContext.wrap_socket
def wrap(self,*a,**kw):
 tls.append(dict(check_hostname=self.check_hostname,verify_mode=int(self.verify_mode),server_hostname=kw.get('server_hostname')))
 return orig_wrap(self,*a,**kw)
ssl.SSLContext.wrap_socket=wrap
seen_alarm=[]
def previous_handler(signum,frame):seen_alarm.append(time.monotonic())
old=signal.signal(signal.SIGALRM,previous_handler)
signal.setitimer(signal.ITIMER_REAL,5,.75)
before=signal.getitimer(signal.ITIMER_REAL);begin=time.monotonic()
out=io.StringIO()
with contextlib.redirect_stdout(out):rc=main(['fssc-probe','--timeout',str(case.get('timeout',.5))])
elapsed=time.monotonic()-begin;after=signal.getitimer(signal.ITIMER_REAL);restored=signal.getsignal(signal.SIGALRM) is previous_handler
signal.setitimer(signal.ITIMER_REAL,0);signal.signal(signal.SIGALRM,old)
# Report names and counts only; no file contents or exception values.
forbidden=[]
roots=[Path(os.environ['RUBINLAT_DATA']),Path(os.environ['RUBINLAT_FSSC_RATE_STATE'])]
w=Path(__file__).resolve().parents[4]
roots.extend([w/'RubinLAT_data/state',w/'RubinLAT_data/logs',w/'RubinLAT_data/products'])
real=Path('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data')
roots.extend(real/n for n in ('state','logs','products'))
for event,path in access:
 p=Path(path).absolute()
 if any(p==r or r in p.parents for r in roots):forbidden.append([event,path])
print(json.dumps(dict(case=case['kind'],exit=rc,record=json.loads(out.getvalue()),stdout_lines=len(out.getvalue().splitlines()),elapsed=elapsed,request_sends=sends,body_reads=reads,tls=tls,network=network,observed_file_events=len(access),forbidden_access=forbidden,sqlite_access=sql,timer=dict(before=before,after=after,restored_handler=restored,expected_remaining=before[0]-elapsed,previous_handler_calls=len(seen_alarm)),original_endpoint=original_endpoint)))
