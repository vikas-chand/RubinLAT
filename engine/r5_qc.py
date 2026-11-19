"""PI P6: rescore saved fit parameters without changing the likelihood kernel."""
import copy
import math


def rescore(qc, target, *, sigma=1., relative=.001):
    q=copy.deepcopy(qc)
    stuck=[]
    for p in q.get('free_params',[]):
        value=float(p['value']); rules=[]
        error=p.get('error')
        reliable=isinstance(error,(int,float)) and math.isfinite(error) and error>0
        for side,key in (('lower','min'),('upper','max')):
            bound=float(p[key])
            if not math.isfinite(bound): continue
            distance=abs(value-bound)
            if distance<=relative*max(abs(bound),abs(value),1e-30):rules.append(side+'_relative')
            if reliable and distance<=sigma*error:rules.append(side+'_1sigma')
        # Unknown uncertainty cannot establish separation from either finite limit.
        if not reliable and any(math.isfinite(float(p[k])) for k in ('min','max')):
            rules.append('error_unreliable')
        exempt=(p['source']==target and p['param']=='Prefactor' and bool(rules)
                and all(rule.startswith('lower_') for rule in rules))
        p.update(at_bound=bool(rules),at_bound_rules=rules,bound_exempt=exempt)
        if rules and not exempt:stuck.append(p['source']+':'+p['param'])
    q.update(nuisance_at_bound=stuck,bound_tol_rel=relative,bound_sigma=sigma,
             bound_error_policy='fail closed for missing, nonfinite or nonpositive error; cannot establish distance from limits')
    if stuck:q['status']='FAIL'
    return q


def apply(numbers,target,settings):
    """Both fixed-index and free-index QC, for every R5 recipe."""
    for key in ('fit_qc','free_fit_qc'):
        if key in numbers:
            numbers[key]=rescore(numbers[key],target,sigma=settings['qc_bound_sigma'],relative=settings['qc_bound_tol_rel'])
    if 'fit_qc' in numbers:numbers['fit_qc_status']=numbers['fit_qc']['status']
    if numbers.get('fit_qc',{}).get('status')=='FAIL':numbers.update(outcome='fit_failed',display='QC_FAIL')
    return numbers


def apply_tree(value,target,settings):
    """R5 deep products carry the same gate in every saved band-fit record."""
    if isinstance(value,list):
        for row in value:apply_tree(row,target,settings)
    elif isinstance(value,dict):
        if 'fit_qc' in value or 'free_fit_qc' in value:apply(value,target,settings)
        for key,child in value.items():
            if key not in ('fit_qc','free_fit_qc'):apply_tree(child,target,settings)
    return value
