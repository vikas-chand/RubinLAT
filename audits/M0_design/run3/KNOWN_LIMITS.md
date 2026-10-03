# M0 run-3 known limits (v3 brief)

1. Broker contract details remain doc-derived until M4 registration (config-discovery
   + canaries mandated in §1).
2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
   r2 tracked in §4.
3. Explosion-time estimator: approach specified, algorithm deferred to M1b design.
4. Episode-rule constants (G=30 d, T_enrich=24 h) and latency margin are initial
   defaults, frozen in the M1a schema doc and tunable before M4-entry threshold
   freezing.
5. Trials-ledger formalization arrives with M2a pre-registration.
6. The v2->v3 revision was again written by the assistant that wrote v1/v2 — check
   substance over wording, especially the finality watermark (N1), job-revision
   identity (N2), and the M4/M5 sampling fixes (N5).
7. SPEC/MANIFEST/immutable-run-dir mechanics are NEW in protocol v3 — this run 3 is
   their first use; run1/run2 dirs were restructured retroactively (original findings
   files preserved unmodified).
