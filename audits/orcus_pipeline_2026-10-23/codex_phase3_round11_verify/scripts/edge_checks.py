"""Remaining column attributes and epoch tolerance boundaries."""
import copy
import json
from pathlib import Path
import numpy as np
from astropy.io import fits
from engine import r5_data,r5_moon

O=Path(__file__).resolve().parents[1];R=O/'extra_cases_v3';R.mkdir()
base=O/'ft2_cases_v2/extension_split_primary_scalar'
records=[]
for label,header in [('scale',{'TSCAL1':2}),('zero',{'TZERO1':100}),('name',{'TTYPE11':'LABEL_CHANGED'}),('start',{'TBCOL11':20})]:
    d=R/label;d.mkdir();files=[]
    for k in range(4):
        p=d/f'{k}.fits'
        with fits.open(base/f'part_{k}.fits',memmap=False) as h:
            fits.HDUList([x.copy() for x in h]).writeto(p)
        if k==3:
            with fits.open(p,mode='update') as h:h['SC_DATA'].header.update(header)
        files.append(p)
    with fits.open(files[0]) as a,fits.open(files[-1]) as b:
        colrepr_different=str(a['SC_DATA'].columns)!=str(b['SC_DATA'].columns)
        metadata_equal=r5_moon.geometry_metadata(a['SC_DATA'],a[0].header)==r5_moon.geometry_metadata(b['SC_DATA'],b[0].header)
    dest=d/'join.fits'
    try:r5_data.join_spacecraft(files,dest);error=None
    except Exception as e:error=repr(e)
    records.append(dict(case=label,old_schema_comparison_rejects=colrepr_different,
        metadata_equal=metadata_equal,error=error,no_output=not list(d.glob('join.fits*')),
        passed=(metadata_equal and ((colrepr_different and error is not None and not list(d.glob('join.fits*')))
                                    if label!='start' else (not colrepr_different and error is None and dest.exists())))))
for steps,accept in [(0,True),(1,True),(2,False)]:
    d=R/f'epoch_ulp_{steps}';d.mkdir()
    value=59001.375
    for _ in range(steps):value=float(np.nextafter(value,np.inf))
    p=d/'ft2.fits'
    with fits.open(base/'part_0.fits',memmap=False) as h:
        hd=fits.HDUList([x.copy() for x in h]);hd['SC_DATA'].header.update(MJDREF=value,MJDREFI=59001.,MJDREFF=.375);hd.writeto(p)
    dest=d/'join.fits'
    try:r5_data.join_spacecraft([p],dest);error=None
    except Exception as e:error=repr(e)
    records.append(dict(case=f'epoch_ulp_{steps}',expected_join=accept,joined=dest.exists(),error=error,
                        passed=dest.exists()==accept and (accept or not list(d.glob('join.fits*')))))
(O/'edge_results_v3.json').write_text(json.dumps(records,indent=2))
print(json.dumps(dict(cases=len(records),failures=[r for r in records if not r['passed']])))
