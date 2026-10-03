# M0 run-4 known limits (v4 brief)

1. Broker contracts doc-derived until M4 registration (config-discovery + canaries).
2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
3. Explosion-time estimator algorithm deferred to M1b design.
4. Constants (G=30 d, T_enrich=24 h, T_settle=72 h, queue depth cap value, retry N)
   are defaults frozen in the M1a schema doc, tunable before M4/M5 threshold freezes.
5. Trials-ledger formalization arrives with M2a.
6. The classification taxonomy behind episode hysteresis is deferred to the M1a
   schema doc (rule + ordering authority are specified in §5).
7. Same-author revision risk: check N11's fix in substance — the four-identity model
   must actually separate what run 3 said was conflated.
