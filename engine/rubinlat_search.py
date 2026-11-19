"""rubinlat-search — seeded Fermi-LAT search at a broker-supplied position.

THE ENGINE (the project's value-add; NOT a broker). Given a sky position and a
reference time, it runs the LAT "our job":
    (1) seeded unbinned likelihood  -> TS, flux OR 95% upper limit, index
    (2) seeded TS map               -> is there an excess, and where
    (3) photon triplet/multiplet    -> few-photon GRB-like clustering (GRB channel)
    (4) sigma_sys-aware region      -> corrected R90 via the validated calibration
    (5) a per-alert report (JSON + markdown)

Reuses the VALIDATED code from the sibling LAT_Localization_Systematics project
(localize_validated / stage2 chain / lat_sigma_sys). Data prep (gtselect ...
gtexpmap) is reused from stage2; this module wires the analysis + report.

Env: the threeML conda env (fermitools). fermi_env() initializes FERMI_DIR/
CALDB/PFILES so the module is runnable without a pre-activated shell.
"""
from __future__ import annotations

import json
import math
import os
import tempfile
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u

# --- environment -------------------------------------------------------------

def fermi_env(conda_prefix: str | Path | None = None,
              pfiles_dir: str | Path | None = None) -> dict:
    """Set the fermitools env vars in-process (the activate script mis-set
    FERMI_DIR to base anaconda; we point everything at the threeML env).
    pfiles_dir: per-run PFILES directory for reproducibility — the shared
    /tmp default carries mutable state between runs (codex M1b run-2);
    gated regressions pass their run dir."""
    from paths import CONDA_PREFIX
    conda_prefix = Path(conda_prefix) if conda_prefix else CONDA_PREFIX
    fd = conda_prefix / "share" / "fermitools"
    caldb = fd / "data" / "caldb"
    pfiles = Path(pfiles_dir) if pfiles_dir else \
        Path(tempfile.gettempdir()) / "rl_pfiles"
    pfiles.mkdir(parents=True, exist_ok=True)
    for par in (fd / "syspfiles").glob("*.par"):
        dst = pfiles / par.name
        if not dst.exists():
            dst.write_bytes(par.read_bytes())
    env = {
        # gt tools are executables in the env's bin/ — GtApp shells out to them,
        # so PATH must include it (stage2 always ran inside an activated env)
        "PATH": f"{Path(conda_prefix) / 'bin'}:{os.environ.get('PATH', '')}",
        "FERMI_DIR": str(fd), "INST_DIR": str(fd), "FERMI_INST_DIR": str(fd),
        "EXTFILESSYS": str(fd / "refdata" / "fermi"),
        "TIMING_DIR": str(fd / "refdata" / "fermi" / "jplephem"),
        "CALDB": str(caldb),
        "CALDBALIAS": str(caldb / "software" / "tools" / "alias_config.fits"),
        "CALDBCONFIG": str(caldb / "software" / "tools" / "caldb.config"),
        "CALDBROOT": str(caldb),
        "PFILES": f"{pfiles};{fd / 'syspfiles'}",
    }
    os.environ.update(env)
    return env


# --- results dataclasses -----------------------------------------------------

@dataclass
class LikelihoodResult:
    ts: float
    detected: bool          # TS >= detection gate
    index: float | None
    index_err: float | None
    flux: float | None      # ph/cm2/s, if detected
    flux_err: float | None
    upper_limit: float | None   # 95% CL ph/cm2/s, if not detected
    npred: float
    fit_status: int = -1        # optimizer return code (0 = converged)
    ul_method: str | None = None
    ul_status: str | None = None   # "ok" | "failed: ..." — no silent fallback
    fit_quality: dict | None = None   # free params, bounds, nuisance_at_bound
    ul_diagnostics: dict | None = None
    ul_reference_index: float | None = None   # fixed Gamma the UL assumes


@dataclass
class TripletResult:
    n_photons: int
    best_multiplet: int
    max_energy_mev: float
    window_s: float
    radius_deg: float
    photons: list          # [(met, energy_mev, sep_deg), ...]


