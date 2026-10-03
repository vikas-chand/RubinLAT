# M0 spec (verbatim from PROJECT_BRIEF v6 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-6 audit question: run 5 left ONE blocking item — the final N11 residue:
INCOMPLETE was attached to an EVENT identity whose fields are exactly what an
incomplete alert is missing. v6 adds identity level 0 (RAW MESSAGE = broker,
topic, offset/messageId; states PROMOTED/INCOMPLETE/DEAD_LETTERED) and makes
EVENT exist only by promotion once eligibility fields are present; §5, report/,
and §9-M3 relabeled to message level. Also closed: F15/N7 (protocol canonical
command = RERUN.sh) and N12 (bundle KNOWN_LIMITS labels).
Design-stage PASS standard: deferred implementation details are acceptable when
explicitly tracked in KNOWN_LIMITS or milestone exit criteria — FAIL is reserved
for defects that would corrupt M1a/M1b if implementation started now.
