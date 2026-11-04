"""Figure 7 redrawn for the report with legible labels (no data change).

Original figure: /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify/figures/spatial_residuals.pdf
made by .../codex_phase3_round9_verify/scripts/spatial.py (plot block) with helpers from scripts/primitives.py.
This script repeats that plot block on the stored outputs; only fonts, label placement and the Sun arrow change.

Inputs (read-only):
  maps     .../codex_phase3_round9_verify/outputs/spatial_maps.npz  (observed and frozen-model counts, 320x320, 0.1 deg STG)
  sources  .../codex_phase3_round9_verify/outputs/source_geometry.json
  windows  /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay/science_progress.json
  header   <run_dir of window A_100_181_3>/roi_counts/frozen_model_counts.fits (WCS only)
  4C +21.35 position: /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit row 3285
No random numbers are used.
"""
import json
from pathlib import Path
import numpy as np
from astropy.io import fits
import matplotlib.pyplot as plt
from report_style import apply_style, save

V = Path("/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify")
R = Path("/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/test_tmp_phase3/round9_replay")
RA, DEC = 186.95, 8.5                     # primitives.py:5
ARCH = (186.609, 8.394)                   # spatial.py plot block (archive centre)
C2135 = (186.2277, 21.3814)               # gll_psc_v35.fit row 3285, 4FGL J1224.9+2122 = 4C +21.35


def vec(ra, dec):                          # primitives.py:9-11
    a, d = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float))
    return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], axis=-1)


def sep(v, source):                        # primitives.py:12-14
    v = np.asarray(v, float); v = v / np.linalg.norm(v, axis=-1)[..., None]
    return np.degrees(np.arccos(np.clip(np.sum(v * source, axis=-1), -1, 1)))


def solar(jd):                             # primitives.py:16-30
    n = np.asarray(jd) - 2451545.; g = np.radians((357.528 + .9856003 * n) % 360)
    lon = np.radians((280.460 + .9856474 * n + 1.915 * np.sin(g) + .020 * np.sin(2 * g)) % 360)
    eps = np.radians(23.439 - .0000004 * n)
    v = np.stack([np.cos(lon), np.cos(eps) * np.sin(lon), np.sin(eps) * np.sin(lon)], axis=-1)
    t = n / 36525.; zeta = np.radians((2306.2181 * t + .30188 * t * t + .017998 * t ** 3) / 3600)
    z = np.radians((2306.2181 * t + 1.09468 * t * t + .018203 * t ** 3) / 3600)
    th = np.radians((2004.3109 * t - .42665 * t * t - .041833 * t ** 3) / 3600)
    x, y, zz = v.T; u = np.cos(z) * x + np.sin(z) * y; vv = -np.sin(z) * x + np.cos(z) * y
    q = np.cos(th) * u + np.sin(th) * zz; w = -np.sin(th) * u + np.cos(th) * zz
    return np.stack([np.cos(zeta) * q + np.sin(zeta) * vv, -np.sin(zeta) * q + np.cos(zeta) * vv, w], axis=-1)


def pixel_vectors(h, x, y):                # primitives.py:73-80
    xx = np.radians((x + 1 - h['CRPIX1']) * h['CDELT1']); yy = np.radians((y + 1 - h['CRPIX2']) * h['CDELT2'])
    a, d = np.radians([h['CRVAL1'], h['CRVAL2']])
    east = np.array([-np.sin(a), np.cos(a), 0]); north = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)])
    rho2 = xx * xx + yy * yy; den = 1 + rho2 / 4
    return ((1 - rho2 / 4)[..., None] * vec(h['CRVAL1'], h['CRVAL2']) + xx[..., None] * east + yy[..., None] * north) / den[..., None]


def project(v):                            # spatial.py:9-11
    a, d = np.radians([RA, DEC]); east = np.array([-np.sin(a), np.cos(a), 0])
    north = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)]); cen = vec(RA, DEC)
    k = 2 / (1 + v @ cen); return np.degrees(k * (v @ east)), np.degrees(k * (v @ north))


def sun_unit(case):                        # spatial.py plot block, Sun at window midpoint
    sv = solar(np.array([2400000.5 + 51910 + 64.184 / 86400 + (case['start'] + case['stop']) / 2 / 86400]))[0]
    sx, sy = project(sv); n = np.hypot(sx, sy); return sx / n, sy / n


P = json.loads((R / 'science_progress.json').read_text())
maps = np.load(V / 'outputs/spatial_maps.npz')
sr = json.loads((V / 'outputs/source_geometry.json').read_text())
selected = ['A_100_181_3', 'A_70_100_1']
late = [e['case']['label'] for e in P['windows'] if e['case']['part'] == 'A' and e['numbers']['sun_min_deg'] < 100]
assert len(late) == 11, late
run = next(e['run_dir'] for e in P['windows'] if e['case']['label'] == selected[0])
header = fits.getheader(Path(run) / 'roi_counts/frozen_model_counts.fits')
assert header['CTYPE1'] == 'RA---STG' and header['CRVAL1'] == RA and header['CRVAL2'] == DEC