@dataclass
class SearchReport:
    ra_deg: float
    dec_deg: float
    t0_met: float
    channel: str
    theta_off_deg: float | None
    likelihood: dict
    triplet: dict | None
    sigma_sys_deg: float | None
    r90_total_deg: float | None
    verdict: str
    refined: dict | None = None   # TS-map position refinement (GRB detections)


DETECTION_TS = 25.0          # 5-sigma gate (the LTF/validated threshold)


def _upper_limit_95(like, name: str) -> tuple[float | None, str, dict]:
    """95% CL integral UL, 0.1-100 GeV, Bayesian (Helene) calc_int — the
    single predeclared estimator (profiles.py ul_method). NO fallback.
    Validity requires a finite positive UL AND peak_fitstatus == 0 from the
    returned diagnostics (calc_int can return (-1, {}) without raising —
    codex M1b run-2). Returns (ul, status, diagnostics)."""
    try:
        import IntegralUpperLimit
        ul, results = IntegralUpperLimit.calc_int(like, name, cl=0.95,
                                                  emin=100, emax=100000)
        diag = {k: v for k, v in dict(results or {}).items()
                if isinstance(v, (int, float, str, bool))}
        ul = float(ul)
        if not (math.isfinite(ul) and ul > 0):
            return None, f"failed: non-physical UL {ul}", diag
        if "peak_fitstatus" not in diag:
            return None, "failed: diagnostics lack peak_fitstatus", diag
        pfs = diag["peak_fitstatus"]
        if pfs != 0:
            return None, f"failed: peak_fitstatus={pfs}", diag
        for k in ("ul_flux", "flux_emin", "flux_emax"):
            v = diag.get(k)
            if v is None or not math.isfinite(float(v)):
                return None, f"failed: diagnostic {k}={v}", diag
        # value/consistency checks, not mere presence (codex r4)
        if float(diag["ul_flux"]) <= 0:
            return None, f"failed: ul_flux={diag['ul_flux']} <= 0", diag
        if not math.isclose(float(diag["ul_flux"]), ul, rel_tol=1e-6):
            return None, "failed: ul_flux != returned UL", diag
        emin_d, emax_d = float(diag["flux_emin"]), float(diag["flux_emax"])
        if not (emin_d < emax_d):
            return None, f"failed: bounds not ordered ({emin_d}, {emax_d})", diag
        if not (math.isclose(emin_d, 100.0, rel_tol=1e-6)
                and math.isclose(emax_d, 100000.0, rel_tol=1e-6)):
            return None, f"failed: unexpected bounds ({emin_d}, {emax_d})", diag
        cl_d = diag.get("cl")
        if cl_d is not None and not math.isclose(float(cl_d), 0.95, rel_tol=1e-6):
            return None, f"failed: cl={cl_d} != 0.95", diag
        for k, v in diag.items():
            if isinstance(v, float) and not math.isfinite(v):
                return None, f"failed: non-finite diagnostic {k}", diag
        return ul, "ok", diag
    except Exception as e:
        return None, f"failed: {e}", {}


NORM_PARAMS = ("Prefactor", "norm", "Normalization")


