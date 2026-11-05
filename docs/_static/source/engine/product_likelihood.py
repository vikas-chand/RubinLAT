"""New phase-2 estimators. Legacy likelihood and profile conventions are untouched."""
from pathlib import Path
import json
import math
import numpy as np

MEV_ERG = 1.602176634e-6


def open_likelihood(wd, model='model.xml', emin=100., emax=1e5):
    wd = Path(wd)
    if (wd / 'ccube.fits').exists():
        from BinnedAnalysis import BinnedObs, BinnedAnalysis, BinnedConfig
        meta = json.loads((wd / 'prep_meta.json').read_text())
        obs = BinnedObs(srcMaps=str(wd/'srcmaps.fits'), expCube=str(wd/'ltcube.fits'),
                        binnedExpMap=str(wd/'bexpmap.fits'), irfs='P8R3_SOURCE_V3')
        like = BinnedAnalysis(obs, str(wd/model), optimizer='NewMinuit',
                              config=BinnedConfig(edisp_bins=int(meta['edisp_bins'])))
        # Select actual bin edges: setEnergyRange rounds arbitrary energies outward.
        edges = np.asarray(like.energies)
        indices = [int(np.argmin(abs(edges-e))) for e in (emin, emax)]
        if not all(np.isclose(edges[k], e, rtol=2e-5) for k,e in zip(indices,(emin,emax))):
            raise ValueError('Requested energies must match cached counts-cube edges')
        like.selectEbounds(*indices)
    else:
        from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
        obs = UnbinnedObs(str(wd/'diffrsp.fits'), str(wd/'ft2.fits'),
                          expMap=str(wd/'expmap.fits'), expCube=str(wd/'ltcube.fits'),
                          irfs='P8R3_SOURCE_V3')
        like = UnbinnedAnalysis(obs, str(wd/model), optimizer='NewMinuit')
        like.setEnergyRange(emin, emax)
    return like


def fit_quality(like, name, tol=1e-3):
    # Reuse the engine optimizer, but apply the product's explicitly requested
    # tolerance to its raw parameter records rather than changing the old helper.
    from engine.rubinlat_search import _fit_with_status
    rc, q = _fit_with_status(like, target=name, target_norm_lower_exempt=True)
    stuck = []
    for p in q['free_params']:
        lo = abs(p['value']-p['min']) <= tol*max(abs(p['min']),abs(p['value']),1e-30)
        hi = abs(p['value']-p['max']) <= tol*max(abs(p['max']),abs(p['value']),1e-30)
        p['at_bound'] = lo or hi
        if p['at_bound'] and not (p['source']==name and p['param']=='Prefactor' and lo and not hi):
            stuck.append(p['source']+':'+p['param'])
    opt=like.optObject
    flags=dict(user_valid=bool(opt.userIsValid()),has_covariance=bool(opt.userHasCovariance()),
               covariance_status=int(opt.userCovarianceStatus()),minimum_valid=bool(opt.minuitIsValid()),
               covariance_accurate=bool(opt.minuitIsAccurate()),edm=float(opt.userEdm()))
    valid=(flags['user_valid'] and flags['has_covariance'] and flags['minimum_valid']
           and flags['covariance_accurate'] and math.isfinite(flags['edm']))
    q.update(nuisance_at_bound=stuck, bound_tol_rel=tol,minuit=flags,
             status='PASS' if rc==0 and valid and not stuck and not q['bad_errors'] and q['covariance_available'] else 'FAIL')
    return rc, q


def profile_crossing(flux, loglike, peak, threshold=1.355, fit_status=None):
    """First downward crossing above the fitted/grid maximum; never an endpoint UL."""
    flux, loglike = np.asarray(flux), np.asarray(loglike)
    valid=np.isfinite(loglike)
    if fit_status is not None:valid &= np.asarray(fit_status)==0
    if not valid.any():return None,'FIT_FAILED'
    peak = max(float(peak), float(np.max(loglike[valid])))
    start = int(np.argmax(np.where(valid,loglike,-np.inf)))
    for k in range(start+1,len(flux)):
        # A failure after a converged crossing cannot affect that UL. A failure
        # on the path to the crossing prevents interpolation and is kept fatal.
        if not valid[k]:return None,'FIT_FAILED'
        y0,y1 = loglike[k-1]-peak, loglike[k]-peak
        if y0 >= -threshold and y1 < -threshold:
            frac = (-threshold-y0)/(y1-y0)
            return float(np.exp(np.log(flux[k-1])+frac*np.log(flux[k]/flux[k-1]))), 'ok'
    return None, 'NO_CROSSING'


