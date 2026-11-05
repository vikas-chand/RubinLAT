"""Serial scratch-only gtselect/gtmktime/gtbin/gtexposure, no engine imports."""
import os,sys,shutil,subprocess,time,fcntl,socket
from primitives import *
def blocked(*a,**kw):raise RuntimeError('Network forbidden by independent verification')
socket.socket.connect=socket.socket.connect_ex=socket.create_connection=blocked
S=B/'scratch/archive_lc';S.mkdir(exist_ok=True)
for n in ['ph_0000.fits','ft2.fits']:
 if not (S/n).exists():shutil.copyfile(R/'science/archive'/n,S/n)
calls=json.loads((B/'outputs/fermi_lc_calls.json').read_text()) if (B/'outputs/fermi_lc_calls.json').exists() else []
def tool(name,**kw):
 cmd=[name]+[f'{k}={v}' for k,v in kw.items()]+['chatter=2','clobber=yes'];start=time.monotonic()
 print('START',name,kw,flush=True)
 with (B/'outputs/fermi_tools.log').open('a') as log:r=subprocess.run(cmd,cwd=S,stdout=log,stderr=subprocess.STDOUT,env=os.environ.copy(),timeout=max(1,10700-sum(c['seconds'] for c in calls)))
 calls.append(dict(tool=name,arguments={k:str(v) for k,v in kw.items()},seconds=time.monotonic()-start,returncode=r.returncode));dump('fermi_lc_calls.json',calls)
 if r.returncode:raise RuntimeError(f'{name} exited {r.returncode}')
 print('DONE',name,calls[-1]['seconds'],flush=True)
with (W/'RubinLAT_data/state/fermitools.lock').open('rb') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX);print('Live lock acquired rb; threeML',os.environ['CONDA_PREFIX'],flush=True)
 if not (S/'good.fits').exists():
  tool('gtselect',infile=S/'ph_0000.fits',outfile=S/'selected.fits',ra=RA,dec=DEC,rad=15,tmin=797139160,tmax=814503291,emin=100,emax=100000,zmax=100,evclass=128,evtype=3)
  tool('gtmktime',evfile=S/'selected.fits',scfile=S/'ft2.fits',outfile=S/'good.fits',filter='(DATA_QUAL>0)&&(LAT_CONFIG==1)',roicut='no')
 if not (S/'base_lc.fits').exists():tool('gtbin',evfile=S/'good.fits',scfile=S/'ft2.fits',outfile=S/'base_lc.fits',algorithm='LC',tbinalg='LIN',tstart=797139160,tstop=814503291,dtime=86400)
 positions=[dict(name='blank',ra=RA,dec=DEC)]+sources()
 # Eight points at the annulus area-weighted mean radius, to test off-axis exposure variation.
 for k in range(8):
  bearing=2*np.pi*k/8;rho=np.radians(11);a,d=np.radians([RA,DEC]);lat=np.arcsin(np.sin(d)*np.cos(rho)+np.cos(d)*np.sin(rho)*np.cos(bearing));lon=a+np.arctan2(np.sin(bearing)*np.sin(rho)*np.cos(d),np.cos(rho)-np.sin(d)*np.sin(lat))
  positions.append(dict(name=f'annulus_{k}',ra=float(np.degrees(lon)%360),dec=float(np.degrees(lat))))
 dump('exposure_positions.json',positions)
 for i,pos in enumerate(positions):
  for emin in ([100,1000] if i<=len(sources()) else [100]):
   out=S/f'exposure_{i}_{emin}.fits'
   if out.exists():
    with fits.open(out) as h:
     if 'EXPOSURE' in h['RATE'].columns.names and h[0].header.get('V_ZMAX')==100:continue
   shutil.copyfile(S/'base_lc.fits',out)
   # gtexposure reads DSS position/energy from LC; give each point its own DSS.
   with fits.open(S/'ft2.fits') as h:sc=h['SC_DATA'].data.copy()
   direction_good=(separation(sc['RA_ZENITH'],sc['DEC_ZENITH'],pos['ra'],pos['dec'])<=100)&(sc['DATA_QUAL']>0)&(sc['LAT_CONFIG']==1)
   with fits.open(out,mode='update') as h:
    # gtexposure Exposure constructor has no zenith argument. Intersect each
    # line of sight with FT2 zenith<=100 deg before integrating the exposure.
    gt=h['GTI'].data;aa=gt['START'];bb=gt['STOP'];left=[];right=[]
    for a,b in zip(sc['START'][direction_good],sc['STOP'][direction_good]):
     k=np.searchsorted(bb,a,side='right')
     while k<len(aa) and aa[k]<b:
      l=max(a,aa[k]);r=min(b,bb[k])
      if r>l:
       if right and abs(l-right[-1])<1e-5:right[-1]=r
       else:left.append(l);right.append(r)
      k+=1
    header=h['GTI'].header.copy();h['GTI']=fits.BinTableHDU.from_columns([fits.Column(name='START',format='D',unit='s',array=left),fits.Column(name='STOP',format='D',unit='s',array=right)],header=header,name='GTI')
    h[0].header['V_ZMAX']=100
    for hd in h:
     for j in range(1,hd.header.get('NDSKEYS',0)+1):
      typ=hd.header.get(f'DSTYP{j}','')
      if typ=='POS(RA,DEC)':hd.header[f'DSVAL{j}']=f"CIRCLE({pos['ra']},{pos['dec']},15)"
      if typ=='ENERGY':hd.header[f'DSVAL{j}']=f'{emin}:100000'
   tool('gtexposure',infile=out,scfile=S/'ft2.fits',irfs='P8R3_SOURCE_V3',srcmdl='none',specin=-2,apcorr='no',ra=pos['ra'],dec=pos['dec'],rad=15,emin=emin,emax=100000,enumbins=30)
 # Exact breakpoints for all Part-A halves, plus the daily bin edges.
 splitfile=S/'split_exposure.fits'
 if not splitfile.exists():
  pp=json.loads((R/'science_progress.json').read_text())
  edges=list(np.arange(797139160,814503291,86400))+[814503291]
  for e in pp['windows']:
   if e['case']['part']=='A':
    a,b=e['case']['start'],e['case']['stop'];edges += [a,(a+b)/2,b]
  edges=np.unique(edges)
  fits.HDUList([fits.PrimaryHDU(),fits.BinTableHDU.from_columns([fits.Column(name='START',format='D',array=edges[:-1]),fits.Column(name='STOP',format='D',array=edges[1:])],name='TIMEBINS')]).writeto(S/'split_bins.fits',overwrite=True)
  tool('gtbin',evfile=S/'good.fits',scfile=S/'ft2.fits',outfile=splitfile,algorithm='LC',tbinalg='FILE',tbinfile=S/'split_bins.fits')
  with fits.open(S/'exposure_0_100.fits') as h:gt=h['GTI'].copy()
  with fits.open(splitfile,mode='update') as h:h['GTI']=gt
  tool('gtexposure',infile=splitfile,scfile=S/'ft2.fits',irfs='P8R3_SOURCE_V3',srcmdl='none',specin=-2,apcorr='no',ra=RA,dec=DEC,rad=15,emin=100,emax=100000,enumbins=30)
 fcntl.flock(lock,fcntl.LOCK_UN)
print('All exposure work complete; total seconds',sum(c['seconds'] for c in calls),flush=True)
