"""Time-authority tests: round-trips + leap-second awareness (no external anchors)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import timescale as ts  # noqa: E402


def test_round_trip_mjd_tai():
    t = ts.time_from_mjd_tai(61234.5)
    assert abs(ts.mjd_tai_from_time(t) - 61234.5) < 1e-9


def test_round_trip_met():
    t = ts.time_from_met(500_000_000.0)
    assert abs(ts.met_from_time(t) - 500_000_000.0) < 1e-6


def test_triple_is_self_consistent():
    trip = ts.triple_from_mjd_tai(61234.5)
    t_back = ts.time_from_utc_iso(trip["utc_iso"])
    assert abs(ts.met_from_time(t_back) - trip["met_s"]) < 1e-3
    assert abs(ts.mjd_tai_from_time(t_back) - trip["mjd_tai"]) < 1e-8


def test_leap_second_awareness():
    """Across the 2015-06-30 leap second, elapsed SI seconds exceed naive UTC
    arithmetic by exactly 1 s. If this fails, MET conversions are broken."""
    t1 = ts.time_from_utc_iso("2015-06-30T23:59:59.000")
    t2 = ts.time_from_utc_iso("2015-07-01T00:00:00.000")
    elapsed = ts.met_from_time(t2) - ts.met_from_time(t1)
    assert abs(elapsed - 2.0) < 1e-6  # 1 naive second + 1 leap second


def test_tai_utc_offset_present():
    """TAI-UTC = 37 s in the post-2017 era; sanity that scales are not conflated."""
    t = ts.time_from_utc_iso("2026-01-01T00:00:00.000")
    tai_mjd = ts.mjd_tai_from_time(t)
    utc_mjd = float(t.utc.mjd)
    assert abs((tai_mjd - utc_mjd) * 86400.0 - 37.0) < 1e-3
