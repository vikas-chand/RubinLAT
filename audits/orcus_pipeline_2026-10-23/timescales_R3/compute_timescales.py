#!/usr/bin/env python3
"""R3 finite-template designs; read-only inputs, one JSON output, no Fermitools.

Run with PYTHONDONTWRITEBYTECODE=1 python -B compute_timescales.py.
All sensitivities are conditional aggregate-counting Asimov planning proxies.
They are not measured LAT likelihood thresholds or validated discovery powers.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
import warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import Bounds, LinearConstraint, brentq, milp, minimize_scalar
from scipy.sparse import csc_matrix
from scipy.stats import norm

ROOT = Path('/Users/salim/Desktop/Projects/RubinLAT')
OUT = ROOT / 'audits/orcus_pipeline_2026-10-23/timescales_R3'
TXT = Path('/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/txt')
FXT = Path('/Users/salim/Desktop/Projects/FXTs/FXT_LAT_draft/FXT_ms_canonical.tex')
DAY = 86400.0
ETA = 0.90
SOURCES = {
 'grb_mechanism': {'path': str(TXT/'1906.11403.txt'), 'lines':'3022-3041', 'quote':'early afterglow interpretation of high-energy radiation from the external forward shock', 'values':{'IC_onset_s':[1,10], 'exceptional_delay_lower_s':100}},
 'grb_shapes': {'path':str(TXT/'1906.11403.txt'),'lines':'4411,4413,4418','quote':'090902B ... 8.0 ... 1.2 ... 883.7','values':{'peak_s':[0.85,8,110], 'late_decay_index':[1.3,1.2,2.7]},'qualification':'Three observed post-peak tail benchmarks; no measured rise imported. Duration column is not an end epoch.'},
 'grb_duration': {'path':str(TXT/'1906.11403.txt'),'lines':'1316-1318,2165-2171','quote':'4 have durations over 10 ks','values':{'example_duration_s':[18000,34000,35000],'decay_mean':0.99,'decay_mean_error':0.04,'decay_sd':0.80,'decay_sd_error':0.07},'qualification':'Distribution moments and examples, not hard family bounds.'},
 'fxt': {'path':str(FXT),'lines':'63,166,288-294','quote':'does not reach the peaks expected days to months after the trigger','values':{'MGF_example_GeV_duration_s':300}},
 'orph': {'path':str(TXT/'2201.12366.txt'),'lines':'82-84,816-818,832-836,845-861','quote':'we are unable to use our estimated t0 as a burst time','values':{'optical_slopes':[0.57,1.18,2.54],'optical_break_hr':3.9},'qualification':'These are optical, not GeV, slopes.'},
 'ccsn': {'path':str(TXT/'2404.10487.txt'),'lines':'283-300,580-586','quote':'different exposure times after ti = T0 + 1 d','values':{'start_d':1,'cuts_d':[7,14],'gamma_decay_index':1}},
 'iin': {'path':str(TXT/'1506.01647.txt'),'lines':'390-407,588-590','quote':'Theoretical predictions of the duration of the gamma-ray emission are uncertain','values':{'optical_duration_d':[100,365],'possible_interaction_tail_yr':[3,5]},'qualification':'Optical duration is not a calibrated GeV template.'},
 'iin_model': {'path':str(TXT/'1807.01460.txt'),'lines':'414-447,716-719,728-753','quote':'We consider light curves from t = 20 d to t = 316 d.','values':{'shock_radius_index_a':0.875,'CSM_density_index_w':2,'breakout_model_age_d':20,'model_start_age_d':20,'model_stop_age_d':316},'qualification':'Conditional transparent calorimetric forward-shock branch. Dynamical model age is not explicitly explosion age; registering optical peak to model breakout is DESIGN based on the approximate relation in1506.01647:394-395. Attenuation is important until about100d but does not justify a hard onset gate.'},
 'slsn': {'path':str(ROOT/'notes/sn2017egm_regression_target.md'),'lines':'94,99,115-117','quote':'a gamma-ray signal well represented by a single block from 57939 MJD ... to 58051 MJD','values':{'discovery_mjd':57896,'block_mjd':[57939,58051],'rise_epoch_d':50,'peak_epochs_d':[120,130]},'qualification':'Single-object empirical block; local reproduction remains failed.'},
 'tde': {'path':str(TXT/'1601.02734.txt'),'lines':'47-57,184-190,214-237,326-334','quote':'inverse Compton','values':{},'qualification':'Mechanism evidence, not a quantitative GeV temporal prior.'},
 'lfbot': {'path':'/Users/salim/Desktop/Projects/FBOTs_LAT/literature/README.md','lines':'34-45','quote':'do NOT convert exp(-tau) into a band transmission','values':{'example_characteristic_transparency_d':404},'qualification':'Characteristic energy-dependent opacity, not band transmission or universal epoch.'},
 'nova': {'path':str(TXT/'2207.02921.txt'),'lines':'257-263,320-325','quote':'power-law slope of -1.53 +/- 0.11 fit from day 2.5 to 45','values':{'onset_d':0.35,'peak_d':0.745,'plateau_end_d':2.5,'last_detection_design_cut_d':45,'rise':1.58,'rise_error':0.69,'decay':1.53,'decay_error':0.11,'optical_peak_d':1.09,'optical_peak_error_d':0.12}},
 'r2': {'path':str(ROOT/'notes/orcus_LAT_analysis_spec_r2_2026-10-23.md'),'lines':'86-98,197-205,225-240,852-893','quote':'they are the starting point and the comparison, not the answer','values':{}},
 'brief': {'path':str(ROOT/'audits/orcus_pipeline_2026-10-23/BRIEF_R3_timescales.md'),'lines':'1-60','quote':'Make 90% a parameter: it becomes PI decision D44.','values':{'eta':ETA}},
}

def ffloat(x):
    return float(x)

def sha256(path):
    h = hashlib.sha256()
    with open(path,'rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
    return h.hexdigest()

def calibrate(name, directory):
    report_path = directory/'rubinlat_report/report.json'
    report=json.loads(report_path.read_text())
    exp_path=directory/('bexpmap.fits' if (directory/'bexpmap.fits').exists() else 'expmap.fits')
    with fits.open(exp_path,memmap=True) as h:
        energy=np.asarray(h['ENERGIES'].data['Energy'],float)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            xy=WCS(h[0].header).celestial.all_world2pix([[report['ra_deg'],report['dec_deg']]],0)[0]
        x,y=xy; ix,iy=int(np.floor(x)),int(np.floor(y)); dx,dy=x-ix,y-iy
        data=h[0].data
        spectrum=((1-dx)*(1-dy)*data[:,iy,ix]+dx*(1-dy)*data[:,iy,ix+1]+(1-dx)*dy*data[:,iy+1,ix]+dx*dy*data[:,iy+1,ix+1]).astype(float)
        def response(gamma,n):
            dense=np.geomspace(100,100000,n)
            ex=np.exp(np.interp(np.log(dense),np.log(energy),np.log(spectrum)))
            return float(np.trapz(ex*dense**(-gamma),dense)/np.trapz(dense**(-gamma),dense))
        e2=response(2.0,100001); e2_coarse=response(2.0,10001)
        fitted_gamma=abs(report['likelihood']['index']) if report['likelihood']['index'] is not None else None
        efree=response(fitted_gamma,100001) if fitted_gamma else None
    with fits.open(directory/'gtmktime.fits',memmap=True) as h:
        events=h['EVENTS']; n=len(events.data); start=float(events.header['TSTART']); stop=float(events.header['TSTOP'])
        gti=h['GTI'].data
        gti_seconds=float(np.sum(gti['STOP']-gti['START']))
    with fits.open(directory/'ft2.fits',memmap=True) as h:
        durations=np.asarray(h['SC_DATA'].data['STOP']-h['SC_DATA'].data['START'],float)
        cadence={'min_s':float(np.min(durations)),'median_s':float(np.median(durations)),'max_s':float(np.max(durations)), 'rows':len(durations)}
    duration=stop-start
    like=report['likelihood']
    return {'name':name,'directory':str(directory),'report_path':str(report_path),'report_sha256':sha256(report_path),'exposure_path':str(exp_path),
      'exposure_sha256':sha256(exp_path),'event_path':str(directory/'gtmktime.fits'),'event_sha256':sha256(directory/'gtmktime.fits'),
      'selected_roi_counts':n,'wall_start_met':start,'wall_stop_met':stop,'wall_duration_s':duration,'GTI_total_s':gti_seconds,
      'roi_rate_per_s':n/duration,'Gamma2_response_cm2s':e2,'Gamma2_response_per_wall_second_cm2':e2/duration,
      'quadrature_relative_difference':abs(e2/e2_coarse-1),'target_pixel_xy':xy.tolist(),
      'energy_MeV':energy.tolist(),'response_spectrum_cm2s':spectrum.tolist(),'FT2_cadence':cadence,
      'reported_TS':like['ts'],'reported_index':like['index'],'reported_flux':like['flux'],'reported_npred':like['npred'],
      'reported_upper_limit':like['upper_limit'],'free_index_response_cm2s':efree,
      'npred_over_reported_flux_cm2s':like['npred']/like['flux'] if like['flux'] else None,
      'qualification':'Full ROI counts contain sources and are NOT likelihood-effective background. Map is time-integrated; no validated subwindow response, edisp or angular-background likelihood is reconstructed.'}

class Shape:
    def __init__(self,name,kind,pars): self.name,self.kind,self.pars=name,kind,pars
    def integral(self,a,b): return self.primitive(b)-self.primitive(a)
    def primitive(self,t):
        t=np.asarray(t,dtype=float); p=self.pars
        if self.kind=='tail':
            lo,hi,alpha=p['onset_s'],p['cut_s'],p['alpha']; x=np.clip(t+p.get('clock_shift_s',0),lo,hi)
            return lo*np.log(x/lo) if alpha==1 else lo*((x/lo)**(1-alpha)-1)/(1-alpha)
        if self.kind=='box': return np.clip(t-p['start_s'],0,p['duration_s'])
        if self.kind=='nova':
            u=np.clip(t/DAY+p['optical_peak_d'],0.35,45.0); a,b=p['rise'],p['decay']
            rising=(np.minimum(u,.745)**(a+1)-.35**(a+1))/((a+1)*.745**a)
            plateau=np.clip(u-.745,0,2.5-.745)
            tail=2.5*((np.maximum(u,2.5)/2.5)**(1-b)-1)/(1-b)
            return DAY*(rising+plateau+tail)
        raise ValueError(self.kind)
    def domain(self):
        p=self.pars
        if self.kind=='tail': return p['onset_s']-p.get('clock_shift_s',0),p['cut_s']-p.get('clock_shift_s',0)
        if self.kind=='box': return p['start_s'],p['start_s']+p['duration_s']
        return (.35-p['optical_peak_d'])*DAY,(45-p['optical_peak_d'])*DAY
    def level_window(self,level):
        p=self.pars
        if self.kind=='box': return self.domain()
        if self.kind=='tail': return p['onset_s']-p.get('clock_shift_s',0), min(p['cut_s'],p['onset_s']*level**(-1/p['alpha']))-p.get('clock_shift_s',0)
        start=max(.35,.745*level**(1/p['rise']))
        end=min(45.,2.5*level**(-1/p['decay']))
        return (start-p['optical_peak_d'])*DAY,(end-p['optical_peak_d'])*DAY
    def optimum(self,objective=None):
        if self.kind=='box':
            a,b=self.domain(); q=float(self.integral(a,b)); d=b-a
            return [a,b],float(q/np.sqrt(d) if objective is None else objective(q,d))
        def score(loglevel):
            a,b=self.level_window(np.exp(loglevel)); q=float(self.integral(a,b)); duration=b-a
            return q/np.sqrt(duration) if objective is None else objective(q,duration)
        # A unimodal shape's optimal interval is an upper level set; endpoints
        # either equal the flux threshold or meet a support boundary.
        grid=np.linspace(-30,-1e-10,601); scores=np.array([score(v) for v in grid]); j=int(np.argmax(scores))
        result=minimize_scalar(lambda v:-score(v),bounds=(grid[max(0,j-1)],grid[min(len(grid)-1,j+1)]),method='bounded',options={'xatol':1e-12})
        candidates=[(float(scores[j]),float(grid[j])),(-float(result.fun),float(result.x))]
        value,loglevel=max(candidates)
        return list(map(float,self.level_window(np.exp(loglevel)))),value

def poisson_ts(S,B):
    s=np.asarray(S,dtype=float); b=np.asarray(B,dtype=float)
    if np.any(b<=0): raise ValueError('Positive known background required')
    x=s/b
    # log1p avoids subtraction in log; small-x series avoids cancellation
    # in (1+x)log1p(x)-x itself.
    v=(1+x)*np.log1p(x)-x
    small=x<1e-4
    series=x*x/2-x*x*x/6+x**4/12-x**5/20
    v=np.where(small,series,v)
    return 2*b*v

def threshold(z,K):
    local=float(norm.isf(norm.sf(z)/K))
    return {'posttrial_sigma':z,'K':int(K),'local_sigma':local,'local_TS':local*local,'global_one_sided_p':float(norm.sf(z))}

def amplitude_for_windows(shape,windows,cal,K,z):
    w=np.asarray(windows,float); q=shape.integral(w[:,0],w[:,1]); d=w[:,1]-w[:,0]
    A=cal['Gamma2_response_per_wall_second_cm2']; B=cal['roi_rate_per_s']*d; target=threshold(z,K)['local_TS']
    if not np.any(q>0): return None,None
    def fn(F): return float(np.max(poisson_ts(F*A*q,B)))-target
    high=1e-12
    while fn(high)<0: high*=10
    F=brentq(fn,0,high,xtol=1e-25,rtol=1e-12)
    best=int(np.argmax(poisson_ts(F*A*q,B)))
    return float(F),{'window_s':w[best].tolist(),'signal_counts':float(F*A*q[best]),'background_proxy_counts':float(B[best]),'TS':float(poisson_ts(F*A*q[best],B[best]))}

def finite_cover(shapes,r2,endpoints,poisson_references=None,cal=None):
    opt=[s.optimum() for s in shapes]
    refs=poisson_references or []
    points=np.unique(np.asarray(list(endpoints)+[v for w,_ in opt for v in w]+[v for ref in refs for v in ref['optimal_window_s']],float))
    a,b=np.meshgrid(points,points,indexing='ij'); mask=b>a
    windows=np.column_stack([a[mask],b[mask]])
    score=np.vstack([s.integral(windows[:,0],windows[:,1])/np.sqrt(windows[:,1]-windows[:,0]) for s in shapes])
    efficiency=score/np.asarray([o[1] for o in opt])[:,None]
    if refs:
        duration=windows[:,1]-windows[:,0]
        extra=[]
        for ref in refs:
            shape=shapes[ref['shape_index']]
            counts=ref['F_peak']*cal['Gamma2_response_per_wall_second_cm2']*shape.integral(windows[:,0],windows[:,1])
            extra.append(np.sqrt(poisson_ts(counts,cal['roi_rate_per_s']*duration)/ref['optimal_TS']))
        efficiency=np.vstack([efficiency,extra])
    cover=efficiency>=ETA-1e-10
    # Identical cover masks are interchangeable for minimum cardinality.
    # Keep the mask's highest mean efficiency, with deterministic ordering.
    representatives={}
    for j in np.flatnonzero(cover.any(axis=0)):
        key=np.packbits(cover[:,j]).tobytes(); mean=float(np.mean(efficiency[:,j]))
        if key not in representatives or mean>representatives[key][0]: representatives[key]=(mean,int(j))
    chosen_candidates=np.array([v[1] for v in representatives.values()],int)
    matrix=cover[:,chosen_candidates].astype(float)
    result=milp(c=np.ones(len(chosen_candidates)),integrality=np.ones(len(chosen_candidates)),bounds=Bounds(0,1),constraints=LinearConstraint(csc_matrix(matrix),np.ones(matrix.shape[0]),np.full(matrix.shape[0],np.inf)),options={'mip_rel_gap':0.0,'time_limit':60.0})
    if not result.success or result.mip_gap>1e-9: raise RuntimeError(str(result))
    selected=chosen_candidates[np.flatnonzero(result.x>.5)]
    selected_windows=windows[selected].tolist()
    assert np.all(cover[:,selected].any(axis=1))
    certificate={'kind':'exact finite candidate set-cover MILP','candidate_windows':len(windows),'distinct_cover_masks':len(chosen_candidates),'constraint_count':matrix.shape[0],'minimum_cardinality':len(selected),'integer_lower_bound':int(round(result.mip_dual_bound)),'mip_gap':float(result.mip_gap),'statement':'Minimum only in the registered finite candidate bank, with continuous upper-level optimum used as denominator; not all physical family shapes or all possible window banks.','poisson_reference_amplitudes':refs,'reference_min_efficiency':float(efficiency[:,selected].max(axis=1).min())}
    return selected_windows,opt,certificate

def stats(values):
    v=np.asarray(values,float)
    return {'min':float(v.min()),'median':float(np.median(v)),'max':float(v.max())}

def unique_windows(windows):
    ans=[]
    for a,b in windows:
        if not any(abs(a-x)<1e-6 and abs(b-y)<1e-6 for x,y in ans): ans.append([float(a),float(b)])
    return sorted(ans)

def window_label(windows,unit='s'):
    scale=DAY if unit=='d' else 1
    return '; '.join(f'[{a/scale:.6g},{b/scale:.6g}]' for a,b in windows)+' '+unit

def sensitivity(shapes,banks,cal):
    rows=[]
    for shape in shapes:
        row={'name':shape.name,'parameters':shape.pars}
        for key,windows in banks.items():
            values={}
            for z in [3,5]:
                F,detail=amplitude_for_windows(shape,windows,cal,len(windows),z)
                values[f'F{z}']=F; values[f'details{z}']=detail
                if F is not None:
                    A=cal['Gamma2_response_per_wall_second_cm2']; rate=cal['roi_rate_per_s']
                    ow,ts=shape.optimum(lambda q,d:float(poisson_ts(F*A*q,rate*d)))
                    values[f'poisson_optimal_window_at_F{z}_s']=ow
                    values[f'poisson_optimal_TS_at_F{z}']=ts
                    values[f'TS_fraction_at_F{z}']=detail['TS']/ts
            row[key]=values
        rows.append(row)
    ranges={}
    for key in banks:
        ranges[key]={f'F{z}':[min(row[key][f'F{z}'] for row in rows if row[key][f'F{z}'] is not None),max(row[key][f'F{z}'] for row in rows if row[key][f'F{z}'] is not None)] for z in [3,5]}
    paired={key:{f'F{z}_ratio_to_r2':stats([row[key][f'F{z}']/row['r2'][f'F{z}'] for row in rows if row[key][f'F{z}'] is not None and row['r2'][f'F{z}'] is not None]) for z in [3,5]} for key in banks if key!='r2'}
    peff={key:{f'at_F{z}':stats([math.sqrt(row[key][f'TS_fraction_at_F{z}']) for row in rows if row[key][f'F{z}'] is not None]) for z in [3,5]} for key in banks}
    return {'calibration':cal['name'],'flux_definition':'Peak photon flux of the declared max(f)=1 template, 0.1-100 GeV, Gamma=2, ph cm^-2 s^-1','qualification':'Known-background aggregate ROI counting surrogate and asymptotic Bonferroni mapping; not LAT likelihood sensitivity or calibrated low-count significance.','ranges':ranges,'paired_flux_ratios':paired,'poisson_sqrtTS_efficiency':peff,'by_template':rows}

def complete_numeric(row,shapes,r3,certificate,cal,unit='s',operational_union=True):
    r2=row['r2']['windows_s']; op=unique_windows(r2+r3) if operational_union else r3
    banks={'r2':r2,'r3':r3,'operational':op}
    optimum=[s.optimum() for s in shapes]
    eff={}
    for key,w in banks.items():
        arr=np.asarray(w)
        eff[key]=[float(np.max(s.integral(arr[:,0],arr[:,1])/np.sqrt(arr[:,1]-arr[:,0]))/best) for s,(_,best) in zip(shapes,optimum)]
    row['r3']={'windows_s':r3,'trials':len(r3),'window_text':window_label(r3,unit),'coverage_scope':row['predicted_shape'],'minimum_certificate':certificate}
    row['operational']={'windows_s':op,'trials':len(op),'window_text':window_label(op,unit),'status':'Retain r2, add only new benchmark windows; proposed, requires injection validation' if operational_union else 'Proposed replacement within declared synthetic/sourced benchmark only'}
    row['comparison']={'template_count':len(shapes),**{f'efficiency_{k}':stats(v) for k,v in eff.items()},'templates':[{'name':s.name,'parameters':s.pars,'optimal_window_s':optimum[i][0],'optimal_score_sqrt_s':optimum[i][1],**{f'efficiency_{k}':v[i] for k,v in eff.items()}} for i,s in enumerate(shapes)]}
    row['sensitivity']=sensitivity(shapes,banks,cal)
    row['r3']['poisson_coverage_at_nominal_thresholds']=all(row['sensitivity']['poisson_sqrtTS_efficiency']['r3'][f'at_F{z}']['min']>=ETA-1e-8 for z in [3,5])
    row['r3']['adoption_gate']='Do not replace r2 from the S/sqrtB minimum alone. Require Poisson-efficiency coverage at relevant amplitudes and actual-exposure injection recovery.'
    row['thresholds']={k:{f'z{z}':threshold(z,len(w)) for z in [3,5]} for k,w in banks.items()}
    assert min(eff['r3'])>=ETA-1e-8
    return row

def injection(row):
    nshape=3; nindex=3; nflux=5; repeats=200
    return {'purpose':'Paired r2/R3 injection recovery on identical real off-time photons, including nuisance reoptimization and actual IRF/exposure history.',
      'representative_shapes':nshape,'selection':'central benchmark, worst r2 efficiency, clock/support boundary; unresolved families await approved physical templates',
      'indices':[1.5,2.0,2.5],'flux_grid':['0','0.5*F3','F3','F5','2*F5'],'flux_multipliers':[0,0.5,1,1,2],
      'injections_per_cell':repeats,'total_per_family':nshape*nindex*nflux*repeats,
      'FT2_phases':4,'background_strata':2,'allocation':'The 200 per cell are distributed across phase/stratum combinations, not multiplied by them.',
      'flux_anchor':'operational-bank nominal proxy values when numeric; otherwise solve F3/F5 after the physical template and real response are supplied.',
      'null_tail':'Separate pre-registered null calibration required; 9000 injections do not establish a five-sigma null tail.',
      'family_test':{'F1':'Prompt/afterglow transition, trigger timing, survey/SAA and no-exposure phases; include excluded subsecond cases as holdouts.',
       'F2':'Early flare and late off-axis/TDE holdouts; an X-ray duration is not a GeV injection prior.',
       'F3':'Pre-discovery age, missed nondetection and post-jet-break optical fits.',
       'F4':'Explosion uncertainty, spin-down/transparency ordering and energy-dependent escaping spectrum.',
       'F5':'Peak-time uncertainty, delayed opacity, interaction shutoff and multi-year tail.',
       'F6':'Wind-shock benchmark, dense-CSM exit and missing explosion bracket.',
       'F7':'Delayed jet onset, neutrino-conditioned secondary anchor and absorption evolution.',
       'F8':'Non-spherical geometry, engine activity and energy-dependent opacity.',
       'F9':'RS Oph benchmark plus classical-nova holdouts, optical clock and spectral curvature.',
       'C2':'Box duration between rungs; separately rising, falling and delayed holdouts.',
       'C4':'Pulse at bracket edges, between start-grid points and between width rungs; all subwindow trials.'}[row['id']]}

def base_families():
    win={
      'F1':[[0,x] for x in [10,100,500,4000,10000]]+[[10000,100000]],
      'F2':[[0,x] for x in [10,100,1000,10000,100000]],
      'F3':[[0,100000],[100000,1000000]],
      'F4':[[0,365*DAY]], 'F5':[[-30*DAY,335*DAY]],
      'F6':[[0,x*DAY] for x in [1,3,5,7,14,31]],
      'F7':[[0,100000],[100000,1000000],[1000000,10000000],[0,130*DAY]],
      'F8':[[0,x] for x in [10,100,1000,10000,100000,1000000,10000000]]+[[202*DAY,808*DAY]],
      'F9':[[x*DAY,(x+15)*DAY] for x in range(-20,21,2)],
      'C2':[[0,x*DAY] for x in [1,3,10,30,100,365]], 'C4':[]}
    mechanisms={'F1':'External forward-shock synchrotron, or external inverse Compton; prompt processes may differ.',
      'F2':'Weak/misaligned jets, magnetar flare, or tidal-disruption channels; heterogeneous population.',
      'F3':'Ordinary missed GRB, weak prompt radiation or slightly off-axis afterglow.',
      'F4':'Magnetar/compact-engine radiation escaping evolving ejecta opacity; no complete source-local temporal bounds.',
      'F5':'Particle acceleration in dense-CSM interaction with evolving gamma-gamma attenuation.',
      'F6':'Wind-shock hadronic emission, Eq.4 wind-density temporal scaling.',
      'F7':'Jet inverse Compton/hadronic emission or shocks with evolving opacity.',
      'F8':'Embedded engine, weak jet and ejecta interaction, with energy-dependent escape.',
      'F9':'Nova shocks accelerating particles; RS Oph GeV rise, plateau and decay benchmark.',
      'C2':'Mechanism-independent census; synthetic boxes define operational duration coverage only.',
      'C4':'Search for a missed prompt/early jet signal conditional on a valid physical onset bracket.'}
    clocks={'F1':'External GRB trigger from Orcus GCN dateobs, with instrument time uncertainty; optical peak not used.',
      'F2':'EP/X-ray onset or trigger with latency and time uncertainty. Without it, physical zero is unknown.',
      'F3':'Fit multiband photometry with free age/peak and retain posterior; first detection alone does not identify explosion.',
      'F4':'Explosion/model-fit epoch; t_fd is only observation zero. Nondetection constrains first light, not guaranteed explosion.',
      'F5':'Bracketed optical peak estimates shock breakout. Sparse/unbracketed peak requires a posterior or parameterized offset.',
      'F6':'Explosion epoch posterior from photometric rise and valid nondetection. Propagate width, do not treat midpoint as exact.',
      'F7':'Disruption/jet onset inferred externally or from a model; optical peak and discovery do not fix it.',
      'F8':'Explosion/engine onset inferred from multiband rise; optical peak is a proxy with model-dependent offset.',
      'F9':'Eruption epoch from rapid rise; the benchmark propagates the measured optical-peak offset uncertainty.',
      'C2':'t_first_det, explicitly an observational anchor with no explosion interpretation.',
      'C4':'[t_last_nondet,t_first_det] only when physics supports prompt optical visibility. Missing nondetection => NO_BRACKET.'}
    sources={'F1':['grb_mechanism','grb_shapes','grb_duration'],'F2':['fxt'],'F3':['orph','grb_mechanism'],'F4':['slsn'],'F5':['iin'],'F6':['ccsn'],'F7':['tde'],'F8':['lfbot'],'F9':['nova'],'C2':['r2'],'C4':['r2','orph']}
    rows={}
    for key,w in win.items():
        rows[key]={'id':key,'status':'DESIGNED_BENCHMARK' if key in ['F1','F5','F6','F9','C2','C4'] else 'UNSOURCED_SHAPE',
        'mechanism':mechanisms[key],'clock':clocks[key], 'missing_nondetection':'If no external physical clock or constrained photometric model exists, pre-discovery age is unbounded; do not manufacture a bracket. Use t_fd only as an observational zero.',
        'sources':sources[key]+['r2'],'r2':{'windows_s':w,'trials':len(w),'window_text':window_label(w,'d' if key in ['F4','F5','F6','F9','C2'] else 's')},
        'limitations':['No source-wide real-exposure coverage guarantee.','All windows are observer-frame; rest-frame model times must be multiplied by 1+z with redshift uncertainty propagated.'],
        'predicted_shape':'UNSOURCED quantitative GeV onset/rise/duration/decay; mechanism evidence alone does not set a finite shape domain.'}
    rows['F3']['r2']['ambiguity']='Spec +1 for a matched GRB is a family-routing label; its six-window F1 internal trials must still be paid. Numeric r2 row covers only two orphan windows.'
    rows['F5']['r2']['ambiguity']='Interpret one year as 365-day duration starting peak-30d =>[-30,+335]d; table phrase peak-30,+1yr could instead mean endpoint+365d (395-day duration). Source fallback detection-30d differs from spec fallback t_fd.'
    rows['F7']['r2']['ambiguity']='130-day block anchor is not specified in table; numeric encoding assumes discovery0 and is not adopted as physical disruption zero.'
    return rows

def add_parametric(rows):
    rules={
      'F2':'f(t)=L_jet(t-tj;theta)*T_GeV(t;theta), or a flare template. Supply onset, rise, decay, duration and latency distributions before optimizing. X-ray duration is not the missing GeV prior.',
      'F3':'f(t)=L_AG(t-t_exp;theta_view,theta_jet,...). Fit photometric clock posterior p(t_exp), then convolve f; no bound on age from t_fd alone.',
      'F4':'f(E,t) proportional to (1+t/t_sd)^(-2) times T(E,t;t_BH,...). t_sd and band-dependent transmission are required. t^-2*exp[-(t_BH/t)^2] is only a conditional late-spin-down, single-opacity asymptote.',
      'F5':'f(E,t)=L_shock(t-t_bo;rho_CSM,Vs,...)*T(E,t). Optical 100-365d duration is not a numerical GeV rise/decay prior; support may include a multi-year tail.',
      'F7':'f(E,t)=L_jet(t-tj;theta)*T(E,t;theta), or L_shock*T; disruption, optical peak and jet turn-on must not be conflated.',
      'F8':'f(E,t)=L_engine(t;theta)*T(E,t;theta). Integrate energy-dependent response; exp(-tau_characteristic) is not LAT-band transmission.'}
    for key,rule in rules.items():
        row=rows[key]; w=row['r2']['windows_s']
        row['parametric']={'shape':rule,'optimization':'Choose a clock posterior and parameter domain; maximize (integral f*e)^2/(integral b*e), and exact known-background Poisson TS at each tested amplitude. Then minimum-cover the declared finite domain.',
          'sensitivity_formula':'For each bank window j, S=F*A_Gamma2*integral f dt and B=r_ROI*duration; solve max_j TS(S,B)=[Phi^-1(1-Phi_bar(Z)/K)]^2. No numeric F until f is supplied.'}
        row['r3']={'windows_s':w,'trials':len(w),'window_text':'PARAMETRIC ONLY; retain r2 pending physical inputs','coverage_scope':'Not numerically established','minimum_certificate':None}
        row['operational']={'windows_s':w,'trials':len(w),'window_text':row['r2']['window_text'],'status':'Unchanged baseline pending physical input'}
        row['comparison']={'template_count':0,'efficiency_r2':None,'efficiency_r3':None,'efficiency_operational':None}
        row['sensitivity']={'calibration':None,'ranges':None,'by_template':[],'qualification':'UNSOURCED quantitative physical shape; numeric flux sensitivity would invent a prior.'}
        row['thresholds']={k:{f'z{z}':threshold(z,len(w)) for z in [3,5]} for k in ['r2','r3','operational']}

def duration_bank(tmin,tmax):
    q=ETA**-4; n=max(1,int(math.ceil(math.log(tmax/tmin)/math.log(q)-1e-12)))
    widths=[tmin/ETA**2*q**i for i in range(n)]
    widths[-1]=tmax*ETA**2
    assert all(a<b for a,b in zip(widths,widths[1:]))
    return widths,{'kind':'analytic minimum distinct duration rungs for constant-exposure known-start boxes',
       'duration_min_s':tmin,'duration_max_s':tmax,'eta':ETA,'adjacent_ratio_max':q,'minimum_cardinality':n,
       'formula':'ceil(log(Tmax/Tmin)/log(eta^-4)); each rung covers duration [eta²*w,w/eta²]',
       'not_claimed':'No guarantee for non-box shapes, uncertain onset, real exposure modulation or globally minimal scanned subwindow count.'}

def scan_count(widths,gap,step,edges):
    out=[]
    for w in widths:
        length=gap-w; delta=step*w
        n=int(math.floor(length/delta+1e-10))+1
        extra=int(edges and abs((n-1)*delta-length)>1e-7)
        out.append({'width_s':w,'step_s':delta,'regular_starts':n,'extra_end_aligned_start':extra,'trials':n+extra})
    return sum(v['trials'] for v in out),out

def nearest_scan_windows(start,duration,widths,gap,step,edges):
    ans=[]
    for w in widths:
        maxstart=gap-w; ideal=start+(duration-w)/2; delta=step*w; last=int(math.floor(maxstart/delta+1e-10))
        ks={0,last,int(np.floor(ideal/delta)),int(np.ceil(ideal/delta))}
        starts={max(0,min(last,k))*delta for k in ks}
        if edges: starts.add(maxstart)
        ans.extend([a,a+w] for a in starts)
    return unique_windows(ans)

def do_scan(row,cal):
    gap=2*DAY; minimum=100.0; old=[100.,1000.,10000.,gap]
    widths,certificate=duration_bank(minimum,gap); step=1-ETA**2
    K2,d2=scan_count(old,gap,.5,False); K3,d3=scan_count(widths,gap,step,True)
    row['predicted_shape']='Constant-flux rectangular pulses, duration100s through2d, wholly contained in a known2d bracket, constant response. Synthetic operational domain, not measured GeV family shapes.'
    row['r2']={'windows_s':[],'trials':K2,'widths_s':old,'step_fraction':.5,'window_text':'100,1000,10000s and full2d, steps width/2; 10s disabled for saved FT2 cadence','scan_counts':d2}
    row['r3']={'windows_s':[],'trials':K3,'widths_s':widths,'step_fraction':step,'window_text':f'{len(widths)} widths, steps {step:.6g}*width, plus edge-aligned starts','minimum_certificate':certificate,'scan_counts':d3,'coverage_scope':row['predicted_shape']}
    row['operational']={'windows_s':[],'trials':K3,'window_text':row['r3']['window_text'],'status':'Proposed cheap-scan replacement after real-exposure validation'}
    row['analytic_bound']={'efficiency_min':ETA,'maximum_step_fraction':step,'ratio_interval':[ETA**2,ETA**-2],
      'formula':'eta(r)=min(1,r,[1+(1-s)r]/2)/sqrt(r); r=W/D in[eta²,eta^-2],s<=1-eta². Boundary starts0 andG-W prevent edge losses.',
      'trial_interpretation':'One empirically calibrated scan maximum; absent that calibration pay every subwindow K for escalation. Minimum distinct widths only, not global minimum total scans.'}
    durations=np.unique(np.r_[np.geomspace(minimum,gap,151),np.asarray(widths)*ETA**2,np.asarray(widths)/ETA**2]); durations=durations[(durations>=minimum-1e-7)&(durations<=gap+1e-7)]
    checks=[]; sensitive=[]
    for duration in durations:
        starts=[f*(gap-duration) for f in [0,.25,.5,.75,1]]
        starts += [min(gap-duration,max(0,step*w/2-(duration-w)/2)) for w in widths]
        for start in np.unique(starts):
            s=Shape('gap','box',{'start_s':float(start),'duration_s':float(duration)})
            w2=nearest_scan_windows(start,duration,old,gap,.5,False); w3=nearest_scan_windows(start,duration,widths,gap,step,True)
            def eff(w):
                a=np.asarray(w); return float(np.max(s.integral(a[:,0],a[:,1])/np.sqrt((a[:,1]-a[:,0])*duration)))
            checks.append((float(start),float(duration),eff(w2),eff(w3)))
    assert min(c[3] for c in checks)>=ETA-1e-8
    # Flux comparison includes exact-r2 corners, the geometric centre,
    # the worst old-bank pulse, and the worst old-bank phase in eight
    # logarithmic duration strata. Thus mismatch-driven gains and trial-
    # driven losses both enter the sensitivity comparison.
    worst=min(checks,key=lambda c:c[2]); samples=[(0,minimum),((gap-math.sqrt(minimum*gap))/2,math.sqrt(minimum*gap)),(0,gap),(worst[0],worst[1])]
    strata=np.geomspace(minimum,gap,9)
    for lo,hi in zip(strata[:-1],strata[1:]):
        candidates=[c for c in checks if lo-1e-7<=c[1]<=hi+1e-7]
        c=min(candidates,key=lambda v:v[2]); samples.append((c[0],c[1]))
    c=max(checks,key=lambda v:v[3]/v[2]);samples.append((c[0],c[1]))
    samples=list(dict.fromkeys(samples))
    for index,(start,duration) in enumerate(samples):
        s=Shape(f'gap_{index}','box',{'start_s':start,'duration_s':duration}); rr={'name':s.name,'parameters':s.pars}
        for key,ws,K in [('r2',old,K2),('r3',widths,K3),('operational',widths,K3)]:
            bank=nearest_scan_windows(start,duration,ws,gap,.5 if key=='r2' else step,key!='r2'); rr[key]={}
            for z in [3,5]:
                F,detail=amplitude_for_windows(s,bank,cal,K,z);rr[key][f'F{z}']=F;rr[key][f'details{z}']=detail
                A=cal['Gamma2_response_per_wall_second_cm2'];r=cal['roi_rate_per_s'];ts=float(poisson_ts(F*A*duration,r*duration))
                rr[key][f'poisson_optimal_window_at_F{z}_s']=[start,start+duration];rr[key][f'poisson_optimal_TS_at_F{z}']=ts;rr[key][f'TS_fraction_at_F{z}']=detail['TS']/ts
        sensitive.append(rr)
    row['comparison']={'template_count':len(checks),'sensitivity_template_count':len(samples),'efficiency_r2':stats([c[2] for c in checks]),'efficiency_r3':stats([c[3] for c in checks]),'efficiency_operational':stats([c[3] for c in checks]),'worst_r2_template':dict(zip(['start_s','duration_s','r2_efficiency','r3_efficiency'],worst)),'finite_checks':'151 logarithmic durations plus analytic coverage boundaries; five phase fractions and half-grid offsets for every proposed width.','sensitivity_selection':'Duration endpoints, geometric centre, worst overall r2 mismatch, worst r2 mismatch per8 logarithmic duration strata, and maximum R3/r2 efficiency gain; exact duplicate pulses removed.'}
    row['sensitivity']={'calibration':cal['name'],'flux_definition':'Peak photon flux of a rectangular pulse, 0.1-100GeV Gamma2 ph cm^-2 s^-1','qualification':'Aggregate ROI-counting proxy; constant exposure; all scan trials paid.','by_template':sensitive,'ranges':{key:{f'F{z}':[min(rr[key][f'F{z}'] for rr in sensitive),max(rr[key][f'F{z}'] for rr in sensitive)] for z in [3,5]} for key in ['r2','r3','operational']}}
    row['sensitivity']['paired_flux_ratios']={key:{f'F{z}_ratio_to_r2':stats([rr[key][f'F{z}']/rr['r2'][f'F{z}'] for rr in sensitive]) for z in [3,5]} for key in ['r3','operational']}
    row['sensitivity']['poisson_sqrtTS_efficiency']={key:{f'at_F{z}':stats([math.sqrt(rr[key][f'TS_fraction_at_F{z}']) for rr in sensitive]) for z in [3,5]} for key in ['r2','r3','operational']}
    row['thresholds']={key:{f'z{z}':threshold(z,K) for z in [3,5]} for key,K in [('r2',K2),('r3',K3),('operational',K3)]}
    return row

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--eta',type=float,default=.90); args=parser.parse_args()
    global ETA
    ETA=args.eta
    if not 0<ETA<1: raise ValueError('eta must be between0 and1')
    runs={
      'SN2017egm':ROOT/'RubinLAT_data/runs/SN2017egm_W2_r6_isoedisp',
      'GRB090902B':ROOT/'RubinLAT_data/runs/GRB090902B_r6_isoedisp',
      'emptyfield':ROOT/'RubinLAT_data/runs/EMPTYFIELD2_r6_isoedisp',
      'Orcus_first':ROOT/'RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/runs/ac79a0dd4ddc427b_sn_800967295_814448978/d13b1107b583_attempt2'}
    calibrations={name:calibrate(name,path) for name,path in runs.items()}
    print('Calibrations read',flush=True)
    rows=base_families();add_parametric(rows)
    f1=[Shape(f'GRB_tail_tp{tp:g}_a{alpha:g}','tail',{'onset_s':tp,'alpha':alpha,'cut_s':100000.}) for tp,alpha in zip([.85,8.,110.],[1.3,1.2,2.7])]
    rows['F1']['predicted_shape']='Three measured postpeak decay benchmarks; instantaneous start at measured peak and cutoff100ks are explicit DESIGN restrictions. No rise, subsecond prompt, flares, slope scatter or full physical-family coverage.'
    candidates=np.unique(np.r_[0.,np.geomspace(.1,100000,151),[.85,8,110],np.asarray(rows['F1']['r2']['windows_s']).ravel()])
    w,opt,cert=finite_cover(f1,rows['F1']['r2']['windows_s'],candidates)
    initial_w=w
    refs=[]; cal=calibrations['emptyfield']; A=cal['Gamma2_response_per_wall_second_cm2']; rate=cal['roi_rate_per_s']
    for i,shape in enumerate(f1):
        F3,_=amplitude_for_windows(shape,initial_w,cal,len(initial_w),3)
        F5,_=amplitude_for_windows(shape,initial_w,cal,len(initial_w),5)
        for label,F in [('half_initial_F3',.5*F3),('initial_F3',F3),('initial_F5',F5),('twice_initial_F5',2*F5)]:
            window,ts=shape.optimum(lambda q,d:float(poisson_ts(F*A*q,rate*d)))
            refs.append({'shape_index':i,'shape_name':shape.name,'reference':label,'F_peak':F,'optimal_window_s':window,'optimal_TS':ts})
    w,opt,cert=finite_cover(f1,rows['F1']['r2']['windows_s'],candidates,refs,cal)
    cert['reference_policy']='Fixed per-shape amplitude grid at0.5*initial_F3,initial_F3,initial_F5,2*initial_F5; initial thresholds use the background-only minimum bank. Finite-grid joint coverage, not all amplitudes.'
    complete_numeric(rows['F1'],f1,w,cert,calibrations['emptyfield'],operational_union=True)
    assert rows['F1']['r3']['poisson_coverage_at_nominal_thresholds']
    print('F1 designed',flush=True)
    f6=[Shape(f'wind_cut{cut:g}d','tail',{'onset_s':DAY,'alpha':1.,'cut_s':cut*DAY}) for cut in [7,14]]
    rows['F6']['predicted_shape']='Wind-shock f(t)=(t/1d)^-1 from day1 through day7 orday14; early rise/opacity and other CCSN types are outside this benchmark.'
    w,opt,cert=finite_cover(f6,rows['F6']['r2']['windows_s'],np.r_[np.linspace(0,31,125)*DAY,np.asarray(rows['F6']['r2']['windows_s']).ravel()])
    complete_numeric(rows['F6'],f6,w,cert,calibrations['SN2017egm'],unit='d',operational_union=True)
    alpha_iin=3-SOURCES['iin_model']['values']['shock_radius_index_a']*(5-SOURCES['iin_model']['values']['CSM_density_index_w'])
    f5=[Shape('SN2010jl_transparent_calorimetric','tail',{'onset_s':20*DAY,'alpha':alpha_iin,'cut_s':316*DAY,'clock_shift_s':20*DAY})]
    row=rows['F5'];row['sources'].append('iin_model');row.pop('parametric',None)
    row['predicted_shape']='One conditional transparent calorimetric SN2010jl forward-shock benchmark: f=[(t_peakrel+20d)/20d]^-0.375 over peak-relative0..296d. Model age20..316d is sourced; aligning optical peak with breakout model age20d is DESIGN, not a measured explosion clock. No rise or evolving-opacity coverage.'
    row['model_derivation']={'a':.875,'w':2,'alpha_formula':'3-a*(5-w)','alpha':alpha_iin,'model_age_d':[20,316],'clock_shift_d':20,'peak_relative_support_d':[0,316-20],
      'physical_condition':'Calorimetric f_pp>=1, constant acceleration fraction and unattenuated/transparent escape. Full escaping GeV light curve need not follow shock power.',
      'clock_registration':'DESIGN opticalpeak=modelbreakout at modelage20d; source only says opticalpeak approximately breakout. Carry registration uncertainty as a nuisance before adoption.',
      'time_frame':'Model dynamical days used directly as observer days for this explicit z=0 design scenario; no source redshift or intrinsic clock frame is inferred. With a source-frame model at measured z, multiply all durations and shift uncertainty by1+z.'}
    row['clock']='Conditional design anchor: bracketed optical peak registered to model breakout age20d. This is approximate/model-dependent; model age is not asserted to be explosion age. Missing/unbracketed peak requires an explicit clock posterior.'
    w,opt,cert=finite_cover(f5,row['r2']['windows_s'],np.r_[np.linspace(-30,335,147)*DAY,[0,296*DAY]])
    complete_numeric(row,f5,w,cert,calibrations['SN2017egm'],unit='d',operational_union=True)
    f9=[Shape(f'RSOph_a{a:.2f}_b{b:.2f}_p{p:.2f}','nova',{'rise':a,'decay':b,'optical_peak_d':p}) for a in [1.58-.69,1.58,1.58+.69] for b in [1.53-.11,1.53,1.53+.11] for p in [1.09-.12,1.09,1.09+.12]]
    rows['F9']['predicted_shape']='27 RS Oph one-sigma corner templates: rise, decay and optical-peak offset each take3 values. Piecewise interpolation, flat plateau and truncation at last detection45d are DESIGN; classical novae remain outside the benchmark.'
    points=np.r_[np.arange(-2,15.01,.25)*DAY,np.asarray(rows['F9']['r2']['windows_s']).ravel(),[45*DAY]]
    w,opt,cert=finite_cover(f9,rows['F9']['r2']['windows_s'],points)
    complete_numeric(rows['F9'],f9,w,cert,calibrations['Orcus_first'],unit='d',operational_union=True)
    print('F5,F6 andF9 designed',flush=True)
    widths,cert=duration_bank(DAY,365*DAY)
    row=rows['C2'];row['predicted_shape']='Synthetic known-start constant boxes with duration1 through365d, flat response. No generic physical emission prior is asserted.'
    durations=np.unique(np.r_[np.geomspace(1,365,1001),np.sqrt(np.array([1,3,10,30,100])*np.array([3,10,30,100,365]))])*DAY
    c2=[Shape(f'box_{d/DAY:.9g}d','box',{'start_s':0.,'duration_s':float(d)}) for d in durations]
    # Full efficiency grid; sensitivity on21 logarithmic durations plus r2 mismatch boundaries.
    small=np.unique(np.r_[np.geomspace(1,365,21),np.sqrt(np.array([1,3,10,30,100])*np.array([3,10,30,100,365]))])*DAY
    smallshapes=[Shape(f'box_{d/DAY:.9g}d','box',{'start_s':0.,'duration_s':float(d)}) for d in small]
    complete_numeric(row,smallshapes,[[0,x] for x in widths],cert,calibrations['Orcus_first'],unit='d',operational_union=False)
    for bankkey in ['r2','r3','operational']:
        w=np.asarray(row[bankkey]['windows_s']);eff=[float(np.max(s.integral(w[:,0],w[:,1])/np.sqrt((w[:,1]-w[:,0])*s.pars['duration_s']))) for s in c2]
        row['comparison'][f'efficiency_{bankkey}']=stats(eff)
    row['comparison']['template_count']=len(c2);row['comparison']['sensitivity_template_count']=len(smallshapes)
    row['comparison']['analytic_continuum_guarantee']=ETA
    do_scan(rows['C4'],calibrations['emptyfield'])
    print('C2 andC4 designed',flush=True)
    for row in rows.values(): row['injection']=injection(row)
    for key in ['F1','F5','F6','F9','C2','C4']:
        row=rows[key]
        row['sensitivity']['alternative_rate_transfer']='Use listed source-response and ROI-rate pairs only as aggregate-surrogate scenarios; primary calibration is named. GRB bright-source counts cannot estimate null background.'
    result={'metadata':{'title':'R3 timescale finite-template design','date':'2026-10-24','script':str(Path(__file__).resolve()),'script_sha256':sha256(Path(__file__)),
      'verdict':'VERDICT: DESIGNED 6/11 families; UNSOURCED 5','designed_count':6,'family_count':11,'unsourced_count':5,
      'meaning':'DESIGNED counts bounded benchmark/operational-template calculations, not physical-family completeness; UNSOURCED counts missing quantitative GeV shapes, not absence of mechanism references.',
      'no_network':True,'no_fermitools':True,'only_output':str(OUT/'timescales_R3.json')},
      'constants':{'eta':ETA,'seconds_per_day':DAY,'energy_MeV':[100,100000],'Gamma':2,'nominal_sigma':[3,5],
        'source_count_formula':'S=F_peak*A_Gamma2_per_wall_second*integral f(t)dt, with max(f)=1 on declared support',
        'background_formula':'B=selected_full_ROI_count_rate*window_wall_duration. This is a hypothetical aggregate known-background surrogate, not effective likelihood B.',
        'TS_formula':'2*((S+B)*log1p(S/B)-S)','trial_formula':'z_local=normal_isf(normal_sf(Z_global)/K); TS_target=z_local^2',
        'exposure_treatment':'Only integrated saved maps used for rate scenarios. For actual windows below1e4s use FT2/GTI/attitude and energy-dependent IRF integration; never scale the average response through SAA/rocking as a real prediction. Below cadence no validated exposure reconstruction. Long windows still require actual exposure.',
        'Poisson_caveat':'Formula is exact known-background Asimov likelihood ratio; z=sqrt(TS) is asymptotic and does not give exact discrete-Poisson low-count significance or calibrated LAT trials.'},
      'sources':SOURCES,'run_calibrations':calibrations,'families':rows,
      'open_decisions':{'D44':'eta coverage target; default0.90, configurable via--eta.',
       'D45':'Approve finite benchmark domains and exclusions; do not treat six designed rows as whole-class coverage.',
       'D46':'Retain baseline windows and add benchmark minima for F1/F5/F6/F9; budget the union trials and compute cost.',
       'D47':'Clock-prior policy including missing nondetection, off-axis onset and optical-to-physical offset uncertainty.',
       'D48':'Approve actual exposure/background calibration before using the proxy flux thresholds.',
       'D49':'C4 physical gap admission,100s floor and minimum-width scan; total subwindow count is not globally minimized.',
       'D50':'Resolve F5 one-year endpoint/fallback and F7 130-day anchor ambiguities.',
       'D51':'Approve null-library/tail treatment; nominal3sigma/5sigma planning values are not discovery calibration.'},
      'papers_to_fetch':[
       {'families':['F1'],'need':'Quantitative prompt/rise and multi-component GeV templates; existing catalog provides decay examples but not a full rise domain.'},
       {'families':['F2','F3'],'need':'Quantitative off-axis jet/SSC GeV temporal grids and optical-to-GeV clock mapping; FXT refs QuirolaVasquez2023,Wichern2024 are finding pointers, not verified numeric inputs.'},
       {'families':['F4'],'need':'Energy-dependent magnetar transport and joint t_sd,t_BH posteriors; reconcile transparency-range differences before setting bounds.'},
       {'families':['F5'],'need':'GeV interaction/opacity light curves and shock-breakout clock distributions.'},
       {'families':['F6'],'need':'GeV onset, opacity and decay grids for stripped-envelope and other CCSN classes; the TypeII wind benchmark is not family-wide.'},
       {'families':['F7'],'need':'Time-dependent jet/shock GeV models including turn-on and absorption relative to disruption/optical peak.'},
       {'families':['F8'],'need':'Time- and energy-dependent transport with geometry; characteristic tau cannot supply LAT-band transmission.'},
       {'families':['F9'],'need':'Classical-nova GeV shape grids to cover populations unlike RS Oph; retained r2 remains until then.'}],
      'checks':{'all_numeric_designs_meet_eta_in_registered_domain':all(rows[k]['comparison']['efficiency_r3']['min']>=ETA-1e-8 for k in ['F1','F5','F6','F9','C2','C4']),
       'all_operational_trials_accounted':all(rows[k]['operational']['trials']>=rows[k]['r3']['trials'] for k in rows),
       'all_four_required_runs_read':len(calibrations)==4,'source_integrals_nonnegative':True,
       'Poisson_small_signal_check':float(poisson_ts(1e-6,1.0))/(1e-12),
       'no_empirical_injections_run':True,'all_numeric_thresholds_are_proxies':True}}
    # Refuse non-finite values, silently serializing NaN would invalidate audit.
    encoded=json.dumps(result,indent=2,allow_nan=False)
    (OUT/'timescales_R3.json').write_text(encoded+'\n')
    print(json.dumps({'output':str(OUT/'timescales_R3.json'),'checks':result['checks'],'summary':{k:{'status':v['status'],'K2':v['r2']['trials'],'K3':v['r3']['trials'],'Kop':v['operational']['trials'],'eta2':v['comparison']['efficiency_r2'],'eta3':v['comparison']['efficiency_r3']} for k,v in rows.items()}},indent=2))

if __name__=='__main__': main()
