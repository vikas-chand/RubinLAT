# Independently read source evidence (verbatim numbered excerpts)


## engine/prep.py
```text
52:     return f"""  <source name="{name}" type="PointSource">
53:     <spectrum type="PowerLaw">
54:       <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
55:       <parameter free="{fi}" max="-1.0" min="-5.0" name="Index" scale="1.0" value="{gamma}"/>
70:     return f"""  <source name="GalDiffuse" type="DiffuseSource">
71:     <spectrum type="PowerLaw">
72:       <parameter free="{free}" max="10" min="0.1" name="Prefactor" scale="1.0" value="{val}"/>
73:       <parameter free="0" name="Index" scale="1.0" value="0.0"/>
232:     # native DR4 spectral shapes (LogParabola / PLSuperExpCutoff4) — the
233:     # PowerLaw-only simplifier is a GRB-window approximation, not valid over
234:     # a long SN integration (codex run-1 major)
```

## engine/product_likelihood.py
```text
44:         p['at_bound'] = lo or hi
45:         if p['at_bound'] and not (p['source']==name and p['param']=='Prefactor' and lo and not hi):
46:             stuck.append(p['source']+':'+p['param'])
128:     spec = like.model[name].funcs['Spectrum']
129:     idx, norm = spec.getParam('Index'), spec.getParam('Prefactor')
130:     idx.setValue(-2.); idx.setFree(False)
139:     if not math.isfinite(raw) or not math.isfinite(peak):raise RuntimeError('Non-finite Gamma=2 likelihood/TS')
140:     flux = float(like.flux(name,emin=emin,emax=emax))
141:     eflux = float(like.energyFlux(name,emin=emin,emax=emax))*MEV_ERG
142:     def err(energy=False):
143:         try:
144:             x = float(like.fluxError(name,emin=emin,emax=emax,energyFlux=energy))
145:             return x*(MEV_ERG if energy else 1.) if math.isfinite(x) else None
146:         except (RuntimeError,ValueError): return None
147:     result = dict(TS_raw=raw, TS_g2=max(0.,raw), ts_dof=1, TS_free=None,
148:                   photon_flux=flux, photon_flux_err=err(), energy_flux=eflux,
149:                   energy_flux_err=err(True), npred=float(like.NpredValue(name)),
150:                   gamma=2., gamma_err=0., gamma_fixed=True, fit_status=rc, fit_qc=q,
152:                   normalization_fit_starts=fit_starts,
153:                   emin_mev=emin, emax_mev=emax, ul95_profile=None, ul95_bayesian=None,
154:                   ul_reference_gamma=2., ul_cl=.95)
167:             state.restore()
168:             norm=like.model[name].funcs['Spectrum'].getParam('Prefactor')
169:             norm.setBounds(0.,max(float(hi),float(f/factor)*1.01))
194:         ul,status=profile_crossing(grid,vals,peak,fit_status=codes)
195:         result.update(ul95_profile=ul,profile_status=status,profile_flux=grid.tolist(),
196:                       profile_loglike=vals,profile_fit_status=codes,TS_raw_after_scan=raw_after,
208:                    and math.isclose(diag.get('ul_flux',-1),ulb,rel_tol=1e-6))
209:             result.update(ul95_bayesian=float(ulb) if valid else None,
210:                           bayesian_status='ok' if valid else 'INVALID_DIAGNOSTICS',
216:         conv=MEV_ERG*math.log(emax/emin)/(1/emin-1/emax)
217:         result.update(energy_ul95_profile=None if ul is None else ul*conv,
218:                       energy_ul95_bayesian=None if result['ul95_bayesian'] is None else result['ul95_bayesian']*conv)
219:     if free_index and result['TS_g2']>=9:
220:         best=None;attempts=[]
242:         state.restore()
243:     result['display']='QC_FAIL' if q['status']!='PASS' else ('flux' if result['TS_g2']>=4 else 'UL95')
244:     return result
```