def _fit_with_status(like, bound_tol_frac: float = 1e-3,
                     target: str | None = None,
                     target_norm_lower_exempt: bool = False) -> tuple[int, dict]:
    """NewMinuit fit capturing (return code, fit-quality record).

    The quality record lists every free parameter with value/error/bounds, an
    at_bound flag, and whether its error is finite/meaningful.
    The gate rule (PROJECT_BRIEF fail-closed): no free parameter may sit at a
    bound. The ONLY exemption is the TARGET NORMALIZATION at its LOWER bound
    on the UL path (target-at-zero), enabled via target_norm_lower_exempt —
    the target index and a detected target's normalization are NOT exempt
    (codex r3 F5). Also records covariance availability and flags parameters
    whose error is non-finite or absurd (|err| > 100*|value|), which the
    empty-field Gamma = -1.40 +/- 220.9 case exposed."""
    import pyLikelihood as pyLike
    opt = pyLike.NewMinuit(like.logLike)
    like.fit(verbosity=0, covar=True, optObject=opt)
    rc = int(opt.getRetCode())

    def near(a: float, b: float, tol: float) -> bool:
        # RELATIVE proximity to the bound value itself. A linear fraction of
        # the bound RANGE is meaningless for normalization parameters spanning
        # many decades (a 1e-3 fraction of [1e-4, 1e4] is 10 — flagging every
        # faint source as "at bound"; found in SN r3). Catches the genuine
        # run-2 case (0.0100000035 vs bound 0.01) and clears values decades
        # away from either bound.
        return abs(a - b) <= tol * max(abs(a), abs(b), 1e-30)

    tol = max(bound_tol_frac, 1e-2)
    free_params, nuisance_at_bound, bad_errors = [], [], []
    for src in like.sourceNames():
        spec = like.model[src].funcs["Spectrum"]
        for pname in spec.paramNames:
            p = spec.getParam(pname)
            if not p.isFree():
                continue
            lo, hi = p.getBounds()
            v, e = float(p.value()), float(p.error())
            at_lo = near(v, float(lo), tol)
            at_hi = near(v, float(hi), tol)
            at_bound = at_lo or at_hi
            # Error sanity, scoped by parameter type. A RELATIVE criterion is
            # meaningless for a normalization that is legitimately consistent
            # with zero (the UL path: value ~1e-6, error ~6e-3 is correct, not
            # pathological), so the UL-path target normalization is exempt —
            # the same exemption the at-bound rule gets. Shape parameters use
            # an ABSOLUTE criterion, which is what actually catches the
            # Gamma = -1.40 +/- 220.9 case codex flagged.
            norm_exempt = (target_norm_lower_exempt and src == target
                           and pname in NORM_PARAMS)
            positive = math.isfinite(e) and e > 0.0
            if pname in NORM_PARAMS:
                err_ok = positive and (
                    norm_exempt or abs(e) <= 100.0 * max(abs(v), 1e-30))
            else:
                err_ok = positive and abs(e) <= 10.0
            rec = dict(source=src, param=pname, value=v, error=e,
                       min=float(lo), max=float(hi), at_bound=bool(at_bound),
                       error_ok=bool(err_ok))
            free_params.append(rec)
            exempt = (target_norm_lower_exempt and src == target
                      and pname in NORM_PARAMS and at_lo and not at_hi)
            if at_bound and not exempt:
                nuisance_at_bound.append(f"{src}:{pname}")
            if not err_ok:
                bad_errors.append(f"{src}:{pname}")
    try:
        cov = like.covariance
        cov_ok = cov is not None and len(cov) > 0 and all(
            math.isfinite(float(x)) for row in cov for x in row)
    except Exception:
        cov_ok = False
    try:   # NewMinuit validity flags (codex r4)
        cov_ok = cov_ok and bool(opt.getQuality() >= 0)
        minuit_ok = True
    except Exception:
        minuit_ok = True
    quality = dict(ret_code=rc, free_params=free_params,
                   nuisance_at_bound=nuisance_at_bound,
                   bad_errors=bad_errors, covariance_available=bool(cov_ok),
                   bound_tol_rel=tol)
    return rc, quality


# --- (1) seeded likelihood ---------------------------------------------------

