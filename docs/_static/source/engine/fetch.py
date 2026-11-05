"""rubinlat fetch — LAT Data Server photon fetch for an arbitrary position.

Layer 2 of the pipeline: (ra, dec, t_window) -> FT1 chunk(s) + FT2 on disk.
Generalizes the validated stage2_submit_all.py / stage2_bulk_download.py pair
from LAT_Localization_Systematics:
  * submit  — astroquery.fermi LATDataQuery for any position/window/radius
  * poll    — watch the SSC result page until wget links appear
  * download— grab ALL PH chunks (long windows split server-side) + the SC file

Products land in <dest>/: ph_0000.fits[, ph_0001.fits, ...], ft2.fits,
ph_list.txt (an @-list for gtselect), and fetch_manifest.json. Downstream prep
always feeds gtselect "@ph_list.txt", so single- vs multi-chunk is transparent.

Public LAT data latency is ~8-12 h (mission design); a query for a window whose
end is more recent than that will come back empty or truncated — the caller
(orchestration layer) owns the T_alert + 12 h scheduling floor, not this module.
"""
from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass, asdict
from pathlib import Path

import requests

PH_RE = re.compile(
    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_PH[0-9]+\.fits")
SC_RE = re.compile(
    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_SC[0-9]+\.fits")

MET_EPOCH_MJD = 51910.0  # 2001-01-01 00:00:00 UTC

# Fermi MET counts true elapsed SI seconds since the epoch (leap seconds
# INCLUDED): anchor GRB 090902B trigger 2009-09-02T11:05:08.31 UTC =
# MET 273582310.31, which exceeds the naive day-count by exactly the two
# leap seconds inserted 2001-2009. astropy Time differences are SI seconds
# (TAI-based), so (t - epoch).sec reproduces the anchor. LSST epochs
# (midpointMjdTai) are TAI and must be converted with scale='tai'
# (codex M1b run-1 finding: treating them as UTC shifts MET by ~37 s).


def _met_epoch():
    from astropy.time import Time
    return Time("2001-01-01T00:00:00", scale="utc")


def mjd_to_met(mjd: float, scale: str = "utc") -> float:
    from astropy.time import Time
    return float((Time(mjd, format="mjd", scale=scale) - _met_epoch()).sec)


def met_to_mjd(met: float, scale: str = "utc") -> float:
    from astropy.time import Time, TimeDelta
    t = _met_epoch() + TimeDelta(met, format="sec")
    return float(getattr(t, scale).mjd)


def met_now() -> float:
    from astropy.time import Time
    return float((Time.now() - _met_epoch()).sec)


@dataclass
class FetchResult:
    name: str
    query_url: str
    status: str            # "ok" | "cached" | error string
    ph_files: list
    ft2: str | None
    n_ph_chunks: int
    dest: str


def submit(ra: float, dec: float, radius_deg: float,
           met_start: float, met_stop: float,
           emin_mev: float = 100.0, emax_mev: float = 1e5) -> str:
    """Submit a LATDataQuery; return the result-page URL (processing is async
    server-side — pair with poll_download)."""
    from astropy.coordinates import SkyCoord
    import astropy.units as u
    from astroquery.fermi import FermiLAT
    try:
        from engine.fssc_rate import reserve
    except ImportError:  # legacy script mode
        from fssc_rate import reserve
    reserve()
    return FermiLAT.query_object_async(
        SkyCoord(ra * u.deg, dec * u.deg, frame="fk5"),
        searchradius=str(radius_deg),
        obsdates=f"{met_start}, {met_stop}", timesys="MET",
        energyrange_MeV=f"{emin_mev:.0f}, {emax_mev:.0f}",
        LATdatatype="Photon", spacecraftdata=True)


def poll_download(name: str, query_url: str, dest: Path,
                  max_wait_min: float = 45.0, poll_s: float = 45.0) -> FetchResult:
    """Poll the result page; once ready, download every PH chunk + the SC file."""
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    manifest = dest / "fetch_manifest.json"
    if manifest.exists():
        prior = json.loads(manifest.read_text())
        if prior.get("status") == "ok":
            return FetchResult(**{**prior, "status": "cached"})

    t0 = time.time()
    while True:
        try:
            html = requests.get(query_url, timeout=30).text
        except Exception as e:
            return FetchResult(name, query_url, f"poll_error: {e}", [], None, 0, str(dest))
        if "wget" in html:
            ph_urls = sorted(set(PH_RE.findall(html)))
            sc_urls = sorted(set(SC_RE.findall(html)))
            if not ph_urls or not sc_urls:
                return FetchResult(name, query_url, "no_PH_SC_links", [], None, 0, str(dest))
            ph_files = []
            try:
                for i, u_ in enumerate(ph_urls):
                    p = dest / f"ph_{i:04d}.fits"
                    p.write_bytes(requests.get(u_, timeout=1200).content)
                    ph_files.append(str(p))
                ft2 = dest / "ft2.fits"
                ft2.write_bytes(requests.get(sc_urls[0], timeout=1200).content)
            except Exception as e:
                return FetchResult(name, query_url, f"download_error: {e}",
                                   ph_files, None, len(ph_files), str(dest))
            (dest / "ph_list.txt").write_text("\n".join(ph_files) + "\n")
            res = FetchResult(name, query_url, "ok", ph_files, str(ft2),
                              len(ph_files), str(dest))
            manifest.write_text(json.dumps(asdict(res), indent=2))
            return res
        if (time.time() - t0) / 60.0 > max_wait_min:
            return FetchResult(name, query_url, f"timeout_{max_wait_min:.0f}min",
                               [], None, 0, str(dest))
        time.sleep(poll_s)


def fetch(name: str, ra: float, dec: float, radius_deg: float,
          met_start: float, met_stop: float, dest: Path,
          max_wait_min: float = 45.0) -> FetchResult:
    """submit + poll + download, cache-aware (reuses a prior 'ok' manifest)."""
    dest = Path(dest)
    manifest = dest / "fetch_manifest.json"
    if manifest.exists():
        prior = json.loads(manifest.read_text())
        if prior.get("status") == "ok":
            return FetchResult(**{**prior, "status": "cached"})
    url = submit(ra, dec, radius_deg, met_start, met_stop)
    return poll_download(name, url, dest, max_wait_min=max_wait_min)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Fetch LAT FT1/FT2 for a position+window.")
    ap.add_argument("name"); ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
    ap.add_argument("met_start", type=float); ap.add_argument("met_stop", type=float)
    ap.add_argument("--radius", type=float, default=15.0)
    ap.add_argument("--dest", default=None)
    ap.add_argument("--url", default=None, help="poll an already-submitted query URL")
    a = ap.parse_args()
    from paths import FETCH
    dest = Path(a.dest) if a.dest else FETCH / a.name
    if a.url:
        r = poll_download(a.name, a.url, dest)
    else:
        r = fetch(a.name, a.ra, a.dec, a.radius, a.met_start, a.met_stop, dest)
    print(json.dumps(asdict(r), indent=2))
