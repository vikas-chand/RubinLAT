# Local source evidence (read-only)

## engine/prep.py:50

```text
50: def _target_block(name, ra, dec, gamma=-2.0, free_index=False):
51:     fi = "1" if free_index else "0"
52:     return f"""  <source name="{name}" type="PointSource">
53:     <spectrum type="PowerLaw">
54:       <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
55:       <parameter free="{fi}" max="-1.0" min="-5.0" name="Index" scale="1.0" value="{gamma}"/>
56:       <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
57:     </spectrum>
```

## engine/prep.py:65

```text
65: def _gal_block(norm: float | None = None):
66:     """norm=None -> free normalization; a value -> frozen at that value
67:     (the A&A 709 A229 W2 recipe freezes Gal at its 20-month value 0.89)."""
68:     free = "1" if norm is None else "0"
69:     val = 1.0 if norm is None else norm
70:     return f"""  <source name="GalDiffuse" type="DiffuseSource">
71:     <spectrum type="PowerLaw">
72:       <parameter free="{free}" max="10" min="0.1" name="Prefactor" scale="1.0" value="{val}"/>
73:       <parameter free="0" name="Index" scale="1.0" value="0.0"/>
74:       <parameter free="0" name="Scale" scale="1.0" value="100"/>
75:     </spectrum>
```

## engine/r5_recipes.py:57

```text
57:     tool('gtltcube',evfile=wd/'gtmktime.fits',scfile=wd/'ft2.fits',outfile=wd/'ltcube.fits',
58:          dcostheta=.025,binsz=1.,zmax=p['zmax_deg'])
59:     blocks = [prep._target_block(name,plan['ra'],plan['dec'],free_index=p.get('target_index_free',False)),
60:               prep._gal_block(p['gal_norm']),prep._iso_block(p.get('iso_norm'))]
61:     if short:
62:         prep._write_xml(wd/'model.xml',blocks,name+' R5 SHORT')
63:         prep._write_xml(wd/'model_nogrb.xml',blocks[1:],name+' null model')
64:         shutil.copyfile(wd/'gtmktime.fits',wd/'diffrsp.fits')
65:         tool('gtdiffrsp',evfile=wd/'diffrsp.fits',scfile=wd/'ft2.fits',srcmdl=wd/'model.xml',irfs=p['irf'])
66:         tool('gtexpmap',evfile=wd/'diffrsp.fits',scfile=wd/'ft2.fits',expcube=wd/'ltcube.fits',outfile=wd/'expmap.fits',
67:              irfs=p['irf'],srcrad=p['select_radius_deg']+10,nlong=120,nlat=120,nenergies=20)
68:     else:
69:         from engine.fgl_xml import build_blocks
70:         from engine.r5_identity import catalog_path
71:         field,shapes = build_blocks(str(catalog_path()),plan['ra'],plan['dec'],p['fgl_radius_deg'],
72:                     free_radius=p['free_radius_deg'],exclude_radius=p['fgl_exclude_radius_deg'],
73:                     free_sources=tuple(p['free_sources']),exact_shapes=p['fgl_exact_shapes'])
74:         prep._write_xml(wd/'model.xml',blocks+field,name+' R5 '+window['recipe']['name'])
```

## engine/r5_recipes.py:120

