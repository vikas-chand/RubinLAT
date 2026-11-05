from pathlib import Path
import sqlite3,json,csv,hashlib,re,collections
V=Path(__file__).resolve().parents[1];W=V.parents[2];O=V/'outputs'
c=sqlite3.connect('file:'+str(O/'live_state_copy/ledger.sqlite3')+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
rows=[]
for event in c.execute("SELECT * FROM r5_events WHERE status='ACTIVE' ORDER BY orcus_id").fetchall():
 s=c.execute('SELECT * FROM r5_snapshots WHERE id=?',(event['snapshot_id'],)).fetchone();a=c.execute('SELECT anchor FROM r5_anchors WHERE orcus_id=? AND revision=?',(event['orcus_id'],event['anchor_revision'])).fetchone();p=json.loads(s['payload']);r=json.loads(s['raw']);r=r.get('source',r)
 rows.append(dict(orcus_id=event['orcus_id'],name=p['name'],class_label=json.loads(a[0])['class_row']['label'],classification=p.get('classification'),redshift=p.get('redshift'),redshift_origin=p.get('meta',{}).get('redshift_origin'),raw_redshift=r.get('redshift'),raw_redshift_origin=r.get('redshift_origin')))
counts={k:dict(total=sum(r['class_label']==k for r in rows),with_redshift=sum(r['class_label']==k and r['redshift'] is not None for r in rows)) for k in sorted(set(r['class_label'] for r in rows))}
(O/'census.json').write_text(json.dumps(dict(counts=counts,total=len(rows),with_redshift=[r for r in rows if r['redshift'] is not None],rows=rows),indent=2)+'\n')
with (O/'census.csv').open('w') as h:w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
p=Path('/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/heasarc_fermilgrb.csv');lines=p.read_text().splitlines();hits=[dict(line=i,text=s) for i,s in enumerate(lines,1) if 'GRB090902B' in s]
(O/'redshift_local.json').write_text(json.dumps(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),header=lines[0],hits=hits),indent=2)+'\n')
files=['engine/prep.py','engine/product_likelihood.py','engine/product_science.py','engine/product_render.py','engine/product_store.py','engine/product_validate.py','engine/products.py','engine/r5_recipes.py','engine/r5_render.py','engine/r5_state.py','engine/orcus.py','engine/connector.py','engine/rubinlat_search.py','engine/results.py']
terms=re.compile(r'PowerLaw|Prefactor|energy_flux|energyFlux|photon_flux|e2dnde|write_json|\.csv|reconcile|changed =|redshift|TS_g2|ul95|upper_limit|flux=|flux =')
text=['# Independently read source evidence (verbatim numbered excerpts)\n']
for fn in files:
 ls=(W/fn).read_text().splitlines();sel=set()
 for i,l in enumerate(ls):
  if terms.search(l):sel.update(range(max(0,i-1),min(len(ls),i+2)))
 text.append('\n## '+fn+'\n```text\n'+'\n'.join(f'{i+1}: {ls[i]}' for i in sorted(sel))+'\n```')
(O/'source_evidence.md').write_text('\n'.join(text)+'\n')
print(counts,len(rows));print(hits)
