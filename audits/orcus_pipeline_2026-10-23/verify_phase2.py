"""Read-only end-product audit; no Fermitools or HTTP. Run from the worktree."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import ast
import hashlib
import json
import bisect
import math
import sqlite3
import subprocess
import sys
import jsonschema
from PyPDF2 import PdfReader

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/'RubinLAT_data'
sys.path.insert(0,str(ROOT))
from engine.product_validate import check_fit,check_summary,check_printed_summary
cache={}
def sha(path):
    p=Path(path);key=(str(p.resolve()),p.stat().st_mtime_ns,p.stat().st_size)
    if key not in cache:
        h=hashlib.sha256()
        with p.open('rb') as f:
            for chunk in iter(lambda:f.read(4*1024*1024),b''):h.update(chunk)
        cache[key]=h.hexdigest()
    return cache[key]

class Links(HTMLParser):
    def __init__(self):super().__init__();self.urls=[]
    def handle_starttag(self,tag,attrs):
        self.urls += [v for k,v in attrs if k in ('href','src')]

def main():
    errors=[];events={};files=0;fits_checked=0;profiles_checked=0;bayesian_checked=0;inputs_checked=set();retained_inputs=set()
    baseline=json.loads((ROOT/'audits/orcus_pipeline_2026-10-23/phase2_baseline.json').read_text())
    db=sqlite3.connect('file:'+str(DATA/'state/ledger.sqlite3')+'?mode=ro',uri=True)
    rows=db.execute('SELECT * FROM items ORDER BY id').fetchall();db.close()
    ledger=hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()
    if ledger!=baseline['ledger_rows_sha256']:errors.append('Ledger rows changed')
    protected=['profiles.py','prep.py','fetch.py','connector.py','orcus.py','results.py','fgl_xml.py']
    protected.extend(p.name for p in (ROOT/'engine').glob('regress_*.py'))
    for name in protected:
        if sha(ROOT/'engine'/name)!=baseline['code']['engine/'+name]:errors.append('Protected code: '+name)
    before=ast.parse(subprocess.check_output(['git','-C',str(ROOT),'show','HEAD:engine/rubinlat_search.py'],text=True))
    after=ast.parse((ROOT/'engine/rubinlat_search.py').read_text())
    nodes=lambda tree:{n.name:ast.dump(n) for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
    old,new=nodes(before),nodes(after)
    if any(new.get(k)!=v for k,v in old.items()):errors.append('Legacy likelihood AST changed')
    schema=json.loads((ROOT/'engine/product.schema.json').read_text())
    for event in ('AT2026nlu','SN2017egm'):
        base=DATA/'products'/event;states={}
        for product in ('SUMMARY','IMAGE','POSITION','LIGHTCURVE','SPECTRUM','FLASH','COINCIDENCES','DATA'):
            path=base/product/(product+'.json')
            if not path.exists():errors.append(event+': missing '+product);continue
            r=json.loads(path.read_text());jsonschema.validate(r,schema);states[product]=r['status']
            for row in r['numbers'].get('rows',[]):
                ul=row.get('ul95_profile')
                if ul is not None:
                    profiles_checked+=1
                    grid=row['profile_flux'];values=row['profile_loglike'];codes=row['profile_fit_status']
                    valid=[i for i,v in enumerate(values) if v is not None and codes[i]==0]
                    peak=max(row['profile_peak_loglike'],max(values[i] for i in valid))
                    k=bisect.bisect_left(grid,ul)
                    if not 0<k<len(grid):errors.append(event+': profile UL outside grid')
                    elif any(codes[i]!=0 for i in range(max(valid,key=lambda i:values[i]),k+1)):
                        errors.append(event+': profile UL crosses failed fits')
                    else:
                        f=math.log(ul/grid[k-1])/math.log(grid[k]/grid[k-1])
                        delta=(1-f)*values[k-1]+f*values[k]-peak
                        if not math.isclose(delta,-1.355,abs_tol=1e-8):errors.append(event+': profile UL threshold mismatch')
                if row.get('ul95_bayesian') is not None:
                    bayesian_checked+=1;d=row['bayesian_diagnostics']
                    if d.get('peak_fitstatus')!=0 or d.get('ul_frac')!=.95 or d.get('ul_flux')!=row['ul95_bayesian']:
                        errors.append(event+': published Bayesian UL has invalid diagnostics')
            if product=='SUMMARY':
                errors.extend(event+': '+e for e in check_summary(r));fits_checked+=1
            if product in ('LIGHTCURVE','SPECTRUM'):
                for row in r['numbers'].get('rows',[]):
                    if row.get('TS_g2') is None:continue
                    prefix='bin' if product=='LIGHTCURVE' else 'band'
                    role=f"{prefix} {row['bin']} fitted model"
                    models=[f['path'] for f in r['files'] if f['role']==role]
                    if len(models)!=1:errors.append(event+': missing/ambiguous '+role);continue
                    errors.extend(event+': '+product+' '+str(row['bin'])+': '+e
                                  for e in check_fit(row,models[0],r['event']['source_name']))
                    fits_checked+=1
            if r['status']=='failed':errors.append(event+': failed '+product)
            prov=json.loads(Path(r['provenance']).read_text())
            for source in prov['inputs']:
                p=Path(source['path'])
                if p.is_file():
                    if sha(p)!=source['sha256']:errors.append(event+': changed input '+str(p))
                    inputs_checked.add(str(p))
                elif p.name=='srcmaps.fits' and (p.parent/'retention_manifest.json').is_file():
                    receipt=json.loads((p.parent/'retention_manifest.json').read_text())
                    if receipt.get('status')!='deleted' or receipt['file']['sha256']!=source['sha256']:
                        errors.append(event+': invalid retained-input receipt '+str(p))
                    retained_inputs.add(str(p))
                else:errors.append(event+': missing input '+str(p))
            for f in r['files']:
                files+=1
                if not Path(f['path']).is_file() or sha(f['path'])!=f['sha256']:
                    errors.append(event+': bad output '+f['path'])
            if prov['outputs']!=r['files']:errors.append(event+': provenance outputs disagree '+product)
        reports=sorted((base/'REPORT').glob('*_r*.json'),key=lambda p:int(p.stem.rsplit('_r',1)[1]))
        if not reports:errors.append(event+': report missing');continue
        report=json.loads(reports[-1].read_text());pdf=base/'REPORT'/report['pdf_filename']
        if sha(pdf)!=report['pdf_sha256']:errors.append(event+': report PDF hash')
        for product,h in report['product_hashes'].items():
            if sha(base/product/(product+'.json'))!=h:errors.append(event+': stale report '+product)
        reader=PdfReader(pdf);spaced=report['event']['name'];compact=spaced.replace(' ','')
        summary=json.loads((base/'SUMMARY/SUMMARY.json').read_text())
        best=max(summary['numbers']['rows'],key=lambda r:r['TS_g2'])
        errors.extend(event+': '+e for e in check_printed_summary(reader.pages[0].extract_text(),best))
        for field in ('/Title','/Subject','/Keywords'):
            if spaced not in reader.metadata[field] or compact not in reader.metadata[field]:
                errors.append(event+': PDF metadata '+field)
        a=json.loads((base/'orcus_annotation.json').read_text())
        if a['origin']!='fermilat' or any(isinstance(v,(dict,list)) for v in a['data'].values()):
            errors.append(event+': annotation shape')
        events[event]={'products':states,'report':str(pdf),'pages':len(reader.pages)}
    htmls=list((DATA/'site').rglob('*.html'))
    for page in htmls:
        parser=Links();parser.feed(page.read_text())
        for url in parser.urls:
            if not urlsplit(url).scheme and not (page.parent/unquote(url)).exists():errors.append('Broken link '+str(page)+': '+url)
        if '<footer>Generated UTC:' not in page.read_text():errors.append('No own timestamp: '+str(page))
    result={'errors':errors,'events':events,'output_files_checked':files,'analytic_fits_checked':fits_checked,
            'profile_limits_checked':profiles_checked,'accepted_bayesian_limits_checked':bayesian_checked,
            'unique_inputs_checked':len(inputs_checked),'retained_input_receipts_checked':len(retained_inputs),'html_pages_checked':len(htmls),
            'ledger_rows':len(rows),'ledger_rows_sha256':ledger,'protected_science_unchanged':not any('code' in x or 'AST' in x for x in errors)}
    print(json.dumps(result,indent=2));return bool(errors)

if __name__=='__main__':sys.exit(main())