## engine/product_science.py
```text
13: import astropy.units as u
14: from engine.pipeline_common import ConfigError,write_json
15: from engine.product_store import file_record,clean
123:             if p.get('name')=='Index':p.set('min','-3.5');p.set('max','-1.0')
124:             if p.get('name')=='Prefactor':p.set('min','0')
125:         test.append(src);trial=out/'model_pixel.xml';ET.ElementTree(test).write(trial,encoding='unicode')
131:                 s=like.model[testname].funcs['Spectrum'];s.getParam('Index').setValue(index)
132:                 s.getParam('Prefactor').setValue(norm);like.syncSrcParams(testname)
133:                 try:
171:                 param.set('value',str(max(-3.5,min(-1.,float(param.get('value'))))))
172:             if param.get('name')=='Prefactor':param.set('min','0');param.set('free','1')
173:         for param in target.findall('spatialModel/parameter'):
186:                       gtfindsrc_status='built',radius_method='gtfindsrc R68; circular Gaussian conversion to R90')
187:     dpath=out/'dropout_refits.json';write_json(dpath,diagnostics)
188:     artifacts=[path,clean,masks,null,dpath]
258:     shutil.copyfile(source/'model.xml',out/'model.xml')
259:     write_json(out/'prep_meta.json',meta)
260:     run_gt('gtselect',infile=str(source/'gtmktime.fits'),outfile=str(out/'gtmktime.fits'),ra=event['ra'],dec=event['dec'],
324:                      neighbor_census=census);rows.append(r)
325:             p=dest/'fit.json';write_json(p,clean(r));files.append(file_record(p,f'bin {i} fit'))
326:             if (dest/'model_g2.xml').exists():files.append(file_record(dest/'model_g2.xml',f'bin {i} fitted model'))
341:             message=redact(str(exc))
342:             r=dict(status='failed',error=message,TS_raw=None,TS_g2=None,photon_flux=None,
343:                    photon_flux_err=None,energy_flux=None,energy_flux_err=None,ul95_profile=None,
344:                    ul95_bayesian=None,emin_mev=float(a),emax_mev=float(b),fit_status=-1,
345:                    fit_qc={'status':'FAIL','reason':message},fit_qc_status='FAIL',display='QC_FAIL',
352:         factor=1.602176634e-6/(1/a-1/b)
353:         r.update(bin=i,energy_mev=energy,e2dnde=None if r['photon_flux'] is None else r['photon_flux']*factor,
354:                  e2dnde_err=None if r['photon_flux_err'] is None else r['photon_flux_err']*factor,
355:                  e2dnde_ul95=None if r['ul95_profile'] is None else r['ul95_profile']*factor)
356:         rows.append(r)
357:         p=band/'fit.json';write_json(p,clean(r));files.append(file_record(p,f'bin {i} fit'))
358:         if (band/'model_g2.xml').exists():files.append(file_record(band/'model_g2.xml',f'band {i} fitted model'))
359:         write_json(out/'partial_spectrum.json',clean(dict(rows=rows,edges_mev=edges.tolist())))
360:         print(json.dumps(dict(stage='SPECTRUM',event=event['name'],band=i+1,total=len(edges)-1,status=r['status'])),flush=True)
```

