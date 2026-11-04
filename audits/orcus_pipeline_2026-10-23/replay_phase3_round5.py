"""Round-5 serial offline real fits; immutable source frozen before first fit."""
from pathlib import Path
import os,sys,json,shutil,time,socket,traceback,math
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'RubinLAT_data/test_tmp_phase3/round5_replay'
DATA=BASE/'science'
AUDIT=Path(__file__).parent
os.environ.update(RUBINLAT_DATA=str(DATA),RUBINLAT_FSSC_RATE_STATE=str(DATA/'quota/fssc_rate.json'),
    RUBINLAT_FGL=str(DATA/'archive/gll_psc_v35.fit'),RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]',
    RUBINLAT_ENV_FILE=str(BASE/'absent.env'),RUBINLAT_OFFLINE='1',PYTHONDONTWRITEBYTECODE='1')
sys.path[:0]=[str(ROOT),str(ROOT/'engine'),str(AUDIT)]
import requests
def forbidden(*a,**kw):raise RuntimeError('Round-5 network forbidden')
requests.sessions.Session.request=forbidden
socket.create_connection=socket.socket.connect=socket.socket.connect_ex=forbidden
import replay_phase3_round2 as core
from replay_phase3_round2_final import append_table
from engine import prep,r5_products as products
from engine.pipeline_common import file_lock,write_json
from engine.product_store import file_record,clean
from engine.r5_runner import R5Runner,FollowupStages
from engine.r5_data import Acquisitions,visibility,window_digest,sun_separation
from engine.r5_daemon import initialize
from engine.r5_policy import wall_from_met
from engine.r5_identity import code_stamp,same_execution
from engine.r5_safety import cleanup_runs,retain_acquisitions,products_verified
from engine.tests.phase3_archive import MockFSSC
from astropy.io import fits
import numpy as np
T0=813352628.162212
RESULT=dict(schema='phase3-round5-real-replay',status='running',measurements=[],products=[],checkpoints=[],archives=[],corrections=[])
core.COSTS=RESULT
core.save=lambda:save()
def save():write_json(BASE/'science_progress.json',RESULT)

class RealStages(FollowupStages):
    def measure(self,event,plan,role,bundle,live,run,*,lock_held):
        assert same_execution(RESULT['execution'],code_stamp(ROOT)), 'Execution changed before fit'
        commands=[];original=prep.run_gt
        def tool(name,**params):
            start=time.monotonic();original(name,**params)
            commands.append(dict(tool=name,arguments=params,wall_seconds=time.monotonic()-start,exit_status=0))
        prep.run_gt=tool;start=time.monotonic()
        try:numbers=super().measure(event,plan,role,bundle,live,run,lock_held=lock_held)
        finally:prep.run_gt=original
        elapsed=time.monotonic()-start
        models={}
        for path in run.glob('model*.xml'):
            free=[dict(source=s.attrib['name'],parameter=p.attrib['name'])
                  for s in ET.parse(path).getroot().findall('source')
                  for p in s.iter('parameter') if p.attrib.get('free')=='1']
            models[path.name]=dict(file=file_record(path),free_parameters=free)
            if plan['windows'][role]['recipe']['name']=='MEDIUM':
                assert all(p['source']==event['source_name'] for p in free)
        cube_counts=None
        if plan['windows'][role]['recipe']['name']!='SHORT':
            with fits.open(run/'ccube.fits') as h:cube_counts=float(np.sum(h[0].data))
        receipt=clean(dict(event=event['orcus_id'],t_k=plan['t_k'],role=role,
            recipe=plan['windows'][role]['recipe']['name'],interval=plan['windows'][role],
            wall_seconds=elapsed,run_dir=str(run),commands=commands,numbers=numbers,
            model_xml=models,cube_counts=cube_counts,execution=RESULT['execution'],
            real_fermitools=True,real_likelihood=numbers['n_events']>0))
        RESULT['measurements'].append(receipt);write_json(run/'real_fit_receipt.json',receipt);save()
        print('FIT',event['orcus_id'],plan['t_k'],role,receipt['recipe'],numbers['outcome'],
              numbers.get('TS_g2'),numbers.get('ul95_profile'),round(elapsed,3),flush=True)
        assert same_execution(RESULT['execution'],code_stamp(ROOT)), 'Execution changed during fit'
        return numbers

    def product(self,product,event,run,out,summary,*,lock_held):
        start=time.monotonic();result=super().product(product,event,run,out,summary,lock_held=lock_held)
        RESULT['products'].append(dict(event=event['orcus_id'],product=product,
                                      wall_seconds=time.monotonic()-start,out=str(out)))
        save();return result