def rec(label):
    return dict(observed=maps[label + '_observed'], model=maps[label + '_model'])
panels = [rec(x) for x in selected] + [dict(observed=sum(maps[n + '_observed'] for n in late),
                                             model=sum(maps[n + '_model'] for n in late))]

# Residual around 4C +21.35 (1 deg), printed for the caption; same pixel geometry as the maps.
yy0, xx0 = np.indices((320, 320)); ang2135 = sep(pixel_vectors(header, xx0, yy0), vec(*C2135))
for name, p in zip(['reference', 'late', 'stack'], panels):
    m = ang2135 <= 1.0
    print(f"4C +21.35 1-deg aperture {name}: observed {p['observed'][m].sum():.0f}, model {p['model'][m].sum():.1f}")
x2135, y2135 = project(vec(*C2135)); print('4C +21.35 projected offset (east, north) deg:', round(float(x2135), 2), round(float(y2135), 2))

apply_style()
plt.rcParams.update({'axes.labelsize': 15.5, 'xtick.labelsize': 13.5, 'ytick.labelsize': 13.5, 'axes.titlesize': 15.5})
fig, axs = plt.subplots(1, 3, figsize=(12.6, 4.15))
fig.subplots_adjust(left=0.06, right=0.95, bottom=0.15, top=0.92, wspace=0.42)
titles = ['Reference: 6–16 Apr', 'Late: 20–30 Jun', 'Stack of 11 late windows']
# label text, (dx, dy) offset in deg from the source, horizontal alignment (x axis runs east to the left)
LABEL_OFF = {'3C 273': ('3C 273', (-0.9, -2.0), 'left'), '3C 279': ('3C 279', (-0.8, 1.6), 'left'),
             'M 87': ('M 87', (3.0, 0.6), 'right'), 'MG1 J123931+0443': ('MG1', (1.0, -2.0), 'right')}
for panel, (ax, p, title) in enumerate(zip(axs, panels, titles)):
    obs = p['observed'].reshape(32, 10, 32, 10).sum((1, 3)); mod = p['model'].reshape(32, 10, 32, 10).sum((1, 3)); z = obs - mod
    yy, xx = np.indices((32, 32)); v = pixel_vectors(header, xx * 10 + 4.5, yy * 10 + 4.5)
    inside = (sep(v, vec(*ARCH)) <= 15) & (sep(v, vec(RA, DEC)) <= 15)
    z = np.where(inside, z, np.nan)
    lim = float(np.nanpercentile(abs(z), 98))
    im = ax.imshow(z, origin='lower', extent=[16, -16, -16, 16], cmap='RdBu_r', vmin=-lim, vmax=lim)
    for s in sr:
        sx, sy = project(vec(s['ra'], s['dec'])); ax.plot(sx, sy, 'o', ms=4.5, mfc='none', mec='black', mew=1.0)
        if s['assoc'] in LABEL_OFF:
            text, (dx, dy), ha = LABEL_OFF[s['assoc']]
            ax.annotate(text, xy=(sx, sy), xytext=(sx + dx, sy + dy), fontsize=13, ha=ha, va='center',
                        bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.85),
                        arrowprops=dict(arrowstyle='-', lw=0.7, color='0.15', shrinkA=0, shrinkB=2.5))
    ax.add_patch(plt.Circle((0, 0), 5, fill=False, color='black', lw=1.3))
    ax.add_patch(plt.Circle((0, 0), 15, fill=False, color='.5', lw=1))
    if panel < 2:
        case = next(e['case'] for e in P['windows'] if e['case']['label'] == selected[panel])
        ux, uy = sun_unit(case)
        ax.annotate('', xy=(12.0 * ux, 12.0 * uy), xytext=(6.0 * ux, 6.0 * uy),
                    arrowprops=dict(arrowstyle='-|>', lw=2.2, color='black', mutation_scale=18))
        ax.text(13.7 * ux, 13.7 * uy, 'Sun', fontsize=13, ha='center', va='center', fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.85))
    ax.set(xlabel='East offset [deg]', title=title, xlim=(16, -16), ylim=(-16, 16))
    if panel == 0:
        ax.set_ylabel('North offset [deg]')
    cax = ax.inset_axes([1.04, 0.0, 0.05, 1.0])
    cb = fig.colorbar(im, cax=cax); cb.ax.tick_params(labelsize=12.5)
    if panel == 2:
        cb.set_label('Observed $-$ model counts', fontsize=13.5)
save(fig, 'background_spatial_residuals_redrawn')
