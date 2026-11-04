"""V2 spatial residuals, source apertures and header/batch provenance."""
from primitives import *
import scipy.ndimage as ndi
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.size':16,'axes.labelsize':18,'xtick.labelsize':14,'ytick.labelsize':14,'mathtext.fontset':'stix','xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,'xtick.minor.visible':True,'ytick.minor.visible':True,'legend.framealpha':.9,'legend.edgecolor':'.6','savefig.dpi':300})
P=json.loads((R/'science_progress.json').read_text());sr=sources();maps={};sectors=[];prov={}
def project(v):
 a,d=np.radians([RA,DEC]);east=np.array([-np.sin(a),np.cos(a),0]);north=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]);cen=vec(RA,DEC)
 k=2/(1+v@cen);return np.degrees(k*(v@east)),np.degrees(k*(v@north))
for e in P['windows']:
 label=e['case']['label'];run=pathlib.Path(e['run_dir'])
 # FITS-level early/late provenance; every completed window retained.
 prov[label]={}
 for f in ['ft2.fits','gtmktime.fits']:
  with fits.open(run/f) as h:
   prov[label][f]=[{k:hd.header[k] for k in hd.header if k in ['PROC_VER','PASS_VER','CREATOR','DATE','ORIGIN','FILENAME','IRF_VERSION','IRFS','EVCLASS','EVTYPE'] or k.startswith(('DSTYP','DSVAL'))} for hd in h]
 if e['case']['part']!='A':continue
 with fits.open(run/'roi_counts/frozen_model_counts.fits') as h:m=h[0].data.astype(float).sum(axis=0);header=h[0].header.copy();cube=h[0].data.astype(float)
 with fits.open(run/'gtmktime.fits') as h:ev=h[1].data.copy()
 x,y=project(vec(ev['RA'],ev['DEC']));ix=x/header['CDELT1']+header['CRPIX1']-1;iy=y/header['CDELT2']+header['CRPIX2']-1
 observed=np.histogram2d(iy,ix,bins=[np.arange(321)-.5,np.arange(321)-.5])[0]
 maps[label]=dict(observed=observed,model=m)
 a,b=e['case']['start'],e['case']['stop'];sv=solar(np.array([2400000.5+51910+64.184/86400+(a+b)/2/86400]))[0]
 sx,sy=project(sv);norm=np.hypot(sx,sy);sx,sy=sx/norm,sy/norm
 yy,xx=np.indices(m.shape);mx=(xx+1-header['CRPIX1'])*header['CDELT1'];my=(yy+1-header['CRPIX2'])*header['CDELT2'];ang=sep(pixel_vectors(header,xx,yy),vec(RA,DEC))
 for radius in [5,15]:
  for side in [-1,1]:
   mask=(ang<=radius)&((mx*sx+my*sy)*side>=0);osep=separation(ev['RA'],ev['DEC']);n=int(((osep<=radius)&((x*sx+y*sy)*side>=0)).sum());pred=float(m[mask].sum())
   sectors.append(dict(label=label,radius=radius,side='sunward' if side==1 else 'opposite',observed=n,predicted=pred,ratio=pred/n if n else None,residual=n-pred))
 for s in sr:
  s.setdefault('archive_centre_sep',float(separation(s['ra'],s['dec'],186.609,8.394)))
 dump('spatial_sectors.json',sectors)
dump('provenance.json',prov);dump('source_geometry.json',sr)
selected=['A_100_181_3','A_70_100_1'];late=[e['case']['label'] for e in P['windows'] if e['case']['part']=='A' and e['numbers']['sun_min_deg']<100]
stack={key:sum(maps[n][key] for n in late) for key in ['observed','model']};panels=[maps[x] for x in selected]+[stack]
fig,axs=plt.subplots(1,3,figsize=(18,5.8),layout='constrained')
for panel,(ax,rec,title) in enumerate(zip(axs,panels,['Reference: 6–16 Apr','Late: 20–30 Jun','Stack of 11 late windows'])):
 # Rebin to 1-degree projected pixels. No artificial smoothing, no significance claim for overlaps.
 obs=rec['observed'].reshape(32,10,32,10).sum((1,3));mod=rec['model'].reshape(32,10,32,10).sum((1,3));z=obs-mod
 yy,xx=np.indices((32,32));vectors=pixel_vectors(header,xx*10+4.5,yy*10+4.5);inside=(sep(vectors,vec(186.609,8.394))<=15)&(sep(vectors,vec(RA,DEC))<=15)
 z=np.where(inside,z,np.nan)
 extent=[16,-16,-16,16];lim=float(np.nanpercentile(abs(z),98));im=ax.imshow(z,origin='lower',extent=extent,cmap='RdBu_r',vmin=-lim,vmax=lim)
 if panel<2:
  case=next(e['case'] for e in P['windows'] if e['case']['label']==selected[panel]);sv=solar(np.array([2400000.5+51910+64.184/86400+(case['start']+case['stop'])/2/86400]))[0];sx,sy=project(sv);norm=np.hypot(sx,sy);sx,sy=sx/norm,sy/norm
  ax.annotate('Sun direction',xy=(10*sx,10*sy),xytext=(6*sx,6*sy),fontsize=10,arrowprops=dict(arrowstyle='->',color='black'))
 for s in sr:
  xx,yy=project(vec(s['ra'],s['dec']));ax.plot(xx,yy,'o',ms=4,mfc='none',mec='black')
  if s['assoc'] in ['3C 273','3C 279','M 87','MG1 J123931+0443']:ax.text(xx+.3,yy+.3,s['assoc'],fontsize=9)
 ax.add_patch(plt.Circle((0,0),5,fill=False,color='black',lw=1));ax.add_patch(plt.Circle((0,0),15,fill=False,color='.5',lw=1))
 ax.set(xlabel='STG east offset [deg]',ylabel='STG north offset [deg]',title=title,xlim=(16,-16),ylim=(-16,16));cb=fig.colorbar(im,ax=ax,shrink=.8);cb.ax.set_title('Counts',fontsize=12)
for ext in ['png','pdf']:fig.savefig(B/'figures'/f'spatial_residuals.{ext}',bbox_inches='tight')
plt.close(fig)
np.savez_compressed(B/'outputs/spatial_maps.npz',**{label+'_'+k:v for label,m in maps.items() for k,v in m.items()})