def run_item(state,runner,item,label):
    start=time.monotonic();before=len(RESULT['measurements'])
    runner.one(state.get(item['id']));row=state.get(item['id'])
    RESULT['checkpoints'].append(dict(event=row['orcus_id'],t_k=row['t_k'],pass_name=label,state=row['state'],
        finality=row['finality'],outcome=row['outcome'],fits=len(RESULT['measurements'])-before,wall_seconds=time.monotonic()-start))
    save();print('CHECKPOINT',label,row['t_k'],row['state'],row['finality'],row['outcome'],flush=True)
    assert row['state'] in ('done','waiting_data') and row['outcome'] in ('ok','ok_zero_counts','fit_failed','no_exposure'),row
    assert products_verified(DATA,row),('unverified',row['id'])
    return row


def get_records(state,oid,items):
    return {str(i['t_k']):{role:products.current(DATA,oid,i['t_k'],role) for role in ('bin','cum')} for i in items}


def c5(state,archive):
    target=core.event('GRB261010A_C5',T0,248.748,26.582,'gcn');oid=target.orcus_id
    core.clock[0]=T0+80000+259200+43200+7200
    state.reconcile(state.snapshot(target,{'harness':'C5'},core.clock[0]))
    fetch=MockFSSC(archive/'ph_0000.fits',archive/'ft2.fits',lambda:core.clock[0])
    runner=R5Runner(ROOT,state,stages=RealStages(DATA,acquisitions=Acquisitions(DATA,fetch)),
        autofix=core.NoAgent(),clock=lambda:wall_from_met(core.clock[0]),lock_held=True)
    items=[i for i in state.items(orcus_id=oid) if i['t_k']<=80000]
    for phase in ('PROVISIONAL','FINAL'):
        for item in items:run_item(state,runner,item,phase)
    before=get_records(state,oid,items);RESULT['before_correction']=before;save()
    # Select an independently verified in-view row close to T0+4650, on the
    # later side so theta is 58.8 degrees rather than the previous row's 60.1.
    with fits.open(archive/'ft2.fits') as h:r=h['SC_DATA'].data.copy()
    def angle(x,y):return np.degrees(np.arccos(np.clip(np.sin(np.radians(target.dec))*np.sin(np.radians(y))+
        np.cos(np.radians(target.dec))*np.cos(np.radians(y))*np.cos(np.radians(x-target.ra)),-1,1)))
    theta=angle(r['RA_SCZ'],r['DEC_SCZ']);zen=angle(r['RA_ZENITH'],r['DEC_ZENITH'])
    mid=(r['START']+r['STOP'])/2
    choices=np.flatnonzero((r['START']>T0+4000)&(r['STOP']<T0+5000)&(mid>=T0+4650)&(theta<65)&(zen<=93)&(r['DATA_QUAL']>0)&(r['LAT_CONFIG']==1))
    idx=choices[np.argmin(abs(mid[choices]-(T0+4650)))]
    with fits.open(archive/'ph_0000.fits') as h:g=h['GTI'].data.copy()
    length=sum(max(0,min(float(y),r['STOP'][idx],T0+5000)-max(float(x),r['START'][idx],T0+4000)) for x,y in zip(g['START'],g['STOP']))
    loss=float(r['LIVETIME'][idx]*length/(r['STOP'][idx]-r['START'][idx]))
    correction=dict(start_met=float(r['START'][idx]),stop_met=float(r['STOP'][idx]),row_met=float(mid[idx]),
        theta_deg=float(theta[idx]),zenith_deg=float(zen[idx]),LIVETIME=float(r['LIVETIME'][idx]),gti_overlap_s=float(length),prorated_livetime=loss,column='DATA_QUAL',old=1,new=0)
    fetch.modify_met=float(mid[idx]);core.clock[0]+=30000
    state.snapshot(target,{'harness':'C5 correction'},core.clock[0])
    later=dict(next(i for i in state.items(orcus_id=oid) if i['t_k']==90000),phase='FINAL',result={'provisional_query_url':'acquisition-only'})
    acquisition=runner.stages.fetch(later,state.anchor(oid),core.clock[0],core.clock[0])
    runner.propagate_delivery(later,acquisition)
    queued=[i for i in state.items(orcus_id=oid) if i.get('rerun_pending')]
    assert {i['t_k'] for i in queued}=={i['t_k'] for i in items if i['t_k']>=5000}
    correction.update(acquisition=acquisition['acquisition'],queued=[i['t_k'] for i in queued])
    RESULT['correction']=correction;save()
    for item in queued:run_item(state,runner,item,'delivery_changed')
    after=get_records(state,oid,items);RESULT['after_correction']=after
    for item in queued:
        for role in ('bin','cum'):
            old=before[str(item['t_k'])][role];new=after[str(item['t_k'])][role]
            entry=dict(t_k=item['t_k'],role=role,old_revision=old['revision'] if old else None,new_revision=new['revision'] if new else None,
                carried_from=(state.get(item['id']).get('result') or {}).get('carried_from'))
            if old and new:
                entry.update(livetime_before=old['numbers'].get('livetime'),livetime_after=new['numbers'].get('livetime'),
                    exposure_before=old['numbers'].get('exposure'),exposure_after=new['numbers'].get('exposure'),
                    record_path=new['record_path'])
                if role=='cum' or item['t_k']==5000:
                    assert math.isclose(entry['livetime_before']-entry['livetime_after'],loss,rel_tol=1e-8,abs_tol=1e-6),entry
                    assert entry['exposure_after']!=entry['exposure_before'],entry
            RESULT['corrections'].append(entry)
    history,_=products.history(DATA,state,oid);by_tk={i['t_k']:i for i in items}
    carries=[]
    for row in history:
        if row['current'] and row.get('carried_from'):
            source=products.current(DATA,oid,row['carried_from'],'cum')
            assert row['record_path']==source['record_path'] and row['TS_g2']==source['numbers']['TS_g2']
            carries.append(dict(t_k=row['t_k'],carried_from=row['carried_from'],source_revision=source['revision'],record_path=source['record_path']))
    RESULT['carries']=carries
    RESULT['C5']=dict(fits=sum(m['event']==oid for m in RESULT['measurements']),submits=len(fetch.calls),
        fit_wall_seconds=sum(m['wall_seconds'] for m in RESULT['measurements'] if m['event']==oid),
        page=products.render(DATA,state,oid),all_FINAL=all(state.get(i['id'])['finality']=='FINAL' for i in items))
    save()