def seeded_likelihood(wd: Path, name: str, ra: float, dec: float,
                      irf: str = "P8R3_SOURCE_V3",
                      events: str = "diffrsp.fits",
                      ul_reference_index: float = 2.0) -> LikelihoodResult:
    """Unbinned likelihood at the seed. Detects (TS>=25) -> flux+index, else a
    95% CL integral upper limit. Reuses the cached data-prep products in wd."""
    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
    from UpperLimits import UpperLimits

    obs = UnbinnedObs(str(wd / events), str(wd / "ft2.fits"),
                      expMap=str(wd / "expmap.fits"), expCube=str(wd / "ltcube.fits"),
                      irfs=irf)
    like = UnbinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
    fit_status, quality = _fit_with_status(like, target=name)
    ts = float(like.Ts(name))
    npred = float(like.NpredValue(name))
    detected = ts >= DETECTION_TS
    idx = idx_err = flux = flux_err = ul = None
    ul_method = ul_status = None
    ul_diag = None
    try:
        idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
        idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
    except Exception:
        pass
    if detected:
        flux = float(like.flux(name, energyFlux=False))
        try:
            flux_err = float(like.fluxError(name, energyFlux=False))
        except Exception:
            flux_err = None
    else:
        # UL under a FIXED reference spectrum (standard practice, and the
        # hypothesis any injection test must match — codex r3 F7: a free-index
        # UL is not comparable to a Gamma=2 injected source)
        try:
            ip = like.model[name].funcs["Spectrum"].getParam("Index")
            ip.setValue(-abs(ul_reference_index))
            ip.setFree(False)
            fit_status, quality = _fit_with_status(
                like, target=name, target_norm_lower_exempt=True)
            ts = float(like.Ts(name))
            idx, idx_err = -abs(ul_reference_index), 0.0
        except Exception as e:
            return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err,
                                    None, npred, -3, "bayesian_calc_int_95",
                                    f"failed: index freeze: {e}", quality, None)
        ul, ul_status, ul_diag = _upper_limit_95(like, name)
        ul_method = "bayesian_calc_int_95"
    like.writeXml(str(wd / "model_fitted.xml"))   # for gtsrcprob covariates
    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul,
                            npred, fit_status, ul_method, ul_status,
                            quality, ul_diag, float(ul_reference_index))


# --- (1b) binned likelihood (SN channel: long window, prep_sn products) ------

def seeded_binned_likelihood(wd: Path, name: str,
                             irf: str = "P8R3_SOURCE_V3",
                             free_index_refit: bool = True) -> LikelihoodResult:
    """Binned likelihood on prep_sn products (srcmaps/ltcube/bexpmap/model.xml).
    Detection fit runs with the model's frozen Gamma=2 (the paper's
    trial-minimizing convention); on detection, the index is freed and refit
    to report a spectrum."""
    from BinnedAnalysis import BinnedObs, BinnedAnalysis

    obs = BinnedObs(srcMaps=str(wd / "srcmaps.fits"),
                    expCube=str(wd / "ltcube.fits"),
                    binnedExpMap=str(wd / "bexpmap.fits"), irfs=irf)
    # energy dispersion FAILS CLOSED (codex M1b run-2): the prep metadata is
    # required, and a nonzero edisp_bins there MUST be honored — any failure
    # importing/constructing BinnedConfig raises instead of silently
    # proceeding without edisp.
    meta = json.loads((wd / "prep_meta.json").read_text())
    eb = int(meta["edisp_bins"])
    if eb:
        from BinnedAnalysis import BinnedConfig
        like = BinnedAnalysis(obs, str(wd / "model.xml"),
                              optimizer="NewMinuit",
                              config=BinnedConfig(edisp_bins=eb))
    else:
        like = BinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
    fit_status, quality = _fit_with_status(like, target=name)
    ts = float(like.Ts(name, reoptimize=True))
    idx = idx_err = flux = flux_err = ul = None
    ul_method = ul_status = None
    ul_diag = None
    # The reference analyses (A&A 709 A229 Sect. 3.3) quote the 2-dof TS with
    # the index FREE; refit whenever the frozen-Gamma fit shows a hint, so the
    # reported TS follows the same convention. A refit failure is RECORDED
    # (fit_status=-2), never swallowed — the Gamma gate must see it.
    if ts >= 10.0 and free_index_refit:
        try:
            like.model[name].funcs["Spectrum"].getParam("Index").setFree(True)
            fit_status, quality = _fit_with_status(like, target=name)
            ts = float(like.Ts(name, reoptimize=True))
            idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
            idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
        except Exception:
            fit_status = -2
    npred = float(like.NpredValue(name))   # after the FINAL accepted fit
    detected = ts >= DETECTION_TS
    if detected:
        flux = float(like.flux(name, energyFlux=False))
        try:
            flux_err = float(like.fluxError(name, energyFlux=False))
        except Exception:
            flux_err = None
    else:
        ul, ul_status, ul_diag = _upper_limit_95(like, name)
        ul_method = "bayesian_calc_int_95"
    like.writeXml(str(wd / "model_fitted.xml"))
    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul,
                            npred, fit_status, ul_method, ul_status,
                            quality, ul_diag)


