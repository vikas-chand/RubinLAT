"""Identity-primitive tests, incl. the run-6/7 collision regressions."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import identity  # noqa: E402

EXEC_INPUT = {
    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    "data_snapshot_sha256": "b" * 64,
    "analysis_manifest_version": "PROFILE_SN-r1/1",
    "catalog_versions": {"4fgl": "DR4"},
}


def test_same_offset_different_partition_distinct_keys():
    """M0 audit run 6: the collision the partition field prevents."""
    k1 = identity.kafka_key("lasair", "t", 0, 500)
    k2 = identity.kafka_key("lasair", "t", 1, 500)
    assert k1 != k2
    assert identity.key_str(k1) != identity.key_str(k2)


def test_kafka_key_requires_partition_and_offset():
    with pytest.raises(TypeError):
        identity.kafka_key("lasair", "t", 500)  # positional partition missing
    with pytest.raises(ValueError):
        identity.kafka_key("lasair", "t", -1, 500)


def test_content_key_deterministic():
    a = identity.content_key("manual", b"payload")
    b = identity.content_key("manual", b"payload")
    c = identity.content_key("manual", b"payload2")
    assert a == b and a != c


def test_fingerprint_deterministic_and_complete():
    f1 = identity.revision_fingerprint(dict(EXEC_INPUT))
    f2 = identity.revision_fingerprint(dict(EXEC_INPUT))
    assert f1 == f2 and len(f1) == 64


@pytest.mark.parametrize("field,newval", [
    ("seed_ra_deg", 154.774),            # run 5/7: seed position IS fingerprinted
    ("seed_dec_deg", 46.454),
    ("t_ref_value_mjd_tai", 61231.0),    # revised explosion epoch => new revision
    ("t_ref_revision", 1),
    ("window_start_met", 806500001.0),
    ("window_stop_met", 809092001.0),
    ("data_snapshot_sha256", "e" * 64),  # data corrections => new revision (N2)
    ("analysis_manifest_version", "PROFILE_SN-r1/2"),
])
def test_any_input_change_changes_fingerprint(field, newval):
    changed = dict(EXEC_INPUT)
    changed[field] = newval
    assert identity.revision_fingerprint(changed) != identity.revision_fingerprint(dict(EXEC_INPUT))


def test_catalog_version_change_changes_fingerprint():
    changed = dict(EXEC_INPUT)
    changed["catalog_versions"] = {"4fgl": "DR5"}
    assert identity.revision_fingerprint(changed) != identity.revision_fingerprint(dict(EXEC_INPUT))


def test_fingerprint_rejects_missing_or_unknown_fields():
    bad = dict(EXEC_INPUT); del bad["seed_ra_deg"]
    with pytest.raises(ValueError):
        identity.revision_fingerprint(bad)
    bad2 = dict(EXEC_INPUT); bad2["extra"] = 1
    with pytest.raises(ValueError):
        identity.revision_fingerprint(bad2)


def test_attempts_never_collide():
    assert identity.new_attempt_id() != identity.new_attempt_id()


def test_logical_job_slot_stability():
    """Run 4: same slot string regardless of T_exp revision (epoch is NOT in the id)."""
    j = identity.logical_job_str("31004", 0, "SN", "PROFILE_SN-r1", "SN_W2")
    assert j == "31004/0/SN/PROFILE_SN-r1/SN_W2"
    with pytest.raises(ValueError):
        identity.logical_job_str("31004", 0, "SN", "PROFILE_SN-r1", "SN_W9")


def test_episode_rule_gap_is_per_channel():
    # SN gap policy = 60 d; GRB-like = 7 d (audit finding 4)
    assert identity.episode_decision(45.0, "SN", "SN", 0, "SN").new_episode is False
    assert identity.episode_decision(45.0, "ORPHAN", "ORPHAN", 0, "GRB_LIKE").new_episode is True
    assert identity.episode_decision(65.0, "SN", "SN", 0, "SN").new_episode is True


def test_episode_rule_classification_hysteresis():
    assert not identity.episode_decision(2.0, "SN", "TDE", 1, "SN").new_episode
    assert identity.episode_decision(2.0, "SN", "TDE", 2, "SN").new_episode
    # unknown categories normalize and don't spuriously trigger
    assert not identity.episode_decision(2.0, "weird", "weirder", 5, "SN").new_episode


def test_episode_unknown_channel_raises():
    with pytest.raises(ValueError):
        identity.episode_decision(0.0, "SN", "SN", 0, "NOPE")


def test_taxonomy_normalization():
    assert identity.normalize_category("sn") == "SN"
    assert identity.normalize_category(None) == "UNKNOWN"
    assert identity.normalize_category("banana") == "UNKNOWN"
