"""Round 6 serial offline adapter controls; final source is frozen before fits."""
from pathlib import Path
import os,sys,json,shutil,socket,time,traceback,math
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'RubinLAT_data/test_tmp_phase3/round6_replay';DATA=BASE/'science'
os.environ.update(RUBINLAT_DATA=str(DATA),RUBINLAT_FSSC_RATE_STATE=str(DATA/'quota.json'),
    RUBINLAT_FGL='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit',
    RUBINLAT_ENV_FILE=str(BASE/'absent.env'),RUBINLAT_OFFLINE='1',PYTHONDONTWRITEBYTECODE='1')
sys.path[:0]=[str(ROOT),str(ROOT/'engine')]
import requests

def forbidden(*a,**k):raise RuntimeError('Round-6 network forbidden')
requests.sessions.Session.request=forbidden
socket.create_connection=socket.socket.connect=socket.socket.connect_ex=forbidden
import numpy as np
from astropy.io import fits
from engine import prep,r5_products as products
from engine.pipeline_common import write_json,file_lock
from engine.product_store import file_record,clean
from engine.r5_identity import code_stamp,same_execution
from engine.r5_data import visibility,sun_separation,acquisition_bundle,window_digest
from engine.r5_daemon import initialize
from engine.r5_policy import wall_from_met
from engine.r5_recipes import prepare,measurement
from engine.rubinlat_search import fermi_env,product_likelihood_g2
from engine.fetch import met_to_mjd
from engine.connector import AlertTarget
from engine.tests.phase3_archive import MockFSSC

RA,DEC=189.88540649414062,4.728400230407715
T0=807835611.
RESULT=dict(status='running',controls=[],kernel_calls=[],archive={},network='HTTP and socket connects blocked')
def save():write_json(BASE/'science_progress.json',RESULT)

def angle(ra,dec,r,d):
    """Independent haversine/atan2 (not ANGSEP or production dot/arccos)."""
    a,b,c,e=map(np.radians,(float(ra),float(dec),np.asarray(r,dtype=float),np.asarray(d,dtype=float)))
    h=np.sin((e-b)/2)**2+np.cos(b)*np.cos(e)*np.sin((c-a)/2)**2
    h=np.clip(h,0,1)
    return np.degrees(2*np.arctan2(np.sqrt(h),np.sqrt(1-h)))

def overlap(rows,gti,a,b):
    out=np.zeros(len(rows))
    for x,y in zip(gti['START'],gti['STOP']):
        out+=np.maximum(0,np.minimum(min(float(y),b),rows['STOP'])-np.maximum(max(float(x),a),rows['START']))
    return out

def roi_fraction():
    offset=float(angle(RA,DEC,186.609,8.394));r=math.radians(15);d=math.radians(offset)
    rho=(np.arange(100000)+.5)*r/100000
    c=(math.cos(r)-np.cos(rho)*math.cos(d))/(np.sin(rho)*math.sin(d))
    inside=np.sum(2*np.arccos(np.clip(c,-1,1))*np.sin(rho))*r/100000
    return dict(archive_center=[186.609,8.394],archive_radius_deg=15.,target_offset_deg=offset,
                outside_archive_fraction=float(1-inside/(2*math.pi*(1-math.cos(r)))))

def target(name):
    t=met_to_mjd(T0)
    meta=dict(kind='source',t0_met=T0,t0_source='synthetic adapter control',t0_status='resolved',
              photometry=[dict(mjd=met_to_mjd(T0-500),mag=None,limiting_mag=20,filter='g'),dict(mjd=t,mag=18,filter='g')])
    return AlertTarget(name,RA,DEC,t,'sn','orcus','SLSN-I',orcus_id=name,meta=meta)

