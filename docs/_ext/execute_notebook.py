"""Execute ordinary notebook cells in process, without a kernel server or network.

All inputs are frozen gallery files. Real stdout and matplotlib output are
captured into nbformat outputs. Execution errors abort; no output is fabricated.
"""
from pathlib import Path
import base64
import contextlib
import hashlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
W = Path(__file__).resolve().parents[2]
DOCS = W / 'docs'
os.environ['MPLCONFIGDIR'] = str(DOCS / '_build/matplotlib')
os.environ['MPLBACKEND'] = 'Agg'
import nbformat
import matplotlib.pyplot as plt

def create():
    cells = [nbformat.v4.new_markdown_cell('''# GRB 261010A: stored follow-up records

This example combines a light-curve replay and a sky-map analysis of the same
transient. It reads stored checkpoint records, checks that the first-bin TS and
flux agree between the two analyses, and plots the light curve beside the map.
The inputs come from separate archival and test runs; they are not live results.
FINAL describes the stored data-maturity state, not a detection claim.

The public checkout includes these pre-executed outputs. Sphinx displays them
without executing notebook cells. Re-running the notebook requires the complete
gallery export, which is supplied separately, and Python with NumPy, Matplotlib
and Astropy. Run from the repository root or this notebook's directory. The cells
read local files and save the example figures; they use no Fermitools, network
queries or ledger access.'''),
    nbformat.v4.new_code_cell('''from pathlib import Path
import hashlib
import json
import math
import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS

cwd = Path.cwd().resolve()
repo = next(p for p in (cwd, *cwd.parents) if (p / "docs/_static/gallery").is_dir())
gallery = repo / "docs/_static/gallery"
c5 = gallery / "data/grb_replay/r5_products/73405e619ed2692feb0b2d11"
p3 = gallery / "data/real_p3/r5_products/bc5b6d27cce71644cae163de"
history = json.loads((c5 / "history.json").read_text())
first = json.loads((c5 / "1000_bin/SUMMARY/r2/record.json").read_text())
measurement = json.loads((p3 / "1000_bin/SUMMARY/r1/record.json").read_text())
position = json.loads((p3 / "1000_bin/POSITION/r1/record.json").read_text())
map_path = p3 / "1000_bin/POSITION/r1/tsmap.fits"
for key in ("TS_g2", "photon_flux"):
    assert math.isclose(first["numbers"][key], measurement["numbers"][key], rel_tol=1e-10)
assert position["window"]["start_s"] == 0
assert position["window"]["stop_s"] == 1000
print("C5 and P3 first-bin TS and flux agree.")
print("TS_g2:", measurement["numbers"]["TS_g2"])
print("Photon flux:", measurement["numbers"]["photon_flux"], "ph cm^-2 s^-1")
print("Map estimator:", position["numbers"]["estimator"])
print("Map SHA256:", hashlib.sha256(map_path.read_bytes()).hexdigest())'''),
    nbformat.v4.new_markdown_cell('''## Read the light curve and first-bin sky map

**Left:** current light-curve bins with QC PASS. Circles show fluxes at
TS_g2 ≥ 4; arrows show valid 95% profile upper limits below that threshold.
Horizontal bars show bin widths. The first left edge is clipped to 1 s on the
logarithmic time axis. Grey bands mark intervals with no LAT exposure.
Missing, waiting or fit-failed windows contribute no flux or upper-limit point.

**Right:** the stored 0–1000 s test-statistic map. Its TS uses a free spectral
index and differs from TS_g2. The white plus marks the input position. The
peak is below 25, so this example has no localization contour. Agreement in
the first-bin measurement does not make the light curve and map the same run.'''),
    nbformat.v4.new_code_cell('''plt.rcParams.update({
    "font.family": "serif", "font.size": 16, "axes.labelsize": 18,
    "xtick.labelsize": 14, "ytick.labelsize": 14, "mathtext.fontset": "stix",
    "xtick.direction": "in", "ytick.direction": "in",
    "xtick.top": True, "ytick.right": True,
    "xtick.minor.visible": True, "ytick.minor.visible": True,
    "legend.framealpha": 0.9, "legend.edgecolor": "0.6",
    "savefig.dpi": 300, "axes.linewidth": 1.2,
})
fig = plt.figure(figsize=(13, 5.3), layout="constrained")
ax = fig.add_subplot(121)
rows = [r for r in history["rows"] if r["current"] and r["role"] == "bin"]
seen = set()
for row in rows:
    left, right = row["window_start_s"], row["window_stop_s"]
    if row["outcome"] == "no_exposure":
        label = "Not in LAT view"
        ax.axvspan(max(1, left), right, color="0.85", alpha=0.55,
                   label=label if label not in seen else None)
        seen.add(label)
        continue
    if row.get("qc") != "PASS" or row["outcome"] == "fit_failed":
        continue
    path = gallery / "data/grb_replay" / row["record_path"]
    record = json.loads(path.read_text())
    n = record["numbers"]
    center = (left + right) / 2
    xerr = [[center - max(1, left)], [right - center]]
    point = (n.get("TS_g2") or 0) >= 4
    value = n.get("photon_flux") if point else n.get("ul95_profile")
    if value is None or value <= 0:
        continue
    label = "Flux, QC PASS" if point else "95% profile UL"
    ax.errorbar(center, value, xerr=xerr,
                yerr=n.get("photon_flux_err") if point else 0.25 * value,
                uplims=not point, fmt="o" if point else "v",
                color="#4477aa" if point else "#aa3377",
                label=label if label not in seen else None, capsize=2)
    seen.add(label)
ax.set(xscale="log", yscale="log", xlabel="Time since T0 (s)",
       ylabel=r"$F_\\gamma$ (ph cm$^{-2}$ s$^{-1}$)", title="C5 archival replay")
ax.legend(fontsize=10, loc="upper right")
with fits.open(map_path, memmap=False) as hdus:
    ts = hdus[0].data.copy()
    wcs = WCS(hdus[0].header).celestial
sky = fig.add_subplot(122, projection=wcs)
im = sky.imshow(ts, origin="lower", cmap="viridis")
sky.plot(position["event"]["ra"], position["event"]["dec"], marker="+",
         ms=14, mew=2, color="white", transform=sky.get_transform("world"))
sky.coords[0].display_minor_ticks(True)
sky.coords[1].display_minor_ticks(True)
sky.set(xlabel="Right ascension", ylabel="Declination", title="P3 bin: 0–1000 s")
fig.colorbar(im, ax=sky, label="TS (free index)", shrink=0.85)
output = repo / "docs/_static/examples/grb261010a_notebook"
fig.savefig(output.with_suffix(".png"), dpi=300)
fig.savefig(output.with_suffix(".pdf"))
plt.show()'''),
    nbformat.v4.new_markdown_cell('''## Read the checkpoint table

The table lists current bin and cumulative rows, including future waiting
intervals retained in the replay. A bin covers its checkpoint interval; a
cumulative row covers the time from the event to that checkpoint.
“not in LAT view” denotes `no_exposure`. `rN` is the stored record revision;
`—` means there is no current record.

The event-page header in this stored export reports only the checkpoint lower
bound for available data. Consult the record's `evidence` field for the later
FT1/FT2 coverage horizon; the header alone does not describe all available
photon and spacecraft data.'''),
    nbformat.v4.new_code_cell('''print(f"{'stop [s]':>9} {'role':>4} {'recipe':>6} {'state':>12} {'TS_g2':>10} {'QC':>7} {'rev':>4}  outcome")
for row in history["rows"]:
    if not row["current"]:
        continue
    ts = "—" if row.get("TS_g2") is None else f"{row['TS_g2']:.4g}"
    rev = "—" if row.get("revision") is None else "r" + str(row["revision"])
    outcome = "not in LAT view" if row["outcome"] == "no_exposure" else row["outcome"]
    print(f"{row['t_k']:9g} {row['role']:>4} {row['recipe']:>6} {row['finality']:>12} "
          f"{ts:>10} {str(row.get('qc') or '—'):>7} {rev:>4}  {outcome}")'''),
    nbformat.v4.new_markdown_cell('''## Identify the input files

The repository-relative paths and SHA-256 hashes below identify the exact files
loaded by this notebook: the checkpoint history, the first-bin measurements,
the position record and the sky-map FITS file. These identify the separate
light-curve replay and map analysis within the stored gallery export. The
notebook does not open the live ledger.'''),
    nbformat.v4.new_code_cell('''inputs = [c5 / "history.json", c5 / "1000_bin/SUMMARY/r2/record.json",
          p3 / "1000_bin/SUMMARY/r1/record.json",
          p3 / "1000_bin/POSITION/r1/record.json", map_path]
for path in inputs:
    print(path.relative_to(repo))
    print("  sha256", hashlib.sha256(path.read_bytes()).hexdigest())''')]
    return nbformat.v4.new_notebook(cells=cells, metadata={
        'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
        'language_info': {'name': 'python', 'version': sys.version.split()[0]},
        'rubinlat': {'execution': 'in-process ordinary Python; no kernel server',
                     'source': 'P4b frozen export', 'network': False, 'fermitools': False}})

