from pathlib import Path
"""Round-5 regressions derived from the supplied, verified round-3 repros."""

"""Repro: a horizon extension from an off-grid endpoint (CCSN 2678400 s -> IIn 1 yr) is undone at the
very next poll: the stored anchor's checkpoints differ from a fresh anchor_for() ladder, so reconcile
sees policy_changed, cuts a new revision without the old endpoint, marks it not_applicable and resets
the next checkpoint's bin window ([2678400,3e6] -> [2e6,3e6])."""
from engine.tests.test_r5 import target,T0
from engine.r5_daemon import initialize


def test_state_offgrid_extension_reverted_next_poll(tmp_path):
    state=initialize(tmp_path/'data');t=target('opt','source','SN II')
    t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='g'),dict(mjd=t.t0_mjd-.001,mag=None,limiting_mag=20,filter='g')]
    state.reconcile(state.snapshot(t,{'photometry':t.meta['photometry']},T0+1e6))
    for r in state.items(): state.update(r['id'],'done',finality='FINAL',phase='FINAL')   # pretend all fitted
    def show(tag):
        rows={r['t_k']:r for r in state.items()}
        a=state.anchor('opt')
        print(tag,'rev',a['revision'],'t_stop',a['t_stop_s'],'2678400 in ladder',2678400 in a['ladder'],
              '| 2678400:',rows[2678400]['state'],rows[2678400]['outcome'],
              '| 3000000:',rows.get(3000000,{}).get('state'),
              None if 3000000 not in rows else rows[3000000]['plan']['windows']['bin']['met_start']-T0)
    show('SN II      ')
    t.classification='SN IIn'
    snap=state.snapshot(t,{'photometry':t.meta['photometry']},T0+2e6)
    state.reconcile(snap);show('->SN IIn   ')
    extended_revision=state.anchor('opt')['revision']
    rows={r['t_k']:r for r in state.items()}
    state.update(rows[3000000]['id'],'done',finality='FINAL',phase='FINAL')  # 3e6 fitted on [2678400,3e6]
    # next poll: identical Orcus payload
    state.reconcile(state.snapshot(t,{'photometry':t.meta['photometry']},T0+2e6+600));show('next poll  ')
    state.reconcile(state.snapshot(t,{'photometry':t.meta['photometry']},T0+2e6+1200));show('next poll 2')
    rows={r['t_k']:r for r in state.items()}
    assert rows[2678400]['outcome']!='not_applicable','unchanged payload retired the preserved endpoint'
    assert state.anchor('opt')['revision']==extended_revision
    assert rows[3000000]['plan']['windows']['bin']['met_start']==T0+2678400
    assert rows[3000000]['state']=='done' and rows[3000000]['finality']=='FINAL'

"""Repro: the coincidence key includes the localization name, so a refined localization of the SAME
GCN event (e.g. GBM v00 -> v01, both containing the source) re-fires the coincidence at whatever
checkpoint is being processed, moves first_trigger_tk forward and retires the deep package built at
the original coincidence checkpoint."""
from engine.tests.test_r5 import state_target,MockStages,prepared,bundle,T0
from engine.tests.test_r5_round3 import make_runner
from engine import r5_products as products
from engine.pipeline_common import write_json


