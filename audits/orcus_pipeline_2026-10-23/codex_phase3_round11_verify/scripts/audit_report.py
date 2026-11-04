"""Audit raw receipts and independently compare the snapshot/source diff."""
import ast
import difflib
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
import xml.etree.ElementTree as ET

OUT=Path(__file__).resolve().parents[1];W=OUT.parents[2]
E=W/'RubinLAT_data/test_tmp_phase3/round11_replay';OLD=OUT/'round10_snapshot'
sha=lambda p:hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
load=lambda p:json.loads(p.read_text())
base=load(E/'baseline.json');report=W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md'
text=report.read_text();section=text.split('## Round 11\n',1)[1]
source=dict(changed=[],added=[],snapshot_original_changes=[],protected={})
diff=''
for p,h in base['source_sha256'].items():
    if sha(OLD/p)!=h:source['snapshot_original_changes'].append(p)
    if sha(W/p)!=sha(OLD/p):source['changed'].append(p)
source['added']=[str(p.relative_to(W)) for area in ('engine','code') for p in (W/area).rglob('*')
    if p.is_file() and p.suffix in ('.py','.json','.yaml','.md','.sh') and str(p.relative_to(W)) not in base['source_sha256']
    and '__pycache__' not in p.parts]
for p in ['engine/r5_moon.py','engine/r5_neighbours.py','engine/r5_data.py','engine/tests/test_r5_round11.py']:
    a=(OLD/p).read_text() if p!='engine/tests/test_r5_round11.py' else ''
    b=(W/p).read_text()
    diff+=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='round10/'+p,tofile='round11/'+p))
(OUT/'independent_source.diff').write_text(diff)
source['recorded_diff_exact']=diff==(E/'source_changes.diff').read_text()
for p,h in base['protected'].items():
    source['protected'][p]=dict(round10_sha256=sha(OLD/p),current_sha256=sha(W/p),baseline_sha256=h,unchanged=sha(OLD/p)==sha(W/p)==h)
