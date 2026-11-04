"""Re-score raw saved QC, with a wider real-run inventory than the reported census.
No pipeline or round10 computation is imported. The report census is read only
after extracting and scoring the historical raw JSON, to compare coverage.
"""
from pathlib import Path
import json, math, hashlib, collections
V=Path(__file__).resolve().parents[1];W=V.parents[2];B=V.parent

def key(q):return hashlib.sha256(json.dumps(q,sort_keys=True,allow_nan=True).encode()).hexdigest()

def score(q):
    target={p['source'] for p in q['free_params'] if p['source'] not in ('GalDiffuse','IsoDiffuse') and not p['source'].startswith('4FGL ')}
    assert len(target)==1,target
    target=target.pop();bad=[];params=[]
    for p in q['free_params']:
        e=p.get('error');valid=isinstance(e,(float,int)) and math.isfinite(e) and e>0
        rules=[]
        for k,side in [('min','lower'),('max','upper')]:
            v=float(p['value']);b=float(p[k])
            if not math.isfinite(b):continue
            # Test normalized distance, and independently error-normalized distance.
            delta=abs(v-b)
            if delta/max(abs(v),abs(b),1e-30)<=.001:rules.append(side+'_relative')
            if valid and delta/e<=1:rules.append(side+'_1sigma')
        if not valid and (math.isfinite(float(p['min'])) or math.isfinite(float(p['max']))):rules.append('error_unreliable')
        exempt=p['source']==target and p['param']=='Prefactor' and bool(rules) and not any(r.startswith('upper') or r=='error_unreliable' for r in rules)
        failed=bool(rules) and not exempt
        if failed:bad.append(p['source']+':'+p['param'])
        params.append(dict(p,rules=rules,exempt=exempt,failed=failed))
    return dict(status='FAIL' if bad else q['status'],bad=bad,parameters=params)

