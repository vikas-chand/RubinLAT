"""AT 2026wki / ZTF26abkoycd — seeded LAT search (TNS AstroNote 2026-232).

Fast red transient, strong orphan-afterglow candidate: discovery MJD 61250.242
(2026-07-29 05:48:58 UT), RA 19:41:08.176 Dec +60:49:17.78 -> (295.2841,
+60.8216), fade 1.1 mag/day (g), g-r=0.21, b=17.7 deg, no catalogued host.

Orphan-afterglow logic: the burst epoch is UNKNOWN but precedes discovery, so a
prompt +/-1000 s window at discovery would miss it. Strategy:
  (1) fetch T0_disc - 2 d  ->  now - 12 h   (15 deg cone, 0.1-100 GeV)
  (2) photon multiplet scan over the FULL span at the seed (prompt-GRB hunt)
  (3) binned likelihood over the span -> TS + flux or 95% UL

Note: the sigma_sys calibration is NOT applied — it is calibrated for
short-window GRB localizations, and this is a days-long integration.
"""
import json
import sys
from dataclasses import asdict
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))

from fetch import fetch, met_now, mjd_to_met, met_to_mjd
from prep import prep_sn
from rubinlat_search import (fermi_env, seeded_binned_likelihood,
                             triplet_search, theta_off_from_ft2)

NAME = "AT2026wki"
RA, DEC = 295.28407, 60.82161          # 19:41:08.176 +60:49:17.78
T0_DISC_MJD = 61250.242
MET1 = mjd_to_met(T0_DISC_MJD - 2.0)   # 2 d pre-discovery: plausible burst epochs
MET2 = met_now() - 12 * 3600.0         # public-data latency floor (leap-second-correct)
FETCH = ENGINE.parent / "data" / "fetch" / NAME
WD = ENGINE.parent / "data" / "runs" / NAME


def main():
    print(f"[window] MJD {met_to_mjd(MET1):.3f} -> {met_to_mjd(MET2):.3f} "
          f"({(MET2-MET1)/86400.0:.2f} d)", flush=True)
    fr = fetch(NAME, RA, DEC, 15.0, MET1, MET2, FETCH)
    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} chunk(s)", flush=True)
    if fr.status not in ("ok", "cached"):
        sys.exit(f"fetch failed: {fr.status}")

    fermi_env()
    prep = prep_sn(WD, NAME, RA, DEC, MET1, MET2,
                   ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
    print(f"[prep] {json.dumps(prep)}", flush=True)
    if prep["status"] != "ok":
        sys.exit(1)

    # (2) multiplet hunt across the whole fetched span, centered mid-window
    mid = 0.5 * (MET1 + MET2)
    trip = triplet_search(WD / "gtmktime.fits", RA, DEC, mid,
                          window_s=0.5 * (MET2 - MET1), radius_deg=1.0)

    # (3) days-long binned likelihood at the seed
    lk = seeded_binned_likelihood(WD, NAME)

    out = dict(
        name=NAME, ra=RA, dec=DEC, t0_disc_mjd=T0_DISC_MJD,
        window_mjd=[met_to_mjd(MET1), met_to_mjd(MET2)],
        likelihood=asdict(lk), triplet=asdict(trip),
        astronote="2026-232")
    (WD / "at2026wki_result.json").write_text(json.dumps(out, indent=2))

    print("\n=== AT 2026wki LAT search ===", flush=True)
    print(f"TS = {lk.ts:.2f}  (detected: {lk.detected})")
    if lk.detected:
        print(f"flux = {lk.flux:.3e} ph/cm2/s, index = {lk.index}")
    else:
        print(f"95% UL = {lk.upper_limit if lk.upper_limit else 'n/a'} ph/cm2/s")
    print(f"multiplet: {trip.n_photons} photons within 1 deg over the span; "
          f"largest 100-s multiplet = {trip.best_multiplet}; "
          f"max E = {trip.max_energy_mev/1000.0:.2f} GeV")
    if trip.photons:
        print("photons (MET, MeV, sep_deg):")
        for t, e, s in trip.photons[:15]:
            print(f"  {t:.1f}  {e:9.1f}  {s:.3f}   (MJD {met_to_mjd(t):.4f})")


if __name__ == "__main__":
    main()
