"""Independent warning parity, boundary, identity and publication probes."""
import copy
from dataclasses import asdict
import hashlib
from html import unescape
import importlib.util
import json
import os
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from engine import r5_data, r5_identity, r5_neighbours, r5_policy, r5_products
from engine.product_store import digest

OUT=Path(__file__).resolve().parents[1];W=OUT.parents[2]
R=OUT/'warning_cases';R.mkdir()
oldspec=importlib.util.spec_from_file_location('round10_neighbour_reference',OUT/'round10_snapshot/engine/r5_neighbours.py')
old=importlib.util.module_from_spec(oldspec);oldspec.loader.exec_module(old)
names=['core','variable','low','edge','unmodeled','outside','median']
cols=[fits.Column(name='DEJ2000',format='D',array=[-12.]*7),
      fits.Column(name='Source_Name',format='20A',array=names),
      fits.Column(name='Variability_Index',format='D',array=[10,71,1,90,90,90,30]),
      fits.Column(name='ASSOC1',format='40A',array=['Verifier <A&B>','','','','','','']),
      fits.Column(name='Flux1000',format='D',array=[100,1,0.1,2,3,1000,2]),
      fits.Column(name='RAJ2000',format='D',array=[47.25,49.1,47.8,51.95,45.3,60,46.4])]
cat=R/'catalog.fits';table=fits.BinTableHDU.from_columns(cols,name='LAT_Point_Source_Catalog')
table.header['VARMIN']=30.;table.header['VERSION']='independent-r11'
fits.HDUList([fits.PrimaryHDU(),fits.ImageHDU(np.ones((2,2)),name='AUX'),table]).writeto(cat)
os.environ['RUBINLAT_FGL']=str(cat)
settings=r5_policy.recipe(864000)['settings']['neighbour_check'];event=dict(ra=47.,dec=-12.)
wcs=WCS(naxis=2);wcs.wcs.crpix=[49,43];wcs.wcs.crval=[47,-12];wcs.wcs.cdelt=[-.125,.125];wcs.wcs.ctype=['RA---CAR','DEC--CAR']
eb=fits.BinTableHDU.from_columns([
    fits.Column(name='E_MAX',format='D',unit='keV',array=[1e6,2e6,1e7,1e8]),
    fits.Column(name='E_MIN',format='D',unit='keV',array=[3e5,1e6,2e6,1e7])],name='EBOUNDS')
inc=fits.BinTableHDU.from_columns([fits.Column(name='NAME',format='20A',array=['core','variable','edge','median'])],name='CATALOG_SOURCES')
yy,xx=np.indices((84,96));spatial=.014+.00001*xx+.00002*yy
def strip(v):
    if isinstance(v,dict):return {k:strip(x) for k,x in v.items() if k not in {'warning','warnings','neighbour_warnings'}}
    if isinstance(v,list):return [strip(x) for x in v]
    return v

from engine.connector import AlertTarget
from engine.r5_daemon import initialize
from engine.fetch import met_to_mjd
state=initialize(R/'pipeline')
t=AlertTarget('gcn:round11-independent',47.,-12.,met_to_mjd(800000000.),'grb','orcus','GCN',
    orcus_id='gcn:round11-independent',meta=dict(kind='gcn',t0_met=800000000.,t0_source='verifier',
    t0_precision_s=.004,trigger_streams=['Swift'],t0_status='resolved'))
snap=state.snapshot(t,asdict(t),802000000.);state.reconcile(snap)
item=next(x for x in state.items() if x['t_k']==200000)
evt=dict(event,orcus_id=t.orcus_id,name='Independent warning verification')
report=dict(settings=settings,signs=[],boundaries=[],identity={})
stamp=r5_identity.code_stamp(W)
source_old={p:hashlib.file_digest(open(OUT/'round10_snapshot'/p,'rb'),'sha256').hexdigest()
    for p in stamp['source_files'] if p not in r5_identity.SCIENCE_EXCLUSIONS}
olddep=digest(dict(source=source_old,environment=stamp['environment_sha256']))
report['identity'].update(new_dep_set_sha=stamp['dep_set_sha'],old_dep_set_sha=olddep,
    changes_in_execution_set=all(p in r5_identity.EXECUTION_SET for p in ('engine/r5_moon.py','engine/r5_data.py','engine/r5_neighbours.py')),
    changed_code_changes_dependency_digest=olddep!=stamp['dep_set_sha'])

# Actual window digest: same numerical rows and differing primary epoch beneath
# authoritative extension, followed by a real effective-time change.
ph=R/'photons.fits'
ev=fits.BinTableHDU.from_columns([fits.Column(name=k,format='D',array=v) for k,v in
    dict(RUN_ID=[9],EVENT_ID=[76],TIME=[800000005.],ENERGY=[1300.],RA=[47.],DEC=[-12.]).items()],name='EVENTS')
gti=fits.BinTableHDU.from_columns([fits.Column(name='START',format='D',array=[800000000.]),fits.Column(name='STOP',format='D',array=[800001000.])],name='GTI')
fits.HDUList([fits.PrimaryHDU(),ev,gti]).writeto(ph)
sc=OUT/'ft2_cases_v2/extension_split_primary_scalar/part_0.fits'
with fits.open(sc,memmap=False) as h:
    hd=fits.HDUList([x.copy() for x in h]);hd[0].header['MJDREF']=50001.125;hd.writeto(R/'same_effective.fits')
    hd['SC_DATA'].header['TIMEZERO']=18.;hd.writeto(R/'new_timezero.fits')
