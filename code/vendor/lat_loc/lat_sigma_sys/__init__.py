"""lat_sigma_sys — calibrated Fermi-LAT GRB localization systematics.

Quick usage:

    from lat_sigma_sys import sigma_sys, r90_corrected

    # σ_sys for a sparse soft-corner burst
    median, p16, p84 = sigma_sys(theta_off=65, N_phot=10,
                                  Emax_GeV=0.5, gamma=-2.5)
    # → (0.081, 0.057, 0.114) in degrees

    # Corrected 90% containment for a given LTF R_90:
    r_total = r90_corrected(0.50, theta_off=65, N_phot=10,
                              Emax_GeV=0.5, gamma=-2.5)

Reference: Chand et al. (2026, in prep.), "An Empirical Calibration of
Fermi-LAT Gamma-Ray Burst Localization Systematics".
"""
from .core import sigma_sys, r90_corrected, KAPPA_90, __version__

__all__ = ["sigma_sys", "r90_corrected", "KAPPA_90", "__version__"]