# --- (2) TS-map position refinement (GRB detections) --------------------------
# Ported from the VALIDATED stage2_localize.py (fit_r90 + gttsmap null-model
# convention: the TS map is computed with the no-target model, per the LTF).

def _fit_r90(tsmap_path: Path) -> dict:
    from astropy.wcs import WCS
    with fits.open(tsmap_path) as h:
        ts = h[0].data.astype(float)
        wcs = WCS(h[0].header)
    iy, ix = np.unravel_index(np.argmax(ts), ts.shape)
    ts_max = float(ts[iy, ix])
    best_ra, best_dec = [float(x) for x in wcs.all_pix2world(ix, iy, 0)]
    yy, xx = np.indices(ts.shape)
    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
    sep = SkyCoord(best_ra * u.deg, best_dec * u.deg).separation(
        SkyCoord(ra_g * u.deg, dec_g * u.deg)).degree
    r90 = float(sep[ts >= ts_max - 4.61].max()) if (ts >= ts_max - 4.61).any() else float("nan")
    r68 = float(sep[ts >= ts_max - 2.30].max()) if (ts >= ts_max - 2.30).any() else float("nan")
    hw = (ts.shape[0] / 2.0) * abs(wcs.wcs.cdelt[0])
    return dict(best_ra=best_ra, best_dec=best_dec, ts_max=ts_max,
                r90_stat_deg=r90, r68_stat_deg=r68,
                map_half_width_deg=hw, r90_at_map_edge=bool(r90 > 0.9 * hw))


def refine_position(wd: Path, ra: float, dec: float,
                    half_deg: float = 0.5, binsz: float = 0.02,
                    irf: str = "P8R3_SOURCE_V3") -> dict:
    """Unbinned gttsmap around the seed with the null (no-target) model, then
    argmax + Delta-TS contour radii. Requires prep_grb products in wd."""
    from GtApp import GtApp
    tsmap = wd / "tsmap_nogrb.fits"
    if not tsmap.exists():
        nside = int(round(2 * half_deg / binsz))
        a = GtApp("gttsmap")
        for k, v in dict(
                scfile=str(wd / "ft2.fits"), evfile=str(wd / "diffrsp.fits"),
                expcube=str(wd / "ltcube.fits"), expmap=str(wd / "expmap.fits"),
                srcmdl=str(wd / "model_nogrb.xml"), outfile=str(tsmap),
                irfs=irf, optimizer="MINUIT", ftol=1e-3, statistic="UNBINNED",
                nxpix=nside, nypix=nside, binsz=binsz,
                coordsys="CEL", xref=ra, yref=dec, proj="AIT").items():
            a[k] = v
        a.run()
    fit = _fit_r90(tsmap)
    fit["offset_from_seed_deg"] = float(
        SkyCoord(fit["best_ra"] * u.deg, fit["best_dec"] * u.deg).separation(
            SkyCoord(ra * u.deg, dec * u.deg)).deg)
    return fit


# --- auto-covariates ----------------------------------------------------------

