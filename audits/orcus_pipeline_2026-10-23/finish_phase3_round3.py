"""Finish the C3 disk demonstration at the GRB clock, verify final rows and refresh receipts."""
from pathlib import Path
import json,statistics
import replay_phase3_round3 as h
from engine.r5_state import R5State
from engine.r5_identity import code_stamp
A=Path(__file__).resolve().parent
h.RESULT=json.loads((A/'phase3_round3_progress.json').read_text());h.core.COSTS=h.RESULT
assert h.RESULT['status']=='complete',h.RESULT.get('error')
state=R5State(h.DATA)
fits_before=len(h.RESULT['measurements'])
h.core.clock[0]=max(s['snapshot_met'] for s in state.snapshots())+1000
fetch=h.MockFSSC(h.DATA/'archive/GRB_FINAL_mock_extension/ph_0000.fits',h.DATA/'archive/GRB_FINAL_mock_extension/ft2.fits',lambda:h.core.clock[0])
fetch.modify_met=h.RESULT['correction_queue']['row_met']
runner=h.R5Runner(h.ROOT,state,stages=h.core.RealStages(h.DATA,acquisitions=h.Acquisitions(h.DATA,fetch)),autofix=h.core.NoAgent(),clock=lambda:h.wall_from_met(h.core.clock[0]),lock_held=True)
with h.file_lock(h.ROOT/'RubinLAT_data/state/fermitools.lock'):
    # The earlier generic demonstration inherited the SN clock; explicitly repeat
    # it with a mature GRB clock and a claim scope containing only this no-exposure row.
    item=next(i for i in state.items(orcus_id='GRB261010A_C3') if i['outcome']=='no_exposure' and i['finality']=='FINAL')
    seen={i['id'] for i in state.items() if i['id']!=item['id']}
    state.update(item['id'],'waiting_data',phase='FINAL',rerun_pending=1,retry_at=0)
    before={i['id']:i['attempts'] for i in state.items()}
    h.os.environ['RUBINLAT_R5_MIN_FREE_GB']='1e9'
    low=runner.run(maximum=1,seen=seen)
    h.os.environ.pop('RUBINLAT_R5_MIN_FREE_GB')
    assert low['claimed']==0 and before=={i['id']:i['attempts'] for i in state.items()}
    resumed=runner.run(maximum=1,seen=seen);after=state.get(item['id'])
    assert resumed['claimed']==1 and (after['state'],after['finality'],after['rerun_pending'])==('done','FINAL',0),after
    assert len(h.RESULT['measurements'])==fits_before,'No extra fit is needed for this no-exposure demonstration'
    h.RESULT['disk_guard']=dict(low=low,resumed=resumed,event=after['orcus_id'],t_k=after['t_k'],state=after['state'],finality=after['finality'],rerun_pending=after['rerun_pending'],clock_met=h.core.clock[0],note='Claim restricted to the requested GRB no-exposure checkpoint, at a clock beyond its FINAL due time.')
    guard=json.loads((A/'phase3_round3_demo_guard.json').read_text())
    with state.connect() as db:
        for row in guard['rows']:
            db.execute('UPDATE r5_items SET retry_at=? WHERE id=? AND retry_at=?',(row['previous_retry_at'],row['id'],row['temporary_retry_at']))
    guard['restored']=True;(A/'phase3_round3_demo_guard.json').write_text(json.dumps(guard,indent=2)+'\n')
    requested=[i for i in state.items() if (i['orcus_id']=='GRB261010A_C3' and i['t_k']<=80000) or (i['orcus_id']=='SN_field_C3' and i['t_k']<=300000)]
    assert len(requested)==38 and all(i['state']=='done' and i['finality']=='FINAL' and not i['rerun_pending'] for i in requested)
    h.RESULT['final_rows']=[{k:i[k] for k in ('orcus_id','t_k','state','finality','outcome','rerun_pending')} for i in requested]
    h.RESULT['no_exposure_FINAL']=[dict(event=i['orcus_id'],t_k=i['t_k'],finality=i['finality'],state=i['state']) for i in requested if i['outcome']=='no_exposure']
    h.RESULT['pages']={oid:h.products.render(h.DATA,state,oid) for oid in ('GRB261010A_C3','SN_field_C3')}
    before=h.tree_outside();h.retain_acquisitions(h.DATA,state);h.cleanup_runs(h.DATA,state);after=h.tree_outside()
    assert before==after
    h.RESULT['retention']=dict(before=before,after=after,unchanged_outside=True,manifests=[str(p) for p in (h.DATA/'r5_data').rglob('retention_manifest.json')],run_manifests=[str(p) for p in (h.DATA/'r5_runs').rglob('run_manifest.json')])
    current=code_stamp(h.ROOT)
    h.RESULT['finishing_execution']=current
    h.RESULT['post_replay_source_changes']=[name for name,sha in current['source_files'].items() if h.RESULT['execution']['source_files'].get(name)!=sha]
    from engine.r5_maturity import maturity
    gap=h.RESULT['gap_stall']
    gap['maturity_before']=maturity(dict(zip(('ft1_horizon','ft2_horizon'),gap['initial_horizons'])),gap['window_end'])
    gap['maturity_after']=maturity(dict(zip(('ft1_horizon','ft2_horizon'),gap['final_horizons'])),gap['window_end'])
    assert (gap['maturity_before'],gap['maturity_after'])==('WAITING_DATA','PROVISIONAL')
    h.RESULT['finishing_verified']=True;h.save()
# Retain all prior cost evidence; add a separate round-3 record and current measured medians.
costs=json.loads((A/'phase3_costs.json').read_text())
costs['round3']=h.RESULT
costs['round3_measured_cost_model']={kind:dict(n=sum(r['recipe']==kind for r in h.RESULT['measurements']),median_seconds=statistics.median(r['wall_seconds'] for r in h.RESULT['measurements'] if r['recipe']==kind)) for kind in ('SHORT','LONG')}
costs.setdefault('round2_measured_cost_model',costs['measured_cost_model'])
costs['measured_cost_model']={kind:statistics.mean(r['wall_seconds'] for r in h.RESULT['measurements'] if r['recipe']==kind) for kind in ('SHORT','LONG')}
costs['measured_cost_model']['IMAGE']=statistics.mean(r['wall_seconds'] for r in h.RESULT['products'] if r['product']=='IMAGE')
costs['cost_model_note']='Measured C3 prep+fit and IMAGE means; excludes optional deep products, transfers and future refits'
h.write_json(A/'phase3_costs.json',costs)
print('C3 final rows verified:',len(requested),'fits:',fits_before,'extra submits:',len(fetch.calls),flush=True)
