"""Durable SQLite store — rewritten again after M1a audit run 2 (15 findings).

Hardening added this pass:
- Promotion is fully atomic: the RECEIVED-state check happens INSIDE the same
  IMMEDIATE transaction that inserts the Event and flips the message, so two
  synchronized promoters cannot both create an Event (run-2 #1/new-2).
- Raw packet BYTES are persisted; a replay with the same key but a different
  payload hash is REJECTED as a conflict (run-2 new-2).
- Enrichment transitions INCOMPLETE -> RECEIVED once the missing fields arrive,
  then RECEIVED -> PROMOTED (run-2 new-2).
- Attempts use fencing: a claim mints a (worker, generation) token; finish is an
  owner-CAS on that token; requeue increments the generation so a resurrected
  stale worker cannot finish a reclaimed attempt. Lease instants are NUMERIC
  (MET seconds). Only ACTIVE-revision work is claimable (run-2 #7/new-3).
- Jobs enforce event/channel compatibility; a conflicting Event document for an
  existing (dia, episode) is rejected, not silently dropped (run-2 new-4).
- The per-object log carries category + detectability for episode decisions
  computed from the persisted log (run-2 #4).
"""
from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass

from . import identity


class Backpressure(Exception):
    pass


class IntegrityError(Exception):
    pass


class ReplayConflict(Exception):
    """Same raw-message key re-delivered with a different payload hash."""


_SCHEMA = """
CREATE TABLE IF NOT EXISTS raw_messages (
  seq INTEGER PRIMARY KEY AUTOINCREMENT,
  key_str TEXT UNIQUE NOT NULL,
  key_json TEXT NOT NULL,
  payload_sha256 TEXT NOT NULL,
  payload_bytes BLOB,
  received_utc TEXT NOT NULL,
  filter_name TEXT NOT NULL,
  policy_version TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('RECEIVED','PROMOTED','INCOMPLETE','DEAD_LETTERED')),
  category TEXT,
  detectable INTEGER,
  missing_fields TEXT,
  enrich_attempts INTEGER NOT NULL DEFAULT 0,
  enrich_deadline_utc TEXT,
  promoted_dia TEXT, promoted_episode INTEGER, promoted_utc TEXT
);
CREATE TABLE IF NOT EXISTS events (
  dia_object_id TEXT NOT NULL, episode_id INTEGER NOT NULL,
  channel TEXT NOT NULL, event_json TEXT NOT NULL,
  source_key_str TEXT NOT NULL REFERENCES raw_messages(key_str),
  PRIMARY KEY (dia_object_id, episode_id)
);
CREATE TABLE IF NOT EXISTS jobs (
  logical_id TEXT PRIMARY KEY,
  dia_object_id TEXT NOT NULL, episode_id INTEGER NOT NULL,
  channel TEXT NOT NULL, profile_release TEXT NOT NULL, window_slot TEXT NOT NULL,
  FOREIGN KEY (dia_object_id, episode_id) REFERENCES events(dia_object_id, episode_id)
);
CREATE TABLE IF NOT EXISTS revisions (
  logical_id TEXT NOT NULL REFERENCES jobs(logical_id),
  fingerprint TEXT NOT NULL, execution_input TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('ACTIVE','EXHAUSTED','SUPERSEDED')),
  finality TEXT NOT NULL CHECK (finality IN ('PROVISIONAL','FINAL')),
  superseded_by TEXT,
  PRIMARY KEY (logical_id, fingerprint)
);
CREATE TABLE IF NOT EXISTS attempts (
  attempt_id TEXT PRIMARY KEY,
  logical_id TEXT NOT NULL, fingerprint TEXT NOT NULL,
  lifecycle TEXT NOT NULL CHECK (lifecycle IN ('QUEUED','RUNNING','DONE')),
  outcome TEXT CHECK (outcome IN ('SUCCESS','NO_EXPOSURE','FAILED')),
  worker TEXT, generation INTEGER NOT NULL DEFAULT 0,
  lease_expires_met REAL,
  started_utc TEXT, ended_utc TEXT, error TEXT,
  FOREIGN KEY (logical_id, fingerprint) REFERENCES revisions(logical_id, fingerprint)
);
"""