## engine/product_render.py
```text
11: from urllib.parse import quote
12: from engine.pipeline_common import atomic_text,write_json,utcnow,file_lock
13: from engine.product_store import PRODUCTS,slug,digest,file_record,current_products,sha256
82:     elif product=='SUMMARY' and numbers.get('rows'):
83:         rows=numbers['rows'];ax.bar(range(len(rows)),[r['TS_g2'] for r in rows],color='#4477aa')
84:         ax.set_xticks(range(len(rows)),[r.get('window','window') for r in rows]);ax.set_ylabel(r'$\mathrm{TS}_{\Gamma=2}$')
85:         ax.axhline(9,color='.45',ls='--',label='Product flag: TS=9');ax.legend()
86:     elif product in ('LIGHTCURVE','SPECTRUM') and any(r.get('TS_g2') is not None for r in numbers.get('rows',[])):
87:         cadences=list(dict.fromkeys(r.get('cadence','') for r in numbers['rows']))
89:         for r in numbers['rows']:
90:             if r.get('TS_g2') is None:continue
91:             cadence=r.get('cadence','');label=None
102:                 xe=(r['met_stop']-r['met_start'])/2/86400
103:                 y,ye,ul=r['photon_flux'],r['photon_flux_err'],r['ul95_profile']
104:             else:
105:                 x=r['energy_mev']/1000;xe=[[x-r['emin_mev']/1000],[r['emax_mev']/1000-x]]
106:                 y,ye,ul=r['e2dnde'],r['e2dnde_err'],r['e2dnde_ul95']
107:             if r['TS_g2']<4:
108:                 if ul is not None:ax.errorbar(x,ul,xerr=xe,yerr=.25*ul,uplims=True,fmt=marker,color=color if failed or len(cadences)>1 else '#cc6677',label=label)
116:         if len(cadences)>1 or qc_labelled:ax.legend(loc='lower right' if product=='LIGHTCURVE' else 'best')
117:         missing=sum(r.get('TS_g2') is None for r in numbers['rows'])
118:         missing_ul=sum(r.get('TS_g2') is not None and r['TS_g2']<4 and r.get('ul95_profile') is None for r in numbers['rows'])
119:         notes=[]
147:     row=best_row(records)
148:     fields=dict(event=event['name'],TS_g2=row.get('TS_g2'),TS_free=row.get('TS_free'),
149:                 window=row.get('window'),photon_flux=row.get('photon_flux'),energy_flux=row.get('energy_flux'),
150:                 ul95_profile=row.get('ul95_profile'),ul95_bayesian=row.get('ul95_bayesian'),
151:                 finality=records.get('SUMMARY',{}).get('finality','PROVISIONAL'),verdict=verdict(records),report=report_name)
154:     comment=dict(text=verdict(records)+' '+report_name)
155:     write_json(Path(out)/'orcus_annotation.json',annotation);write_json(Path(out)/'orcus_comment.json',comment)
156:     return annotation,comment
186:                    f'Reference MET: {event["t0_met"]}', 'Validation: NOT_VALIDATED; local characterization products',
187:                    'TS_g2 is fixed Gamma=2, 1 dof. TS_free is characterization only.',
188:                    'Photon flux: ph cm^-2 s^-1. Energy flux: erg cm^-2 s^-1.',
190:             row=best_row(records)
191:             for k in ('TS_g2','TS_free','gamma','gamma_err','photon_flux','photon_flux_err','energy_flux','energy_flux_err','ul95_profile','ul95_bayesian','npred'):
192:                 if k in row:lines.append(f'{k}: {format_number(row[k])}')
210:                 pdf.savefig(fig);plt.close(fig)
211:         report['pdf_sha256']=sha256(out/(name+'.pdf'));write_json(out/(name+'.json'),report)
212:         payloads(event,records,name+'.pdf',out.parent)
275:         b=best_row(records);oid=event.get('orcus_id')
276:         flux=('UL95 '+format_number(b.get('ul95_profile'))) if b.get('TS_g2',0)<4 else format_number(b.get('photon_flux'))
277:         cells=[link(ep,index,event['name'])+'<br>'+escape(str(oid or '')),
279:                escape(event.get('class') or 'unclassified'),escape(str(event['t0_met']))+' MET',
280:                escape(format_number(b.get('TS_g2','not built')))+'<br>'+escape(str(b.get('window',''))),escape(flux)]
281:         cells += [links[p] for p in ('POSITION','LIGHTCURVE','SPECTRUM','IMAGE','FLASH','COINCIDENCES','DATA')]+[reportlinks]
284:     fp=digest(fps);rev=previous.get('revision',0)+(fp!=previous.get('sha256'))
285:     write_json(registry,dict(revision=rev,sha256=fp))
286:     columns=['Event / Orcus ID','Orcus','Class','Reference time','Max TS_g2 / window','Flux / UL [ph cm-2 s-1]',
287:              'Position','Light curve','Spectrum','Image','Flash','Coincidences','Data','Report']
```

## engine/product_store.py
```text
14: import xml.etree.ElementTree as ET
15: from engine.pipeline_common import atomic_text, write_json, utcnow, git, file_lock, append_jsonl
16: 
142:             src=Path(f['path'])
143:             if src.suffix in ('.png','.pdf','.csv','.json','.fits','.xml','.txt') and f.get('copy',True):
144:                 target=dest/src.name
157:                                                   supersedes=old['content_sha256'] if old else None))
158:         provpath=dest/(product+'.prov.json');write_json(provpath,prov)
159:         record=dict(schema_version='1.0',event=event,product=product,revision=revision,created_utc=now,
162:         validate_record(record)
163:         write_json(dest/(product+'.json'),record)
164:         write_json(current,record);write_json(base/(product+'.prov.json'),prov)
165:         append_jsonl(data/'logs/product_events.jsonl',dict(utc=now,event=event['name'],product=product,
197:                lock=str(data/'state/fermitools.lock'),product_hashes={r['product']:r['content_sha256'] for r in records},status='pending_deletion')
198:     write_json(manifest,value)
199:     path.unlink()
200:     value['status']='deleted'
201:     write_json(manifest,value)
202:     return value
```

