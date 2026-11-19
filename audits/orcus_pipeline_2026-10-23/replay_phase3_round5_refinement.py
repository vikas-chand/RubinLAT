"""Continue R4-1 after two below-threshold probes; preserve all prior C5 fits."""
from pathlib import Path
import json
import math
import shutil
import traceback

import replay_phase3_round5 as h

def main():
    progress=h.BASE/'science_progress.json'
    saved=h.BASE/'initial_two_probe_results.json'
    if not saved.exists():shutil.copyfile(progress,saved)
    h.RESULT=json.loads(progress.read_text());h.core.COSTS=h.RESULT
    assert h.RESULT['C5']['all_FINAL'] and h.RESULT['C5']['fits']==35
    assert h.same_execution(h.RESULT['execution'],h.code_stamp(h.ROOT))
    h.RESULT['initial_probe_stop']=h.RESULT.pop('error',None)
    h.RESULT['status']='running'
    h.RESULT['additional_probe_note']='The two original central candidates were below TS=10. Additional targets/windows were selected from native >1 GeV events after FT1 GTI, FT2 quality/config and MEDIUM ROI-zenith cuts. These data-selected trials validate the adapter and are not detection claims.'
    h.save();state=h.initialize(h.DATA)
    candidates=json.loads((h.BASE/'additional_probe_selection.json').read_text())
    with h.file_lock(h.ROOT/'RubinLAT_data/state/fermitools.lock'):
        print('LIVE FERMITOOLS LOCK ACQUIRED FOR ADDITIONAL MEDIUM PROBE',flush=True)
        for candidate in candidates:
            number=len(h.RESULT['R4_1']);name='SN_field_free_index_C5_'+str(number)
            ra,dec,t0=candidate['ra'],candidate['dec'],candidate['t0_met']
            target=h.core.event(name,t0,ra,dec,'source')
            h.core.clock[0]=t0+2000000+259200+43200+7200
            state.reconcile(state.snapshot(target,{'harness':'R4-1 additional adapter probe'},h.core.clock[0]))
            item=next(i for i in state.items(orcus_id=name) if i['t_k']==2000000)
            plan=item['plan'];window=plan['windows']['cum'];anchor=state.anchor(name)
            archive=h.DATA/'archive/SN_field'
            fetch=h.MockFSSC(archive/'ph_0000.fits',archive/'ft2.fits',lambda:h.core.clock[0])
            stages=h.RealStages(h.DATA,acquisitions=h.Acquisitions(h.DATA,fetch))
            bundle=stages.fetch(dict(item,phase='FINAL'),anchor,h.core.clock[0],h.core.clock[0])
            live=h.visibility(bundle['ft2'],window,ra,dec,bundle['ph_files']);assert live['status']=='ok'
            event=dict(orcus_id=name,name=name,source_name='R5_'+str(item['id']),ra=ra,dec=dec,t0_met=t0,channel='sn',window=item['window_label'])
            run=h.DATA/'r5_runs'/str(item['id'])/'free_index_probe'/'cum'
            numbers=stages.measure(event,plan,'cum',bundle,live['livetime'],run,lock_held=True)
            numbers.update(h.sun_separation(bundle['ft2'],window,ra,dec,bundle['ph_files']))
            key=h.window_digest(bundle,window,anchor,h.RESULT['execution']['dep_set_sha'])
            record=h.products.publish(h.DATA,event,plan,'cum','SUMMARY',numbers,evidence=bundle['evidence'],inputs=bundle['files'],science_digest=key,
                stamp=h.RESULT['execution'],finality='FINAL',run_dir=run)
            image_numbers,files=stages.product('IMAGE',event,run,run.parent/'IMAGE',numbers,lock_held=True)
            h.products.publish(h.DATA,event,plan,'cum','IMAGE',image_numbers,evidence=bundle['evidence'],inputs=bundle['files'],science_digest=key,
                stamp=h.RESULT['execution'],finality='FINAL',run_dir=run,files=files)
            page=h.products.render(h.DATA,state,name)
            offset=math.degrees(math.acos(math.sin(math.radians(dec))*math.sin(math.radians(8.394))+
                math.cos(math.radians(dec))*math.cos(math.radians(8.394))*math.cos(math.radians(ra-186.609))))
            h.RESULT['R4_1'].append(dict(catalog_source=candidate['catalog_source'],source_target_offset_deg=0.,archive_offset_deg=offset,
                outside_archive_fraction=h.roi_fraction(offset),record=record,page=page,selection=candidate,
                note='Additional adapter-only cumulative MEDIUM probe; same frozen execution and recipe, different catalog target/window.'))
            h.save()
            if (numbers.get('TS_g2') or 0)>=10 and numbers.get('TS_free') is not None:
                assert not numbers['gamma_fixed'] and (run/'model_free.xml').exists()
                assert numbers['model_g2_sha256_before_refit']==numbers['model_g2_sha256_after_refit']
                assert all(str(numbers[k]) in Path(page).read_text() for k in ('TS_free','gamma','gamma_err'))
                break
        else:raise AssertionError('Additional MEDIUM candidates did not exercise free-index refinement')
    assert h.same_execution(h.RESULT['execution'],h.code_stamp(h.ROOT))
    h.RESULT['status']='complete';h.RESULT['final_execution']=h.code_stamp(h.ROOT);h.save()

if __name__=='__main__':
    try:main()
    except BaseException as exc:
        h.RESULT['status']='incomplete';h.RESULT['error']=repr(exc);h.save();traceback.print_exc();raise
