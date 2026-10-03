"""M1b regression — SN 2017egm, --channel sn path (binned, long window).

Window W2 = the A&A 709, A229 (2026) Bayesian block, MJD 57939-58051, seeded
at the SN optical position. Spec + provenance: notes/sn2017egm_regression_target.md.

Run 2 (post codex M1b run-1) gate design:
  * The GATED run uses PROFILE_SN_R3 exactly as the end-to-end CLI does
    (codex finding: run-1 gated a special configuration the CLI never runs).
  * A second, informational run applies the disclosed paper-recipe override
    (REGRESSION_OVERRIDES['SN2017egm_W2_paper_recipe']) as a cross-check
    against the reference analysis.
  * Gamma gate FAILS CLOSED: a passing TS requires a finite fitted index in
    [1.7, 2.6] unconditionally, and optimizer status 0 (codex finding: the
    run-1 gate defaulted ok_idx=True and never checked convergence).
  * TS gate [20, 40] per the documented single-component tolerance; Gamma
    bound per PROJECT_BRIEF §9 (2.6, stricter than the notes' 2.7).
"""
import json
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))

from fetch import mjd_to_met
from prep import prep_sn
from profiles import PROFILE_SN_R3, REGRESSION_OVERRIDES
from rubinlat_search import fermi_env, run_search, write_report

RA, DEC = 154.773, 46.453          # SN optical position (Table 1); MJDs are UTC
MET1, MET2 = mjd_to_met(57939.0), mjd_to_met(58051.0)
T0_MET = mjd_to_met(57896.0)
FETCH = ENGINE.parent / "data" / "fetch" / "SN2017egm_W2_v2"  # 5-s-complete refetch
WD = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r5"          # gated: CLI profile
WD_PAPER = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r5_paper"  # informational


def one_run(wd, overrides, label):
    p = dict(PROFILE_SN_R3)
    p.update(overrides)
    prep = prep_sn(wd, "SN2017egm", RA, DEC, MET1, MET2,
                   ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits",
                   select_rad=p["select_radius_deg"], zmax=p["zmax_deg"],
                   edisp_bins=p["edisp_bins"], gal_norm=p["gal_norm"],
                   free_radius=p["free_radius_deg"],
                   free_sources=p["free_sources"])
    print(f"[{label}] prep: {json.dumps(prep)}", flush=True)
    if prep["status"] != "ok":
        sys.exit(f"[{label}] PREP FAILED: {prep}")
    rep = run_search(wd, RA, DEC, T0_MET, name="SN2017egm", channel="sn")
    write_report(rep, wd / "rubinlat_report")
    lk = rep.likelihood
    print(f"[{label}] TS={lk['ts']:.2f} index={lk['index']} "
          f"fit_status={lk['fit_status']}", flush=True)
    return lk


def main():
    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    lk = one_run(WD, {}, "gate:CLI-profile")
    lk_paper = one_run(WD_PAPER,
                       REGRESSION_OVERRIDES["SN2017egm_W2_paper_recipe"],
                       "info:paper-recipe")

    ts, idx, fst = lk["ts"], lk["index"], lk["fit_status"]
    fq = lk.get("fit_quality") or {}
    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
    bad_errs = fq.get("bad_errors", ["quality_missing"])
    cov_ok = fq.get("covariance_available", False)
    ok_ts = 20.0 <= ts <= 40.0
    ok_idx = idx is not None and 1.7 <= -idx <= 2.6   # fail-closed: finite + in range
    ok_fit = (fst == 0 and bad_bounds == [] and bad_errs == [] and cov_ok)
    gate = "PASS" if (ok_ts and ok_idx and ok_fit) else "FAIL"
    print(f"\nREGRESSION GATE (TS in [20,40] AND finite Gamma in [1.7,2.6] "
          f"AND fit_status==0 AND no nuisance at bound): {gate}  "
          f"[TS={ts:.1f}, index={idx}, fit_status={fst}, "
          f"at_bound={bad_bounds}]", flush=True)
    (WD / "gate.json").write_text(json.dumps(dict(
        gate=gate, ts=ts, index=idx, fit_status=fst, fit_quality=fq,
        ts_range=[20, 40], gamma_range=[1.7, 2.6],
        window_mjd=[57939, 58051],
        profile=PROFILE_SN_R3["release"], profile_overrides={},
        paper_recipe_crosscheck=dict(
            ts=lk_paper["ts"], index=lk_paper["index"],
            fit_status=lk_paper["fit_status"],
            overrides=REGRESSION_OVERRIDES["SN2017egm_W2_paper_recipe"]))))
    sys.exit(0 if gate == "PASS" else 1)


if __name__ == "__main__":
    main()