```text
120:                     photon_flux=None,ul95_profile=None,coverage_status='excluded_sun')
121:     n = n_events(Path(wd)/'gtmktime.fits')
122:     eint = exposure if exposure is not None else exposure_at(wd,event['ra'],event['dec'])
123:     if eint<=0: raise ConfigError('Positive in-view livetime but nonpositive integrated exposure')
124:     if n==0:
125:         r = dict(outcome='ok_zero_counts',TS_g2=0.,photon_flux=None,ul95_profile=2.9957/eint,
126:                  profile_status='ok',fit_qc={'status':'PASS','method':'analytic zero counts'},display='UL95')
127:     else:
128:         if fit is None:
129:             from engine.rubinlat_search import product_likelihood_g2
130:             fit = product_likelihood_g2
131:         try:
132:             r = fit(wd,event['source_name'],out=wd,free_index=False)
133:             if window['recipe']['name'] in ('MEDIUM','LONG'):
134:                 threshold=window['recipe']['settings']['free_index_refit_ts']
135:                 r['free_index_refit_ts']=threshold
136:                 r['free_index_refit_requested']=(r.get('TS_g2') or 0)>=threshold
137:                 if r['free_index_refit_requested']:
138:                     # The shared product kernel refines at TS>=9. Gate it here
139:                     # at the SN-r3 threshold, preserving the original Gamma=2
140:                     # fit, QC, flux and profile UL independently of refinement.
141:                     try:
142:                         refit_out=Path(wd)/'index_refit';refit_out.mkdir(exist_ok=True)
143:                         before=file_record(Path(wd)/'model_g2.xml')['sha256'] if (Path(wd)/'model_g2.xml').exists() else None
144:                         refined=fit(wd,event['source_name'],out=refit_out,free_index=True,limits=False)
145:                         after=file_record(Path(wd)/'model_g2.xml')['sha256'] if before else None
146:                         if before!=after: raise RuntimeError('Free-index refinement changed the Gamma=2 model')
147:                         if (refit_out/'model_free.xml').exists(): shutil.copyfile(refit_out/'model_free.xml',Path(wd)/'model_free.xml')
148:                         r.update(model_g2_sha256_before_refit=before,model_g2_sha256_after_refit=after)
149:                         r.update({k:v for k,v in refined.items() if k.startswith(('TS_free','free_fit_'))
150:                                   or k in ('gamma','gamma_err','gamma_fixed')})
151:                     except RuntimeError as exc:
152:                         from engine.pipeline_common import redact
153:                         r.update(free_fit_status=-1,free_fit_qc={'status':'FAIL','reason':redact(str(exc))})
154:             r['outcome'] = 'fit_failed' if r.get('fit_qc',{}).get('status')=='FAIL' else 'ok'
155:             if r['outcome']=='fit_failed': r['display']='QC_FAIL'
156:         except RuntimeError as exc:
157:             from engine.pipeline_common import redact
158:             r = dict(outcome='fit_failed',TS_g2=None,photon_flux=None,ul95_profile=None,
159:                      fit_qc={'status':'FAIL','reason':redact(str(exc))},display='QC_FAIL')
```

## engine/product_likelihood.py:122

```text
122:     raise RuntimeError('Gamma=2 optimizer failed for all starts: '+json.dumps(attempts))
123: 
124: 
125: def fit_g2(like, name, *, emin=100., emax=1e5, out=None, free_index=True, limits=True):
126:     from LikelihoodState import LikelihoodState
127:     import pyLikelihood as pyLike
128:     spec = like.model[name].funcs['Spectrum']
129:     idx, norm = spec.getParam('Index'), spec.getParam('Prefactor')
130:     idx.setValue(-2.); idx.setFree(False)
131:     lo,hi = norm.getBounds(); norm.setBounds(0., hi); norm.setFree(True)
132:     like.syncSrcParams(name)
133:     rc,q,fit_starts = fit_normalization(like,name)
134:     state = LikelihoodState(like)
135:     peak = float(like.logLike.value())
136:     # Explicitly reoptimized, repeat the null evaluation, with state restored.
137:     raw = min(float(like.Ts(name,reoptimize=True)),float(like.Ts(name,reoptimize=True)))
138:     state.restore()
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
151:                   fit_qc_status=q['status'],
152:                   normalization_fit_starts=fit_starts,
153:                   emin_mev=emin, emax_mev=emax, ul95_profile=None, ul95_bayesian=None,
154:                   ul_reference_gamma=2., ul_cl=.95)
155:     if out:
156:         like.writeXml(str(Path(out)/'model_g2.xml'))
157:     if limits:
```

## engine/product_likelihood.py:157

```text
157:     if limits:
158:         grid=np.logspace(-11,-3,80)
159:         vals=[]; codes=[]
160:         norm0=float(norm.value()); flux0=flux
161:         # Integral PL conversion remains finite even when the best norm is zero.
162:         if flux0 <= 0 or norm0 <= 0:
163:             norm.setValue(1.); like.syncSrcParams(name)
164:             flux0=float(like.flux(name,emin=emin,emax=emax)); norm0=1.
165:         factor=flux0/norm0
166:         def evaluate(f,nuisance_factor=1.):
167:             state.restore()
168:             norm=like.model[name].funcs['Spectrum'].getParam('Prefactor')
169:             norm.setBounds(0.,max(float(hi),float(f/factor)*1.01))
```

## engine/product_likelihood.py:194