def main():
    files={};roots={4:['r5_products','r5_runs'],5:['science','science_relocated','superseded_startup_probe/science','storage_projection_copy','storage_projection_LONG_copy'],6:['science','superseded_numeric_probe/science'],7:[],8:['science'],9:['science','failed_aux_attempt','failed_capacity_attempt','preflight_sc_horizon']}
    for n,dirs in roots.items():
        base=B/f'round{n}_replay'
        for d in dirs:
            for f in (base/d).rglob('*.json'):
                if 'execution' not in f.parts and not f.name.startswith('._'):files[f]=n
        # Include all top-level small JSON receipts, not just *progress.json.
        for f in base.glob('*.json'):
            if (f.stat().st_size<8_000_000 or f.name.endswith('progress.json')) and not f.name.startswith('._'):files[f]=n
    for n in (5,6):
        for f in (B/f'round{n}_replay').glob('superseded*/*progress.json'):files[f]=n
    files[W/'audits/orcus_pipeline_2026-10-23/phase3_round4_progress.json']=4
    found=[];scanned=[];unresolved=[]
    def walk(value,ptr,recipe,diagnostic,file,n):
        if isinstance(value,list):
            for i,c in enumerate(value):walk(c,ptr+'/'+str(i),recipe,diagnostic,file,n)
        if not isinstance(value,dict):return
        rr=value.get('recipe');rr=rr.get('name') if isinstance(rr,dict) else rr
        if rr in ('SHORT','MEDIUM','LONG'):recipe=rr
        interval=value.get('interval',{});rr=interval.get('recipe',{}) if isinstance(interval,dict) else {}
        if isinstance(rr,dict) and rr.get('name') in ('SHORT','MEDIUM','LONG'):recipe=rr['name']
        label=value.get('label',value.get('control',value.get('case',{}).get('label','')))
        if isinstance(label,str):
            if label.startswith('medium') or (n==9 and label.startswith('A_')):recipe='MEDIUM'
            elif label.startswith('long'):recipe='LONG'
            elif n==9 and label.startswith('B_'):recipe='SHORT'
        if value.get('run_dir'):
            meta=Path(value['run_dir'])/'prep_meta.json'
            if meta.is_file():recipe=json.loads(meta.read_text()).get('recipe',{}).get('name',recipe)
        if 'free_params' in value and 'status' in value:
            if not value['free_params']:return
            try:new=score(value)
            except AssertionError:
                unresolved.append(dict(file=str(file),pointer=ptr,reason='not single-target QC'));return
            found.append(dict(round=n,recipe=recipe,diagnostic=diagnostic,hash=key(value),raw=value,new=new,file=str(file.relative_to(W)),pointer=ptr))
            return
        for k,c in value.items():
            if k=='round6_numbers':continue  # explicitly identified historical comparison
            walk(c,ptr+'/'+k,recipe,diagnostic or k in ('diffuse','nuisance_calls'),file,n)
    for f,n in sorted(files.items()):
        try:d=json.loads(f.read_text())
        except (ValueError,OSError):continue
        recipe=None
        for parent in [f.parent,*f.parents]:
            if parent==B or parent==W:break
            meta=parent/'prep_meta.json'
            if meta.is_file():recipe=json.loads(meta.read_text()).get('recipe',{}).get('name');break
        walk(d,'',recipe,False,f,n);scanned.append(str(f.relative_to(W)))
    known=collections.defaultdict(set)
    for o in found:
        if o['recipe']:known[o['hash']].add(o['recipe'])
    rows={}
    for o in found:
        if not o['recipe'] and len(known[o['hash']])==1:o['recipe']=next(iter(known[o['hash']]))
        k=(o['round'],o['recipe'],o['diagnostic'],o['hash'])
        if k not in rows:rows[k]=dict(round=o['round'],recipe=o['recipe'],diagnostic=o['diagnostic'],hash=o['hash'],old=o['raw']['status'],new=o['new']['status'],changed=o['raw']['status']!=o['new']['status'],raw=o['raw'],parameters=o['new']['parameters'],references=[])
        rows[k]['references'].append(dict(file=o['file'],pointer=o['pointer']))
    reported=json.loads((B/'round10_replay/rescoring.json').read_text())
    claimed={(r['round'],r['recipe'],r['diagnostic'],key(r['old_qc'])):r for r in reported['rows']}
    # Every reported QC is independently read via its source references above.
    absent=sorted(str(k) for k in set(claimed)-set(rows));differences=[]
    for k,r in claimed.items():
        if k in rows and rows[k]['new']!=r['new']:differences.append(dict(key=str(k),independent=rows[k]['new'],reported=r['new']))
    def census(subset):
        out={}
        for r in subset:
            k=('diagnostic/' if r['diagnostic'] else 'recipe/')+str(r['recipe'])
            d=out.setdefault(k,dict(unique=0,old_pass=0,new_pass=0,changed=0,occurrences=0))
            d['unique']+=1;d['old_pass']+=r['old']=='PASS';d['new_pass']+=r['new']=='PASS';d['changed']+=r['changed'];d['occurrences']+=len(r['references'])
        return out
    additions=[v for k,v in rows.items() if k not in claimed]
    # Separate copied historical QC from truly additional fit payloads.
    reported_hashes={k[3] for k in claimed}
    novel=[v for v in additions if v['hash'] not in reported_hashes]
    zero=dict(status='PASS',free_params=[dict(source='target',param='Prefactor',value=0.,error=.2,min=0.,max=1e6)])
    scoped=[]
    for k in claimed:
        if k in rows:
            r=dict(rows[k]);r['references']=[x for x in r['references'] if x['file'] in reported['scanned_files']];scoped.append(r)
    ref_errors=[];ref_duplicates=[]
    for r in reported['rows']:
        refs=[(x['file'],x['json_pointer']) for x in r['references']]
        if len(refs)!=len(set(refs)):ref_duplicates.append(refs)
        for f,ptr in refs:
            raw=json.loads((W/f).read_text())
            for k in ptr.split('/')[1:]:raw=raw[int(k)] if isinstance(raw,list) else raw[k]
            if raw!=r['old_qc']:ref_errors.append([f,ptr])
    result=dict(method=__doc__,scanned_files=scanned,reported_scope=census(scoped),broader_scope=census(rows.values()),reported_missing_from_raw=absent,verdict_disagreements=differences,additional_payloads=additions,novel_payloads=novel,unresolved=unresolved,zero_target_valid_error=score(zero),raw_reference_mismatches=ref_errors,duplicate_references=ref_duplicates,rows=list(rows.values()))
    (V/'p6_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('scanned_files','rows','additional_payloads','novel_payloads')},indent=2));print('novel',len(novel));
    for r in novel:print(r['round'],r['recipe'],r['old'],r['new'],r['references'][:2])

if __name__=='__main__':main()
