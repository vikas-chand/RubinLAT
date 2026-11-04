"""Independent FT2 matrices: four HDUs, reordered columns, four chunks."""
import copy
import hashlib
import json
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.utils import iers
from engine import r5_data, r5_moon, r5_policy

iers.conf.auto_download = False
OUT = Path(__file__).resolve().parents[1]
W = OUT.parents[2]
ROOT = OUT/'ft2_cases_v2'
ROOT.mkdir(exist_ok=True)
BASE = dict(timesys='tt',timeref='LOCAL',timezero=0.,timeunit='s',position_unit='m',
            equinox=2000.,radecsys='FK5',mjdrefi=51910.,mjdreff=(51910.+64.184/86400)-51910.)
results=[]

def make(path, k, primary=None, extension=None, unit='m', edit=None):
    start=800000000.+k*200+np.array([0.,41.,113.])
    pos=np.array([[6.8e6,1.2e6,-2e6],[6.7e6,1.4e6,-1.9e6],[6.6e6,1.6e6,-1.8e6]])
    if unit == 'km' or (unit is None and (primary or {}).get('TUNIT9')=='km'):
        pos/=1000
    columns=[
        fits.Column(name='DATA_QUAL',format='I',null=-9,array=[1,1,1]),
        fits.Column(name='START',format='D',unit='s',disp='F16.3',array=start),
        fits.Column(name='GOOD_FLAG',format='L',array=[True,False,True]),
        fits.Column(name='STOP',format='D',unit='s',array=start+17),
        fits.Column(name='LAT_CONFIG',format='B',array=[1,1,1]),
        fits.Column(name='LIVETIME',format='D',unit='s',array=[12.,14.,15.]),
        fits.Column(name='RA_ZENITH',format='E',unit='deg',array=[47.,47.,47.]),
        fits.Column(name='DEC_ZENITH',format='E',unit='deg',array=[-12.,-12.,-12.]),
        fits.Column(name='SC_POSITION',format='3D',unit=unit,dim='(3)',array=pos),
        fits.Column(name='FLAGS',format='5X',array=[[1,0,0,1,0],[0,1,1,0,1],[1,1,0,0,1]]),
        fits.Column(name='LABEL',format='8A',array=['a','b','c']),
    ]
    t=fits.BinTableHDU.from_columns(columns,name='SC_DATA')
    t.header.update(extension or {})
    if edit:
        t=edit(t)
    p=fits.PrimaryHDU();p.header.update(primary or {})
    extra=fits.ImageHDU(np.array([[2,7],[3,9]],dtype='i2'),name='AUX_IMAGE')
    tail=fits.BinTableHDU.from_columns([fits.Column(name='VALUE',format='J',array=[73])],name='AUX_TABLE')
    fits.HDUList([p,extra,t,tail]).writeto(path)
    return path

def run(name,specs,expected,accept,reason=None):
    root=ROOT/name;root.mkdir()
    paths=[make(root/f'part_{k}.fits',k,**spec) for k,spec in enumerate(specs)]
    rec=dict(case=name,expect_join=accept,reason=reason,metadata_checks=[],moon_checks=[])
    for path, want in zip(paths,expected):
        with fits.open(path,memmap=False) as hd:
            try:
                meta=r5_moon.geometry_metadata(hd['SC_DATA'],hd[0].header)
                rec['metadata_checks'].append(dict(actual=meta,expected=want,pass_=meta==want))
            except Exception as exc:
                rec['metadata_checks'].append(dict(error=repr(exc),pass_=want is None))
                continue
        window=dict(met_start=800000000.,met_stop=800001000.,recipe=r5_policy.recipe(1000))
        _,_,diag=r5_data.diagnostic_rows(path,window,47.,-12.)
        seen=[]; actual=r5_moon.spacecraft_moon_angles
        def recording(start,position,ra,dec,geometry):
            seen.append(dict(geometry));return actual(start,position,ra,dec,geometry)
        r5_moon.spacecraft_moon_angles=recording
        try:
            answer=r5_moon.moon_separation(path,window,47.,-12.)
            rec['moon_checks'].append(dict(pass_=diag==want and seen==[want] and answer['moon_status']=='ok',result=answer))
        except Exception as exc:
            unsupported=want['equinox']!=2000 or want['radecsys'] not in ('ICRS','FK5') or name=='schema_dimension'
            rec['moon_checks'].append(dict(pass_=unsupported and diag==want and seen==[want],error=repr(exc)))
        finally:
            r5_moon.spacecraft_moon_angles=actual
    dest=root/'combined.fits'
    try:
        r5_data.join_spacecraft(paths,dest);rec['joined']=True
        with fits.open(dest,memmap=False) as h:
            rec['joined_rows']=len(h['SC_DATA'].data)
            rec['joined_metadata']=r5_moon.geometry_metadata(h['SC_DATA'],h[0].header)
            rec['output_ok']=len(h)==4 and len(h['SC_DATA'].data)==3*len(paths) and rec['joined_metadata']==expected[0]
    except Exception as exc:
        rec.update(joined=False,error=repr(exc),no_output=not list(root.glob('combined.fits*')))
    rec['passed']=(rec['joined']==accept and all(x['pass_'] for x in rec['metadata_checks']+rec['moon_checks'])
                   and (rec.get('output_ok',False) if accept else rec.get('no_output',False)))
    results.append(rec)
    (OUT/'ft2_results_v2.json').write_text(json.dumps(results,indent=2))

