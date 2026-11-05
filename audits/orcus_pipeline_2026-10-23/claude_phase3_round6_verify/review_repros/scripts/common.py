import os,sys,json,shutil,tempfile
from pathlib import Path
SNAP=Path(sys.argv[1]).resolve(); SCR=Path(sys.argv[2]).resolve()
sys.path.insert(0,str(SNAP))
def fresh(name):
    p=SCR/name
    if p.exists(): shutil.rmtree(p)
    p.mkdir(parents=True)
    os.environ['RUBINLAT_DATA']=str(p/'data')
    os.environ['RUBINLAT_FSSC_RATE_STATE']=str(p/'fssc_rate.json')
    os.environ.pop('RUBINLAT_R5_POLICIES',None)
    os.environ.pop('ORCUS_TOKEN',None)
    return p
import requests
def _blocked(*a,**k): raise AssertionError('network blocked')
requests.sessions.Session.request=_blocked
import socket
_orig=socket.socket.connect
def _nc(self,addr):
    if isinstance(addr,tuple): raise AssertionError('socket blocked')
    return _orig(self,addr)
socket.socket.connect=_nc
