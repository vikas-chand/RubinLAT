# M0 known limits (v2 brief) — for the auditor

1. **Broker contract details remain doc-derived.** §1 now mandates config-discovery at
   registration + canaries, but we have not yet registered with any broker; hostnames/
   topics in our notes may be stale. Resolved for real in M4.
2. **PROFILE_SN is deliberately simplified vs the SN 2017egm paper** (no PSF-type
   partitioning in v1) — that is why the M1b TS gate is widened to [20,40] instead of
   the paper's 26–33. Justification data will be in the M1b bundle.
3. **Explosion-time estimator (Channel A reference epoch) is specified only as an
   approach** (lightcurve rise fit / band-typical rise fallback), not an algorithm.
   Detailed spec deferred to M1b design; its error propagates into window boundaries.
4. **Trials ledger semantics** (§6 science gate) are named but not yet formalized —
   the complete accounting arrives with the M2a pre-registration doc.
5. **Latency margin and SLO numbers** (§4, §9-M5) are initial guesses to be tuned
   against measured FSSC behavior during M5 soak.
6. **The v1→v2 revision was written by the same assistant that wrote v1** — the audit
   should specifically check whether any run-1 finding was addressed in words but not
   in substance.
