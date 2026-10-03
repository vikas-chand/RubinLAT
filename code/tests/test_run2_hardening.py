"""Regression tests for the M1a audit run-2 findings (the 'grind to PASS' pass)."""
import copy
import json
import multiprocessing as mp
import os
import signal
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import avro_check, identity, ingest, manifests, validators  # noqa: E402
from rubinlat.mirror import Mirror  # noqa: E402
from rubinlat.store import IntegrityError, ReplayConflict, Store  # noqa: E402
from rubinlat import schemas  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures"
EXEC_INPUT = {
    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453, "t_ref_value_mjd_tai": 61230.0,
    "t_ref_revision": 0, "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
    "catalog_versions": {"4fgl": "DR4"}}

_EVREF = {"diaObjectId": "3100448899001", "episodeId": 0}
_KKEY = {"transport": "kafka", "source": "lasair-lsst", "topic": "t", "partition": 3, "offset": 918273}
def _alert_ok():
    return {"schema_version": "1", "identity": _EVREF,
            "provenance": {"raw_message_key": _KKEY, "received_utc": "2026-07-17T12:00:01.000Z",
                           "admitting_policy_version": "2026.07.a"},
            "eligibility": {"ra_deg": 154.773, "dec_deg": 46.453,
                            "epoch": {"mjd_tai": 61234.5, "utc_iso": "2026-07-17T11:59:18.000Z", "met_s": 8e8}},
            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61230.0, "revision": 0}}
def _job_ok():
    return {"schema_version": "1",
            "logical_id": {"event": _EVREF, "channel": "SN", "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
            "revisions": [{"fingerprint_sha256": "c"*64, "execution_input": dict(EXEC_INPUT),
                           "status": "ACTIVE", "finality": "PROVISIONAL", "superseded_by": None, "attempts": []}]}
def _report_ok():
    return {"schema_version": "1", "report_id": "12345678-1234-1234-1234-123456789abc",
            "generated_utc": "2026-07-17T13:00:00.000Z",
            "subject": {"kind": "event", "event": _EVREF, "channel": "SN"},
            "job_blocks": [{"logical_id": _job_ok()["logical_id"], "revision_fingerprint_sha256": "c"*64,
                            "finality": "PROVISIONAL", "latest_outcome": "SUCCESS", "revision_status": "ACTIVE",
                            "superseded_by": None, "result_ref": None,
                            "trials_context": {"windows_searched": 1, "profiles_searched": 1}}],
            "data_horizon_utc": "2026-07-17T13:00:00.000Z",
            "regeneration": {"input_sha256s": ["b"*64], "pipeline_version": "0.1.0.dev0",
                             "analysis_manifest_versions": ["PROFILE_SN-r1/1"]}}


def _event_doc(dia, key, ch="SN", recv="2026-07-18T00:00:00.000Z", pol="v"):
    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": 0},
            "provenance": {"raw_message_key": key, "received_utc": recv,
                           "admitting_policy_version": pol},
            "eligibility": {"ra_deg": 1.0, "dec_deg": 2.0,
                            "epoch": {"mjd_tai": 61000.0, "utc_iso": recv, "met_s": 8e8}},
            "channel": ch, "t_ref": {"kind": "T_EXP" if ch == "SN" else "T_ALERT",
                                     "value_mjd_tai": 61000.0, "revision": 0}}


# --- #new-2: durable bytes + replay-conflict rejection ------------------------

