"""Offline artifact checks after the real C2 replay, without executing Fermitools."""
from pathlib import Path
import json,hashlib,sys
from collections import Counter
from html.parser import HTMLParser
from astropy.io import fits

ROOT=Path(__file__).resolve().parents[2];AUDIT=Path(__file__).parent
DATA=ROOT/'RubinLAT_data/test_tmp_phase3/round2_replay'
sys.path.insert(0,str(ROOT))
from engine.r5_state import R5State
from engine.r5_products import current,event_root
from engine.r5_identity import code_stamp

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()

class Links(HTMLParser):
    def __init__(self):super().__init__();self.paths=[]
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key in ('href','src'):self.paths.append(value)

def main():
    costs=json.loads((AUDIT/'phase3_round2_progress.json').read_text())
    assert costs['status']=='provisional and FINAL replays complete'
    state=R5State(DATA);stamp=code_stamp(ROOT)
    recipes=Counter();tools=Counter();verified=[];qc_failures=0
    for fit in costs['measurements']:
        run=Path(fit['run_dir'])
        assert json.loads((run/'real_fit_receipt.json').read_text())==fit
        commands={c['tool']:c for c in fit['commands']}
        assert {'gtselect','gtmktime','gtltcube'}<=commands.keys()
        assert all(c['exit_status']==0 and c['wall_seconds']>0 for c in fit['commands'])
        required={'gtdiffrsp','gtexpmap'} if fit['recipe']=='SHORT' else {'gtbin','gtexpcube2','gtsrcmaps'}
        assert required<=commands.keys()
        with fits.open(run/'gtmktime.fits') as h:assert len(h['EVENTS'].data)==fit['numbers']['n_events']
        prep=json.loads((run/'prep_meta.json').read_text())
        selection=commands['gtselect']['arguments']
        assert selection['tmin']==prep['met_start'] and selection['tmax']==prep['met_stop']
        assert selection['rad']==prep['recipe']['settings']['select_radius_deg']
        assert commands['gtmktime']['arguments']['filter']==prep['recipe']['settings']['mktime_filter']
        assert fit['real_fermitools'] and fit['real_likelihood']==(fit['numbers']['n_events']>0)
        recipes[fit['recipe']]+=1;tools.update(commands.keys())
    for oid,stop,count in [('GRB261010A_R5',80000,17),('SN_field_R5',864000,27)]:
        items=[i for i in state.items() if i['orcus_id']==oid and i['t_k']<=stop]
        assert len(items)==count
        for item in items:
            assert item['outcome'] in ('ok','ok_zero_counts','fit_failed','no_exposure'),item
            for role in ('bin','cum'):
                record=current(DATA,oid,item['t_k'],role)
                if role=='cum' and item['outcome']=='no_exposure':continue
                assert record and record['plan']['fingerprint']==item['plan']['fingerprint']
                assert record['code']['dep_set_sha']==stamp['dep_set_sha']
                if record['numbers'].get('n_events') is not None:
                    receipt=json.loads((Path(record['run_dir'])/'real_fit_receipt.json').read_text())
                    assert receipt['numbers']==record['numbers']
                verified.append(record['record_path'])
        root=event_root(DATA,oid);parser=Links();html=(root/'index.html').read_text();parser.feed(html)
        assert all((root/path).exists() for path in parser.paths)
        assert (root/'lightcurve.png').stat().st_size>1000
        history=json.loads((root/'history.json').read_text())
        failed=[r for r in history['rows'] if r['current'] and r.get('qc')=='FAIL']
        assert all(r['outcome']=='fit_failed' and r['qc_reason'] for r in failed)
        if failed:assert html.count('QC_FAIL (diagnostic)')>=3*len(failed)
        qc_failures+=len(failed)
        for p in root.glob('*/**/r*/record.json'):
            record=json.loads(p.read_text())
            for artifact in record['files']:
                assert sha(artifact['path'])==artifact['sha256']
    assert len(costs['final_promotions'])==3
    assert all(r['finality']=='FINAL' and r['new_real_fits']==0 for r in costs['final_promotions'])
    assert any(r['threshold_inside_real_SAA'] for r in costs['final_promotions'])
    assert costs['final_changed_ft2']['new_real_fits']==2
    for archive in costs['archives']:
        assert archive['source']['sha256']==archive['copy']['sha256']==sha(archive['copy']['path'])==sha(archive['source']['path'])
    manifests=list((DATA/'r5_data').glob('*/*/retention_manifest.json'))
    assert manifests
    for path in manifests:
        manifest=json.loads(path.read_text());receipt=json.loads(Path(manifest['acquisition']).read_text())
        assert manifest['query']==receipt['query'] and manifest['query_url']==receipt['query_url']
        original={f['path']:f for f in receipt['files']}
        for f in manifest['files']:
            assert not Path(f['path']).exists()
            assert f['sha256']==original[f['path']]['sha256'] and f['bytes']==original[f['path']]['bytes']
    result=dict(status='PASS',current_records_verified=len(verified),measurement_preparations=dict(recipes),
                successful_tool_runs=dict(tools),execution_dep_set_sha=stamp['dep_set_sha'],
                linked_artifacts_and_hashes_valid=True,original_archives_unchanged=True,
                current_QC_failures_labelled_as_diagnostics=qc_failures,
                retention_manifests_verified=len(manifests),
                final_promotions=3,modified_ft2_real_refits=2,
                native_FINAL_coverage_proven=False)
    (AUDIT/'phase3_round2_artifact_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