def make_case(state,label,duration):
    t=target('R6_'+label);snap=T0+duration+259200+43200+7200
    state.reconcile(state.snapshot(t,{'adapter_control':label},snap))
    item=next(i for i in state.items(orcus_id=t.orcus_id) if i['t_k']==duration)
    archive=DATA/'archive/SN_field'
    fetch=MockFSSC(archive/'ph_0000.fits',archive/'ft2.fits',lambda:snap)
    query=dict(ra=RA,dec=DEC,radius_deg=15.,emin=100.,emax=1e5,met_start=T0,met_stop=T0+duration+259200)
    receipt=fetch.acquire(query,DATA/'r5_data'/label/'raw')
    b=acquisition_bundle(receipt,DATA/'r5_data'/label/'adapter')
    b['evidence']=dict({k:receipt[k] for k in ('query','query_url','submit_met','ft1_horizon','ft2_horizon')},
                      snapshot_met=snap,ft2_refetched_met=snap,full_window_refetch=True,
                      provisional_query_url='offline-control-before',anchor_t0=T0)
    event=dict(orcus_id=t.orcus_id,name=t.orcus_id,source_name='Round6_target',ra=RA,dec=DEC,t0_met=T0,channel='sn')
    return item,b,event

def edit_sun(b,w,mode):
    original=Path(b['ft2']);edited=Path(b['ph_list']).parent/'edited_ft2.fits'
    shutil.copyfile(original,edited);b['ft2']=str(edited);b['sc_files']=[str(edited)]
    with fits.open(b['ft2'],memmap=False) as h:r=h['SC_DATA'].data.copy()
    with fits.open(b['ph_files'][0],memmap=False) as h:g=h['GTI'].data.copy()
    length=overlap(r,g,w['met_start'],w['met_stop'])
    good=(r['DATA_QUAL']>0)&(r['LAT_CONFIG']==1)&(angle(RA,DEC,r['RA_SCZ'],r['DEC_SCZ'])<65)&(length>0)&(r['LIVETIME']>0)
    idx=np.flatnonzero(good)
    if mode=='partial':
        left=w['met_start']+.25*w['duration_s'];right=w['met_start']+.50*w['duration_s']
        idx=idx[(r['START'][idx]>=left)&(r['STOP'][idx]<=right)]
    assert len(idx)>0
    # Constant declination, solve for a 10-degree great-circle separation.
    delta=math.degrees(math.acos((math.cos(math.radians(10))-math.sin(math.radians(DEC))**2)/math.cos(math.radians(DEC))**2))
    before={n:np.array(r.field(n)) for n in r.names}
    with fits.open(b['ft2'],mode='update',memmap=False) as h:
        h['SC_DATA'].data['RA_SUN'][idx]=RA+delta;h['SC_DATA'].data['DEC_SUN'][idx]=DEC
        h.flush()
    with fits.open(b['ft2'],memmap=False) as h:
        for n in r.names:
            if n not in ('RA_SUN','DEC_SUN'):assert np.array_equal(before[n],h['SC_DATA'].data.field(n)),n
    rows=[dict(index=int(i),start_met=float(r['START'][i]),stop_met=float(r['STOP'][i]),gti_overlap_s=float(length[i]),
               in_view_livetime_s=float(r['LIVETIME'][i]*length[i]/(r['STOP'][i]-r['START'][i]))) for i in idx]
    write_json(BASE/(mode+'_edited_rows.json'),rows)
    result=dict(rows=len(rows),met_start=rows[0]['start_met'],met_stop=rows[-1]['stop_met'],
                expected_livetime_removed_s=sum(x['in_view_livetime_s'] for x in rows),row_receipt=str(BASE/(mode+'_edited_rows.json')),
                source=file_record(original),edited=file_record(edited),other_columns_identical=True)
    b['files']=[file_record(p) for p in b['ph_files']+b['sc_files']+[b['ph_list']]]
    b['evidence']['synthetic_sun_edit']={k:v for k,v in result.items() if k!='row_receipt'}
    write_json(edited.parent/'edit_receipt.json',result)
    return result

