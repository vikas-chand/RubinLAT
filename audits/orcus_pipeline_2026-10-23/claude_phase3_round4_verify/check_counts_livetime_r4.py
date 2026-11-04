"""Independent NumPy re-derivation of photon counts and in-view livetime for every round-4 R5 fit.

Photons and FT2 come from the original archive copies, not from acquisition or run-dir files. The documented
DATA_QUAL correction (one row, 1 -> 0) is applied only to fits whose gtselect input is the corrected acquisition.
In-view livetime follows the round-4 definition: good rows (DATA_QUAL>0, LAT_CONFIG==1, source < 65 deg
off-axis, and for roicut=yes the ROI-centre zenith <= zmax - rad), LIVETIME prorated over window ∩ FT1 GTIs.
"""
import json, sys
import numpy as np
from astropy.io import fits

prog, S, out = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(prog))
corr = None
corr_acq = None

def unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)

def sep(ra1, dec1, ra2, dec2):
    return np.degrees(np.arccos(np.clip((unit(ra1, dec1) * unit(ra2, dec2)).sum(-1), -1, 1)))

def merge(iv):
    iv = sorted(iv); o = []
    for s, e in iv:
        if o and s <= o[-1][1]: o[-1] = (o[-1][0], max(o[-1][1], e))
        else: o.append((s, e))
    return o

def intersect(a, b):
    o, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if hi > lo: o.append((lo, hi))
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return o

cache = {}
def load(event):
    if event in cache: return cache[event]
    dn = 'SN_field'
    ph = fits.open(f'{S}/archive/{dn}/ph_0000.fits', memmap=True); ft2 = fits.open(f'{S}/archive/{dn}/ft2.fits', memmap=True)
    ev, sc = ph[1].data, ft2[1].data
    e = dict(t=np.array(ev['TIME']), ra=np.array(ev['RA']), dec=np.array(ev['DEC']), en=np.array(ev['ENERGY']),
             z=np.array(ev['ZENITH_ANGLE']), ec=np.array(ev['EVENT_CLASS']), et=np.array(ev['EVENT_TYPE']))
    gti = merge(list(zip(ph['GTI'].data['START'], ph['GTI'].data['STOP'])))
    s = {k: np.array(sc[c]) for k, c in dict(start='START', stop='STOP', live='LIVETIME', dq='DATA_QUAL', cfg='LAT_CONFIG',
         zra='RA_ZENITH', zdec='DEC_ZENITH', sra='RA_SCZ', sdec='DEC_SCZ').items()}
    cache[event] = (e, gti, s); return cache[event]

rows, bad = [], 0
for m in d['measurements']:
    g = next(c['arguments'] for c in m['commands'] if c['tool'] == 'gtselect')
    mk = next(c['arguments'] for c in m['commands'] if c['tool'] == 'gtmktime')
    assert mk['filter'] == '(DATA_QUAL>0)&&(LAT_CONFIG==1)', mk
    acq = g['infile'].split('/r5_data/')[1].split('/adapter')[0]
    e, gti, s = load(m['event'])
    dq = s['dq'].copy(); corrected = acq == corr_acq
    if corrected:
        hit = (s['start'] <= corr['row_met']) & (s['stop'] > corr['row_met']); assert hit.sum() == 1; dq[hit] = corr['new']
    tmin, tmax, rad, zmax = g['tmin'], g['tmax'], g['rad'], g['zmax']
    good = (dq > 0) & (s['cfg'] == 1) & (sep(s['sra'], s['sdec'], g['ra'], g['dec']) < 65)
    if mk['roicut'] == 'yes': good &= sep(s['zra'], s['zdec'], g['ra'], g['dec']) <= zmax - rad
    iv = intersect(gti, [(tmin, tmax)])
    length = np.zeros(len(s['start']))
    for lo, hi in iv: length += np.clip(np.minimum(hi, s['stop']) - np.maximum(lo, s['start']), 0, None)
    live = float(np.sum(s['live'] * length / (s['stop'] - s['start']) * good))
    # photons: gtselect cuts, then gtmktime (GTI ∩ good rows passing the filter, ROI-limb cut when roicut=yes)
    fgood = (dq > 0) & (s['cfg'] == 1)
    if mk['roicut'] == 'yes': fgood &= sep(s['zra'], s['zdec'], g['ra'], g['dec']) + rad <= zmax
    final = intersect(iv, merge(list(zip(s['start'][fgood], s['stop'][fgood]))))
    bitc = 31 - int(np.log2(g['evclass']))
    sel = (e['t'] >= tmin) & (e['t'] <= tmax) & (e['en'] >= g['emin']) & (e['en'] <= g['emax'])
    sel &= (e['z'] <= zmax) & e['ec'][:, bitc] & (e['et'][:, 31] | e['et'][:, 30]) & (sep(e['ra'], e['dec'], g['ra'], g['dec']) <= rad)
    tt = e['t'][sel]; inside = np.zeros(len(tt), bool)
    for lo, hi in final: inside |= (tt >= lo) & (tt <= hi)
    n = int(inside.sum()); num = m['numbers']
    dn = (num.get('n_events') or 0) - n; dl = (num.get('livetime') or 0) - live
    flag = '' if dn == 0 and abs(dl) < 1.0 else '  <-- MISMATCH'; bad += bool(flag)
    rows.append(dict(event=m['event'], t_k=m['t_k'], role=m['role'], recipe=m['recipe'], corrected=corrected,
                     n_rep=num.get('n_events'), n_np=n, live_rep=num.get('livetime'), live_np=live,
                     ts=num.get('TS_g2'), qc=num.get('fit_qc_status'), roicut=mk['roicut']))
    print(f"{m['event'][:6]} {m['t_k']:>7} {m['role']:>3} {m['recipe']:>5} {str(num.get('fit_qc_status')):>4} "
          f"{'corr' if corrected else '    '} n {num.get('n_events')}/{n} live {num.get('livetime'):.3f}/{live:.3f}{flag}")
json.dump(rows, open(out, 'w'), indent=1)
print('mismatches', bad, 'of', len(rows))
