import sys, json, xml.etree.ElementTree as ET
from pathlib import Path
root=Path(sys.argv[1]); out={}
for xml in sorted(root.glob('r5_runs/*/*/*/model*.xml')):
    wd=xml.parent; meta=wd/'prep_meta.json'
    rec=json.loads(meta.read_text())['recipe']['name'] if meta.exists() else '?'
    dur=None
    if meta.exists():
        m=json.loads(meta.read_text()); dur=m['met_stop']-m['met_start']
    t=ET.parse(xml).getroot(); free=[]; diffuse={}
    for s in t.iter('source'):
        for p in s.iter('parameter'):
            if p.get('free')=='1': free.append(f"{s.get('name')}:{p.get('name')}")
            if s.get('name') in ('GalDiffuse','IsoDiffuse') and p.get('name') in ('Prefactor','Normalization'):
                diffuse[s.get('name')]=(p.get('value'),p.get('free'))
    key=str(xml.relative_to(root))
    out[key]=dict(recipe=rec,duration=dur,n_free=len(free),free=free,diffuse=diffuse)
bad=[]
for k,v in out.items():
    if v['recipe']=='MEDIUM':
        nontarget=[f for f in v['free'] if not f.split(':')[0].startswith(('SN_','CCSN','R5')) and f.split(':')[1] not in ('Prefactor','Index') ]
    print(f"{v['recipe']:6} dur={v['duration']} {k.split('/',3)[-1]:22} nfree={v['n_free']} free={v['free']} diff={v['diffuse']}")
json.dump(out,open(sys.argv[2],'w'),indent=1)
