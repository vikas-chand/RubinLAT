# M0 spec (verbatim from PROJECT_BRIEF v7 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-7 audit question: run 6 RESOLVED N11, F15/N7, N12 and found ONE new blocking
defect — the Kafka message key omitted partition, RawMessage was absent from the
schema inventory, M1a still said "four-identity", and the vertical slice bypassed
promotion. v7 fixes all four (tagged transport-specific message keys incl.
partition; RawMessage + promotion link in schemas; five-identity freeze; vertical
slice from RawMessage with cross-partition/promotion/quarantine/dead-letter
tests). Is anything still broken that would corrupt M1a/M1b if implementation
started now? Design-stage PASS standard as before: deferred implementation
details are acceptable when explicitly tracked.
