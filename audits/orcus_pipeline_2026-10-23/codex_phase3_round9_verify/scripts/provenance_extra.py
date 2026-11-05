"""Native-header provenance and event-bit distributions across the June boundary."""
from primitives import *
from astropy.coordinates import SkyCoord
from astropy import units as u
out={'galactic_latitude_deg':float(SkyCoord(RA*u.deg,DEC*u.deg).galactic.b.deg),'native_headers':{}}
cut=803187160
for name in ['ph_0000.fits','ft2.fits']:
 with fits.open(R/'science/archive'/name) as h:
  out['native_headers'][name]=[{k:hd.header[k] for k in ['DATE','DATE-OBS','DATE-END','CREATOR','ORIGIN','PROC_VER','PASS_VER','FILENAME','MJDREFI','MJDREFF','TIMESYS','TIMEUNIT','RADECSYS','EQUINOX'] if k in hd.header} for hd in h]
with fits.open(B/'scratch/archive_lc/good.fits') as h:ev=h[1].data.copy()
out['event_selections']={}
for tag,mask in [('before',ev['TIME']<cut),('after',ev['TIME']>=cut)]:
 rows=ev[mask];rec={'N':len(rows),'zenith_max':float(rows['ZENITH_ANGLE'].max()),'energy_minmax':[float(rows['ENERGY'].min()),float(rows['ENERGY'].max())]}
 for name in ['EVENT_CLASS','EVENT_TYPE','CONVERSION_TYPE']:
  arr=rows[name]
  if arr.ndim==2:arr=np.sum(arr.astype(np.uint64)*(2**np.arange(arr.shape[1]-1,-1,-1,dtype=np.uint64)),axis=1)
  vals,counts=np.unique(arr,return_counts=True);rec[name]={str(v):int(n) for v,n in zip(vals,counts)}
 out['event_selections'][tag]=rec
dump('provenance_extra.json',out);print(json.dumps(out,indent=2))
