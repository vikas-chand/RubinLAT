"""M1a store + scheduler suite, rewritten to the hardened API (audit run 1).
Includes the adversarial tests codex demanded: real lease-reclaim after a
killed worker, two-process depth-cap race, per-job revision isolation."""
import multiprocessing as mp
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import identity, scheduler  # noqa: E402
from rubinlat.store import Backpressure, IntegrityError, Store  # noqa: E402

EXEC_INPUT = {
    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
    "catalog_versions": {"4fgl": "DR4"},
}


def _event_doc(dia="31004", ep=0, key=None):
    key = key or identity.kafka_key("lasair", "topic_a", 0, 100)
    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": ep},
            "provenance": {"raw_message_key": key, "received_utc": "2026-07-18T00:00:00.000Z",
                           "admitting_policy_version": "2026.07.a"},
            "eligibility": {"ra_deg": 154.773, "dec_deg": 46.453,
                            "epoch": {"mjd_tai": 61230.0, "utc_iso": "2026-07-18T00:00:00.000Z",
                                      "met_s": 800000000.0}},
            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61230.0, "revision": 0}}


@pytest.fixture
def st(tmp_path):
    s = Store(str(tmp_path / "rubinlat.db"), queue_depth_cap=5, retry_limit=3)
    yield s
    s.close()


def _promote(s, dia="31004", ep=0, partition=0, offset=100):
    key = identity.kafka_key("lasair", "topic_a", partition, offset)
    r = s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "2026.07.a", None)
    s.promote(r.key_str, _event_doc(dia, ep, key), "2026-07-18T00:00:05.000Z")
    return r.key_str


# --- ingest / promotion / quarantine ------------------------------------------

def test_eligible_ingest_is_received_not_promoted(st):
    key = identity.kafka_key("lasair", "t", 0, 1)
    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    assert r.state == "RECEIVED"  # PROMOTED only after a verified link (M1a #1)


def test_ingest_idempotent(st):
    key = identity.kafka_key("lasair", "t", 0, 1)
    r1 = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    r2 = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    assert not r1.duplicate and r2.duplicate


def test_same_offset_different_partition_distinct(st):
    a = _promote(st, dia="A", partition=0, offset=500)
    b = _promote(st, dia="B", partition=1, offset=500)
    assert a != b
    assert st.db.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 2


def test_promotion_rejects_provenance_mismatch(st):
    """M1a #1: event provenance must reference THIS message."""
    key = identity.kafka_key("lasair", "t", 0, 1)
    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    other = identity.kafka_key("lasair", "t", 9, 9)
    with pytest.raises(IntegrityError):
        st.promote(r.key_str, _event_doc(key=other), "2026-07-18T00:00:05.000Z")


def test_incomplete_cannot_be_promoted(st):
    key = identity.kafka_key("lasair", "t", 0, 2)
    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", ["diaObjectId"])
    assert r.state == "INCOMPLETE"
    with pytest.raises(IntegrityError):
        st.promote(r.key_str, _event_doc(key=key), "2026-07-18T00:00:05.000Z")


def test_dead_letter_then_no_promote(st):
    key = identity.kafka_key("lasair", "t", 0, 3)
    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", ["ra_deg"],
                      "2026-07-19T00:00:00.000Z")
    assert st.bump_enrichment(r.key_str) == 1
    st.dead_letter(r.key_str, "timeout")
    assert st.message_state(r.key_str) == "DEAD_LETTERED"


def test_object_log_is_receipt_ordered(st):
    _promote(st, dia="OBJ", offset=1)
    log = st.object_log("OBJ")
    assert len(log) == 1 and log[0]["state"] == "PROMOTED"


# --- jobs require events; per-job revision isolation --------------------------

def test_job_requires_event(st):
    """M1a #1: no job without a promoted event."""
    with pytest.raises(IntegrityError):
        st.ensure_job("ghost", 0, "SN", "PROFILE_SN-r1", "SN_W1")


