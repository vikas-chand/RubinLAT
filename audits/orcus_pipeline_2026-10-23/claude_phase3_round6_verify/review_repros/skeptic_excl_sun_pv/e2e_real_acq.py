"""Independent end-to-end check: real Acquisitions (fake non-FSSC fetcher), PROVISIONAL -> FINAL,
Sun 10 deg from target vs control Sun 90 deg away. No Fermitools, no network."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from common import setup
work, repo = setup('e2e')
import json
from pathlib import Path
from engine.tests.test_r5 import T0, state_target, bundle, MockStages, NoAgent
from engine.tests.test_r5_round6 import with_sun
from engine.r5_runner import R5Runner
from engine.r5_policy import wall_from_met
from engine.r5_data import Acquisitions
from engine import r5_products as products
from engine.r5_safety import products_verified, closed

for label, sun in (('control_sun_90deg', (100., 20.)), ('sun_10deg', (10., 30.))):
    w = work/label
    state = state_target(w)
    clock = [wall_from_met(T0+200000+43200+7000)]
    n = [0]
    class Fetch:
        def acquire(self, q, dest):
            n[0] += 1
            r = bundle(dest, start=q['met_start'], stop=q['met_stop'], count=4)
            with_sun(dest/'sc.fits', *sun)
            return dict(r, query=q, submit_met=q['met_stop'], query_url='https://fermi.gsfc.nasa.gov/q/'+str(n[0]))
    class Stages(MockStages):
        def __init__(self):
            super().__init__(None); self.acquisitions = Acquisitions(state.data, Fetch())
        def fetch(self, item, anchor, snapshot_met, now_met):
            return self.acquisitions.obtain(item, anchor, snapshot_met, now_met)
        def measure(self, event, plan, role, b, live, run, *, lock_held):
            out = super().measure(event, plan, role, b, live, run, lock_held=lock_held)
            for name in ('srcmaps.fits', 'ltcube.fits', 'gtmktime.fits'): (run/name).write_bytes(b'x'*4096)
            return out
    runner = R5Runner(repo, state, stages=Stages(), autofix=NoAgent(), clock=lambda: clock[0], lock_path=w/'fermi.lock')
    item = next(i for i in state.items() if i['t_k']==200000)
    runner.one(item)                                   # PROVISIONAL
    item = state.get(item['id'])
    print(f'--- {label}: after pass 1 state={item["state"]} phase={item["phase"]} finality={item["finality"]}')
    clock[0] = wall_from_met(T0+200000+72*3600+43200+5000)
    runner.one(state.get(item['id']))                  # FINAL
    item = state.get(item['id'])
    data = state.data; oid = item['orcus_id']
    with state.connect() as db: ev = dict(db.execute('SELECT orcus_id,status FROM r5_events'))
    cum = products.current(data, oid, 200000, 'cum'); binr = products.current(data, oid, 200000, 'bin')
    img = products.current(data, oid, 200000, 'cum', 'IMAGE')
    print(f'  state={item["state"]} finality={item["finality"]} rerun_pending={item["rerun_pending"]} '
          f'bin={binr["outcome"]}/{binr["interval"]["recipe"]["name"]}/{binr["finality"]} '
          f'cum={cum["outcome"]}/{cum["interval"]["recipe"]["name"]}/{cum["finality"]} IMAGE={bool(img)}')
    print('  required_products', item['result'].get('required_products'), ' acquisitions', item['result'].get('acquisitions'))
    print('  closed ->', closed(item, ev[oid]), ' products_verified ->', products_verified(data, item))
    for ref in item['result']['acquisitions']:
        p = data/ref
        print('   receipt', p.parent.name, 'manifest' if (p.parent/'retention_manifest.json').exists() else 'no-manifest',
              'ph.fits exists' if (p.parent/'ph.fits').exists() else 'ph.fits GONE')
    heavy = list((data/'r5_runs'/str(item['id'])).rglob('srcmaps.fits'))
    print('  srcmaps.fits surviving under item runs:', [str(h.relative_to(data)) for h in heavy])
    print('  active bin run_dir:', Path(binr['run_dir']).relative_to(data) if binr.get('run_dir') else None)