def gtmktime_numpy(run,w):
    with fits.open(run/'ft2.fits') as h:r=h['SC_DATA'].data.copy()
    with fits.open(run/'selected.fits') as h:g=h['GTI'].data.copy()
    with fits.open(run/'gtmktime.fits') as h:cut=h['GTI'].data.copy()
    a,b=w['met_start'],w['met_stop'];pre=overlap(r,g,a,b);post=overlap(r,cut,a,b)
    sep=angle(RA,DEC,r['RA_SUN'],r['DEC_SUN'])
    quality=(r['DATA_QUAL']>0)&(r['LAT_CONFIG']==1)
    threshold=w['recipe']['settings']['sun_cut_deg']
    expected=(pre>0)&quality&(sep>threshold)
    actual=post>1e-6
    bad=(actual!=expected)&(np.abs(sep-threshold)>1e-6)
    fractions=np.where(expected,pre,0.)
    errors=np.flatnonzero((np.abs(post-fractions)>1e-5)&(np.abs(sep-threshold)>1e-6))
    result=dict(ft2_rows=len(r),rows_overlapping_selected_gti=int(np.count_nonzero(pre>0)),
        numpy_kept=int(expected.sum()),gtmktime_kept=int(actual.sum()),
        mismatches=int(bad.sum()),overlap_mismatches=len(errors),
        near_threshold=int(np.count_nonzero(abs(sep-threshold)<=1e-6)),max_overlap_error_s=float(np.max(abs(post-fractions))),
        mismatch_rows=np.flatnonzero(bad).tolist()[:25],overlap_mismatch_rows=errors.tolist()[:25])
    assert not bad.any() and not len(errors),result
    return result

def run_case(state,label,duration,edit=None):
    assert same_execution(RESULT['execution'],code_stamp(ROOT))
    item,b,event=make_case(state,label,duration);plan=item['plan'];w=plan['windows']['cum'];anchor=state.anchor(event['orcus_id'])
    changes=edit_sun(b,w,edit) if edit else None
    live=visibility(b['ft2'],w,RA,DEC,b['ph_files'])
    sun=sun_separation(b['ft2'],w,RA,DEC,b['ph_files'],w['recipe']['settings']['sun_flag_deg'])
    for k,v in live.items():
        if k.startswith('sun_cut_') or k=='pre_sun_livetime_s':sun[k]=v
    run=DATA/'r5_runs'/label/'cum';commands=[]
    fermi_env(pfiles_dir=run.parent/'pfiles')
    def tool(name,**kw):
        start=time.monotonic();prep.run_gt(name,**kw)
        commands.append(dict(tool=name,arguments=kw,wall_seconds=time.monotonic()-start))
    def fit(wd,name,**kw):
        assert same_execution(RESULT['execution'],code_stamp(ROOT)), 'Source changed before likelihood'
        start=time.monotonic();out=product_likelihood_g2(wd,name,**kw)
        RESULT['kernel_calls'].append(dict(control=label,free_index=kw['free_index'],wall_seconds=time.monotonic()-start,
                                           result=clean(out)));save();return out
    start=time.monotonic();meta=prepare(run,event['source_name'],plan,w,b,lock_held=True,execute=tool)
    rowcheck=gtmktime_numpy(run,w) if w['recipe']['name']=='MEDIUM' else None
    numbers=measurement(run,event,w,live['livetime'],fit=fit);numbers.update(sun)
    elapsed=time.monotonic()-start
    if changes:assert math.isclose(numbers['sun_cut_livetime_s'],changes['expected_livetime_removed_s'],abs_tol=1e-5)
    key=window_digest(b,w,anchor,RESULT['execution']['dep_set_sha'])
    record=products.publish(DATA,event,plan,'cum','SUMMARY',numbers,evidence=b['evidence'],inputs=b.get('files',[]),science_digest=key,
        stamp=RESULT['execution'],finality='FINAL',run_dir=None if numbers['outcome']=='excluded_sun' else run)
    page=products.render(DATA,state,event['orcus_id'],plot=False)
    out=dict(label=label,plan=plan,run_dir=str(run),edit=changes,numbers=numbers,record_path=record['record_path'],page=page,
             commands=commands,wall_seconds=elapsed,gtmktime_vs_numpy=rowcheck,execution=RESULT['execution'])
    RESULT['controls'].append(clean(out));save()
    print('CONTROL',label,numbers['outcome'],'TS',numbers.get('TS_g2'),'TS_free',numbers.get('TS_free'),'seconds',elapsed,flush=True)
    assert same_execution(RESULT['execution'],code_stamp(ROOT))
    return out

