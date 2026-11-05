"""Produce final verdict only after suites and preservation checks finish."""
import datetime
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

OUT=Path(__file__).resolve().parents[1];W=OUT.parents[2]
E=W/'RubinLAT_data/test_tmp_phase3/round11_replay'
load=lambda p:json.loads(p.read_text())
sha=lambda p:hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()

def summary(path):
    cases=list(ET.parse(path).iter('testcase'))
    failures=[x.get('classname')+'::'+x.get('name') for x in cases if x.find('failure') is not None]
    errors=[x.get('classname')+'::'+x.get('name') for x in cases if x.find('error') is not None]
    skips=[x for x in cases if x.find('skipped') is not None]
    return dict(tests=len(cases),passed=len(cases)-len(failures)-len(errors)-len(skips),
                failed=len(failures),errors=len(errors),skipped=len(skips),failure_ids=failures)

tests={k:summary(OUT/(k+'_v2.xml')) for k in ('unset','set','negative')}
expected=load(E/'tests_summary.json')['round10_negative']['failure_ids']
tests['negative_failure_ids_exact']=tests['negative']['failure_ids']==expected
assert tests['unset']['passed']==717 and tests['unset']['failed']==tests['unset']['errors']==tests['unset']['skipped']==0
assert tests['set']['passed']==716 and tests['set']['failed']==1 and tests['set']['errors']==tests['set']['skipped']==0
assert tests['set']['failure_ids']==['code.tests.test_store_scheduler::test_two_process_cap_race']
assert tests['negative']['failed']==14 and tests['negative']['passed']==19 and tests['negative']['errors']==tests['negative']['skipped']==0 and tests['negative_failure_ids_exact']
(OUT/'tests_summary.json').write_text(json.dumps(tests,indent=2))
baseline=load(OUT/'baseline.json');changes=[]
for rel,old in baseline['files'].items():
    p=W/rel
    if not p.is_file() or sha(p)!=old['sha256'] or p.stat().st_size!=old['bytes'] or p.stat().st_mtime_ns!=old['mtime_ns']:
        changes.append(rel)
