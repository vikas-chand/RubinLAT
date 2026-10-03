# M1a spec — VERBATIM from PROJECT_BRIEF v8 §9:

- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
  cap + backpressure policy, and baseline observability (structured logs +
  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
  schema-valid report JSON — plus a queue kill/restart test with no job loss, and
  an identity-collision suite (same-revision retry; input-change revision +
  supersession; same-offset-different-partition messages incl. promotion-link
  referential integrity across them; promotion, INCOMPLETE-quarantine, and
  dead-letter paths) [F14,N5,N11].

Run-3 audit question: run 2 returned FAIL (15 = 11 partials + 4 new).
User directive: GRIND TO CLEAN PASS — all 15 addressed incl. distributed-
systems hardening (fencing tokens, durable byte-replay, snapshot resolver).
Judge each of the 15 RESOLVED/PARTIAL/UNRESOLVED in substance against code+tests
(run the suite: 105 tests). Same PASS standard: M1b-scoped analysis may be
stubbed if tracked; FAIL for contract violations or tests asserting less than spec.