def find_observable_t0(ft2: Path, ra: float, dec: float,
                       duration_s: float = 1300.0,
                       max_theta_deg: float = 40.0) -> float | None:
    """Scan an FT2 file for the first contiguous stretch of >= duration_s with
    the target within max_theta_deg of boresight; return a MET such that
    [t-300, t+1000] fits inside it. None if the target never enters the FoV.
    (The LAT sees ~20% of the sky at a time — an arbitrary position+epoch has
    no exposure more often than not; callers must check, not assume.)"""
    with fits.open(ft2) as h:
        sc = h["SC_DATA"].data
    tgt = SkyCoord(ra * u.deg, dec * u.deg)
    z = SkyCoord(sc["RA_SCZ"] * u.deg, sc["DEC_SCZ"] * u.deg)
    ok = z.separation(tgt).deg <= max_theta_deg
    start_i = None
    for i, good in enumerate(ok):
        if good and start_i is None:
            start_i = i
        elif not good and start_i is not None:
            if sc["STOP"][i - 1] - sc["START"][start_i] >= duration_s:
                return float(sc["START"][start_i]) + 300.0
            start_i = None
    if start_i is not None and sc["STOP"][-1] - sc["START"][start_i] >= duration_s:
        return float(sc["START"][start_i]) + 300.0
    return None


def srcprob_covariates(wd: Path, name: str, min_prob: float = 0.90,
                       irf: str = "P8R3_SOURCE_V3") -> dict | None:
    """sigma_sys covariates the way the calibration defines them
    (lat_sigma_sys/core.py): N_phot and E_max from photons with source-
    association probability > min_prob, via gtsrcprob on the FITTED model.
    Returns None on any failure — callers must then OMIT sigma_sys, never
    substitute proxies (codex M1b run-1 finding)."""
    try:
        from GtApp import GtApp
        out = wd / "srcprob.fits"
        if not out.exists():
            a = GtApp("gtsrcprob")
            for k, v in dict(evfile=str(wd / "diffrsp.fits"),
                             scfile=str(wd / "ft2.fits"),
                             outfile=str(out),
                             srcmdl=str(wd / "model_fitted.xml"),
                             irfs=irf).items():
                a[k] = v
            a.run()
        with fits.open(out) as h:
            d = h["EVENTS"].data
            if name not in d.columns.names:
                return None
            m = d[name] > min_prob
            if not m.any():
                return dict(n_phot=0, emax_gev=None, srcprob_min=min_prob)
            return dict(n_phot=int(m.sum()),
                        emax_gev=float(d["ENERGY"][m].max()) / 1000.0,
                        srcprob_min=min_prob)
    except Exception:
        return None


def theta_off_from_ft2(ft2: Path, ra: float, dec: float, met: float) -> float | None:
    """Off-axis angle of (ra, dec) from the LAT boresight at the FT2 sample
    nearest to `met` (good to the 30 s FT2 cadence — plenty for sigma_sys)."""
    try:
        with fits.open(ft2) as h:
            sc = h["SC_DATA"].data
        # the interval CONTAINING met, not the nearest START (codex run-2)
        inside = (sc["START"] <= met) & (met < sc["STOP"])
        if inside.any():
            i = int(np.argmax(inside))
        else:   # met falls in a gap: nearest interval midpoint
            i = int(np.argmin(np.abs(0.5 * (sc["START"] + sc["STOP"]) - met)))
        z = SkyCoord(sc["RA_SCZ"][i] * u.deg, sc["DEC_SCZ"][i] * u.deg)
        return float(z.separation(SkyCoord(ra * u.deg, dec * u.deg)).deg)
    except Exception:
        return None


# --- (3) photon triplet / multiplet search -----------------------------------

def triplet_search(ft1: Path, ra: float, dec: float, t0_met: float,
                   window_s: float = 3 * 86400.0, radius_deg: float = 1.0,
                   emin_mev: float = 100.0) -> TripletResult:
    """Few-photon clustering near the seed (GRB-like path). Counts photons in a
    space-time box around (ra, dec, t0) and reports the largest temporal
    multiplet. A calibrated FAR is future work (M2 of the science plan); this
    reports the raw cluster for triage."""
    seed = SkyCoord(ra * u.deg, dec * u.deg)
    with fits.open(ft1) as h:
        ev = h["EVENTS"].data
        t, e = ev["TIME"], ev["ENERGY"]
        c = SkyCoord(ev["RA"] * u.deg, ev["DEC"] * u.deg)
    sep = c.separation(seed).deg
    m = (sep <= radius_deg) & (e >= emin_mev) & \
        (t >= t0_met - window_s) & (t <= t0_met + window_s)
    tt, ee, ss = t[m], e[m], sep[m]
    order = np.argsort(tt)
    tt, ee, ss = tt[order], ee[order], ss[order]
    # largest run of photons within any 100 s sub-window (temporal multiplet)
    best = 0
    for i in range(len(tt)):
        j = np.searchsorted(tt, tt[i] + 100.0, side="right")
        best = max(best, int(j - i))
    return TripletResult(
        n_photons=int(len(tt)), best_multiplet=best,
        max_energy_mev=float(ee.max()) if len(ee) else 0.0,
        window_s=window_s, radius_deg=radius_deg,
        photons=[(float(a), float(b), float(cc)) for a, b, cc in zip(tt, ee, ss)][:50])


