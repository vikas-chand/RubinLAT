"""Figure: live follow-up state after the first live scheduling run (2026-10-26).

Inputs (read-only):
  events  /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/live_schedule_2026-10-26/summary.json
          keys ledger.active_by_class, ledger.held, ledger.events_active, ledger.events_held
  windows /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round12_verify/VERIFY_round12.md:17-21
          (waiting checkpoint windows by recipe; same counts on a read-only copy of the state database,
          /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/report_r1/followup/ledger_counts.json
          key waiting_windows_by_role_recipe)
Left: events by class (active) and by hold reason. Right: waiting windows by recipe.
No random numbers are used.
"""
import json
import re
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from report_style import apply_style, save, C_SHORT, C_MEDIUM, C_LONG, C_GREY

AUD = Path("/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23")
summ = json.load(open(AUD / "live_schedule_2026-10-26/summary.json"))["ledger"]

# Parse the recipe table from the verification note (lines 17-21).
lines = open(AUD / "codex_phase3_round12_verify/VERIFY_round12.md").read().splitlines()[16:21]
table = {}
for ln in lines:
    m = re.match(r"\|\s*(SHORT|MEDIUM|LONG)\s*\|\s*([\d,]+)\s*\|\s*([\d,]+)\s*\|", ln)
    if m:
        table[m.group(1)] = (int(m.group(2).replace(",", "")), int(m.group(3).replace(",", "")))
assert set(table) == {"SHORT", "MEDIUM", "LONG"}, table
assert sum(v[0] for v in table.values()) == 1292 and sum(v[1] for v in table.values()) == 1292

act = summ["active_by_class"]
held = summ["held"]
assert sum(act.values()) == summ["events_active"] == 48
assert sum(held.values()) == summ["events_held"] == 264

apply_style()
fig, (axl, axr) = plt.subplots(1, 2, figsize=(11.0, 4.4),
                               gridspec_kw=dict(width_ratios=[1.15, 1.1], wspace=0.5))

labels = ["FXT (EP-WXT)", "GRB (GBM, Swift, SVOM)", "SLSN",
          "CHIME, AMON (GCN)", "optical, no class\nor no bracket", "conflicting $T_0$", "missing $T_0$"]
values = [act["F2 FXT"], act["F1 GRB"], act["F4 SLSN"],
          held["unmapped stream"], held["unmapped class (incl. no_bracket)"],
          held["t0_conflict"], held["missing T0"]]
colors = [C_SHORT] * 3 + ["0.65"] * 4
y = np.array([7.6, 6.6, 5.6, 3.4, 2.4, 1.4, 0.4])
axl.barh(y, values, height=0.7, color=colors)
for yy, v in zip(y, values):
    axl.text(v + 2, yy, str(v), va="center", fontsize=13)
axl.set_yticks(y)
axl.set_yticklabels(labels, fontsize=12)
axl.tick_params(axis="y", which="both", left=False, right=False)
axl.set_xlim(0, 175)
axl.set_ylim(-0.3, 8.3)
axl.set_xlabel("Events")
axl.text(170, 6.6, f"followed:\n{summ['events_active']} events", ha="right", va="center",
         fontsize=13, color=C_SHORT)
axl.text(170, 1.4, f"held:\n{summ['events_held']} events", ha="right", va="center", fontsize=13,
         color=C_GREY)
axl.axhline(4.5, color="0.75", lw=0.8)

names = ["SHORT", "MEDIUM", "LONG"]
x = np.arange(3)
w = 0.38
b1 = axr.bar(x - 0.21, [table[n][0] for n in names], w, color=[C_SHORT, C_MEDIUM, C_LONG],
             edgecolor="black", lw=0.6, label="new bin")
b2 = axr.bar(x + 0.21, [table[n][1] for n in names], w, color=[C_SHORT, C_MEDIUM, C_LONG],
             edgecolor="black", lw=0.6, alpha=0.4, label="cumulative")
for bars in (b1, b2):
    for bar in bars:
        axr.text(bar.get_x() + bar.get_width() / 2, bar.get_height() * 1.12, f"{int(bar.get_height())}",
                 ha="center", va="bottom", fontsize=11)
axr.set_yscale("log")
axr.set_ylim(1, 2e4)
axr.set_xticks(x)
axr.set_xticklabels(names, fontsize=14)
axr.tick_params(axis="x", which="minor", bottom=False, top=False)
axr.set_ylabel("Waiting windows")
leg = axr.legend(loc="upper right", ncol=2)
leg.legend_handles[0].set_facecolor("0.35")
leg.legend_handles[1].set_facecolor("0.35")
leg.legend_handles[1].set_alpha(0.4)

save(fig, "live_status_2026-10-26")
print(act, held, table)