## engine/product_validate.py
```text
10:     node=next(s for s in root if s.get('name')==source).find('spectrum')
11:     if node.get('type')!='PowerLaw':raise ValueError('Analytic checker supports PowerLaw targets only')
12:     p={n.get('name'):n for n in node.findall('parameter')}
13:     value=lambda n:float(p[n].get('value'))*float(p[n].get('scale','1'))
14:     norm,index,pivot=value('Prefactor'),value('Index'),value('Scale')
15:     def integral(power):
18:     photon=unit*integral(index+1);energy=unit*integral(index+2)*1.602176634e-6
19:     relative=(float(p['Prefactor'].get('error'))*float(p['Prefactor'].get('scale','1'))/norm
20:               if norm and p['Prefactor'].get('error') is not None else None)
21:     return dict(gamma=-index,photon_flux=photon,energy_flux=energy,
22:                 photon_flux_err=None if relative is None else photon*relative,
23:                 energy_flux_err=None if relative is None else energy*relative,
24:                 gamma_fixed=p['Index'].get('free')=='0')
35:         return x/math.tanh(x)
36:     expected['photon_flux']*=quadrature_factor(100)
37:     if expected['photon_flux_err'] is not None:expected['photon_flux_err']*=quadrature_factor(1000)
38:     for key in ('photon_flux','energy_flux','photon_flux_err','energy_flux_err'):
39:         a,b=row.get(key),expected[key]
41:             errors.append(key+' disagrees with analytic XML integration')
42:     if row['TS_g2']!=max(0.,row['TS_raw']):errors.append('TS_g2 is not clipped TS_raw')
43:     if row.get('TS_free') is not None and row['TS_free']!=max(0.,row['TS_free_raw']):
57:     errors=[]
58:     keys=('TS_g2','TS_free','gamma','gamma_err','photon_flux','photon_flux_err',
59:           'energy_flux','energy_flux_err','ul95_profile','ul95_bayesian','npred')
60:     for key in keys:
```

## engine/products.py
```text
14: from engine import pipeline_config as config
15: from engine.pipeline_common import ConfigError,file_lock,write_json,utcnow,redact
16: from engine.product_store import (PRODUCTS,slug,file_record,code_stamp,environment,publish,
22:  POSITION='Target removed from the null model; 51 by 51 gttsmap pixels at 0.1 degree. Free-index map is descriptive. Near-zero neighbor dropouts are tested with multiple starts at the same Gamma bounds.',
23:  LIGHTCURVE='New exposure and likelihood preparation in each time bin from cached GTI events. Gamma fixed at 2. Classified SLSN bins additionally free 4FGL normalizations with TS > 16. UL95 when TS_g2 < 4.',
24:  SPECTRUM='Two bins per decade; a Gamma=2 likelihood fit and both UL95 estimators per band. E-squared dN/dE is obtained analytically from the fitted integral power-law flux. Broadband Gamma is free only for TS_g2 >= 9.',
25:  FLASH='GRB channel only: observed photon triplets within 1 degree and 0.1-100 GeV. Prompt-scale cap defaults to 100 seconds (D42 open). No calibrated significance is assigned.',
93: def csv_rows(out,rows):
94:     path=Path(out)/'measurements.csv'
95:     keys=list(dict.fromkeys(k for r in rows for k,v in r.items() if not isinstance(v,(dict,list))))
116:     base=data/'products'/slug(event['name']);base.mkdir(parents=True,exist_ok=True)
117:     write_json(base/'event.json',dict(event=event,run_dir=str(source)))
118:     stamp=code_stamp(config.REPO);env=environment(source,config.REPO)
194:             files += figure(p,numbers,event,files,out)
195:             value_path=out/'values.json';write_json(value_path,numbers);files.append(file_record(value_path,'data JSON'))
196:             r=publish(data,event,p,numbers=numbers,method=METHODS[p],parameters=params,inputs=inputs+extra_inputs,
199:             cost=dict(event=event['name'],product=p,wall_seconds=time.monotonic()-start,status=status,work_dir=str(out))
200:             costs.append(cost);write_json(base/'last_costs.json',costs)
201:             print(json.dumps(cost),flush=True)
202:         if automatic:
203:             r=max(records.get('SUMMARY',{}).get('numbers',{}).get('rows',[]),key=lambda x:x.get('TS_g2',0),default={})
204:             trip=records.get('FLASH',{}).get('numbers',{}).get('hit',False)
207:             coinc=bool(records.get('COINCIDENCES',{}).get('numbers',{}).get('matches'))
208:             if r.get('TS_g2',0)>=9 or trip or coinc:
209:                 extra=[p for p in ('POSITION','LIGHTCURVE','SPECTRUM') if p not in requested]
219:                 retention(data,cached.parent,list(records.values()),enabled=True)
220:     write_json(base/'last_costs.json',costs)
221:     return dict(event=event['name'],report=str(base/'REPORT'/report['pdf_filename']),site=site,costs=costs,retention=retention_result)
330:                 if peak is None:
331:                     row.update(ul95_profile=None,energy_ul95_profile=None,profile_status='FIT_FAILED: peak unavailable')
332:                     if product=='SPECTRUM':row['e2dnde_ul95']=None
333:                     continue
334:                 ul,status=profile_crossing(row['profile_flux'],vals,peak,fit_status=codes)
335:                 row.update(ul95_profile=ul,profile_status=status,
336:                            profile_grid_status='FAILED_POINTS' if any(c!=0 for c in codes) else 'COMPLETE',
338:                 a,b=row['emin_mev'],row['emax_mev']
339:                 row['energy_ul95_profile']=None if ul is None else ul*MEV_ERG*math.log(b/a)/(1/a-1/b)
340:                 if product=='SPECTRUM':row['e2dnde_ul95']=None if ul is None else ul*MEV_ERG/(1/a-1/b)
341:         if any(row.get('profile_failed_indices') for row in n.get('rows',[])):
348:         files=[f for f in r['files'] if not f['role'].startswith('figure ')
349:                and Path(f['path']).name not in ('values.json','measurements.csv')
350:                and not re_bin_fit(f['role'])]
354:             if product in ('LIGHTCURVE','SPECTRUM'):
355:                 p=out/f'fit_{i:03d}.json';write_json(p,row);files.append(file_record(p,f'bin {i} fit'))
356:         if product=='SPECTRUM' and records.get('SUMMARY',{}).get('numbers',{}).get('rows'):
362:         if n.get('rows'):files.append(csv_rows(out,n['rows']))
363:         p=out/'values.json';write_json(p,n);files.append(file_record(p,'data JSON'))
364:         files+=figure(product,n,r['event'],files,out)
```

