"""CLI: lat-sigma-sys --theta 65 --N 10 --Emax 0.5 --gamma -2.5

If --R90 is provided, also prints the σ_sys-corrected 90% radius.
"""
from __future__ import annotations
import argparse, sys
from .core import sigma_sys, r90_corrected


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Evaluate calibrated Fermi-LAT GRB localization σ_sys."
    )
    p.add_argument("--theta", "-t", type=float, required=True,
                    help="Off-axis angle at trigger (deg)")
    p.add_argument("--N", "-N", type=float, required=True,
                    help="Number of >90%%-probability GRB-associated LAT events")
    p.add_argument("--Emax", "-E", type=float, required=True,
                    help="Highest-probability LAT event energy (GeV)")
    p.add_argument("--gamma", "-g", type=float, required=True,
                    help="LAT-window spectral index (negative)")
    p.add_argument("--R90", type=float, default=None,
                    help="HEASARC LTF R_90 (deg); if given, also prints "
                         "the σ_sys-corrected R_90.")
    args = p.parse_args(argv)
    s50, s16, s84 = sigma_sys(args.theta, args.N, args.Emax, args.gamma)
    print(f"σ_sys = {s50:.3f}° (68% CI: [{s16:.3f}, {s84:.3f}])")
    if args.R90 is not None:
        R50, R16, R84 = r90_corrected(args.R90, args.theta, args.N,
                                       args.Emax, args.gamma)
        print(f"R_90_LTF       = {args.R90:.3f}°")
        print(f"R_90_corrected = {R50:.3f}° (68% CI: [{R16:.3f}, {R84:.3f}])")
        print(f"  fractional inflation: {(R50/args.R90 - 1)*100:.1f}%")


if __name__ == "__main__":
    main(sys.argv[1:])