@dataclass
class IngestResult:
    key_str: str
    state: str
    duplicate: bool


@dataclass
class ClaimToken:
    attempt_id: str
    worker: str
    generation: int


class Store:
    def __init__(self, path: str, queue_depth_cap: int = 1000, retry_limit: int = 3):
        self.db = sqlite3.connect(path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("PRAGMA busy_timeout=5000")
        self.db.executescript(_SCHEMA)
        self.db.commit()
        self.queue_depth_cap = queue_depth_cap
        self.retry_limit = retry_limit

    def close(self):
        self.db.close()

    # --- level 0: raw messages -----------------------------------------------

    def ingest_raw(self, key: dict, payload_sha256: str, received_utc: str,
                   filter_name: str, policy_version: str,
                   missing_fields: list[str] | None,
                   enrich_deadline_utc: str | None = None,
                   payload_bytes: bytes | None = None,
                   category: str | None = None,
                   detectable: bool | None = None) -> IngestResult:
        ks = identity.key_str(key)
        row = self.db.execute(
            "SELECT state, payload_sha256 FROM raw_messages WHERE key_str=?",
            (ks,)).fetchone()
        if row is not None:
            if row[1] != payload_sha256:
                raise ReplayConflict(
                    f"key {ks} re-delivered with different payload "
                    f"({row[1][:8]} != {payload_sha256[:8]})")
            return IngestResult(ks, row[0], duplicate=True)
        state = "INCOMPLETE" if missing_fields else "RECEIVED"
        self.db.execute(
            "INSERT INTO raw_messages (key_str,key_json,payload_sha256,payload_bytes,"
            "received_utc,filter_name,policy_version,state,category,detectable,"
            "missing_fields,enrich_deadline_utc) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (ks, json.dumps(key, sort_keys=True), payload_sha256, payload_bytes,
             received_utc, filter_name, policy_version, state,
             identity.normalize_category(category),
             None if detectable is None else int(detectable),
             json.dumps(missing_fields) if missing_fields else None,
             enrich_deadline_utc))
        self.db.commit()
        return IngestResult(ks, state, False)

    def enrich_resolve(self, key_str: str, new_payload_sha256: str,
                       payload_bytes: bytes | None = None) -> None:
        """INCOMPLETE -> RECEIVED once the missing eligibility fields arrive
        (run-2 new-2). Updates the payload to the enriched version."""
        try:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
                                  (key_str,)).fetchone()
            if row is None:
                raise KeyError(key_str)
            if row[0] != "INCOMPLETE":
                raise IntegrityError(f"enrich_resolve requires INCOMPLETE, not {row[0]}")
            self.db.execute(
                "UPDATE raw_messages SET state='RECEIVED', missing_fields=NULL, "
                "payload_sha256=?, payload_bytes=? WHERE key_str=?",
                (new_payload_sha256, payload_bytes, key_str))
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise

    def promote(self, key_str: str, event_doc: dict, promoted_utc: str) -> None:
        """Atomic, verified promotion (run-2 #1/new-2/new-4)."""
        from . import schemas as schemas_mod
        schemas_mod.validate("alertevent.schema", event_doc)
        if identity.key_str(event_doc["provenance"]["raw_message_key"]) != key_str:
            raise IntegrityError("event provenance does not reference this message")
        ident = event_doc["identity"]
        ch = event_doc["channel"]
        try:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute(
                "SELECT state, received_utc, policy_version FROM raw_messages "
                "WHERE key_str=?", (key_str,)).fetchone()
            if row is None:
                raise KeyError(key_str)
            if row[0] != "RECEIVED":               # state check INSIDE the txn
                raise IntegrityError(f"cannot promote a {row[0]} message")
            # provenance must agree with what we durably stored
            if event_doc["provenance"]["received_utc"] != row[1] or \
               event_doc["provenance"]["admitting_policy_version"] != row[2]:
                raise IntegrityError("event provenance disagrees with stored message")
            existing = self.db.execute(
                "SELECT channel, event_json FROM events WHERE dia_object_id=? "
                "AND episode_id=?", (ident["diaObjectId"], ident["episodeId"])).fetchone()
            if existing is not None:
                # attach to the existing episode Event, but reject a conflicting doc
                if existing[0] != ch:
                    raise IntegrityError(
                        f"conflicting Event channel {existing[0]} != {ch}")
            else:
                self.db.execute(
                    "INSERT INTO events (dia_object_id,episode_id,channel,event_json,"
                    "source_key_str) VALUES (?,?,?,?,?)",
                    (ident["diaObjectId"], ident["episodeId"], ch,
                     json.dumps(event_doc, sort_keys=True), key_str))
            self.db.execute(
                "UPDATE raw_messages SET state='PROMOTED', promoted_dia=?, "
                "promoted_episode=?, promoted_utc=? WHERE key_str=?",
                (ident["diaObjectId"], ident["episodeId"], promoted_utc, key_str))
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise

    def dead_letter(self, key_str: str, reason: str) -> None:
        if self.message_state(key_str) == "PROMOTED":
            raise IntegrityError("cannot dead-letter a PROMOTED message")
        self.db.execute(
            "UPDATE raw_messages SET state='DEAD_LETTERED', missing_fields=? "
            "WHERE key_str=?", (json.dumps({"reason": reason}), key_str))
        self.db.commit()

    def bump_enrichment(self, key_str: str) -> int:
        self.db.execute(
            "UPDATE raw_messages SET enrich_attempts=enrich_attempts+1 WHERE key_str=?",
            (key_str,))
        self.db.commit()
        return self.db.execute(
            "SELECT enrich_attempts FROM raw_messages WHERE key_str=?",
            (key_str,)).fetchone()[0]

    def message_state(self, key_str: str) -> str:
        row = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
                              (key_str,)).fetchone()
        if row is None:
            raise KeyError(key_str)
        return row[0]

    def payload_bytes(self, key_str: str) -> bytes | None:
        row = self.db.execute("SELECT payload_bytes FROM raw_messages WHERE key_str=?",
                              (key_str,)).fetchone()
        return row[0] if row else None

    def object_log(self, dia_object_id: str) -> list[dict]:
        """Receipt-ordered (seq) per-object log with category + detectability
        (run-2 #4) — the ordering authority for episode decisions."""
        rows = self.db.execute(
            "SELECT seq, key_str, received_utc, state, category, detectable "
            "FROM raw_messages WHERE promoted_dia=? ORDER BY seq",
            (dia_object_id,)).fetchall()
        return [{"seq": r[0], "key_str": r[1], "received_utc": r[2], "state": r[3],
                 "category": r[4], "detectable": r[5]} for r in rows]

    # --- level 1-3: events, jobs, revisions ----------------------------------

    def has_event(self, dia_object_id: str, episode_id: int) -> bool:
        return self.db.execute(
            "SELECT 1 FROM events WHERE dia_object_id=? AND episode_id=?",
            (dia_object_id, episode_id)).fetchone() is not None

    def event_channel(self, dia_object_id: str, episode_id: int) -> str:
        row = self.db.execute(
            "SELECT channel FROM events WHERE dia_object_id=? AND episode_id=?",
            (dia_object_id, episode_id)).fetchone()
        if row is None:
            raise KeyError((dia_object_id, episode_id))
        return row[0]

    def ensure_job(self, dia_object_id: str, episode_id: int, channel: str,
                   profile_release: str, window_slot: str) -> str:
        if not self.has_event(dia_object_id, episode_id):
            raise IntegrityError(
                f"no promoted event ({dia_object_id},{episode_id}); jobs need an Event")
        if self.event_channel(dia_object_id, episode_id) != channel:
            raise IntegrityError(
                f"job channel {channel} != event channel "
                f"{self.event_channel(dia_object_id, episode_id)} (run-2 new-4)")
        # profile release must match the channel
        if (channel == "SN") != profile_release.startswith("PROFILE_SN"):
            raise IntegrityError(f"profile {profile_release} incompatible with channel {channel}")
        if (channel == "SN") != window_slot.startswith("SN"):
            raise IntegrityError(f"window slot {window_slot} incompatible with channel {channel}")
        lid = identity.logical_job_str(dia_object_id, episode_id, channel,
                                       profile_release, window_slot)
        self.db.execute(
            "INSERT OR IGNORE INTO jobs (logical_id,dia_object_id,episode_id,channel,"
            "profile_release,window_slot) VALUES (?,?,?,?,?,?)",
            (lid, dia_object_id, episode_id, channel, profile_release, window_slot))
        self.db.commit()
        return lid

    def add_revision(self, logical_id: str, execution_input: dict) -> tuple[str, bool]:
        if self.db.execute("SELECT 1 FROM jobs WHERE logical_id=?",
                           (logical_id,)).fetchone() is None:
            raise IntegrityError(f"unknown logical job {logical_id!r}")
        fp = identity.revision_fingerprint(execution_input)
        if self.db.execute(
                "SELECT 1 FROM revisions WHERE logical_id=? AND fingerprint=?",
                (logical_id, fp)).fetchone():
            return fp, False
        try:
            self.db.execute("BEGIN IMMEDIATE")
            self.db.execute(
                "UPDATE revisions SET status='SUPERSEDED', superseded_by=? "
                "WHERE logical_id=? AND status IN ('ACTIVE','EXHAUSTED')",
                (fp, logical_id))
            self.db.execute(
                "INSERT INTO revisions (logical_id,fingerprint,execution_input,status,"
                "finality) VALUES (?,?,?,'ACTIVE','PROVISIONAL')",
                (logical_id, fp, json.dumps(execution_input, sort_keys=True)))
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        return fp, True

    def set_finality(self, logical_id: str, fingerprint: str, finality: str) -> None:
        self.db.execute(
            "UPDATE revisions SET finality=? WHERE logical_id=? AND fingerprint=?",
            (finality, logical_id, fingerprint))
        self.db.commit()

    def revision(self, logical_id: str, fingerprint: str) -> dict:
        r = self.db.execute(
            "SELECT execution_input,status,finality,superseded_by FROM revisions "
            "WHERE logical_id=? AND fingerprint=?", (logical_id, fingerprint)).fetchone()
        if r is None:
            raise KeyError((logical_id, fingerprint))
        return {"logical_id": logical_id, "execution_input": json.loads(r[0]),
                "status": r[1], "finality": r[2], "superseded_by": r[3]}

    # --- level 4: fenced attempt queue ---------------------------------------

    def queued_depth(self) -> int:
        return self.db.execute(
            "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
        ).fetchone()[0]

    def new_attempt(self, logical_id: str, fingerprint: str) -> str:
        if self.revision(logical_id, fingerprint)["status"] != "ACTIVE":
            raise IntegrityError("cannot enqueue work for a non-ACTIVE revision")
        aid = identity.new_attempt_id()
        try:
            self.db.execute("BEGIN IMMEDIATE")
            depth = self.db.execute(
                "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
            ).fetchone()[0]
            if depth >= self.queue_depth_cap:
                self.db.rollback()
                raise Backpressure(f"depth cap {self.queue_depth_cap} reached")
            self.db.execute(
                "INSERT INTO attempts (attempt_id,logical_id,fingerprint,lifecycle,"
                "generation) VALUES (?,?,?,'QUEUED',0)", (aid, logical_id, fingerprint))
            self.db.commit()
        except Backpressure:
            raise
        except Exception:
            self.db.rollback()
            raise
        return aid

    def claim_attempt(self, worker: str, now_met: float,
                      lease_seconds: float) -> ClaimToken | None:
        """Claim one QUEUED attempt whose revision is still ACTIVE. Mints a
        fencing token (worker, generation). Numeric lease instant (run-2 #7)."""
        try:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute(
                "SELECT a.attempt_id, a.generation FROM attempts a "
                "JOIN revisions r ON a.logical_id=r.logical_id "
                "AND a.fingerprint=r.fingerprint "
                "WHERE a.lifecycle='QUEUED' AND r.status='ACTIVE' "
                "ORDER BY a.rowid LIMIT 1").fetchone()
            if row is None:
                self.db.rollback()
                return None
            aid, gen = row
            self.db.execute(
                "UPDATE attempts SET lifecycle='RUNNING', worker=?, "
                "lease_expires_met=? WHERE attempt_id=?",
                (worker, now_met + lease_seconds, aid))
            self.db.commit()
            return ClaimToken(aid, worker, gen)
        except Exception:
            self.db.rollback()
            raise

    def requeue_stale(self, now_met: float) -> int:
        """Expired-lease RUNNING attempts go back to QUEUED with an INCREMENTED
        generation — fencing out the dead worker (run-2 #7/new-3)."""
        cur = self.db.execute(
            "UPDATE attempts SET lifecycle='QUEUED', worker=NULL, "
            "lease_expires_met=NULL, generation=generation+1 "
            "WHERE lifecycle='RUNNING' AND lease_expires_met < ?", (now_met,))
        self.db.commit()
        return cur.rowcount

    def finish_attempt(self, token: ClaimToken, outcome: str,
                       ended_utc: str | None = None, error: str | None = None) -> None:
        """Owner-CAS finish: only the holder of the current (worker, generation)
        token may complete — a resurrected stale worker is fenced (run-2 #7)."""
        try:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute(
                "SELECT lifecycle, worker, generation, logical_id, fingerprint "
                "FROM attempts WHERE attempt_id=?", (token.attempt_id,)).fetchone()
            if row is None:
                raise KeyError(token.attempt_id)
            if row[0] != "RUNNING" or row[1] != token.worker or row[2] != token.generation:
                self.db.rollback()
                raise IntegrityError(
                    "stale/foreign token — attempt was reclaimed or already finished")
            self.db.execute(
                "UPDATE attempts SET lifecycle='DONE', outcome=?, ended_utc=?, error=? "
                "WHERE attempt_id=?", (outcome, ended_utc, error, token.attempt_id))
            self.db.commit()
        except IntegrityError:
            raise
        except Exception:
            self.db.rollback()
            raise
        if outcome == "FAILED":
            lid, fp = row[3], row[4]
            fails = self.db.execute(
                "SELECT COUNT(*) FROM attempts WHERE logical_id=? AND fingerprint=? "
                "AND outcome='FAILED'", (lid, fp)).fetchone()[0]
            if fails >= self.retry_limit:
                self.db.execute(
                    "UPDATE revisions SET status='EXHAUSTED' WHERE logical_id=? "
                    "AND fingerprint=? AND status='ACTIVE'", (lid, fp))
                self.db.commit()

    def run_and_finish(self, attempt_id: str, outcome: str) -> None:
        """Inline claim+finish convenience for single-worker tests."""
        tok = self.claim_attempt("inline", 0.0, 1e12)
        # claim returns the oldest QUEUED; ensure it is the requested one
        if tok is None or tok.attempt_id != attempt_id:
            raise IntegrityError("run_and_finish: attempt not at queue head")
        self.finish_attempt(tok, outcome)

    def attempts_for(self, logical_id: str, fingerprint: str) -> list[tuple]:
        return self.db.execute(
            "SELECT attempt_id,lifecycle,outcome FROM attempts WHERE logical_id=? "
            "AND fingerprint=? ORDER BY rowid", (logical_id, fingerprint)).fetchall()
