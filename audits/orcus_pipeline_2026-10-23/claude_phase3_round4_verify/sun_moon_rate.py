"""Is the excess over the frozen background tied to the Sun or the Moon passing near the target?

Daily rate of soft (100 MeV-1 GeV) SOURCE-class photons within R of the target per in-view livetime
(good FT2 rows, source < 65 deg off-axis, prorated over the FT1 GTIs), over the whole archive span.
Sun direction from the FT2 RA_SUN/DEC_SUN columns (no astropy). Moon from astropy get_body('moon', t),
called body-first per bug catalogue B-39, with astropy warnings promoted to errors; astropy's Sun is used
only as a cross-check of the FT2 Sun columns, both call orders asserted.
"""
import json, sys, warnings
import numpy as np
from astropy.io import fits

ph_path, ft2_path, out = sys.argv[1:4]
RA0, DEC0, R, ZMAX = 186.609, 8.394, 10.0, 100.0
DAY = 86400.0

def unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)

def sep(ra1, dec1, ra2, dec2):
    return np.degrees(np.arccos(np.clip((unit(ra1, dec1) * unit(ra2, dec2)).sum(-1), -1, 1)))

ph = fits.open(ph_path, memmap=True); ev = ph['EVENTS'].data
gti = np.array([ph['GTI'].data['START'], ph['GTI'].data['STOP']]).T
sc = fits.open(ft2_path, memmap=True)[1].data
s = {k: np.array(sc[k]) for k in ('START', 'STOP', 'LIVETIME', 'DATA_QUAL', 'LAT_CONFIG', 'RA_SCZ', 'DEC_SCZ', 'RA_SUN', 'DEC_SUN')}
good = (s['DATA_QUAL'] > 0) & (s['LAT_CONFIG'] == 1)
inview = good & (sep(s['RA_SCZ'], s['DEC_SCZ'], RA0, DEC0) < 65)

t = np.array(ev['TIME']); en = np.array(ev['ENERGY'])
sel = (en >= 100) & (en < 1000) & (np.array(ev['ZENITH_ANGLE']) <= ZMAX) & np.array(ev['EVENT_CLASS'])[:, 31 - 7]
sel &= np.array(ev['EVENT_TYPE'])[:, 31] | np.array(ev['EVENT_TYPE'])[:, 30]
sel &= sep(np.array(ev['RA']), np.array(ev['DEC']), RA0, DEC0) <= R
# photons must fall in a GTI and in a good FT2 row (gtmktime-like)
okrow = np.zeros(len(t), bool)
idx = np.searchsorted(s['START'], t, side='right') - 1
inrow = (idx >= 0) & (t < s['STOP'][np.clip(idx, 0, None)])
okrow[inrow] = good[idx[inrow]]
ingti = np.zeros(len(t), bool)
for a, b in gti: ingti |= (t >= a) & (t < b)
tt = t[sel & okrow & ingti]

t0 = max(gti[0, 0], s['START'][0]); t1 = min(gti[-1, 1], s['STOP'][-1])
edges = np.arange(np.floor(t0 / DAY) * DAY, t1 + DAY, DAY)
rows = []
for lo, hi in zip(edges[:-1], edges[1:]):
    w = (s['STOP'] > lo) & (s['START'] < hi)
    if not w.any(): continue
    length = np.zeros(w.sum())
    for a, b in gti:
        if b <= lo or a >= hi: continue
        a, b = max(a, lo), min(b, hi)
        length += np.clip(np.minimum(b, s['STOP'][w]) - np.maximum(a, s['START'][w]), 0, None)
    live = float(np.sum(s['LIVETIME'][w] * length / (s['STOP'][w] - s['START'][w]) * inview[w]))
    mid = np.argmin(np.abs(0.5 * (s['START'] + s['STOP']) - 0.5 * (lo + hi)))
    rows.append(dict(met_lo=lo, n=int(((tt >= lo) & (tt < hi)).sum()), live=live,
                     sun_sep=float(sep(s['RA_SUN'][mid], s['DEC_SUN'][mid], RA0, DEC0))))

warnings.simplefilter('error')
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body, get_sun
import astropy.units as u
src = SkyCoord(RA0 * u.deg, DEC0 * u.deg, frame='icrs')
mids = Time('2001-01-01T00:00:00', scale='utc') + (np.array([r['met_lo'] for r in rows]) + DAY / 2) * u.s
def body_sep(body):
    # same-frame separation: the target (at infinity) is rotated into the body's GCRS frame; no cross-frame call
    return body.separation(src.transform_to(body.frame)).deg
moon = body_sep(get_body('moon', mids))
sun_a = body_sep(get_sun(mids))
with warnings.catch_warnings():
    warnings.simplefilter('ignore')
    both_orders_maxdiff = float(np.max(np.abs(sun_a - src.separation(get_sun(mids)).deg)))  # B-39 wrong order, for the record
for r, m, sa in zip(rows, moon, sun_a): r.update(moon_sep=float(m), sun_sep_astropy=float(sa))

live = np.array([r['live'] for r in rows]); n = np.array([r['n'] for r in rows])
ok = live > 2000
sun = np.array([r['sun_sep'] for r in rows]); mo = np.array([r['moon_sep'] for r in rows])
def group(mask, label):
    m = mask & ok
    if not m.any(): return dict(label=label, days=0)
    rate = n[m].sum() / live[m].sum()
    return dict(label=label, days=int(m.sum()), counts=int(n[m].sum()), live_s=float(live[m].sum()),
                rate_per_ks=1e3 * rate, rate_err_per_ks=1e3 * np.sqrt(n[m].sum()) / live[m].sum())
quiet = (sun > 40) & (mo > 25)
groups = [group(quiet, 'quiet: Sun>40, Moon>25'), group((sun <= 20) & (mo > 25), 'Sun<=20, Moon>25'),
          group((sun > 20) & (sun <= 40) & (mo > 25), '20<Sun<=40, Moon>25'),
          group((mo <= 10) & (sun > 40), 'Moon<=10, Sun>40'), group((mo > 10) & (mo <= 25) & (sun > 40), '10<Moon<=25, Sun>40')]
res = dict(radius_deg=R, band_mev=[100, 1000], span_met=[float(edges[0]), float(edges[-1])], n_days=len(rows),
           sun_ft2_vs_astropy_maxdiff_deg=float(np.max(np.abs(sun - np.array([r['sun_sep_astropy'] for r in rows])))),
           astropy_both_orders=both_orders_maxdiff, groups=groups, days=rows)
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'days'}, indent=1))
closest = sorted([r for r in rows if r['live'] > 2000], key=lambda r: r['sun_sep'])[:12]
for r in closest:
    print(f"MET {r['met_lo']:.0f} sun {r['sun_sep']:5.1f} moon {r['moon_sep']:5.1f} n {r['n']:4d} live {r['live']:7.0f} rate/ks {1e3*r['n']/r['live']:.3f}")
