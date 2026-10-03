"""rubinlat-run — the end-to-end pipeline in one cron-able command.

    broker alert (or raw position)  ->  fetch  ->  prep  ->  search  ->  report

Usage:
    rubinlat_run.py --alert ZTF24xxxxxxx [--broker fink] [--channel grb|sn]
    rubinlat_run.py --name X --ra 154.773 --dec 46.453 --t0-mjd 57896 --channel sn

Windows (per PROFILE_GRB-r1 / PROFILE_SN-r1):
    grb:  T0 - 300 s  ->  T0 + 1000 s,   12 deg selection radius
    sn :  T0         ->  min(T0 + 365 d, now - 12 h),   15 deg radius

Latency floor: public LAT data lags ~8-12 h, so a window whose end is more
recent than (now - 12 h) cannot be complete. grb windows entirely inside the
latency gap -> exit 2 with the earliest viable run time (cron retries later).
sn windows are truncated to now - 12 h and run with what exists.

This is deliberately a single sequential command, not a daemon — scheduling
belongs to cron/launchd (or a broker-side Kafka trigger later), not to us.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))

from fetch import fetch, mjd_to_met, met_now, met_to_mjd
from prep import prep_grb, prep_sn
from profiles import PROFILE_GRB_R3, PROFILE_SN_R3
from rubinlat_search import fermi_env, run_search, write_report

DATA = ENGINE.parent / "data"
LATENCY_S = 12 * 3600.0


def main():
    ap = argparse.ArgumentParser(description="Broker alert -> LAT search -> report.")
    ap.add_argument("--alert", help="broker object ID (diaObjectId, TNS, or ZTF)")
    ap.add_argument("--broker", default=None,
                    choices=["fink", "fink-lsst", "fink-ztf", "alerce", "lasair"])
    ap.add_argument("--name", help="target name (with --ra/--dec)")
    ap.add_argument("--ra", type=float); ap.add_argument("--dec", type=float)
    ap.add_argument("--t0-mjd", type=float); ap.add_argument("--t0-met", type=float)
    ap.add_argument("--channel", choices=["grb", "sn"], default=None)
    ap.add_argument("--sn-days", type=float, default=None,
                    help="SN monitoring window length in days "
                         "(default: profile monitor_days)")
    a = ap.parse_args()

    if a.alert:
        from connector import resolve
        tgt = resolve(a.alert, a.broker)
        name, ra, dec = tgt.name, tgt.ra, tgt.dec
        if name.isdigit():
            # all-numeric source names break gtsrcmaps: CFITSIO parses the
            # extension "srcmaps.fits[<digits>]" as an HDU number
            name = f"DIA{name}"
        t0_met = tgt.t0_met
        channel = a.channel or tgt.channel
        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
    else:
        if a.ra is None or a.dec is None or not a.name:
            ap.error("need --alert, or --name/--ra/--dec (+ --t0-mjd or --t0-met)")
        name, ra, dec = a.name, a.ra, a.dec
        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
        channel = a.channel or "sn"

    now = met_now()
    prof = PROFILE_GRB_R3 if channel == "grb" else PROFILE_SN_R3
    if channel == "grb":
        met1 = t0_met + prof["tstart_rel_s"]
        met2 = t0_met + prof["tstop_rel_s"]
        radius = prof["select_radius_deg"]
        if now - LATENCY_S < met2:
            wait_h = (met2 + LATENCY_S - now) / 3600.0
            print(f"[latency] LAT data for this window lands in ~{wait_h:.1f} h "
                  f"(earliest run: MET {met2 + LATENCY_S:.0f}); retry then.")
            sys.exit(2)
    else:
        met1 = t0_met
        met2 = min(t0_met + (a.sn_days or prof["monitor_days"]) * 86400.0,
                   now - LATENCY_S)
        radius = prof["select_radius_deg"]
        if met2 - met1 < 86400.0:
            print("[latency] <1 d of LAT data available after T0; retry later.")
            sys.exit(2)
        print(f"[window] sn: MJD {met_to_mjd(met1):.1f} -> {met_to_mjd(met2):.1f} "
              f"({(met2-met1)/86400.0:.0f} d)  [profile {prof['release']}]")

    slug = f"{name}_{channel}_{int(met1)}_{int(met2)}"
    fr = fetch(slug, ra, dec, radius, met1, met2, DATA / "fetch" / slug)
    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} PH chunk(s)")
    if fr.status not in ("ok", "cached"):
        sys.exit(f"fetch failed: {fr.status}")

    wd = DATA / "runs" / slug
    fermi_env(pfiles_dir=wd / "pfiles")   # run-local before ANY gt call
    ph_list, ft2 = Path(fr.dest) / "ph_list.txt", Path(fr.ft2)
    if channel == "grb":
        prep = prep_grb(wd, name, ra, dec, t0_met, ph_list=ph_list, ft2=ft2,
                        tstart_rel=prof["tstart_rel_s"],
                        tstop_rel=prof["tstop_rel_s"], roi=radius)
    else:
        prep = prep_sn(wd, name, ra, dec, met1, met2, ph_list=ph_list, ft2=ft2,
                       select_rad=radius, zmax=prof["zmax_deg"],
                       edisp_bins=prof["edisp_bins"],
                       gal_norm=prof["gal_norm"],
                       free_radius=prof["free_radius_deg"],
                       free_sources=prof["free_sources"])
    print(f"[prep] {prep['status']} (n_events={prep.get('n_events')})")
    if prep["status"] != "ok":
        sys.exit(1)

    rep = run_search(wd, ra, dec, t0_met, name=name, channel=channel)
    p = write_report(rep, wd / "rubinlat_report")
    print(f"[report] {p}")
    print(p.read_text())


if __name__ == "__main__":
    main()
