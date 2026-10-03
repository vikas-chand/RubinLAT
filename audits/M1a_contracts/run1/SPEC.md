# M1a spec (verbatim from PROJECT_BRIEF v8 §9)

> **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
> lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
> set (real Rubin packets incl. null-field ones), a durable job queue with a depth
> cap + backpressure policy, and baseline observability (structured logs +
> per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
> schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
> **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
> promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
> schema-valid report JSON — plus a queue kill/restart test with no job loss, and
> an identity-collision suite (same-revision retry; input-change revision +
> supersession; same-offset-different-partition messages incl. promotion-link
> referential integrity across them; promotion, INCOMPLETE-quarantine, and
> dead-letter paths) [F14,N5,N11].

(Note: "§4 four-identity model" in the frozen spec text predates v7's extension to
five; the schemas implement all FIVE identities per the final v8 §4.)

Run-1 audit question: does the implementation in code/ satisfy the §4/§5 contracts
and every M1a exit criterion IN SUBSTANCE? Run the test suite yourself and verify
the claims. Implementation-stage PASS standard: M1b-scoped functionality (real
fermitools analysis, exposure computation, daemon loop) may be stubbed IF the stubs
are honest and tracked; FAIL for contract violations, untested exit criteria, or
tests that assert less than the spec requires.
