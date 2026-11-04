"""Verify Round-6 receipts, preservation and final source; append the audit report."""
from pathlib import Path
import ast,hashlib,json,math,os,re,sys
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'RubinLAT_data/test_tmp_phase3/round6_replay';DATA=BASE/'science'
os.environ.update(RUBINLAT_DATA=str(DATA),RUBINLAT_FGL='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit')
sys.path[:0]=[str(ROOT),str(ROOT/'engine')]
from engine.r5_identity import code_stamp,same_execution
from engine.product_store import file_record
from engine.r5_products import path_tree
from engine.product_validate import check_fit

def read(p):return json.loads(Path(p).read_text())
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for x in iter(lambda:f.read(8*1024*1024),b''):h.update(x)
    return h.hexdigest()
def link(p,label=None):
    p=Path(p);return f'[{label or p.name}]({p})'
def line(path,needle):
    return next(i for i,s in enumerate((ROOT/path).read_text().splitlines(),1) if needle in s)
def num(v):return '—' if v is None else f'{v:.9g}' if isinstance(v,(float,int)) else str(v)

def main():
    result=read(BASE/'science_progress.json');assert result['status']=='complete'
    baseline=read(BASE/'baseline.json');stamp=code_stamp(ROOT)
    changed=[p for p,h in baseline['evidence'].items() if not (ROOT/p).is_file() or sha(ROOT/p)!=h]
    protected={p:sha(ROOT/p)==h for p,h in baseline['protected'].items()}
    execution=all(same_execution(stamp,c['execution']) for c in result['controls']) and same_execution(stamp,result['execution'])
    copied=all(sha(DATA/'execution'/p)==h for p,h in stamp['source_files'].items())
    ledger=sha(ROOT/'RubinLAT_data/state/ledger.sqlite3')
    errors=[];records=0;analytic=0
    for c in result['controls']:
        r=path_tree(DATA,read(c['record_path']));records+=1;n=r['numbers']
        for f in r['inputs']+n.get('models',[]):
            if sha(f['path'])!=f['sha256']:errors.append(f['path'])
        fixed=next((m['path'] for m in n.get('models',[]) if Path(m['path']).name=='model_g2.xml'),None)
        if fixed:
            errors+=check_fit(dict(n,emin_mev=100.,emax_mev=1e5),fixed,r['event']['source_name']);analytic+=1
        if n.get('TS_free') is not None:
            assert sha(fixed)==n['model_g2_sha256_before_refit']==n['model_g2_sha256_after_refit']
        if n['outcome']=='excluded_sun':
            assert all(n.get(k) is None for k in ('TS_g2','TS_free','photon_flux','ul95_profile')) and r['run_dir'] is None
    invariant=dict(live_ledger_sha256=ledger,live_ledger_unchanged=ledger==baseline['ledger_sha256'],
        prior_evidence_files=len(baseline['evidence']),prior_evidence_changed=changed,protected=protected,
        final_execution_unchanged=execution,source_snapshot_matches=copied,records_verified=records,
        analytic_XML_flux_checks=analytic,artifact_errors=errors,dep_set_sha=stamp['dep_set_sha'])
    (BASE/'invariants.json').write_text(json.dumps(invariant,indent=2)+'\n')
    assert not changed and all(protected.values()) and execution and copied and not errors and invariant['live_ledger_unchanged'],invariant
    log=(BASE/'pytest_final.txt').read_text();match=re.search(r'(\d+) passed',log);assert match and not re.search(r'\d+ failed',log)
    tests=int(match[1]);assert tests==589,tests
    negative=(BASE/'pytest_negative_round5_final.txt').read_text();assert '22 failed' in negative and 'ERROR collecting' not in negative
    foot=read(BASE/'footprint.json');assert all(c['exit_code']==0 for c in foot['commands'].values()) and foot['git_index_unchanged']
    superseded=read(BASE/'superseded_numeric_probe/science_progress.json')
    old_fits=len(superseded['controls']);old_calls=len(superseded['kernel_calls']);old_wall=sum(c['wall_seconds'] for c in superseded['controls'])
    testpath='engine/tests/test_r5_round6.py'
    specs=[('R5-1','test_R5_1_live_catalog_error_exit_and_heartbeat','engine/r5_daemon.py','def validate_catalog'),
           ('R5-2','test_R5_2_only_explicit_saved_default_evolves_and_legacy_is_explicit','engine/r5_daemon.py','persisted={**saved'),
           ('R5-3','test_R5_3_medium_CLI_cut_reaches_record','engine/r5_runner.py','effective=self.effective_policies'),
           ('P1','test_P1_runner_final_recomputes_exclusion_and_page','engine/r5_recipes.py','time_filter+='),
           ('P2','test_P2_LONG_real_adapter_threshold_and_isolated_XML','engine/r5_recipes.py',"in ('MEDIUM','LONG')")]
    mapping=[]
    for ident,test,path,needle in specs:
        mapping.append(dict(id=ident,status='done',test_name=test,test_file=f'{testpath}:{line(testpath,"def "+test)}',source=f'{path}:{line(path,needle)}'))
    (BASE/'dispositions.json').write_text(json.dumps(mapping,indent=2)+'\n')
    c={v['label']:v for v in result['controls']};native,partial,excluded,long=[c[k] for k in ('medium_native','medium_partial','medium_all','long_native')]
    fitted=[v for v in result['controls'] if v['numbers']['outcome']!='excluded_sun'];fits=len(fitted)
    a=result['archive'];coverage=result['roi_coverage'];ph=result['P1_photons_exposure']
    report=ROOT/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md'
    text=report.read_text();assert '\n## Round 6\n' not in text
    text=text.replace(text.splitlines()[0],f'VERDICT: BUILT; tests {tests} passed / 0 failed; round-6 items done 5 of 5; real fits {fits+old_fits}; live ledger sha unchanged: yes',1)
    marker='export RUBINLAT_DATA="$PWD/RubinLAT_data"'
    export='export RUBINLAT_FGL=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'
    if export not in text:text=text.replace(marker,marker+'\n'+export,1)
    lines=['','## Round 6','',
      'Authority: '+link('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round6.md','Round-6 brief')+
      ' and '+link('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round5_verify.json','Round-5 verification')+'. PI rulings dated 2026-10-26: “Cut now, template later”; LONG uses the “Same rule as MEDIUM”.',
      '',f'**{tests} tests passed / 0 failed**, with `engine/tests code/tests` run together. All **22 Round-6 regression cases fail on the untouched Round-5 snapshot and pass on the final source**; none fails at import/collection. '+link(BASE/'pytest_final.txt','Combined tests')+' · '+link(BASE/'pytest_new_final.txt','New regressions')+' · '+link(BASE/'pytest_negative_round5_final.txt','Round-5 negative controls')+' · '+link(BASE/'negative_snapshot_validation.json','Snapshot SHA and 181 unchanged original code files')+'.',
      '', '| id | status | test name | file:line |','|---|---|---|---|']
    for row in mapping:
        lines.append(f"| {row['id']} | {row['status']} | [{row['test_name']}]({ROOT}/{row['test_file']}) | [{row['source']}]({ROOT}/{row['source']}) |")
    lines += ['', '### Configuration, policy and recipe identity','',
      '`RUBINLAT_FGL` is explicit in the plist and the Exact live commands above. Mutating `schedule --live` and `daemon --live` open and verify the resolved FITS catalog before polling or schema changes. Missing or unreadable catalogs produce exit 78 and `configuration_error` in `state/daemon_heartbeat.json`. Dry-run remains read-only. The plist was not loaded.',
      '', '`state/r5_policies.json` now saves only previously saved keys and CLI-explicit keys. Environment values remain cycle-local. The merged order is CLI > environment > saved > code defaults; the daemon gives its effective view to the runner. A Round-5 flat file has no provenance, so **every existing saved value is treated as explicit, including values equal to Round-5 defaults**. The live root has no policy file to migrate.',
      '', 'Each window records `sun_flag_deg` and `sun_cut_deg` in its recipe settings. MEDIUM defaults to a 25° cut; SHORT/LONG record a null cut and retain the flag. Recipe settings enter both the plan fingerprint and cached science digest. Source/policy changes take the existing bounded eight-item P3 path and preserve FINAL status while queuing reruns. FINAL recomputes the pre-cut Sun diagnostics and removed livetime, including promotion without another fit.',
      '', 'The protected likelihood kernel and nine protected science files are unchanged. Existing test expectations were updated only for sparse policy saves, the additional recipe keys, a realistic FT2 Sun fixture, and the decided LONG refit. No prior test was removed.',
      '', '### P1: real MEDIUM positive controls','',
      'The control target is 4FGL J1239.5+0443 at ('+num(native['plan']['ra'])+'°, '+num(native['plan']['dec'])+'°), using the same data-selected bright-source epoch as Round 5. These are adapter checks, not detection or catalog-flux claims. The MEDIUM interval is MET '+num(native['plan']['windows']['cum']['met_start'])+'–'+num(native['plan']['windows']['cum']['met_stop'])+' (2,000,000 s).',
      '', 'The final recipe actually executed `gtmktime` with `&& ANGSEP(RA_SUN,DEC_SUN,ra,dec)>25`. The output GTIs feed the events, livetime cube, exposure and likelihood. Independent NumPy haversine/atan2 separation was evaluated for **every FT2 row** and compared with output-GTI row membership and prorated overlap; production uses dot-product/arccos. This differs at the primitive, as required by bug B-39.',
      '', '| control | FT2 rows | rows overlapping pre-cut selected GTIs | NumPy kept | gtmktime kept | mismatches | overlap mismatches | within 1e-6° of cut |',
      '|---|---:|---:|---:|---:|---:|---:|---:|']
    for x in (native,partial,excluded):
        r=x['gtmktime_vs_numpy'];lines.append('| '+x['label']+' | '+' | '.join(str(r[k]) for k in ('ft2_rows','rows_overlapping_selected_gti','numpy_kept','gtmktime_kept','mismatches','overlap_mismatches','near_threshold'))+' |')
    lines += ['', '| control | edited in-view rows | edited MET range | expected removed livetime (s) | recorded removed livetime (s) | fraction removed |','|---|---:|---|---:|---:|---:|']
    for x in (partial,excluded):
        e=x['edit'];n=x['numbers'];lines.append(f"| {x['label']} | {e['rows']} | {e['met_start']:.6f}–{e['met_stop']:.6f} | {e['expected_livetime_removed_s']:.9f} | {n['sun_cut_livetime_s']:.9f} | {100*n['sun_cut_fraction']:.6f}% |")
    lines += ['', 'Only RA_SUN/DEC_SUN changed in copied window FT2 files, placing the Sun about 10° from the target. All other decoded columns compare byte-for-byte at the array level. The partial edit selects in-view rows in the middle-quarter MET block; the all edit covers every in-view row. Native archive and unedited window files remain intact. Removed-livetime sums agree to better than 3×10⁻¹⁰ s; the residual is floating-point summation. [Column-byte, edited-row and page-link checks](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round6_replay/sun_edit_validation.json). '+link(BASE/'partial_edited_rows.json','Every partial-edit row and prorated livetime')+' · '+link(BASE/'all_edited_rows.json','Every all-edit row')+'.',
      '', f"The native control contains {ph['native_events']} selected photons; the partial control contains {ph['cut_events']}. **{ph['photons_removed']} photons were removed**, exactly matching the {ph['expected_photons_removed']} FT1 events in the edited row times after the other cuts. The comparison uses gtselect's FT1 events, their GTIs and exact RUN_ID/EVENT_ID sets; it does not estimate counts from livetime. Integrated target exposure changes from {ph['native_exposure']:.9g} to {ph['cut_exposure']:.9g} cm² s ({100*ph['exposure_fraction_removed']:.6f}% removed).",
      '', '| control | photons | in-view livetime (s) | pre-cut Sun min / mean (deg) | TS_g2 | TS_free | Γ ± error | flux / UL95 (ph cm⁻² s⁻¹) | QC / free QC |',
      '|---|---:|---:|---|---:|---:|---|---|---|']
    for x in (native,partial):
        n=x['numbers'];lines.append(f"| {x['label']} | {n['n_events']} | {n['livetime']:.6f} | {num(n['sun_min_deg'])} / {num(n['sun_mean_deg'])} | {num(n.get('TS_g2'))} | {num(n.get('TS_free'))} | {num(n.get('gamma'))} ± {num(n.get('gamma_err'))} | {num(n.get('photon_flux'))} / {num(n.get('ul95_profile'))} | {n.get('fit_qc',{}).get('status')} / {n.get('free_fit_qc',{}).get('status')} |")
    lines += ['', 'The all-in-view edit produces **`excluded_sun`**, zero surviving in-view livetime and no TS, flux or upper limit. It remains distinct from `no_exposure`. Some out-of-view GTIs can remain; they do not justify an upper limit. The page shows “excluded: Sun” and the required removal sentence. The runner regression also starts with a fitted PROVISIONAL result, changes the FT2, then verifies FINAL exclusion, stale-product retirement and preservation of the old immutable record.',
      '', 'A fractional-livetime regression prevents a false positive exposure of roughly 6e-11 s when all rows are removed: surviving livetime is summed directly, rather than obtained by subtracting two large sums.']
    lines += ['', '### P2: real LONG index refit','',
      f"The SN_field FT1 GTIs span MET {a['start_met']:.6f}–{a['stop_met']:.6f}, or {a['span_s']:.6f} s. They cover the real **3,000,000-s LONG** control at the same target and start time. Its ROI falls **{100*coverage['outside_archive_fraction']:.6f}% outside** the 15° archive circle centred at (186.609°, 8.394°); the target offset is {coverage['target_offset_deg']:.9f}°. The missing fraction uses equal spherical-cap overlap integration. This limitation applies to the MEDIUM controls too.",
      '', '| TS_g2 | TS_free | Γ | Γ error | fixed QC | free QC |','|---:|---:|---:|---:|---|---|']
    n=long['numbers'];lines.append('| '+' | '.join(num(n.get(k)) for k in ('TS_g2','TS_free','gamma','gamma_err'))+f" | {n.get('fit_qc',{}).get('status')} | {n.get('free_fit_qc',{}).get('status')} |")
    lines += ['', f"LONG's native Sun minimum/mean are {n['sun_min_deg']:.9f}° / {n['sun_mean_deg']:.9f}°. Its warning is retained, `sun_cut_deg=null`, and removed livetime is {n['sun_cut_livetime_s']:.1f} s, as required by the MEDIUM-only ruling."]
    lines += ['', 'LONG now uses the same TS≥10 threshold and isolated `index_refit/` call as MEDIUM. `model_free.xml` is copied into the run directory, and the event page shows TS_free, Γ and its error. The fixed-Γ=2 XML hashes are:',
      '', '- Before refit: `'+n['model_g2_sha256_before_refit']+'`.',
      '- After refit: `'+n['model_g2_sha256_after_refit']+'`.',
      '- Retained free model: `'+next(f['sha256'] for f in n['models'] if Path(f['path']).name=='model_free.xml')+'`.',
      '', 'The LONG fixed and free fits both fail the unchanged QC gate because the errors for `4FGL J1241.9+0636:Prefactor` and `4FGL J1245.8+0232:norm` are invalid. The values above are diagnostics, not an accepted science measurement. This still exercises the requested threshold, isolated refit, preserved fixed-model hash and page fields.',
      '', 'MEDIUM and LONG retain their NOT_VALIDATED stamps. The control does not tune nuisance parameters or change QC requirements.']
    lines += ['', '### Fits, wall times and evidence','', '| control | real fitted windows | likelihood adapter calls | wall time (s) | record / page |','|---|---:|---:|---:|---|']
    for x in result['controls']:
        calls=[k for k in result['kernel_calls'] if k['control']==x['label']]
        lines.append(f"| {x['label']} | {int(bool(calls))} | {len(calls)} | {x['wall_seconds']:.3f} | {link(x['record_path'],'record')} · {link(x['page'],'page')} |")
    lines += ['', f"Final-source totals: **{fits} real fitted windows**, **{len(result['kernel_calls'])} likelihood adapter calls** (fixed plus isolated free-index calls), and one all-cut preparation ending before exposure/likelihood. Preparation/measurement wall time totals {sum(x['wall_seconds'] for x in result['controls']):.3f} s; adapter calls total {sum(k['wall_seconds'] for k in result['kernel_calls']):.3f} s. Exact commands and individual times are in "+link(BASE/'science_progress.json','science receipts')+' and '+link(BASE/'replay.log','serial replay log')+'.',
      '', 'One native-control trial began before the fractional-livetime correction was discovered. Its products, log and receipt are retained in '+link(BASE/'superseded_numeric_probe','superseded_numeric_probe/')+'. It is excluded from the final totals and repeated from a fresh root. Every final control ran under the same final source, checked before/after each control and before each kernel call; no execution-set file changed during the final replay.',
      '', f"The superseded trial accounts for {old_fits} additional fitted window, {old_calls} adapter calls and {old_wall:.3f} s. Including it, the session ran {fits+old_fits} fitted windows and {len(result['kernel_calls'])+old_calls} adapter calls; the final-source tables above contain only the repeated, verified controls.",
      '', 'The final dependency hash is `'+stamp['dep_set_sha']+'`. All '+str(len(baseline['evidence']))+' prior evidence files, all nine protected science files, and the live ledger remain byte-identical. The ledger SHA256 is `'+ledger+'`. All four new SUMMARY records pass input/model hash checks; all three fitted records pass independent analytic XML flux/error checks. '+link(BASE/'invariants.json','Preservation and artifact verification')+'.',
      '', 'Fits used activated threeML, local copied data and blocked HTTP/socket connections; Fermitools ran serially under the existing live lock. Unit tests used base Python because threeML lacks pytest. No project commit, real live scheduling, launchd load, credential-file read or network transfer occurred.',
      '', '### Live-command footprint on copied roots','', '| command | created | modified | deleted | blocked HTTP attempts | exit |','|---|---|---|---|---:|---:|']
    for c in foot['commands'].values():
        lines.append('| `'+ ' '.join(c['argv'])+'` | '+' | '.join('<br>'.join(c[k]) or 'none' for k in ('created','modified','deleted'))+f" | {len(c['network_calls'])} | {c['exit_code']} |")
    lines += ['', 'All commands used independent copies of the operational root, the explicit catalog path, dummy credentials and blocked networking. The receipt includes durable before/after hashes, Python write/rename/unlink paths and SQLite WAL/SHM changes observed at connection boundaries. The saved policy files contain `{}` because these probes supplied no explicit policies. '+link(BASE/'footprint.json','Full footprint')+'.',
      '', '### Current decisions and open items','',
      '- Sun ruling — **decided (PI, 2026-10-26)**: MEDIUM 25° time cut now; retain pre-cut diagnostics and flag; template later.',
      '- LONG ruling — **decided (PI, 2026-10-26)**: free the index at TS≥10, using the same rule and isolation as MEDIUM.',
      '- **Extend the Sun cut to SHORT/LONG?** Open PI question; neither is cut in this round.',
      '- **SUN_TEMPLATE** — deferred. The local threeML installation contains `gtltcubesun`, `gtexpcubesun`, `gtexphpsun` and `gtsuntemp`. Its '+link('/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtsuntemp.txt','gtsuntemp help')+' names `solar_profile_v2r0.fits`; no matching profile was found in the local conda, project or Downloads trees. The supplied brief records it absent from this machine. No fetch was attempted; revisit after FSSC returns and the profile is available.',
      '- **AWS weekly-file fallback: not now (PI, 2026-10-26).**',
      '- MEDIUM/LONG reference validation, D50, peak-based clocks and trial calibration remain open as previously recorded. Earlier round sections are historical; this list supersedes their pending Sun/LONG policy decisions.','']
    report.write_text(text.rstrip()+'\n'+'\n'.join(lines))
    print(json.dumps(dict(tests=tests,real_fits=fits+old_fits,final_source_fits=fits,items_done=5,report=str(report),invariants=invariant),indent=2))

if __name__=='__main__':main()
