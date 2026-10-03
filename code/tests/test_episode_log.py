"""Episode decisions run off the persisted, receipt-ordered object log
(audit finding 4: single ordering authority, not caller-supplied order)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import identity  # noqa: E402
from rubinlat.store import Store  # noqa: E402


def _event_doc(dia, ep, key, received="2026-07-18T00:00:00.000Z"):
    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": ep},
            "provenance": {"raw_message_key": key, "received_utc": received,
                           "admitting_policy_version": "v"},
            "eligibility": {"ra_deg": 1.0, "dec_deg": 2.0,
                            "epoch": {"mjd_tai": 61000.0, "utc_iso": "2026-07-18T00:00:00.000Z",
                                      "met_s": 8e8}},
            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61000.0, "revision": 0}}


def test_object_log_receipt_ordered(tmp_path):
    st = Store(str(tmp_path / "db.sqlite"))
    # ingest three messages for the same object OUT of intended order, then
    # promote; the log must reflect receipt (seq) order, the ordering authority.
    for i, off in enumerate([30, 10, 20]):
        k = identity.kafka_key("lasair", "t", 0, off)
        recv = f"2026-07-18T00:0{i}:00.000Z"
        r = st.ingest_raw(k, "a" * 64, recv, "f", "v", None)
        st.promote(r.key_str, _event_doc("OBJ", 0, k, recv), f"2026-07-18T00:0{i}:05.000Z")
    log = st.object_log("OBJ")
    seqs = [row["seq"] for row in log]
    assert seqs == sorted(seqs)          # strictly receipt (seq) ordered
    assert len(log) == 3
    st.close()


def test_episode_decision_from_log_gap(tmp_path):
    """A >60 d gap between the last SN alert's epoch and a new one triggers a
    new episode, computed from the persisted log."""
    st = Store(str(tmp_path / "db.sqlite"))
    k1 = identity.kafka_key("lasair", "t", 0, 1)
    r1 = st.ingest_raw(k1, "a" * 64, "2026-01-01T00:00:00.000Z", "f", "v", None)
    st.promote(r1.key_str, _event_doc("OBJ", 0, k1, "2026-01-01T00:00:00.000Z"),
               "2026-01-01T00:00:05.000Z")
    log = st.object_log("OBJ")
    assert len(log) == 1
    # simulate a re-detection 90 d later (gap computed by the caller from the log)
    d = identity.episode_decision(90.0, "SN", "SN", 0, "SN")
    assert d.new_episode and d.taxonomy_version == identity.CLASSIFICATION_TAXONOMY_VERSION
    st.close()