def execute():
    nb = create()
    ns = {'__name__': '__main__'}
    old_cwd = Path.cwd()
    os.chdir(W)
    count = 0
    try:
        for cell in nb.cells:
            if cell.cell_type != 'code': continue
            count += 1
            outputs = []
            stream = io.StringIO()
            def show(*args, **kwargs):
                for number in plt.get_fignums():
                    buf = io.BytesIO()
                    plt.figure(number).savefig(buf, format='png', dpi=110)
                    outputs.append(nbformat.v4.new_output('display_data',
                                   data={'image/png': base64.b64encode(buf.getvalue()).decode()}, metadata={}))
                plt.close('all')
            plt.show = show
            with contextlib.redirect_stdout(stream):
                exec(compile(cell.source, '<notebook cell ' + str(count) + '>', 'exec'), ns)
            if stream.getvalue(): outputs.insert(0, nbformat.v4.new_output('stream', name='stdout', text=stream.getvalue()))
            cell.outputs = outputs
            cell.execution_count = count
        target = DOCS / 'examples/grb261010a_followup.ipynb'
        nbformat.write(nb, target)
        receipt = {'executed_cells': count, 'errors': 0,
                   'inputs': [{'path': str(p.relative_to(W)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
                              for p in ns['inputs']],
                   'figures': [{'path': str(p.relative_to(DOCS)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
                               for p in sorted((DOCS / '_static/examples').glob('grb261010a_notebook.*'))]}
        (DOCS / 'notebook_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
        print(f'Executed {count} code cells; zero errors; stored inputs only')
    finally:
        os.chdir(old_cwd)

if __name__ == '__main__': execute()
