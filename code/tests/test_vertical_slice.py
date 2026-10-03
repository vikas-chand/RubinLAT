"""M1a exit criterion: end-to-end vertical slice on a REAL recorded fixture,
rewritten to the hardened API (audit run 1). fixture -> RawMessage -> verified
promotion -> AlertEvent -> job/revision -> scheduled under a FakeClock with
mirror-derived horizons -> claimed attempt -> stub analysis -> schema-valid
LATJob + Result + Report. Every artifact validated against its contract."""
import json
import sys
import uuid as uuid_mod
from pathlib import Path

import numpy as np
import pytest
from astropy.io import fits

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import identity, ingest, schemas, scheduler, timescale, validators  # noqa: E402
from rubinlat.mirror import Mirror  # noqa: E402
from rubinlat.store import Store  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def _load(name):
    return json.loads((FIXTURES / name).read_text())


def _bintable(name, col, vals):
    hdu = fits.BinTableHDU.from_columns(
        [fits.Column(name=col, format="D", array=np.array(vals))])
    hdu.name = name
    return hdu


def _mirror_with_horizon(tmp_path, horizon_met):
    mir = Mirror(tmp_path / "mirror")
    tag = int(horizon_met)
    ft1 = tmp_path / f"ft1_{tag}.fits"; ft2 = tmp_path / f"ft2_{tag}.fits"
    fits.HDUList([fits.PrimaryHDU(), _bintable("EVENTS", "TIME",
                 [horizon_met - 500.0, horizon_met])]).writeto(ft1)
    fits.HDUList([fits.PrimaryHDU(), _bintable("SC_DATA", "STOP",
                 [horizon_met - 30.0, horizon_met])]).writeto(ft2)
    mir.sync_file("ft1.fits", lambda n: ft1.read_bytes())
    mir.sync_file("ft2.fits", lambda n: ft2.read_bytes())
    return mir