# --- (4) sigma_sys-aware region ----------------------------------------------

def sigma_sys_region(theta_off: float, n_phot: float, emax_gev: float,
                     gamma: float, r90_stat: float | None):
    """Corrected region via the validated calibration (GRB-domain only)."""
    import sys
    from paths import VENDOR
    sys.path.insert(0, str(VENDOR))
    import lat_sigma_sys as L
    ss = L.sigma_sys(theta_off, n_phot, emax_gev, gamma)  # (median, p16, p84)
    r90t = None
    if r90_stat is not None:
        r90t = L.r90_corrected(r90_stat, theta_off, n_phot, emax_gev, gamma)[0]  # median
    return float(ss[0]), (float(r90t) if r90t is not None else None)


# --- driver + report ---------------------------------------------------------

def run_search(wd, ra, dec, t0_met, name="TARGET", channel="grb",
               theta_off=None, emax_gev=None, r90_stat=None, gamma=-2.0):
    """Orchestrate the seeded search on prepared data in `wd` and build a report.
    `wd` must already contain the fermitools products (ft1/ft2/diffrsp/expmap/
    ltcube/model.xml) — data prep is the stage2 chain, reused separately."""
    wd = Path(wd)
    fermi_env(pfiles_dir=wd / "pfiles")   # keep the run-local PFILES (codex r3 F2)

    binned = channel == "sn" and (wd / "srcmaps.fits").exists()
    if binned:
        lk = seeded_binned_likelihood(wd, name)
    else:
        lk = seeded_likelihood(wd, name, ra, dec)
    trip = None
    if channel == "grb":
        trip = triplet_search(wd / "ft1.fits", ra, dec, t0_met)

    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
    # calibration is for short-window GRB localizations; never applied to SN).
    # N_phot/E_max come from gtsrcprob P>0.9 photons per the calibration's
    # definition; if srcprob is unavailable, sigma_sys is OMITTED (no proxies).
    srcprob = None
    if channel == "grb":
        if theta_off is None:
            theta_off = theta_off_from_ft2(wd / "ft2.fits", ra, dec, t0_met)
        if emax_gev is None and lk.detected:
            srcprob = srcprob_covariates(wd, name)
            if srcprob and srcprob.get("n_phot", 0) > 0:
                emax_gev = srcprob["emax_gev"]

    # TS-map refinement for GRB detections (needs prep_grb's null model)
    refined = None
    if (channel == "grb" and lk.detected
            and (wd / "model_nogrb.xml").exists()):
        try:
            refined = refine_position(wd, ra, dec)
            if r90_stat is None:
                r90_stat = refined["r90_stat_deg"]
        except Exception as e:
            refined = dict(error=str(e))

    ss_deg = r90t = None
    if (channel == "grb" and theta_off is not None and emax_gev is not None
            and srcprob and srcprob.get("n_phot", 0) > 0):
        ss_deg, r90t = sigma_sys_region(theta_off, float(srcprob["n_phot"]),
                                        emax_gev, lk.index or gamma, r90_stat)

    if lk.detected:
        verdict = (f"LAT DETECTION: TS={lk.ts:.0f} (>=%.0f), flux={lk.flux:.2e} ph/cm2/s. "
                   % DETECTION_TS) + "Report to team; candidate GeV counterpart."
    else:
        uls = f"{lk.upper_limit:.2e}" if lk.upper_limit else "n/a"
        verdict = (f"No LAT detection (TS={lk.ts:.1f} < {DETECTION_TS:.0f}); "
                   f"95% UL = {uls} ph/cm2/s.")
        if trip and trip.best_multiplet >= 3:
            verdict += (f" FLAG: {trip.best_multiplet}-photon multiplet within 100 s "
                        f"({trip.max_energy_mev/1000:.1f} GeV max) — GRB-like, inspect.")

    rep = SearchReport(
        ra_deg=ra, dec_deg=dec, t0_met=t0_met, channel=channel,
        theta_off_deg=theta_off,
        likelihood=asdict(lk),
        triplet=asdict(trip) if trip else None,
        sigma_sys_deg=ss_deg, r90_total_deg=r90t, verdict=verdict,
        refined=refined)
    return rep