def photon_check(native,partial):
    run=Path(native['run_dir']);changed=json.loads(Path(partial['edit']['row_receipt']).read_text())
    with fits.open(run/'gtmktime.fits') as h:ev=h['EVENTS'].data.copy()
    with fits.open(run/'selected.fits') as h:selected=h['EVENTS'].data.copy();g=h['GTI'].data.copy()
    in_gti=np.zeros(len(selected),dtype=bool)
    for a,b in zip(g['START'],g['STOP']):in_gti|=(selected['TIME']>=a)&(selected['TIME']<b)
    keep=np.zeros(len(selected),dtype=bool)
    for r in changed:keep|=(selected['TIME']>=r['start_met'])&(selected['TIME']<r['stop_met'])
    native_ids={(int(r['RUN_ID']),int(r['EVENT_ID'])) for r in ev}
    expected={(int(r['RUN_ID']),int(r['EVENT_ID'])) for r in selected[keep&in_gti]}
    with fits.open(Path(partial['run_dir'])/'gtmktime.fits') as h:
        actual_ids={(int(r['RUN_ID']),int(r['EVENT_ID'])) for r in h['EVENTS'].data}
    assert native_ids-actual_ids==expected and not actual_ids-native_ids and len(expected)>0
    assert 0<partial['numbers']['exposure']<native['numbers']['exposure']
    return dict(native_events=len(native_ids),cut_events=len(actual_ids),photons_removed=len(native_ids-actual_ids),
                expected_photons_removed=len(expected),exact_event_identity_match=True,
                native_exposure=native['numbers']['exposure'],cut_exposure=partial['numbers']['exposure'],
                exposure_fraction_removed=1-partial['numbers']['exposure']/native['numbers']['exposure'])

def main():
    if DATA.exists():raise RuntimeError('Fresh science root required')
    archive=DATA/'archive/SN_field';archive.mkdir(parents=True)
    origin=ROOT/'RubinLAT_data/test_tmp_phase3/round5_replay/science/archive/SN_field'
    for name in ('ft2.fits','ph_0000.fits'):shutil.copyfile(origin/name,archive/name)
    RESULT['pid']=os.getpid();save()
    RESULT['archive']['files']=[dict(source=file_record(origin/n),copy=file_record(archive/n)) for n in ('ft2.fits','ph_0000.fits')]
    with fits.open(archive/'ph_0000.fits') as h:g=h['GTI'].data;RESULT['archive'].update(start_met=float(g['START'].min()),stop_met=float(g['STOP'].max()),span_s=float(g['STOP'].max()-g['START'].min()))
    RESULT['roi_coverage']=roi_fraction();RESULT['execution']=code_stamp(ROOT)
    for p in RESULT['execution']['source_files']:
        dest=DATA/'execution'/p;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/p,dest)
    save();state=initialize(DATA)
    with file_lock(ROOT/'RubinLAT_data/state/fermitools.lock'):
        print('LIVE FERMITOOLS LOCK ACQUIRED',flush=True)
        native=run_case(state,'medium_native',2000000)
        assert native['numbers']['sun_cut_livetime_s']==0,'Native control must have no natural cut'
        partial=run_case(state,'medium_partial',2000000,'partial')
        RESULT['P1_photons_exposure']=photon_check(native,partial);save()
        excluded=run_case(state,'medium_all',2000000,'all')
        assert excluded['numbers']['outcome']=='excluded_sun'
        long=run_case(state,'long_native',3000000)
        assert long['numbers']['TS_g2']>=10 and long['numbers']['TS_free'] is not None
        assert long['numbers']['model_g2_sha256_before_refit']==long['numbers']['model_g2_sha256_after_refit']
        text=Path(long['page']).read_text()
        assert all(str(long['numbers'][k]) in text for k in ('TS_free','gamma','gamma_err'))
    RESULT['status']='complete';RESULT['final_execution']=code_stamp(ROOT);save()

if __name__=='__main__':
    try:main()
    except BaseException as exc:
        RESULT['status']='incomplete';RESULT['error']=repr(exc);save();traceback.print_exc();raise
