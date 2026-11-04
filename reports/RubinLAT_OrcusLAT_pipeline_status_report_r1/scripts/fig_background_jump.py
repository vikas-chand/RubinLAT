"""Figure: the June 2026 background jump in the test field and what caused it.

Inputs (read-only, independent-check outputs):
  daily rates  /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round9_verify/outputs/daily_lightcurve.csv
               columns date_utc, counts5 (inner 5 deg counts), exposure100
  step fit     .../outputs/v2_lightcurve.json keys inner.split_bin, inner.date, inner.rate_before,
               inner.rate_after, inner.rate_ratio, inner.ratio_error
  ratios       same file: sources[5]['1000'] (3C 273), sources[9]['1000'] (MG1 J123931+0443),
               sources[6]['1000'] (M 87), inner_excluding_variable_source_3deg_circles
Left: daily exposure-corrected inner-5 deg rate with the fitted step levels.
Right: after/before rate ratios across the 15 June 2026 step.
No random numbers are used.
"""
import csv
import json
from datetime import datetime
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from report_style import apply_style, save, C_SHORT, C_MEDIUM, C_LONG, C_GREY

OUT = Path("/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/"
           "codex_phase3_round9_verify/outputs")
rows = list(csv.DictReader(open(OUT / "daily_lightcurve.csv")))
v2 = json.load(open(OUT / "v2_lightcurve.json"))
inner = v2["inner"]

dates = [datetime.fromisoformat(r["date_utc"]) for r in rows]
n = np.array([float(r["counts5"]) for r in rows])
e = np.array([float(r["exposure100"]) for r in rows])
k = inner["split_bin"]
assert len(rows) == v2["days"] == 201

# Consistency check of our reading against the verifier step fit (agrees to <1e-6 relative; exposures are stored at float32 precision).
before, after = n[:k].sum() / e[:k].sum(), n[k:].sum() / e[k:].sum()
assert abs(before / inner["rate_before"] - 1) < 1e-6, (before, inner["rate_before"])
assert abs(after / inner["rate_after"] - 1) < 1e-6, (after, inner["rate_after"])

good = e > 0
rate = np.where(good, n / np.where(good, e, 1), np.nan) * 1e7
err = np.where(good, np.sqrt(n) / np.where(good, e, 1), np.nan) * 1e7
split = datetime.fromisoformat(inner["date"])

apply_style()
fig, (axl, axr) = plt.subplots(1, 2, figsize=(11.5, 4.6),
                               gridspec_kw=dict(width_ratios=[1.65, 1.0], wspace=0.62))

axl.errorbar(dates, rate, yerr=err, fmt="o", ms=3, color="0.55", elinewidth=0.6, capsize=0,
             label="daily rate, inner 5°")
axl.hlines(inner["rate_before"] * 1e7, dates[0], split, color=C_SHORT, lw=2.4, label="step fit")
axl.hlines(inner["rate_after"] * 1e7, split, dates[-1], color=C_SHORT, lw=2.4)
axl.axvline(split, color="black", ls="--", lw=1.2)
axl.text(split, 14.6, " 15 June 2026\n Sun 98.6° away", ha="left", va="top", fontsize=12)
axl.set_ylim(0, 15)
axl.set_ylabel(r"$N/\mathcal{E}$ [$10^{-7}$ cm$^{-2}$ s$^{-1}$]")
axl.xaxis.set_major_locator(mdates.MonthLocator())
axl.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
axl.xaxis.set_minor_locator(mdates.WeekdayLocator(byweekday=0))
axl.set_xlabel("Date (2026)")
axl.legend(loc="lower right", ncol=2)

items = [
    ("Field, inner 5°", inner["rate_ratio"], inner["ratio_error"], "o", "black"),
    ("Field, 3C 273 and\nMG1 masked (3°)", v2["inner_excluding_variable_source_3deg_circles"]["ratio"],
     v2["inner_excluding_variable_source_3deg_circles"]["ratio_error"], "s", C_GREY),
    ("3C 273", v2["sources"][5]["1000"]["ratio"], v2["sources"][5]["1000"]["ratio_error"], "D", C_LONG),
    ("MG1 J123931+0443", v2["sources"][9]["1000"]["ratio"], v2["sources"][9]["1000"]["ratio_error"], "h", C_MEDIUM),
    ("M 87", v2["sources"][6]["1000"]["ratio"], v2["sources"][6]["1000"]["ratio_error"], "p", C_SHORT),
]
assert v2["sources"][5]["assoc"] == "3C 273" and v2["sources"][9]["assoc"] == "MG1 J123931+0443"
assert v2["sources"][6]["assoc"] == "M 87"
ypos = [4.6, 3.6, 2.0, 1.0, 0.0]
for y, (lab, r, s, m, c) in zip(ypos, items):
    axr.errorbar(r, y, xerr=s, fmt=m, color=c, ms=8, capsize=3, elinewidth=1.2)
axr.axvline(1.0, color="0.5", ls=":", lw=1.2)
axr.axhline(2.8, color="0.75", lw=0.8)
axr.text(5.4, 4.1, "field rate", ha="right", va="center", fontsize=11, color=C_GREY)
axr.text(5.4, 0.5, r"sources: 1° aperture," "\n" r"$>1$ GeV", ha="right", va="center", fontsize=11,
         color=C_GREY)
axr.set_yticks(ypos)
axr.set_yticklabels([x[0] for x in items], fontsize=12)
axr.tick_params(axis="y", which="minor", left=False, right=False)
axr.set_ylim(-0.6, 5.3)
axr.set_xlim(0, 5.5)
axr.set_xlabel("Ratio, after/before")

fig.subplots_adjust(right=0.97)
save(fig, "background_jump_june2026")
print("before", before, "after", after, [(x[0].replace("\n", " "), x[1], x[2]) for x in items])