def test_vertical_slice_real_packet(tmp_path):
    packet = _load("rubin_alert_sample_v11_1.json")
    st = Store(str(tmp_path / "db.sqlite"))

    # level 0: RawMessage (RECEIVED)
    key = identity.kafka_key("lasair-lsst", "lasair_vchandSNe", 2, 42)
    elig, missing = ingest.extract_eligibility(packet)
    assert elig is not None and missing == []
    r = st.ingest_raw(key, "f" * 64, "2026-07-18T10:00:00.000Z",
                      "sn_candidates", "2026.07.a", None)
    assert r.state == "RECEIVED"

    # level 1: AlertEvent, schema-validated, then verified promotion
    event = ingest.alert_event(packet, key, "2026-07-18T10:00:00.000Z",
                               "2026.07.a", "SN", episode_id=0)
    schemas.validate("alertevent.schema", event)
    st.promote(r.key_str, event, "2026-07-18T10:00:05.000Z")
    assert st.message_state(r.key_str) == "PROMOTED"

    # levels 2-3: job + revision; scheduled under a FakeClock w/ mirror horizons
    t_ref_met = timescale.met_from_time(
        timescale.time_from_mjd_tai(event["t_ref"]["value_mjd_tai"]))
    w_start, w_stop = scheduler.resolve_window_met("SN_W1", t_ref_met)
    clock = scheduler.FakeClock(t_ref_met)

    # ONE mirror snapshot, taken once data covers the window, is used for BOTH
    # the revision fingerprint AND the analysis (run-2 new-1: no early/late split).
    clock.advance(365 * 86400.0 + scheduler.T_SETTLE_S + 1)
    mir = _mirror_with_horizon(tmp_path, clock.now_met())
    snapshot = mir.snapshot_sha256()

    lid = st.ensure_job(event["identity"]["diaObjectId"], 0, "SN",
                        "PROFILE_SN-r1", "SN_W1")
    exec_input = {
        "seed_ra_deg": event["eligibility"]["ra_deg"],
        "seed_dec_deg": event["eligibility"]["dec_deg"],
        "t_ref_value_mjd_tai": event["t_ref"]["value_mjd_tai"], "t_ref_revision": 0,
        "window_start_met": w_start, "window_stop_met": w_stop,
        "data_snapshot_sha256": snapshot,
        "analysis_manifest_version": "PROFILE_SN-r1/1",
        "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07",
                             "iso": "iso_P8R3_SOURCE_V3_v1"},
    }
    fp, created = st.add_revision(lid, exec_input)
    assert created

    # early: horizons behind window end -> WAIT_DATA (no snapshot needed)
    assert scheduler.decide(w_stop, scheduler.Horizons(t_ref_met, t_ref_met),
                            None) is scheduler.Decision.WAIT_DATA

    # analysis resolves data THROUGH the fingerprinted snapshot (run-2 #9/new-1)
    ft1 = mir.resolve(snapshot, "ft1.fits"); ft2 = mir.resolve(snapshot, "ft2.fits")
    h = scheduler.Horizons(Mirror.ft1_horizon_met(ft1), Mirror.ft2_horizon_met(ft2))
    assert scheduler.decide(w_stop, h, None) is scheduler.Decision.WAIT_EXPOSURE
    assert scheduler.decide(w_stop, h, 120000.0) is scheduler.Decision.RUN_FINAL
    st.set_finality(lid, fp, "FINAL")

    # level 4: claim (fencing token) -> stub analysis -> Result -> finish
    aid = st.new_attempt(lid, fp)
    token = st.claim_attempt("worker-1", now_met=clock.now_met(), lease_seconds=600.0)
    assert token.attempt_id == aid
    result = {
        "schema_version": "1", "attempt_id": aid,
        "logical_id": {"event": event["identity"], "channel": "SN",
                       "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
        "revision_fingerprint_sha256": fp, "outcome": "SUCCESS",
        "data_horizon": {"ft1_last_event_met": h.ft1_last_event_met,
                         "ft2_last_met": h.ft2_last_met,
                         "snapshot_utc": "2026-07-18T10:01:00.000Z"},
        "exposure_s": 120000.0,
        "likelihood": {"ts": 0.4, "index": None, "index_err": None, "flux": None,
                       "upper_limit": {"value": 3.1e-10, "cl": 0.95,
                                       "method": "profile", "units": "erg cm-2 s-1"},
                       "npred": 0.2,
                       "convergence": {"converged": True, "target_norm_at_lower_bound": True,
                                       "nuisance_params_at_bound": [], "residuals_ok": True},
                       "competing_source_test": {"ran": False}},
    }
    validators.validate_result(result)  # schema + finite-positive-exposure (run-2 #8)
    st.finish_attempt(token, "SUCCESS", "2026-07-18T10:02:00.000Z")

    # LATJob artifact — SEMANTICALLY validated: fingerprint must equal the hash
    # of execution_input (run-2 #2), not just schema-shape.
    latjob = {"schema_version": "1", "logical_id": result["logical_id"],
              "revisions": [{"fingerprint_sha256": fp, "execution_input": exec_input,
                             "status": "ACTIVE", "finality": "FINAL", "superseded_by": None,
                             "attempts": [{"attempt_id": aid, "lifecycle": "DONE",
                                           "outcome": "SUCCESS", "started_utc": None,
                                           "ended_utc": None, "error": None}]}]}
    validators.validate_latjob(latjob)

    # Report
    report = {
        "schema_version": "1", "report_id": str(uuid_mod.uuid4()),
        "generated_utc": "2026-07-18T10:02:00.000Z",
        "subject": {"kind": "event", "event": event["identity"], "channel": "SN"},
        "job_blocks": [{"logical_id": result["logical_id"],
                        "revision_fingerprint_sha256": fp, "finality": "FINAL",
                        "latest_outcome": "SUCCESS", "revision_status": "ACTIVE",
                        "superseded_by": None, "result_ref": "results/slice.json",
                        "trials_context": {"windows_searched": 1, "profiles_searched": 1}}],
        "data_horizon_utc": "2026-07-18T10:01:00.000Z",
        "regeneration": {"input_sha256s": [snapshot],
                         "pipeline_version": "0.1.0.dev0",
                         "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
    }
    validators.validate_report(report)  # schema + subject/job coherence (run-2 #6)
    st.close()


def test_vertical_slice_incomplete_path(tmp_path):
    """A packet stripped of object id -> INCOMPLETE message + message notice,
    never an event (audit runs 5-6)."""
    packet = _load("rubin_alert_sample_v11_1.json")
    broken = json.loads(json.dumps(packet))
    broken.get("diaSource", {}).pop("diaObjectId", None)
    broken.pop("diaObject", None)
    elig, missing = ingest.extract_eligibility(broken)
    assert elig is None and "diaObjectId" in missing

    st = Store(str(tmp_path / "db.sqlite"))
    key = identity.kafka_key("lasair-lsst", "lasair_vchandSNe", 2, 43)
    r = st.ingest_raw(key, "e" * 64, "2026-07-18T10:00:00.000Z", "sn_candidates",
                      "2026.07.a", missing, "2026-07-19T10:00:00.000Z")
    assert r.state == "INCOMPLETE"
    with pytest.raises(Exception):
        st.promote(r.key_str, ingest.alert_event(packet, key, "2026-07-18T10:00:00.000Z",
                   "2026.07.a", "SN", 0), "2026-07-18T10:00:05.000Z")

    notice = {"schema_version": "1", "report_id": str(uuid_mod.uuid4()),
              "generated_utc": "2026-07-18T10:05:00.000Z",
              "subject": {"kind": "message_notice", "raw_message_key": key,
                          "message_state": "INCOMPLETE", "missing_fields": missing},
              "job_blocks": None,
              "regeneration": {"input_sha256s": [], "pipeline_version": "0.1.0.dev0"}}
    schemas.validate("report.schema", notice)
    st.close()


def test_nulled_fixture_still_eligible():
    """Optionality applies to NON-eligibility fields only (F7 vs N4)."""
    packet = _load("rubin_alert_sample_v11_1_nulled.json")
    elig, missing = ingest.extract_eligibility(packet)
    assert elig is not None and missing == []