## engine/r5_recipes.py
```text
7: from astropy.wcs import WCS
8: from engine.pipeline_common import ConfigError, write_json
9: from engine.product_store import clean, file_record
54:         meta=dict(n_events=n,recipe=window['recipe'],mktime_filter=time_filter,**live)
55:         write_json(wd/'prep_meta.json',meta)
56:         return meta
85:                 event_floor=None,plan_fingerprint=plan['fingerprint'],mktime_filter=time_filter)
86:     write_json(wd/'prep_meta.json',meta)
87:     return meta
118:     if meta.exists() and json.loads(meta.read_text()).get('status')=='excluded_sun':
119:         return dict(outcome='excluded_sun',livetime=0.,TS_g2=None,TS_free=None,
120:                     photon_flux=None,ul95_profile=None,coverage_status='excluded_sun')
121:     n = n_events(Path(wd)/'gtmktime.fits')
124:     if n==0:
125:         r = dict(outcome='ok_zero_counts',TS_g2=0.,photon_flux=None,ul95_profile=2.9957/eint,
126:                  profile_status='ok',fit_qc={'status':'PASS','method':'analytic zero counts'},display='UL95')
135:                 r['free_index_refit_ts']=threshold
136:                 r['free_index_refit_requested']=(r.get('TS_g2') or 0)>=threshold
137:                 if r['free_index_refit_requested']:
157:             from engine.pipeline_common import redact
158:             r = dict(outcome='fit_failed',TS_g2=None,photon_flux=None,ul95_profile=None,
159:                      fit_qc={'status':'FAIL','reason':redact(str(exc))},display='QC_FAIL')
```

