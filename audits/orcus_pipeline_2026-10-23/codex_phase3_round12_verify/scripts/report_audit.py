import json,hashlib,collections,xml.etree.ElementTree as ET,gzip,re,os,tarfile
from pathlib import Path
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=W/'RubinLAT_data/test_tmp_phase3/round12_replay'
baseline=json.loads((R/'baseline.json').read_text());report=(W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md').read_bytes();before=(R/'REPORT_phase3_before.md').read_bytes()
xml={}
for label in ('unset','set1','set2','set3','unset_initial','focused','focused_initial'):
 p=R/f'{label}.xml'
 if p.exists():
  e=ET.parse(p).getroot()[0];xml[label]={k:e.attrib[k] for k in ('tests','failures','errors','skipped')}
classed=json.loads((R/'path_classification.json').read_text());race=json.loads((R/'race_repeat.json').read_text());runtime=json.loads((R/'probe_runtime_check.json').read_text())
protected={k:hashlib.sha256((W/k).read_bytes()).hexdigest()==v for k,v in baseline['protected'].items()}
live={k:hashlib.sha256((W/k).read_bytes()).hexdigest()==v for k,v in baseline['live'].items() if not k.endswith('fermitools.lock')}
with (R/'prior_metadata.jsonl').open() as f:metadata_count=sum(1 for _ in f)
with gzip.open(R/'ignored_path_classification.jsonl.gz','rt') as f:
 ignored_rows=[json.loads(line) for line in f]
# Historical source counts are verified from archives, not the replay's diff script.
snap=json.loads((V/'snapshots.json').read_text());delta=snap['delta_11_12']
source_changed=[p for p in delta['changed'] if p.startswith(('code/','engine/')) and '/._' not in p]
source_new=[p for p in delta['new'] if p.startswith(('code/','engine/')) and '/._' not in p]
large=[r['path'] for r in classed if r['bytes']>1048576]
secret=json.loads((R/'secret_scan.json').read_text())
out=dict(original_junit=xml,original_race_repetitions=race['passed'],original_race_failed=race['failed'],original_race_run_entries=len(race['runs']),original_runtime_cases=len(runtime['cases']),path_counts=dict(collections.Counter(r['classification'] for r in classed)),path_total=len(classed),core_count=len((R/'core_paths.txt').read_text().splitlines()),optional_candidate_count=sum(r['classification']!='exclude' for r in classed),protected_count=len(protected),protected_unchanged=all(protected.values()),live_receipt_count=len(baseline['live']),live_checked_excluding_lock=len(live),live_unchanged=all(live.values()),metadata_entries=metadata_count,ignored_entries=len(ignored_rows),source_changed=source_changed,source_new=source_new,earlier_report_body_preserved=report.split(b'\n',1)[1].startswith(before.split(b'\n',1)[1]),large_nonignored=large,original_secret_scan=secret,original_fixture_count=len(json.loads((R/'external_fixture_manifest.json').read_text())))
(V/'report_counts.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='original_secret_scan'},indent=2))
