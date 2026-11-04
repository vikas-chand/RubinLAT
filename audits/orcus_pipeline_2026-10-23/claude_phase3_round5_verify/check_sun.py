"""Independent check of the R4-2 Sun-separation numbers in every current R5 SUMMARY record of the round-5 replay.

Different primitive from the implementation: the Sun direction comes from astropy get_sun at each FT2 row
midpoint, with the separation taken body-first in the Sun's own GCRS frame (bug catalogue B-39), not from the
FT2 RA_SUN/DEC_SUN columns. The FT2 columns are evaluated too (own code) as a second line. Row weights:
LIVETIME prorated over window ∩ FT1 GTIs, DATA_QUAL>0, LAT_CONFIG==1, ROI-centre zenith <= zmax - rad (roicut=yes).
"""
import glob, json, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_sun
import astropy.units as u

S, out = sys.argv[1], sys.argv[2]
warnings.simplefilter('error')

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

receipts = {}
for p in glob.glob(S + '/r5_data/*/acq_*/receipt.json'):
    r = json.load(open(p)); receipts[r['query_url']] = os.path.dirname(p)
corr_dir = S + '/r5_data/8b24bae0a8cb33454a3a1ade/acq_1793006625038533000_c109b74d'
CORR_ROW = 813357279.6

def load(acq, grb):
    if grb:   # GRB: native archive photons' GTIs; FT2 = complete corrected delivery, planted row restored unless corrected
        gti = fits.open(S + '/archive/GRB261010A/ph_0000.fits')['GTI'].data
        t = fits.open(corr_dir + '/ft2.fits')['SC_DATA'].data
        s = {c: np.array(t[c]) for c in ('START', 'STOP', 'LIVETIME', 'DATA_QUAL', 'LAT_CONFIG', 'RA_ZENITH', 'DEC_ZENITH', 'RA_SUN', 'DEC_SUN')}
        if acq != corr_dir: s['DATA_QUAL'] = np.where(s['START'] == CORR_ROW, 1, s['DATA_QUAL'])
    else:
        gti = fits.open(acq + '/ph_0000.fits')['GTI'].data
        t = fits.open(acq + '/ft2.fits')['SC_DATA'].data
        s = {c: np.array(t[c]) for c in ('START', 'STOP', 'LIVETIME', 'DATA_QUAL', 'LAT_CONFIG', 'RA_ZENITH', 'DEC_ZENITH', 'RA_SUN', 'DEC_SUN')}
    return merge(list(zip(gti['START'], gti['STOP']))), s

rows, worst = [], dict(astropy_min=0, astropy_mean=0, ft2_min=0, ft2_mean=0)
for c in sorted(glob.glob(S + '/r5_products/*/*_*/SUMMARY/current.json')):
    r = json.load(open(c)); n = r['numbers']
    if n.get('sun_min_deg') is None: rows.append(dict(t_k=r['t_k'], role=r['role'], status=n.get('sun_status'))); continue
    w = r['interval']; p = w['recipe']['settings']; ra, dec = r['event'].get('ra') or r['plan']['ra'], r['event'].get('dec') or r['plan']['dec']
    acq = receipts[r['evidence']['query_url']]; grb = 'GRB' in json.dumps(r['event'])
    gti, s = load(acq, grb)
    length = np.zeros(len(s['START']))
    for lo, hi in gti:
        lo, hi = max(lo, w['met_start']), min(hi, w['met_stop'])
        if hi > lo: length += np.clip(np.minimum(hi, s['STOP']) - np.maximum(lo, s['START']), 0, None)
    good = (s['DATA_QUAL'] > 0) & (s['LAT_CONFIG'] == 1)
    if str(p['roicut']).lower() == 'yes': good &= sep(s['RA_ZENITH'], s['DEC_ZENITH'], ra, dec) <= p['zmax_deg'] - p['select_radius_deg']
    wt = s['LIVETIME'] * length / (s['STOP'] - s['START']) * good; use = wt > 0
    mid = 0.5 * (s['START'][use] + s['STOP'][use])
    tt = Time('2001-01-01T00:00:00', scale='utc') + mid * u.s
    sun = get_sun(tt); src = SkyCoord(ra * u.deg, dec * u.deg, frame='icrs')
    a = sun.separation(src.transform_to(sun.frame)).deg            # body first, same frame (B-39)
    f = sep(s['RA_SUN'][use], s['DEC_SUN'][use], ra, dec)
    res = dict(t_k=r['t_k'], role=r['role'], event=os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(c)))),
               rec_min=n['sun_min_deg'], rec_mean=n['sun_mean_deg'], astropy_min=float(a.min()), astropy_mean=float(np.average(a, weights=wt[use])),
               ft2_min=float(f.min()), ft2_mean=float(np.average(f, weights=wt[use])), warning=n.get('sun_warning'), flag=n.get('sun_flag_deg'))
    for k in worst: worst[k] = max(worst[k], abs(res[k] - res['rec_' + k.split('_')[1]]))
    expect_warn = res['rec_min'] < (n.get('sun_flag_deg') or 25)
    res['warning_consistent'] = bool(expect_warn) == bool(n.get('sun_warning'))
    rows.append(res)
    print(f"{res['event'][:8]} {r['t_k']:>8} {r['role']:>3} rec {res['rec_min']:.4f}/{res['rec_mean']:.4f} astropy {res['astropy_min']:.4f}/{res['astropy_mean']:.4f} ft2 {res['ft2_min']:.4f}/{res['ft2_mean']:.4f} warn={bool(res['warning'])}")
json.dump(dict(worst_abs_diff_deg=worst, rows=rows), open(out, 'w'), indent=1)
print('worst |diff| deg', worst, 'warning consistent:', all(x.get('warning_consistent', True) for x in rows))
