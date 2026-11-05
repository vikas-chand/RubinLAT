"""Protected R5 ladder, admission, planning and compute policy (brief v2)."""
from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import math
import os
import re
from engine.fetch import mjd_to_met, met_to_mjd
from engine.product_store import digest
from engine.profiles import PROFILE_GRB_R3, PROFILE_SN_R3

DAY = 86400
DECADE_MARKS = (10000, 100000, 864000, 10000000, 100000000)  # DESIGN, B3
POLICIES = {'unmapped stream': 'hold', 'unmapped class': 'hold', 'no_bracket': 'hold',
            'sun_flag_deg':25., 'sun_cut_deg':25., 'moon_flag_deg':15.}
POLICY_OPTIONS = ('hold', '10 d floor', '365 d generic ladder')
CLASS_TABLE = {
    'F1': dict(label='GRB', t_stop_s=864000, spec_line=229),
    'F2': dict(label='FXT', t_stop_s=864000, spec_line=230),
    'F3': dict(label='afterglow/orphan', t_stop_s=1000000, spec_line=231),
    'F4': dict(label='SLSN', t_stop_s=31536000, spec_line=232),
    'F5': dict(label='IIn', t_stop_s=31536000, spec_line=233, clock='t_fd; peak-30d unresolved'),
    'F6': dict(label='CCSN', t_stop_s=2678400, spec_line=234),
    'F7': dict(label='TDE', t_stop_s=11232000, spec_line=235, pending='D50'),
    'F8': dict(label='LFBOT', t_stop_s=69811200, spec_line=236, pending='missing peak/label clock'),
    'F9': dict(label='nova', t_stop_s=3024000, spec_line=237, pending='missing t_peak'),
}


def ladder(t_stop_s):
    if not math.isfinite(t_stop_s) or int(t_stop_s) != t_stop_s or t_stop_s <= 0:
        raise ValueError('t_stop must be a positive integer second')
    stop = int(t_stop_s)
    grid = [*range(1000, 10001, 1000), *range(20000, 100001, 10000),
            *range(200000, 800001, 100000), 864000,
            *range(1000000, min(stop, 10000000)+1, 1000000),
            *range(20000000, stop+1, 10000000)]
    return sorted(set(t for t in grid if t <= stop) | {stop})


def finite(value):
    try: return float(value) if math.isfinite(float(value)) else None
    except (TypeError, ValueError): return None


def optical_bracket(points, t_fd=None):
    detections = [p for p in points if finite(p.get('mjd')) is not None and finite(p.get('mag')) is not None]
    if not detections: return dict(status='NO_BRACKET', delta_s=None)
    first = min(detections, key=lambda p: float(p['mjd']))
    if t_fd is not None and abs(float(first['mjd'])-t_fd) > 1e-8:
        return dict(status='NO_BRACKET', delta_s=None, reason='first detection mismatch')
    qualified = [p for p in points if p.get('mag') is None and finite(p.get('mjd')) is not None
                 and float(p['mjd']) < float(first['mjd']) and first.get('filter') is not None
                 and p.get('filter') == first['filter'] and finite(p.get('limiting_mag')) is not None
                 and float(p['limiting_mag']) >= float(first['mag'])]
    if not qualified: return dict(status='NO_BRACKET', delta_s=None, first_detection=first)
    last = max(qualified, key=lambda p: float(p['mjd']))
    return dict(status='ok', delta_s=(float(first['mjd'])-float(last['mjd']))*DAY,
                first_detection=first, last_nondetection=last)


def merge_for_bracket(checkpoints, delta_s, optical=True):
    if not optical: return dict(checkpoints=list(checkpoints), merge_map={}, status='ok')
    if delta_s is None: return dict(checkpoints=[], merge_map={}, status='NO_BRACKET')
    if delta_s < 0: raise ValueError('Negative optical bracket')
    kept = [t for t in checkpoints if t >= delta_s or math.isclose(t,delta_s,rel_tol=0,abs_tol=1e-6)]
    return dict(checkpoints=kept, merge_map={str(t): (kept[0] if kept else None)
                for t in checkpoints if t not in kept}, status='ok' if kept else 'bracket_beyond_stop')


