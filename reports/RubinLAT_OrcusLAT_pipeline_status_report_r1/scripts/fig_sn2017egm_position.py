"""Figure 4(a) redrawn for the report from the stored SN 2017egm TS map, without the in-panel diagnostic text.

Original panel: .../RubinLAT_data/products/SN2017egm/POSITION/revisions/r3/position.pdf, drawn by
/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/product_render.py:46-77.
This script repeats that drawing (same map, colour scale, contour levels peak-4.61 and peak-2.30, peak marker)
and changes only: no diagnostic note, the optical-position cross is drawn last with a black edge.

Inputs (read-only):
  /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/products/SN2017egm/POSITION/POSITION.json
  (keys event.ra, event.dec, numbers.peak_TS, numbers.best_ra, numbers.best_dec, files[tsmap.fits])
No random numbers are used.
"""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from astropy.io import fits
from astropy.wcs import WCS
from report_style import apply_style, save

PROD = Path("/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/products/SN2017egm/POSITION/POSITION.json")
rec = json.loads(PROD.read_text())
ev, num = rec['event'], rec['numbers']
path = next(f['path'] for f in rec['files'] if f['role'] == 'tsmap.fits')
with fits.open(path) as h:
    values = h[0].data
    wcs = WCS(h[0].header).celestial

apply_style()
fig = plt.figure(figsize=(8, 5.8), layout='constrained')
ax = fig.add_subplot(111, projection=wcs)
im = ax.imshow(values, origin='lower', cmap='viridis')
fig.colorbar(im, ax=ax, label='TS (free index)')
peak = num['peak_TS']
ax.contour(values, levels=[peak - 4.61, peak - 2.30], colors=['white', '#e69f00'], linewidths=1.2)
ax.plot(num['best_ra'], num['best_dec'], 'x', color='#e69f00', ms=10, mew=2,
        transform=ax.get_transform('world'))
ax.plot(ev['ra'], ev['dec'], marker='+', ms=16, mew=2.4, color='white', transform=ax.get_transform('world'),
        path_effects=[pe.Stroke(linewidth=4.2, foreground='black'), pe.Normal()], zorder=10)
ax.set_xlim(-.5, values.shape[1] - .5); ax.set_ylim(-.5, values.shape[0] - .5)
ax.coords[0].display_minor_ticks(True); ax.coords[1].display_minor_ticks(True)
ax.set_xlabel('Right ascension'); ax.set_ylabel('Declination')
ax.set_title(ev['name'] + ' | Position')
save(fig, 'sn2017egm_position_redrawn')
print('peak_TS', peak, 'best', num['best_ra'], num['best_dec'], 'shape', values.shape)
