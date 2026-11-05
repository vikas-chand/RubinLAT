import itertools,math,csv
from primitives import *
P=json.loads((R/'science_progress.json').read_text())
with fits.open(R/'science/archive/ft2.fits') as h:sc=h[1].data.copy();hdr=h[1].header.copy()
with fits.open(R/'science/archive/ph_0000.fits') as h:gti=h['GTI'].data.copy()
jd=2400000.5+hdr['MJDREFI']+hdr['MJDREFF']+(sc['START']+hdr['TIMEZERO'])/86400
sunvec=solar(jd);sun=sep(sunvec,vec(RA,DEC));sun_ft=separation(sc['RA_SUN'],sc['DEC_SUN'])
moonvec=jpl_moon(jd);moon=sep(moonvec-sc['SC_POSITION']/1000,vec(RA,DEC));center=sep(moonvec-sc['SC_POSITION']/1000,vec(186.609,8.394))
np.savez_compressed(B/'outputs/independent_geometry.npz',met=sc['START'],sun=sun,moon=moon,sun_vectors=sunvec)
archive=dict(rows=len(sc),moon_min=float(moon.min()),center_min=float(center.min()),disk_lower_bound=float(center.min()-2),minimum_met=float(sc['START'][moon.argmin()]),geocentric_at_min=float(sep(moonvec[moon.argmin()],vec(RA,DEC))),wrong_parallax_at_min=float(sep((moonvec+sc['SC_POSITION']/1000)[moon.argmin()],vec(RA,DEC))),sun_vs_ft2_max_deg=float(abs(sun-sun_ft).max()),sun_vector_vs_ft2_max_deg=float(sep(sunvec,vec(sc['RA_SUN'],sc['DEC_SUN'])).max()))
out=[];src=sources();source_rows=[]
for entry in P['windows']:
 c=entry['case'];label=c['label'];run=pathlib.Path(entry['run_dir']);p=entry['plan']['windows']['cum']['recipe']['settings']
 wt=weights(sc,gti,c['start'],c['stop'],p);u=wt>0
 independent_live=float(np.sum(wt*(separation(sc['RA_SCZ'],sc['DEC_SCZ'])<65)))
 row=dict(label=label,start=c['start'],stop=c['stop'],sun_min=float(sun[u].min()),sun_max=float(sun[u].max()),sun_mean=float(np.average(sun,weights=wt)),sun_ft2_max_difference=float(abs(sun[u]-sun_ft[u]).max()),sun_min_report_delta=float(sun[u].min()-entry['numbers']['sun_min_deg']),sun_mean_report_delta=float(np.average(sun,weights=wt)-entry['numbers']['sun_mean_deg']),moon_min=float(moon[u].min()),moon_report_delta=float(moon[u].min()-entry['numbers']['moon_min_deg']),livetime=independent_live,livetime_report_delta=independent_live-entry['numbers']['livetime'])
 with fits.open(run/'gtmktime.fits') as h:ev=h['EVENTS'].data.copy()
 angles=separation(ev['RA'],ev['DEC']);row['count3']=int((angles<=3).sum());row['count3_report_delta']=row['count3']-entry['counts_within_3_deg']
 if c['part']=='A':
  with fits.open(run/'roi_counts/frozen_model_counts.fits') as h:arr=h[0].data.astype(float).sum(axis=0);mh=h[0].header.copy()
  for radius in [5,15]:
   z=entry['roi']['apertures'][str(radius)];obs=int((angles<=radius).sum());pred=aperture_sum(arr,mh,radius)
   row.update({f'obs{radius}':obs,f'obs{radius}_delta':obs-z['observed'],f'pred{radius}':pred,f'pred{radius}_fraction_delta':pred/z['predicted']-1})
  # Same STG footprint: native physical limits +/-5 deg correspond to 110:210.
  square=float(arr[110:210,110:210].sum());row['aux_square']=square;row['native_square']=entry['diffuse']['recipe_square_predicted'];row['square_fraction_delta']=square/row['native_square']-1
  for s in src:
   ds=separation(ev['RA'],ev['DEC'],s['ra'],s['dec']);rec=dict(label=label,**s)
   for rad in [1,3]:
    rec[f'counts{rad}_100']=int((ds<=rad).sum());rec[f'counts{rad}_1000']=int(((ds<=rad)&(ev['ENERGY']>=1000)).sum());rec[f'pred{rad}_100']=aperture_sum(arr,mh,rad,s['ra'],s['dec'],n=11)
   source_rows.append(rec)
 out.append(row);print(label,row,flush=True);dump('v1_windows.json',out)
dump('v1_archive.json',archive);dump('source_apertures.json',source_rows);dump('catalog_sources.json',src)
stats={};pairs=[]
for group in ['near','far']:
 es=[e for e in P['windows'] if e['case'].get('group')==group];stats[group]={}
 for k,key in [('TS','TS_g2'),('flux','photon_flux'),('UL95','ul95_profile'),('livetime','livetime'),('counts3','count3')]:
  vals=[next(r for r in out if r['label']==e['case']['label'])[key] if k in ['livetime','counts3'] else e['numbers'][key] for e in es];m=math.fsum(vals)/len(vals);stats[group][k]=dict(n=len(vals),mean=m,sd=math.sqrt(math.fsum((x-m)**2 for x in vals)/(len(vals)-1)),max=max(vals))
for i in range(1,7):
 n=next(e for e in P['windows'] if e['case'].get('group')=='near' and e['case']['pair']==i);f=next(e for e in P['windows'] if e['case'].get('group')=='far' and e['case']['pair']==i)
 nlive=next(r['livetime'] for r in out if r['label']==n['case']['label']);flive=next(r['livetime'] for r in out if r['label']==f['case']['label'])
 pairs.append(dict(pair=i,TS_difference=n['numbers']['TS_g2']-f['numbers']['TS_g2'],relative_livetime_mismatch=flive/nlive-1))
d=[r['TS_difference'] for r in pairs];null=[sum((1 if (bits>>i)&1 else -1)*x for i,x in enumerate(d))/6 for bits in range(64)];mean=sum(d)/6
dump('v1_part_b.json',dict(stats=stats,pairs=pairs,sign_assignments=null,mean_difference=mean,p=sum(abs(x)>=abs(mean)-1e-12 for x in null)/64,ul_fraction=stats['near']['UL95']['mean']/stats['far']['UL95']['mean']-1))
print('ARCHIVE',archive,flush=True)