def test_state_coincidence_trigger_moves_later(tmp_path,toy_repo):
    state=state_target(tmp_path);oid='gcn:test';items={i['t_k']:i for i in state.items()}
    p=state.data/'products/GRBx/COINCIDENCES/COINCIDENCES.json';p.parent.mkdir(parents=True)
    m1={'dateobs':'2026-10-10T00:00:00','localization':'glg_healpix_all_bn261010000_v00.fit'}
    write_json(p,dict(event={'orcus_id':oid},numbers={'status':'complete','bracket':['a','b'],'matches':[m1]}))
    r=make_runner(tmp_path,toy_repo,state,prepared(tmp_path/'p',bundle(tmp_path/'raw')))
    r.one(items[2000])
    with state.connect() as db: print('after 2000:',dict(db.execute('SELECT coincidence_trigger_tk,first_trigger_tk FROM r5_events').fetchone()))
    print('  2000 POSITION:',products.current(state.data,oid,2000,'cum','POSITION') is not None)
    m2=dict(m1,localization='glg_healpix_all_bn261010000_v01.fit')       # same GCN event, refined map
    write_json(p,dict(event={'orcus_id':oid},numbers={'status':'complete','bracket':['a','b'],'matches':[m1,m2]}))
    r.one(items[5000])
    with state.connect() as db: print('after 5000:',dict(db.execute('SELECT coincidence_trigger_tk,first_trigger_tk FROM r5_events').fetchone()))
    print('  2000 POSITION:',products.current(state.data,oid,2000,'cum','POSITION') is not None,
          '| 5000 POSITION:',products.current(state.data,oid,5000,'cum','POSITION') is not None)
    with state.connect() as db: tk=db.execute('SELECT coincidence_trigger_tk FROM r5_events').fetchone()[0]
    assert tk==2000,'coincidence re-fired for the same GCN event'
    write_json(p,dict(event={'orcus_id':oid},numbers={'status':'complete','bracket':['a','b'],
        'matches':[m2,dict(dateobs='2026-10-11T00:00:00',localization='new_event.fits')]}))
    r.one(items[6000])
    with state.connect() as db: tk=db.execute('SELECT coincidence_trigger_tk FROM r5_events').fetchone()[0]
    assert tk==2000,'a surviving earlier match lost its trigger to a newer event'

"""Repro: coincidence-triggered deep package built at PROVISIONAL is withdrawn at FINAL
when the trigger checkpoint's bin is unexposed (fingerprint already recorded -> force_cum False -> carry)."""
import json
from engine.tests.test_r5 import state_target,MockStages,NoAgent,prepared,bundle,T0
from engine.tests.test_r5_round3 import make_runner,final_bundle
from engine import r5_products as products
from engine.pipeline_common import write_json


def test_state_coinc_deep_withdrawn_at_final(tmp_path,toy_repo):
    state=state_target(tmp_path)
    oid='gcn:test'
    p=state.data/'products/GRBx/COINCIDENCES/COINCIDENCES.json';p.parent.mkdir(parents=True)
    write_json(p,dict(event={'orcus_id':oid},numbers={'status':'complete','bracket':['a','b'],
        'matches':[{'dateobs':'2026-10-10T00:00:00','localization':'bayestar.fits'}]}))
    item=next(i for i in state.items() if i['t_k']==2000)
    # Row 1 ([T0+1000,T0+2000]) points away -> the 2000-s bin is unexposed; cum [T0,T0+2000] is exposed.
    prov=prepared(tmp_path/'prov',bundle(tmp_path/'prov_raw',zero=1))
    r=make_runner(tmp_path,toy_repo,state,prov)
    r.one(item);row=state.get(item['id'])
    with state.connect() as db: ev=dict(db.execute('SELECT * FROM r5_events').fetchone())
    print('PROVISIONAL:',row['state'],row['phase'],row['finality'],row['outcome'],'coinc_tk=',ev['coincidence_trigger_tk'],'first=',ev['first_trigger_tk'])
    print('  required_products',row['result']['required_products'])
    for prod in ('SUMMARY','IMAGE','POSITION','SPECTRUM'):
        rec=products.current(state.data,oid,2000,'cum',prod)
        print('  2000 cum',prod,None if rec is None else (rec['finality'],rec['revision']))
    root=products.event_root(state.data,oid)
    print('  pointers',sorted(x.name for x in (root/'current').glob('*.json')))
    # FINAL rerun: same photons/FT2, now with FINAL evidence
    fin=final_bundle(tmp_path/'fin',zero=1)
    r.stages=MockStages(fin)
    r.one(state.get(item['id']));row=state.get(item['id'])
    with state.connect() as db: ev=dict(db.execute('SELECT * FROM r5_events').fetchone())
    print('FINAL:',row['state'],row['phase'],row['finality'],row['outcome'],'coinc_tk=',ev['coincidence_trigger_tk'],'first=',ev['first_trigger_tk'])
    print('  required_products',row['result']['required_products'],'carried_from',row['result'].get('carried_from'))
    for prod in ('SUMMARY','IMAGE','POSITION','SPECTRUM'):
        rec=products.current(state.data,oid,2000,'cum',prod)
        print('  2000 cum',prod,None if rec is None else (rec['finality'],rec['revision']))
    print('  pointers',sorted(x.name for x in (root/'current').glob('*.json')))
    assert ev['first_trigger_tk']==2000
    assert products.current(state.data,oid,2000,'cum','POSITION') is not None, 'deep package of the first (coincidence) trigger withdrawn at FINAL'
    for reason in ('code_changed','delivery_changed'):
        state.update(item['id'],'queued',rerun_pending=1,result=dict(row['result'],rerun_reason=reason))
        r.one(state.get(item['id']));row=state.get(item['id'])
        assert row['state']=='done' and row['finality']=='FINAL'
        for prod in ('SUMMARY','IMAGE','POSITION','SPECTRUM'):
            assert products.current(state.data,oid,2000,'cum',prod)['finality']=='FINAL'