## engine/r5_render.py
```text
6: import os
7: from engine.pipeline_common import write_json,atomic_text,utcnow
8: from engine.r5_products import current,event_root,matches_plan,reconcile_pointers,path_tree,resolve_path
9: 
40:             rows.append(dict(current=True,t_k=item['t_k'],role=role,finality=item['finality'] if carried else r['finality'] if active else item['finality'],
41:                     outcome='carried' if carried else numbers.get('outcome',item['outcome'] or 'waiting_data'),carried_from=carried,TS_g2=numbers.get('TS_g2'),
42:                     flux=numbers.get('photon_flux'),UL95=numbers.get('ul95_profile'),livetime=numbers.get('livetime'),
43:                     qc=numbers.get('fit_qc',{}).get('status'),qc_reason=qc_reason(numbers.get('fit_qc',{})),
64:                 finality='SUPERSEDED',
65:                 outcome=old['outcome'],TS_g2=n.get('TS_g2'),flux=n.get('photon_flux'),UL95=n.get('ul95_profile'),
66:                 livetime=n.get('livetime'),qc=n.get('fit_qc',{}).get('status'),qc_reason=qc_reason(n.get('fit_qc',{})),display=n.get('display'),recipe=old['interval']['recipe']['name'],
79: def render(data,state,oid,*,plot=True):
80:     reconcile_pointers(data,state,oid)
81:     rows,k = history(data,state,oid)
83:     anchor = state.anchor(oid)
84:     write_json(base/'history.json',path_tree(data,dict(rows=rows,trials_note=f'not trial-calibrated; K = {k}',anchor=anchor),relative=True))
85:     with (base/'lightcurve.csv').open('w',newline='') as f:
86:         keys = [x for x in rows[0] if x!='record_path'] if rows else ['t_k']
94:             if r.get('qc')!='PASS' or r['outcome']=='fit_failed': continue
95:             y = r['flux'] if (r['TS_g2'] or 0)>=4 else r['UL95']
96:             if y and y>0: ax.plot(r['t_k'],y,'o' if (r['TS_g2'] or 0)>=4 else 'v',color='#0072b2')
97:         ax.set(xscale='log',yscale='log',xlabel='Checkpoint since T0 (s)',ylabel=r'$F\ [\mathrm{ph\ cm^{-2}\ s^{-1}}]$')
101:     def cell(value): return escape('—' if value is None else str(value))
102:     headers = ('t_k','role','finality','outcome','qc','qc_reason','free_qc','free_qc_reason','TS_g2','TS_free','gamma','gamma_err','flux','UL95','livetime','sun_min_deg','sun_mean_deg','sun_warning','sun_cut_note','moon_min_deg','moon_mean_deg','moon_warning','neighbour_warnings','recipe','validation','revision','generated_utc')
103:     lines = ['<!doctype html><meta charset="utf-8"><title>R5 '+escape(oid)+'</title>',
105:              '<h1>R5 '+escape(oid)+'</h1>',f'<p>not trial-calibrated; K = {k}</p>',
106:              '<p><a href="history.json">History JSON and merge map</a> · <a href="lightcurve.csv">Light curve CSV</a></p>']
107:     if (base/'lightcurve.png').exists(): lines.append('<img src="lightcurve.png" alt="R5 per-bin measurements">')
119:         if r.get('qc')=='FAIL':
120:             for key in ('TS_g2','TS_free','gamma','gamma_err','flux','UL95'): shown[key]='QC_FAIL (diagnostic)'
121:         elif r.get('display')=='UL above grid': shown['UL95']='UL above grid'
```

## engine/r5_state.py
```text
100:     def add(self, *args, **kwargs):
101:         raise TypeError('R5 uses reconcile; legacy add is forbidden')
102: 
169: 
170:     def reconcile(self, snapshot, policies=None, now=None):
171:         from engine.rubinlat_run import LATENCY_S
193:                 new.update(merge_for_bracket(new['ladder'],new['delta_s'],new['kind']=='source' and new['delta_s'] is not None))
194:             class_changed = old and old['class_row'] != new['class_row']
195:             policy_changed = old and (old['t_stop_s'] != new['t_stop_s'] or old['checkpoints'] != new['checkpoints'])
196:             changed = old is None or moved or timing or class_changed or policy_changed
197:             if not changed:
247:         self.end_if_complete(oid)
248:         from engine.r5_products import reconcile_pointers
249:         reconcile_pointers(self.data,self,oid)
250:         from engine.r5_products import event_root,safe_render
```

## engine/orcus.py
```text
15: from engine import pipeline_config as config
16: from engine.pipeline_common import InfraError, ConfigError, register_secret, write_json
17: 
118:                     if cache and self.cache_ttl>0:
119:                         write_json(path, data)
120:                     return data
174:             '; '.join(str(c.get('classification', '')) for c in classifications),
175:             origin='orcus', orcus_id=str(orcus_id), redshift=finite(source.get('redshift')),
176:             classifications=classifications, group_ids=groups,
178:             meta={**summary, 'tns_name': source.get('tns_name'),
179:                   'redshift_origin': source.get('redshift_origin'), 'kind': 'source'})
180: 
```

## engine/connector.py
```text
66:     t_last_nondet_mjd: float | None = None
67:     redshift: float | None = None
68:     classifications: list = field(default_factory=list)
```

