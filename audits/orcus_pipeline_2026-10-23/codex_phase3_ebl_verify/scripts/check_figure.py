"""Read PNG pixels to verify data points and Bayesian UL against JSON; no rendering/editing."""
from pathlib import Path
from PIL import Image
import numpy as np,json
from scipy.ndimage import label,find_objects
V=Path(__file__).resolve().parents[1];S=V.parent/'ebl_study';O=V/'outputs'
a=np.array(Image.open(S/'figures/spectra_with_fine_bins.png').convert('RGB'));b=(a.min(2)<90)&(a.max(2)-a.min(2)<20)
# Axes spines are long monochrome lines; group adjacent pixels into a single line.
def groups(indices):return [v for v in np.split(indices,np.where(np.diff(indices)>1)[0]+1) if len(v)]
hr=groups(np.where(b.sum(1)>.7*a.shape[1])[0]);top=float(np.mean(hr[0]));bottom=float(np.mean(hr[-1]));vr=groups(np.where(b[int(top)+10:int(bottom)-10].sum(0)>.95*(bottom-top-20))[0]);edges=[float(np.mean(v)) for v in vr]
fill=np.all(abs(a.astype(int)-np.array([182,91,80]))<8,axis=2);labs,n=label(fill);markers=[]
for i,s in enumerate(find_objects(labs),1):
 yy,xx=np.where(labs[s]==i)
 if len(xx)>12:markers.append((float(np.mean(xx)+s[1].start),float(np.mean(yy)+s[0].start)))
red=(a[:,:,0]>130)&(a[:,:,0]>a[:,:,1]*1.4)&(a[:,:,1]<125)&(a[:,:,2]<125)
result=dict(image_shape=list(a.shape),spines_y=[top,bottom],spines_x=edges,filled_markers=len(markers),points=[])
assert len(edges)==6 and len(markers)==25
for j,k in enumerate(['short','medium','catalog']):
 pts=json.loads((S/'outputs'/(k+'_spectrum_points.json')).read_text());vals=[]
 for r in pts:
  vals.extend([r.get('e2dnde_ul95_bayesian',r['e2dnde_ul95'])] if r['limit'] else [r['e2dnde_hi'],max(r['e2dnde_lo'],r['e2dnde']*.05)])
 ylo,yhi=min(vals)*.38,max(vals)*2.3;left,right=edges[2*j:2*j+2]
 for i,r in enumerate(pts):
  y=r.get('e2dnde_ul95_bayesian',r['e2dnde_ul95']) if r['limit'] else r['e2dnde'];x=r['e_MeV']/1000
  px=left+np.log10(x/.1)/3*(right-left);py=bottom-np.log(y/ylo)/np.log(yhi/ylo)*(bottom-top)
  if r['limit']:
   # Horizontal red error bar passes through the upper-limit y and x position.
   yy,xx=np.where(red[max(0,round(py)-4):round(py)+5,round(px)-15:round(px)+16]);err=float(np.min(np.hypot(xx-15,yy-4)))
  else:err=min(float(np.hypot(mx-px,my-py)) for mx,my in markers if left<mx<right)
  result['points'].append(dict(window=k,bin=i,limit=r['limit'],expected_pixel=[px,py],nearest_pixel_error=err))
result['maximum_pixel_error']=max(r['nearest_pixel_error'] for r in result['points']);assert result['maximum_pixel_error']<2
(O/'figure_pixel_check.json').write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items() if k!='points'})