def expect(**kw):
    return dict(BASE,**kw)

# Required scopes, including every keyword family and position TUNIT at column 9.
all_header=dict(MJDREF=59001.375,RADESYS='ICRS',EQUINOX=2000.,TIMESYS='UTC',TIMEREF='LOCAL',TIMEZERO=37.,TIMEUNIT='s',TUNIT9='km')
all_meta=expect(mjdrefi=59001.,mjdreff=.375,radecsys='ICRS',timesys='utc',timezero=37.,position_unit='km')
run('extension_only',[dict(extension=all_header,unit='km')]*4,[all_meta]*4,True)
run('primary_only',[dict(primary=all_header,unit=None)]*4,[all_meta]*4,True)
run('equivalent_scopes',[dict(primary=all_header,unit=None),dict(extension=all_header,unit='km')]*2,[all_meta]*4,True)
run('default_missing_units',[dict(unit=None),dict(unit='m')]*2,[BASE]*4,True)
run('extension_split_primary_scalar',[
    dict(primary={'MJDREF':58000.+k},extension={'MJDREFI':59001,'MJDREFF':.375}) for k in range(4)],
    [expect(mjdrefi=59001.,mjdreff=.375)]*4,True)
run('extension_scalar_primary_split',[
    dict(primary={'MJDREFI':58000+k,'MJDREFF':.625},extension={'MJDREF':59001.375}) for k in range(4)],
    [expect(mjdrefi=59001.,mjdreff=.375)]*4,True)
run('masked_primary_different_last_epoch',[
    dict(primary={'MJDREF':58000.25},extension={'MJDREFI':59001+(k==3),'MJDREFF':.375}) for k in range(4)],
    [expect(mjdrefi=59001.+(k==3),mjdreff=.375) for k in range(4)],False)
run('aliases_in_both_directions',[
    dict(primary={'RADESYS':'FK4'},extension={'RADECSYS':'ICRS'}),
    dict(primary={'RADECSYS':'FK4'},extension={'RADESYS':'ICRS'}),
    dict(primary={'RADESYS':'ICRS'}),dict(extension={'RADECSYS':'ICRS'})],
    [expect(radecsys='ICRS')]*4,True)

families=[('MJDREF',59001.375,'mjdrefi',59001.),('EQUINOX',1950.,'equinox',1950.),
          ('RADECSYS','ICRS','radecsys','ICRS'),('TIMESYS','UTC','timesys','utc'),
          ('TIMEREF','SOLARSYSTEM','timeref','SOLARSYSTEM'),('TIMEUNIT','d','timeunit','d'),
          ('TIMEZERO',63.,'timezero',63.),('TUNIT9','km','position_unit','km')]
for key,value,field,eff in families:
    wanted=expect(**{field:eff})
    if key=='MJDREF':wanted['mjdreff']=.375
    for scope in ('primary','extension'):
        specs=[dict(unit=None) for _ in range(4)]
        specs[-1][scope]={key:value}
        run(f'last_only_{scope}_{key}',specs,[BASE]*3+[wanted],False)
    # A different primary value may not override an authoritative extension family.
    specs=[dict(primary={key:value},extension={'MJDREF':51910.+64.184/86400} if key=='MJDREF' else
                {key:dict(EQUINOX=2000.,RADECSYS='FK5',TIMESYS='TT',TIMEREF='LOCAL',TIMEUNIT='s',TIMEZERO=0.,TUNIT9='m')[key]},unit=None)]*4
    run('masked_primary_'+key,specs,[BASE]*4,True)

