import sys,os,time
sys.path.insert(0,sys.argv[1])
os.environ['RUBINLAT_DATA']=sys.argv[2]
os.environ['RUBINLAT_FGL']=sys.argv[3]
from engine.r5_daemon import validate_catalog
t=time.time()
try:
    validate_catalog(); print('validate_catalog OK', round(time.time()-t,2),'s')
except Exception as e: print('FAIL',type(e).__name__,e, repr(e.__cause__))
