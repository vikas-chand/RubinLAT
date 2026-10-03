# M0 spec (verbatim from PROJECT_BRIEF v8 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-8 audit question: run 7 resolved everything except ONE new finding — the §5
AlertEvent-provenance sentence still carried the partition-less message key. v8
fixes it (provenance = the full tagged §4 level-0 RawMessage identity incl.
partition), adds promotion-link referential-integrity testing across equal
offsets in different partitions to M1a, and a full-document sweep hardened the
remaining offset mentions (per-topic-partition consumer offsets) and clarified
the historical four→five identity note in §10. Design-stage PASS standard as
before.
