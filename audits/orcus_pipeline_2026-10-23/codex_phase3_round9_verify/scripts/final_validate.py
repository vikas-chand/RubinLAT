"""Validate delivery completeness, links, result counts and final preservation."""
import csv, hashlib, json, pathlib, re, datetime
B = pathlib.Path(__file__).resolve().parents[1]
W = B.parents[2]
def read(name):
    return json.loads((B / 'outputs' / name).read_text())
checks = {}
f = json.loads((B / 'findings.json').read_text())
report = (B / 'VERIFY_round9.md').read_text()
checks['first_line'] = report.splitlines()[0] == 'VERIFY: CONFIRMED_WITH_FINDINGS; findings 3 (blocking 1); confound verdict: time; live ledger sha unchanged: yes'
checks['findings_consistent'] = len(f['findings']) == f['findings_count'] == 3 and sum(x['blocking'] for x in f['findings']) == f['blocking_count'] == 1
missing = []
for doc in [B / 'VERIFY_round9.md', B / 'outputs' / 'INDEX.md']:
    for target in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        path = (doc.parent / target.split('#')[0]).resolve()
        if not path.exists():
            missing.append(str(path))
checks['all_report_and_index_links_exist'] = not missing
for item in f['findings']:
    for target in item['artifacts']:
        if not (B / target).exists():
            missing.append(target)
checks['finding_artifacts_exist'] = not missing
checks['observed_counts_exact'] = read('verification_summary.json')['counts_mismatches'] == []
rows = {}
for name in ['daily_lightcurve.csv', 'within_window_splits.csv', 'v4_table.csv', 'source_apertures.csv']:
    with (B / 'outputs' / name).open() as stream:
        rows[name] = len(list(csv.DictReader(stream)))
checks['all_required_rows_present'] = rows == {'daily_lightcurve.csv': 201, 'within_window_splits.csv': 14, 'v4_table.csv': 14, 'source_apertures.csv': 154}
checks['fermitools_under_three_hours'] = read('final_numbers.json')['fermitools_seconds'] < 10800
for name, expected in [('pytest_m1_current.log', '26 passed'), ('pytest_m1_round8.log', '26 failed'), ('pytest_fixture_reuse_set.log', '640 passed'), ('pytest_fixture_reuse_unset.log', '640 passed')]:
    checks[name] = expected in (B / 'outputs' / name).read_text()
pres = read('preservation.json')
checks['preservation'] = not any(pres[k] for k in ['hash_changes', 'evidence_stat_changes', 'unexpected_evidence_files']) and pres['live_ledger_unchanged']
sha = hashlib.sha256((W / 'RubinLAT_data/state/ledger.sqlite3').read_bytes()).hexdigest()
checks['final_live_ledger_sha'] = sha == 'd6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8'
out = dict(timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), checks=checks, all_passed=all(checks.values()), rows=rows, missing_links=missing, ledger_sha256=sha)
(B / 'outputs/final_validation.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
assert out['all_passed']
(B / 'WORK_STATE.txt').write_text('''COMPLETE: independent phase-3 round-9 verification, V1–V5.
Verdict: CONFIRMED_WITH_FINDINGS; 3 findings, 1 blocking; confound verdict: time.
Primary deliverables: VERIFY_round9.md and findings.json. Methods and complete artifact index: outputs/DETAILS.md and outputs/INDEX.md. All executed Python scripts and the shell environment entry point are retained under scripts/.

V1 DONE: independent Almanac solar positions, local JPL DE405 lunar vectors, Cartesian aperture counts, manual STG 13x13 model integration, cumulative GTI weights and exact 64-sign enumeration. Counts match exactly. Maximum Sun discrepancy 0.01002 deg; Moon blank/centre minima 11.942891/11.690847 deg; 2-degree disk lower bound 9.690847 deg. Model aperture difference <=0.00537%; central-square difference <=0.261881%; p=48/64=0.75; UL contrast 16.4082%.
V2 DONE: final direction-specific zenith-corrected exposures, 201 daily bins, 14 window splits, 154 source/window records, spatial residuals and provenance. Inner rate step +24.38 +/- 3.10% around June 15 (conditional date interval June 15–16), Sun ~99 deg. Above 1 GeV, 3C 273 ratio 2.338 +/- 0.421 and MG1 J123931+0443 ratio 3.942 +/- 1.205. Annular step date depends on exposure weighting. No processing/batch change found. v2_preview.* is superseded by v2_lightcurve.json.
V3 DONE: original round8 tar checked (SHA eb659119f31df0349e3a8cfc39166465e5ba3ed209efc576e4cecaced9396bdd); independent source diff and adversarial metadata test retained. Joining FT2 chunks silently discards a later chunk's incompatible EQUINOX. Native archive unaffected. All 26 M1 tests pass currently and fail on round8. Both pristine full-suite FGL settings: 479 passes, 165 commit-blocked fixture errors. Both runs with copied pre-existing toy baseline: 640 passes, 4 autofix failures; focused retry identifies explicit no-commit prohibition. No new commits made.
V4 DONE: all 14 floor/error distances, reconstructed MINUIT covariance, independent physical-template Hessian covariance. Physical Galactic–isotropic correlations -0.9692 to -0.9834; 9/11 late isotropic estimates within 0.033 reported sigma of floor. Original covariance was not saved; reconstruction is labeled. Diffuse columns are not a Sun metric.
V5 DONE: 374 numeric table cells match artifacts; all 106 numeric report lines traced. 'Sun threshold: measured' overstates the evidence; 'M1 done' has mixed-header validation caveat. Three findings in findings.json.

Preservation: all 750 baseline hashes and 306821 earlier-evidence file metadata pairs unchanged; no unexpected evidence files outside this output. Live ledger SHA remains d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8. No network, no commits, no pipeline/test/report/previous-evidence edits. Fermitools serial under live read-only-opened lock, activated threeML, scratch products only; total recorded Fermitools wall time 1287.4 s.
Final figures inspected; final report/index/artifact links and required table row counts validated in outputs/final_validation.json. No computation remains. If resumed, read VERIFY_round9.md, findings.json and outputs/final_validation.json first; do not rerun science unless a new issue requires it.
Completed UTC: ''' + out['timestamp_utc'] + '\n')
