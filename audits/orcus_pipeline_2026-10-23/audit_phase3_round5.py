"""Round-5 evidence checks and review-index generation; never changes engine code."""
from pathlib import Path
import ast
import hashlib
import json
import math
import os
import shutil
import sys
from html.parser import HTMLParser
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'RubinLAT_data/test_tmp_phase3/round5_replay'
DATA=BASE/'science'
AUDIT=Path(__file__).parent

def read(p): return json.loads(Path(p).read_text())
def write(p,value): Path(p).write_text(json.dumps(value,indent=2)+'\n')
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

# Each source location names the implementation that enforces the regression.
SPECS=[
 ('disk-1','test_disk_1_enospc_waits_without_incident','r5_runner.py','or disk_exhausted(exc)'),
 ('disk-2','test_disk_2_interrupted_running_prep_reclaimed_before_low_guard','r5_daemon.py','state.recover_running'),
 ('disk-3','test_disk_3_measurement_waits_without_attempt','r5_runner.py','or disk_exhausted(exc)'),
 ('disk-4','test_disk_4_deletion_3_single_reprepare_actual_run','r5_runner.py','product_run=None'),
 ('disk-5','test_disk_5_startup_validation','r5_daemon.py','disk_status(data)'),
 ('disk-6','test_disk_6_cleanup_pfiles_and_published_duplicates','r5_safety.py','discard_all='),
 ('deletion-1','test_deletion_1_partial_cleanup_reprepares','r5_recipes.py','def validate_run'),
 ('deletion-2','test_deletion_2_deletion_4_symlink_configuration_error','r5_safety.py','def validate_areas'),
 ('deletion-3','test_deletion_3_one_repreparation','r5_runner.py','product_run=None'),
 ('deletion-4','test_deletion_2_deletion_4_symlink_configuration_error','r5_safety.py','def validate_areas'),
 ('deletion-5','test_deletion_5_pinned_directory_survives_parent_swap','r5_safety.py','def unlink_verified'),
 ('state-coinc-deep-withdrawn-at-final','test_state_coinc_deep_withdrawn_at_final','r5_runner.py',"force_cum |= item['t_k'] in"),
 ('state-offgrid-extension-reverted-next-poll','test_state_offgrid_extension_reverted_next_poll','r5_state.py',"old['ladder']"),
 ('state-coincidence-trigger-moves-later','test_state_coincidence_trigger_moves_later','r5_runner.py','surviving=old_ids.intersection'),
 ('state-render-failure-reclassifies-final','test_state_render_failure_reclassifies_final','r5_products.py','def safe_render'),
 ('state-gap-delivery-reopens-final','test_state_gap_delivery_reopens_final','r5_runner.py','self.propagate_delivery'),
 ('state-carry-from-unexposed-cum','test_state_carry_from_unexposed_cum','r5_runner.py',"and c['outcome']!='no_exposure'"),
 ('state-carried-row-wrong-finality','test_state_carried_row_wrong_finality','r5_render.py','carried_revision='),
 ('state-recipe-change-then-anchor-change-resets-final','test_state_recipe_change_then_anchor_change_resets_final','r5_state.py','same_window'),
 ('acquisition-dead-pending-forever-starves-final','test_acquisition_dead_pending_forever_starves_final_fairness','r5_data.py','max_wait=min'),
 ('acquisition-final-uses-older-delivery-than-provisional','test_acquisition_final_uses_older_delivery_than_provisional_runner','r5_data.py','provisional_submit'),
 ('acquisition-dataconflict-delivery-wedges-event','test_acquisition_dataconflict_delivery_wedges_event','r5_data.py',"delivery_conflict"),
 ('acquisition-sibling-checkpoints-duplicate-submits','test_acquisition_sibling_checkpoints_duplicate_submits','r5_data.py',"glob('acq_*/pending.json')"),
 ('acquisition-content-error-drops-pending-truncated-fits-code-incident','test_acquisition_content_error_drops_pending_truncated_fits_code_incident','r5_data.py','def validate_download'),
 ('acquisition-hard-kill-loses-pending','test_acquisition_hard_kill_loses_pending','r5_data.py',"glob('acq_*/pending.json')"),
 ('acquisition-abandoned-pending-dirs-never-reclaimed','test_acquisition_abandoned_pending_dirs_never_reclaimed','r5_safety.py','pending_refs='),
 ('acquisition-budget-shortened-timeout-misclassified','test_acquisition_budget_shortened_timeout_misclassified','r5_data.py','clipped'),
 ('daemon-1','test_daemon_1_policy_reread_saved_environment_explicit','r5_daemon.py','def policy_config'),
 ('daemon-2','test_daemon_2_gcn_and_source_round_robin','r5_daemon.py','def poll_registry'),
 ('daemon-3','test_daemon_3_environment_identity_bounded_P3','r5_identity.py','def environment_identity'),
 ('daemon-4','test_daemon_4_operational_doc_change_only_restarts','r5_identity.py','SCIENCE_EXCLUSIONS ='),
 ('daemon-5','test_daemon_5_autofix_holds_behavior','r5_autofix.py','def protected_edit'),
 ('daemon-6','test_daemon_6_real_missing_credentials','r5_daemon.py','def daemon'),
 ('daemon-7','test_daemon_7_zero_TTL_no_cache_write','orcus.py','self.cache_ttl>0'),
 ('daemon-8','test_daemon_8_nonfinite_interval','r5_daemon.py','math.isfinite'),
]

