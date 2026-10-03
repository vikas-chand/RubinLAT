"""Baseline observability + cross-partition promotion-link integrity (M1a)."""
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import identity, observability  # noqa: E402
from rubinlat.store import Store  # noqa: E402


def _event_doc(dia, key):
    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": 0},
            "provenance": {"raw_message_key": key, "received_utc": "2026-07-18T00:00:00.000Z",
                           "admitting_policy_version": "v"},
            "eligibility": {"ra_deg": 1.0, "dec_deg": 2.0,
                            "epoch": {"mjd_tai": 61000.0, "utc_iso": "2026-07-18T00:00:00.000Z",
                                      "met_s": 800000000.0}},
            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61000.0, "revision": 0}}


def test_structured_log_line():
    buf = io.StringIO()
    rec = observability.log_event("attempt_done", stream=buf, attempt_id="x", outcome="SUCCESS")
    parsed = json.loads(buf.getvalue())
    assert parsed["kind"] == "attempt_done" and parsed["outcome"] == "SUCCESS"
    assert rec["attempt_id"] == "x"


def test_store_metrics_counts(tmp_path):
    st = Store(str(tmp_path / "db.sqlite"))
    key = identity.kafka_key("lasair", "t", 0, 1)
    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    st.promote(r.key_str, _event_doc("obj", key), "2026-07-18T00:00:05.000Z")
    lid = st.ensure_job("obj", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = st.add_revision(lid, {
        "seed_ra_deg": 1.0, "seed_dec_deg": 2.0, "t_ref_value_mjd_tai": 61000.0,
        "t_ref_revision": 0, "window_start_met": 0.0, "window_stop_met": 1.0,
        "data_snapshot_sha256": "b" * 64,
        "analysis_manifest_version": "PROFILE_SN-r1/1", "catalog_versions": {}})
    st.new_attempt(lid, fp)
    m = observability.store_metrics(st)
    assert m["queued_depth"] == 1
    assert m["messages"]["PROMOTED"] == 1
    assert m["revisions"]["ACTIVE"] == 1
    assert m["attempt_lifecycle"]["QUEUED"] == 1
    st.close()


def test_cross_partition_promotion_link_integrity(tmp_path):
    """M1a run-1 finding 1: distinct events, correctly-linked provenance,
    no cross-contamination — asserted on the persisted event docs, not {}."""
    st = Store(str(tmp_path / "db.sqlite"))
    k0 = identity.kafka_key("lasair", "t", 0, 500)
    k1 = identity.kafka_key("lasair", "t", 1, 500)
    r0 = st.ingest_raw(k0, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    r1 = st.ingest_raw(k1, "b" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    st.promote(r0.key_str, _event_doc("objA", k0), "2026-07-18T00:01:00.000Z")
    st.promote(r1.key_str, _event_doc("objB", k1), "2026-07-18T00:01:01.000Z")
    # each event's stored provenance points back to its own message key
    ea = json.loads(st.db.execute("SELECT event_json FROM events WHERE dia_object_id='objA'").fetchone()[0])
    eb = json.loads(st.db.execute("SELECT event_json FROM events WHERE dia_object_id='objB'").fetchone()[0])
    assert identity.key_str(ea["provenance"]["raw_message_key"]) == r0.key_str
    assert identity.key_str(eb["provenance"]["raw_message_key"]) == r1.key_str
    assert ea["provenance"]["raw_message_key"]["partition"] == 0
    assert eb["provenance"]["raw_message_key"]["partition"] == 1
    st.close()