def class_row(target):
    t = asdict(target) if is_dataclass(target) else target
    meta = t.get('meta') or {}
    if meta.get('kind') == 'gcn':
        streams = meta.get('streams', [])
        kinds = set(meta.get('trigger_streams', []))
        if 'WXT' in kinds or any(str(s).upper() == 'WXT' for s in streams): key = 'F2'
        elif kinds & {'GBM', 'Swift', 'SVOM'}: key = 'F1'
        else: return dict(hold='unmapped stream')
    else:
        from engine.product_science import is_ccsn
        entries=t.get('classifications') or [{'classification':x} for x in str(t.get('classification') or '').split(';')]
        labels={str(e.get('classification','') if isinstance(e,dict) else e).strip() for e in entries}
        families=set()
        for label in labels:
            if re.search(r'afterglow|orphan',label,re.I): families.add('F3')
            elif re.search(r'slsn',label,re.I): families.add('F4')
            elif re.sub(r'[^a-z0-9]','',label.lower()) in ('iin','sniin'): families.add('F5')
            elif re.search(r'\btde\b',label,re.I): families.add('F7')
            elif re.search(r'\blfbot\b|\bfbot\b',label,re.I): families.add('F8')
            elif re.search(r'\bnova\b',label,re.I): families.add('F9')
            elif is_ccsn(label): families.add('F6')
            # Unrecognized labels do not conflict with one supported family.
        if re.search(r'afterglow|orphan',' '.join(map(str,meta.get('tags',[]))),re.I): families.add('F3')
        if len(families)>1: return dict(hold='classification_conflict',families=sorted(families))
        if not families: return dict(hold='unmapped class')
        key=families.pop()
    return dict(family=key, **CLASS_TABLE[key])


def recipe(duration, policies=None):
    short = duration <= 100000
    medium = 100000 < duration <= 2592000
    p = json.loads(json.dumps(PROFILE_GRB_R3 if short else PROFILE_SN_R3))
    effective = {**POLICIES, **(policies or {})}
    if not valid_policies(effective): raise ValueError('Unknown R5 policy')
    p.update(sun_flag_deg=effective['sun_flag_deg'],moon_flag_deg=effective['moon_flag_deg'],
             sun_cut_deg=effective['sun_cut_deg'] if not short else None)
    p.update(qc_bound_sigma=1.,qc_bound_tol_rel=.001,neighbour_check=(None if short else dict(
        radius_deg=5.,aperture_deg=1.,emin_mev=1000.,sigma=3.,subpixels=9,method='poisson_exact_v1')))
    if medium:
        p.update(release='SN-r3-frozen', gal_norm=1.0, iso_norm=1.0,
                 free_radius_deg=0.0, free_sources=[])
        return dict(name='MEDIUM', release=p['release'], settings=p,
                    validation='NOT_VALIDATED: frozen-nuisance recipe (PI 2026-10-26); no reference reproduction')
    why = ('SHORT >1300 s; GRB-r3 has no 4FGL field sources' if short and duration > 1300 else
           ('LONG reproduction failed (spec:368,753)' if not short else None))
    return dict(name='SHORT' if short else 'LONG', release=p['release'], settings=p,
                validation='NOT_VALIDATED: '+why if why else 'GRB-r3 reference duration domain')


def valid_policies(values):
    return isinstance(values,dict) and not set(values)-set(POLICIES) and all(
        (isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) and 0<=v<=180)
        if k in ('sun_flag_deg','sun_cut_deg','moon_flag_deg') else v in POLICY_OPTIONS for k,v in values.items())


def anchor_for(target, snapshot_sha, policies=None):
    t = asdict(target) if is_dataclass(target) else target
    meta = t.get('meta') or {}; policies = {**POLICIES, **(policies or {})}
    if not valid_policies(policies): raise ValueError('Unknown R5 policy')
    cls = class_row(t); holds = []
    if cls.get('hold'): holds.append(cls['hold'])
    if cls.get('pending'): holds.append(cls['pending'])
    optical = meta.get('kind') == 'source'
    bracket = optical_bracket(meta.get('photometry', []), t.get('t0_mjd')) if optical else dict(status='ok', delta_s=0)
    if optical and bracket['delta_s'] is None: holds.append('no_bracket')
    hard = [h for h in holds if policies.get(h, 'hold') == 'hold']
    if meta.get('t0_conflict'): hard.append('t0_conflict')
    if meta.get('t0_status') == 'pending': hard.append('trigger detail pending')
    if t.get('t0_mjd') is None: hard.append('missing T0')
    if hard: return dict(hold='; '.join(hard), hold_reasons=holds, class_row=cls, bracket=bracket)
    stop = cls.get('t_stop_s', 864000)
    for hold in holds:
        stop = max(stop, 31536000 if policies[hold] == '365 d generic ladder' else 864000)
    grid = ladder(stop)
    # Explicit policy opt-in admits an unknown bracket without inventing a measurement.
    merged = merge_for_bracket(grid, bracket['delta_s'], optical and bracket['delta_s'] is not None)
    if merged['status']=='bracket_beyond_stop':
        return dict(hold='bracket_exceeds_horizon',hold_reasons=['bracket_exceeds_horizon'],class_row=cls,bracket=bracket)
    t0 = meta.get('t0_met')
    if t0 is None: t0 = mjd_to_met(t['t0_mjd'], t.get('epoch_scale') or 'utc')
    return dict(t0_met=t0, t0_source=meta.get('t0_source', 'first_detection'),
                t0_precision_s=meta.get('t0_precision_s'), ra=t['ra'], dec=t['dec'],
                class_row=cls, bracket=bracket, delta_s=bracket['delta_s'], t_stop_s=stop,
                ladder=grid, **merged, input_snapshot_sha256=snapshot_sha,
                kind=meta.get('kind', 'source'), policy={h:policies[h] for h in holds if h in policies}, hold_reasons=holds)


