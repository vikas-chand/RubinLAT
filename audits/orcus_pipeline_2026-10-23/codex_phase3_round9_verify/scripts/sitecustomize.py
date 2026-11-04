"""Verification process guard, inherited by test subprocesses."""
import sys,os,socket
ROOT='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_verify'
def denied(*a,**k):raise RuntimeError('Verification hard rule: network forbidden')
socket.socket.connect=socket.socket.connect_ex=socket.create_connection=denied
def safe(path):
 if isinstance(path,(str,bytes,os.PathLike)):
  p=os.path.realpath(os.fsdecode(path))
  if p!='/dev/null' and p!=ROOT and not p.startswith(ROOT+'/'):raise PermissionError('Verification hard rule: write outside output: '+p)
def audit(event,args):
 if event=='open':
  p,mode,flags=args
  if (isinstance(mode,str) and any(c in mode for c in 'wax+')) or flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):safe(p)
 elif event in ('os.remove','os.rmdir','os.mkdir','os.chmod','os.utime','os.truncate'):safe(args[0])
 elif event in ('os.rename','os.link','os.symlink'):
  if event=='os.rename':safe(args[0])
  safe(args[1])
 elif event=='subprocess.Popen':
  argv=args[1]
  if isinstance(argv,(list,tuple)) and os.path.basename(str(argv[0]))=='git' and any(x in argv for x in ['commit','commit-tree']):raise RuntimeError('Verification hard rule: git commits forbidden')
sys.addaudithook(audit)
