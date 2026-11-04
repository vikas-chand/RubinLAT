"""FINAL excluded_sun cum: retain_acquisitions never reclaims the raw acquisition the item references."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from common import setup
work, repo = setup('r1b')
import json, shutil
from pathlib import Path
from engine.tests.test_r5 import T0, state_target, prepared, bundle, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine import r5_products as products
from engine.r5_safety import products_verified, closed, retain_acquisitions
from engine.pipeline_common import write_json

for label, sun_ra in (('control_sun_far', 100.), ('sun_on_target', 10.)):
    w = work/label
    state = state_target(w)
    b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000))
    with_sun(b['ft2'], sun_ra, 20.)
    runner = R5Runner(repo, state, stages=MockStages(b), autofix=NoAgent(),
                      clock=lambda: wall_from_met(T0+2e6), lock_path=w/'fermi.lock')
    item = next(i for i in state.items() if i['t_k']==200000)
    runner.one(item)
    b['evidence'].update(ft2_refetched_met=T0+600000, full_window_refetch=True, provisional_query_url='old')
    runner.one(state.get(item['id']))
    item = state.get(item['id'])
    # emulate the referenced (non-latest) acquisition receipt
    data = state.data; oid = item['orcus_id']
    acq = data/'r5_data'/'geom'/'acq_1'; acq.mkdir(parents=True)
    for f in ('ph.fits','sc.fits'): shutil.copyfile(w/'raw'/f, acq/f)
    rel = lambda p: str(p.relative_to(data))
    write_json(acq/'receipt.json', dict(orcus_id=oid, ph_files=[rel(acq/'ph.fits')], sc_files=[rel(acq/'sc.fits')],
                                         query={}, query_url='q1', submit_met=0, files=[]))
    acq2 = data/'r5_data'/'geom'/'acq_2'; acq2.mkdir(parents=True)
    write_json(acq2/'receipt.json', dict(orcus_id=oid, ph_files=[], sc_files=[], query={}, query_url='q2', submit_met=1, files=[]))
    res = dict(item.get('result') or {}); res['acquisitions'] = [rel(acq/'receipt.json')]
    state.update(item['id'], result=res)
    # every other item: no references
    item = state.get(item['id'])
    with state.connect() as db: ev = dict(db.execute('SELECT orcus_id,status FROM r5_events'))
    cum = products.current(data, oid, 200000, 'cum')
    print(f'--- {label}: state={item["state"]} finality={item["finality"]} rerun_pending={item["rerun_pending"]} cum={cum["outcome"]}/{cum["finality"]}')
    print('  closed ->', closed(item, ev[oid]), ' products_verified ->', products_verified(data, item))
    removed = retain_acquisitions(data, state, oid=oid)
    print('  acquisitions reclaimed:', len(removed), ' ph.fits still on disk:', (acq/'ph.fits').exists())
