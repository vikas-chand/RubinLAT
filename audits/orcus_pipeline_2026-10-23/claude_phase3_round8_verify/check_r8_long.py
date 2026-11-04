"""Independent recount of the round-8 native LONG Sun cut (astropy separation; photon identity by RUN_ID/EVENT_ID)."""
import json, sys
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u
R6, R8, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
RA, DEC, A, B, CUT = 189.885406494141, 4.72840023040771, 807835611.0, 810835611.0, 25.0
tgt = SkyCoord(RA*u.deg, DEC*u.deg, frame='icrs')
def sc(p):
    with fits.open(p, memmap=False) as h: return h['SC_DATA'].data.copy()
def sep(r, d): return SkyCoord(np.asarray(r, float)*u.deg, np.asarray(d, float)*u.deg, frame='icrs').separation(tgt).deg
f6, f8 = sc(R6/'r5_runs/long_native/cum/ft2.fits'), sc(R8/'r5_runs/long_sun_cut/cum/ft2.fits')
same_cols = len(f6) == len(f8) and all(np.array_equal(np.asarray(f6[c]), np.asarray(f8[c]), equal_nan=True) for c in f6.names)
ph = sorted((R8/'r5_data/long_sun_cut').rglob('ph_*.fits'))
gs, ge = [], []
for p in ph:
    with fits.open(p, memmap=False) as h: gs += list(h['GTI'].data['START']); ge += list(h['GTI'].data['STOP'])
rows = f8
length = np.zeros(len(rows))
for x, y in zip(gs, ge):
    l, r = max(A, x), min(B, y)
    if r > l: length += np.maximum(0, np.minimum(r, rows['STOP']) - np.maximum(l, rows['START']))
good = (rows['DATA_QUAL'] > 0) & (rows['LAT_CONFIG'] == 1) & (sep(rows['RA_SCZ'], rows['DEC_SCZ']) < 65)
w = rows['LIVETIME']*length/(rows['STOP']-rows['START'])*good
s = sep(rows['RA_SUN'], rows['DEC_SUN'])
res = dict(ft2_rows=int(len(rows)), ft2_data_identical_r6_r8=bool(same_cols), photon_files=[str(p.name) for p in ph],
           pre_cut_inview_s=float(w.sum()), removed_inview_s=float(w[s <= CUT].sum()), surviving_inview_s=float(w[s > CUT].sum()),
           removed_fraction=float(w[s <= CUT].sum()/w.sum()), cut_rows_with_inview_livetime=int(((s <= CUT) & (w > 0)).sum()),
           sun_min_inview_deg=float(s[w > 0].min()))
def ev(p):
    with fits.open(p, memmap=False) as h:
        d = h['EVENTS'].data; return {(int(a), int(b)): float(t) for a, b, t in zip(d['RUN_ID'], d['EVENT_ID'], d['TIME'])}
e6, e8 = ev(R6/'r5_runs/long_native/cum/gtmktime.fits'), ev(R8/'r5_runs/long_sun_cut/cum/gtmktime.fits')
cut = s <= CUT; cs, ce = rows['START'][cut], rows['STOP'][cut]; o = np.argsort(cs); cs, ce = cs[o], ce[o]
def inc(t):
    i = np.searchsorted(cs, t, side='right') - 1; return bool(i >= 0 and t < ce[i])
rem = set(e6) - set(e8)
res.update(photons_r6=len(e6), photons_r8=len(e8), removed=len(rem), added=len(set(e8)-set(e6)),
           removed_inside_cut_rows=sum(inc(e6[k]) for k in rem), r8_kept_inside_cut_rows=sum(inc(t) for t in e8.values()),
           r6_events_inside_cut_rows=sum(inc(t) for t in e6.values()))
n = json.loads(next(R8.glob('r5_products/*/3000000_cum/SUMMARY/r1/record.json')).read_text())['numbers']
res['record'] = {k: n.get(k) for k in ('outcome','livetime','TS_g2','TS_free','gamma','gamma_err','photon_flux','sun_min_deg','sun_cut_deg','sun_cut_livetime_s','sun_cut_fraction','pre_sun_livetime_s')}
res['record']['fit_qc'] = n.get('fit_qc', {}).get('status'); res['record']['free_fit_qc'] = n.get('free_fit_qc', {}).get('status')
OUT.write_text(json.dumps(res, indent=2)); print(json.dumps(res, indent=2))