def roi_fraction(offset,radius=15.):
    # Equal spherical caps; numerical area integral over target-centred rings.
    r=math.radians(radius);d=math.radians(offset);rho=(np.arange(100000)+.5)*r/100000
    c=(math.cos(r)-np.cos(rho)*math.cos(d))/(np.sin(rho)*math.sin(d))
    az=2*np.arccos(np.clip(c,-1,1))
    inside=np.sum(az*np.sin(rho))*r/100000
    return float(1-inside/(2*math.pi*(1-math.cos(r))))


def free_index_probe(state,archive):
    results=[]
    # First measure the suggested central source; if it is below threshold, use
    # the nearby catalog source with the largest local GeV cluster in this archive.
    candidates=[('4FGL J1223.5+0818',185.8834991455078,8.3016996383667,802563136.1256192),
                ('4FGL J1223.0+1100',185.7740020751953,11.006999969482422,802347747.2937529)]
    for number,(catalog_name,ra,dec,t0) in enumerate(candidates):
        name='SN_field_free_index_C5_'+str(number);target=core.event(name,t0,ra,dec,'source')
        core.clock[0]=t0+2000000+259200+43200+7200
        state.reconcile(state.snapshot(target,{'harness':'R4-1 adapter probe'},core.clock[0]))
        item=next(i for i in state.items(orcus_id=name) if i['t_k']==2000000)
        plan=item['plan'];window=plan['windows']['cum'];anchor=state.anchor(name)
        fetch=MockFSSC(archive/'ph_0000.fits',archive/'ft2.fits',lambda:core.clock[0])
        stages=RealStages(DATA,acquisitions=Acquisitions(DATA,fetch))
        b=stages.fetch(dict(item,phase='FINAL'),anchor,core.clock[0],core.clock[0])
        live=visibility(b['ft2'],window,ra,dec,b['ph_files']);assert live['status']=='ok'
        event=dict(orcus_id=name,name=name,source_name='R5_'+str(item['id']),ra=ra,dec=dec,t0_met=t0,channel='sn',window=item['window_label'])
        run=DATA/'r5_runs'/str(item['id'])/'free_index_probe'/'cum'
        nums=stages.measure(event,plan,'cum',b,live['livetime'],run,lock_held=True)
        nums.update(sun_separation(b['ft2'],window,ra,dec,b['ph_files']))
        key=window_digest(b,window,anchor,RESULT['execution']['dep_set_sha'])
        rec=products.publish(DATA,event,plan,'cum','SUMMARY',nums,evidence=b['evidence'],inputs=b['files'],science_digest=key,
                             stamp=RESULT['execution'],finality='FINAL',run_dir=run)
        image_nums,files=stages.product('IMAGE',event,run,run.parent/'IMAGE',nums,lock_held=True)
        products.publish(DATA,event,plan,'cum','IMAGE',image_nums,evidence=b['evidence'],inputs=b['files'],science_digest=key,
                         stamp=RESULT['execution'],finality='FINAL',run_dir=run,files=files)
        page=products.render(DATA,state,name)
        offset=math.degrees(math.acos(math.sin(math.radians(dec))*math.sin(math.radians(8.394))+
            math.cos(math.radians(dec))*math.cos(math.radians(8.394))*math.cos(math.radians(ra-186.609))))
        result=dict(catalog_source=catalog_name,source_target_offset_deg=0.,archive_offset_deg=offset,
            outside_archive_fraction=roi_fraction(offset),record=rec,page=page,
            note='Adapter-only cumulative MEDIUM probe at the ordinary 2e6-s checkpoint; other checkpoint jobs are not executed by this demonstrator.')
        results.append(result);RESULT['R4_1']=results;save()
        if (nums.get('TS_g2') or 0)>=10:
            assert nums.get('TS_free') is not None and not nums.get('gamma_fixed',True),nums
            assert nums['model_g2_sha256_before_refit']==nums['model_g2_sha256_after_refit']
            assert (run/'model_free.xml').exists()
            assert str(nums['gamma']) in Path(page).read_text()
            break
    assert any((r['record']['numbers'].get('TS_g2') or 0)>=10 for r in results),'No MEDIUM free-index fit triggered'


