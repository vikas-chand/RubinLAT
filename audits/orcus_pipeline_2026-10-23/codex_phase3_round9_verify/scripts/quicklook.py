import json, pathlib
from astropy.io import fits
B=pathlib.Path(__file__).resolve().parents[1];R=B.parent/'round9_replay'
p=json.loads((R/'science_progress.json').read_text())
print('RECIPE',p['windows'][0]['plan']['windows']['cum']['recipe'])
print('QC',p['windows'][0]['diffuse'])
for f in [R/'science/archive/ph_0000.fits',R/'science/archive/ft2.fits',pathlib.Path('/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem/JPLEPH.405')]:
 print('\nFILE',f)
 with fits.open(f) as hd:
  for h in hd:
   print(h.name,str(None if h.data is None else h.data.shape));print(repr(h.header))
   if getattr(h,'columns',None) is not None:print(h.columns)
   if 'JPLEPH' in str(f) and h.data is not None:print(h.data[:1])