git_changes=[p for p,h in baseline['git'].items() if sha(Path(p))!=h]
ledger=sha(W/'RubinLAT_data/state/ledger.sqlite3')
preservation=dict(checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    byte_hashes_checked=len(baseline['files']),changed_files=changes,git_changes=git_changes,
    live_ledger_sha256=ledger,live_ledger_sha_unchanged=ledger==baseline['live_ledger_sha256']=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8')
(OUT/'preservation.json').write_text(json.dumps(preservation,indent=2))
assert not changes and not git_changes and preservation['live_ledger_sha_unchanged']
ft2=load(OUT/'ft2_results_v2.json');edges=load(OUT/'edge_results_v3.json')
native=load(OUT/'native_results_v2.json');warning=load(OUT/'warning_results.json');report=load(OUT/'report_audit.json')
review=load(OUT/'source_review.json')
assert all(x['passed'] for x in ft2+edges) and native['passed'] and warning['passed']
assert report['all_numeric_claims_supported'] and report['all_links_exist']
assert review['recorded_diff_exact'] and all(x['unchanged'] for x in review['protected'].values())

race=load(OUT/'race_results.json')
assert race['reproduced'] and all(race['unchanged_since_round10'].values())
finding=dict(id='R11V-1',severity='low',blocking=False,category='test_reliability',
    claim='The two-process capacity regression reliably records one accepted and one blocked attempt.',
    evidence='The clean set-environment suite returned 716 passed/1 failed: the result file contained only BP, while the database contained exactly one attempt. A controlled independent two-process interleaving produced outcomes BP and OK, both exit codes 0 and one database attempt, yet the same read/overwrite result channel retained only BP. The test and store implementation are byte-identical to Round 10; isolated unmodified tests pass on both versions.',
    file='code/tests/test_store_scheduler.py',line=221,
    file_absolute=str(W/'code/tests/test_store_scheduler.py'),
    related_locations=[dict(file='code/tests/test_store_scheduler.py',line=223),dict(file='code/tests/test_store_scheduler.py',line=244)],
    artifacts=['tests_set_v2.log','set_v2.xml','race_results.json','scripts/race_check.py'],
    recommendation='Collect outcomes through a multiprocessing Queue or separate per-process files, and assert child exit codes. Avoid unsynchronized read_text/write_text on one result file.',
    blocking_scope='Pre-existing test-only flake; does not invalidate the two Round-11 repairs or demonstrate a scheduler capacity defect.')
result=dict(verdict='CONFIRMED_WITH_FINDINGS',findings_count=1,blocking_count=0,findings=[finding],
    live_ledger_sha256=ledger,live_ledger_sha_unchanged=True,
    completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    independent_probes=True,builder_probe_scripts_reused=False,
    scope=dict(ft2_cases=len(ft2),supplementary_cases=len(edges),native_rows=native['rows'],
               native_columns=len(native['columns']),warning_signs=['above','below'],
               protected_files=9,report_traces=len(report['traces']),byte_hashes_checked=len(baseline['files'])),
    tests=tests,
    artifacts=['ft2_results_v2.json','edge_results_v3.json','native_results_v2.json',
               'warning_results.json','source_review.json','independent_source.diff',
               'archive_review.json','report_audit.json','tests_summary.json','race_results.json','preservation.json'],
    limitations=[
        'No network or Fermitools were used. Unit tests and synthetic FITS/data probes validate these repairs; no likelihood fit was rerun.',
        'Earlier historical actions are assessed from retained receipts. The 461775-entry prior inventory is metadata; the verifier additionally checks its own byte hashes of source/tests/report/round11 evidence/live state and logs.',
        'Superseded verifier attempts are retained. Initial suite 675 passed/42 failed due to guard URI and dir_fd handling, then a set-catalog path assertion stopped the launcher. Corrected clean runs are 717/0 unset and 716/1 set, the latter yielding R11V-1. Initial schema fixtures were corrected after Astropy rewrote header edits; a supplementary control was corrected to use equal SC_POSITION unit representations. See harness_notes.json. No production/test/report/evidence changes were made.'
    ])
(OUT/'findings.json').write_text(json.dumps(result,indent=2)+'\n')
body='''VERIFY: CONFIRMED_WITH_FINDINGS; findings 1 (blocking 0); live ledger sha unchanged: yes

Independent verification of both Round-11 repairs is complete. No builder probe scripts were reused; all writes are confined to this verifier directory.

| id | severity | claim | evidence | file:line |
|---|---|---|---|---|
| R11V-1 | low; nonblocking | Existing concurrency test can fail despite correct capacity enforcement: its shared result-file updates race. Use a Queue or separate result files. | [Set-run failure](tests_set_v2.log); [independent reproduction](race_results.json): BP+OK, exit codes 0/0, one DB attempt, but file contains only BP. Test/store unchanged since Round 10. | code/tests/test_store_scheduler.py:221, :223, :244 |

**FT2 resolution:** 48 independent cases pass using four-HDU files, reordered columns, three rows per chunk and four chunks. They cover extension/primary precedence, both scalar/split epoch directions, frame aliases, TIMEZERO, every required family, m/km/missing units, contradictory encodings and last-chunk conflicts. Each checks resolved metadata through the Moon path; incompatible joins leave no output. Seven supplementary schema/tolerance controls pass. Native FSSC split/rejoin preserves **496,125 rows and all 31 decoded columns**, geometry and input SHA. See [FT2 results](ft2_results_v2.json), [supplementary results](edge_results_v3.json), and [native proof](native_results_v2.json).

**Warning:** Both signs match the brief exactly in the per-source field, immutable record, FINAL recomputation/promotion, history and HTML, including escaped source names. Identical inputs give exact Round-10 parity in every non-wording field. Aperture, energy cut, source selection and strict >3σ threshold are unchanged. Code/settings changes affect science identity; FINAL preserves the digest and fit reference. [Warning/identity evidence](warning_results.json).

**Review/report:** The saved diff matches the independently extracted Round-10 source; all nine protected files match. The archive comparison confirms only three production changes and the authorized report update, plus the new test file. All 29 report checks and links pass, including 67 live state/log files and 461,775 prior metadata entries. R9V-3 is now fixed. Historical 717/717 suite counts are supported by their logs; the independent set-run discrepancy is R11V-1. [Source review](source_review.json) · [Report audit](report_audit.json).

**Tests:** Clean-shell `engine/tests code/tests`: **717 passed / 0 failed unset; 716 / 1 set**, with two existing dependency warnings. The isolated failing test passes on both versions; the forced interleaving reproduces its lost result. New tests on Round 10 yield **14 expected failures / 19 passing controls**, no errors/skips; failing IDs match the pre-fix run. [Test summary](tests_summary.json).

**Preservation:** Source, tests, report, Round-11 evidence, live state/log bytes and git state match this verifier's baseline. Ledger SHA remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. No network, Fermitools or project commits. Superseded guard/fixture attempts are retained and explained in [findings.json](findings.json); the successful reruns above determine the verdict. [Final hashes](preservation.json).
'''
(OUT/'VERIFY_round11.md').write_text(body)
(OUT/'WORK_STATE.txt').write_text('COMPLETE: independent Round-11 verification\n'
    'VERDICT: CONFIRMED_WITH_FINDINGS; 1 low finding, 0 blocking.\n'
    '48 FT2 cases + 7 supplementary controls pass; native 496125 rows / 31 columns identical.\n'
    'Both warning signs exact; non-wording parity, identity/digest and FINAL/history/page paths pass.\n'
    'Suites: unset 717/0; set 716/1 (R11V-1, inherited test output race). Isolated current/old test passes; deterministic race reproduced.\n'
    'Round-10 new tests: 14 expected failures, 19 compatibility passes; no errors/skips.\n'
    'Report: 29 traces supported; protected files 9/9 unchanged.\n'
    f'Final preservation: {len(baseline["files"])} byte hashes unchanged; project git state unchanged.\n'
    'Live ledger SHA: '+ledger+' (unchanged).\n'
    'Deliverables: VERIFY_round11.md, findings.json, scripts/, JSON/log/FITS evidence.\n'
    'All writes under this directory; no network, Fermitools, or project commits.\n'
    'Initial verifier-only guard/fixture failures are retained and superseded; see findings.json limitations.\n'
    'No remaining work.\n')
print(json.dumps(dict(verdict=result['verdict'],findings=1,byte_hashes_checked=len(baseline['files']),live_ledger=ledger)))