"""Repro: R5 product records/pointers carry absolute record_path; after the data root is relocated,
render() raises after _one has already written the checkpoint state, and the stage failure handler
then rewrites the finished checkpoint to held_config (FINAL) or strands it before its FINAL recheck."""
import shutil
from engine.tests.test_r5 import state_target,MockStages,NoAgent,prepared,bundle,T0
from engine.tests.test_r5_round3 import final_bundle
from engine.r5_state import R5State
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine import r5_products as products


def test_state_render_failure_reclassifies_final(tmp_path,toy_repo):
    state=state_target(tmp_path);b=final_bundle(tmp_path/'b')
    mk=lambda st,bb:R5Runner(toy_repo,st,stages=MockStages(bb),autofix=NoAgent(),clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'fermi.lock')
    items={i['t_k']:i for i in state.items()}
    mk(state,b).one(items[1000]);mk(state,b).one(items[2000])
    print('before move:',[(tk,state.get(items[tk]['id'])['state'],state.get(items[tk]['id'])['finality']) for tk in (1000,2000)])
    moved=tmp_path/'moved';shutil.move(str(state.data),str(moved))
    st=R5State(moved)
    # (b) a FINAL pass of 1000 that was queued for a P3/delivery rerun
    st.update(items[1000]['id'],'queued',rerun_pending=1)
    mk(st,b).one(st.get(items[1000]['id']));row=st.get(items[1000]['id'])
    print('after move, 1000 FINAL rerun ->',{k:row[k] for k in ('state','finality','rerun_pending','config_message')})
    # (a) a PROVISIONAL first pass of the next checkpoint
    prov=prepared(tmp_path/'p',bundle(tmp_path/'praw'))
    mk(st,prov).one(st.get(items[3000]['id']));row=st.get(items[3000]['id'])
    print('after move, 3000 PROVISIONAL pass ->',{k:row[k] for k in ('state','phase','finality','retry_at','config_message')})
    print('3000 bin record on disk:',products.current(moved,'gcn:test',3000,'bin')['finality'])
    st.ready(wall_from_met(T0+3e6))
    print('readied states:',{i['t_k']:i['state'] for i in st.items() if i['t_k'] in (1000,3000)})
    row=st.get(items[1000]['id']);assert row['state']=='done', 'FINAL checkpoint reclassified by render failure'


def test_state_render_failure_reclassifies_final_reconcile(tmp_path,toy_repo):
    from engine.tests.test_r5 import target
    from engine.r5_daemon import reconcile as daemon_reconcile
    state=state_target(tmp_path);b=final_bundle(tmp_path/'b')
    items={i['t_k']:i for i in state.items()}
    R5Runner(toy_repo,state,stages=MockStages(b),autofix=NoAgent(),clock=lambda:wall_from_met(T0+2e6),lock_path=tmp_path/'l').one(items[1000])
    moved=tmp_path/'moved';shutil.move(str(state.data),str(moved));st=R5State(moved)
    t=target();t.meta['trigger_streams']=['WXT']   # stream relabel: class F1->F2, windows unchanged
    st.snapshot(t,{},T0+3e6)
    error=None
    try:
        daemon_reconcile(st,None,wall_from_met(T0+3e6)); print('reconcile ok')
    except Exception as exc:
        error=exc
        print('daemon reconcile raised:',type(exc).__name__,str(exc)[:120])
    print('anchor revision committed:',st.anchor('gcn:test')['revision'])
    assert error is None
    assert Path(products.render(moved,st,'gcn:test',plot=False)).is_file()

