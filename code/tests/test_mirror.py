"""Mirror tests: content-addressed immutable snapshots, healing, horizons
(M1a audit finding 9)."""
import sys
from pathlib import Path

import numpy as np
from astropy.io import fits

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat.mirror import Mirror  # noqa: E402


def _fetcher(payloads):
    def fetch(name):
        return payloads[name]
    return fetch


def test_sync_idempotent(tmp_path):
    m = Mirror(tmp_path / "mirror")
    f = _fetcher({"weekly/w900.fits": b"AAAA"})
    r1 = m.sync_file("weekly/w900.fits", f)
    r2 = m.sync_file("weekly/w900.fits", f)
    assert r1.changed and not r2.changed and r1.sha256 == r2.sha256


def test_regenerated_weekly_keeps_old_bytes(tmp_path):
    """FSSC regenerates the current-week file; the OLD snapshot's bytes must
    survive (a prior revision fingerprint referenced them)."""
    m = Mirror(tmp_path / "mirror")
    r1 = m.sync_file("w900.fits", _fetcher({"w900.fits": b"AAAA"}))
    snap1 = m.snapshot_sha256()
    r2 = m.sync_file("w900.fits", _fetcher({"w900.fits": b"BBBB"}))
    snap2 = m.snapshot_sha256()
    assert r2.changed and r2.sha256 != r1.sha256 and snap1 != snap2
    # old object still present and intact
    old_obj = (tmp_path / "mirror" / "objects" / r1.sha256)
    assert old_obj.exists() and old_obj.read_bytes() == b"AAAA"


def test_corruption_detected_and_healed(tmp_path):
    """M1a #9: corrupt the stored object; verify flags it; identical re-sync heals."""
    m = Mirror(tmp_path / "mirror")
    r = m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    assert m.verify() == []
    (tmp_path / "mirror" / "objects" / r.sha256).write_bytes(b"corrupt")
    assert m.verify() == ["a.fits"]
    r2 = m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    assert r2.healed and m.verify() == []
    assert m.path_for("a.fits").read_bytes() == b"data"


def test_path_for_raises_on_missing_object(tmp_path):
    m = Mirror(tmp_path / "mirror")
    r = m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    (tmp_path / "mirror" / "objects" / r.sha256).unlink()
    import pytest
    with pytest.raises(IOError):
        m.path_for("a.fits")


def _write_ft1(path, times):
    hdu = fits.BinTableHDU.from_columns(
        [fits.Column(name="TIME", format="D", array=np.array(times))])
    hdu.name = "EVENTS"
    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(path)


def _write_ft2(path, stops):
    hdu = fits.BinTableHDU.from_columns(
        [fits.Column(name="STOP", format="D", array=np.array(stops))])
    hdu.name = "SC_DATA"
    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(path)


def test_horizons_from_fits(tmp_path):
    ft1 = tmp_path / "ft1.fits"; ft2 = tmp_path / "ft2.fits"
    _write_ft1(ft1, [1000.0, 2500.5, 1999.0]); _write_ft2(ft2, [3000.0, 3600.0])
    assert Mirror.ft1_horizon_met(ft1) == 2500.5
    assert Mirror.ft2_horizon_met(ft2) == 3600.0
