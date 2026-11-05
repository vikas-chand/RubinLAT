import os,sys,subprocess,json,socket,ssl,threading,time
from pathlib import Path
from run_suites import environment
V=Path(__file__).resolve().parents[1];W=V.parents[2];C=V/'certs';C.mkdir(exist_ok=True)
def openssl(*args):subprocess.run(['/usr/bin/openssl',*args],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
openssl('req','-x509','-newkey','rsa:2048','-nodes','-keyout',str(C/'ca.key'),'-out',str(C/'ca.pem'),'-days','2','-subj','/CN=Independent R12 Verification CA')
for label,host in [('valid','fermi.gsfc.nasa.gov'),('wrong','wrong-subject.invalid')]:
 (C/f'{label}.ext').write_text(f'basicConstraints=CA:FALSE\nsubjectAltName=DNS:{host}\nextendedKeyUsage=serverAuth\n')
 openssl('req','-newkey','rsa:2048','-nodes','-keyout',str(C/f'{label}.key'),'-out',str(C/f'{label}.csr'),'-subj',f'/CN={host}')
 openssl('x509','-req','-in',str(C/f'{label}.csr'),'-CA',str(C/'ca.pem'),'-CAkey',str(C/'ca.key'),'-set_serial','2' if label=='valid' else '3','-out',str(C/f'{label}.pem'),'-days','2','-extfile',str(C/f'{label}.ext'))
class Stub:
 def __init__(self,kind):
  self.kind=kind;self.seen=[];self.errors=[];self.stop=threading.Event();self.sock=socket.socket();self.sock.bind(('127.0.0.1',0));self.sock.listen(5);self.sock.settimeout(.1);self.port=self.sock.getsockname()[1]
  self.ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);label='wrong' if kind=='wrong_subject' else 'valid';self.ctx.load_cert_chain(C/f'{label}.pem',C/f'{label}.key')
  self.thread=threading.Thread(target=self.run,daemon=True);self.thread.start()
 def run(self):
  while not self.stop.is_set():
   try:c,_=self.sock.accept()
   except socket.timeout:continue
   except OSError:break
   try:
    with self.ctx.wrap_socket(c,server_side=True) as s:
     s.settimeout(2);header=b''
     while b'\r\n\r\n' not in header:header+=s.recv(4096)
     first=header.split(b'\r\n')[0].decode();self.seen.append(first)
     if self.kind=='timeout':time.sleep(.8)
     if self.kind=='trickle':
      s.sendall(b'HTTP/1.1 200 OK\r\n')
      for _ in range(30):s.sendall(b'X-Slow: x\r\n');time.sleep(.025)
     else:
      status=503 if self.kind=='503' else 302 if self.kind.startswith('redirect') else 200
      body=b'verifier response body'*17
      response=f'HTTP/1.1 {status} Stub\r\nContent-Length: {len(body)}\r\nConnection: close\r\n'
      if status==302:response+=f'Location: https://fermi.gsfc.nasa.gov:{self.port}/followed\r\n'
      s.sendall((response+'\r\n').encode())
      if self.kind=='redirect_stalled':time.sleep(.8)
      s.sendall(body)
   except (OSError,ssl.SSLError) as e:self.errors.append(type(e).__name__)
 def close(self):self.stop.set();self.sock.close();self.thread.join(3)
rows=[]
for interpreter in ('/Users/salim/anaconda3/bin/python','/Users/salim/anaconda3/envs/threeML/bin/python'):
 for kind in ('reachable','wrong_subject','dns','timeout','503','redirect','redirect_stalled','missing_ca','resolver_timeout','trickle','plain_http','other_host'):
  stub=Stub(kind);url=f'https://fermi.gsfc.nasa.gov:{stub.port}/query'
  if kind=='plain_http':url=url.replace('https:','http:')
  if kind=='other_host':url=url.replace('fermi.gsfc.nasa.gov','other.invalid')
  env=environment('probe_env');env.update(REQUESTS_CA_BUNDLE=str(C/('missing.pem' if kind=='missing_ca' else 'ca.pem')),NO_PROXY='*',no_proxy='*')
  p=subprocess.run([interpreter,'-B',str(V/'scripts/probe_child.py'),json.dumps(dict(kind=kind,url=url,timeout=.3))],cwd=W,env=env,capture_output=True,text=True,timeout=40)
  stub.close()
  if p.returncode:raise RuntimeError(p.stderr)
  row=json.loads(p.stdout);row.update(interpreter=interpreter,stub_requests=stub.seen,stderr=p.stderr)
  rows.append(row);print(interpreter.split('/')[-3],kind,row['exit'],'reads',len(row['body_reads']),'GETs',len(stub.seen),flush=True)
  (V/'probe_results.json').write_text(json.dumps(rows,indent=2))
