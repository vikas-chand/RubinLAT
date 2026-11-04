"""Fraction of follow-up windows [T0, T0+D] in which a target is inside the LAT field of view.
Reads cached FT2 files only (astropy); no Fermitools. theta_max is the off-axis cut."""
import json, sys, glob, os
import numpy as np
from astropy.io import fits

RUNS = "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/runs"
DUR = {"1e3 s": 1e3, "1e4 s": 1e4, "1 d": 86400., "10 d": 864000.}
THETA_MAX = 65.0
rng = np.random.default_rng(20261024)
import csv
POS = {}
for r in csv.DictReader(open(RUNS.replace("/runs", "/results/results.csv"))):
    POS[os.path.basename(os.path.dirname(r["run_dir"].rstrip("/")))] = (float(r["ra"]), float(r["dec"]))

def radec(meta):
    for k in ("ra", "RA", "target_ra"):
        if k in meta: return float(meta[k]), float(meta.get(k.replace("ra","dec").replace("RA","DEC")))
    t = meta.get("target") or meta.get("source") or {}
    return float(t["ra"]), float(t["dec"])

def angsep(ra1, de1, ra2, de2):
    r1, d1, r2, d2 = map(np.radians, (ra1, de1, ra2, de2))
    c = np.sin(d1)*np.sin(d2) + np.cos(d1)*np.cos(d2)*np.cos(r1-r2)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))

out = {}
for ft2 in sorted(glob.glob(f"{RUNS}/*/d13b1107b583_attempt1/ft2.fits")):
    rd = os.path.dirname(ft2)
    if os.path.basename(os.path.dirname(rd)) not in POS:
        print("skip", rd); continue
    ra, dec = POS[os.path.basename(os.path.dirname(rd))]
    d = fits.getdata(ft2, "SC_DATA")
    start, stop, live = d["START"], d["STOP"], d["LIVETIME"]
    th = angsep(ra, dec, d["RA_SCZ"], d["DEC_SCZ"])
    infov_live = np.where(th < THETA_MAX, live, 0.0)
    cum = np.concatenate([[0], np.cumsum(infov_live)])
    t0s = rng.uniform(start[0], stop[-1] - max(DUR.values()), 4000)
    res = {}
    for lab, D in DUR.items():
        i0 = np.searchsorted(start, t0s); i1 = np.searchsorted(start, t0s + D)
        lt = cum[i1] - cum[i0]
        res[lab] = {"frac_zero": float(np.mean(lt == 0)), "median_live_s": float(np.median(lt)),
                    "p10_live_s": float(np.percentile(lt, 10)), "p90_live_s": float(np.percentile(lt, 90))}
    out[os.path.basename(os.path.dirname(rd))] = {"ra": ra, "dec": dec, "span_d": float((stop[-1]-start[0])/86400), "windows": res}
json.dump(out, open(sys.argv[1], "w"), indent=1)
for k, v in out.items():
    print(k[:16], f"dec={v['dec']:+.1f}", " | ".join(f"{lab}: zero {w['frac_zero']:.2f} med {w['median_live_s']:.0f}s" for lab, w in v["windows"].items()))
