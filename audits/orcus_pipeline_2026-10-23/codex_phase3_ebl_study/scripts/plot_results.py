"""Publication style per ~/Desktop/Projects/reference_general_figure_style.md.
14a line styles distinguish attenuation models, 14h red data / blue spectral curves,
14i panel titles. No stochastic steps.
"""
from pathlib import Path
import os,json
S=Path(__file__).resolve().parents[1];O=S/'outputs';F=S/'figures'
os.environ['MPLCONFIGDIR']=str(O/'mplconfig')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from ebltable.tau_from_model import OptDepth
plt.rcParams.update({'font.family':'serif','font.size':16,'mathtext.fontset':'stix','axes.labelsize':18,'xtick.labelsize':14,'ytick.labelsize':14,'axes.linewidth':1.2,'xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,'xtick.major.width':1.2,'ytick.major.width':1.2,'xtick.major.size':6,'ytick.major.size':6,'xtick.minor.width':.8,'ytick.minor.width':.8,'xtick.minor.size':3,'ytick.minor.size':3,'xtick.minor.visible':True,'ytick.minor.visible':True,'lines.linewidth':1.8,'lines.markersize':6,'legend.fontsize':12,'legend.framealpha':.9,'legend.edgecolor':'0.6','legend.fancybox':False,'legend.borderpad':.4,'legend.handlelength':1.8,'legend.labelspacing':.3,'figure.facecolor':'white','savefig.facecolor':'white','savefig.dpi':300,'figure.dpi':150})
def load(n):return json.loads((O/n).read_text())
def export(fig,name):
 for ext in ['pdf','png']:fig.savefig(F/(name+'.'+ext),bbox_inches='tight',pad_inches=.03,dpi=300)
 plt.close(fig)
d=load('fermi_grid.json');e=np.array(d['energy_GeV']);zs=d['redshifts'];cols=plt.cm.viridis(np.linspace(.08,.92,len(zs)))
fig,axes=plt.subplots(1,2,figsize=(12.4,5.5));fig.subplots_adjust(bottom=.30,wspace=.26)
for j,z in enumerate(zs):
 for model,ls in [('dominguez','-'),('gilmore','--')]:
  tau=np.array(d['models'][model]['tau'][j]);axes[0].plot(e,tau,color=cols[j],ls=ls);axes[1].plot(e,np.exp(-tau),color=cols[j],ls=ls)
for ax in axes:ax.set_xscale('log');ax.set_xlim(.1,100);ax.set_xlabel(r'$E\;[\mathrm{GeV}]$');ax.minorticks_on()
axes[0].set_yscale('log');axes[0].set_ylim(1e-5,10);axes[0].set_ylabel(r'Optical depth $\tau(E,z)$');axes[0].axhline(1,color='.35',lw=1,ls=':')
axes[1].set_ylim(-.03,1.05);axes[1].set_ylabel(r'Transmission $\exp[-\tau(E,z)]$')
handles=[Line2D([],[],color=c,label=f'z = {z:g}') for c,z in zip(cols,zs)]
fig.legend(handles=handles,ncol=4,loc='lower center',bbox_to_anchor=(.5,.035))
axes[0].legend(handles=[Line2D([],[],color='.2',ls='-',label='Domínguez 2011'),Line2D([],[],color='.2',ls='--',label='Gilmore 2012')],loc='upper left')
export(fig,'ebl_optical_depth')

fig,axes=plt.subplots(1,3,figsize=(18,5.8));fig.subplots_adjust(bottom=.28,wspace=.28)
e=np.geomspace(.1,100,800);emev=e*1000;ebl=OptDepth.readmodel(model='dominguez')
titles=['SHORT: GRB 090902B','MEDIUM: field target','MEDIUM: 3C 273']
for ax,key,title in zip(axes,['short','medium','catalog'],titles):
 b=load(key+'_baseline.json');pts=load(key+'_spectrum_points.json');actual=load(key+'_actual_refits.json')
 def sed(par,z=0):
  row=next(r for r in load('model_spectral_curves.json')[key] if r['z']==z)
  return np.array(row['e2dnde'])
 ax.plot(e,sed(b),color='#24557a',label='Power law')
 if key=='short':models=[load('short_own_redshift_fit.json')]
 elif key=='medium':models=[a for a in actual['absorbed'] if a['z'] in [.5,1,2]]
 else:models=actual['absorbed']
 for r,ls in zip(models,['--',':','-.']):ax.plot(e,sed(r['free'],r['z']),color='#24557a',ls=ls,label=f"EBL refit, z = {r['z']:g}")
 vals=[]
 for r in pts:
  x=r['e_MeV']/1000;xerr=np.array([[x-r['emin_MeV']/1000],[r['emax_MeV']/1000-x]])
  if r['limit']:
   y=r.get('e2dnde_ul95_bayesian',r['e2dnde_ul95']);vals.append(y)
   ax.errorbar(x,y,xerr=xerr,yerr=.3*y,uplims=True,fmt='none',color='#a8433c',elinewidth=1.1,capsize=2)
  else:
   y=r['e2dnde'];vals.extend([r['e2dnde_hi'],max(r['e2dnde_lo'],y*.05)])
   ax.errorbar(x,y,xerr=xerr,yerr=[[max(0,y-r['e2dnde_lo'])],[max(0,r['e2dnde_hi']-y)]],fmt='o',mfc='#b65b50',mec='black',mew=.5,color='#a8433c',elinewidth=1.,capsize=2,ms=5)
 ax.set(xscale='log',yscale='log',xlim=(.1,100),xlabel=r'$E\;[\mathrm{GeV}]$',title=title)
 ax.set_ylim(min(vals)*.38,max(vals)*2.3);ax.minorticks_on()
 ax.set_ylabel(r'$E^2\,dN/dE\;[\mathrm{erg\,cm^{-2}\,s^{-1}}]$')
 ax.text(.04,.06,r'$\Gamma_{\rm PL} = %.3f$'%b['gamma']+'\n'+r'$N_{>10\,\mathrm{GeV},\,1^\circ} = %d$'%b['high_energy_counts']['10000.0']['within_1deg'],transform=ax.transAxes,fontsize=12)
 ax.legend(loc='upper center',bbox_to_anchor=(.5,-.18),ncol=1 if len(models)==1 else 2,fontsize=11)
export(fig,'spectra_with_fine_bins')
