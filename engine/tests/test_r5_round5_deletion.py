"""deletion-1: an interrupted run cleanup leaves ccube.fits deleted and gtmktime.fits present.
The runner's only 're-prepare?' test is gtmktime.fits, so a later deep product is built from the
half-deleted binned run, and every science builder silently switches to its unbinned branch."""
from pathlib import Path
import json, os, pathlib
import numpy as np
import pytest
from astropy.io import fits
from astropy.wcs import WCS
from engine.tests.test_r5 import state_target, prepared, MockStages, T0
from engine.tests.test_r5_round3 import make_runner, final_bundle
from engine import r5_products as products
from engine.r5_runner import FollowupStages
from engine.r5_safety import cleanup_runs
from engine.pipeline_common import write_json

LONG = ('ft2.fits','selected.fits','gtmktime.fits','ltcube.fits','ccube.fits','bexpmap.fits','srcmaps.fits')


def populate_long_run(run, source_name):
    """The file set r5_recipes.prepare writes for a LONG (binned) window."""
    w = WCS(naxis=3); w.wcs.crpix = [25.5, 25.5, 1]; w.wcs.cdelt = [-.2, .2, 1]
    w.wcs.crval = [10., 20., 100.]; w.wcs.ctype = ['RA---STG', 'DEC--STG', 'Energy']
    fits.PrimaryHDU(np.ones((3, 50, 50)), w.to_header()).writeto(run/'ccube.fits')
    ev = fits.BinTableHDU.from_columns([fits.Column(name=k, format='D', array=v) for k, v in
         dict(RA=np.full(5, 10.), DEC=np.full(5, 20.), ENERGY=np.full(5, 1000.)).items()], name='EVENTS')
    ev.header['TSTART'] = T0; ev.header['TSTOP'] = T0+1000
    fits.HDUList([fits.PrimaryHDU(), ev]).writeto(run/'gtmktime.fits')
    for name in LONG:
        if not (run/name).exists(): fits.PrimaryHDU(np.zeros(4)).writeto(run/name)
    (run/'model.xml').write_text(f'<source_library><source name="{source_name}" type="PointSource"/>'
                                 '<source name="4FGL J0000.0+0000" type="PointSource"/></source_library>')
    write_json(run/'prep_meta.json', dict(edisp_bins=-1, recipe={'name': 'LONG'}))


def scenario(tmp_path, toy_repo, monkeypatch, crash):
    state = state_target(tmp_path)
    item = state.items()[0]
    raw = prepared(tmp_path/'b')                      # PROVISIONAL delivery
    fin = final_bundle(tmp_path/'f')                  # FINAL delivery, identical window rows
    fin.update({k: raw[k] for k in ('ph_files', 'sc_files', 'ft2', 'ph_list', 'files')})

    class LongStages(MockStages):
        def measure(self, event, plan, role, bundle, live, run, *, lock_held):
            out = super().measure(event, plan, role, bundle, live, run, lock_held=lock_held)
            if role == 'cum': populate_long_run(run, event['source_name'])
            return out
    r = make_runner(tmp_path, toy_repo, state, raw); r.stages = LongStages(raw)

    original = pathlib.Path.unlink
    def crashing_unlink(self, *a, **k):
        if crash and self.name == 'gtmktime.fits' and 'r5_runs' in self.parts:
            raise KeyboardInterrupt('simulated SIGKILL/power loss during cleanup')
        return original(self, *a, **k)
    monkeypatch.setattr(pathlib.Path, 'unlink', crashing_unlink)
    try:
        r.one(item)                                    # PROVISIONAL fit + IMAGE, then cleanup
        print('first claim: cleanup finished without interruption')
    except KeyboardInterrupt as exc:
        print('first claim: process died inside cleanup_runs ->', exc)
    monkeypatch.setattr(pathlib.Path, 'unlink', original)

    row = state.get(item['id'])
    summary = products.current(state.data, item['orcus_id'], item['t_k'], 'cum')
    run = Path(summary['run_dir'])
    manifest = json.loads((run/'run_manifest.json').read_text())
    print('after first claim: item', row['state'], row['finality'], '| manifest', manifest['status'],
          '| manifest order', [Path(f['path']).name for f in manifest['files']])
    print('heavy files still present in published cum run:', sorted(n for n in LONG if (run/n).exists()))

    # A coincidence match arrives; at FINAL the identical window reuses SUMMARY and IMAGE,
    # and POSITION/SPECTRUM become due for this checkpoint.
    p = state.data/'products/fixture/COINCIDENCES/COINCIDENCES.json'
    write_json(p, dict(event={'orcus_id': item['orcus_id']},
                       numbers={'status': 'complete', 'matches': [{'id': 7, 'window': [1, 2]}]}))
    prepares, seen, branch = [], [], []
    def prepare(run_, name, plan, window, bundle, **kw):
        prepares.append(run_.name); run_.mkdir(parents=True); populate_long_run(run_, name)
    monkeypatch.setattr('engine.r5_recipes.prepare', prepare)
    monkeypatch.setattr('engine.rubinlat_search.fermi_env', lambda **kw: None)

    class Sentinel(Exception): pass
    def stub_gt(tool, **params):
        branch.append(tool); raise Sentinel
    def stub_refine(*a, **k):
        branch.append('refine_position(UNBINNED)'); raise Sentinel
    monkeypatch.setattr('engine.product_science.run_gt', stub_gt)
    monkeypatch.setattr('engine.rubinlat_search.refine_position', stub_refine)

    class Stages(FollowupStages):
        def product(self, product, event, run_, out, summary, **kw):
            from engine import product_science as science
            seen.append((product, run_.name, (run_/'ccube.fits').exists(), (run_/'gtmktime.fits').exists()))
            if product == 'POSITION':
                out.mkdir(parents=True, exist_ok=True)
                try: science.position(run_, event, out)
                except Sentinel: pass
            return {'status': 'ok'}, []
    r.stages = Stages(state.data); r.stages.fetch = lambda *a: fin
    r.one(state.get(item['id']))
    row = state.get(item['id'])
    print('second claim (FINAL): item', row['state'], row['finality'], '| re-prepares:', prepares)
    print('deep products built from (product, run dir, ccube present, gtmktime present):', seen)
    print('science.position branch taken:', branch)
    manifest = json.loads((run/'run_manifest.json').read_text())
    print('after second claim: original run manifest', manifest['status'])
    return seen, prepares, branch