def dispositions():
    tests={}
    for p in (ROOT/'engine/tests').rglob('test_*.py'):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n,ast.FunctionDef) and n.name.startswith('test_'):tests[n.name]=(str(p.relative_to(ROOT)),n.lineno)
    rows=[]
    for finding,test,source,needle in SPECS:
        p=ROOT/'engine'/source
        matches=[i for i,s in enumerate(p.read_text().splitlines(),1) if needle in s]
        assert matches,(finding,needle)
        t,line=tests[test]
        rows.append(dict(id=finding,status='fixed',test=test,test_file=f'{t}:{line}',source=f'engine/{source}:{matches[0]}'))
    review=read('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round3_verify.json')
    assert {r['id'] for r in rows}=={r['id'] for r in review['findings']}
    for finding,test,source,needle in [
        ('C3-correction-inert','c5','r5_runner.py','def propagate_delivery'),
        ('R4-1','test_R4_1_free_index_refit_preserves_Gamma2_XML','r5_recipes.py',"refit_out=Path(wd)/'index_refit'"),
        ('R4-2','test_R4_2_three_hand_checked_FT2_epochs','r5_data.py','def sun_separation')]:
        p=ROOT/'engine'/source;line=next(i for i,s in enumerate(p.read_text().splitlines(),1) if needle in s)
        if test=='c5':t='audits/orcus_pipeline_2026-10-23/replay_phase3_round5.py';tl=next(n.lineno for n in ast.walk(ast.parse((ROOT/t).read_text())) if isinstance(n,ast.FunctionDef) and n.name==test)
        else:t,tl=tests[test]
        rows.append(dict(id=finding,status='fixed',test=test,test_file=f'{t}:{tl}',source=f'engine/{source}:{line}'))
    assert len(rows)==38
    return rows

def preservation(progress):
    baseline=read(BASE/'baseline.json')
    protected={p:sha(ROOT/p)==h for p,h in baseline['protected'].items()}
    changed=[p for p,h in baseline['evidence'].items() if not (ROOT/p).is_file() or sha(ROOT/p)!=h]
    live=sha(ROOT/'RubinLAT_data/state/ledger.sqlite3')
    from engine.r5_identity import code_stamp,same_execution
    stamp=code_stamp(ROOT)
    result=dict(protected=protected,prior_evidence_files=len(baseline['evidence']),prior_evidence_changed=changed,
        live_ledger_sha256=live,live_ledger_unchanged=live==baseline['ledger_sha256'],
        execution_unchanged=same_execution(stamp,progress['execution']),
        every_fit_final_source=all(same_execution(stamp,m['execution']) for m in progress['measurements']))
    result['source_snapshot_matches']=all(sha(DATA/'execution'/stamp['dep_set_sha']/p)==h for p,h in stamp['source_files'].items())
    write(BASE/'invariants.json',result)
    assert all(protected.values()) and not changed and all(result[k] for k in ('live_ledger_unchanged','execution_unchanged','every_fit_final_source','source_snapshot_matches')),result
    return result

def artifacts(progress):
    from engine.r5_products import path_tree,PATH_KEYS
    from engine.r5_safety import verified_record
    from engine.product_validate import check_fit
    errors=[];count=0;analytic=0;absolute_paths=[]
    def inspect(value,trail):
        if isinstance(value,dict):
            for k,v in value.items():
                if k in PATH_KEYS and isinstance(v,str) and str(DATA) in v:absolute_paths.append(trail+'.'+k)
                inspect(v,trail+'.'+k)
        elif isinstance(value,list):
            for i,v in enumerate(value):inspect(v,trail+f'[{i}]')
    for p in (DATA/'r5_products').rglob('*.json'):
        raw=read(p);inspect(raw,str(p.relative_to(DATA)))
        if p.name!='record.json':continue
        count+=1;record=path_tree(DATA,raw)
        if not verified_record(record,DATA):errors.append(f'{p}: file hash verification failed')
        for model_file in record.get('numbers',{}).get('models',[]):
            if not Path(model_file['path']).is_file() or sha(model_file['path'])!=model_file['sha256']:
                errors.append(f'{p}: model hash verification failed: {model_file["path"]}')
        if record['product']!='SUMMARY':continue
        n=record['numbers']
        assert 'sun_min_deg' in n and 'sun_mean_deg' in n
        model=next((m['path'] for m in n.get('models',[]) if Path(m['path']).name=='model_g2.xml'),None)
        if model and n.get('TS_raw') is not None:
            params=record['interval']['recipe']['settings'];row=dict(n,emin_mev=params['emin_mev'],emax_mev=params['emax_mev'])
            errors += [f'{p}: {error}' for error in check_fit(row,model,record['event']['source_name'])];analytic+=1
        if n.get('TS_free') is not None:
            assert sha(model)==n['model_g2_sha256_before_refit']==n['model_g2_sha256_after_refit']
            free=next(m['path'] for m in n['models'] if Path(m['path']).name=='model_free.xml')
            source=next(s for s in ET.parse(free).getroot() if s.get('name')==record['event']['source_name'])
            index=next(q for q in source.find('spectrum') if q.get('name')=='Index')
            scale=float(index.get('scale','1'))
            assert math.isclose(n['gamma'],-float(index.get('value'))*scale,rel_tol=2e-6)
            assert math.isclose(n['gamma_err'],abs(float(index.get('error'))*scale),rel_tol=2e-6)
    result=dict(records=count,analytic_Gamma2_checks=analytic,errors=errors,absolute_data_paths=absolute_paths)
    write(BASE/'artifact_validation.json',result)
    assert not errors and not absolute_paths,result
    return result