## engine/rubinlat_search.py
```text
78:     flux_err: float | None
79:     upper_limit: float | None   # 95% CL ph/cm2/s, if not detected
80:     npred: float
116: 
117: def _upper_limit_95(like, name: str) -> tuple[float | None, str, dict]:
118:     """95% CL integral UL, 0.1-100 GeV, Bayesian (Helene) calc_int — the
142:         if float(diag["ul_flux"]) <= 0:
143:             return None, f"failed: ul_flux={diag['ul_flux']} <= 0", diag
144:         if not math.isclose(float(diag["ul_flux"]), ul, rel_tol=1e-6):
162: 
163: NORM_PARAMS = ("Prefactor", "norm", "Normalization")
164: 
268:     detected = ts >= DETECTION_TS
269:     idx = idx_err = flux = flux_err = ul = None
270:     ul_method = ul_status = None
277:     if detected:
278:         flux = float(like.flux(name, energyFlux=False))
279:         try:
280:             flux_err = float(like.fluxError(name, energyFlux=False))
281:         except Exception:
298:                                     f"failed: index freeze: {e}", quality, None)
299:         ul, ul_status, ul_diag = _upper_limit_95(like, name)
300:         ul_method = "bayesian_calc_int_95"
335:     ts = float(like.Ts(name, reoptimize=True))
336:     idx = idx_err = flux = flux_err = ul = None
337:     ul_method = ul_status = None
354:     if detected:
355:         flux = float(like.flux(name, energyFlux=False))
356:         try:
357:             flux_err = float(like.fluxError(name, energyFlux=False))
358:         except Exception:
360:     else:
361:         ul, ul_status, ul_diag = _upper_limit_95(like, name)
362:         ul_method = "bayesian_calc_int_95"
595:     if lk.detected:
596:         verdict = (f"LAT DETECTION: TS={lk.ts:.0f} (>=%.0f), flux={lk.flux:.2e} ph/cm2/s. "
597:                    % DETECTION_TS) + "Report to team; candidate GeV counterpart."
598:     else:
599:         uls = f"{lk.upper_limit:.2e}" if lk.upper_limit else "n/a"
600:         verdict = (f"No LAT detection (TS={lk.ts:.1f} < {DETECTION_TS:.0f}); "
626:     else:
627:         md.append(f"- 95% UL = {lk['upper_limit']}")
628:     if rep.triplet:
```

## engine/results.py
```text
13: def append_result(data, target, plan, result, sha, run_dir):
14:     path = Path(data) / 'results' / 'results.csv'
15:     lk, trip = result.get('likelihood') or {}, result.get('triplet') or {}
21:                    'GRB: free index on detection; fixed-index refit for UL; no trials correction'),
22:                flux=lk.get('flux'), UL95=lk.get('upper_limit'), fit_status=lk.get('fit_status'),
23:                ul_status=lk.get('ul_status'), best_multiplet=trip.get('best_multiplet'),
```

## Additional reporting trace: engine/r5_products.py
```text
48:             finality,files=(),fit_reference=None,run_dir=None):
49:     oid = event['orcus_id']; tk = plan['t_k']
50:     base = event_root(data,oid)/f'{tk}_{role}'/product
51:     with file_lock(Path(data)/'state/r5_products.lock'):
52:         prior = current(data,oid,tk,role,product)
53:         fp = digest(clean(dict(plan=plan,product=product,numbers=numbers,science_digest=science_digest,
54:                                finality=finality,files=[f['sha256'] for f in files])))
55:         if prior and prior['fingerprint']==fp: return prior
56:         revision = max([int(p.name[1:]) for p in base.glob('r*') if p.name[1:].isdigit()]+[0])+1
57:         dest = base/f'r{revision}'; dest.mkdir(parents=True,exist_ok=False)
58:         linked = []
59:         for f in files:
60:             target = dest/Path(f['path']).name
61:             if target.exists(): target = dest/(str(len(linked))+'_'+target.name)
62:             shutil.copyfile(f['path'],target); linked.append(file_record(target,f.get('role')))
63:         r = clean(dict(schema_version='r5.1',event=event,logical_id=f'{oid}:{product}:r5:{tk}:{role}',
64:                        product=product,t_k=tk,role=role,revision=revision,generated_utc=utcnow(),
65:                        interval=plan['windows'][role],plan=plan,inputs=inputs,evidence=evidence,
66:                        science_digest=science_digest,code=stamp,finality=finality,
67:                        outcome=numbers.get('outcome','ok'),coverage_status=numbers.get('coverage_status','ok'),
68:                        qc=numbers.get('fit_qc',{}),numbers=numbers,files=linked,fingerprint=fp,
69:                        fit_reference=fit_reference,run_dir=(None if numbers.get('outcome') in ('no_exposure','excluded_sun') else
70:                            str(run_dir) if run_dir else (prior or {}).get('run_dir')),
71:                        supersedes=(prior or {}).get('record_path'),record_path=str(dest/'record.json')))
72:         save(data,dest/'record.json',r); save(data,base/'current.json',r)
73:         if role=='cum':
74:             pointer = event_root(data,oid)/'current'/f'{product}.json'
75:             old = path_tree(data,json.loads(pointer.read_text())) if pointer.exists() else None
76:             if old is None or tk>=old['t_k']:
77:                 save(data,pointer,dict(t_k=tk,record_path=r['record_path'],revision=revision,anchor_revision=plan['anchor_revision']))
```

