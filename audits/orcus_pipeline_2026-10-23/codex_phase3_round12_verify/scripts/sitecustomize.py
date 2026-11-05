"""Independent audit perimeter for verification subprocesses."""
import sys, os, fcntl
from pathlib import Path
from urllib.parse import urlparse, unquote
ROOT=os.path.realpath(os.environ['R12_VERIFY'])
def confined(path,fd=None):
 if isinstance(path,int):return True
 p=os.fsdecode(path)
 if p.startswith("file:"):p=unquote(urlparse(p).path)
 if fd is not None and isinstance(fd,int) and fd>=0 and not os.path.isabs(p):
  p=os.path.join(fcntl.fcntl(fd,50,b'\0'*1024).split(b'\0')[0].decode(),p)
 p=os.path.realpath(p)
 return p=='/dev/null' or os.path.commonpath([ROOT,p])==ROOT
def audit(event,args):
 if event in ('socket.connect','socket.sendto','socket.getaddrinfo'):
  addr=args[0] if event=='socket.getaddrinfo' else args[-1]
  host=addr[0] if isinstance(addr,tuple) else addr
  if host not in ('127.0.0.1','::1','localhost'):raise PermissionError('External network prohibited by verification brief')
 candidates=[]
 if event=='open' and args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):candidates=[(args[0],None)]
 if event in ('os.mkdir','os.chmod','os.utime','os.remove','os.rmdir'):candidates=[(args[0],args[-1])]
 if event in ('os.rename','os.link'):candidates=list(zip(args[:2],args[2:4]))
 if event=='os.symlink':candidates=[(args[1],args[2])]
 if event=='sqlite3.connect' and str(args[0])!=':memory:':candidates=[(args[0],None)]
 for p,fd in candidates:
  if not confined(p,fd):raise PermissionError('Write outside verification root: '+str(p))
sys.addaudithook(audit)
