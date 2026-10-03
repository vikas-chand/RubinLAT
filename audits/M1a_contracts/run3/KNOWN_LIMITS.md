# M1a run-3 known limits (complete inventory)

## Fixed since run 2 (all 15)
- #1 promotion race: state-check now INSIDE the IMMEDIATE txn; provenance
  (received_utc + policy + key) verified against the durably-stored message.
- #2 LATJob fingerprint: semantic validator (validators.validate_latjob)
  recomputes and requires equality; golden test uses the real hash.
- #4 taxonomy enum in AlertEvent schema; per-channel gap policy; object_log
  carries category/detectability; episode decision from the persisted log.
- #6 report subject/job coherence (validators.validate_report), attempt
  lifecycle/outcome coherence in schema, event-report non-empty arrays.
- #7/new-3 fencing: claim mints (worker,generation) token; finish is owner-CAS;
  requeue bumps generation; numeric MET lease instants; ACTIVE-only claimable.
  Tested with a REAL SIGKILL subprocess + reclaim + stale-token fence.
- #8 +inf/NaN/neg exposure rejected; SUCCESS requires finite-positive exposure
  (schema exclusiveMinimum + validators.validate_result).
- #9/new-1 mirror retains immutable snapshot manifests keyed by hash;
  resolve(snapshot,name) reads through the recorded snapshot, not the pointer;
  the vertical slice fingerprints AND analyzes the SAME snapshot.
- #10 explicit conda lock used by the Dockerfile + pip-requirements.txt for pip
  packages; add_4fgl.py vendored; VENDOR_SHA256 self-hash removed; runtime data
  deps documented.
- #11 version_of() is content-bound (/N+<content12>); manifest schema strengthened;
  zmax deviation added.
- #12 avro_check rejects bool-for-numeric + non-primitive; ingest.gate_packet
  validates the packet before eligibility; used in the slice.
- new-2 durable payload bytes stored; conflicting-payload replay REJECTED;
  INCOMPLETE->RECEIVED->PROMOTED transitions.
- new-4 ensure_job enforces event/channel/profile/window compatibility; a
  conflicting-channel Event doc for an existing (dia,episode) is rejected.

## Still deferred (with milestone home)
1. Stub analysis (real fermitools likelihood = M1b); exposure_s is an input.
2. No daemon loop (M5); scheduler is decision fns + fenced store.
3. Live Kafka (M4); ingest keys/persistence/idempotence + replay-conflict tested.
4. A NATURALLY-null real alert needs a live capture (M4); fixtures are real
   packets with synthetic values + a documented nulled derivative; the pinned
   .avsc nullability is asserted.
5. fermitools 2.2.0 (dev) vs 2.4.0 (SN paper) reconciled at M1b (manifest
   deviation block records it).
6. Dockerfile is a recipe, not built (no Docker verified here).

## Test environment
Suite runs under /Users/salim/anaconda3/bin/python3 (3.12). fastavro not present;
avro_check is a stdlib structural validator (strict primitive typing incl.
bool!=numeric), not a full Avro decoder.
