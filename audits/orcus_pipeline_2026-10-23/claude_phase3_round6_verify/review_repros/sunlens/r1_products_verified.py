"""excluded_sun cum -> products_verified False -> cleanup never reclaims run intermediates / acquisitions."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from common import setup
work, repo = setup('r1')
import json
from pathlib import Path
from astropy.io import fits
from engine.tests.test_r5 import T0, state_target, prepared, bundle, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine import r5_products as products
from engine.r5_safety import products_verified, cleanup_runs

for label, sun_ra in (('control_sun_far', 100.), ('sun_on_target', 10.)):
    w = work/label
    state = state_target(w)
    b = prepared(w/'adapter', bundle(w/'raw', stop=T0+600000))
    with_sun(b['ft2'], sun_ra, 20.)
    runner = R5Runner(repo, state, stages=MockStages(b), autofix=NoAgent(),
                      clock=lambda: wall_from_met(T0+2e6), lock_path=w/'fermi.lock')
    item = next(i for i in state.items() if i['t_k']==200000)
    runner.one(item)
    item = state.get(item['id'])
    cum = products.current(state.data, item['orcus_id'], 200000, 'cum')
    binr = products.current(state.data, item['orcus_id'], 200000, 'bin')
    img = products.current(state.data, item['orcus_id'], 200000, 'cum', 'IMAGE')
    print(f'--- {label}: item state={item["state"]} outcome(bin)={item["outcome"]} finality={item["finality"]}')
    print('  bin outcome', binr['outcome'], 'recipe', binr['interval']['recipe']['name'], 'run_dir set', bool(binr.get('run_dir')))
    print('  cum outcome', cum['outcome'], 'recipe', cum['interval']['recipe']['name'], 'IMAGE record', bool(img))
    print('  products_verified ->', products_verified(state.data, item))
    # plant a heavy intermediate in the bin run dir (MockStages creates an empty run dir)
    heavy = Path(binr['run_dir'])/'srcmaps.fits'; heavy.write_bytes(b'x'*1024)
    cleanup_runs(state.data, state, oid=item['orcus_id'])
    print('  bin run heavy srcmaps.fits survives cleanup ->', heavy.exists())