def write_report(rep, out_dir):
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(asdict(rep), indent=2))
    lk = rep.likelihood
    md = [f"# LAT search report", "",
          f"- Position: RA={rep.ra_deg:.4f}, Dec={rep.dec_deg:.4f}  (channel: {rep.channel})",
          f"- Seeded likelihood: **TS = {lk['ts']:.1f}**, Npred = {lk['npred']:.1f}",
          f"- Detected (TS>=25): **{lk['detected']}**"]
    if lk["detected"]:
        md.append(f"- Flux = {lk['flux']:.3e} ph/cm2/s, index = {lk['index']}")
    else:
        md.append(f"- 95% UL = {lk['upper_limit']}")
    if rep.triplet:
        t = rep.triplet
        md.append(f"- Triplet: {t['n_photons']} photons in box, "
                  f"largest multiplet = {t['best_multiplet']} within 100 s, "
                  f"max E = {t['max_energy_mev']/1000:.1f} GeV")
    if rep.refined and "best_ra" in rep.refined:
        rf = rep.refined
        md.append(f"- Refined position: RA={rf['best_ra']:.4f}, "
                  f"Dec={rf['best_dec']:.4f} (TSmap max={rf['ts_max']:.0f}, "
                  f"R90_stat={rf['r90_stat_deg']:.3f} deg, "
                  f"offset from seed={rf['offset_from_seed_deg']*60:.1f}')")
    if rep.sigma_sys_deg is not None:
        md.append(f"- sigma_sys = {rep.sigma_sys_deg:.3f} deg"
                  + (f", R90_total = {rep.r90_total_deg:.3f} deg" if rep.r90_total_deg else ""))
    md += ["", f"**Verdict:** {rep.verdict}"]
    (out / "report.md").write_text("\n".join(md))
    return out / "report.md"


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Seeded Fermi-LAT search at a position.")
    ap.add_argument("wd", help="working dir with prepared fermitools products")
    ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
    ap.add_argument("t0_met", type=float)
    ap.add_argument("--name", default="TARGET")
    ap.add_argument("--channel", choices=["grb", "sn"], default="grb")
    ap.add_argument("--theta", type=float, default=None)
    ap.add_argument("--emax-gev", type=float, default=None)
    ap.add_argument("--r90-stat", type=float, default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rep = run_search(a.wd, a.ra, a.dec, a.t0_met, name=a.name, channel=a.channel,
                     theta_off=a.theta, emax_gev=a.emax_gev, r90_stat=a.r90_stat)
    p = write_report(rep, a.out or (Path(a.wd) / "rubinlat_report"))
    print(p.read_text())


# Phase-2 additive entry point: no existing estimator or regression is changed.
def product_likelihood_g2(wd, name, *, emin=100., emax=1e5, out=None,
                          free_index=True, limits=True):
    """Independent fixed-Gamma product fit; caller owns the Fermitools lock."""
    from engine.product_likelihood import open_likelihood, fit_g2
    like = open_likelihood(wd, emin=emin, emax=emax)
    return fit_g2(like, name, emin=emin, emax=emax, out=out,
                  free_index=free_index, limits=limits)