def recover_profile(flux, loglike, codes, peak, best_flux, evaluate):
    """Retry failed fits needed for the UL, preserving the original attempts."""
    values=list(loglike);statuses=list(codes);attempts=[]
    if profile_crossing(flux,values,peak,fit_status=statuses)[1]=='ok':
        return values,statuses,attempts
    start=max(0,int(np.searchsorted(flux,best_flux,side='right'))-1)
    valid=[v for v,c in zip(values,statuses) if c==0 and math.isfinite(v)]
    reference=max([peak]+valid)
    stop=next((k for k in range(start,len(flux)) if statuses[k]==0
               and math.isfinite(values[k]) and values[k]<reference-1.355),len(flux)-1)
    for k in range(start,stop+1):
        if statuses[k]==0 and math.isfinite(values[k]):continue
        trace=dict(grid_index=k,original_status=statuses[k],original_loglike=values[k],attempts=[])
        for factor in (.5,2.):
            value,code=evaluate(float(flux[k]),factor)
            trace['attempts'].append(dict(nuisance_factor=factor,status=code,loglike=value))
            if code==0 and math.isfinite(value):
                values[k]=value;statuses[k]=code;break
        attempts.append(trace)
        if profile_crossing(flux,values,peak,fit_status=statuses)[1]=='ok':break
    return values,statuses,attempts


def fit_normalization(like,name):
    """Retry optimizer failures without changing freedoms, bounds or QC gates."""
    from LikelihoodState import LikelihoodState
    baseline=LikelihoodState(like);initial=float(like.normPar(name).getValue());attempts=[]
    starts=[(initial,1.),(.001,1.),(.01,1.),(.1,.5),(1.,2.),(10.,.5)]
    for value,factor in starts:
        baseline.restore()
        for source in like.sourceNames():
            p=like.normPar(source)
            if not p.isFree():continue
            lo,hi=map(float,p.getBounds())
            trial=value if source==name else float(p.getValue())*factor
            p.setValue(min(hi,max(lo,trial)));like.syncSrcParams(source)
        try:
            rc,q=fit_quality(like,name)
            attempts.append(dict(target_norm_start=value,nuisance_factor=factor,status=rc))
            # A converged fit with failed science QC is retained as failed QC;
            # retrying until a gate happens to pass would conceal a problem.
            if rc==0:return rc,q,attempts
        except RuntimeError as exc:
            attempts.append(dict(target_norm_start=value,nuisance_factor=factor,status=-1,error=str(exc)))
    baseline.restore()
    raise RuntimeError('Gamma=2 optimizer failed for all starts: '+json.dumps(attempts))


