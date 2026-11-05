"""Adversarial scratch probes for FT2 joins, QC exemption and retained inputs."""
from pathlib import Path
import os,sys,json,hashlib,copy,shutil
import numpy as np
from astropy.io import fits
V=Path(__file__).resolve().parents[1];W=V.parents[2];sys.path.insert(0,str(W))
from engine.r5_data import join_spacecraft
from engine.r5_moon import geometry_metadata

def make(path,start,primary=None,extension=None):
    t=fits.BinTableHDU.from_columns([fits.Column(name='START',format='D',unit='s',array=[start]),fits.Column(name='STOP',format='D',unit='s',array=[start+10]),fits.Column(name='SC_POSITION',format='3D',unit='m',array=[[7000000.,0.,0.]])],name='SC_DATA')
    p=fits.PrimaryHDU()
    for k,v in (primary or {}).items():p.header[k]=v
    for k,v in (extension or {}).items():t.header[k]=v
    fits.HDUList([p,t]).writeto(path)

def main():
    root=V/'code_probes_completed';root.mkdir(exist_ok=True);cases=[]
    specs=[
        ('different_extension_equinox',{},dict(EQUINOX=2000.),{},dict(EQUINOX=1950.),True),
        ('different_extension_mjdref',{},dict(MJDREFI=51910.,MJDREFF=.25),{},dict(MJDREFI=51911.,MJDREFF=.25),True),
        ('primary_scalar_masks_extension_split',dict(MJDREF=51910.25),dict(MJDREFI=51910.,MJDREFF=.25),dict(MJDREF=51910.25),dict(MJDREFI=51911.,MJDREFF=.25),True),
        ('same_extension_split_different_primary_scalar',dict(MJDREF=51000.25),dict(MJDREFI=51910.,MJDREFF=.25),dict(MJDREF=52000.25),dict(MJDREFI=51910.,MJDREFF=.25),False),
        ('equivalent_scalar_split',{},dict(MJDREF=51910.25),{},dict(MJDREFI=51910.,MJDREFF=.25),False),
        ('alias_primary_masks_extension',dict(RADESYS='FK4'),dict(RADECSYS='FK5',EQUINOX=2000.),dict(RADESYS='FK4'),dict(RADECSYS='FK5',EQUINOX=2000.),False),
    ]
    for label,pa,ea,pb,eb,reject in specs:
        d=root/label;d.mkdir();a=d/'a.fits';b=d/'b.fits';dest=d/'joined.fits'
        make(a,0,pa,ea);make(b,10,pb,eb)
        geoms=[]
        for p in (a,b):
            try:
                with fits.open(p) as h:geoms.append(geometry_metadata(h[1],h[0].header))
            except Exception as exc:geoms.append(dict(error=str(exc)))
        try:join_spacecraft([a,b],dest);error=None
        except Exception as exc:error=repr(exc)
        cases.append(dict(case=label,primary_a=pa,extension_a=ea,primary_b=pb,extension_b=eb,expected_reject=reject,actual_reject=error is not None,error=error,output_exists=dest.exists(),decoded_geometry=geoms))
    # Native-data join from fresh scratch halves, preserving all decoded columns.
    native=V.parent/'round5_replay/science/archive/SN_field/ft2.fits'
    paths=[]
    with fits.open(native,memmap=False) as h:
        original=h['SC_DATA'].data.copy();total=len(original);mid=total//2
        for i,sl in enumerate((slice(None,mid),slice(mid,None))):
            fresh=fits.HDUList([x.copy() for x in h]);fresh['SC_DATA'].data=original[sl]
            path=root/f'native_{i}.fits';fresh.writeto(path);paths.append(path)
    joined=root/'native_joined.fits';join_spacecraft(paths,joined)
    with fits.open(joined) as h:native_equal=all(np.array_equal(original[name],h['SC_DATA'].data[name]) for name in original.names)
    from engine.r5_qc import rescore
    q=dict(status='PASS',free_params=[dict(source='target',param='Prefactor',value=0.,error=.2,min=0.,max=1e6)])
    zero=rescore(q,'target');assert zero['status']=='PASS' and zero['free_params'][0]['bound_exempt']
    from engine.r5_identity import import_closure
    from engine.r5_policy import recipe
    from engine.r5_safety import HEAVY
    protected=json.loads((V/'baseline.json').read_text())['protected'];protected_matches={p:hashlib.sha256((W/p).read_bytes()).hexdigest()==hashlib.sha256((V/'round9_snapshot'/p).read_bytes()).hexdigest() for p in protected}
    result=dict(ft2_cases=cases,native_join=dict(rows=total,all_columns_equal=native_equal),valid_zero_target_qc=zero,protected_unchanged_vs_round9=protected_matches,execution_closure_includes_new_modules=all(p in import_closure(W) for p in ('engine/r5_neighbours.py','engine/r5_qc.py')),settings={str(d):recipe(d)['settings'] for d in (1000,864000,3000000)},diagnostic_names_not_heavy=all(not any(Path(p).stem.startswith(x) for x in HEAVY) for p in ('neighbour_counts.fits','neighbour_events.npz')))
    (V/'code_probes.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
