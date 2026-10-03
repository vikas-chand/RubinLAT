"""M1b regression — GRB 090902B, END-TO-END from a fresh SSC fetch.

Unlike the 2026-07-21 demo (which reused cached stage2 products), this run
consumes only what engine/fetch.py downloaded from the LAT Data Server, proving
the full Layer-2+3+4 chain:  fetch -> prep_grb -> run_search.

Gates (PROJECT_BRIEF §9 M1b):  TS >= 1000  AND  refined position within 0.1 deg
of the Swift-XRT Enhanced position (264.93904, 27.32397; err 2").
(Cached-products run 2026-07-21 gave TS = 3129.9.)
"""
import json
import math
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))

from astropy.time import Time
from fetch import mjd_to_met
from prep import prep_grb
from rubinlat_search import fermi_env, run_search, write_report

RA, DEC = 264.95, 27.33
T0_MET = mjd_to_met(Time("2009-09-02T11:05:08.31", scale="utc").mjd)
XRT_RA, XRT_DEC = 264.93904, 27.32397    # Swift-XRT Enhanced (2" error)
FETCH = ENGINE.parent / "data" / "fetch" / "GRB090902B_fresh"
WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r5"   # clean rerun dir (audit run 3)


def main():
    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    prep = prep_grb(WD, "GRB090902B", RA, DEC, T0_MET,
                    ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits")
    print("prep:", json.dumps(prep))
    if prep["status"] != "ok":
        sys.exit(f"PREP FAILED: {prep}")
    rep = run_search(WD, RA, DEC, T0_MET, name="GRB090902B", channel="grb")
    p = write_report(rep, WD / "rubinlat_report")
    print(p.read_text())
    ts = rep.likelihood["ts"]
    d_xrt = None
    if rep.refined and "best_ra" in rep.refined:
        from astropy.coordinates import SkyCoord
        import astropy.units as u
        d_xrt = float(SkyCoord(rep.refined["best_ra"] * u.deg,
                               rep.refined["best_dec"] * u.deg).separation(
            SkyCoord(XRT_RA * u.deg, XRT_DEC * u.deg)).deg)
    fst = rep.likelihood["fit_status"]
    fq = rep.likelihood.get("fit_quality") or {}
    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
    bad_errs = fq.get("bad_errors", ["quality_missing"])
    cov_ok = fq.get("covariance_available", False)
    ok_ts = ts >= 1000.0
    ok_pos = d_xrt is not None and d_xrt <= 0.1
    ok_fit = (fst == 0 and bad_bounds == [] and bad_errs == [] and cov_ok)
    gate = "PASS" if (ok_ts and ok_pos and ok_fit) else "FAIL"
    print(f"\nREGRESSION GATE (TS>=1000 AND refined-XRT<=0.1deg AND "
          f"fit_status==0 AND no nuisance at bound): {gate}  [TS={ts:.1f}, "
          f"d_xrt={d_xrt if d_xrt is None else round(d_xrt, 4)} deg, "
          f"fit_status={fst}]")
    (WD / "gate.json").write_text(json.dumps(
        dict(gate=gate, ts=ts, ts_threshold=1000.0, fit_status=fst,
             d_refined_xrt_deg=d_xrt, pos_threshold_deg=0.1,
             refined=rep.refined, fit_quality=fq,
             sigma_sys_deg=rep.sigma_sys_deg, r90_total_deg=rep.r90_total_deg,
             source="fresh_ssc_fetch")))
    sys.exit(0 if gate == "PASS" else 1)


if __name__ == "__main__":
    main()