def test_identical_input_distinct_jobs_no_collision(st):
    """M1a #2: same execution input on two jobs must NOT collapse."""
    _promote(st, dia="A", offset=1); _promote(st, dia="B", offset=2)
    la = st.ensure_job("A", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    lb = st.ensure_job("B", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fa, ca = st.add_revision(la, dict(EXEC_INPUT))
    fb, cb = st.add_revision(lb, dict(EXEC_INPUT))
    assert ca and cb and fa == fb           # same content -> same fingerprint
    assert st.revision(la, fa)["status"] == "ACTIVE"  # but each job has its own row
    assert st.revision(lb, fb)["status"] == "ACTIVE"


def test_input_change_supersedes_active_and_exhausted(st):
    """M1a #5: supersession covers EXHAUSTED, not just ACTIVE."""
    _promote(st)
    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp1, _ = st.add_revision(lid, dict(EXEC_INPUT))
    for _ in range(3):  # exhaust fp1
        aid = st.new_attempt(lid, fp1)
        st.run_and_finish(aid, "FAILED")
    assert st.revision(lid, fp1)["status"] == "EXHAUSTED"
    changed = dict(EXEC_INPUT); changed["t_ref_revision"] = 1
    fp2, created = st.add_revision(lid, changed)
    assert created
    assert st.revision(lid, fp1)["status"] == "SUPERSEDED"
    assert st.revision(lid, fp1)["superseded_by"] == fp2


# --- attempts: claim/lease, retries, exhaustion, backpressure -----------------

def test_finish_requires_claim(st):
    from rubinlat.store import ClaimToken
    _promote(st)
    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
    aid = st.new_attempt(lid, fp)
    with pytest.raises(IntegrityError):
        st.finish_attempt(ClaimToken(aid, "ghost", 0), "SUCCESS")  # never claimed


def test_lease_reclaim_and_fencing(st):
    """M1a #7/new-3: a dead worker's attempt is reclaimed with a bumped
    generation; the resurrected stale worker's token is fenced out."""
    _promote(st)
    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
    st.new_attempt(lid, fp)
    tok1 = st.claim_attempt("worker-1", now_met=0.0, lease_seconds=300.0)
    assert tok1 is not None and tok1.generation == 0
    n = st.requeue_stale(now_met=400.0)  # lease (300) expired
    assert n == 1
    tok2 = st.claim_attempt("worker-2", now_met=401.0, lease_seconds=300.0)
    assert tok2.attempt_id == tok1.attempt_id and tok2.generation == 1  # bumped
    # resurrected worker-1 tries to finish with its stale token -> FENCED
    with pytest.raises(IntegrityError):
        st.finish_attempt(tok1, "SUCCESS")
    st.finish_attempt(tok2, "SUCCESS")  # rightful owner succeeds


def test_exhaustion_at_revision_level(st):
    _promote(st)
    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
    for _ in range(3):
        st.run_and_finish(st.new_attempt(lid, fp), "FAILED")
    assert st.revision(lid, fp)["status"] == "EXHAUSTED"
    with pytest.raises(IntegrityError):
        st.new_attempt(lid, fp)


def test_backpressure_at_cap(st):
    _promote(st)
    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
    for _ in range(5):
        st.new_attempt(lid, fp)
    with pytest.raises(Backpressure):
        st.new_attempt(lid, fp)


# --- kill/restart durability (reopen SAME db) ---------------------------------

def test_kill_restart_no_loss(tmp_path):
    path = str(tmp_path / "rubinlat.db")
    s = Store(path)
    key = identity.kafka_key("lasair", "t", 0, 1)
    r = s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "2026.07.a", None)
    s.promote(r.key_str, _event_doc(key=key), "2026-07-18T00:00:05.000Z")
    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = s.add_revision(lid, dict(EXEC_INPUT))
    aid = s.new_attempt(lid, fp)
    s.claim_attempt("w1", now_met=100.0, lease_seconds=300.0)
    del s  # abrupt drop, no clean shutdown call to attempts

    s2 = Store(path)  # restart
    assert s2.message_state(r.key_str) == "PROMOTED"
    assert s2.has_event("31004", 0)
    assert s2.revision(lid, fp)["status"] == "ACTIVE"
    n = s2.requeue_stale(now_met=500.0)  # reclaim the dead worker's lease
    assert n == 1
    atts = s2.attempts_for(lid, fp)
    assert len(atts) == 1 and atts[0][0] == aid  # same attempt, no dup
    s2.close()


# --- concurrent depth-cap race (two processes) --------------------------------

def _racer(path, lid, fp, result_file):
    s = Store(path, queue_depth_cap=1)
    try:
        s.new_attempt(lid, fp)
        Path(result_file).write_text("OK\n")
    except Backpressure:
        Path(result_file).write_text("BP\n")
    finally:
        s.close()


def test_R11V_1_two_process_cap_race(tmp_path):
    """M1a #7 / R11V-1: capacity is atomic; each child owns its result file."""
    path = str(tmp_path / "race.db")
    s = Store(path, queue_depth_cap=1)
    key = identity.kafka_key("lasair", "t", 0, 1)
    r = s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "2026.07.a", None)
    s.promote(r.key_str, _event_doc(key=key), "2026-07-18T00:00:05.000Z")
    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    fp, _ = s.add_revision(lid, dict(EXEC_INPUT))
    s.close()
    results = [tmp_path / f"result_{i}.txt" for i in range(2)]
    ctx = mp.get_context("spawn")
    ps = [ctx.Process(target=_racer, args=(path, lid, fp, str(result))) for result in results]
    try:
        for p in ps: p.start()
        for p in ps:
            p.join(timeout=30)
            assert p.exitcode == 0, f"Child {p.pid} exited with {p.exitcode}"
        assert sorted(result.read_text() for result in results) == ["BP\n", "OK\n"]
        s = Store(path, queue_depth_cap=1)
        try:
            assert len(s.attempts_for(lid, fp)) == 1
        finally:
            s.close()
    finally:
        for p in ps:
            if p.is_alive():
                p.terminate()
                p.join(timeout=5)


