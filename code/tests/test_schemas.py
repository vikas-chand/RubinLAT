"""Schema validation suite (M1a). Rejection cases are audit regressions:
each encodes a finding from M0 (runs 3-8) or M1a (run 1) as a machine check.
Timestamps are RFC-3339 (Z suffix) — the format checker is now enforced (M1a #6).
"""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import schemas  # noqa: E402

KAFKA_KEY = {"transport": "kafka", "source": "lasair-lsst", "topic": "lasair_vchandFastOrphans",
             "partition": 3, "offset": 918273}
EVENT_REF = {"diaObjectId": "3100448899001", "episodeId": 0}
TRIPLE = {"mjd_tai": 61234.5, "utc_iso": "2026-07-17T11:59:18.000Z", "met_s": 806932795.0}

RAWMSG_OK = {
    "schema_version": "1", "key": KAFKA_KEY,
    "received_utc": "2026-07-17T12:00:01.000Z", "payload_sha256": "a" * 64,
    "admitting_filter": {"filter_name": "fast_orphans", "policy_version": "2026.07.a"},
    "state": "PROMOTED",
    "promotion": {"event": EVENT_REF, "promoted_utc": "2026-07-17T12:00:02.000Z"},
}
ALERT_OK = {
    "schema_version": "1", "identity": EVENT_REF,
    "provenance": {"raw_message_key": KAFKA_KEY, "received_utc": "2026-07-17T12:00:01.000Z",
                   "admitting_policy_version": "2026.07.a"},
    "eligibility": {"ra_deg": 154.773, "dec_deg": 46.453, "epoch": TRIPLE},
    "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61230.0, "revision": 0},
}
EXEC_INPUT = {
    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
    "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07"},
}
JOB_OK = {
    "schema_version": "1",
    "logical_id": {"event": EVENT_REF, "channel": "SN",
                   "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
    "revisions": [{
        "fingerprint_sha256": "c" * 64, "execution_input": EXEC_INPUT,
        "status": "ACTIVE", "finality": "PROVISIONAL", "superseded_by": None,
        "attempts": [{"attempt_id": "12345678-1234-1234-1234-123456789abc",
                      "lifecycle": "DONE", "outcome": "SUCCESS",
                      "started_utc": None, "ended_utc": None, "error": None}],
    }],
}
RESULT_OK = {
    "schema_version": "1", "attempt_id": "12345678-1234-1234-1234-123456789abc",
    "logical_id": JOB_OK["logical_id"], "revision_fingerprint_sha256": "c" * 64,
    "outcome": "SUCCESS",
    "data_horizon": {"ft1_last_event_met": 809100000.0, "ft2_last_met": 809101000.0,
                     "snapshot_utc": "2026-07-17T12:00:00.000Z"},
    "exposure_s": 250000.0,
    "likelihood": {"ts": 33.0, "index": -2.17, "index_err": 0.23, "flux": None,
                   "upper_limit": None, "npred": 12.0,
                   "convergence": {"converged": True, "target_norm_at_lower_bound": False,
                                   "nuisance_params_at_bound": [], "residuals_ok": True},
                   "competing_source_test": {"ran": True, "freed_sources": ["4FGL J1010.8+4632"],
                                             "seed_beats_known": True, "delta_ts_vs_known": 18.2}},
}
REPORT_OK = {
    "schema_version": "1", "report_id": "12345678-1234-1234-1234-123456789abc",
    "generated_utc": "2026-07-17T13:00:00.000Z",
    "subject": {"kind": "event", "event": EVENT_REF, "channel": "SN"},
    "job_blocks": [{"logical_id": JOB_OK["logical_id"], "revision_fingerprint_sha256": "c" * 64,
                    "finality": "PROVISIONAL", "latest_outcome": "SUCCESS",
                    "revision_status": "ACTIVE", "superseded_by": None,
                    "result_ref": "results/xyz.json",
                    "trials_context": {"windows_searched": 5, "profiles_searched": 1}}],
    "data_horizon_utc": "2026-07-17T13:00:00.000Z",
    "regeneration": {"input_sha256s": ["b" * 64], "pipeline_version": "0.1.0.dev0",
                     "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
}


@pytest.mark.parametrize("name,fixture", [
    ("rawmessage.schema", RAWMSG_OK), ("alertevent.schema", ALERT_OK),
    ("latjob.schema", JOB_OK), ("result.schema", RESULT_OK), ("report.schema", REPORT_OK)])
def test_golden_fixture_valid(name, fixture):
    schemas.validate(name, fixture)


def test_received_state_has_no_promotion():
    m = copy.deepcopy(RAWMSG_OK); m["state"] = "RECEIVED"; m["promotion"] = None
    schemas.validate("rawmessage.schema", m)
    m["promotion"] = {"event": EVENT_REF, "promoted_utc": "2026-07-17T12:00:02.000Z"}
    assert not schemas.is_valid("rawmessage.schema", m)


def test_kafka_key_without_partition_rejected():
    m = copy.deepcopy(RAWMSG_OK); del m["key"]["partition"]
    assert not schemas.is_valid("rawmessage.schema", m)


def test_promoted_message_requires_promotion_link():
    m = copy.deepcopy(RAWMSG_OK); m["promotion"] = None
    assert not schemas.is_valid("rawmessage.schema", m)


def test_incomplete_message_cannot_carry_promotion():
    m = copy.deepcopy(RAWMSG_OK); m["state"] = "INCOMPLETE"
    m["enrichment"] = {"attempts": 1, "deadline_utc": "2026-07-18T12:00:01.000Z"}
    assert not schemas.is_valid("rawmessage.schema", m)
    m["promotion"] = None
    schemas.validate("rawmessage.schema", m)


def test_alertevent_provenance_requires_full_tagged_key():
    a = copy.deepcopy(ALERT_OK); del a["provenance"]["raw_message_key"]["partition"]
    assert not schemas.is_valid("alertevent.schema", a)


def test_alertevent_eligibility_required():
    a = copy.deepcopy(ALERT_OK); del a["eligibility"]["ra_deg"]
    assert not schemas.is_valid("alertevent.schema", a)


def test_bad_datetime_format_rejected():
    """M1a #6: format checker is now enforced."""
    a = copy.deepcopy(ALERT_OK); a["provenance"]["received_utc"] = "not-a-date"
    assert not schemas.is_valid("alertevent.schema", a)


def test_superseded_revision_must_name_successor():
    j = copy.deepcopy(JOB_OK); j["revisions"][0]["status"] = "SUPERSEDED"
    j["revisions"][0]["superseded_by"] = None
    assert not schemas.is_valid("latjob.schema", j)
    j["revisions"][0]["superseded_by"] = "d" * 64
    schemas.validate("latjob.schema", j)


def test_active_revision_cannot_have_successor():
    j = copy.deepcopy(JOB_OK); j["revisions"][0]["superseded_by"] = "d" * 64
    assert not schemas.is_valid("latjob.schema", j)


def test_execution_input_requires_seed_position():
    j = copy.deepcopy(JOB_OK); del j["revisions"][0]["execution_input"]["seed_ra_deg"]
    assert not schemas.is_valid("latjob.schema", j)


def test_success_result_cannot_have_nuisance_at_bound():
    r = copy.deepcopy(RESULT_OK)
    r["likelihood"]["convergence"]["nuisance_params_at_bound"] = ["gll_iem_v07_Norm"]
    assert not schemas.is_valid("result.schema", r)


def test_null_boundary_success_requires_upper_limit():
    """M1a #6: the N3 UL path is now schema-enforced, not just intended."""
    r = copy.deepcopy(RESULT_OK); r["likelihood"]["ts"] = 0.1
    r["likelihood"]["convergence"]["target_norm_at_lower_bound"] = True
    r["likelihood"]["upper_limit"] = None
    assert not schemas.is_valid("result.schema", r)  # null-boundary SUCCESS w/o UL -> invalid
    r["likelihood"]["upper_limit"] = {"value": 4.5e-10, "cl": 0.95,
                                      "method": "profile", "units": "erg cm-2 s-1"}
    schemas.validate("result.schema", r)


def test_no_exposure_result_carries_no_likelihood():
    r = copy.deepcopy(RESULT_OK); r["outcome"] = "NO_EXPOSURE"
    assert not schemas.is_valid("result.schema", r)
    r["likelihood"] = None; r["exposure_s"] = 0
    schemas.validate("result.schema", r)


def test_event_report_requires_horizon_and_manifests():
    """M1a #6: event reports must carry data horizon + manifest versions."""
    rep = copy.deepcopy(REPORT_OK); del rep["data_horizon_utc"]
    assert not schemas.is_valid("report.schema", rep)
    rep = copy.deepcopy(REPORT_OK); del rep["regeneration"]["analysis_manifest_versions"]
    assert not schemas.is_valid("report.schema", rep)


def test_report_superseded_block_needs_successor():
    """M1a #5: report-level supersession pointer rule."""
    rep = copy.deepcopy(REPORT_OK)
    rep["job_blocks"][0]["revision_status"] = "SUPERSEDED"
    rep["job_blocks"][0]["superseded_by"] = None
    assert not schemas.is_valid("report.schema", rep)
    rep["job_blocks"][0]["superseded_by"] = "d" * 64
    schemas.validate("report.schema", rep)


def test_message_notice_report_cannot_carry_job_blocks():
    rep = copy.deepcopy(REPORT_OK)
    rep["subject"] = {"kind": "message_notice", "raw_message_key": KAFKA_KEY,
                     "message_state": "INCOMPLETE", "missing_fields": ["diaObjectId"]}
    assert not schemas.is_valid("report.schema", rep)
    rep["job_blocks"] = None
    schemas.validate("report.schema", rep)