"""Repro: propagate_delivery runs before the current item's ft2_gap check, so a delivery that is then
rejected as ft2_gap (and never reused) still reopens closed FINAL checkpoints as delivery_changed."""
import numpy as np
from astropy.io import fits
from engine.tests.test_r5 import state_target,MockStages,prepared,bundle,T0
from engine.tests.test_r5_round3 import make_runner,final_bundle


def test_state_gap_delivery_reopens_final(tmp_path,toy_repo):
    state=state_target(tmp_path);items={i['t_k']:i for i in state.items()}
    r=make_runner(tmp_path,toy_repo,state,final_bundle(tmp_path/'fin'))
    r.one(items[1000]);r.one(items[2000])
    print('closed:',[(tk,state.get(items[tk]['id'])['state'],state.get(items[tk]['id'])['finality']) for tk in (1000,2000)])
    raw=bundle(tmp_path/'gapraw')
    with fits.open(raw['sc_files'][0],mode='update') as h:      # drop the FT2 row [T0+500? -> T0, T0+1000]
        d=h['SC_DATA'].data;h['SC_DATA'].data=d[d['START']!=T0]
    gap=prepared(tmp_path/'gap',raw)
    r.stages=MockStages(gap);r.one(items[3000])
    row3=state.get(items[3000]['id'])
    print('3000 (consumer of the gap delivery):',row3['state'],row3['outcome'])
    for tk in (1000,2000):
        row=state.get(items[tk]['id'])
        print(tk,'->',row['state'],row['finality'],'rerun_pending',row['rerun_pending'],(row['result'] or {}).get('rerun_reason'))
    assert row3['outcome']=='ft2_gap'
    assert state.get(items[1000]['id'])['rerun_pending']==0, 'rejected ft2_gap delivery reopened a closed FINAL checkpoint'

"""Repro: carry() picks the latest earlier checkpoint with ANY current cum record, including a forced
cumulative record whose outcome is no_exposure (decade mark). The later checkpoint is then labelled
'carried from 10000 s' with no values, and products_verified() demands an IMAGE that can never exist,
so every acquisition it references is retained forever."""
import json
from engine.tests.test_r5 import state_target,MockStages,T0
from engine.tests.test_r5_round3 import make_runner,final_bundle
from engine.tests.test_r5 import prepared,bundle
from engine import r5_products as products
from engine.r5_safety import products_verified


def test_state_carry_from_unexposed_cum(tmp_path,toy_repo):
    state=state_target(tmp_path);items={i['t_k']:i for i in state.items()}
    b=prepared(tmp_path/'fin',bundle(tmp_path/'raw',zero=slice(0,20)))   # target out of view for T0..T0+20000
    b['evidence'].update(ft2_refetched_met=T0+400000,full_window_refetch=True,provisional_query_url='old')
    r=make_runner(tmp_path,toy_repo,state,b)
    r.one(items[10000]);r.one(items[20000])
    for tk in (10000,20000):
        row=state.get(items[tk]['id'])
        print(tk,'ledger',row['state'],row['finality'],row['outcome'],'carried_from',(row['result'] or {}).get('carried_from'))
    c10=products.current(state.data,'gcn:test',10000,'cum')
    print('10000 cum record outcome:',c10['outcome'],'IMAGE:',products.current(state.data,'gcn:test',10000,'cum','IMAGE'))
    rows,k=products.history(state.data,state,'gcn:test')
    print('history 20000 cum:',[(x['outcome'],x['carried_from'],x['TS_g2'],x['UL95']) for x in rows if x['current'] and x['t_k']==20000 and x['role']=='cum'])
    print('products_verified(20000):',products_verified(state.data,state.get(items[20000]['id'])))
    assert products_verified(state.data,state.get(items[20000]['id'])), 'closed FINAL checkpoint can never pass retention verification'

"""Repro: a carried cumulative row is published with the SOURCE record's finality/revision, so a
PROVISIONAL checkpoint (still awaiting its FINAL exposure recheck) is shown as FINAL."""
import json
from engine.tests.test_r5 import state_target,MockStages,prepared,bundle,T0
from engine.tests.test_r5_round3 import make_runner,final_bundle
from engine import r5_products as products


