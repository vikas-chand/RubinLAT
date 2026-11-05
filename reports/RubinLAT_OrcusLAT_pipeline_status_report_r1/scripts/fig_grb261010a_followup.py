"""Figure: automatic follow-up light curve of GRB 261010A on archived data.

Inputs (read-only):
  bins   .../test_tmp_phase3/round3_replay/r5_products/1264a35087bd13034a97d393/lightcurve.csv
         (columns t_k, role, outcome, qc, TS_g2, flux, UL95; current bin rows only)
  error  .../1000_bin/SUMMARY/r2/record.json key numbers.photon_flux_err (the only TS_g2 >= 4 bin)
Display rule copied from engine/r5_render.py:92-96: a filled point when TS_g2 >= 4,
otherwise the 95% upper limit; QC-failed fits omitted. Bins with outcome
no_exposure ("not in LAT view") carry no value and are shaded instead.
No random numbers are used.
"""
import csv
import json
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from report_style import apply_style, save, C_SHORT, C_BLACK

EVENT = Path("/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/"
             "RubinLAT_data/test_tmp_phase3/round3_replay/r5_products/1264a35087bd13034a97d393")

rows = [r for r in csv.DictReader(open(EVENT / "lightcurve.csv")) if r["role"] == "bin"]
rows.sort(key=lambda r: int(r["t_k"]))
rec = json.load(open(EVENT / "1000_bin/SUMMARY/r2/record.json"))["numbers"]

apply_style()
fig, ax = plt.subplots(figsize=(8.0, 4.6))

# Merge consecutive "not in LAT view" bins into one shaded span (avoids seams).
spans, prev = [], 0
for r in rows:
    tk = int(r["t_k"])
    if r["outcome"] == "no_exposure":
        if spans and spans[-1][1] == prev:
            spans[-1][1] = tk
        else:
            spans.append([prev, tk])
    prev = tk
for left, right in spans:
    ax.axvspan(left, right, color="0.85", lw=0, zorder=0)
print("not-in-view spans:", spans)

# Each point sits at the bin centre with a horizontal bar for the bin extent [t_{k-1}, t_k].
UL_RED = "#cc6677"   # upper-limit colour of the pipeline's own light-curve products (engine/product_render.py:108)
prev = 0
for r in rows:
    tk = int(r["t_k"])
    mid, half = (prev + tk) / 2, (tk - prev) / 2
    if r["outcome"] == "no_exposure":
        pass
    elif r["outcome"] == "ok" and r["qc"] == "PASS":
        ts = float(r["TS_g2"])
        if ts >= 4:
            assert tk == 1000
            ax.errorbar(mid, float(r["flux"]), xerr=half, yerr=rec["photon_flux_err"], fmt="o",
                        color=C_BLACK, ms=7, capsize=2, elinewidth=1.0, zorder=3)
        else:
            ul = float(r["UL95"])
            ax.errorbar(mid, ul, xerr=half, yerr=0.3 * ul, uplims=True, fmt="none", color=UL_RED,
                        elinewidth=1.3, capsize=2.5, zorder=3)
    prev = tk

ax.axvline(86400, color="0.4", ls=":", lw=1.2)
ax.text(86400 * 0.93, 1.2e-5, "end of archived\nphotons (1 d)", ha="right", va="top", fontsize=12,
        color="0.3")

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(2e2, 1.3e5)
ax.set_ylim(8e-9, 2e-5)
ax.set_xlabel(r"Time after $T_0$ [s]")
ax.set_ylabel("Photon flux, 0.1–100 GeV\n" r"[ph cm$^{-2}$ s$^{-1}$]", fontsize=16)

handles = [Line2D([], [], color=C_BLACK, marker="o", ls="none", ms=7,
                  label=r"$TS_{\Gamma=2}\geq 4$: flux, $1\sigma$"),
           Line2D([], [], color=UL_RED, marker=r"$\downarrow$", ls="none", ms=11,
                  label=r"$TS_{\Gamma=2}<4$: 95% upper limit"),
           Patch(facecolor="0.85", edgecolor="none", label="bin not in LAT view")]
ax.legend(handles=handles, loc="lower right", bbox_to_anchor=(0.985, 0.02), ncol=1)
save(fig, "grb261010a_followup_lightcurve")

for r in rows:
    if r["outcome"] in ("ok", "no_exposure"):
        print(r["t_k"], r["outcome"], r["TS_g2"], r["flux"], r["UL95"])