def test_replay_conflict_rejected(tmp_path):
    st = Store(str(tmp_path / "db"))
    k = identity.kafka_key("lasair", "t", 0, 1)
    st.ingest_raw(k, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None, payload_bytes=b"orig")
    # same key, DIFFERENT payload hash -> conflict, not silent accept
    with pytest.raises(ReplayConflict):
        st.ingest_raw(k, "c" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    assert st.payload_bytes(identity.key_str(k)) == b"orig"
    st.close()


def test_enrichment_incomplete_to_received_to_promoted(tmp_path):
    st = Store(str(tmp_path / "db"))
    k = identity.kafka_key("lasair", "t", 0, 1)
    r = st.ingest_raw(k, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", ["diaObjectId"],
                      "2026-07-19T00:00:00.000Z")
    assert r.state == "INCOMPLETE"
    st.enrich_resolve(r.key_str, "d" * 64, payload_bytes=b"enriched")
    assert st.message_state(r.key_str) == "RECEIVED"
    st.promote(r.key_str, _event_doc("OBJ", k), "2026-07-18T00:01:00.000Z")
    assert st.message_state(r.key_str) == "PROMOTED"
    st.close()


# --- #new-4: event-to-job channel integrity ----------------------------------

def test_sn_event_cannot_make_grb_job(tmp_path):
    st = Store(str(tmp_path / "db"))
    k = identity.kafka_key("lasair", "t", 0, 1)
    r = st.ingest_raw(k, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    st.promote(r.key_str, _event_doc("OBJ", k, ch="SN"), "2026-07-18T00:01:00.000Z")
    with pytest.raises(IntegrityError):
        st.ensure_job("OBJ", 0, "GRB_LIKE", "PROFILE_GRB-r1", "GRB_W1")
    st.close()


def test_conflicting_event_channel_rejected(tmp_path):
    st = Store(str(tmp_path / "db"))
    k1 = identity.kafka_key("lasair", "t", 0, 1)
    k2 = identity.kafka_key("lasair", "t", 0, 2)
    r1 = st.ingest_raw(k1, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    st.promote(r1.key_str, _event_doc("OBJ", k1, ch="SN"), "2026-07-18T00:01:00.000Z")
    r2 = st.ingest_raw(k2, "b" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    with pytest.raises(IntegrityError):  # same (OBJ,0) but GRB channel
        st.promote(r2.key_str, _event_doc("OBJ", k2, ch="GRB_LIKE"), "2026-07-18T00:01:01.000Z")
    st.close()


# --- #new-3: real SIGKILL worker + lease reclaim ------------------------------

def _kill_worker(path, lid, fp, ready_file):
    s = Store(path)
    tok = s.claim_attempt("kamikaze", now_met=0.0, lease_seconds=1.0)
    Path(ready_file).write_text(tok.attempt_id)
    s.db.commit()
    os.kill(os.getpid(), signal.SIGKILL)  # die mid-attempt, lease held


def test_real_sigkill_then_reclaim(tmp_path):
    path = str(tmp_path / "db")
    s = Store(path)
    k = identity.kafka_key("lasair", "t", 0, 1)
    r = s.ingest_raw(k, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    s.promote(r.key_str, _event_doc("OBJ", k), "2026-07-18T00:01:00.000Z")
    lid = s.ensure_job("OBJ", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = s.add_revision(lid, dict(EXEC_INPUT))
    s.new_attempt(lid, fp)
    s.close()
    ready = tmp_path / "ready.txt"
    p = mp.get_context("fork").Process(target=_kill_worker, args=(path, lid, fp, str(ready)))
    p.start(); p.join(timeout=30)
    assert p.exitcode == -signal.SIGKILL  # genuinely SIGKILLed
    claimed_id = ready.read_text()
    s2 = Store(path)  # supervisor restarts
    assert s2.requeue_stale(now_met=100.0) == 1  # dead worker's lease reclaimed
    tok = s2.claim_attempt("survivor", now_met=101.0, lease_seconds=300.0)
    assert tok.attempt_id == claimed_id and tok.generation == 1
    s2.finish_attempt(tok, "SUCCESS")
    s2.close()


# --- #9/new-1: snapshot resolver through immutable snapshot -------------------

def test_snapshot_resolves_old_bytes_after_pointer_moves(tmp_path):
    mir = Mirror(tmp_path / "mirror")
    mir.sync_file("w.fits", lambda n: b"OLD")
    snap_old = mir.snapshot_sha256()
    mir.sync_file("w.fits", lambda n: b"NEW")  # current pointer moves
    snap_new = mir.snapshot_sha256()
    assert snap_old != snap_new
    assert mir.resolve(snap_old, "w.fits").read_bytes() == b"OLD"  # old still resolvable
    assert mir.resolve(snap_new, "w.fits").read_bytes() == b"NEW"


# --- #12: avro strictness (bool != numeric; object diaObjectId) --------------

def test_boolean_ra_rejected():
    schema = avro_check.load_record_schema(FIX / "avsc_v11_1" / "lsst.v11_1.diaSource.avsc")
    src = json.loads((FIX / "rubin_alert_sample_v11_1.json").read_text())["diaSource"]
    src = dict(src); src["ra"] = True   # bool masquerading as double
    problems = avro_check.validate_record(src, schema)
    assert any("ra" in p for p in problems)


def test_ingest_gate_rejects_bad_packet():
    packet = json.loads((FIX / "rubin_alert_sample_v11_1.json").read_text())
    bad = copy.deepcopy(packet); bad["diaSource"]["ra"] = True
    with pytest.raises(ingest.PacketSchemaError):
        ingest.gate_packet(bad)


# --- #11: content-bound manifest version -------------------------------------

def test_version_is_content_bound():
    v = manifests.version_of("PROFILE_SN-r1")
    assert v.startswith("PROFILE_SN-r1/1+") and len(v.split("+")[1]) == 12


# --- #4: classification taxonomy enum ----------------------------------------

def test_arbitrary_category_rejected():
    a = _alert_ok()
    a["classification"] = {"source": "sherlock", "category": "BANANA"}
    assert not schemas.is_valid("alertevent.schema", a)
    a["classification"]["category"] = "SLSN"
    schemas.validate("alertevent.schema", a)


# --- #2/#6: semantic validators ----------------------------------------------

def test_latjob_fingerprint_must_match_input():
    j = _job_ok()
    j["revisions"][0]["execution_input"] = EXEC_INPUT
    j["revisions"][0]["fingerprint_sha256"] = "0" * 64  # wrong hash
    with pytest.raises(validators.SemanticError):
        validators.validate_latjob(j)
    j["revisions"][0]["fingerprint_sha256"] = identity.revision_fingerprint(EXEC_INPUT)
    j["revisions"][0]["attempts"] = []
    validators.validate_latjob(j)


def test_report_subject_job_channel_mismatch_rejected():
    rep = _report_ok()
    rep["job_blocks"][0]["logical_id"]["channel"] = "GRB_LIKE"  # subject is SN
    with pytest.raises(validators.SemanticError):
        validators.validate_report(rep)