def relocated_pages(progress):
    from engine.r5_state import R5State
    from engine.r5_products import render
    moved=BASE/'science_relocated'
    if not moved.exists():shutil.copytree(DATA,moved)
    state=R5State(moved)
    ids=[progress['measurements'][0]['event']]+[r['record']['event']['orcus_id'] for r in progress['R4_1']]
    checks=[]
    class Links(HTMLParser):
        def __init__(self):super().__init__();self.values=[]
        def handle_starttag(self,tag,attrs):
            self.values.extend(v for k,v in attrs if k in ('href','src'))
    for oid in ids:
        page=Path(render(moved,state,oid,plot=False));text=page.read_text();parser=Links();parser.feed(text)
        missing=[url for url in parser.values if not (page.parent/url).is_file()]
        assert not missing and str(DATA) not in text,(oid,missing)
        checks.append(dict(event=oid,page=str(page),links=len(parser.values),missing=missing))
    result=dict(copied_root=str(moved),pages=checks)
    write(BASE/'relocation_validation.json',result);return result

def initial_numbers(progress):
    old=read(AUDIT/'phase3_round3_progress.json');first={};seen=set();rows=[]
    for m in old['measurements']:
        if m['event']=='GRB261010A_C3':first.setdefault((m['t_k'],m['role']),m)
    for m in progress['measurements']:
        key=(m['t_k'],m['role'])
        if m['event']!='GRB261010A_C5' or key in seen:continue
        seen.add(key);a=first[key]['numbers'];b=m['numbers'];differences={}
        for name in ('n_events','livetime','exposure','TS_g2','photon_flux','ul95_profile'):
            assert a.get(name)==b.get(name),(key,name,a.get(name),b.get(name))
            differences[name]=None if a.get(name) is None else b[name]-a[name]
        rows.append(dict(t_k=key[0],role=key[1],differences=differences))
    write(BASE/'initial_number_comparison.json',rows)
    return dict(compared=len(rows),all_values_identical=True)

def main():
    os.environ.update(RUBINLAT_DATA=str(DATA),RUBINLAT_FGL=str(DATA/'archive/gll_psc_v35.fit'),
                      RUBINLAT_FSSC_RATE_STATE=str(DATA/'quota/fssc_rate.json'))
    sys.path[:0]=[str(ROOT),str(ROOT/'engine')]
    progress=read(BASE/'science_progress.json');assert progress['status']=='complete'
    assert progress['C5']['all_FINAL'] and len(progress['before_correction'])==17
    independent=read(BASE/'c5_row_precheck.json');correction=progress['correction']
    assert correction['row_met']==independent['row_met']
    assert math.isclose(correction['prorated_livetime'],independent['prorated_livetime'],abs_tol=1e-9)
    assert math.isclose(correction['theta_deg'],independent['theta_haversine_deg'],abs_tol=5e-5)
    assert math.isclose(correction['zenith_deg'],independent['zenith_haversine_deg'],abs_tol=5e-5)
    exclusions=[]
    for trial in progress['R4_1']:
        record=trial['record'];model=Path(record['run_dir'])/'model.xml'
        names=[s.get('name') for s in ET.parse(model).getroot()]
        assert trial['catalog_source'] not in names and record['event']['source_name'] in names
        page=Path(trial['page']).read_text()
        if record['numbers'].get('TS_free') is not None:
            assert all(str(record['numbers'][key]) in page for key in ('TS_free','gamma','gamma_err'))
        exclusions.append(dict(source=trial['catalog_source'],catalog_entry_excluded=True,model=str(model)))
    result=dict(invariants=preservation(progress),artifacts=artifacts(progress),relocation=relocated_pages(progress),
                initial_number_comparison=initial_numbers(progress),dispositions=dispositions(),
                independent_correction_row=independent,catalog_exclusions=exclusions)
    write(BASE/'final_audit.json',result);print(json.dumps({k:v for k,v in result.items() if k!='dispositions'},indent=2))

if __name__=='__main__':main()
