"""Five-identity model primitives (PROJECT_BRIEF v8 §4/§5; M0 audit runs 3-8).

Levels:
  0. RawMessage key  — tagged by transport; Kafka key REQUIRES partition
                       (offsets are unique only within a partition; run 6).
  1. Event           — (diaObjectId, episodeId); exists only by promotion.
  2. LogicalJob      — (event, channel, profile release, window SLOT);
                       slots are stable across T_exp revisions (run 4).
  3. InputRevision   — SHA256 fingerprint of the canonical complete
                       execution-input record (run 5: incl. seed RA/Dec and
                       the reference-epoch value actually used).
  4. Attempt         — UUID; retries of the same revision never collide.

All functions here are pure; persistence lives in store.py.
"""
from __future__ import annotations

import hashlib
import json
import uuid
from dataclasses import dataclass

# --- level 0: raw-message keys ------------------------------------------------

def kafka_key(source: str, topic: str, partition: int, offset: int) -> dict:
    if partition is None or partition < 0 or offset is None or offset < 0:
        raise ValueError("kafka key requires non-negative partition AND offset")
    return {"transport": "kafka", "source": source, "topic": topic,
            "partition": int(partition), "offset": int(offset)}


def rest_key(source: str, provider_message_id: str) -> dict:
    if not provider_message_id:
        raise ValueError("rest key requires a non-empty provider_message_id")
    return {"transport": "rest", "source": source,
            "provider_message_id": provider_message_id}


def content_key(source: str, payload: bytes) -> dict:
    return {"transport": "other", "source": source,
            "content_sha256": hashlib.sha256(payload).hexdigest()}


def key_str(key: dict) -> str:
    """Stable, collision-free storage/indexing form of a raw-message key.

    Canonical JSON, NOT delimiter concatenation: colon-joining unrestricted
    strings lets ("a:b","c") collide with ("a","b:c") — M1a audit finding 3.
    """
    if key.get("transport") not in ("kafka", "rest", "other"):
        raise ValueError(f"unknown transport {key.get('transport')!r}")
    return json.dumps(key, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


# --- level 2: logical job -----------------------------------------------------

WINDOW_SLOTS = ("GRB_W1", "GRB_W2", "GRB_W3", "GRB_W4",
                "SN_W1", "SN_W2", "SN_W3", "SN_W4", "SN_FULL")
PROFILE_RELEASES = ("PROFILE_GRB-r1", "PROFILE_SN-r1")


def logical_job_str(dia_object_id: str, episode_id: int, channel: str,
                    profile_release: str, window_slot: str) -> str:
    if window_slot not in WINDOW_SLOTS:
        raise ValueError(f"unknown window slot {window_slot!r}")
    if profile_release not in PROFILE_RELEASES:
        raise ValueError(f"unknown profile release {profile_release!r}")
    return f"{dia_object_id}/{episode_id}/{channel}/{profile_release}/{window_slot}"


# --- level 3: input-revision fingerprint --------------------------------------

EXECUTION_INPUT_FIELDS = (
    "seed_ra_deg", "seed_dec_deg",
    "t_ref_value_mjd_tai", "t_ref_revision",
    "window_start_met", "window_stop_met",
    "data_snapshot_sha256", "analysis_manifest_version", "catalog_versions",
)


def canonical_json(obj) -> bytes:
    """Deterministic serialization: sorted keys, no whitespace variance.

    Float determinism: python json uses repr() (shortest round-trip), which is
    deterministic for bit-identical float values; all values in an
    execution-input record originate from one pipeline process.
    """
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode()


def revision_fingerprint(execution_input: dict) -> str:
    """SHA256 over the canonical complete execution-input record.

    ANY change to the record (including seed position or the reference-epoch
    value used — audit run 5) yields a new fingerprint, i.e. a new revision of
    the same logical job.
    """
    missing = [f for f in EXECUTION_INPUT_FIELDS if f not in execution_input]
    extra = [f for f in execution_input if f not in EXECUTION_INPUT_FIELDS]
    if missing:
        raise ValueError(f"execution_input missing fields: {missing}")
    if extra:
        raise ValueError(f"execution_input has unknown fields: {extra}")
    if not isinstance(execution_input["catalog_versions"], dict):
        raise ValueError("catalog_versions must be a dict")
    return hashlib.sha256(canonical_json(execution_input)).hexdigest()


# --- level 4: attempts --------------------------------------------------------

def new_attempt_id() -> str:
    return str(uuid.uuid4())


# --- episode rule (§5) --------------------------------------------------------

# Frozen classification taxonomy (audit finding 4). Admitting categories are
# drawn from this versioned set, not arbitrary strings; unknown -> "unknown".
CLASSIFICATION_TAXONOMY_VERSION = "1"
CLASSIFICATION_CATEGORIES = (
    "SN", "SLSN", "TDE", "AGN", "CV", "VARSTAR", "ORPHAN", "FAST_TRANSIENT",
    "KNOWN_GRB", "UNKNOWN",
)

# Per-channel re-brightening gap policy in days (audit finding 4).
EPISODE_GAP_DAYS = {"SN": 60.0, "GRB_LIKE": 7.0}
EPISODE_HYSTERESIS_N = 2


def normalize_category(raw: str | None) -> str:
    c = (raw or "UNKNOWN").upper()
    return c if c in CLASSIFICATION_CATEGORIES else "UNKNOWN"


@dataclass
class EpisodeDecision:
    new_episode: bool
    reason: str
    taxonomy_version: str = CLASSIFICATION_TAXONOMY_VERSION


def episode_decision(gap_days_below_threshold: float,
                     prev_category: str | None,
                     new_category: str | None,
                     consecutive_changed_alerts: int,
                     channel: str) -> EpisodeDecision:
    """Deterministic episode rule (PROJECT_BRIEF v8 §5) on the persisted,
    receipt-ordered per-object log (the caller passes values derived from
    Store.object_log — the single ordering authority).

    episodeId increments when:
      (a) the object re-brightens after > EPISODE_GAP_DAYS[channel] below the
          channel's detectability threshold, OR
      (b) the normalized admitting category changes AND the new category has
          persisted for >= EPISODE_HYSTERESIS_N consecutive admitted alerts.
    """
    gap = EPISODE_GAP_DAYS.get(channel)
    if gap is None:
        raise ValueError(f"no episode gap policy for channel {channel!r}")
    if gap_days_below_threshold > gap:
        return EpisodeDecision(True, f"re-brightening after {gap_days_below_threshold:.1f} d gap")
    prev = normalize_category(prev_category)
    new = normalize_category(new_category)
    if prev != new and consecutive_changed_alerts >= EPISODE_HYSTERESIS_N:
        return EpisodeDecision(True, f"category {prev}->{new} persisted x{consecutive_changed_alerts}")
    return EpisodeDecision(False, "same episode")
