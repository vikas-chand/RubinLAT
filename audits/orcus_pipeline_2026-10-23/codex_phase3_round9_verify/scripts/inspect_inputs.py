import os, json, hashlib, pathlib
from astropy.io import fits
B=pathlib.Path(__file__).resolve().parents[1]; W=B.parents[2]; R=B.parent/'round9_replay'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
ledger=W/'RubinLAT_data/state/ledger.sqlite3'
assert sha(ledger)=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8'
protected={}
for root in [W/'engine',W/'code',W/'audits',W/'RubinLAT_data/state',W/'RubinLAT_data/logs']:
 for p in root.rglob('*'):
  if p.is_file():protected[str(p)]=sha(p)
for p in R.glob('*'):
 if p.is_file():protected[str(p)]=sha(p)
(B/'outputs/baseline_hashes.json').write_text(json.dumps(protected,indent=2))
metadata={}
for root in [W/'RubinLAT_data/test_tmp_phase3']:
 for p in root.rglob('*'):
  if B in p.parents:continue
  if p.is_file():
   st=p.stat();metadata[str(p)]=[st.st_size,st.st_mtime_ns]
(B/'outputs/baseline_evidence_stat.json').write_text(json.dumps(metadata))
P=json.loads((R/'science_progress.json').read_text())
out={'ledger':sha(ledger),'window_keys':list(P['windows'][0]),'example':P['windows'][0]}
out['headers']={}
paths=[R/'science/archive/ph_0000.fits',R/'science/archive/ft2.fits',pathlib.Path(P['windows'][0]['run_dir'])/'roi_counts/frozen_model_counts.fits',pathlib.Path(P['windows'][0]['run_dir'])/'gtmktime.fits',pathlib.Path('/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem/JPLEPH.405')]
for p in paths:
 if p.exists():
  with fits.open(p) as h:out['headers'][str(p)]=[{'name':x.name,'shape':str(None if x.data is None else x.data.shape),'header':str(x.header),'cols':str(getattr(x,'columns',''))} for x in h]
out['ephemeris_cache']={str(p):p.read_text(errors='replace') for p in pathlib.Path('/Users/salim/.astropy/cache/download/url').glob('*/url')}
(B/'outputs/input_inventory.json').write_text(json.dumps(out,indent=2,default=str))
print(json.dumps({'ledger':out['ledger'],'protected':len(protected),'evidence_files':len(metadata),'ephemeris_cache':out['ephemeris_cache']},indent=2))
print('RECIPE',P['windows'][0]['plan']['windows']['cum']['recipe'])
print('EXAMPLE DIFFUSE',P['windows'][0]['diffuse'])
for path,hdus in out['headers'].items():print(path,[(h['name'],h['shape']) for h in hdus])
