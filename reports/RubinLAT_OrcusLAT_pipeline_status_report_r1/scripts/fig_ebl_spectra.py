"""Figure 8 redrawn for the report with legible labels and the source name in the middle title (no data change).

Original figure: /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_ebl_study/figures/spectra_with_fine_bins.pdf
made by .../codex_phase3_ebl_study/scripts/plot_results.py (second figure). This script repeats that block on the
stored outputs; only figure size, fonts, the middle-panel title and the legend placement change. The unused
ebltable import of the original is dropped.

Inputs (read-only), all in .../codex_phase3_ebl_study/outputs/:
  {short,medium,catalog}_baseline.json, _spectrum_points.json, _actual_refits.json,
  short_own_redshift_fit.json, model_spectral_curves.json
No random numbers are used.
"""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from report_style import apply_style, save

O = Path("/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_ebl_study/outputs")


def load(n):
    return json.loads((O / n).read_text())


apply_style()
plt.rcParams.update({'axes.labelsize': 15.5, 'xtick.labelsize': 13.5, 'ytick.labelsize': 13.5, 'axes.titlesize': 15.5})
fig, axes = plt.subplots(1, 3, figsize=(12.6, 4.6))
fig.subplots_adjust(left=0.08, right=0.99, bottom=0.31, top=0.92, wspace=0.36)
e = np.geomspace(.1, 100, 800)
curves = load('model_spectral_curves.json')
titles = ['SHORT: GRB 090902B', 'MEDIUM: MG1 J123931+0443', 'MEDIUM: 3C 273']
for ax, key, title in zip(axes, ['short', 'medium', 'catalog'], titles):
    b = load(key + '_baseline.json'); pts = load(key + '_spectrum_points.json'); actual = load(key + '_actual_refits.json')

    def sed(z=0):
        row = next(r for r in curves[key] if r['z'] == z)
        assert len(row['e2dnde']) == len(e)
        return np.array(row['e2dnde'])
    ax.plot(e, sed(), color='#24557a', label='Power law')
    if key == 'short':
        models = [load('short_own_redshift_fit.json')]
    elif key == 'medium':
        models = [a for a in actual['absorbed'] if a['z'] in [.5, 1, 2]]
    else:
        models = actual['absorbed']
    for r, ls in zip(models, ['--', ':', '-.']):
        ax.plot(e, sed(r['z']), color='#24557a', ls=ls, label=f"EBL refit, z = {r['z']:g}")
    vals = []
    for r in pts:
        x = r['e_MeV'] / 1000; xerr = np.array([[x - r['emin_MeV'] / 1000], [r['emax_MeV'] / 1000 - x]])
        if r['limit']:
            y = r.get('e2dnde_ul95_bayesian', r['e2dnde_ul95']); vals.append(y)
            ax.errorbar(x, y, xerr=xerr, yerr=.3 * y, uplims=True, fmt='none', color='#a8433c', elinewidth=1.2, capsize=2.5)
        else:
            y = r['e2dnde']; vals.extend([r['e2dnde_hi'], max(r['e2dnde_lo'], y * .05)])
            ax.errorbar(x, y, xerr=xerr, yerr=[[max(0, y - r['e2dnde_lo'])], [max(0, r['e2dnde_hi'] - y)]], fmt='o',
                        mfc='#b65b50', mec='black', mew=.5, color='#a8433c', elinewidth=1.1, capsize=2.5, ms=5.5)
    ax.set(xscale='log', yscale='log', xlim=(.1, 100), xlabel=r'$E\;[\mathrm{GeV}]$', title=title)
    ax.set_ylim(min(vals) * .38, max(vals) * 2.3)
    ax.set_ylabel(r'$E^2\,dN/dE\;[\mathrm{erg\,cm^{-2}\,s^{-1}}]$')
    ax.text(.04, .05, r'$\Gamma_{\rm PL} = %.3f$' % b['gamma'] + '\n' +
            r'$N_{>10\,\mathrm{GeV}} = %d$' % b['high_energy_counts']['10000.0']['within_1deg'],
            transform=ax.transAxes, fontsize=14)
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.20), ncol=1 if len(models) == 1 else 2, fontsize=13,
              columnspacing=1.0, handlelength=2.2)
    print(key, 'gamma', b['gamma'], 'N>10GeV within 1 deg', b['high_energy_counts']['10000.0']['within_1deg'],
          'refit z', [r['z'] for r in models])
save(fig, 'ebl_fine_bin_spectra_redrawn')