def checkpoint_plan(anchor, tk, previous, revision, policies=None):
    plans = {}
    for role, left in (('cum', 0), ('bin', previous)):
        r = recipe(tk-left)
        if policies is not None:
            effective={**POLICIES,**policies}
            if not valid_policies(effective): raise ValueError('Unknown R5 policy')
            r['settings'].update(sun_flag_deg=effective['sun_flag_deg'],moon_flag_deg=effective['moon_flag_deg'],
                                 sun_cut_deg=effective['sun_cut_deg'] if r['name'] in ('MEDIUM','LONG') else None)
        plans[role] = dict(met_start=anchor['t0_met']+left, met_stop=anchor['t0_met']+tk,
                           duration_s=tk-left, recipe=r, radius_deg=r['settings']['select_radius_deg'])
    plan = dict(anchor_revision=revision, t_k=tk, t0_met=anchor['t0_met'], ra=anchor['ra'], dec=anchor['dec'],
                windows=plans, radius_deg=max(recipe(anchor['t_stop_s'])['settings']['select_radius_deg'],12.),
                emin=100., emax=1e5, window_label=f'r5:{tk}')
    plan['anchor'] = dict(anchor)
    plan['fingerprint'] = digest(plan)
    return plan


def deep_due(tk, stop, current_trigger, first_trigger_tk):
    return bool(current_trigger or (first_trigger_tk is not None and tk>first_trigger_tk and (tk in DECADE_MARKS or tk == stop)))


def position_due(tk, stop, role, numbers=None, *, first_trigger_tk=None):
    """Separate map cadence; never enters a measurement plan or recipe."""
    from engine.r5_render import flux_point
    if role=='bin': return flux_point(numbers or {})
    if role!='cum': raise ValueError('Unknown POSITION window role: '+role)
    return bool(tk<=stop and (tk in DECADE_MARKS or tk==stop or tk==first_trigger_tk))


def compute_trigger(results, coincidence=False):
    return bool(coincidence or any((r.get('TS_g2') or 0) >= 9 and r.get('fit_qc', {}).get('status') == 'PASS'
                                   for r in results))


def wall_from_met(met):
    from astropy.time import Time
    return float(Time(met_to_mjd(met), format='mjd', scale='utc').unix)


def met_from_wall(wall):
    from astropy.time import Time
    return mjd_to_met(float(Time(wall, format='unix', scale='utc').mjd))


def cost_model(path=None):
    measured=Path(__file__).resolve().parents[1]/'audits/orcus_pipeline_2026-10-23/phase3_costs.json'
    if path is None and measured.exists():
        record=json.loads(measured.read_text())
        if record.get('measured_cost_model'):
            model=dict(record['measured_cost_model'])
            note=record.get('cost_model_note','Measured prep+fit and image means; excludes optional deep products, transfers and future refits')
            if 'MEDIUM' not in model:
                model['MEDIUM']=model['LONG']
                note+='; MEDIUM provisionally estimated from LONG until C4 measurements exist'
            return dict(model,source=str(measured),caveat=note)
    path = Path(path or Path(__file__).resolve().parents[1]/'audits/orcus_pipeline_2026-10-23/phase2_costs.json')
    rows = json.loads(path.read_text())['measurements']
    long = [r['wall_seconds'] for r in rows if r['product']=='LIGHTCURVE' and r['phase']=='initial_full']
    images = [r['wall_seconds'] for r in rows if r['product']=='IMAGE']
    return dict(SHORT=119.76, MEDIUM=max(long)/3, LONG=max(long)/3, IMAGE=max(images),
                source=str(path), caveat='MEDIUM and LONG estimated from fresh 3-bin phase-2 preparation; excludes optional deep work and changed-input refits')


def plan_cost(plan, model=None):
    m = model or cost_model()
    return (sum(m[w['recipe']['name']] for w in plan['windows'].values())+m['IMAGE'])/3600