## Additional reporting trace: engine/products.py
```text
93: def csv_rows(out,rows):
94:     path=Path(out)/'measurements.csv'
95:     keys=list(dict.fromkeys(k for r in rows for k,v in r.items() if not isinstance(v,(dict,list))))
96:     with path.open('w',newline='') as stream:
97:         writer=csv.DictWriter(stream,fieldnames=keys);writer.writeheader()
98:         writer.writerows({k:r.get(k) for k in keys} for r in rows)
99:     return file_record(path)
131:                 if p=='SUMMARY':
132:                     wd=science.workspace(source,out/'run')
133:                     r=product_likelihood_g2(wd,event['source_name'],emin=emin,emax=emax,out=out)
134:                     r['window']=event.get('window','cached')
135:                     r.update(met_start=c['met_start'],met_stop=c['met_stop'])
136:                     previous=records.get('SUMMARY',{}).get('numbers',{}).get('rows',[])
137:                     rows=[x for x in previous if x.get('window')!=r['window']] + [r]
138:                     numbers=dict(rows=sorted(rows,key=lambda x:x['window']))
139:                     files += [file_record(f) for f in sorted(out.glob('model_*.xml'))]
185:                     numbers=dict(files=files)
186:                 numbers=clean(numbers)
187:                 rows=numbers.get('rows')
188:                 if rows:files.append(csv_rows(out,rows))
189:             except (ConfigError,FileNotFoundError):raise
190:             except Exception as exc:
191:                 status='failed';numbers=dict(error=redact(type(exc).__name__+': '+str(exc)))
192:                 import traceback
193:                 (out/'error.txt').write_text(redact(traceback.format_exc()))
194:             files += figure(p,numbers,event,files,out)
195:             value_path=out/'values.json';write_json(value_path,numbers);files.append(file_record(value_path,'data JSON'))
196:             r=publish(data,event,p,numbers=numbers,method=METHODS[p],parameters=params,inputs=inputs+extra_inputs,
197:                       files=files,stamp=stamp,env=env,status=status,finality=finality,limitations=limitations,started=started)
```

## Additional reporting trace: engine/product_science.py
```text
275:         run_gt('gtexpmap',evfile=str(out/'diffrsp.fits'),scfile=str(out/'ft2.fits'),expcube=str(out/'ltcube.fits'),
276:                outfile=str(out/'expmap.fits'),irfs='P8R3_SOURCE_V3',srcrad=meta['roi']+10,nlong=120,nlat=120,nenergies=20)
277:     return out
278: 
279: 
280: def lightcurve(source,event,out,choice,emin,emax,prepared=None):
281:     c=coverage(source);edges,info=time_edges(c['met_start'],c['met_stop'],event['t0_met'],choice,event['channel'],event.get('class',''))
282:     rows=[];files=[]
283:     if event['channel']=='grb' and info['default']:
284:         source=Path(source)
285:         prob=Path(out)/'srcprob.fits'
286:         run_gt('gtsrcprob',evfile=str(source/'diffrsp.fits'),scfile=str(source/'ft2.fits'),
287:                srcmdl=str(source/'model.xml'),outfile=str(prob),irfs='P8R3_SOURCE_V3')
288:         with fits.open(prob) as h:
289:             d=h['EVENTS'].data;t=np.asarray(d['TIME'][d[event['source_name']]>.9])
290:         t=t[(t>=edges[0])&(t<edges[-1])]
291:         if len(t)<3:
292:             return dict(status='pending',rows=[],edges_met=[],binning=info,n_prob_gt09=int(len(t)),
315:                 if not (math.isclose(actual['met_start'],a,rel_tol=0,abs_tol=1e-3)
316:                         and math.isclose(actual['met_stop'],b,rel_tol=0,abs_tol=1e-3)):
317:                     raise ConfigError('Cached LC preparation does not match requested time edges')
318:                 dest.mkdir(parents=True,exist_ok=False)
319:             like=open_likelihood(wd,emin=emin,emax=emax)
320:             census=slsn_neighbor_policy(like,event['source_name'],emin,emax) if slsn else None
321:             r=fit_g2(like,event['source_name'],emin=emin,emax=emax,out=dest,free_index=False)
322:             r.update(met_start=float(a),met_stop=float(b),bin=i,cadence=label,
323:                      nuisance_policy='P15 SLSN TS>16 normalization census' if slsn else 'parent model freedoms',
324:                      neighbor_census=census);rows.append(r)
325:             p=dest/'fit.json';write_json(p,clean(r));files.append(file_record(p,f'bin {i} fit'))
326:             if (dest/'model_g2.xml').exists():files.append(file_record(dest/'model_g2.xml',f'bin {i} fitted model'))
327:     return dict(rows=rows,edges_met=edges.tolist(),series_edges_met={label:b.tolist() for label,b in series},binning=info),files
328: 
```