def funcs(path):
    tree=ast.parse(path.read_text());return {n.name:ast.dump(n,include_attributes=False) for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
a=funcs(OLD/'engine/r5_neighbours.py');b=funcs(W/'engine/r5_neighbours.py')
source['neighbour_functions_ast_equal']={k:a[k]==b[k] for k in a}
source['unchanged_warning_settings_source']=sha(OLD/'engine/r5_policy.py')==sha(W/'engine/r5_policy.py')
source['column_review']='Both ColDefs.__repr__ and ColDefs.info enumerate Astropy KEYWORD_ATTRIBUTES. Only SC_POSITION unit is deliberately replaced with resolved metadata. Independent cases cover 11 other schema differences.'
source['locations']=dict(resolver='engine/r5_moon.py:9',effective_resolution='engine/r5_moon.py:44',
    join='engine/r5_data.py:222',digest='engine/r5_data.py:304',moon='engine/r5_moon.py:92',
    warning='engine/r5_neighbours.py:100',final='engine/r5_runner.py:248',
    record_fingerprint='engine/r5_products.py:53',history='engine/r5_render.py:50')
(OUT/'source_review.json').write_text(json.dumps(source,indent=2))

def junit(path):
    root=ET.parse(path);cases=list(root.iter('testcase'))
    failed=[t.get('classname')+'::'+t.get('name') for t in cases if t.find('failure') is not None]
    errors=[t.get('classname')+'::'+t.get('name') for t in cases if t.find('error') is not None]
    skip=[t for t in cases if t.find('skipped') is not None]
    return dict(tests=len(cases),passed=len(cases)-len(failed)-len(errors)-len(skip),failed=len(failed),errors=len(errors),skipped=len(skip),failure_ids=failed)

audits=[]
def trace(claim,artifact,actual,passed,line):
    audits.append(dict(report_line=line,claim=claim,artifact=artifact,actual=actual,verified=bool(passed)))
after=load(E/'after_probes.json');before=load(E/'before_probes.json')
trace('Six original FT2 probes pass','after_probes.json:ft2_cases',len(after['ft2_cases']),len(after['ft2_cases'])==6 and all(x['actual_reject']==x['expected_reject'] for x in after['ft2_cases']),1658)
for epoch in (51910.25,51911.25):
    refs=[g['mjdrefi']+g['mjdreff'] for x in after['ft2_cases'] for g in x['decoded_geometry']]
    trace(str(epoch)+' epoch exercised','after_probes.json:ft2_cases[].decoded_geometry',epoch,epoch in refs,1658)
native=load(OUT/'native_results_v2.json')
trace('496,125 native rows / 31 decoded columns','after_probes.json:native_join; verifier native_results_v2.json',dict(rows=native['rows'],columns=len(native['columns'])),native['rows']==496125 and len(native['columns'])==31 and native['passed'],1658)
trace('One floating point MJD rounding unit','engine/r5_moon.py:22; same-scope controls',"tolerance = abs(np.spacing(max(abs(ref), abs(split))))",'tolerance = abs(np.spacing(max(abs(ref), abs(split))))' in (W/'engine/r5_moon.py').read_text(),1654)
parity=load(E/'warning_parity.json');new=load(OUT/'warning_results.json')
for key,expected,label in [('aperture_deg',1.,'1 degree aperture'),('emin_mev',1000.,'at or above 1 GeV'),('radius_deg',5.,'5 degree source radius'),('sigma',3.,'strict >3 sigma threshold')]:
    trace(label,'warning_parity.json:settings; warning_results.json:settings,boundaries',new['settings'][key],new['settings'][key]==parity['settings'][key]==expected and new['passed'],1664)
summary=load(E/'tests_summary.json')
for label,file,passed,failed in [('unset','unset.xml',717,0),('set','set.xml',717,0),('round10_negative','negative.xml',19,14),('before_fix','before_tests.xml',19,14)]:
    actual=junit(E/file)
    trace(f'{label}: {passed} passed / {failed} failed; zero errors/skips',file,actual,
        actual['passed']==passed and actual['failed']==failed and actual['errors']==actual['skipped']==0 and actual=={k:summary[label][k] for k in actual},1668)
    if label in ('unset','set'):
        log=(E/('tests_'+label+'.log')).read_text()
        trace(label+' two dependency warnings','tests_'+label+'.log',log.splitlines()[-1],re.search(r'717 passed, 2 warnings',log) is not None,1668)
focused=junit(E/'focused_v2.xml')
trace('99 passing Round-9/10/11 focused cases','focused_v2.xml',focused,focused['passed']==99 and focused['failed']==focused['errors']==0,1671)
newcases=[t for t in ET.parse(E/'unset.xml').iter('testcase') if t.get('classname')=='engine.tests.test_r5_round11']
trace('33 new cases pass','unset.xml:test_r5_round11',len(newcases),len(newcases)==33 and all(t.find('failure') is None and t.find('error') is None for t in newcases),1668)
trace('14 negative failure IDs match the pre-edit run','negative.xml; before_tests.xml',junit(E/'negative.xml')['failure_ids'],junit(E/'negative.xml')['failure_ids']==junit(E/'before_tests.xml')['failure_ids'],1668)
trace('Initial deepcopy/BufferedReader failed attempt retained','focused.log',"cannot pickle 'BufferedReader' instances","cannot pickle 'BufferedReader' instances" in (E/'focused.log').read_text(),1671)
archive=Path('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round10_worktree.tar.gz')
trace('Round-10 archive SHA256','phase3_round10_worktree.tar.gz',sha(archive),sha(archive)=='1d224af4d2489c37bf8e64d9618be3a1e620895ac23055835942ca598c8bd166',1668)
trace('163 original source/input files unchanged in scratch snapshot','baseline.json:source_sha256; independent snapshot hashes',len(base['source_sha256']),len(base['source_sha256'])==163 and not source['snapshot_original_changes'],1668)
trace('Three production changes and one new regression file','independent_source.diff; source_review.json',source['changed'],set(source['changed'])=={'engine/r5_data.py','engine/r5_moon.py','engine/r5_neighbours.py'} and source['recorded_diff_exact'] and source['added']==['engine/tests/test_r5_round11.py'],1673)
trace('Nine protected files unchanged','baseline.json:protected; independent Round-10 comparison',len(source['protected']),len(source['protected'])==9 and all(x['unchanged'] for x in source['protected'].values()),1673)
live=load(E/'live_baseline.json')['files'];changes=[p for p,h in live.items() if not (W/p).is_file() or sha(W/p)!=h]
trace('67 live state/log files unchanged','live_baseline.json; current read-only hashes',dict(count=len(live),changes=changes),len(live)==67 and not changes,1673)
count=0;changes=[];authorized=[]
with (E/'prior_metadata.jsonl').open() as f:
    for line in f:
        path,size,mtime,mode,inode=json.loads(line);count+=1;p=Path(path)
        try:
            s=p.lstat();same=[s.st_size,s.st_mtime_ns,s.st_mode,s.st_ino]==[size,mtime,mode,inode]
        except FileNotFoundError:same=False
        if not same:
            (authorized if p==report else changes).append(path)
trace('461,775 prior metadata entries unchanged except authorized report','prior_metadata.jsonl; current stat comparison',dict(entries=count,changes=changes,authorized=authorized),count==461775 and not changes,1673)
prior=(E/'REPORT_phase3_before.md').read_text().split('\n',1)[1]
trace('Earlier report body retained verbatim','REPORT_phase3_before.md; REPORT_phase3.md',hashlib.sha256(prior.encode()).hexdigest(),text.split('\n',1)[1].startswith(prior),1650)
trace('Two requested repairs complete','ft2_results_v2.json; warning_results.json',2,all(x['passed'] for x in load(OUT/'ft2_results_v2.json')) and new['passed'],1640)
trace('Ledger SHA256 unchanged','RubinLAT_data/state/ledger.sqlite3',sha(W/'RubinLAT_data/state/ledger.sqlite3'),sha(W/'RubinLAT_data/state/ledger.sqlite3')=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8',1673)
head=subprocess.check_output(['git','--no-optional-locks','rev-parse','HEAD'],cwd=W,text=True).strip()
trace('Project HEAD/index unchanged','baseline.json:head,index_sha256; .git/worktrees/orcus-pipeline',dict(head=head,index=sha(Path(base['index_path']))),sha(Path(base['index_path']))==base['index_sha256'] and head==base['head'],1673)
links=[]
for target in re.findall(r'\]\(([^)]+)\)',section):
    p=re.sub(r':\d+$','',target);links.append(dict(target=target,exists=Path(p).is_file()))
result=dict(traces=audits,all_numeric_claims_supported=all(x['verified'] for x in audits),links=links,
            all_links_exist=all(x['exists'] for x in links),
            historical_limits='Historical execution/no-network/no-fit assertions are supported by retained receipts and test fixtures; past system activity cannot be independently re-observed. Prior preservation inventory is metadata, not a content hash inventory. This verifier adds its own byte hashes for source/tests/report/evidence/live state.')
(OUT/'report_audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps(dict(trace_count=len(audits),unverified=[x['claim'] for x in audits if not x['verified']],all_links_exist=result['all_links_exist'],source_changes=source['changed'],source_added=source['added'])))
