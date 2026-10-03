"""One tested conversion authority for time scales (PROJECT_BRIEF v8 §5).

Rubin supplies MJD(TAI); Fermi tools use MET; humans use UTC. Every derived
time in the pipeline names its scale, and every conversion goes through this
module (leap-second aware via astropy).

Fermi MET: continuous SI seconds elapsed since 2001-01-01T00:00:00.000 UTC.
Because astropy Time subtraction is performed on a continuous scale, leap
seconds inserted after the epoch are correctly included in the elapsed count.
"""
from __future__ import annotations

from astropy.time import Time, TimeDelta

MET_EPOCH = Time("2001-01-01T00:00:00.000", scale="utc")


def time_from_mjd_tai(mjd_tai: float) -> Time:
    return Time(mjd_tai, format="mjd", scale="tai")


def time_from_utc_iso(utc_iso: str) -> Time:
    return Time(utc_iso, format="isot", scale="utc")


def time_from_met(met_s: float) -> Time:
    # NB: a bare float added to Time is interpreted as DAYS — always use an
    # explicit TimeDelta in seconds (caught by test_round_trip_met).
    return MET_EPOCH + TimeDelta(met_s, format="sec")


def met_from_time(t: Time) -> float:
    """Elapsed SI seconds since the Fermi epoch (leap-second aware)."""
    return float((t - MET_EPOCH).sec)


def mjd_tai_from_time(t: Time) -> float:
    return float(t.tai.mjd)


def utc_iso_from_time(t: Time) -> str:
    # RFC-3339: an explicit UTC designator is required (the schema format
    # checker rejects a naive timestamp). astropy isot omits it.
    return str(t.utc.isot) + "Z"


def time_triple(t: Time) -> dict:
    """The schema `timeTriple`: every derived time names its scale."""
    return {
        "mjd_tai": mjd_tai_from_time(t),
        "utc_iso": utc_iso_from_time(t),
        "met_s": met_from_time(t),
    }


def triple_from_mjd_tai(mjd_tai: float) -> dict:
    return time_triple(time_from_mjd_tai(mjd_tai))