```text
194:         ul,status=profile_crossing(grid,vals,peak,fit_status=codes)
195:         result.update(ul95_profile=ul,profile_status=status,profile_flux=grid.tolist(),
196:                       profile_loglike=vals,profile_fit_status=codes,TS_raw_after_scan=raw_after,
197:                       profile_peak_delta=max(vals)-peak,profile_peak_loglike=peak,
198:                       profile_retry_attempts=retries,
199:                       profile_grid_status='FAILED_POINTS' if any(c!=0 for c in codes) else 'COMPLETE',
200:                       profile_failed_indices=[i for i,c in enumerate(codes) if c!=0])
201:         try:
202:             import IntegralUpperLimit
203:             ulb,diag=IntegralUpperLimit.calc_int(like,name,cl=.95,emin=emin,emax=emax)
204:             valid=(math.isfinite(ulb) and ulb>0 and diag.get('peak_fitstatus')==0
205:                    and math.isclose(diag.get('ul_frac',-1),.95)
206:                    and math.isclose(diag.get('flux_emin',-1),emin)
207:                    and math.isclose(diag.get('flux_emax',-1),emax)
208:                    and math.isclose(diag.get('ul_flux',-1),ulb,rel_tol=1e-6))
209:             result.update(ul95_bayesian=float(ulb) if valid else None,
210:                           bayesian_status='ok' if valid else 'INVALID_DIAGNOSTICS',
211:                           bayesian_diagnostics={k:v for k,v in diag.items() if isinstance(v,(float,int,str,bool))})
212:         except Exception as exc:
213:             result.update(bayesian_status='failed: '+str(exc))
214:         finally: state.restore()
215:         # Exact energy/photon ratio for fixed Gamma=2 in this band.
216:         conv=MEV_ERG*math.log(emax/emin)/(1/emin-1/emax)
217:         result.update(energy_ul95_profile=None if ul is None else ul*conv,
218:                       energy_ul95_bayesian=None if result['ul95_bayesian'] is None else result['ul95_bayesian']*conv)
219:     if free_index and result['TS_g2']>=9:
220:         best=None;attempts=[]
221:         for gamma_start in (-2.,-3.,-4.):
222:             state.restore()
223:             idx=like.model[name].funcs['Spectrum'].getParam('Index')
```

## engine/product_likelihood.py:224

```text
224:             idx.setBounds(-5.,-1.);idx.setValue(gamma_start);idx.setFree(True);like.syncSrcParams(name)
225:             try:frc,fq=fit_quality(like,name)
226:             except RuntimeError as exc:
227:                 attempts.append(dict(index_start=gamma_start,fit_status=-1,error=str(exc)));continue
228:             loglike=float(like.logLike.value())
229:             attempts.append(dict(index_start=gamma_start,loglike=loglike,fit_status=frc))
230:             if frc==0 and (best is None or loglike>best[0]):
231:                 best=(loglike,frc,fq,LikelihoodState(like))
232:         if best is None:
233:             result.update(free_fit_status=-1,free_fit_qc={'status':'FAIL','reason':'No converged start'},free_fit_starts=attempts)
234:         else:
235:             _,frc,fq,beststate=best;beststate.restore()
236:             free_raw=float(like.Ts(name,reoptimize=True));beststate.restore()
237:             idx=like.model[name].funcs['Spectrum'].getParam('Index')
238:             result.update(TS_free_raw=free_raw,free_fit_status=frc,free_fit_qc=fq,free_fit_starts=attempts,
239:                           gamma=-float(idx.value()),gamma_err=float(idx.error()),gamma_fixed=False)
240:             result['TS_free']=max(0.,result['TS_free_raw'])
241:             if out: like.writeXml(str(Path(out)/'model_free.xml'))
242:         state.restore()
243:     result['display']='QC_FAIL' if q['status']!='PASS' else ('flux' if result['TS_g2']>=4 else 'UL95')
244:     return result
```

## engine/r5_policy.py:169

```text
169:         plans[role] = dict(met_start=anchor['t0_met']+left, met_stop=anchor['t0_met']+tk,
170:                            duration_s=tk-left, recipe=r, radius_deg=r['settings']['select_radius_deg'])
171:     plan = dict(anchor_revision=revision, t_k=tk, t0_met=anchor['t0_met'], ra=anchor['ra'], dec=anchor['dec'],
172:                 windows=plans, radius_deg=max(recipe(anchor['t_stop_s'])['settings']['select_radius_deg'],12.),
173:                 emin=100., emax=1e5, window_label=f'r5:{tk}')
174:     plan['anchor'] = dict(anchor)
175:     plan['fingerprint'] = digest(plan)
176:     return plan
```

## engine/orcus.py:170

