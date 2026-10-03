# M1a run-2 known limits (complete inventory — finding 13)

## Deliberately stubbed / deferred (with milestone home)
1. **Stub analysis** — the vertical slice's Result is hand-built (schema-valid,
   N3-compliant). Real fermitools binned/unbinned likelihood is M1b.
2. **exposure_s is an input** to scheduler.decide(); gtexpmap computation is M1b.
   Fail-closed behavior (None->WAIT_EXPOSURE, NaN/neg->raise) IS implemented+tested.
3. **No daemon loop** — scheduler is pure decision fns + claim/lease store. The
   loop + latency SLOs are M5 by design (§9).
4. **Live Kafka consumption is M4** — level-0 keys + persistence + idempotent
   ingest are implemented/tested; no live consumer yet.
5. **Naturally-null real alert deferred to M4** — the v11.1/v7.4 fixtures are real
   packets (byte-verified, pinned commit + SHA256) but with SYNTHETIC upstream test
   VALUES; a real alert with naturally-null optional fields requires a live capture
   (M4). The nulled derivative + the schema-nullable handling + the pinned .avsc
   nullability assertions cover the code path in the interim. Per the pinned
   diaSource.avsc, the eligibility trio (ra/dec/midpointMjdTai) is schema-REQUIRED
   and diaObjectId is schema-NULLABLE — validated as a regression test.
6. **fermitools version drift** — dev threeML env pins fermitools 2.2.0; the SN
   2017egm paper used 2.4.0 (+ fermipy 1.4). Documented as an explicit deviation in
   PROFILE_SN-r1.yaml; must be reconciled at M1b before quoting any TS number.
7. **Dockerfile is a recipe, not built** — no Docker verified on this machine. The
   explicit conda lock (env/threeML.conda-explicit.lock, 265 pkgs w/ md5) is real.
8. **PROFILE_SN-r1 simplifications vs the paper** (catalog radius, always-free index,
   profile-not-Bayesian UL, no PSF partitioning) are enumerated in the manifest's
   deviations_from_source block — intentional r1 scope, tracked for r2.

## Test environment
- Suite runs under /Users/salim/anaconda3/bin/python3 (3.12; has pytest/jsonschema/
  referencing/astropy/pyyaml). The analysis runtime (fermitools) is the threeML env.
  Two-env split documented, not unified (unification is M1b/container work).
- fastavro is NOT installed; avro_check.py is a stdlib structural validator (required-
  field + primitive-type checks against the pinned .avsc), not a full Avro decoder.

## Same-author caveat
The builder wrote the tests. The auditor should independently run the suite and probe
for gaps (as run 1 did — its forged-attempt and two-writer-race probes drove the
store rewrite). Adversarial re-probing encouraged.
