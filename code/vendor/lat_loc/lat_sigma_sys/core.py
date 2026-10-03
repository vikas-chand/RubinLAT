"""Core σ_sys evaluator backed by the hierarchical posterior MCMC chain.

The chain is shipped as a packaged .npz file (160 000 samples × 5 parameters,
emcee 32 walkers × 5000 production steps).

v0.2.0 (2026-06): the shipped chain is the **validated-localizer** fit
(n=50 detected, TS≥25 bursts; per-burst Δ and R₉₀ from the LTF-faithful
gtfindsrc localizer of Chand et al., superseding the v0.1 Enhanced-catalog
chain). Reference σ₀ ≈ 0.056°; aggregate σ_sys ≈ 0.21°. The v0.1 chain is
retained as posterior_enhanced_v0.1.npz for reproducibility.
"""
from __future__ import annotations
from importlib.resources import files
from typing import Tuple
import numpy as np

__version__ = "0.2.0"
KAPPA_90 = float(np.sqrt(-2.0 * np.log(0.10)))   # 2.146; converts R_90 → σ_2D

# centring conventions (must match the fit)
_THETA_CENTER = 45.0    # deg
_THETA_SCALE  = 30.0    # deg
_LOG_N_CENTER = 1.0     # log10(N_phot) − 1.0
_LOG_E_CENTER = 0.0     # log10(E_max/GeV)
_GAMMA_CENTER = -2.0    # Γ + 2.0

_chain: np.ndarray | None = None


def _load_chain() -> np.ndarray:
    global _chain
    if _chain is None:
        path = files("lat_sigma_sys.data").joinpath("posterior.npz")
        with path.open("rb") as f:
            _chain = np.load(f)["chain"]
    return _chain


def sigma_sys(theta_off: float, N_phot: float,
              Emax_GeV: float, gamma: float) -> Tuple[float, float, float]:
    """Return (median, p16, p84) of σ_sys (deg) at the given covariates.

    Parameters
    ----------
    theta_off : float
        Off-axis angle at LAT trigger time (deg). 0 = on-axis, 90 = horizon.
    N_phot : float
        Number of events with >90% GRB-association probability.
    Emax_GeV : float
        Maximum-energy event with >90% GRB association (GeV).
    gamma : float
        LAT-time-window spectral index (negative; e.g. −2.0).

    Returns
    -------
    (median, p16, p84) : floats
        σ_sys (degrees), with 68% credible interval bounds.
    """
    chain = _load_chain()
    z_th = (float(theta_off) - _THETA_CENTER) / _THETA_SCALE
    z_N  = np.log10(float(N_phot)) - _LOG_N_CENTER
    z_E  = np.log10(float(Emax_GeV)) - _LOG_E_CENTER
    z_g  = float(gamma) - _GAMMA_CENTER
    log_s = (chain[:, 0]
             + chain[:, 1] * z_th
             + chain[:, 2] * z_N
             + chain[:, 3] * z_E
             + chain[:, 4] * z_g)
    s = np.exp(log_s)
    p16, p50, p84 = np.percentile(s, [16, 50, 84])
    return float(p50), float(p16), float(p84)


def r90_corrected(R90_LTF: float, theta_off: float, N_phot: float,
                   Emax_GeV: float, gamma: float) -> Tuple[float, float, float]:
    """Return (R90_median, R90_p16, R90_p84) after applying σ_sys in quadrature.

    R_total² = R_90² + (κ_90 · σ_sys)²,  κ_90 = √(−2 ln 0.1).

    The inputs and conventions are identical to sigma_sys().
    """
    R = float(R90_LTF)
    s50, s16, s84 = sigma_sys(theta_off, N_phot, Emax_GeV, gamma)
    return (
        float(np.hypot(R, KAPPA_90 * s50)),
        float(np.hypot(R, KAPPA_90 * s16)),
        float(np.hypot(R, KAPPA_90 * s84)),
    )