```text
170:         groups = [g['id'] if isinstance(g, dict) else g for g in source.get('groups', [])]
171:         return AlertTarget(
172:             str(orcus_id), ra, dec, summary['first_det_mjd'],
173:             classify_channel(classifications, source.get('tags')), 'orcus',
174:             '; '.join(str(c.get('classification', '')) for c in classifications),
175:             origin='orcus', orcus_id=str(orcus_id), redshift=finite(source.get('redshift')),
176:             classifications=classifications, group_ids=groups,
177:             t_last_nondet_mjd=summary['t_last_nondet_mjd'],
178:             meta={**summary, 'tns_name': source.get('tns_name'),
179:                   'redshift_origin': source.get('redshift_origin'), 'kind': 'source'})
180: 
```

## engine/connector.py:62

```text
62:     classification: str
63:     epoch_scale: str = "utc"   # "tai" for LSST midpointMjdTai epochs
64:     meta: dict = field(default_factory=dict)
65:     origin: str | None = None
66:     t_last_nondet_mjd: float | None = None
67:     redshift: float | None = None
68:     classifications: list = field(default_factory=list)
69:     group_ids: list[int] = field(default_factory=list)
```

## engine/r5_render.py:35

```text
35:                     candidate=current(data,oid,carried,'cum')
36:                     if matches_plan(candidate,by_tk[carried]): r=candidate;active=True
37:                     else: carried=None
38:             numbers = r['numbers'] if active else {}
39:             own=current(data,oid,item['t_k'],'bin') if carried else r
40:             rows.append(dict(current=True,t_k=item['t_k'],role=role,finality=item['finality'] if carried else r['finality'] if active else item['finality'],
41:                     outcome='carried' if carried else numbers.get('outcome',item['outcome'] or 'waiting_data'),carried_from=carried,TS_g2=numbers.get('TS_g2'),
42:                     flux=numbers.get('photon_flux'),UL95=numbers.get('ul95_profile'),livetime=numbers.get('livetime'),
43:                     qc=numbers.get('fit_qc',{}).get('status'),qc_reason=qc_reason(numbers.get('fit_qc',{})),
44:                     free_qc=numbers.get('free_fit_qc',{}).get('status'),free_qc_reason=qc_reason(numbers.get('free_fit_qc',{})),
45:                     display=numbers.get('display'),recipe=item['plan']['windows'][role]['recipe']['name'],
```

## engine/product_science.py:330

```text
330: def spectrum(wd,event,out,summary,emin,emax):
331:     edges=np.geomspace(emin,emax,int(round(2*np.log10(emax/emin)))+1)
332:     rows=[];files=[];out=Path(out)
333:     for i,(a,b) in enumerate(zip(edges[:-1],edges[1:])):
334:         band=out/f'band_{i:03d}';band.mkdir(parents=True,exist_ok=False)
335:         like=open_likelihood(wd,emin=float(a),emax=float(b))
336:         try:
337:             r=fit_g2(like,event['source_name'],emin=float(a),emax=float(b),free_index=False,out=band)
338:             r['status']='built'
339:         except RuntimeError as exc:
340:             from engine.pipeline_common import redact
341:             message=redact(str(exc))
342:             r=dict(status='failed',error=message,TS_raw=None,TS_g2=None,photon_flux=None,
343:                    photon_flux_err=None,energy_flux=None,energy_flux_err=None,ul95_profile=None,
344:                    ul95_bayesian=None,emin_mev=float(a),emax_mev=float(b),fit_status=-1,
345:                    fit_qc={'status':'FAIL','reason':message},fit_qc_status='FAIL',display='QC_FAIL',
346:                    profile_status='FIT_FAILED',bayesian_status='NOT_RUN')
347:             import traceback
348:             diagnostic=band/'error.txt';diagnostic.write_text(redact(traceback.format_exc()))
349:             files.append(file_record(diagnostic,f'band {i} failure'))
350:         energy=math.sqrt(a*b)
351:         # At fixed Gamma=2, E^2 dN/dE is constant across the bin.
352:         factor=1.602176634e-6/(1/a-1/b)
353:         r.update(bin=i,energy_mev=energy,e2dnde=None if r['photon_flux'] is None else r['photon_flux']*factor,
354:                  e2dnde_err=None if r['photon_flux_err'] is None else r['photon_flux_err']*factor,
355:                  e2dnde_ul95=None if r['ul95_profile'] is None else r['ul95_profile']*factor)
```

## engine/r5_state.py:103

