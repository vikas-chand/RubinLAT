"""V2: independent Poisson change-point scan, source curves, within-window halves."""
import sys,csv,datetime
from scipy.special import xlogy
from scipy.optimize import brentq
from scipy.stats import binomtest,chi2
from primitives import *
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
plt.rcParams.update({'font.family':'serif','font.size':16,'axes.labelsize':18,'xtick.labelsize':14,'ytick.labelsize':14,'mathtext.fontset':'stix','xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,'xtick.minor.visible':True,'ytick.minor.visible':True,'legend.framealpha':.9,'legend.edgecolor':'.6','savefig.dpi':300})
S=B/'scratch/archive_lc';preview='--preview' in sys.argv
epoch=datetime.datetime(2001,1,1,tzinfo=datetime.timezone.utc)
def date(met):return epoch+datetime.timedelta(seconds=float(met)-5) # TT reference UTC 2001; 5 leap seconds through 2026
with fits.open(S/'good.fits') as h:ev=h['EVENTS'].data.copy()
with fits.open(S/'exposure_0_100.fits') as h:lc=h['RATE'].data.copy();corrected=h[0].header.get('V_ZMAX')==100
if not preview:assert corrected
t=lc['TIME'];dt=lc['TIMEDEL'];edges=np.r_[t-dt/2,(t+dt/2)[-1]];expo=lc['EXPOSURE'];sun=sep(solar(2400000.5+51910+64.184/86400+t/86400),vec(RA,DEC));angles=separation(ev['RA'],ev['DEC'])
count=lambda mask:np.histogram(ev['TIME'][mask],bins=edges)[0]
nin=count(angles<=5);nout=count((angles>5)&(angles<=15));nhard=count((angles<=5)&(ev['ENERGY']>=1000))
ann=[]
for f in S.glob('exposure_*_100.fits'):
 if int(f.stem.split('_')[1])>=12:
  with fits.open(f) as h:
   if not preview:assert h[0].header.get('V_ZMAX')==100
   if 'EXPOSURE' in h['RATE'].columns.names:ann.append(h['RATE'].data['EXPOSURE'].copy())
annexpo=np.mean(ann,axis=0) if len(ann)==8 else expo.copy()
def scan(n,e,bootstrap=False):
 k=np.arange(20,len(n)-20);cn=np.cumsum(n);ce=np.cumsum(e);N=cn[-1];E=ce[-1]
 ll=xlogy(cn[k-1],cn[k-1]/ce[k-1])+xlogy(N-cn[k-1],(N-cn[k-1])/(E-ce[k-1]))
 null=float(xlogy(N,N/E));j=int(np.argmax(ll));best=int(k[j]);q=2*(ll-null);r1=cn[best-1]/ce[best-1];r2=(N-cn[best-1])/(E-ce[best-1]);ratio=r2/r1;error=ratio*np.sqrt(1/cn[best-1]+1/(N-cn[best-1]))
 support=k[2*(ll.max()-ll)<=1]
 out=dict(split_bin=best,met=float(edges[best]),date=date(edges[best]).isoformat(),rate_before=float(r1),rate_after=float(r2),rate_before_error=float(np.sqrt(cn[best-1])/ce[best-1]),rate_after_error=float(np.sqrt(N-cn[best-1])/(E-ce[best-1])),rate_ratio=float(ratio),ratio_error=float(error),two_delta_logL=float(q[j]),break_profile_1sigma_dates=[date(edges[support.min()]).isoformat(),date(edges[support.max()]).isoformat()],break_profile_1sigma_indices=support.tolist(),sun_at_break=float(sun[best]))
 if bootstrap:
  rng=np.random.default_rng(906);nn=rng.poisson(N/E*e,size=(3000,len(n)));cc=nn.cumsum(axis=1);nt=cc[:,-1,None];lc1=xlogy(cc[:,k-1],cc[:,k-1]/ce[k-1])+xlogy(nt-cc[:,k-1],(nt-cc[:,k-1])/(E-ce[k-1]));qs=2*(lc1.max(axis=1)-xlogy(nt[:,0],nt[:,0]/E))
  out['constant_rate_scan_bootstrap_p']=(1+int((qs>=q[j]).sum()))/3001;out['bootstrap_draws']=3000
 # Shape comparisons have different identifiability; Sun and date are correlated.
 models={}
 for label,x in [('linear_time',(t-t.mean())/t.std()),('linear_sun',(sun-sun.mean())/sun.std()),('inverse_sun',(1/sun-(1/sun).mean())/(1/sun).std())]:
  def score(beta):
   ew=e*np.exp(beta*x);return float(np.dot(n,x)-N*np.dot(ew,x)/ew.sum())
  beta=brentq(score,-8,8,xtol=1e-12);ew=e*np.exp(beta*x);mu=N*ew/ew.sum();L=float(np.sum(xlogy(n,mu)-mu))
  models[label]=dict(logL=L,AIC=4-2*L,slope=float(beta),success=True)
 mu=e*np.where(np.arange(len(n))<best,r1,r2);L=float(np.sum(xlogy(n,mu)-mu));models['step_time']=dict(logL=L,AIC=6-2*L,parameter_count=3)
 out['shape_models']=models
 return out
summary={'zenith_corrected':corrected,'days':len(nin),'median_daily_inner_counts':float(np.median(nin)),'inner':scan(nin,expo,True),'annulus':scan(nout,annexpo,True),'exposure_annulus_vs_center_ratio_range':[float((annexpo/expo).min()),float((annexpo/expo).max())]}
summary['annulus_with_center_exposure_sensitivity']=scan(nout,expo)
cut=summary['inner']['met'];source_stats=[];source_curves={}
for i,s in enumerate(sources(),1):
 if not (S/f'exposure_{i}_1000.fits').exists():continue
 ds=separation(ev['RA'],ev['DEC'],s['ra'],s['dec']);rec=dict(**s,archive_sep=float(separation(s['ra'],s['dec'],186.609,8.394)))
 for emin,rad in [(100,3),(1000,1)]:
  with fits.open(S/f'exposure_{i}_{emin}.fits') as h:
   if not preview:assert h[0].header.get('V_ZMAX')==100
   if 'EXPOSURE' not in h['RATE'].columns.names:continue
   ex=h['RATE'].data['EXPOSURE'].copy()
  n=count((ds<=rad)&(ev['ENERGY']>=emin));before=t<cut;N1=int(n[before].sum());N2=int(n[~before].sum());E1=float(ex[before].sum());E2=float(ex[~before].sum());r1=N1/E1;r2=N2/E2;ratio=r2/r1 if N1 else None
  rec[str(emin)]=dict(radius=rad,n_before=N1,n_after=N2,exposure_before=E1,exposure_after=E2,rate_before=r1,rate_after=r2,ratio=ratio,ratio_error=ratio*np.sqrt(1/N1+1/N2) if N1 and N2 else None,constant_rate_conditional_p=binomtest(N1,N1+N2,E1/(E1+E2)).pvalue if N1+N2 else None,complete_aperture=rec['archive_sep']+rad<=15)
  source_curves[(i,emin)]=(n,ex)
 source_stats.append(rec)
summary['sources']=source_stats
# Exclude the two spatially localized variable-source neighborhoods from the inner aperture.
mask=angles<=5
for s in sources():
 if s['assoc'] in ['3C 273','MG1 J123931+0443']:mask &= separation(ev['RA'],ev['DEC'],s['ra'],s['dec'])>3
nmask=count(mask);pre=t<cut;nm1,nm2=int(nmask[pre].sum()),int(nmask[~pre].sum());rm1,rm2=nm1/expo[pre].sum(),nm2/expo[~pre].sum()
summary['inner_excluding_variable_source_3deg_circles']=dict(counts_before=nm1,counts_after=nm2,ratio=float(rm2/rm1),ratio_error=float(rm2/rm1*np.sqrt(1/nm1+1/nm2)),exposure_note='Same centre exposure; diagnostic mask, not an absolute diffuse flux.')
if preview:
 dump('v2_preview.json',summary);print(json.dumps(summary,indent=2));sys.exit(0)
dump('v2_lightcurve.json',summary)
with (B/'outputs/daily_lightcurve.csv').open('w') as f:
 writer=csv.writer(f);writer.writerow(['met','date_utc','sun_deg','counts5','counts5_15','counts5_1000','exposure100','annulus_exposure100']);writer.writerows(zip(t,[date(z).isoformat() for z in t],sun,nin,nout,nhard,expo,annexpo))
fig,axs=plt.subplots(2,2,figsize=(14,9),layout='constrained');dates=[date(z) for z in t]
for row,(n,ex,label,color) in enumerate([(nin,expo,'Inner 5°','#245A81'),(nout,annexpo,'5–15° annulus','#A65735')]):
 rate=n/ex*1e6;error=np.sqrt(n)/ex*1e6
 for col,x in enumerate([dates,sun]):
  ax=axs[row,col];ax.errorbar(x,rate,yerr=error,fmt='o',ms=2.5,elinewidth=.65,color=color,alpha=.75);ax.set_ylabel(r'$N/\mathcal{E}$ [$10^{-6}$ cm$^{-2}$ s$^{-1}$]');ax.set_title(label,fontsize=16);ax.text(-.1,1.08,f'({chr(97+2*row+col)})',transform=ax.transAxes,fontweight='bold')
  if col==0:
   ax.axvline(date(cut),ls='--',color='black',lw=1);ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'));ax.set_xlabel('2026 date (UTC)')
  else:ax.set_xlabel('Sun separation [deg]');ax.axvline(25,ls=':',color='.4');ax.set_xlim(0,180)
for ext in ['png','pdf']:fig.savefig(B/'figures'/f'archive_lightcurve.{ext}',bbox_inches='tight')
plt.close(fig)
fig,axs=plt.subplots(3,4,figsize=(18,12),layout='constrained')
for i,(ax,s) in enumerate(zip(axs.flat,sources()),1):
 if s['assoc']=='3C 279':
  ax.axis('off');ax.text(.5,.6,'3C 279\n1° aperture outside archive\n3° aperture partly covered',ha='center',va='center',transform=ax.transAxes,fontsize=14);continue
 n,ex=source_curves[(i,1000)];starts=np.arange(0,len(n),14);nb=np.add.reduceat(n,starts);eb=np.add.reduceat(ex,starts);x=[date((edges[k]+edges[min(k+14,len(n))])/2) for k in starts]
 lower=np.where(nb>0,chi2.ppf(.158655,2*nb)/2,0);upper=chi2.ppf(.841345,2*(nb+1))/2;errors=np.array([nb-lower,upper-nb])/eb*1e8
 ax.errorbar(x,nb/eb*1e8,yerr=errors,fmt='o',ms=4,color='#245A81');ax.axvline(date(cut),color='.4',ls='--');ax.set_title(s['assoc'] or s['name'],fontsize=13);ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'));ax.set_ylabel(r'$>1$ GeV rate [$10^{-8}$]');ax.text(-.1,1.04,f'({chr(96+i)})',transform=ax.transAxes,fontweight='bold')
axs.flat[-1].set_visible(False)
for ext in ['png','pdf']:fig.savefig(B/'figures'/f'source_lightcurves.{ext}',bbox_inches='tight')
plt.close(fig)
# Exact exposure integration at every Part-A half boundary (separate gtbin FILE grid).
with fits.open(S/'split_exposure.fits') as h:sl=h['RATE'].data.copy()
P=json.loads((R/'science_progress.json').read_text());splits=[]
for e in P['windows']:
 if e['case']['part']!='A':continue
 a,b=e['case']['start'],e['case']['stop'];mid=(a+b)/2;halves=[]
 for l,r in [(a,mid),(mid,b)]:
  use=(sl['TIME']>=l)&(sl['TIME']<r);E=float(sl['EXPOSURE'][use].sum());mask=(ev['TIME']>=l)&(ev['TIME']<r);n=int((mask&(angles<=5)).sum());na=int((mask&(angles>5)&(angles<=15)).sum());su=float(sep(solar(np.array([2400000.5+51910+64.184/86400+(l+r)/2/86400])),vec(RA,DEC))[0]);halves.append(dict(start=l,stop=r,counts5=n,counts_annulus=na,exposure=E,rate=n/E,error=np.sqrt(n)/E,sun_deg=su))
 near,far=sorted(halves,key=lambda q:q['sun_deg']);ratio=near['rate']/far['rate'];splits.append(dict(label=e['case']['label'],halves=halves,sun_difference=far['sun_deg']-near['sun_deg'],near_far_ratio=ratio,error=ratio*np.sqrt(1/near['counts5']+1/far['counts5'])))
dump('v2_splits.json',splits);print(json.dumps(summary,indent=2))
