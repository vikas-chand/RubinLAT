"""Independent NumPy re-derivation of C5 photon counts and in-view livetime (round 5).

Photons and GTIs come from the native GRB archive copy. FT2 for "before" fits is the native archive FT2; for fits
whose gtselect input is the corrected acquisition, the corrected delivery's FT2 is diffed row-by-row against the
archive (every column, inside the GRB span) and the differing rows are reported, then that FT2 is used.
In-view livetime: good rows (DATA_QUAL>0, LAT_CONFIG==1, source < 65 deg off-axis, ROI-centre zenith <= zmax-rad
for roicut=yes), LIVETIME prorated over window ∩ FT1 GTIs. Also checks the planted row's theta/zenith/LIVETIME.
"""
import json, sys
import numpy as np
from astropy.io import fits

prog, R, out = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(prog)); S = R + '/science'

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
def sc(path):
    t = fits.open(path, memmap=False)['SC_DATA'].data
    return {c: np.array(t[c]) for c in t.names if t[c].ndim == 1 if True}

ph = fits.open(f'{S}/archive/GRB261010A/ph_0000.fits', memmap=False)
ev = ph['EVENTS'].data
e = dict(t=np.array(ev['TIME']), ra=np.array(ev['RA']), dec=np.array(ev['DEC']), en=np.array(ev['ENERGY']),
         z=np.array(ev['ZENITH_ANGLE']), ec=np.array(ev['EVENT_CLASS']), et=np.array(ev['EVENT_TYPE']))
gti = merge(list(zip(ph['GTI'].data['START'], ph['GTI'].data['STOP'])))
native = sc(f'{S}/archive/GRB261010A/ft2.fits')
corr_acq = 'r5_data/8b24bae0a8cb33454a3a1ade/acq_1793006625038533000_c109b74d'
corrected = sc(f'{S}/{corr_acq}/ft2.fits')
# row diff inside the native span
k = np.isin(corrected['START'], native['START'])
idx = np.searchsorted(native['START'], corrected['START'][k])
diffs = []
for c in native:
    if c not in corrected: continue
    a, b = native[c][idx], corrected[c][k]
    bad = ~((a == b) | (np.isnan(a) & np.isnan(b)) if a.dtype.kind == 'f' else (a == b))
    for j in np.where(bad)[0]: diffs.append(dict(start=float(corrected['START'][k][j]), column=c, native=a[j].item(), corrected=b[j].item()))
native_rows_missing = int(len(native['START']) - k.sum())
extra_rows = dict(n=int((~k).sum()), first_start=float(corrected['START'][~k].min()) if (~k).any() else None)

rows, bad = [], 0
for m in d['measurements']:
    if not m['event'].startswith('GRB261010A'): continue
    g = next(c['arguments'] for c in m['commands'] if c['tool'] == 'gtselect')
    mk = next(c['arguments'] for c in m['commands'] if c['tool'] == 'gtmktime')
    assert mk['filter'] == '(DATA_QUAL>0)&&(LAT_CONFIG==1)', mk
    acq = 'r5_data/' + g['infile'].split('/r5_data/')[1].split('/adapter')[0]
    s = corrected if acq == corr_acq else native
    tmin, tmax, rad, zmax = g['tmin'], g['tmax'], g['rad'], g['zmax']
    good = (s['DATA_QUAL'] > 0) & (s['LAT_CONFIG'] == 1) & (sep(s['RA_SCZ'], s['DEC_SCZ'], g['ra'], g['dec']) < 65)
    if mk['roicut'] == 'yes': good &= sep(s['RA_ZENITH'], s['DEC_ZENITH'], g['ra'], g['dec']) <= zmax - rad
    iv = intersect(gti, [(tmin, tmax)])
    length = np.zeros(len(s['START']))
    for lo, hi in iv: length += np.clip(np.minimum(hi, s['STOP']) - np.maximum(lo, s['START']), 0, None)
    live = float(np.sum(s['LIVETIME'] * length / (s['STOP'] - s['START']) * good))
    fgood = (s['DATA_QUAL'] > 0) & (s['LAT_CONFIG'] == 1)
    if mk['roicut'] == 'yes': fgood &= sep(s['RA_ZENITH'], s['DEC_ZENITH'], g['ra'], g['dec']) + rad <= zmax
    final = intersect(iv, merge(list(zip(s['START'][fgood], s['STOP'][fgood]))))
    bitc = 31 - int(np.log2(g['evclass']))
    sel = (e['t'] >= tmin) & (e['t'] <= tmax) & (e['en'] >= g['emin']) & (e['en'] <= g['emax'])
    sel &= (e['z'] <= zmax) & e['ec'][:, bitc] & (e['et'][:, 31] | e['et'][:, 30]) & (sep(e['ra'], e['dec'], g['ra'], g['dec']) <= rad)
    tt = e['t'][sel]; inside = np.zeros(len(tt), bool)
    for lo, hi in final: inside |= (tt >= lo) & (tt <= hi)
    n = int(inside.sum()); num = m['numbers']
    dn = (num.get('n_events') or 0) - n; dl = (num.get('livetime') or 0) - live
    flag = dn != 0 or abs(dl) > 1e-3; bad += flag
    rows.append(dict(t_k=m['t_k'], role=m['role'], corrected=acq == corr_acq, n_rep=num.get('n_events'), n_np=n,
                     live_rep=num.get('livetime'), live_np=live, dlive=dl, qc=num.get('fit_qc', {}).get('status'),
                     sun_min=num.get('sun_min_deg'), sun_mean=num.get('sun_mean_deg')))
    print(f"{m['t_k']:>6} {m['role']:>3} {'corr' if acq == corr_acq else '    '} n {num.get('n_events')}/{n} "
          f"live {num.get('livetime'):.6f}/{live:.6f} d={dl:+.2e}{'  <-- MISMATCH' if flag else ''}")
# planted row geometry, independently
r0 = [x for x in diffs]
row = None
if diffs:
    st = diffs[0]['start']; j = np.where(native['START'] == st)[0][0]
    m0 = d['measurements'][0]; g0 = next(c['arguments'] for c in m0['commands'] if c['tool'] == 'gtselect')
    row = dict(start=st, stop=float(native['STOP'][j]), livetime=float(native['LIVETIME'][j]),
               theta=float(sep(native['RA_SCZ'][j], native['DEC_SCZ'][j], g0['ra'], g0['dec'])),
               roi_zenith=float(sep(native['RA_ZENITH'][j], native['DEC_ZENITH'][j], g0['ra'], g0['dec'])),
               gti_overlap=float(sum(max(0, min(hi, native['STOP'][j]) - max(lo, st)) for lo, hi in gti)))
# before/after deltas for the 12 refits
before = {(r['t_k'], r['role']): r for r in rows if not r['corrected']}
deltas = [dict(t_k=r['t_k'], role=r['role'], np_delta=before[(r['t_k'], r['role'])]['live_np'] - r['live_np'],
               rep_delta=before[(r['t_k'], r['role'])]['live_rep'] - r['live_rep']) for r in rows if r['corrected']]
res = dict(ft2_row_diffs=diffs, native_rows_missing_in_corrected=native_rows_missing, corrected_extra_rows=extra_rows,
           planted_row=row, mismatches=int(bad), n=len(rows), deltas=deltas, rows=rows)
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('rows',)}, indent=1))
