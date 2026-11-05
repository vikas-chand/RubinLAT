"""Figure: follow-up checkpoint timeline per class, coloured by fitting recipe.

Inputs (read-only, copied verbatim here so the figure needs no pipeline import):
  ladder()        /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:30-38
  t_stop per class  same file, lines 17-27 (CLASS_TABLE)
  recipe thresholds same file, lines 101-103 (SHORT <= 1e5 s < MEDIUM <= 2592000 s < LONG)
No random numbers are used.
"""
import math
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from report_style import apply_style, save, C_SHORT, C_MEDIUM, C_LONG, C_GREY


def ladder(t_stop_s):  # verbatim copy of engine/r5_policy.py:30-38
    if not math.isfinite(t_stop_s) or int(t_stop_s) != t_stop_s or t_stop_s <= 0:
        raise ValueError('t_stop must be a positive integer second')
    stop = int(t_stop_s)
    grid = [*range(1000, 10001, 1000), *range(20000, 100001, 10000),
            *range(200000, 800001, 100000), 864000,
            *range(1000000, min(stop, 10000000)+1, 1000000),
            *range(20000000, stop+1, 10000000)]
    return sorted(set(t for t in grid if t <= stop) | {stop})


def recipe(duration):  # thresholds from engine/r5_policy.py:101-103
    if duration <= 100000:
        return "SHORT"
    if duration <= 2592000:
        return "MEDIUM"
    return "LONG"


COLOR = {"SHORT": C_SHORT, "MEDIUM": C_MEDIUM, "LONG": C_LONG}

# t_stop values from CLASS_TABLE, engine/r5_policy.py:17-27
CLASSES = [
    ("GRB, FXT", 864000),
    ("Afterglow/orphan", 1000000),
    ("CCSN", 2678400),
    ("Nova", 3024000),
    ("TDE", 11232000),
    ("SLSN, SN IIn", 31536000),
    ("LFBOT", 69811200),
]
EXPECTED = {"GRB, FXT": 27, "Afterglow/orphan": 28, "CCSN": 30, "Nova": 31,
            "TDE": 38, "SLSN, SN IIn": 40, "LFBOT": 43}

apply_style()
fig, ax = plt.subplots(figsize=(11.0, 5.4))

nrow = len(CLASSES)
for i, (name, stop) in enumerate(CLASSES):
    y = nrow - i
    grid = ladder(stop)
    assert len(grid) == EXPECTED[name], (name, len(grid))
    for t in grid:
        ax.plot(t, y, marker="|", ms=13, mew=1.8, color=COLOR[recipe(t)])
    ax.text(stop * 1.35, y, f"{len(grid)}", va="center", ha="left", fontsize=13)
    ax.text(5.2e2, y, name, va="center", ha="right", fontsize=14)

# Bottom row: recipe of the new light-curve bin [t_{k-1}, t_k] on the longest ladder.
grid = ladder(69811200)
prev = 0
for t in grid:
    ax.plot(t, 0, marker="|", ms=13, mew=1.8, color=COLOR[recipe(t - prev)])
    prev = t
ax.text(5.2e2, 0, "New bin\n(any class)", va="center", ha="right", fontsize=13,
        style="italic", linespacing=0.95)
ax.axhline(0.5, color="0.7", lw=0.8)

# Step sizes between rows (placed between the dotted reference lines, below their lower end).
for x, lab in ((3.16e3, r"step $10^3$ s"), (3.16e4, r"$10^4$ s"), (3.2e5, r"$10^5$ s"),
               (6.5e6, r"$10^6$ s"), (8.5e7, r"$10^7$ s")):
    ax.text(x, -0.55, lab, ha="center", va="top", fontsize=12, color=C_GREY)

# Reference durations: dotted lines stop short of the label rows, labels sit above the lines.
YLO, YHI = -1.15, nrow + 1.25
for t, lab in ((86400, "1 d"), (864000, "10 d"), (2592000, "30 d"), (31536000, "1 yr")):
    ax.axvline(t, ymin=(-0.35 - YLO) / (YHI - YLO), ymax=(nrow + 0.35 - YLO) / (YHI - YLO),
               color="0.6", lw=0.8, ls=":", zorder=0)
    ax.text(t, nrow + 0.45, lab, ha="center", va="bottom", fontsize=12, color=C_GREY)

ax.set_xscale("log")
ax.set_xlim(6e2, 2.3e8)
ax.set_ylim(YLO, YHI)
ax.set_yticks([])
ax.tick_params(axis="y", which="both", left=False, right=False)
ax.set_xlabel(r"Checkpoint $t_k$ after $T_0$ [s]")

handles = [Line2D([], [], color=COLOR[k], marker="|", ls="none", ms=13, mew=2.2, label=lab)
           for k, lab in (("SHORT", r"SHORT ($\leq 10^5$ s)"),
                          ("MEDIUM", r"MEDIUM ($10^5$ s to 30 d)"),
                          ("LONG", r"LONG ($>30$ d)"))]
ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
          fontsize=12, columnspacing=1.2, handletextpad=0.4)

save(fig, "followup_timeline")
print({name: len(ladder(stop)) for name, stop in CLASSES})