```text
103:     def snapshot(self, target, raw, snapshot_met):
104:         payload = copy.deepcopy(asdict(target) if is_dataclass(target) else target)
105:         raw = copy.deepcopy(raw)
106:         phot=payload.get('meta',{}).pop('photometry',None)
107:         if phot is not None:
108:             raw['photometry']=phot
109:             if isinstance(raw.get('meta'),dict): raw['meta'].pop('photometry',None)
110:         sha = digest(dict(raw=raw,payload=payload))
111:         with self.connect() as db:
112:             row=db.execute('SELECT * FROM r5_snapshots WHERE orcus_id=? ORDER BY id DESC LIMIT 1',
113:                            (payload['orcus_id'],)).fetchone()
114:             if row and row['sha256']==sha:
115:                 db.execute('UPDATE r5_snapshots SET last_seen_met=? WHERE id=?',(snapshot_met,row['id']))
116:             else:
117:                 db.execute('INSERT INTO r5_snapshots(orcus_id,snapshot_met,last_seen_met,sha256,payload,raw) VALUES (?,?,?,?,?,?)',
118:                            (payload['orcus_id'],snapshot_met,snapshot_met,sha,json.dumps(payload),json.dumps(raw)))
```

## engine/r5_state.py:186

```text
186:                 old = json.loads(db.execute('SELECT anchor FROM r5_anchors WHERE orcus_id=? AND revision=?', (oid,rev)).fetchone()[0])
187:             moved = old and separation(old['ra'], old['dec'], new['ra'], new['dec']) > .05
188:             timing = old and (old['t0_met'] != new['t0_met'] or old['delta_s'] != new['delta_s'])
189:             if old and new['t_stop_s']>=old['t_stop_s'] and not timing:
190:                 # Preserve appended off-grid endpoints on every poll, before comparison.
191:                 new['ladder'] = old['ladder']+[tk for tk in new['ladder'] if tk>old['t_stop_s']]
192:                 from engine.r5_policy import merge_for_bracket
193:                 new.update(merge_for_bracket(new['ladder'],new['delta_s'],new['kind']=='source' and new['delta_s'] is not None))
194:             class_changed = old and old['class_row'] != new['class_row']
195:             policy_changed = old and (old['t_stop_s'] != new['t_stop_s'] or old['checkpoints'] != new['checkpoints'])
196:             changed = old is None or moved or timing or class_changed or policy_changed
197:             if not changed:
198:                 pending=db.execute("SELECT count(*) FROM r5_items WHERE orcus_id=? AND finality!='FINAL' AND COALESCE(outcome,'') NOT IN ('merged','not_applicable')",(oid,)).fetchone()[0]
199:                 db.execute("UPDATE r5_events SET config_message=NULL,status=CASE WHEN status='held_config' THEN ? ELSE status END WHERE orcus_id=?", ('ACTIVE' if pending else 'ENDED',oid))
200:                 return old
201:             if old and not moved:
202:                 new['ra'], new['dec'] = old['ra'], old['dec']
203:             rev = (rev or 0)+1
204:             new['revision'] = rev
```

## engine/r5_products.py:47

```text
47: def publish(data,event,plan,role,product,numbers,*,evidence,inputs,science_digest,stamp,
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
```

## engine/r5_identity.py:28

```text
28: 
29: 
30: def catalog_path():
31:     from engine.pipeline_config import data_root
32:     return Path(os.environ.get('RUBINLAT_FGL',data_root()/'catalogs/gll_psc_v35.fit')).expanduser()
33: 
34: 
35: def environment_identity():
36:     prefix=Path(os.environ.get('RUBINLAT_CONDA_PREFIX',sys.prefix)).expanduser()
37:     fd=prefix/'share/fermitools';caldb=fd/'data/caldb'
38:     tools=[]
39:     for p in sorted((prefix/'conda-meta').glob('fermitools*.json')):
40:         d=json.loads(p.read_text());tools.append(dict(name=d['name'],version=d['version'],build=d['build'],manifest=asset(p)))
41:     packages={}
42:     for name in ('numpy','astropy','pyerfa','fermitools','pyLikelihood'):
43:         try: packages[name]=importlib.metadata.version(name)
44:         except importlib.metadata.PackageNotFoundError: packages[name]='unavailable (see conda manifests)'
45:     calibration=[asset(p) for p in sorted(caldb.rglob('*')) if p.is_file() and
46:                  (p.suffix.lower() in ('.fits','.fit','.indx') or p.name=='caldb.config')]
47:     return dict(catalog=asset(catalog_path()),diffuse=[asset(fd/'refdata/fermi/galdiffuse'/n) for n in
48:                     ('gll_iem_v07.fits','iso_P8R3_SOURCE_V3_v1.txt')],
```