for scope in ('primary','extension'):
    for tag,bad in [('epoch',dict(MJDREF=59001.375,MJDREFI=59002,MJDREFF=.375)),
                    ('frame',dict(RADESYS='ICRS',RADECSYS='FK5'))]:
        specs=[{}, {}, {}, {scope:bad}]
        run(f'contradiction_{scope}_{tag}',specs,[BASE]*3+[None],False)
run('matching_redundant_encodings',[dict(extension=dict(MJDREF=59001.375,MJDREFI=59001,MJDREFF=.375,RADESYS='FK5',RADECSYS='fk5'))]*4,
    [expect(mjdrefi=59001.,mjdreff=.375)]*4,True)

# The new column comparison must still reject all original non-position schema changes.
schema_changes={'nonposition_unit':(1,'unit','d'),'format':(4,'format','I'),
                'dimension':(8,'dim','(1,3)'),'null':(0,'null',-8),
                'display':(1,'disp','F18.5'),'time_reference':(1,'time_ref_pos','BARYCENTER'),
                'coordinate_type':(1,'coord_type','TIME'),'coordinate_unit':(1,'coord_unit','s'),
                'reference_point':(1,'coord_ref_point',2),'reference_value':(1,'coord_ref_value',2.),
                'increment':(1,'coord_inc',2.)}
for name,(idx,attr,val) in schema_changes.items():
    def change(t,idx=idx,attr=attr,val=val):
        cols=[copy.copy(c) for c in t.columns]
        if attr=='format':cols[4]=fits.Column(name='LAT_CONFIG',format='I',array=[1,1,1])
        else:setattr(cols[idx],attr,val)
        return fits.BinTableHDU.from_columns(cols,header=t.header,name=t.name)
    run('schema_'+name,[{}, {}, {}, dict(edit=change)],[BASE]*4,False)

# Native chunks: deliberately uneven cuts and shuffled delivery order; do not reuse
# phase3_archive.select_hdu or any replay splitting helper.
native=W/'RubinLAT_data/test_tmp_phase3/round5_replay/science/archive/SN_field/ft2.fits'
sha=lambda p:hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
before=sha(native);nr=OUT/'native_v2';nr.mkdir()
with fits.open(native,memmap=False) as h:
    t=h['SC_DATA'];n=len(t.data);splits=[0,117,123457,n-903,n]
    files=[]
    for k,(lo,hi) in enumerate(zip(splits[:-1],splits[1:])):
        hd=fits.HDUList([x.copy() for x in h]);cols=[]
        for c in t.columns:
            c2=copy.copy(c);c2.array=np.array(t.data[c.name][lo:hi]);cols.append(c2)
        hd['SC_DATA']=fits.BinTableHDU.from_columns(cols,header=t.header,name='SC_DATA')
        path=nr/f'chunk{k}.fits';hd.writeto(path);hd.close();files.append(path)
    dest=nr/'combined.fits'
    r5_data.join_spacecraft([files[i] for i in (2,0,3,1)],dest)
    with fits.open(dest,memmap=False) as joined:
        equal={c.name:bool(np.array_equal(t.data[c.name],joined['SC_DATA'].data[c.name])) for c in t.columns}
        report=dict(input=str(native),before_sha256=before,after_sha256=sha(native),rows=n,
                    joined_rows=len(joined['SC_DATA'].data),columns=equal,
                    geometry_equal=r5_moon.geometry_metadata(t,h[0].header)==r5_moon.geometry_metadata(joined['SC_DATA'],joined[0].header),
                    column_definitions_equal=t.columns.info(output=False)==joined['SC_DATA'].columns.info(output=False))
        report['passed']=all(equal.values()) and report['geometry_equal'] and report['column_definitions_equal'] and before==report['after_sha256'] and n==report['joined_rows']
(OUT/'native_results_v2.json').write_text(json.dumps(report,indent=2))
print(json.dumps(dict(cases=len(results),failed=[x['case'] for x in results if not x['passed']],native_passed=report['passed'])))