def test_state_carried_row_wrong_finality(tmp_path,toy_repo):
    state=state_target(tmp_path);items={i['t_k']:i for i in state.items()}
    r=make_runner(tmp_path,toy_repo,state,final_bundle(tmp_path/'fin',zero=1))
    r.one(items[1000])                                   # 1000: FINAL, exposed
    r.stages=MockStages(prepared(tmp_path/'p',bundle(tmp_path/'praw',zero=1)))
    r.one(items[2000])                                   # 2000: PROVISIONAL, bin unexposed -> carry
    row2=state.get(items[2000]['id'])
    print('ledger 2000:',row2['state'],row2['phase'],row2['finality'],row2['outcome'])
    products.render(state.data,state,'gcn:test',plot=False)
    h=json.loads((products.event_root(state.data,'gcn:test')/'history.json').read_text())
    for x in h['rows']:
        if x['current'] and x['t_k']==2000: print('history 2000',x['role'],x['finality'],x['outcome'],x['revision'])
    cum=next(x for x in h['rows'] if x['current'] and x['t_k']==2000 and x['role']=='cum')
    assert cum['finality']==row2['finality'], 'carried cum row claims '+cum['finality']+' for a '+row2['finality']+' checkpoint'

"""Repro: reconcile's same_window test compares whole windows including the frozen recipe. After a recipe
change (refresh_code replans only 8 items per cycle), any anchor change such as a horizon extension
resets every not-yet-replanned FINAL checkpoint to WAITING_DATA/PROVISIONAL with result=NULL (event
reopened, provisional_query_url/acquisitions dropped), instead of keeping it FINAL with a P3 rerun."""
from engine.tests.test_r5 import target,T0
from engine.r5_daemon import initialize
from engine import r5_policy


def test_state_recipe_change_then_anchor_change_resets_final(tmp_path,monkeypatch):
    state=initialize(tmp_path/'data');t=target('opt','source','SN II')
    t.meta['photometry']=[dict(mjd=t.t0_mjd,mag=18,filter='g'),dict(mjd=t.t0_mjd-.001,mag=None,limiting_mag=20,filter='g')]
    state.reconcile(state.snapshot(t,{'photometry':t.meta['photometry']},T0+1e6))
    for r in state.items(): state.update(r['id'],'done',finality='FINAL',phase='FINAL',result={'provisional_query_url':'p','acquisitions':['r5_data/x/acq_1/receipt.json']})
    state.end_if_complete('opt')
    old=r5_policy.recipe
    def changed(d):
        r=old(d);r['settings']['zmax_deg']=90;return r
    monkeypatch.setattr(r5_policy,'recipe',changed)              # e.g. the pending LONG/SHORT recipe ruling lands
    t.classification='SLSN-I'                                     # reclassification extends the horizon
    state.reconcile(state.snapshot(t,{'photometry':t.meta['photometry']},T0+2e6))
    rows={r['t_k']:r for r in state.items()}
    with state.connect() as db: print('event status:',db.execute('SELECT status FROM r5_events').fetchone()[0])
    for tk in (1000,100000,2678400):
        r=rows[tk];print(tk,r['state'],r['finality'],r['phase'],'rerun_pending',r['rerun_pending'],'result',r['result'])
    assert rows[1000]['finality']=='FINAL','unchanged FINAL window reset by horizon extension'


def test_state_render_failure_reclassifies_final_isolated(tmp_path,toy_repo,monkeypatch):
    state=state_target(tmp_path);r=__import__('engine.tests.test_r5_round3',fromlist=['make_runner']).make_runner(tmp_path,toy_repo,state,final_bundle(tmp_path/'fin'))
    def fail(*a,**kw):raise RuntimeError('injected presentation failure')
    monkeypatch.setattr(products,'render',fail)
    item=state.items()[0];r.one(item)
    assert state.get(item['id'])['state']=='done' and state.get(item['id'])['finality']=='FINAL'
    assert 'render_failed' in (state.data/'logs/r5_cleanup.jsonl').read_text()
    raw=json.loads(next((state.data/'r5_products').glob('*/1000_bin/SUMMARY/r*/record.json')).read_text())
    assert not Path(raw['record_path']).is_absolute() and not Path(raw['run_dir']).is_absolute()
