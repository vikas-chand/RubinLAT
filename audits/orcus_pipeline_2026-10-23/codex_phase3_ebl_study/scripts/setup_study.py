"""Copy only required saved inputs and query the scratch ledger; no source writes."""
from pathlib import Path
import json,hashlib,shutil,sqlite3,csv,collections,xml.etree.ElementTree as ET
S=Path(__file__).resolve().parents[1]; W=S.parents[2]; O=S/'outputs'
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def save(name,x): (O/name).write_text(json.dumps(x,indent=2)+'\n')
c=sqlite3.connect(f'file:{O}/live_state_copy/ledger.sqlite3?mode=ro',uri=True)
rows=[]
for id,status,payload,raw,anchor in c.execute('select e.orcus_id,e.status,s.payload,s.raw,a.anchor from r5_events e join r5_snapshots s on s.id=e.snapshot_id join r5_anchors a on a.orcus_id=e.orcus_id and a.revision=e.anchor_revision where e.status="ACTIVE"'):
 p=json.loads(payload);r=json.loads(raw);r=r.get('source',r);a=json.loads(anchor)
 rows.append(dict(id=id,name=p['name'],classification=p.get('classification'),class_label=a['class_row']['label'],redshift=p.get('redshift'),redshift_origin=p.get('meta',{}).get('redshift_origin'),raw_redshift=r.get('redshift'),raw_redshift_origin=r.get('redshift_origin')))
assert len(rows)==48
save('live_redshifts.json',rows)
with open(O/'live_redshifts.csv','w') as f:
 cw=csv.DictWriter(f,fieldnames=list(rows[0]));cw.writeheader();cw.writerows(rows)
print('REDSHIFTS',collections.Counter((r['class_label'],r['redshift'] is not None) for r in rows));print('WITH_Z',[r for r in rows if r['redshift'] is not None])
origins={
 'short':Path('/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_r6_isoedisp'),
 'medium':W/'RubinLAT_data/test_tmp_phase3/round6_replay/science/r5_runs/medium_native/cum',
 'catalog':W/'RubinLAT_data/test_tmp_phase3/round10_replay/science/runs/target_june'}
configs={}
for key,src in origins.items():
 dest=O/'windows'/key;dest.mkdir(parents=True,exist_ok=True)
 names=['ft2.fits','ltcube.fits','gtmktime.fits','prep_meta.json','model.xml']
 names+=['diffrsp.fits','expmap.fits','model_fitted.xml','gate.json'] if key=='short' else ['ccube.fits','srcmaps.fits','bexpmap.fits','model_g2.xml','model_free.xml']
 manifest={}
 for name in names:
  p=src/name
  if not p.exists():continue
  shutil.copyfile(p,dest/name);manifest[name]=dict(source=str(p),sha256=sha(p),bytes=p.stat().st_size)
 model='model_fitted.xml' if key=='short' else 'model_free.xml'
 target=ET.parse(src/'model.xml').getroot().find('source').get('name')
 if key=='catalog': target='4FGL J1229.0+0202'
 configs[key]=dict(origin=str(src),run=str(dest),target=target,model=model,manifest=manifest,redshift=1.822 if key=='short' else (.158 if key=='catalog' else None),redshift_status='Verified: local heasarc_fermilgrb.csv:165' if key=='short' else ('Unknown locally; illustrative grid' if key=='medium' else '0.158 from brief; independent local verification unavailable'))
 print(key,target,src)
save('windows.json',configs)
protected=json.loads((W/'RubinLAT_data/test_tmp_phase3/round10_replay/baseline.json').read_text())['protected']
save('protected_before.json',{p:sha(W/p) for p in protected})
(S/'WORK_STATE.txt').write_text('E1: plain PL verified. Live ledger hashed and copied; E4 exported.\nSaved SHORT GRB090902B, detected MEDIUM MG1 field target, and June 3C273 field copied.\nNext: EBL cross-implementation grids, response study, spectral-bin likelihood fits.\nAll writes restricted to this study; no network, source edits, commits or tests.\nFermitools evaluations not yet started.\n')