def main():
    DATA.mkdir(parents=True,exist_ok=True)
    if (DATA/'state/ledger.sqlite3').exists():raise RuntimeError('fresh science root required')
    grb=core.archive('GRB261010A',ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay/archive/GRB261010A' if
        (ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay/archive/GRB261010A').exists() else ROOT/'RubinLAT_data/test_tmp_phase3/round3_replay/archive/GRB261010A')
    sn=core.archive('SN_field',ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay/archive/SN_field')
    shutil.copyfile(ROOT/'RubinLAT_data/test_tmp_phase3/round4_replay/archive/gll_psc_v35.fit',DATA/'archive/gll_psc_v35.fit')
    extension=DATA/'archive/GRB_FINAL_mock_extension';extension.mkdir()
    for name,ext in [('ph_0000.fits','GTI'),('ft2.fits','SC_DATA')]:
        with fits.open(grb/name) as h:stop=float(max(h[ext].data['STOP']))
        out=append_table(grb/name,sn/name,ext,stop,T0+600000);out.writeto(extension/name,checksum=True);out.close()
    RESULT['mock_extension']='Native GRB photons, GTIs and FT2 are preserved through 86400 s. Later global GTIs/FT2 from the copied SN archive demonstrate FINAL maturity only; no photons are added and every GRB fit ends by 80000 s.'
    stamp=code_stamp(ROOT);RESULT['execution']=stamp;snapshot=DATA/'execution'/stamp['dep_set_sha'];snapshot.mkdir(parents=True)
    for name,sha in stamp['source_files'].items():
        dest=snapshot/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest);assert file_record(dest)['sha256']==sha
    write_json(snapshot/'identity.json',stamp);save()
    state=initialize(DATA)
    with file_lock(ROOT/'RubinLAT_data/state/fermitools.lock'):
        print('LIVE FERMITOOLS LOCK ACQUIRED',flush=True)
        c5(state,extension)
        free_index_probe(state,sn)
    assert same_execution(stamp,code_stamp(ROOT))
    RESULT['status']='complete';RESULT['final_execution']=code_stamp(ROOT);save()

if __name__=='__main__':
    try:main()
    except BaseException as exc:
        RESULT['error']=repr(exc);save();traceback.print_exc();raise