def fit_g2(like, name, *, emin=100., emax=1e5, out=None, free_index=True, limits=True):
    from LikelihoodState import LikelihoodState
    import pyLikelihood as pyLike
    spec = like.model[name].funcs['Spectrum']
    idx, norm = spec.getParam('Index'), spec.getParam('Prefactor')
    idx.setValue(-2.); idx.setFree(False)
    lo,hi = norm.getBounds(); norm.setBounds(0., hi); norm.setFree(True)
    like.syncSrcParams(name)
    rc,q,fit_starts = fit_normalization(like,name)
    state = LikelihoodState(like)
    peak = float(like.logLike.value())
    # Explicitly reoptimized, repeat the null evaluation, with state restored.
    raw = min(float(like.Ts(name,reoptimize=True)),float(like.Ts(name,reoptimize=True)))
    state.restore()
    if not math.isfinite(raw) or not math.isfinite(peak):raise RuntimeError('Non-finite Gamma=2 likelihood/TS')
    flux = float(like.flux(name,emin=emin,emax=emax))
    eflux = float(like.energyFlux(name,emin=emin,emax=emax))*MEV_ERG
    def err(energy=False):
        try:
            x = float(like.fluxError(name,emin=emin,emax=emax,energyFlux=energy))
            return x*(MEV_ERG if energy else 1.) if math.isfinite(x) else None
        except (RuntimeError,ValueError): return None
    result = dict(TS_raw=raw, TS_g2=max(0.,raw), ts_dof=1, TS_free=None,
                  photon_flux=flux, photon_flux_err=err(), energy_flux=eflux,
                  energy_flux_err=err(True), npred=float(like.NpredValue(name)),
                  gamma=2., gamma_err=0., gamma_fixed=True, fit_status=rc, fit_qc=q,
                  fit_qc_status=q['status'],
                  normalization_fit_starts=fit_starts,
                  emin_mev=emin, emax_mev=emax, ul95_profile=None, ul95_bayesian=None,
                  ul_reference_gamma=2., ul_cl=.95)
    if out:
        like.writeXml(str(Path(out)/'model_g2.xml'))
    if limits:
        grid=np.logspace(-11,-3,80)
        vals=[]; codes=[]
        norm0=float(norm.value()); flux0=flux
        # Integral PL conversion remains finite even when the best norm is zero.
        if flux0 <= 0 or norm0 <= 0:
            norm.setValue(1.); like.syncSrcParams(name)
            flux0=float(like.flux(name,emin=emin,emax=emax)); norm0=1.
        factor=flux0/norm0
        def evaluate(f,nuisance_factor=1.):
            state.restore()
            norm=like.model[name].funcs['Spectrum'].getParam('Prefactor')
            norm.setBounds(0.,max(float(hi),float(f/factor)*1.01))
            norm.setValue(float(f/factor)); norm.setFree(False); like.syncSrcParams(name)
            if nuisance_factor!=1.:
                for source in like.sourceNames():
                    if source==name:continue
                    par=like.normPar(source)
                    if not par.isFree():continue
                    low,high=par.getBounds()
                    par.setValue(min(high,max(low,par.getValue()*nuisance_factor)))
                    like.syncSrcParams(source)
            if like.nFreeParams():
                opt=pyLike.NewMinuit(like.logLike)
                try:
                    like.fit(verbosity=0,covar=False,optObject=opt)
                    code=int(opt.getRetCode())
                except RuntimeError:
                    code=-1
            else: code=0
            value=float(like.logLike.value())
            return value,code if math.isfinite(value) else -1
        for f in grid:
            value,code=evaluate(f);vals.append(value);codes.append(code)
        vals,codes,retries=recover_profile(grid,vals,codes,peak,flux,evaluate)
        state.restore()
        raw_after=float(like.Ts(name,reoptimize=True)); state.restore()
        ul,status=profile_crossing(grid,vals,peak,fit_status=codes)
        result.update(ul95_profile=ul,profile_status=status,profile_flux=grid.tolist(),
                      profile_loglike=vals,profile_fit_status=codes,TS_raw_after_scan=raw_after,
                      profile_peak_delta=max(vals)-peak,profile_peak_loglike=peak,
                      profile_retry_attempts=retries,
                      profile_grid_status='FAILED_POINTS' if any(c!=0 for c in codes) else 'COMPLETE',
                      profile_failed_indices=[i for i,c in enumerate(codes) if c!=0])
        try:
            import IntegralUpperLimit
            ulb,diag=IntegralUpperLimit.calc_int(like,name,cl=.95,emin=emin,emax=emax)
            valid=(math.isfinite(ulb) and ulb>0 and diag.get('peak_fitstatus')==0
                   and math.isclose(diag.get('ul_frac',-1),.95)
                   and math.isclose(diag.get('flux_emin',-1),emin)
                   and math.isclose(diag.get('flux_emax',-1),emax)
                   and math.isclose(diag.get('ul_flux',-1),ulb,rel_tol=1e-6))
            result.update(ul95_bayesian=float(ulb) if valid else None,
                          bayesian_status='ok' if valid else 'INVALID_DIAGNOSTICS',
                          bayesian_diagnostics={k:v for k,v in diag.items() if isinstance(v,(float,int,str,bool))})
        except Exception as exc:
            result.update(bayesian_status='failed: '+str(exc))
        finally: state.restore()
        # Exact energy/photon ratio for fixed Gamma=2 in this band.
        conv=MEV_ERG*math.log(emax/emin)/(1/emin-1/emax)
        result.update(energy_ul95_profile=None if ul is None else ul*conv,
                      energy_ul95_bayesian=None if result['ul95_bayesian'] is None else result['ul95_bayesian']*conv)
    if free_index and result['TS_g2']>=9:
        best=None;attempts=[]
        for gamma_start in (-2.,-3.,-4.):
            state.restore()
            idx=like.model[name].funcs['Spectrum'].getParam('Index')
            idx.setBounds(-5.,-1.);idx.setValue(gamma_start);idx.setFree(True);like.syncSrcParams(name)
            try:frc,fq=fit_quality(like,name)
            except RuntimeError as exc:
                attempts.append(dict(index_start=gamma_start,fit_status=-1,error=str(exc)));continue
            loglike=float(like.logLike.value())
            attempts.append(dict(index_start=gamma_start,loglike=loglike,fit_status=frc))
            if frc==0 and (best is None or loglike>best[0]):
                best=(loglike,frc,fq,LikelihoodState(like))
        if best is None:
            result.update(free_fit_status=-1,free_fit_qc={'status':'FAIL','reason':'No converged start'},free_fit_starts=attempts)
        else:
            _,frc,fq,beststate=best;beststate.restore()
            free_raw=float(like.Ts(name,reoptimize=True));beststate.restore()
            idx=like.model[name].funcs['Spectrum'].getParam('Index')
            result.update(TS_free_raw=free_raw,free_fit_status=frc,free_fit_qc=fq,free_fit_starts=attempts,
                          gamma=-float(idx.value()),gamma_err=float(idx.error()),gamma_fixed=False)
            result['TS_free']=max(0.,result['TS_free_raw'])
            if out: like.writeXml(str(Path(out)/'model_free.xml'))
        state.restore()
    result['display']='QC_FAIL' if q['status']!='PASS' else ('flux' if result['TS_g2']>=4 else 'UL95')
    return result
