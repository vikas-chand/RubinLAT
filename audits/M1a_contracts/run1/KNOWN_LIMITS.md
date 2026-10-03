# M1a run-1 known limits

1. **Stub analysis**: the vertical slice's "analysis" is a hand-built Result object
   (schema-valid, N3-compliant). Real fermitools likelihood is M1b scope.
2. **exposure_s is an input** to scheduler.decide(), not computed (gtexpmap wiring
   is M1b). NO_EXPOSURE path is tested at the decision level only.
3. **Scheduler is decision functions + store**, not a daemon loop; the loop +
   latency SLOs are M5 scope by design (§9).
4. **Observability is baseline** per spec: structured JSON log lines + store-derived
   metrics. No dashboards (M5).
5. **Env**: threeML.lock.yml is a conda export of the dev machine; the Dockerfile is
   a recipe, NOT yet built/tested (no Docker on this machine verified). Tests run
   under base anaconda python 3.12 (has pytest/jsonschema/astropy); the analysis
   runtime (fermitools) is the threeML env. Two-env situation documented, not unified.
6. **Fixtures**: real lsst v11.1 + v7.4 packets (PROVENANCE.md pins URLs + SHA256s);
   sample VALUES are synthetic upstream test data (real format, not real sky events).
   The v7.4 sample is internally stale upstream (legacy l1dbId key) — kept as a
   secondary fixture only, not schema-validated.
7. **Kafka consumption itself is M4**: level-0 keys and persistence are implemented
   and tested, but no live consumer exists yet.
8. Same-author risk as ever: the builder wrote the tests. Check the tests actually
   assert the exit criteria (e.g. kill/restart reopens the SAME db file; the slice
   validates EVERY artifact against its schema).