window=dict(met_start=800000000.,met_stop=800001000.,recipe=r5_policy.recipe(864000))
anchor=dict(t0_met=800000000.,ra=47.,dec=-12.,delta_s=0.)
def wd(scfile,dep,win=window):
    return r5_data.window_digest(dict(ph_files=[str(ph)],sc_files=[str(scfile)]),win,anchor,dep)
d=wd(sc,stamp['dep_set_sha'])
report['identity'].update(science_digest=d,
    equivalent_effective_headers_same_digest=d==wd(R/'same_effective.fits',stamp['dep_set_sha']),
    changed_timezero_changes_digest=d!=wd(R/'new_timezero.fits',stamp['dep_set_sha']),
    warning_code_changes_digest=d!=wd(sc,olddep))
win2=copy.deepcopy(window);win2['recipe']['settings']['neighbour_check']['sigma']=4.
report['identity']['warning_settings_change_digest']=d!=wd(sc,stamp['dep_set_sha'],win2)

for sign,factor,n in [('above',1.,137),('below',20.,0)]:
    root=R/sign;root.mkdir();cube=root/'model.fits';photons=root/'events.npz'
    model=np.stack([spatial*100,spatial,spatial*2,spatial*.5])*factor
    fits.HDUList([fits.PrimaryHDU(model,header=wcs.to_header()),fits.ImageHDU(np.zeros((2,2)),name='OTHER'),eb.copy(),inc.copy()]).writeto(cube)
    # Include low-energy and out-of-aperture events which must not be counted.
    np.savez(photons,energy=np.r_[np.full(n,1800.),[999.,1300.]],
             ra=np.r_[np.linspace(47.20,47.30,n),[47.25,55.]],dec=np.full(n+2,-12.))
    a=old.evaluate(cube,photons,event,settings,catalog=cat)
    b=r5_neighbours.evaluate(cube,photons,event,settings,catalog=cat)
    source=next(x for x in b['neighbour_check']['sources'] if x['name']=='core')
    expected=(f"Counts around catalog source {source['display_name']} ({source['distance_deg']:.2f}° from the target) are {abs(source['sigma']):.2f} σ {sign} "
              "the frozen-model prediction in this window; variability of that source is a likely cause, and the frozen background model does not follow it.")
    checks=dict(nonwording_equal=strip(a)==strip(b),exact_warning=source['warning']==expected,
                observed_correct=source['observed']==n,sign_correct=(source['sigma']>0)==(sign=='above'))
    numbers=dict(b,outcome='ok',livetime=41.,fit_qc={'status':'PASS'})
    record=r5_products.publish(state.data,evt,item['plan'],'cum','SUMMARY',numbers,
        evidence={},inputs=[],science_digest=d,stamp=stamp,finality='PROVISIONAL')
    record_bytes=Path(record['record_path']).read_bytes()
    stale=copy.deepcopy(numbers);stale['neighbour_warnings']=['forged'];stale['neighbour_check']['sources'][0]['warning']='forged'
    fresh=r5_neighbours.recompute(stale,item['plan']['windows']['cum'],evt)
    final=r5_products.promote(state.data,record,{},stamp,numbers=dict(numbers,**fresh))
    saved=json.loads(Path(final['record_path']).read_text())
    page=Path(r5_products.render(state.data,state,item['orcus_id'],plot=False))
    history=json.loads((page.parent/'history.json').read_text())['rows']
    checks.update(recomputed_exact=expected in fresh['neighbour_warnings'],
        record_exact=expected in saved['numbers']['neighbour_warnings'],
        record_source_exact=next(x for x in saved['numbers']['neighbour_check']['sources'] if x['name']=='core')['warning']==expected,
        page_exact=expected in unescape(page.read_text()),
        history_exact=any(expected in (x.get('neighbour_warnings') or []) for x in history if x['current']),
        final_digest_preserved=record['science_digest']==final['science_digest']==d,
        final_fit_reference_preserved=final['fit_reference']==record['record_path'],
        original_record_immutable=Path(record['record_path']).read_bytes()==record_bytes,
        finality=final['finality']=='FINAL')
    # Save each rendered sign, since the next revision changes the mutable page.
    (root/'event.html').write_bytes(page.read_bytes());(root/'history.json').write_bytes((page.parent/'history.json').read_bytes())
    (root/'old.json').write_text(json.dumps(a,indent=2));(root/'new.json').write_text(json.dumps(b,indent=2))
    report['signs'].append(dict(sign=sign,checks=checks,expected=expected,source=source,record=record['record_path'],final_record=final['record_path']))
    for z in (-3.,3.,-np.nextafter(3.,np.inf),np.nextafter(3.,np.inf)):
        funcs=(old.poisson_sigma,r5_neighbours.poisson_sigma)
        old.poisson_sigma=r5_neighbours.poisson_sigma=lambda observed,predicted,z=z:(z,.001)
        try:
            aa=old.evaluate(cube,photons,event,settings,catalog=cat)
            bb=r5_neighbours.evaluate(cube,photons,event,settings,catalog=cat)
            got=[x for x in bb['neighbour_check']['sources'] if x['status']=='ok']
            report['boundaries'].append(dict(sign=sign,sigma=z,nonwording_equal=strip(aa)==strip(bb),
                strict_threshold=all(bool(x['warning'])==(abs(z)>3.) for x in got)))
        finally:old.poisson_sigma,r5_neighbours.poisson_sigma=funcs

report['passed']=all(all(x['checks'].values()) for x in report['signs']) and all(
    x['nonwording_equal'] and x['strict_threshold'] for x in report['boundaries']) and all(
    v for k,v in report['identity'].items() if isinstance(v,bool))
(OUT/'warning_results.json').write_text(json.dumps(report,indent=2))
print(json.dumps(dict(passed=report['passed'],checks=[x['checks'] for x in report['signs']],identity=report['identity'])))
