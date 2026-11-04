"""Spatial test: are extra counts on the Sun's side of the target when the Sun is near?

Fixed sky regions, all inside R=15 deg of the target: A = within 8 deg of the Sun's mean FT2 position over the
boundary bin (MET 812000000-812678400); B = within 8 deg of the point mirrored through the target in Dec.
For day groups split by FT2 Sun separation, report the fraction A/(A+B) of soft (100 MeV-1 GeV) SOURCE-class
photons (zenith <= 100, good rows, in GTIs). Exposure gradients across 15 deg move this fraction slowly; the Sun
would raise it only on Sun-near days.
"""
import json, sys
import numpy as np
from astropy.io import fits

ph_path, ft2_path, out = sys.argv[1:4]
RA0, DEC0, R, RS = 186.609, 8.394, 15.0, 8.0
DAY = 86400.0

def unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)

def sep(ra1, dec1, ra2, dec2):
    return np.degrees(np.arccos(np.clip((unit(ra1, dec1) * unit(ra2, dec2)).sum(-1), -1, 1)))

ph = fits.open(ph_path, memmap=True); ev = ph['EVENTS'].data
gti = np.array([ph['GTI'].data['START'], ph['GTI'].data['STOP']]).T
sc = fits.open(ft2_path, memmap=True)[1].data
s = {k: np.array(sc[k]) for k in ('START', 'STOP', 'DATA_QUAL', 'LAT_CONFIG', 'RA_SUN', 'DEC_SUN')}
good = (s['DATA_QUAL'] > 0) & (s['LAT_CONFIG'] == 1)
w = (s['START'] >= 812000000) & (s['STOP'] <= 812678400)
sv = unit(s['RA_SUN'][w], s['DEC_SUN'][w]).mean(0); sv /= np.linalg.norm(sv)
ra_s, dec_s = float(np.degrees(np.arctan2(sv[1], sv[0])) % 360), float(np.degrees(np.arcsin(sv[2])))
ra_m, dec_m = ra_s, 2 * DEC0 - dec_s   # mirror through the target in Dec, same RA

t = np.array(ev['TIME']); en = np.array(ev['ENERGY']); ra = np.array(ev['RA']); dec = np.array(ev['DEC'])
sel = (en >= 100) & (en < 1000) & (np.array(ev['ZENITH_ANGLE']) <= 100) & np.array(ev['EVENT_CLASS'])[:, 31 - 7]
sel &= (np.array(ev['EVENT_TYPE'])[:, 31] | np.array(ev['EVENT_TYPE'])[:, 30]) & (sep(ra, dec, RA0, DEC0) <= R)
idx = np.searchsorted(s['START'], t, side='right') - 1
inrow = (idx >= 0) & (t < s['STOP'][np.clip(idx, 0, None)])
ok = np.zeros(len(t), bool); ok[inrow] = good[idx[inrow]]
ing = np.zeros(len(t), bool)
for a, b in gti: ing |= (t >= a) & (t < b)
m = sel & ok & ing
t, ra, dec = t[m], ra[m], dec[m]
inA = sep(ra, dec, ra_s, dec_s) <= RS; inB = sep(ra, dec, ra_m, dec_m) <= RS
mid = 0.5 * (s['START'] + s['STOP'])
k = np.clip(np.searchsorted(mid, t), 0, len(mid) - 1)
sun_t = sep(s['RA_SUN'][k], s['DEC_SUN'][k], RA0, DEC0)

def frac(mask, label):
    a, b = int((inA & mask).sum()), int((inB & mask).sum())
    f = a / (a + b) if a + b else float('nan'); e = np.sqrt(f * (1 - f) / (a + b)) if a + b else float('nan')
    return dict(label=label, A_sun_side=a, B_mirror=b, frac_A=f, err=e)

groups = [frac(sun_t > 60, 'Sun > 60 deg'), frac((sun_t > 30) & (sun_t <= 60), '30 < Sun <= 60'),
          frac((sun_t > 15) & (sun_t <= 30), '15 < Sun <= 30'), frac(sun_t <= 15, 'Sun <= 15'),
          frac((t >= 812000000) & (t < 812678400), 'boundary bin 812000000-812678400'),
          frac((t >= 813000000) & (t < 813864000), 'field cum 813000000-813864000')]
res = dict(sun_mean_radec=[ra_s, dec_s], mirror_radec=[ra_m, dec_m], target_to_region_deg=float(sep(ra_s, dec_s, RA0, DEC0)),
           region_radius_deg=RS, groups=groups)
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps(res, indent=1))
