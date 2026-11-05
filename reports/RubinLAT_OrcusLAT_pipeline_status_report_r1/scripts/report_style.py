"""Shared matplotlib style for the RubinLAT status report r1.

Follows ~/Desktop/Projects/reference_general_figure_style.md sections 1-6:
serif fonts (base 16, labels 18, ticks 14), stix mathtext, inward ticks on all
four sides with minor ticks, legend framealpha 0.9 / edgecolor 0.6, dpi 300.
"""
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

REPORT = Path(__file__).resolve().parents[1]
FIGDIR = REPORT / "figures"

# Small muted palette reused across every new figure in this report.
C_SHORT = "#3b6ea8"   # blue
C_MEDIUM = "#d08c2c"  # amber
C_LONG = "#b5403a"    # brick red
C_GREY = "0.45"
C_BLACK = "black"


def apply_style():
    plt.rcParams.update({
        "font.family": "serif", "font.weight": "normal", "font.size": 16,
        "mathtext.fontset": "stix", "text.usetex": False,
        "axes.labelsize": 18, "axes.linewidth": 1.2,
        "axes.facecolor": "white", "axes.edgecolor": "black",
        "xtick.labelsize": 14, "ytick.labelsize": 14,
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "xtick.major.width": 1.2, "ytick.major.width": 1.2,
        "xtick.major.size": 6, "ytick.major.size": 6,
        "xtick.minor.width": 0.8, "ytick.minor.width": 0.8,
        "xtick.minor.size": 3, "ytick.minor.size": 3,
        "xtick.minor.visible": True, "ytick.minor.visible": True,
        "lines.linewidth": 1.8, "lines.markersize": 6,
        "legend.fontsize": 12, "legend.framealpha": 0.9,
        "legend.edgecolor": "0.6", "legend.fancybox": False,
        "legend.borderpad": 0.4, "legend.handlelength": 1.8,
        "legend.labelspacing": 0.3,
        "figure.dpi": 150, "savefig.dpi": 300,
        "figure.facecolor": "white", "savefig.facecolor": "white",
        "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    })


def save(fig, stem):
    FIGDIR.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(FIGDIR / f"{stem}.{ext}")
    plt.close(fig)