def test_deletion_3_one_repreparation(tmp_path, toy_repo, monkeypatch):
    seen, prepares, branch = scenario(tmp_path, toy_repo, monkeypatch, crash=False)
    assert len(prepares)==1 and all(name.startswith('reprepare_') for _, name, _, _ in seen)


def test_deletion_1_partial_cleanup_reprepares(tmp_path, toy_repo, monkeypatch):
    seen, prepares, branch = scenario(tmp_path, toy_repo, monkeypatch, crash=True)
    assert len(prepares)==1
    assert all(name=='reprepare_cum' and ccube and gtm for _,name,ccube,gtm in seen)
    assert 'refine_position(UNBINNED)' not in branch


def test_deletion_1_manifest_and_recipe_inputs(tmp_path):
    from engine.r5_recipes import reusable_run,validate_run
    from engine.pipeline_common import ConfigError
    run=tmp_path/'run';run.mkdir();populate_long_run(run,'R5_1')
    assert validate_run(run) is True
    (run/'ccube.fits').unlink()
    assert not reusable_run(run)
    with pytest.raises(ConfigError):FollowupStages(tmp_path).product('IMAGE',{},run,tmp_path/'out',{},lock_held=True)
    fits.PrimaryHDU().writeto(run/'ccube.fits')
    assert reusable_run(run)
    write_json(run/'run_manifest.json',{'status':'pending'})
    assert not reusable_run(run)


def test_deletion_1_cleanup_deletes_sentinel_first(tmp_path,monkeypatch):
    from engine.r5_safety import execute_manifest
    run=tmp_path/'r5_runs/1/a/cum';run.mkdir(parents=True)
    for name in ('ccube.fits','gtmktime.fits','ft2.fits'):(run/name).write_bytes(b'fits')
    removed=[];original=os.unlink
    def unlink(name,*a,**kw):removed.append(str(name));return original(name,*a,**kw)
    monkeypatch.setattr(os,'unlink',unlink)
    execute_manifest(tmp_path,run,run/'run_manifest.json',sorted(run.glob('*.fits')),'r5_runs')
    assert removed[0]=='gtmktime.fits'


def test_deletion_5_pinned_directory_survives_parent_swap(tmp_path,monkeypatch):
    from engine.r5_safety import execute_manifest
    from engine import r5_safety
    data=tmp_path/'data';run=data/'r5_runs/1/a/cum';run.mkdir(parents=True)
    (run/'gtmktime.fits').write_bytes(b'original')
    outside=tmp_path/'outside';outside.mkdir();(outside/'gtmktime.fits').write_bytes(b'irreplaceable')
    swapped=[];real_record=r5_safety.file_record;real_read=os.read
    def swap():
        if not swapped and (run/'run_manifest.json').exists():
            run.rename(run.with_name('moved'));run.symlink_to(outside,target_is_directory=True);swapped.append(True)
    # The legacy loop hashes by path; the fixed loop hashes an opened fd.
    def record(path,*a,**kw):
        result=real_record(path,*a,**kw);swap();return result
    def read(fd,n):
        result=real_read(fd,n);swap();return result
    monkeypatch.setattr(r5_safety,'file_record',record);monkeypatch.setattr(os,'read',read)
    try:execute_manifest(data,run,run/'run_manifest.json',[run/'gtmktime.fits'],'r5_runs')
    except (ValueError,OSError):pass
    assert swapped and (outside/'gtmktime.fits').read_bytes()==b'irreplaceable'
    assert not (outside/'run_manifest.json').exists()