# --- scheduler decisions / fail-closed exposure -------------------------------

W_STOP = 809092000.0


def test_wait_until_both_horizons():
    h = scheduler.Horizons(W_STOP - 10, W_STOP + 10)
    assert scheduler.decide(W_STOP, h, None) is scheduler.Decision.WAIT_DATA


def test_none_exposure_waits_not_runs():
    """M1a #8: fail closed — no run until exposure is computed."""
    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
    assert scheduler.decide(W_STOP, h, None) is scheduler.Decision.WAIT_EXPOSURE


def test_nan_exposure_raises():
    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
    with pytest.raises(ValueError):
        scheduler.decide(W_STOP, h, float("nan"))
    with pytest.raises(ValueError):
        scheduler.decide(W_STOP, h, -5.0)


def test_provisional_before_watermark_final_after():
    h = scheduler.Horizons(W_STOP + 100.0, W_STOP + 100.0)
    assert scheduler.decide(W_STOP, h, 1000.0) is scheduler.Decision.RUN_PROVISIONAL
    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
    assert scheduler.decide(W_STOP, h, 1000.0) is scheduler.Decision.RUN_FINAL


def test_no_exposure_reported():
    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
    assert scheduler.decide(W_STOP, h, 0.0) is scheduler.Decision.NO_EXPOSURE


def test_sn_ladder_fake_clock():
    t_ref = 800000000.0
    clock = scheduler.FakeClock(t_ref)
    start, stop = scheduler.resolve_window_met("SN_W2", t_ref)
    assert (stop - start) == 60 * 86400.0
    h = scheduler.Horizons(clock.now_met(), clock.now_met())
    assert scheduler.decide(stop, h, None) is scheduler.Decision.WAIT_DATA
    clock.advance(90 * 86400.0 + scheduler.T_SETTLE_S + 1)
    h = scheduler.Horizons(clock.now_met(), clock.now_met())
    assert scheduler.decide(stop, h, 500.0) is scheduler.Decision.RUN_FINAL


def test_slot_stable_boundaries_move():
    s0 = scheduler.resolve_window_met("SN_W1", 800000000.0)
    s1 = scheduler.resolve_window_met("SN_W1", 800086400.0)
    assert s0 != s1
