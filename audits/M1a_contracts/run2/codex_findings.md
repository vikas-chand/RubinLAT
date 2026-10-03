Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: workspace-write [workdir, /tmp, $TMPDIR]
reasoning effort: ultra
reasoning summaries: none
session id: 019f7a90-5371-7d72-9f07-5b99c56e08f6
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M1a (contracts & substrate), run 2. Bundle: audits/M1a_contracts/run2/ (SPEC.md has the VERBATIM v8 §9 M1a text; KNOWN_LIMITS.md; MANIFEST.md; RERUN.sh). Your run-1 findings (13 blocking) are in audits/M1a_contracts/run1/codex_findings.md.
TASK:
1. RUN the suite yourself: cd code && /Users/salim/anaconda3/bin/python3 -m pytest tests/ -q . Verify it passes (expect 93). Do NOT modify files.
2. For EACH of your 13 run-1 findings, judge RESOLVED / PARTIAL / UNRESOLVED in substance against the actual code + tests (not the claims): #1 referential integrity (RECEIVED state, verified atomic promotion, jobs-require-events), #2 per-(logical_id,fingerprint) revision scoping, #3 canonical-JSON key (no delimiter collision), #4 episode taxonomy+per-channel gap+persisted receipt-ordered log, #5 supersession covers EXHAUSTED + report pointer rule, #6 N3 UL enforced + event-report requirements + format checker actually on, #7 claim/lease/requeue queue + transactional cap (there is a real 2-process race test) + SIGKILL-lease-reclaim, #8 fail-closed exposure, #9 content-addressed immutable self-healing mirror, #10 explicit conda lock + vendored GRB chain w/ hashes, #11 manifest schema+loader+deviations+bad-residual rule, #12 pinned .avsc + packet validation, #13 bundle hygiene (this bundle).
3. Adversarially probe for NEW defects that would corrupt M1a/M1b if implementation continued.
4. Check KNOWN_LIMITS is honest/complete; flag anything stubbed-but-undeclared.
OUTPUT: per-finding resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=008b45ec35e737c663bfddfd2b95860c10c34c94d1f39404d7163d3db4911375
codex
I’ll independently verify the bundle checksum and evidence, run the exact 93-test command, then trace every run-1 blocker into code and tests. I’ll also probe cross-cutting failure modes and compare any gaps against `KNOWN_LIMITS.md`; I won’t edit project files.
exec
/bin/zsh -lc '/Users/salim/anaconda3/bin/python3 -m pytest tests/ -q .' in /Users/salim/Desktop/Projects/RubinLAT/code
 succeeded in 779ms:
........................................................................ [ 77%]
.....................                                                    [100%]
93 passed in 0.57s

exec
/bin/zsh -lc 'pwd && git status --short && rg --files audits/M1a_contracts/run1 audits/M1a_contracts/run2 code | sort' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? code/
?? env/
?? notes/
audits/M1a_contracts/run1/KNOWN_LIMITS.md
audits/M1a_contracts/run1/MANIFEST.md
audits/M1a_contracts/run1/RERUN.sh
audits/M1a_contracts/run1/SPEC.md
audits/M1a_contracts/run1/audit_prompt.txt
audits/M1a_contracts/run1/codex_findings.md
audits/M1a_contracts/run1/precodex_code_hash.txt
audits/M1a_contracts/run2/KNOWN_LIMITS.md
audits/M1a_contracts/run2/MANIFEST.md
audits/M1a_contracts/run2/RERUN.sh
audits/M1a_contracts/run2/SPEC.md
audits/M1a_contracts/run2/audit_prompt.txt
audits/M1a_contracts/run2/codex_findings.md
audits/M1a_contracts/run2/precodex_hash.txt
code/manifests/PROFILE_GRB-r1.yaml
code/manifests/PROFILE_SN-r1.yaml
code/rubinlat/__init__.py
code/rubinlat/__pycache__/__init__.cpython-312.pyc
code/rubinlat/__pycache__/avro_check.cpython-312.pyc
code/rubinlat/__pycache__/identity.cpython-312.pyc
code/rubinlat/__pycache__/ingest.cpython-312.pyc
code/rubinlat/__pycache__/manifests.cpython-312.pyc
code/rubinlat/__pycache__/mirror.cpython-312.pyc
code/rubinlat/__pycache__/observability.cpython-312.pyc
code/rubinlat/__pycache__/scheduler.cpython-312.pyc
code/rubinlat/__pycache__/schemas.cpython-312.pyc
code/rubinlat/__pycache__/store.cpython-312.pyc
code/rubinlat/__pycache__/timescale.cpython-312.pyc
code/rubinlat/avro_check.py
code/rubinlat/identity.py
code/rubinlat/ingest.py
code/rubinlat/manifests.py
code/rubinlat/mirror.py
code/rubinlat/observability.py
code/rubinlat/scheduler.py
code/rubinlat/schemas.py
code/rubinlat/store.py
code/rubinlat/timescale.py
code/schemas/alertevent.schema.json
code/schemas/common.defs.json
code/schemas/latjob.schema.json
code/schemas/manifest.schema.json
code/schemas/rawmessage.schema.json
code/schemas/report.schema.json
code/schemas/result.schema.json
code/tests/__pycache__/test_avro_check.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_episode_log.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_identity.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_manifests.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_mirror.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_observability.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_schemas.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_store_scheduler.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_store_scheduler.cpython-312.pyc
code/tests/__pycache__/test_timescale.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_vertical_slice.cpython-312-pytest-8.3.5.pyc
code/tests/fixtures/PROVENANCE.md
code/tests/fixtures/avsc_v11_1/lsst.v11_1.alert.avsc
code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaForcedSource.avsc
code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaObject.avsc
code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaSource.avsc
code/tests/fixtures/avsc_v11_1/lsst.v11_1.mpc_orbits.avsc
code/tests/fixtures/avsc_v11_1/lsst.v11_1.ssSource.avsc
code/tests/fixtures/rubin_alert_sample_v11_1.json
code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json
code/tests/fixtures/rubin_alert_sample_v7_4.json
code/tests/test_avro_check.py
code/tests/test_episode_log.py
code/tests/test_identity.py
code/tests/test_manifests.py
code/tests/test_mirror.py
code/tests/test_observability.py
code/tests/test_schemas.py
code/tests/test_store_scheduler.py
code/tests/test_timescale.py
code/tests/test_vertical_slice.py
code/vendor/PROVENANCE.md
code/vendor/VENDOR_SHA256.txt
code/vendor/lat_loc/lat_sigma_sys/README.md
code/vendor/lat_loc/lat_sigma_sys/__init__.py
code/vendor/lat_loc/lat_sigma_sys/__pycache__/__init__.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/__pycache__/core.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/cli.py
code/vendor/lat_loc/lat_sigma_sys/core.py
code/vendor/lat_loc/lat_sigma_sys/data/__init__.py
code/vendor/lat_loc/lat_sigma_sys/data/__pycache__/__init__.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz
code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz
code/vendor/lat_loc/localize_validated.py

codex
The exact requested command passes: `93 passed in 0.57s`. I’m now checking whether those tests exercise the contractual edge cases in substance—not treating green tests as sufficient evidence.
exec
/bin/zsh -lc "shasum -a 256 audits/M1a_contracts/run2/MANIFEST.md audits/M1a_contracts/run2/SPEC.md audits/M1a_contracts/run2/KNOWN_LIMITS.md audits/M1a_contracts/run2/RERUN.sh && wc -l audits/M1a_contracts/run1/codex_findings.md audits/M1a_contracts/run2/SPEC.md audits/M1a_contracts/run2/KNOWN_LIMITS.md audits/M1a_contracts/run2/MANIFEST.md audits/M1a_contracts/run2/RERUN.sh && sed -n '1,260p' audits/M1a_contracts/run1/codex_findings.md && sed -n '1,320p' audits/M1a_contracts/run2/KNOWN_LIMITS.md && sed -n '1,320p' audits/M1a_contracts/run2/MANIFEST.md && sed -n '1,220p' audits/M1a_contracts/run2/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
008b45ec35e737c663bfddfd2b95860c10c34c94d1f39404d7163d3db4911375  audits/M1a_contracts/run2/MANIFEST.md
ce3e85244ae1685bba2b2a664f4c5d36891f8485d8826ce2cba388eb3f10bc17  audits/M1a_contracts/run2/SPEC.md
618d1d7bbbfab4eac202e15871bc3ec59e53ab0be8bbfd1824f5c38a7886cb6b  audits/M1a_contracts/run2/KNOWN_LIMITS.md
608508c5cc47fdcbdaefbc2b70bd4fdfd1ebb71bf47d9bca0e201790aa564014  audits/M1a_contracts/run2/RERUN.sh
    5967 audits/M1a_contracts/run1/codex_findings.md
      22 audits/M1a_contracts/run2/SPEC.md
      38 audits/M1a_contracts/run2/KNOWN_LIMITS.md
      63 audits/M1a_contracts/run2/MANIFEST.md
       7 audits/M1a_contracts/run2/RERUN.sh
    6097 total
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: workspace-write [workdir, /tmp, $TMPDIR]
reasoning effort: ultra
reasoning summaries: none
session id: 019f7657-2fbc-7143-ae4d-04b4ab3f1683
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M1a (contracts & substrate), run 1. Bundle: audits/M1a_contracts/run1/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Authoritative design: PROJECT_BRIEF.md v8 (M0 PASSED at audit run 8 — you wrote those findings; see audits/M0_design/run1..8/).
TASK:
1. Read the implementation: code/schemas/*.json, code/rubinlat/*.py, code/manifests/*.yaml, code/tests/*.py, code/tests/fixtures/PROVENANCE.md, env/.
2. RUN the test suite yourself: cd code && /Users/salim/anaconda3/bin/python3 -m pytest tests/ -q . Verify "66 passed". Do NOT modify any file.
3. Adversarially verify each M1a exit criterion in SPEC.md is met IN SUBSTANCE by actual tested behavior, not by assertion: five-identity semantics vs brief §4/§5 (partition in keys AND in provenance; INCOMPLETE at message level; slots stable; fingerprint completeness; EXHAUSTED at revision level; supersession pointers), schema invariants (N3 carve-out, PROMOTED->link, notice vs event reports), durable-queue kill/restart, backpressure, mirror integrity/idempotence, fixtures provenance, manifests vs their cited provenance (localize_validated.py for GRB; arXiv:2605.29909 per notes/sn2017egm_regression_target.md for SN), fake-clock ladder.
4. Check the KNOWN_LIMITS are honest and complete; flag anything stubbed but NOT declared.
OUTPUT: numbered findings (severity critical/major/minor + one-line action), then 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=1a688b7289555ddae7128e740e8da587d197f18a4711906b77d9b75f3c4aa265
codex
I’ll treat the bundle and PROJECT_BRIEF v8 as the contract, independently run the exact test command, and inspect both positive and adversarial behavior. I’m splitting the review into identity/schema, durability/backpressure/mirroring, and provenance/manifests/known-limits tracks while I verify the bundle hash, specification, implementation, and full suite. No files will be modified.
  → Verify audit bundle, authoritative criteria, and repository baseline
  • Run the exact full test suite and preserve evidence
  • Trace every exit criterion to implementation and adversarial tests
  • Audit provenance, manifests, environment, and declared limitations
  • Reconcile independent reviews and issue numbered verdict
exec
/bin/zsh -lc 'pwd && git status --short && shasum -a 256 audits/M1a_contracts/run1/MANIFEST.md && rg --files audits/M1a_contracts/run1 code/schemas code/rubinlat code/manifests code/tests env notes | sort' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? code/
?? env/
?? notes/
1a688b7289555ddae7128e740e8da587d197f18a4711906b77d9b75f3c4aa265  audits/M1a_contracts/run1/MANIFEST.md
audits/M1a_contracts/run1/KNOWN_LIMITS.md
audits/M1a_contracts/run1/MANIFEST.md
audits/M1a_contracts/run1/RERUN.sh
audits/M1a_contracts/run1/SPEC.md
audits/M1a_contracts/run1/audit_prompt.txt
audits/M1a_contracts/run1/codex_findings.md
audits/M1a_contracts/run1/precodex_code_hash.txt
code/manifests/PROFILE_GRB-r1.yaml
code/manifests/PROFILE_SN-r1.yaml
code/rubinlat/__init__.py
code/rubinlat/__pycache__/__init__.cpython-312.pyc
code/rubinlat/__pycache__/identity.cpython-312.pyc
code/rubinlat/__pycache__/ingest.cpython-312.pyc
code/rubinlat/__pycache__/mirror.cpython-312.pyc
code/rubinlat/__pycache__/observability.cpython-312.pyc
code/rubinlat/__pycache__/scheduler.cpython-312.pyc
code/rubinlat/__pycache__/schemas.cpython-312.pyc
code/rubinlat/__pycache__/store.cpython-312.pyc
code/rubinlat/__pycache__/timescale.cpython-312.pyc
code/rubinlat/identity.py
code/rubinlat/ingest.py
code/rubinlat/mirror.py
code/rubinlat/observability.py
code/rubinlat/scheduler.py
code/rubinlat/schemas.py
code/rubinlat/store.py
code/rubinlat/timescale.py
code/schemas/alertevent.schema.json
code/schemas/common.defs.json
code/schemas/latjob.schema.json
code/schemas/rawmessage.schema.json
code/schemas/report.schema.json
code/schemas/result.schema.json
code/tests/__pycache__/test_identity.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_mirror.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_observability.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_schemas.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_store_scheduler.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_timescale.cpython-312-pytest-8.3.5.pyc
code/tests/__pycache__/test_vertical_slice.cpython-312-pytest-8.3.5.pyc
code/tests/fixtures/PROVENANCE.md
code/tests/fixtures/rubin_alert_sample_v11_1.json
code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json
code/tests/fixtures/rubin_alert_sample_v7_4.json
code/tests/test_identity.py
code/tests/test_mirror.py
code/tests/test_observability.py
code/tests/test_schemas.py
code/tests/test_store_scheduler.py
code/tests/test_timescale.py
code/tests/test_vertical_slice.py
env/DEV_ENV.txt
env/Dockerfile
env/threeML.lock.yml
notes/archive/PROJECT_BRIEF_v1.md
notes/sn2017egm_regression_target.md

codex
The supplied `MANIFEST.md` hash matches exactly: `1a688b…aa265`. The repository baseline is entirely untracked, so Git cannot serve as a change detector; I’m treating the existing source and pre-existing Python cache artifacts as immutable evidence and will compare content separately where needed. I’m now running the requested interpreter and test invocation.
exec
/bin/zsh -lc 'cd code && /Users/salim/anaconda3/bin/python3 -m pytest tests/ -q' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 792ms:
..................................................................       [100%]
66 passed in 0.47s

exec
/bin/zsh -lc 'wc -l PROJECT_BRIEF.md audits/M1a_contracts/run1/SPEC.md audits/M1a_contracts/run1/KNOWN_LIMITS.md audits/M1a_contracts/run1/MANIFEST.md audits/M1a_contracts/run1/RERUN.sh code/rubinlat/*.py code/tests/*.py code/schemas/*.json code/manifests/*.yaml code/tests/fixtures/PROVENANCE.md env/* notes/sn2017egm_regression_target.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     301 PROJECT_BRIEF.md
      25 audits/M1a_contracts/run1/SPEC.md
      23 audits/M1a_contracts/run1/KNOWN_LIMITS.md
      40 audits/M1a_contracts/run1/MANIFEST.md
       8 audits/M1a_contracts/run1/RERUN.sh
       7 code/rubinlat/__init__.py
     144 code/rubinlat/identity.py
      71 code/rubinlat/ingest.py
      97 code/rubinlat/mirror.py
      28 code/rubinlat/observability.py
      88 code/rubinlat/scheduler.py
      40 code/rubinlat/schemas.py
     246 code/rubinlat/store.py
      55 code/rubinlat/timescale.py
      99 code/tests/test_identity.py
      67 code/tests/test_mirror.py
      57 code/tests/test_observability.py
     211 code/tests/test_schemas.py
     196 code/tests/test_store_scheduler.py
      42 code/tests/test_timescale.py
     186 code/tests/test_vertical_slice.py
      64 code/schemas/alertevent.schema.json
      91 code/schemas/common.defs.json
      96 code/schemas/latjob.schema.json
      75 code/schemas/rawmessage.schema.json
     101 code/schemas/report.schema.json
     143 code/schemas/result.schema.json
      47 code/manifests/PROFILE_GRB-r1.yaml
      47 code/manifests/PROFILE_SN-r1.yaml
     103 code/tests/fixtures/PROVENANCE.md
       1 env/DEV_ENV.txt
      21 env/Dockerfile
     306 env/threeML.lock.yml
     258 notes/sn2017egm_regression_target.md
    3384 total

exec
/bin/zsh -lc "sed -n '1,360p' PROJECT_BRIEF.md && sed -n '1,120p' audits/M1a_contracts/run1/SPEC.md && sed -n '1,120p' audits/M1a_contracts/run1/KNOWN_LIMITS.md && sed -n '1,160p' audits/M1a_contracts/run1/MANIFEST.md && sed -n '1,80p' audits/M1a_contracts/run1/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline

**v8 — 2026-07-17.** Audit trail: runs 1–5 (15→11→1→1→1, N11 resolved at v6);
run 6 FAIL/1 (partition in message key) → v7; run 7
(`audits/M0_design/run7/codex_findings.md`) FAIL/1 (the §5 provenance sentence
still carried the partition-less key — same fix, second location) → v8.
Finding→section map in §10. v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`;
later versions recoverable from the audit-run logs.

**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
produce versioned, reproducible per-alert reports.
**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v3) before it counts.

---

## 1. Verified operational constraints (researched 2026-07-17; sources inline)

- Rubin alert stream live 2026-02-24; LSST began 2026-06-30; up to ~7M alerts/night,
  emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io).
- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
  diaSource/forced-photometry history and cutouts are *nullable and schema-evolving*
  (prompt-products.lsst.io; lsst/alert_packet schema v11.x). Every packet field we use
  is optional in our schema, with broker-REST enrichment as fallback and a persistent
  local object state as the source of truth.
- **LAT data latency:** in practice ~8–12 h (Cicerone/Operations; 2FLGC arXiv:1906.11403)
  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
  *measured data horizons*, never on wall-clock alone (§4 scheduler).
- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
  i.e. **mutable** [F11]; fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
  We maintain a local, atomically-synced, checksummed mirror; every analysis records the
  data-horizon timestamp + input SHA256s it used.
- Brokers: Lasair (SQL filters, Sherlock context incl. `ORPHAN` = *no catalog match only*
  [F8] — necessary, not sufficient; must be combined with rise-rate/real-bogus/|b| cuts),
  Fink (topic-per-filter Kafka; **fast-transient topic availability to be confirmed at
  registration** [F8]), ALeRCE (REST classifier probabilities). **All endpoints, hostnames,
  and topic formulas are configuration discovered at authenticated registration time and
  validated with live canaries — never hard-coded from docs** [F8]. Broker replay queues
  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
  consumer offsets (per topic-partition) are persisted locally with gap
  monitoring [F8].

## 2. Prior art (adapt, don't invent)

Seeded fixed-position TS/UL: LAT GW pipeline (arXiv:1606.04901), IceCube realtime
follow-up (arXiv:2401.06666). Excess monitoring: FAVA. Multiplets: gamma_transients
(Galaxies 11, 88), Akerlof matched filters (arXiv:1010.1436/1010.1588), DBSCAN
(A&A 549, A138); Xing et al. FRB 20240114A quadruplet (arXiv:2411.06996 — **arXiv v1,
unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
regression spec in `notes/sn2017egm_regression_target.md`.
No published automated optical-survey→LAT seeded pipeline found (niche open).

## 3. Science channels — reference epochs differ [F2]

| | Channel A: SN-like | Channel B: GRB-like / orphan |
|---|---|---|
| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
| Multiplet search | optional, long windows | core deliverable, short windows |
| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |

## 4. Architecture

```
ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
scheduler/  AlertEvent → per-window LATJobs.
            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
              W > 0 (else reportable state NO_EXPOSURE).
            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
              spec). Runs before that are PROVISIONAL.
            IDENTITY MODEL [N2,N11] — five identities, never conflated:
              0. RAW MESSAGE — tagged key by transport: Kafka = (source, topic,
                 PARTITION, offset) — offsets are unique only within a
                 partition; non-Kafka (REST poll, manual submission) =
                 (source, provider messageId, else payload content hash).
                 The ingest unit, always identifiable even when the payload is
                 deficient.  Message state: PROMOTED | INCOMPLETE (quarantined,
                 §5) | DEAD_LETTERED.  INCOMPLETE lives HERE — a message
                 missing eligibility fields has no event identity to carry a
                 state.  Promotion is recorded as an explicit RawMessage→Event
                 link.
              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
                 a raw message that carries all eligibility fields (§5).  Only
                 events produce jobs.
              2. LOGICAL JOB = (event, channel, profile release, WINDOW SLOT):
                 the slot is a named ordinal (GRB_W1..W4; SN_W1..W4, SN_FULL),
                 **stable across T_exp revisions** — re-estimated epochs change a
                 slot's resolved boundaries, they never spawn a new job.
              3. INPUT REVISION: fingerprint = SHA256 of the canonical complete
                 execution-input record {seed RA/Dec, reference-epoch value used
                 (T_alert or current T_exp), resolved window boundaries,
                 data-snapshot hash, analysis-manifest version,
                 catalog/calibration versions}.  ANY change to that record ⇒ a
                 new revision of the same logical job; later revisions supersede
                 earlier ones (supersession recorded, all revisions kept).
              4. ATTEMPT: unique execution id (UUID).  Retries of the same
                 revision are new attempts — they cannot collide.
            ORTHOGONAL FIELDS [N8,N11]:
              lifecycle (per attempt): QUEUED → RUNNING → DONE
              outcome  (per attempt): SUCCESS | NO_EXPOSURE | FAILED
              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
                attempts — exhaustion lives at the revision level, distinct from
                any single attempt's FAILED outcome) | SUPERSEDED
              finality (per revision): PROVISIONAL | FINAL (watermark above)
              A report presents the newest unsuperseded revision's (finality,
              latest-attempt outcome, status), with a superseded-revision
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
# M1a run-2 manifest (2026-07-19 08:28 CDT)

## Control inputs (audit bundle):
ce3e85244ae1685bba2b2a664f4c5d36891f8485d8826ce2cba388eb3f10bc17  audits/M1a_contracts/run2/SPEC.md
618d1d7bbbfab4eac202e15871bc3ec59e53ab0be8bbfd1824f5c38a7886cb6b  audits/M1a_contracts/run2/KNOWN_LIMITS.md
0395f6aa63a1eee490a19b3b207321f59bff3a07991c3768ead8dfcd488293d1  audits/M1a_contracts/run2/audit_prompt.txt
608508c5cc47fdcbdaefbc2b70bd4fdfd1ebb71bf47d9bca0e201790aa564014  audits/M1a_contracts/run2/RERUN.sh
6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
804bebb96808da9f54c74cb38646856e350f12ea1680fdda0fa048753077ac62  PROJECT_BRIEF.md

## Implementation (code):
4c1e9988301e680d85e555c3a4da559f37f82820af09f7925bc2c8462bdd57a5  code/schemas/alertevent.schema.json
2a64d2ac552a404304b57c4006764180b1e2a90d4053576ebb7f01e258e3a918  code/schemas/common.defs.json
76f1e8826a4af5f6f26e89669f987e2958906c6011df5af8f7382dab11c27435  code/schemas/latjob.schema.json
c99a7ea49834457f5c7c252ec0c109c2b9ac94f20ece432b076abafc4a192425  code/schemas/manifest.schema.json
7c4124444214092071af9b4dbd9b88a31370e7b4802398e18b4ce9c6b571abe1  code/schemas/rawmessage.schema.json
d774adf64a52722feddb55271c376fb67cc91b2fe45e8ebcd5c0c1edc3480fd6  code/schemas/report.schema.json
5cb3d0e08cd03b9d0fa691f9f0425dacddd33ca964246b5c821cd000257dba6a  code/schemas/result.schema.json
0a068fe8d131ba021fa00bb9837d1dec8d6c20fc6c03f535f052ba8c9adcfc29  code/manifests/PROFILE_GRB-r1.yaml
eaedc980589b9996326ea0cfa00ed1e1b532b7c3445bfae08400662bf5e0b076  code/manifests/PROFILE_SN-r1.yaml
4370fbe70daccff6a49eabaa0ce3460c3522d37bb347531710c4473dc7b4bcf8  code/rubinlat/__init__.py
adc0081755bf1b21b928e316ce3be9766d7cb991d440afeb794db3f147e0f844  code/rubinlat/avro_check.py
d7571d21f98b4507d7e0b47c4df81835db0f02b86c32bc55d1f5c61b04964f6f  code/rubinlat/identity.py
c2aace11fe1c2df579dee507803121cf35b46599dcc7408779dacc303f0f9144  code/rubinlat/ingest.py
cacbba6214bcb1063f652c05f7d24275fc4143b54ff16ee056ffdafb531dcc9d  code/rubinlat/manifests.py
f4c4a6c4dc0c62334f7d598b4f80513dde7b8a6a09962ca9dee79aa5c7ac0456  code/rubinlat/mirror.py
786f00a4b4eeafa9c5eb82a201f79bd71b375f622379586ba5f79ce440b47082  code/rubinlat/observability.py
2f4caef85dc3ddc95c79d9f5730a5457f9a2e527d7db1172d6d7d646a0c1a100  code/rubinlat/scheduler.py
2b357ae50a62a5236b6edf81294d5094bf3c53c7bea3c0a59d44eaaca60cfc2f  code/rubinlat/schemas.py
339c0bb8f38c9a0097a9e84213048369a30cc84ec2e848eab7920499a4ea610f  code/rubinlat/store.py
008b61682b16d58dacf74170729fd4b0d312d5bbcfb8b92bcedd0cb297c2f61d  code/rubinlat/timescale.py
815717629d516d6acb4f502ec6fe29e4d4567ca233b08990fabcd2854d1eb1f8  code/tests/test_avro_check.py
e88321ba0a18976a368e40f81b98e19d4d6ab9974271a6eb87c418fd14bc4ffc  code/tests/test_episode_log.py
3d361db96669f17d22406caf3e55976c3e2e0bbdc590380c159df799992bcf7b  code/tests/test_identity.py
108934171215b769768151322c9cf8bf71dfc6392756f51316302b49dc28085b  code/tests/test_manifests.py
7e37e1d4afb82807c5bfd8d473960c701b1d28f3b8f2cbd1f7b045a1b773da18  code/tests/test_mirror.py
74b1eb4dcc58402827bfe9328af59b516283e64a4ffbc87b3905ce364676c0f3  code/tests/test_observability.py
9f33d9d103fe034bfca1a090b899ef5d586fffa41243948746ca95bbbbf0439e  code/tests/test_schemas.py
ec55c968daf474764998e4e631635a51953342abdc6820c4873dfadaa95b4cae  code/tests/test_store_scheduler.py
7ed9a9f282f15a5ab94abf463ffdb897fead3cb6b29a01fcf1cc7a6100db84bb  code/tests/test_timescale.py
90275eeb9a6eef9e726966fddbc2e40ecb4abbd13a8e372e33cca4f657fdb1d7  code/tests/test_vertical_slice.py

## Fixtures + provenance + vendored + env:
9b9227785ae1e06286c7411843b4ac96ef7101b617bbacd84cadfa17d8bce7db  code/tests/fixtures/rubin_alert_sample_v11_1.json
8386d4c167f5b0fd426e82f1557579b686255f3ad05a8f75507a62dfd0c523c5  code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json
7683a9cb4709421bdefd475b1f9c94416758a282ff248e6cb912ee2dfc99c5bb  code/tests/fixtures/rubin_alert_sample_v7_4.json
b083a916fa881a0c7d9840f4688328e317adce10167ee2e71c8ea93eeb92aea7  code/tests/fixtures/PROVENANCE.md
f5b5966893abf392e0ae58e179e1ca48d49a86efe241685786c8caeb7b47777c  code/tests/fixtures/avsc_v11_1/lsst.v11_1.alert.avsc
c14abceaae2008636a33fc52b62d178ba524742632af98d8aa7f21073899f290  code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaForcedSource.avsc
0f6b21a7b124bfd883e2be3e91cf5a65e033e3ab9347e77c4a5dfd83a33ee582  code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaObject.avsc
899811a2f369878d70d3698bf71f2c2c79b22c58c22f94c5c2219d51430419f6  code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaSource.avsc
c9a1f6b3c05c9dcb9389288d2d4963ada965ae7dee387b8954af0d2d66e5d133  code/tests/fixtures/avsc_v11_1/lsst.v11_1.mpc_orbits.avsc
bb87e4d2ace9b53d7c46dd47a3ead4c0a317a0a43a80e4ee6973f5ed1839d01d  code/tests/fixtures/avsc_v11_1/lsst.v11_1.ssSource.avsc
086364b43083b5612fff88a33dc42c9aff8fc4cc318a7ec5d9f48ea028af0d32  code/vendor/VENDOR_SHA256.txt
1e0851c57883d5c782b277ee992093697a5ffe2e49061cebb96b17ad5eca4a40  code/vendor/PROVENANCE.md
2545b4efd4691fe4a42be63e7ce012aec9c3ec0ff634e33a98fcb41333b6087b  env/threeML.conda-explicit.lock
4a3217fc42c59fd915be500b1e5547789efc781133e854a617c6cc67fbc6598d  env/Dockerfile

## Prior findings:
766f30ab465c3a8a5b6dcdc86f0d71b6b076fd4da1eeb1c7e7c4344e7dfc42e6  audits/M1a_contracts/run1/codex_findings.md

Test cmd + result at bundle time: cd code && python3 -m pytest tests/ -q -> '93 passed'
Rerun: audits/M1a_contracts/run2/RERUN.sh . codex gpt-5.6-sol @ ultra.
#!/bin/zsh
set -e
RUN=audits/M1a_contracts/run2
MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
codex exec --skip-git-repo-check --sandbox workspace-write \
  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
  < /dev/null > $RUN/codex_findings.md 2>&1

exec
/bin/zsh -lc 'tail -n 220 audits/M1a_contracts/run1/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
AUDIT_PROTOCOL.md:27:The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
AUDIT_PROTOCOL.md:28:SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
AUDIT_PROTOCOL.md:34:nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
AUDIT_PROTOCOL.md:37:`nohup`/PID capture but must still execute `RERUN.sh` itself.)
AUDIT_PROTOCOL.md:48:`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
code/manifests/PROFILE_GRB-r1.yaml:3:# LAT_Localization_Systematics/code/localize_validated.py (M0 of that project:
audits/M1a_contracts/run1/KNOWN_LIMITS.md:4:   (schema-valid, N3-compliant). Real fermitools likelihood is M1b scope.
audits/M1a_contracts/run1/KNOWN_LIMITS.md:14:   runtime (fermitools) is the threeML env. Two-env situation documented, not unified.
env/Dockerfile:7:# fermitools is conda-installable from the fermi channel; the lock file pins
env/Dockerfile:11:      python=3.11 fermitools fermipy astropy numpy scipy pyyaml \
audits/M1a_contracts/run1/audit_prompt.txt:1:You are the independent milestone auditor for the RubinLAT project, auditing milestone M1a (contracts & substrate), run 1. Bundle: audits/M1a_contracts/run1/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Authoritative design: PROJECT_BRIEF.md v8 (M0 PASSED at audit run 8 — you wrote those findings; see audits/M0_design/run1..8/).
audits/M1a_contracts/run1/audit_prompt.txt:5:3. Adversarially verify each M1a exit criterion in SPEC.md is met IN SUBSTANCE by actual tested behavior, not by assertion: five-identity semantics vs brief §4/§5 (partition in keys AND in provenance; INCOMPLETE at message level; slots stable; fingerprint completeness; EXHAUSTED at revision level; supersession pointers), schema invariants (N3 carve-out, PROMOTED->link, notice vs event reports), durable-queue kill/restart, backpressure, mirror integrity/idempotence, fixtures provenance, manifests vs their cited provenance (localize_validated.py for GRB; arXiv:2605.29909 per notes/sn2017egm_regression_target.md for SN), fake-clock ladder.
code/rubinlat/store.py:3:Implements the five-identity persistence with the M1a requirements:
env/threeML.lock.yml:32:  - brotli-python=1.1.0
env/threeML.lock.yml:61:  - fermitools=2.2.0
env/threeML.lock.yml:62:  - fermitools-data=0.18
env/threeML.lock.yml:91:  - ipython=8.18.1
env/threeML.lock.yml:207:  - python=3.9.20
env/threeML.lock.yml:306:prefix: /Users/salim/anaconda3/envs/threeML
audits/M1a_contracts/run1/SPEC.md:7:> per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M1a_contracts/run1/SPEC.md:17:(Note: "§4 four-identity model" in the frozen spec text predates v7's extension to
audits/M1a_contracts/run1/SPEC.md:23:fermitools analysis, exposure computation, daemon loop) may be stubbed IF the stubs
audits/M1a_contracts/run1/MANIFEST.md:39:Rerun: execute audits/M1a_contracts/run1/RERUN.sh from the project root.
audits/M1a_contracts/run1/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project, auditing milestone M1a (contracts & substrate), run 1. Bundle: audits/M1a_contracts/run1/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Authoritative design: PROJECT_BRIEF.md v8 (M0 PASSED at audit run 8 — you wrote those findings; see audits/M0_design/run1..8/).
audits/M1a_contracts/run1/codex_findings.md:18:3. Adversarially verify each M1a exit criterion in SPEC.md is met IN SUBSTANCE by actual tested behavior, not by assertion: five-identity semantics vs brief §4/§5 (partition in keys AND in provenance; INCOMPLETE at message level; slots stable; fingerprint completeness; EXHAUSTED at revision level; supersession pointers), schema invariants (N3 carve-out, PROMOTED->link, notice vs event reports), durable-queue kill/restart, backpressure, mirror integrity/idempotence, fixtures provenance, manifests vs their cited provenance (localize_validated.py for GRB; arXiv:2605.29909 per notes/sn2017egm_regression_target.md for SN), fake-clock ladder.
audits/M1a_contracts/run1/codex_findings.md:43:audits/M1a_contracts/run1/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:107:/bin/zsh -lc 'wc -l PROJECT_BRIEF.md audits/M1a_contracts/run1/SPEC.md audits/M1a_contracts/run1/KNOWN_LIMITS.md audits/M1a_contracts/run1/MANIFEST.md audits/M1a_contracts/run1/RERUN.sh code/rubinlat/*.py code/tests/*.py code/schemas/*.json code/manifests/*.yaml code/tests/fixtures/PROVENANCE.md env/* notes/sn2017egm_regression_target.md' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:113:       8 audits/M1a_contracts/run1/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:146:/bin/zsh -lc "sed -n '1,360p' PROJECT_BRIEF.md && sed -n '1,120p' audits/M1a_contracts/run1/SPEC.md && sed -n '1,120p' audits/M1a_contracts/run1/KNOWN_LIMITS.md && sed -n '1,160p' audits/M1a_contracts/run1/MANIFEST.md && sed -n '1,80p' audits/M1a_contracts/run1/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:269:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
audits/M1a_contracts/run1/codex_findings.md:342:- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
audits/M1a_contracts/run1/codex_findings.md:345:  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
audits/M1a_contracts/run1/codex_findings.md:357:  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
audits/M1a_contracts/run1/codex_findings.md:422:Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
audits/M1a_contracts/run1/codex_findings.md:431:RERUN.sh (executable, hashed — no quoting ambiguity) · N12→§4 audit/ label v3,
audits/M1a_contracts/run1/codex_findings.md:436:F15/N7→protocol canonical command = the bundle's RERUN.sh · N12→run-bundle
audits/M1a_contracts/run1/codex_findings.md:455:> per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M1a_contracts/run1/codex_findings.md:465:(Note: "§4 four-identity model" in the frozen spec text predates v7's extension to
audits/M1a_contracts/run1/codex_findings.md:471:fermitools analysis, exposure computation, daemon loop) may be stubbed IF the stubs
audits/M1a_contracts/run1/codex_findings.md:477:   (schema-valid, N3-compliant). Real fermitools likelihood is M1b scope.
audits/M1a_contracts/run1/codex_findings.md:487:   runtime (fermitools) is the threeML env. Two-env situation documented, not unified.
audits/M1a_contracts/run1/codex_findings.md:535:Rerun: execute audits/M1a_contracts/run1/RERUN.sh from the project root.
audits/M1a_contracts/run1/codex_findings.md:1610:     3	Implements the five-identity persistence with the M1a requirements:
audits/M1a_contracts/run1/codex_findings.md:3394:     3	# LAT_Localization_Systematics/code/localize_validated.py (M0 of that project:
audits/M1a_contracts/run1/codex_findings.md:3659:    68	> "We performed a binned analysis within a region of interest (ROI) of 10°×10° centered at the SLSN optical position with 8 energy bins per decade, and spatial bins of 0.05°. The data reduction was performed using the LAT Fermitools version 2.4.0 and fermipy (Wood et al., 2017) version 1.4."
audits/M1a_contracts/run1/codex_findings.md:3671:    80	> "We then used the optimize function of fermipy ... Finally we performed another fit leaving only the normalization of the nearby sources (<3°) free to vary, together with the isotropic and diffuse components."
audits/M1a_contracts/run1/codex_findings.md:3679:    88	> "we performed our light curve analysis with the lightcurve function of fermipy with 6-month and 15-day time bins where the Galactic diffuse background normalization is frozen to the best-fit value of the full time period. In order to accommodate variable sources in the ROI over time (other than our target), the normalization was set free for any source reaching TS>16 in any time bin."
audits/M1a_contracts/run1/codex_findings.md:3821:   230	- Software of record: Fermitools 2.4.0, fermipy 1.4 (fermipy `lightcurve`, `optimize`, `localize`; `gtsrcprob` for photon weights; ULs via `IntegralUpperLimit.calc_int`, 95% CL when TS<4).
audits/M1a_contracts/run1/codex_findings.md:3859:     7	# fermitools is conda-installable from the fermi channel; the lock file pins
audits/M1a_contracts/run1/codex_findings.md:3863:    11	      python=3.11 fermitools fermipy astropy numpy scipy pyyaml \
audits/M1a_contracts/run1/codex_findings.md:3909:    32	  - brotli-python=1.1.0
audits/M1a_contracts/run1/codex_findings.md:3938:    61	  - fermitools=2.2.0
audits/M1a_contracts/run1/codex_findings.md:3939:    62	  - fermitools-data=0.18
audits/M1a_contracts/run1/codex_findings.md:3968:    91	  - ipython=8.18.1
audits/M1a_contracts/run1/codex_findings.md:4084:   207	  - python=3.9.20
audits/M1a_contracts/run1/codex_findings.md:4183:   306	prefix: /Users/salim/anaconda3/envs/threeML
audits/M1a_contracts/run1/codex_findings.md:4186:/bin/zsh -lc "rg --files /Users/salim/Desktop/Projects | rg '("'^|/)localize_validated'"\\.py"'$|LAT_Localization_Systematics'"' | head -200" in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:4390:/bin/zsh -lc "rg --files /Users/salim/Desktop/Projects/LAT_Localization_Systematics | rg '/localize_validated\\.py"'$'"'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:4392:/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py
audits/M1a_contracts/run1/codex_findings.md:4395:/bin/zsh -lc 'wc -l /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py && nl -ba /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:4397:     252 /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py
audits/M1a_contracts/run1/codex_findings.md:4423:    26	             (Path(os.environ.get("CONDA_PREFIX", "/opt/anaconda/envs/fermi")) / "share/fermitools"))
audits/M1a_contracts/run1/codex_findings.md:4427:    30	# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
audits/M1a_contracts/run1/codex_findings.md:4481:    84	    read directly from the catalog FITS (no fermipy) via the project's add_4fgl module."""
audits/M1a_contracts/run1/codex_findings.md:4672:    19	   commands for every claimed result; environment identification (conda-lock hash /
audits/M1a_contracts/run1/codex_findings.md:4673:    20	   container tag, fermitools + key package versions); paths to raw outputs backing
audits/M1a_contracts/run1/codex_findings.md:4680:    27	The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
audits/M1a_contracts/run1/codex_findings.md:4681:    28	SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
audits/M1a_contracts/run1/codex_findings.md:4687:    34	nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
audits/M1a_contracts/run1/codex_findings.md:4690:    37	`nohup`/PID capture but must still execute `RERUN.sh` itself.)
audits/M1a_contracts/run1/codex_findings.md:4701:    48	`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
audits/M1a_contracts/run1/codex_findings.md:4722:You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 5. Bundle: audits/M0_design/run5/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v5), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run4/codex_findings.md.
audits/M1a_contracts/run1/codex_findings.md:4743:audits/M0_design/run5/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:4747:/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4}/codex_findings.md audits/M0_design/run5/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh,codex_findings.md,audit_prompt.txt}' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:4758:       8 audits/M0_design/run5/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:4764:/bin/zsh -lc 'nl -ba AUDIT_PROTOCOL.md && nl -ba PROJECT_BRIEF.md && nl -ba audits/M0_design/run5/SPEC.md && nl -ba audits/M0_design/run5/KNOWN_LIMITS.md && nl -ba audits/M0_design/run5/MANIFEST.md && nl -ba audits/M0_design/run5/RERUN.sh && nl -ba audits/M0_design/run5/audit_prompt.txt && nl -ba audits/M0_design/run5/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:4784:    19	   commands for every claimed result; environment identification (conda-lock hash /
audits/M1a_contracts/run1/codex_findings.md:4785:    20	   container tag, fermitools + key package versions); paths to raw outputs backing
audits/M1a_contracts/run1/codex_findings.md:4813:    48	`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
audits/M1a_contracts/run1/codex_findings.md:4943:You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 6. Bundle: audits/M0_design/run6/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v6), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run5/codex_findings.md.
audits/M1a_contracts/run1/codex_findings.md:4961:audits/M0_design/run6/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:4969:/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4,5}/codex_findings.md audits/M0_design/run6/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh,codex_findings.md,audit_prompt.txt} && shasum -a 256 audits/M0_design/run6/MANIFEST.md && shasum -a 256 PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run6/{SPEC.md,KNOWN_LIMITS.md,RERUN.sh}' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:4981:       8 audits/M0_design/run6/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:4990:57b36e67e501055436896821754b79d5ad6c6916cbaecf26ec5e0871f06eafda  audits/M0_design/run6/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:4993:/bin/zsh -lc 'nl -ba PROJECT_BRIEF.md && nl -ba AUDIT_PROTOCOL.md && nl -ba audits/M0_design/run6/SPEC.md && nl -ba audits/M0_design/run6/KNOWN_LIMITS.md && nl -ba audits/M0_design/run6/MANIFEST.md && nl -ba audits/M0_design/run6/RERUN.sh' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:5110:   116	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
audits/M1a_contracts/run1/codex_findings.md:5164:You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 7. Bundle: audits/M0_design/run7/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v7), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run6/codex_findings.md.
audits/M1a_contracts/run1/codex_findings.md:5165:TASK: judge whether run-6's single blocking finding (Kafka partition in the message key; RawMessage schema + promotion link; five-identity freeze; vertical slice through promotion) is RESOLVED by v7, and whether v7 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M1a_contracts/run1/codex_findings.md:5172:/bin/zsh -lc "pwd && rg --files -g 'PROJECT_BRIEF.md' -g 'AUDIT_PROTOCOL.md' -g 'audits/M0_design/run*/codex_findings.md' -g 'audits/M0_design/run7/**' | sort && shasum -a 256 audits/M0_design/run7/MANIFEST.md && wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4,5,6}/codex_findings.md audits/M0_design/run7/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh}" in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:5185:audits/M0_design/run7/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:5201:       8 audits/M0_design/run7/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:5205:/bin/zsh -lc 'nl -ba PROJECT_BRIEF.md && nl -ba AUDIT_PROTOCOL.md && for f in audits/M0_design/run7/SPEC.md audits/M0_design/run7/KNOWN_LIMITS.md audits/M0_design/run7/MANIFEST.md audits/M0_design/run7/RERUN.sh; do nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:5327:   121	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
audits/M1a_contracts/run1/codex_findings.md:5385:You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 8. Bundle: audits/M0_design/run8/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v8), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run7/codex_findings.md.
audits/M1a_contracts/run1/codex_findings.md:5407:audits/M0_design/run8/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:5414:/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run8/SPEC.md audits/M0_design/run8/KNOWN_LIMITS.md audits/M0_design/run8/MANIFEST.md audits/M0_design/run8/RERUN.sh audits/M0_design/run{1,2,3,4,5,6,7}/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:5421:       8 audits/M0_design/run8/RERUN.sh
audits/M1a_contracts/run1/codex_findings.md:5432:/bin/zsh -lc "sed -n '1,360p' PROJECT_BRIEF.md && sed -n '1,120p' AUDIT_PROTOCOL.md && sed -n '1,120p' audits/M0_design/run8/SPEC.md && sed -n '1,120p' audits/M0_design/run8/KNOWN_LIMITS.md && sed -n '1,160p' audits/M0_design/run8/MANIFEST.md && sed -n '1,120p' audits/M0_design/run8/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
audits/M1a_contracts/run1/codex_findings.md:5555:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
audits/M1a_contracts/run1/codex_findings.md:5680:/bin/zsh -lc "shasum -a 256 code/tests/fixtures/*.json code/tests/fixtures/PROVENANCE.md env/* notes/sn2017egm_regression_target.md /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py && wc -c code/tests/fixtures/*.json && /Users/salim/anaconda3/bin/python3 - <<'PY'
audits/M1a_contracts/run1/codex_findings.md:5701:d40594178c49c85ac1a9f3f4c4fca7f37b940272d5d56f6d5b65b08d8f75a944  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py

exec
/bin/zsh -lc "stat -f '%Sp %N' audits/M1a_contracts/run1/RERUN.sh && test -d code/vendor; echo code_vendor_exists="'$? && /Users/salim/anaconda3/bin/python3 - <<'"'PY'
import sys
from pathlib import Path
sys.path.insert(0,str(Path('code').resolve()))
from rubinlat import schemas
print('invalid_datetime_valid=', schemas.is_valid('rawmessage.schema', {
 'schema_version':'1','key':{'transport':'kafka','source':'s','topic':'t','partition':0,'offset':0},
 'received_utc':'not-a-date','payload_sha256':'a'*64,
 'admitting_filter':{'filter_name':'f','policy_version':'v'},'state':'PROMOTED',
 'promotion':{'event':{'diaObjectId':'x','episodeId':0},'promoted_utc':'also-bad'}}))
PY" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
-rwxr-xr-x audits/M1a_contracts/run1/RERUN.sh
code_vendor_exists=1
invalid_datetime_valid= True

collab: Wait
collab: Wait
Bundle hash, exact suite, full implementation/schema/test review, and adversarial temp-store/mirror probes are complete. Independent tracks agree on multiple substantive blockers; final reconciliation is underway.
  ✓ Verify audit bundle, authoritative criteria, and repository baseline
  ✓ Run the exact full test suite and preserve evidence
  ✓ Trace every exit criterion to implementation and adversarial tests
  ✓ Audit provenance, manifests, environment, and declared limitations
  → Reconcile independent reviews and issue numbered verdict
Independent tracks reconciled with direct adversarial probes. Multiple exit criteria fail in actual behavior despite the green suite; the audit is complete.
  ✓ Verify audit bundle, authoritative criteria, and repository baseline
  ✓ Run the exact full test suite and preserve evidence
  ✓ Trace every exit criterion to implementation and adversarial tests
  ✓ Audit provenance, manifests, environment, and declared limitations
  ✓ Reconcile independent reviews and issue numbered verdict
codex
Manifest SHA256 matched, all 31 listed artifact hashes remained unchanged, and the exact suite returned `66 passed in 0.47s`. The green suite does not establish several exit criteria in substance.

1. **Critical — RawMessage→Event→Job integrity is broken.** Eligible ingest persists `PROMOTED` before a promotion link exists; `promote()` accepts invalid or mismatched event identity/provenance; and jobs require no existing Event ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:95), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:124), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:163)). I created a queued attempt with zero Event rows after an INCOMPLETE ingest. The cross-partition test stores `{}` as each event, so it does not verify provenance referential integrity ([test_observability.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_observability.py:40)).  
   **Action:** Make promotion atomic and schema-validated, enforce RawMessage↔Event provenance/identity links, and require an existing promoted Event before job creation.

2. **Critical — revision identities collide across logical jobs.** Revision fingerprint is a global primary key and `add_revision()` checks only that hash ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:55), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:174)). Two jobs with identical execution inputs collapsed onto job A’s revision; job B received its fingerprint but no revision row. LATJob validation also accepts a fingerprint unrelated to its execution input, and the vertical slice never validates a LATJob artifact.  
   **Action:** Scope revision and attempt references by `(logical_id, fingerprint)` and add a semantic builder that recomputes and validates complete fingerprints.

3. **Major — level-0 key storage remains collision-prone.** `key_str()` concatenates unrestricted strings with unescaped colons ([identity.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/identity.py:44)); distinct Kafka keys such as `(source="a:b", topic="c")` and `(source="a", topic="b:c")` become identical despite partition being present.  
   **Action:** Store normalized composite columns or a canonical tagged serialization/hash and test delimiter collisions.

4. **Major — the promised episode contract is not frozen or persisted.** Classification remains an arbitrary string, the pure helper delegates receipt ordering to callers, and Store has no receipt-ordered per-object event log ([alertevent.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/alertevent.schema.json:34), [identity.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/identity.py:125), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:40)).  
   **Action:** Add a versioned taxonomy, per-channel gap policy, and deterministic persisted sequence tests.

5. **Major — supersession fails after EXHAUSTED.** Changed input supersedes only `ACTIVE` revisions ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:183)); my probe left an old EXHAUSTED revision unsuperseded beside the new ACTIVE revision. Report schema also accepts `SUPERSEDED` without a successor pointer.  
   **Action:** Supersede every prior unsuperseded revision and validate that pointers resolve within the same logical job.

6. **Major — frozen schemas accept contract-forbidden artifacts.** A SUCCESS result with `target_norm_at_lower_bound=true` and `upper_limit=null` validates, contrary to the N3 UL path ([result.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/result.schema.json:116)). Event reports may omit data horizon and manifest versions, or disagree with their job event; date-time formats are not actually checked. The event-versus-message-notice structural split itself does pass.  
   **Action:** Add conditional and semantic validation for N3, report identity/content, fingerprint linkage, lifecycle/outcome combinations, and timestamp formats.

7. **Major — the durable-queue exit is not tested or implemented in substance.** The “kill” test performs a clean `close()` ([test_store_scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_store_scheduler.py:133)); Store has no claim/RUNNING/lease/requeue path and jumps QUEUED→DONE ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:224)). The capacity check and insertion are non-atomic; a two-process cap-1 probe enqueued two attempts.  
   **Action:** Implement transactional capacity enforcement and claim/lease recovery, then SIGKILL a worker and verify reclaim from the same database.

8. **Major — fake-clock scheduling and exposure gating fail the exit.** The vertical slice never constructs `FakeClock`; it manufactures final horizons directly ([test_vertical_slice.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_vertical_slice.py:78)). Only SN_W2 is clock-tested, and final horizons with `exposure_s=None` or `NaN` incorrectly return `RUN_FINAL` ([scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/scheduler.py:39)).  
   **Action:** Inject the clock/horizon source into the slice and fail closed until exposure is finite and strictly positive.

9. **Major — mirror integrity, immutability, and idempotence fail.** Sync overwrites the sole pathname and separately replaces its manifest, so old snapshot hashes retain no bytes and crash consistency is absent ([mirror.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/mirror.py:57)). After corrupting a file, re-syncing identical upstream bytes returned `changed=False` and left the corruption in place.  
   **Action:** Use verified content-addressed immutable snapshots and atomically switch a current-snapshot pointer after durable writes.

10. **Major — the reproducible environment and vendored dependency are absent.** `threeML.lock.yml` is an environment export, not conda-lock; it pins Fermitools 2.2.0, omits fermipy, contains machine-specific packages/prefix, and the Docker fallback performs an unpinned solve ([threeML.lock.yml](/Users/salim/Desktop/Projects/RubinLAT/env/threeML.lock.yml:61), [Dockerfile](/Users/salim/Desktop/Projects/RubinLAT/env/Dockerfile:9)). Required `code/vendor/` content does not exist despite §8 ([PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:193)).  
   **Action:** Produce platform-specific conda-lock files and vendor/hash the complete GRB execution chain.

11. **Major — manifests are neither provenance-faithful nor behavior-bound.** SN r1 uses a 20° catalog radius, always-free index, and profile ULs, while its cited source uses sources to 15°, slot-dependent fixed/free index, and Bayesian ULs; the paper records Fermitools 2.4.0 and fermipy 1.4 ([PROFILE_SN-r1.yaml](/Users/salim/Desktop/Projects/RubinLAT/code/manifests/PROFILE_SN-r1.yaml:29), [arXiv:2605.29909](https://arxiv.org/html/2605.29909)). Both YAMLs omit the required bad-residual failure rule, and no code or test loads them.  
   **Action:** Add a manifest schema/loader with content-derived version binding and explicitly encode or document every source deviation.

12. **Major — the real recorded-fixture criterion is unmet.** Local hashes and the documented five-field nulled derivative are accurate, but provenance admits the values are synthetic upstream generator output and the null packet is hand-derived ([PROVENANCE.md](/Users/salim/Desktop/Projects/RubinLAT/code/tests/fixtures/PROVENANCE.md:74), [PROVENANCE.md](/Users/salim/Desktop/Projects/RubinLAT/code/tests/fixtures/PROVENANCE.md:95)). No pinned upstream Avro schema is included or used to validate the input packet.  
   **Action:** Add a captured Rubin alert with naturally null fields, pin its schema and hashes, and validate it before the slice.

13. **Major — KNOWN_LIMITS and the audit bundle are incomplete.** SPEC claims a verbatim v8 copy but says “four-identity” where v8 says five ([SPEC.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run1/SPEC.md:7), [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:210)). MANIFEST omits SPEC, KNOWN_LIMITS, RERUN, prompt, protocol, provenance sources, environment metadata, and raw test output, contrary to the audit protocol; KNOWN_LIMITS omits the blockers above.  
   **Action:** Create a new immutable run bundle with exact §9 text, all control/provenance inputs hashed, retained raw outputs, and a complete limitation inventory.

VERDICT: FAIL (blocking findings: 13)
tokens used
215,514
Manifest SHA256 matched, all 31 listed artifact hashes remained unchanged, and the exact suite returned `66 passed in 0.47s`. The green suite does not establish several exit criteria in substance.

1. **Critical — RawMessage→Event→Job integrity is broken.** Eligible ingest persists `PROMOTED` before a promotion link exists; `promote()` accepts invalid or mismatched event identity/provenance; and jobs require no existing Event ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:95), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:124), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:163)). I created a queued attempt with zero Event rows after an INCOMPLETE ingest. The cross-partition test stores `{}` as each event, so it does not verify provenance referential integrity ([test_observability.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_observability.py:40)).  
   **Action:** Make promotion atomic and schema-validated, enforce RawMessage↔Event provenance/identity links, and require an existing promoted Event before job creation.

2. **Critical — revision identities collide across logical jobs.** Revision fingerprint is a global primary key and `add_revision()` checks only that hash ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:55), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:174)). Two jobs with identical execution inputs collapsed onto job A’s revision; job B received its fingerprint but no revision row. LATJob validation also accepts a fingerprint unrelated to its execution input, and the vertical slice never validates a LATJob artifact.  
   **Action:** Scope revision and attempt references by `(logical_id, fingerprint)` and add a semantic builder that recomputes and validates complete fingerprints.

3. **Major — level-0 key storage remains collision-prone.** `key_str()` concatenates unrestricted strings with unescaped colons ([identity.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/identity.py:44)); distinct Kafka keys such as `(source="a:b", topic="c")` and `(source="a", topic="b:c")` become identical despite partition being present.  
   **Action:** Store normalized composite columns or a canonical tagged serialization/hash and test delimiter collisions.

4. **Major — the promised episode contract is not frozen or persisted.** Classification remains an arbitrary string, the pure helper delegates receipt ordering to callers, and Store has no receipt-ordered per-object event log ([alertevent.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/alertevent.schema.json:34), [identity.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/identity.py:125), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:40)).  
   **Action:** Add a versioned taxonomy, per-channel gap policy, and deterministic persisted sequence tests.

5. **Major — supersession fails after EXHAUSTED.** Changed input supersedes only `ACTIVE` revisions ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:183)); my probe left an old EXHAUSTED revision unsuperseded beside the new ACTIVE revision. Report schema also accepts `SUPERSEDED` without a successor pointer.  
   **Action:** Supersede every prior unsuperseded revision and validate that pointers resolve within the same logical job.

6. **Major — frozen schemas accept contract-forbidden artifacts.** A SUCCESS result with `target_norm_at_lower_bound=true` and `upper_limit=null` validates, contrary to the N3 UL path ([result.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/result.schema.json:116)). Event reports may omit data horizon and manifest versions, or disagree with their job event; date-time formats are not actually checked. The event-versus-message-notice structural split itself does pass.  
   **Action:** Add conditional and semantic validation for N3, report identity/content, fingerprint linkage, lifecycle/outcome combinations, and timestamp formats.

7. **Major — the durable-queue exit is not tested or implemented in substance.** The “kill” test performs a clean `close()` ([test_store_scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_store_scheduler.py:133)); Store has no claim/RUNNING/lease/requeue path and jumps QUEUED→DONE ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:224)). The capacity check and insertion are non-atomic; a two-process cap-1 probe enqueued two attempts.  
   **Action:** Implement transactional capacity enforcement and claim/lease recovery, then SIGKILL a worker and verify reclaim from the same database.

8. **Major — fake-clock scheduling and exposure gating fail the exit.** The vertical slice never constructs `FakeClock`; it manufactures final horizons directly ([test_vertical_slice.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_vertical_slice.py:78)). Only SN_W2 is clock-tested, and final horizons with `exposure_s=None` or `NaN` incorrectly return `RUN_FINAL` ([scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/scheduler.py:39)).  
   **Action:** Inject the clock/horizon source into the slice and fail closed until exposure is finite and strictly positive.

9. **Major — mirror integrity, immutability, and idempotence fail.** Sync overwrites the sole pathname and separately replaces its manifest, so old snapshot hashes retain no bytes and crash consistency is absent ([mirror.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/mirror.py:57)). After corrupting a file, re-syncing identical upstream bytes returned `changed=False` and left the corruption in place.  
   **Action:** Use verified content-addressed immutable snapshots and atomically switch a current-snapshot pointer after durable writes.

10. **Major — the reproducible environment and vendored dependency are absent.** `threeML.lock.yml` is an environment export, not conda-lock; it pins Fermitools 2.2.0, omits fermipy, contains machine-specific packages/prefix, and the Docker fallback performs an unpinned solve ([threeML.lock.yml](/Users/salim/Desktop/Projects/RubinLAT/env/threeML.lock.yml:61), [Dockerfile](/Users/salim/Desktop/Projects/RubinLAT/env/Dockerfile:9)). Required `code/vendor/` content does not exist despite §8 ([PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:193)).  
   **Action:** Produce platform-specific conda-lock files and vendor/hash the complete GRB execution chain.

11. **Major — manifests are neither provenance-faithful nor behavior-bound.** SN r1 uses a 20° catalog radius, always-free index, and profile ULs, while its cited source uses sources to 15°, slot-dependent fixed/free index, and Bayesian ULs; the paper records Fermitools 2.4.0 and fermipy 1.4 ([PROFILE_SN-r1.yaml](/Users/salim/Desktop/Projects/RubinLAT/code/manifests/PROFILE_SN-r1.yaml:29), [arXiv:2605.29909](https://arxiv.org/html/2605.29909)). Both YAMLs omit the required bad-residual failure rule, and no code or test loads them.  
   **Action:** Add a manifest schema/loader with content-derived version binding and explicitly encode or document every source deviation.

12. **Major — the real recorded-fixture criterion is unmet.** Local hashes and the documented five-field nulled derivative are accurate, but provenance admits the values are synthetic upstream generator output and the null packet is hand-derived ([PROVENANCE.md](/Users/salim/Desktop/Projects/RubinLAT/code/tests/fixtures/PROVENANCE.md:74), [PROVENANCE.md](/Users/salim/Desktop/Projects/RubinLAT/code/tests/fixtures/PROVENANCE.md:95)). No pinned upstream Avro schema is included or used to validate the input packet.  
   **Action:** Add a captured Rubin alert with naturally null fields, pin its schema and hashes, and validate it before the slice.

13. **Major — KNOWN_LIMITS and the audit bundle are incomplete.** SPEC claims a verbatim v8 copy but says “four-identity” where v8 says five ([SPEC.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run1/SPEC.md:7), [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:210)). MANIFEST omits SPEC, KNOWN_LIMITS, RERUN, prompt, protocol, provenance sources, environment metadata, and raw test output, contrary to the audit protocol; KNOWN_LIMITS omits the blockers above.  
   **Action:** Create a new immutable run bundle with exact §9 text, all control/provenance inputs hashed, retained raw outputs, and a complete limitation inventory.

VERDICT: FAIL (blocking findings: 13)

exec
/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M1a_contracts/run2/SPEC.md audits/M1a_contracts/run2/KNOWN_LIMITS.md audits/M1a_contracts/run2/MANIFEST.md code/rubinlat/*.py code/tests/*.py code/schemas/*.json code/manifests/*.yaml code/tests/fixtures/PROVENANCE.md code/vendor/PROVENANCE.md code/vendor/VENDOR_SHA256.txt env/*' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     301 PROJECT_BRIEF.md
      54 AUDIT_PROTOCOL.md
      22 audits/M1a_contracts/run2/SPEC.md
      38 audits/M1a_contracts/run2/KNOWN_LIMITS.md
      63 audits/M1a_contracts/run2/MANIFEST.md
       7 code/rubinlat/__init__.py
      75 code/rubinlat/avro_check.py
     167 code/rubinlat/identity.py
      71 code/rubinlat/ingest.py
      46 code/rubinlat/manifests.py
     115 code/rubinlat/mirror.py
      28 code/rubinlat/observability.py
      96 code/rubinlat/scheduler.py
      44 code/rubinlat/schemas.py
     385 code/rubinlat/store.py
      57 code/rubinlat/timescale.py
      53 code/tests/test_avro_check.py
      48 code/tests/test_episode_log.py
     113 code/tests/test_identity.py
      55 code/tests/test_manifests.py
      80 code/tests/test_mirror.py
      67 code/tests/test_observability.py
     195 code/tests/test_schemas.py
     295 code/tests/test_store_scheduler.py
      42 code/tests/test_timescale.py
     192 code/tests/test_vertical_slice.py
      64 code/schemas/alertevent.schema.json
      91 code/schemas/common.defs.json
      96 code/schemas/latjob.schema.json
      44 code/schemas/manifest.schema.json
      79 code/schemas/rawmessage.schema.json
     130 code/schemas/report.schema.json
     169 code/schemas/result.schema.json
      49 code/manifests/PROFILE_GRB-r1.yaml
      67 code/manifests/PROFILE_SN-r1.yaml
     159 code/tests/fixtures/PROVENANCE.md
      13 code/vendor/PROVENANCE.md
       9 code/vendor/VENDOR_SHA256.txt
       1 env/DEV_ENV.txt
      21 env/Dockerfile
     270 env/threeML.conda-explicit.lock
     306 env/threeML.lock.yml
    4277 total

exec
/bin/zsh -lc "nl -ba audits/M1a_contracts/run2/SPEC.md; nl -ba PROJECT_BRIEF.md | sed -n '70,240p'; nl -ba code/rubinlat/identity.py; nl -ba code/rubinlat/store.py; nl -ba code/rubinlat/mirror.py; nl -ba code/rubinlat/scheduler.py; nl -ba code/rubinlat/schemas.py; nl -ba code/rubinlat/manifests.py; nl -ba code/rubinlat/avro_check.py; nl -ba code/rubinlat/ingest.py" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# M1a spec — VERBATIM from PROJECT_BRIEF v8 §9:
     2	
     3	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
     4	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
     5	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
     6	  cap + backpressure policy, and baseline observability (structured logs +
     7	  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
     8	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
     9	  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
    10	  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
    11	  schema-valid report JSON — plus a queue kill/restart test with no job loss, and
    12	  an identity-collision suite (same-revision retry; input-change revision +
    13	  supersession; same-offset-different-partition messages incl. promotion-link
    14	  referential integrity across them; promotion, INCOMPLETE-quarantine, and
    15	  dead-letter paths) [F14,N5,N11].
    16	
    17	Run-2 audit question: run 1 returned FAIL (13 blocking). Does the
    18	reworked implementation satisfy every M1a exit criterion IN SUBSTANCE,
    19	and are all 13 run-1 findings resolved? Implementation-stage PASS standard:
    20	M1b-scoped functionality (real fermitools likelihood, exposure computation,
    21	daemon loop, live Kafka) may be stubbed IF honest and tracked in KNOWN_LIMITS;
    22	FAIL for contract violations, untested exits, or tests asserting less than spec.
    70	scheduler/  AlertEvent → per-window LATJobs.
    71	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
    72	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
    73	              W > 0 (else reportable state NO_EXPOSURE).
    74	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
    75	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
    76	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
    77	              spec). Runs before that are PROVISIONAL.
    78	            IDENTITY MODEL [N2,N11] — five identities, never conflated:
    79	              0. RAW MESSAGE — tagged key by transport: Kafka = (source, topic,
    80	                 PARTITION, offset) — offsets are unique only within a
    81	                 partition; non-Kafka (REST poll, manual submission) =
    82	                 (source, provider messageId, else payload content hash).
    83	                 The ingest unit, always identifiable even when the payload is
    84	                 deficient.  Message state: PROMOTED | INCOMPLETE (quarantined,
    85	                 §5) | DEAD_LETTERED.  INCOMPLETE lives HERE — a message
    86	                 missing eligibility fields has no event identity to carry a
    87	                 state.  Promotion is recorded as an explicit RawMessage→Event
    88	                 link.
    89	              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
    90	                 a raw message that carries all eligibility fields (§5).  Only
    91	                 events produce jobs.
    92	              2. LOGICAL JOB = (event, channel, profile release, WINDOW SLOT):
    93	                 the slot is a named ordinal (GRB_W1..W4; SN_W1..W4, SN_FULL),
    94	                 **stable across T_exp revisions** — re-estimated epochs change a
    95	                 slot's resolved boundaries, they never spawn a new job.
    96	              3. INPUT REVISION: fingerprint = SHA256 of the canonical complete
    97	                 execution-input record {seed RA/Dec, reference-epoch value used
    98	                 (T_alert or current T_exp), resolved window boundaries,
    99	                 data-snapshot hash, analysis-manifest version,
   100	                 catalog/calibration versions}.  ANY change to that record ⇒ a
   101	                 new revision of the same logical job; later revisions supersede
   102	                 earlier ones (supersession recorded, all revisions kept).
   103	              4. ATTEMPT: unique execution id (UUID).  Retries of the same
   104	                 revision are new attempts — they cannot collide.
   105	            ORTHOGONAL FIELDS [N8,N11]:
   106	              lifecycle (per attempt): QUEUED → RUNNING → DONE
   107	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | FAILED
   108	              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
   109	                attempts — exhaustion lives at the revision level, distinct from
   110	                any single attempt's FAILED outcome) | SUPERSEDED
   111	              finality (per revision): PROVISIONAL | FINAL (watermark above)
   112	              A report presents the newest unsuperseded revision's (finality,
   113	              latest-attempt outcome, status), with a superseded-revision
   114	              pointer; INCOMPLETE events get an ingest-level notice instead.
   115	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
   116	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
   117	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
   118	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
   119	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   120	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
   121	                (finding map → gtfindsrc behind the stability gate)
   122	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   123	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   124	                later release — r1's simplification is why the M1b TS gate is
   125	                widened  [N10]
   126	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   127	            "detection" must beat the known-source hypothesis  [F3]
   128	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   129	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   130	            normalization resting at its non-negative lower boundary is the EXPECTED
   131	            null outcome and routes to the UL path, not FAILED.
   132	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   133	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   134	            carries: data horizon, input checksums, manifest version, the revision's
   135	            (finality, latest-attempt outcome, status) per §4 [N8,N11],
   136	            supersession pointer, trials context; INCOMPLETE raw messages render
   137	            as message-level ingest notices  [F11,F12]
   138	audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
   139	            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
   140	```
   141	
   142	## 5. Identity, time, and schemas [F9]
   143	
   144	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   145	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   146	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
   147	  timestamp, the FULL tagged RawMessage identity of §4 level 0 (for Kafka:
   148	  source, topic, partition, offset) as its promotion provenance,
   149	  and the filter/policy version that admitted it [F9].
   150	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
   151	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
   152	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
   153	  M1a schema doc), or (b) the admitting classification changes category with
   154	  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
   155	  Episode decisions use a single ordering authority: the locally persisted,
   156	  receipt-ordered event log per object (cross-broker ties broken by receipt order;
   157	  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
   158	  per §4 [N2,N11].
   159	- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
   160	  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
   161	  ra/dec, and an observation epoch.  Missing any → message-level state
   162	  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
   163	  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
   164	  silently dropped, never promoted, never scheduled, never a job attempt.
   165	- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
   166	  are versioned JSON-schema files in `code/schemas/`, frozen per release; all
   167	  NON-eligibility packet fields are optional [F7].
   168	
   169	## 6. Detection gates — two, not one [F4]
   170	
   171	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   172	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   173	- **Science gate** (external): post-trials significance given the channel's search
   174	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   175	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   176	  **human review** — required before any GCN-style text is emitted.
   177	
   178	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   179	
   180	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   181	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   182	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   183	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   184	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   185	on the FAR curve, held-out control fields, and injection–recovery per event-class
   186	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   187	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   188	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   189	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   190	
   191	## 8. Reproducibility & environment [F11,F16]
   192	
   193	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   194	  only from immutable snapshots referenced by hash.
   195	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   196	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   197	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   198	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   199	  the source project is not a git repo.
   200	
   201	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   202	
   203	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   204	  ✅ **PASSED 2026-07-17, audit run 8** (trail: 15→11→1→1→1→1→1→PASS;
   205	  `audits/M0_design/run1..8/`).
   206	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   207	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   208	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
   209	  cap + backpressure policy, and baseline observability (structured logs +
   210	  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
   211	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
   212	  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
   213	  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
   214	  schema-valid report JSON — plus a queue kill/restart test with no job loss, and
   215	  an identity-collision suite (same-revision retry; input-change revision +
   216	  supersession; same-offset-different-partition messages incl. promotion-link
   217	  referential integrity across them; promotion, INCOMPLETE-quarantine, and
   218	  dead-letter paths) [F14,N5,N11].
   219	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   220	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   221	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   222	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   223	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   224	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   225	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   226	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   227	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   228	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   229	  bound), and the diagnostic tolerances for the Xing quadruplet.
   230	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   231	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   232	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   233	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   234	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
   235	  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
   236	  finality values, an EXHAUSTED revision, a superseded-revision banner, and a
   237	  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
   238	  regenerates any report byte-identically from its manifest+hashes.
   239	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   240	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
     1	"""Five-identity model primitives (PROJECT_BRIEF v8 §4/§5; M0 audit runs 3-8).
     2	
     3	Levels:
     4	  0. RawMessage key  — tagged by transport; Kafka key REQUIRES partition
     5	                       (offsets are unique only within a partition; run 6).
     6	  1. Event           — (diaObjectId, episodeId); exists only by promotion.
     7	  2. LogicalJob      — (event, channel, profile release, window SLOT);
     8	                       slots are stable across T_exp revisions (run 4).
     9	  3. InputRevision   — SHA256 fingerprint of the canonical complete
    10	                       execution-input record (run 5: incl. seed RA/Dec and
    11	                       the reference-epoch value actually used).
    12	  4. Attempt         — UUID; retries of the same revision never collide.
    13	
    14	All functions here are pure; persistence lives in store.py.
    15	"""
    16	from __future__ import annotations
    17	
    18	import hashlib
    19	import json
    20	import uuid
    21	from dataclasses import dataclass
    22	
    23	# --- level 0: raw-message keys ------------------------------------------------
    24	
    25	def kafka_key(source: str, topic: str, partition: int, offset: int) -> dict:
    26	    if partition is None or partition < 0 or offset is None or offset < 0:
    27	        raise ValueError("kafka key requires non-negative partition AND offset")
    28	    return {"transport": "kafka", "source": source, "topic": topic,
    29	            "partition": int(partition), "offset": int(offset)}
    30	
    31	
    32	def rest_key(source: str, provider_message_id: str) -> dict:
    33	    if not provider_message_id:
    34	        raise ValueError("rest key requires a non-empty provider_message_id")
    35	    return {"transport": "rest", "source": source,
    36	            "provider_message_id": provider_message_id}
    37	
    38	
    39	def content_key(source: str, payload: bytes) -> dict:
    40	    return {"transport": "other", "source": source,
    41	            "content_sha256": hashlib.sha256(payload).hexdigest()}
    42	
    43	
    44	def key_str(key: dict) -> str:
    45	    """Stable, collision-free storage/indexing form of a raw-message key.
    46	
    47	    Canonical JSON, NOT delimiter concatenation: colon-joining unrestricted
    48	    strings lets ("a:b","c") collide with ("a","b:c") — M1a audit finding 3.
    49	    """
    50	    if key.get("transport") not in ("kafka", "rest", "other"):
    51	        raise ValueError(f"unknown transport {key.get('transport')!r}")
    52	    return json.dumps(key, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    53	
    54	
    55	# --- level 2: logical job -----------------------------------------------------
    56	
    57	WINDOW_SLOTS = ("GRB_W1", "GRB_W2", "GRB_W3", "GRB_W4",
    58	                "SN_W1", "SN_W2", "SN_W3", "SN_W4", "SN_FULL")
    59	PROFILE_RELEASES = ("PROFILE_GRB-r1", "PROFILE_SN-r1")
    60	
    61	
    62	def logical_job_str(dia_object_id: str, episode_id: int, channel: str,
    63	                    profile_release: str, window_slot: str) -> str:
    64	    if window_slot not in WINDOW_SLOTS:
    65	        raise ValueError(f"unknown window slot {window_slot!r}")
    66	    if profile_release not in PROFILE_RELEASES:
    67	        raise ValueError(f"unknown profile release {profile_release!r}")
    68	    return f"{dia_object_id}/{episode_id}/{channel}/{profile_release}/{window_slot}"
    69	
    70	
    71	# --- level 3: input-revision fingerprint --------------------------------------
    72	
    73	EXECUTION_INPUT_FIELDS = (
    74	    "seed_ra_deg", "seed_dec_deg",
    75	    "t_ref_value_mjd_tai", "t_ref_revision",
    76	    "window_start_met", "window_stop_met",
    77	    "data_snapshot_sha256", "analysis_manifest_version", "catalog_versions",
    78	)
    79	
    80	
    81	def canonical_json(obj) -> bytes:
    82	    """Deterministic serialization: sorted keys, no whitespace variance.
    83	
    84	    Float determinism: python json uses repr() (shortest round-trip), which is
    85	    deterministic for bit-identical float values; all values in an
    86	    execution-input record originate from one pipeline process.
    87	    """
    88	    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
    89	                      ensure_ascii=True).encode()
    90	
    91	
    92	def revision_fingerprint(execution_input: dict) -> str:
    93	    """SHA256 over the canonical complete execution-input record.
    94	
    95	    ANY change to the record (including seed position or the reference-epoch
    96	    value used — audit run 5) yields a new fingerprint, i.e. a new revision of
    97	    the same logical job.
    98	    """
    99	    missing = [f for f in EXECUTION_INPUT_FIELDS if f not in execution_input]
   100	    extra = [f for f in execution_input if f not in EXECUTION_INPUT_FIELDS]
   101	    if missing:
   102	        raise ValueError(f"execution_input missing fields: {missing}")
   103	    if extra:
   104	        raise ValueError(f"execution_input has unknown fields: {extra}")
   105	    if not isinstance(execution_input["catalog_versions"], dict):
   106	        raise ValueError("catalog_versions must be a dict")
   107	    return hashlib.sha256(canonical_json(execution_input)).hexdigest()
   108	
   109	
   110	# --- level 4: attempts --------------------------------------------------------
   111	
   112	def new_attempt_id() -> str:
   113	    return str(uuid.uuid4())
   114	
   115	
   116	# --- episode rule (§5) --------------------------------------------------------
   117	
   118	# Frozen classification taxonomy (audit finding 4). Admitting categories are
   119	# drawn from this versioned set, not arbitrary strings; unknown -> "unknown".
   120	CLASSIFICATION_TAXONOMY_VERSION = "1"
   121	CLASSIFICATION_CATEGORIES = (
   122	    "SN", "SLSN", "TDE", "AGN", "CV", "VARSTAR", "ORPHAN", "FAST_TRANSIENT",
   123	    "KNOWN_GRB", "UNKNOWN",
   124	)
   125	
   126	# Per-channel re-brightening gap policy in days (audit finding 4).
   127	EPISODE_GAP_DAYS = {"SN": 60.0, "GRB_LIKE": 7.0}
   128	EPISODE_HYSTERESIS_N = 2
   129	
   130	
   131	def normalize_category(raw: str | None) -> str:
   132	    c = (raw or "UNKNOWN").upper()
   133	    return c if c in CLASSIFICATION_CATEGORIES else "UNKNOWN"
   134	
   135	
   136	@dataclass
   137	class EpisodeDecision:
   138	    new_episode: bool
   139	    reason: str
   140	    taxonomy_version: str = CLASSIFICATION_TAXONOMY_VERSION
   141	
   142	
   143	def episode_decision(gap_days_below_threshold: float,
   144	                     prev_category: str | None,
   145	                     new_category: str | None,
   146	                     consecutive_changed_alerts: int,
   147	                     channel: str) -> EpisodeDecision:
   148	    """Deterministic episode rule (PROJECT_BRIEF v8 §5) on the persisted,
   149	    receipt-ordered per-object log (the caller passes values derived from
   150	    Store.object_log — the single ordering authority).
   151	
   152	    episodeId increments when:
   153	      (a) the object re-brightens after > EPISODE_GAP_DAYS[channel] below the
   154	          channel's detectability threshold, OR
   155	      (b) the normalized admitting category changes AND the new category has
   156	          persisted for >= EPISODE_HYSTERESIS_N consecutive admitted alerts.
   157	    """
   158	    gap = EPISODE_GAP_DAYS.get(channel)
   159	    if gap is None:
   160	        raise ValueError(f"no episode gap policy for channel {channel!r}")
   161	    if gap_days_below_threshold > gap:
   162	        return EpisodeDecision(True, f"re-brightening after {gap_days_below_threshold:.1f} d gap")
   163	    prev = normalize_category(prev_category)
   164	    new = normalize_category(new_category)
   165	    if prev != new and consecutive_changed_alerts >= EPISODE_HYSTERESIS_N:
   166	        return EpisodeDecision(True, f"category {prev}->{new} persisted x{consecutive_changed_alerts}")
   167	    return EpisodeDecision(False, "same episode")
     1	"""Durable SQLite-backed store: raw messages, events, jobs/revisions/attempts.
     2	
     3	Rewritten after M1a audit run 1 (13 blocking findings). Key properties now:
     4	- Eligible ingest lands in state RECEIVED; PROMOTED exists ONLY with a valid,
     5	  atomically-written promotion link whose event identity and provenance are
     6	  verified against the message (finding 1).
     7	- Events are required before jobs; jobs before revisions (finding 1).
     8	- Revisions are scoped PER LOGICAL JOB: PRIMARY KEY (logical_id, fingerprint);
     9	  identical execution inputs on different jobs never collide (finding 2).
    10	- Supersession covers ACTIVE and EXHAUSTED prior revisions (finding 5).
    11	- Attempts follow claim/lease semantics: QUEUED -> RUNNING(lease) -> DONE, with
    12	  stale-lease requeue and SIGKILL-safe recovery; capacity enforcement is
    13	  transactional (finding 7).
    14	"""
    15	from __future__ import annotations
    16	
    17	import json
    18	import sqlite3
    19	from dataclasses import dataclass
    20	
    21	from . import identity
    22	
    23	
    24	class Backpressure(Exception):
    25	    """Raised when the queued+running attempt depth cap is reached."""
    26	
    27	
    28	class IntegrityError(Exception):
    29	    """Referential-integrity violation (promotion/job/revision chain)."""
    30	
    31	
    32	_SCHEMA = """
    33	CREATE TABLE IF NOT EXISTS raw_messages (
    34	  seq INTEGER PRIMARY KEY AUTOINCREMENT,      -- receipt order (single authority)
    35	  key_str TEXT UNIQUE NOT NULL,
    36	  key_json TEXT NOT NULL,
    37	  payload_sha256 TEXT NOT NULL,
    38	  received_utc TEXT NOT NULL,
    39	  filter_name TEXT NOT NULL,
    40	  policy_version TEXT NOT NULL,
    41	  state TEXT NOT NULL CHECK (state IN ('RECEIVED','PROMOTED','INCOMPLETE','DEAD_LETTERED')),
    42	  missing_fields TEXT,
    43	  enrich_attempts INTEGER NOT NULL DEFAULT 0,
    44	  enrich_deadline_utc TEXT,
    45	  promoted_dia TEXT,
    46	  promoted_episode INTEGER,
    47	  promoted_utc TEXT
    48	);
    49	CREATE TABLE IF NOT EXISTS events (
    50	  dia_object_id TEXT NOT NULL,
    51	  episode_id INTEGER NOT NULL,
    52	  channel TEXT NOT NULL,
    53	  event_json TEXT NOT NULL,
    54	  source_key_str TEXT NOT NULL REFERENCES raw_messages(key_str),
    55	  PRIMARY KEY (dia_object_id, episode_id)
    56	);
    57	CREATE TABLE IF NOT EXISTS jobs (
    58	  logical_id TEXT PRIMARY KEY,
    59	  dia_object_id TEXT NOT NULL,
    60	  episode_id INTEGER NOT NULL,
    61	  channel TEXT NOT NULL,
    62	  profile_release TEXT NOT NULL,
    63	  window_slot TEXT NOT NULL,
    64	  FOREIGN KEY (dia_object_id, episode_id) REFERENCES events(dia_object_id, episode_id)
    65	);
    66	CREATE TABLE IF NOT EXISTS revisions (
    67	  logical_id TEXT NOT NULL REFERENCES jobs(logical_id),
    68	  fingerprint TEXT NOT NULL,
    69	  execution_input TEXT NOT NULL,
    70	  status TEXT NOT NULL CHECK (status IN ('ACTIVE','EXHAUSTED','SUPERSEDED')),
    71	  finality TEXT NOT NULL CHECK (finality IN ('PROVISIONAL','FINAL')),
    72	  superseded_by TEXT,
    73	  PRIMARY KEY (logical_id, fingerprint)
    74	);
    75	CREATE TABLE IF NOT EXISTS attempts (
    76	  attempt_id TEXT PRIMARY KEY,
    77	  logical_id TEXT NOT NULL,
    78	  fingerprint TEXT NOT NULL,
    79	  lifecycle TEXT NOT NULL CHECK (lifecycle IN ('QUEUED','RUNNING','DONE')),
    80	  outcome TEXT CHECK (outcome IN ('SUCCESS','NO_EXPOSURE','FAILED')),
    81	  worker TEXT,
    82	  lease_expires_utc TEXT,
    83	  started_utc TEXT, ended_utc TEXT, error TEXT,
    84	  FOREIGN KEY (logical_id, fingerprint) REFERENCES revisions(logical_id, fingerprint)
    85	);
    86	"""
    87	
    88	
    89	@dataclass
    90	class IngestResult:
    91	    key_str: str
    92	    state: str
    93	    duplicate: bool
    94	
    95	
    96	class Store:
    97	    def __init__(self, path: str, queue_depth_cap: int = 1000, retry_limit: int = 3):
    98	        self.db = sqlite3.connect(path)
    99	        self.db.execute("PRAGMA journal_mode=WAL")
   100	        self.db.execute("PRAGMA foreign_keys=ON")
   101	        self.db.execute("PRAGMA busy_timeout=5000")  # serialize concurrent writers
   102	        self.db.executescript(_SCHEMA)
   103	        self.db.commit()
   104	        self.queue_depth_cap = queue_depth_cap
   105	        self.retry_limit = retry_limit
   106	
   107	    def close(self):
   108	        self.db.close()
   109	
   110	    # --- level 0: raw messages ------------------------------------------------
   111	
   112	    def ingest_raw(self, key: dict, payload_sha256: str, received_utc: str,
   113	                   filter_name: str, policy_version: str,
   114	                   missing_fields: list[str] | None,
   115	                   enrich_deadline_utc: str | None = None) -> IngestResult:
   116	        ks = identity.key_str(key)
   117	        row = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
   118	                              (ks,)).fetchone()
   119	        if row is not None:
   120	            return IngestResult(ks, row[0], duplicate=True)
   121	        state = "INCOMPLETE" if missing_fields else "RECEIVED"
   122	        self.db.execute(
   123	            "INSERT INTO raw_messages (key_str,key_json,payload_sha256,received_utc,"
   124	            "filter_name,policy_version,state,missing_fields,enrich_deadline_utc) "
   125	            "VALUES (?,?,?,?,?,?,?,?,?)",
   126	            (ks, json.dumps(key, sort_keys=True), payload_sha256, received_utc,
   127	             filter_name, policy_version, state,
   128	             json.dumps(missing_fields) if missing_fields else None,
   129	             enrich_deadline_utc))
   130	        self.db.commit()
   131	        return IngestResult(ks, state, False)
   132	
   133	    def promote(self, key_str: str, event_doc: dict, promoted_utc: str) -> None:
   134	        """Atomic, verified promotion (audit finding 1).
   135	
   136	        The event document must schema-validate, its provenance raw_message_key
   137	        must BE this message's key, and the message must be in state RECEIVED.
   138	        Event insert + message update happen in one transaction.
   139	        """
   140	        from . import schemas as schemas_mod  # local import; no cycle at module load
   141	        schemas_mod.validate("alertevent.schema", event_doc)
   142	
   143	        row = self.db.execute(
   144	            "SELECT state, key_json FROM raw_messages WHERE key_str=?",
   145	            (key_str,)).fetchone()
   146	        if row is None:
   147	            raise KeyError(key_str)
   148	        state, key_json = row
   149	        if state != "RECEIVED":
   150	            raise IntegrityError(f"cannot promote a {state} message")
   151	        if identity.key_str(event_doc["provenance"]["raw_message_key"]) != key_str:
   152	            raise IntegrityError("event provenance does not reference this message")
   153	
   154	        ident = event_doc["identity"]
   155	        try:
   156	            self.db.execute("BEGIN IMMEDIATE")
   157	            # First alert of an episode creates the Event; later same-episode
   158	            # alerts attach to it (INSERT OR IGNORE) — the Event's source_key is
   159	            # its creating (first) message. Both cases mark the message PROMOTED
   160	            # and record its link.
   161	            self.db.execute(
   162	                "INSERT OR IGNORE INTO events (dia_object_id,episode_id,channel,"
   163	                "event_json,source_key_str) VALUES (?,?,?,?,?)",
   164	                (ident["diaObjectId"], ident["episodeId"], event_doc["channel"],
   165	                 json.dumps(event_doc, sort_keys=True), key_str))
   166	            self.db.execute(
   167	                "UPDATE raw_messages SET state='PROMOTED', promoted_dia=?, "
   168	                "promoted_episode=?, promoted_utc=? WHERE key_str=?",
   169	                (ident["diaObjectId"], ident["episodeId"], promoted_utc, key_str))
   170	            self.db.commit()
   171	        except Exception:
   172	            self.db.rollback()
   173	            raise
   174	
   175	    def dead_letter(self, key_str: str, reason: str) -> None:
   176	        st = self.message_state(key_str)
   177	        if st == "PROMOTED":
   178	            raise IntegrityError("cannot dead-letter a PROMOTED message")
   179	        self.db.execute(
   180	            "UPDATE raw_messages SET state='DEAD_LETTERED', missing_fields=? "
   181	            "WHERE key_str=?", (json.dumps({"reason": reason}), key_str))
   182	        self.db.commit()
   183	
   184	    def bump_enrichment(self, key_str: str) -> int:
   185	        self.db.execute(
   186	            "UPDATE raw_messages SET enrich_attempts = enrich_attempts + 1 "
   187	            "WHERE key_str=?", (key_str,))
   188	        self.db.commit()
   189	        return self.db.execute(
   190	            "SELECT enrich_attempts FROM raw_messages WHERE key_str=?",
   191	            (key_str,)).fetchone()[0]
   192	
   193	    def message_state(self, key_str: str) -> str:
   194	        row = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
   195	                              (key_str,)).fetchone()
   196	        if row is None:
   197	            raise KeyError(key_str)
   198	        return row[0]
   199	
   200	    def object_log(self, dia_object_id: str) -> list[tuple]:
   201	        """Receipt-ordered (seq) message log for one object — the single
   202	        ordering authority for episode decisions (brief §5)."""
   203	        return self.db.execute(
   204	            "SELECT seq, key_str, received_utc, state FROM raw_messages "
   205	            "WHERE promoted_dia=? ORDER BY seq", (dia_object_id,)).fetchall()
   206	
   207	    # --- levels 1-3: events, jobs, revisions ----------------------------------
   208	
   209	    def has_event(self, dia_object_id: str, episode_id: int) -> bool:
   210	        return self.db.execute(
   211	            "SELECT 1 FROM events WHERE dia_object_id=? AND episode_id=?",
   212	            (dia_object_id, episode_id)).fetchone() is not None
   213	
   214	    def ensure_job(self, dia_object_id: str, episode_id: int, channel: str,
   215	                   profile_release: str, window_slot: str) -> str:
   216	        if not self.has_event(dia_object_id, episode_id):
   217	            raise IntegrityError(
   218	                f"no promoted event ({dia_object_id},{episode_id}); "
   219	                "jobs require an existing Event (audit finding 1)")
   220	        lid = identity.logical_job_str(dia_object_id, episode_id, channel,
   221	                                       profile_release, window_slot)
   222	        self.db.execute(
   223	            "INSERT OR IGNORE INTO jobs (logical_id,dia_object_id,episode_id,"
   224	            "channel,profile_release,window_slot) VALUES (?,?,?,?,?,?)",
   225	            (lid, dia_object_id, episode_id, channel, profile_release, window_slot))
   226	        self.db.commit()
   227	        return lid
   228	
   229	    def add_revision(self, logical_id: str, execution_input: dict) -> tuple[str, bool]:
   230	        """(fingerprint, created). Scoped PER JOB (audit finding 2): identical
   231	        inputs on another job create that job's own revision row. A new input
   232	        supersedes ALL prior unsuperseded revisions of this job — ACTIVE and
   233	        EXHAUSTED alike (audit finding 5)."""
   234	        job = self.db.execute("SELECT 1 FROM jobs WHERE logical_id=?",
   235	                              (logical_id,)).fetchone()
   236	        if job is None:
   237	            raise IntegrityError(f"unknown logical job {logical_id!r}")
   238	        fp = identity.revision_fingerprint(execution_input)
   239	        exists = self.db.execute(
   240	            "SELECT 1 FROM revisions WHERE logical_id=? AND fingerprint=?",
   241	            (logical_id, fp)).fetchone()
   242	        if exists:
   243	            return fp, False
   244	        try:
   245	            self.db.execute("BEGIN IMMEDIATE")
   246	            self.db.execute(
   247	                "UPDATE revisions SET status='SUPERSEDED', superseded_by=? "
   248	                "WHERE logical_id=? AND status IN ('ACTIVE','EXHAUSTED')",
   249	                (fp, logical_id))
   250	            self.db.execute(
   251	                "INSERT INTO revisions (logical_id,fingerprint,execution_input,"
   252	                "status,finality) VALUES (?,?,?,'ACTIVE','PROVISIONAL')",
   253	                (logical_id, fp, json.dumps(execution_input, sort_keys=True)))
   254	            self.db.commit()
   255	        except Exception:
   256	            self.db.rollback()
   257	            raise
   258	        return fp, True
   259	
   260	    def set_finality(self, logical_id: str, fingerprint: str, finality: str) -> None:
   261	        self.db.execute(
   262	            "UPDATE revisions SET finality=? WHERE logical_id=? AND fingerprint=?",
   263	            (finality, logical_id, fingerprint))
   264	        self.db.commit()
   265	
   266	    def revision(self, logical_id: str, fingerprint: str) -> dict:
   267	        r = self.db.execute(
   268	            "SELECT execution_input,status,finality,superseded_by FROM revisions "
   269	            "WHERE logical_id=? AND fingerprint=?",
   270	            (logical_id, fingerprint)).fetchone()
   271	        if r is None:
   272	            raise KeyError((logical_id, fingerprint))
   273	        return {"logical_id": logical_id, "execution_input": json.loads(r[0]),
   274	                "status": r[1], "finality": r[2], "superseded_by": r[3]}
   275	
   276	    # --- level 4: attempts (claim/lease queue; audit finding 7) ----------------
   277	
   278	    def queued_depth(self) -> int:
   279	        return self.db.execute(
   280	            "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
   281	        ).fetchone()[0]
   282	
   283	    def new_attempt(self, logical_id: str, fingerprint: str) -> str:
   284	        rev = self.revision(logical_id, fingerprint)
   285	        if rev["status"] != "ACTIVE":
   286	            raise IntegrityError(f"cannot attempt a {rev['status']} revision")
   287	        aid = identity.new_attempt_id()
   288	        try:
   289	            # BEGIN IMMEDIATE serializes writers: capacity check + insert are
   290	            # one transaction, so concurrent enqueues cannot both pass the cap.
   291	            self.db.execute("BEGIN IMMEDIATE")
   292	            depth = self.db.execute(
   293	                "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
   294	            ).fetchone()[0]
   295	            if depth >= self.queue_depth_cap:
   296	                self.db.rollback()
   297	                raise Backpressure(f"queue depth cap {self.queue_depth_cap} reached")
   298	            self.db.execute(
   299	                "INSERT INTO attempts (attempt_id,logical_id,fingerprint,lifecycle)"
   300	                " VALUES (?,?,?,'QUEUED')", (aid, logical_id, fingerprint))
   301	            self.db.commit()
   302	        except Backpressure:
   303	            raise
   304	        except Exception:
   305	            self.db.rollback()
   306	            raise
   307	        return aid
   308	
   309	    def claim_attempt(self, worker: str, now_utc: str,
   310	                      lease_expires_utc: str) -> str | None:
   311	        """Atomically claim one QUEUED attempt (QUEUED -> RUNNING with lease).
   312	        Returns attempt_id or None if nothing is queued."""
   313	        try:
   314	            self.db.execute("BEGIN IMMEDIATE")
   315	            row = self.db.execute(
   316	                "SELECT attempt_id FROM attempts WHERE lifecycle='QUEUED' "
   317	                "ORDER BY rowid LIMIT 1").fetchone()
   318	            if row is None:
   319	                self.db.rollback()
   320	                return None
   321	            self.db.execute(
   322	                "UPDATE attempts SET lifecycle='RUNNING', worker=?, "
   323	                "started_utc=?, lease_expires_utc=? WHERE attempt_id=?",
   324	                (worker, now_utc, lease_expires_utc, row[0]))
   325	            self.db.commit()
   326	            return row[0]
   327	        except Exception:
   328	            self.db.rollback()
   329	            raise
   330	
   331	    def requeue_stale(self, now_utc: str) -> int:
   332	        """RUNNING attempts with an expired lease go back to QUEUED — the
   333	        SIGKILL-recovery path: a killed worker's lease lapses and the attempt
   334	        is reclaimed from the same database."""
   335	        cur = self.db.execute(
   336	            "UPDATE attempts SET lifecycle='QUEUED', worker=NULL, "
   337	            "lease_expires_utc=NULL WHERE lifecycle='RUNNING' "
   338	            "AND lease_expires_utc < ?", (now_utc,))
   339	        self.db.commit()
   340	        return cur.rowcount
   341	
   342	    def finish_attempt(self, attempt_id: str, outcome: str,
   343	                       ended_utc: str | None = None,
   344	                       error: str | None = None) -> None:
   345	        row = self.db.execute(
   346	            "SELECT lifecycle, logical_id, fingerprint FROM attempts "
   347	            "WHERE attempt_id=?", (attempt_id,)).fetchone()
   348	        if row is None:
   349	            raise KeyError(attempt_id)
   350	        if row[0] != "RUNNING":
   351	            raise IntegrityError(
   352	                f"finish requires a RUNNING (claimed) attempt, not {row[0]}")
   353	        self.db.execute(
   354	            "UPDATE attempts SET lifecycle='DONE', outcome=?, ended_utc=?, "
   355	            "error=? WHERE attempt_id=?", (outcome, ended_utc, error, attempt_id))
   356	        self.db.commit()
   357	        if outcome == "FAILED":
   358	            lid, fp = row[1], row[2]
   359	            fails = self.db.execute(
   360	                "SELECT COUNT(*) FROM attempts WHERE logical_id=? AND "
   361	                "fingerprint=? AND outcome='FAILED'", (lid, fp)).fetchone()[0]
   362	            if fails >= self.retry_limit:
   363	                self.db.execute(
   364	                    "UPDATE revisions SET status='EXHAUSTED' "
   365	                    "WHERE logical_id=? AND fingerprint=? AND status='ACTIVE'",
   366	                    (lid, fp))
   367	                self.db.commit()
   368	
   369	    def run_and_finish(self, attempt_id_or_none: str, outcome: str,
   370	                       worker: str = "inline", now_utc: str = "1970-01-01T00:00:00",
   371	                       lease_utc: str = "9999-01-01T00:00:00",
   372	                       error: str | None = None) -> None:
   373	        """Convenience for inline execution: claim-equivalent then finish."""
   374	        self.db.execute(
   375	            "UPDATE attempts SET lifecycle='RUNNING', worker=?, started_utc=?, "
   376	            "lease_expires_utc=? WHERE attempt_id=? AND lifecycle='QUEUED'",
   377	            (worker, now_utc, lease_utc, attempt_id_or_none))
   378	        self.db.commit()
   379	        self.finish_attempt(attempt_id_or_none, outcome, error=error)
   380	
   381	    def attempts_for(self, logical_id: str, fingerprint: str) -> list[tuple]:
   382	        return self.db.execute(
   383	            "SELECT attempt_id,lifecycle,outcome FROM attempts "
   384	            "WHERE logical_id=? AND fingerprint=? ORDER BY rowid",
   385	            (logical_id, fingerprint)).fetchall()
     1	"""Content-addressed LAT data mirror (rewritten after M1a audit finding 9).
     2	
     3	Layout:
     4	  root/objects/<sha256>     immutable content blobs (never overwritten)
     5	  root/MANIFEST.json        name -> sha256 current-pointer map (atomic swap)
     6	
     7	Properties:
     8	- Old snapshot hashes keep their bytes: a regenerated weekly file lands as a
     9	  NEW object; the manifest pointer moves; prior objects remain for any revision
    10	  fingerprint that referenced them.
    11	- sync is idempotent AND self-healing: if the on-disk object is missing or
    12	  corrupt, an identical upstream fetch rewrites it (changed=False, healed=True).
    13	- Analyses resolve data through `path_for(name)`/`open_object(sha)` only.
    14	"""
    15	from __future__ import annotations
    16	
    17	import hashlib
    18	import json
    19	import os
    20	from dataclasses import dataclass
    21	from pathlib import Path
    22	
    23	from astropy.io import fits
    24	
    25	MANIFEST_NAME = "MANIFEST.json"
    26	
    27	
    28	@dataclass
    29	class SyncResult:
    30	    name: str
    31	    sha256: str
    32	    changed: bool
    33	    healed: bool = False
    34	
    35	
    36	class Mirror:
    37	    def __init__(self, root: str | Path):
    38	        self.root = Path(root)
    39	        self.objects = self.root / "objects"
    40	        self.objects.mkdir(parents=True, exist_ok=True)
    41	        self._manifest_path = self.root / MANIFEST_NAME
    42	
    43	    # --- manifest ---------------------------------------------------------
    44	
    45	    def manifest(self) -> dict:
    46	        if self._manifest_path.exists():
    47	            return json.loads(self._manifest_path.read_text())
    48	        return {}
    49	
    50	    def _write_manifest(self, m: dict) -> None:
    51	        tmp = self._manifest_path.with_suffix(".tmp")
    52	        tmp.write_text(json.dumps(m, indent=1, sort_keys=True))
    53	        os.replace(tmp, self._manifest_path)  # atomic pointer swap
    54	
    55	    def snapshot_sha256(self) -> str:
    56	        canon = json.dumps(sorted(self.manifest().items()),
    57	                           separators=(",", ":")).encode()
    58	        return hashlib.sha256(canon).hexdigest()
    59	
    60	    # --- content-addressed storage ---------------------------------------
    61	
    62	    def _object_path(self, sha: str) -> Path:
    63	        return self.objects / sha
    64	
    65	    def _object_ok(self, sha: str) -> bool:
    66	        p = self._object_path(sha)
    67	        return p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == sha
    68	
    69	    def _store_object(self, data: bytes, sha: str) -> None:
    70	        tmp = self._object_path(sha).with_suffix(".tmp")
    71	        tmp.write_bytes(data)
    72	        os.replace(tmp, self._object_path(sha))  # atomic; durable before pointer
    73	
    74	    def sync_file(self, name: str, fetcher) -> SyncResult:
    75	        data = fetcher(name)
    76	        sha = hashlib.sha256(data).hexdigest()
    77	        m = self.manifest()
    78	        pointer_current = m.get(name) == sha
    79	        object_ok = self._object_ok(sha)
    80	        if pointer_current and object_ok:
    81	            return SyncResult(name, sha, changed=False)
    82	        if not object_ok:
    83	            self._store_object(data, sha)  # new content OR healing corruption
    84	        if not pointer_current:
    85	            m[name] = sha
    86	            self._write_manifest(m)  # pointer moves only after object durable
    87	            return SyncResult(name, sha, changed=True)
    88	        return SyncResult(name, sha, changed=False, healed=True)
    89	
    90	    def path_for(self, name: str) -> Path:
    91	        sha = self.manifest()[name]
    92	        p = self._object_path(sha)
    93	        if not self._object_ok(sha):
    94	            raise IOError(f"object for {name!r} ({sha}) missing or corrupt")
    95	        return p
    96	
    97	    def verify(self) -> list[str]:
    98	        """Names whose current object is missing/corrupt (objects are
    99	        immutable, so corruption means external interference)."""
   100	        return [name for name, sha in self.manifest().items()
   101	                if not self._object_ok(sha)]
   102	
   103	    # --- data horizons ----------------------------------------------------
   104	
   105	    @staticmethod
   106	    def ft1_horizon_met(ft1_path: str | Path) -> float:
   107	        with fits.open(ft1_path) as hdul:
   108	            times = hdul["EVENTS"].data["TIME"]
   109	            return float(times.max()) if len(times) else 0.0
   110	
   111	    @staticmethod
   112	    def ft2_horizon_met(ft2_path: str | Path) -> float:
   113	        with fits.open(ft2_path) as hdul:
   114	            stops = hdul["SC_DATA"].data["STOP"]
   115	            return float(stops.max()) if len(stops) else 0.0
     1	"""Run-condition and finality decisions (PROJECT_BRIEF v8 §4).
     2	
     3	Pure decision functions + an injectable clock, so the 30-365 d SN scheduling
     4	ladder and PROVISIONAL->FINAL supersession are testable under a fake clock
     5	(audit N5).
     6	
     7	RUN CONDITIONS for window W:
     8	  (a) BOTH FT1 and FT2/spacecraft data horizons >= W_end, AND
     9	  (b) quality-filtered exposure at the seed in W > 0 (else NO_EXPOSURE).
    10	
    11	FINALITY WATERMARK (single definition, anchors the M5 SLO):
    12	  FINALIZABLE when both horizons >= W_end + T_SETTLE (72 h, the FSSC
    13	  maximum-latency spec).
    14	"""
    15	from __future__ import annotations
    16	
    17	from dataclasses import dataclass
    18	from enum import Enum
    19	
    20	T_SETTLE_S = 72 * 3600.0
    21	
    22	
    23	class Decision(Enum):
    24	    WAIT_DATA = "WAIT_DATA"
    25	    WAIT_EXPOSURE = "WAIT_EXPOSURE"   # data present, exposure not yet computed
    26	    RUN_PROVISIONAL = "RUN_PROVISIONAL"
    27	    RUN_FINAL = "RUN_FINAL"
    28	    NO_EXPOSURE = "NO_EXPOSURE"
    29	
    30	
    31	@dataclass
    32	class Horizons:
    33	    ft1_last_event_met: float
    34	    ft2_last_met: float
    35	
    36	    def both_reach(self, met: float) -> bool:
    37	        return self.ft1_last_event_met >= met and self.ft2_last_met >= met
    38	
    39	
    40	def decide(window_stop_met: float, horizons: Horizons,
    41	           exposure_s: float | None) -> Decision:
    42	    """exposure_s: quality-filtered exposure at the seed within the window.
    43	    FAIL CLOSED (M1a audit finding 8): a run decision requires a computed,
    44	    FINITE, strictly positive exposure. None (not yet computed) waits; NaN or
    45	    negative is invalid input and raises rather than silently running."""
    46	    if not horizons.both_reach(window_stop_met):
    47	        return Decision.WAIT_DATA
    48	    if exposure_s is None:
    49	        return Decision.WAIT_EXPOSURE
    50	    exposure = float(exposure_s)
    51	    if exposure != exposure or exposure < 0:  # NaN or negative
    52	        raise ValueError(f"invalid exposure_s: {exposure_s!r}")
    53	    if exposure == 0:
    54	        return Decision.NO_EXPOSURE
    55	    if horizons.both_reach(window_stop_met + T_SETTLE_S):
    56	        return Decision.RUN_FINAL
    57	    return Decision.RUN_PROVISIONAL
    58	
    59	
    60	class FakeClock:
    61	    """Injectable clock for accelerated scheduling tests (audit N5)."""
    62	
    63	    def __init__(self, start_met: float):
    64	        self.met = float(start_met)
    65	
    66	    def now_met(self) -> float:
    67	        return self.met
    68	
    69	    def advance(self, seconds: float) -> None:
    70	        self.met += seconds
    71	
    72	
    73	# --- SN window ladder (channel A reference epochs, §3) -------------------------
    74	
    75	SN_LADDER_DAYS = {
    76	    "SN_W1": (0.0, 30.0),
    77	    "SN_W2": (30.0, 90.0),
    78	    "SN_W3": (90.0, 180.0),
    79	    "SN_W4": (180.0, 365.0),
    80	    "SN_FULL": (0.0, 365.0),
    81	}
    82	GRB_LADDER_DAYS = {
    83	    "GRB_W1": (-1.0, 0.0),
    84	    "GRB_W2": (0.0, 1.0),
    85	    "GRB_W3": (0.0, 3.0),
    86	    "GRB_W4": (0.0, 7.0),
    87	}
    88	
    89	
    90	def resolve_window_met(slot: str, t_ref_met: float) -> tuple[float, float]:
    91	    """Slot -> (start_met, stop_met) given the CURRENT reference epoch.
    92	    The slot name is the stable logical-job component; the resolved boundaries
    93	    feed the revision fingerprint (a revised T_exp => new revision, same job)."""
    94	    ladder = SN_LADDER_DAYS if slot.startswith("SN") else GRB_LADDER_DAYS
    95	    d0, d1 = ladder[slot]
    96	    return t_ref_met + d0 * 86400.0, t_ref_met + d1 * 86400.0
     1	"""Schema loading + validation (jsonschema Draft 2020-12 with cross-file refs)."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from functools import lru_cache
     6	from pathlib import Path
     7	
     8	from jsonschema import Draft202012Validator
     9	from referencing import Registry, Resource
    10	
    11	SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"
    12	SCHEMA_NAMES = ("common.defs", "rawmessage.schema", "alertevent.schema",
    13	                "latjob.schema", "result.schema", "report.schema")
    14	
    15	
    16	@lru_cache(maxsize=1)
    17	def _registry() -> Registry:
    18	    resources = []
    19	    for name in SCHEMA_NAMES:
    20	        contents = json.loads((SCHEMA_DIR / f"{name}.json").read_text())
    21	        resources.append((contents["$id"], Resource.from_contents(contents)))
    22	        # also register under the bare relative name used by $ref
    23	        resources.append((f"https://rubinlat.local/schemas/v1/{name}.json",
    24	                          Resource.from_contents(contents)))
    25	    return Registry().with_resources(resources)
    26	
    27	
    28	@lru_cache(maxsize=None)
    29	def validator(schema_name: str) -> Draft202012Validator:
    30	    contents = json.loads((SCHEMA_DIR / f"{schema_name}.json").read_text())
    31	    # format_checker: actually enforce date-time etc. (M1a audit finding 6 —
    32	    # jsonschema ignores "format" unless a checker is supplied).
    33	    from jsonschema import FormatChecker
    34	    return Draft202012Validator(contents, registry=_registry(),
    35	                                format_checker=FormatChecker())
    36	
    37	
    38	def validate(schema_name: str, instance: dict) -> None:
    39	    """Raise jsonschema.ValidationError on the first violation."""
    40	    validator(schema_name).validate(instance)
    41	
    42	
    43	def is_valid(schema_name: str, instance: dict) -> bool:
    44	    return validator(schema_name).is_valid(instance)
     1	"""Analysis-manifest loader with content-derived version binding (audit #11).
     2	
     3	Loads a PROFILE_*-rN YAML, validates it against manifest.schema.json, and binds
     4	the declared `manifest_version` to a hash of the manifest content. The version
     5	string ends in `/<N>`; N must equal a deterministic content hash projection so a
     6	silently edited manifest can never keep its version (which feeds revision
     7	fingerprints).
     8	"""
     9	from __future__ import annotations
    10	
    11	import hashlib
    12	import json
    13	from pathlib import Path
    14	
    15	import yaml
    16	
    17	from . import schemas as schemas_mod
    18	
    19	MANIFEST_DIR = Path(__file__).resolve().parent.parent / "manifests"
    20	
    21	
    22	def content_hash(manifest: dict) -> str:
    23	    """Hash over everything EXCEPT the version field itself (which encodes it)."""
    24	    body = {k: v for k, v in manifest.items() if k != "manifest_version"}
    25	    return hashlib.sha256(
    26	        json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    27	
    28	
    29	def load(name: str) -> dict:
    30	    """Load + validate a manifest by profile release name (e.g. 'PROFILE_SN-r1').
    31	    Returns the manifest dict augmented with a 'content_sha256' field."""
    32	    path = MANIFEST_DIR / f"{name}.yaml"
    33	    manifest = yaml.safe_load(path.read_text())
    34	    schemas_mod.validate("manifest.schema", manifest)
    35	    release, ver = manifest["manifest_version"].split("/")
    36	    if release != name:
    37	        raise ValueError(
    38	            f"manifest_version {manifest['manifest_version']!r} does not match "
    39	            f"file {name!r}")
    40	    manifest["content_sha256"] = content_hash(manifest)
    41	    return manifest
    42	
    43	
    44	def version_of(name: str) -> str:
    45	    """The version string to record in a revision's execution_input."""
    46	    return load(name)["manifest_version"]
     1	"""Minimal Avro-schema structural validator (stdlib only; audit finding 12).
     2	
     3	Not a full Avro decoder (fastavro is not in the runtime). It parses a pinned
     4	`.avsc` record schema and checks that an instance record carries every
     5	REQUIRED field (a field whose type is a plain primitive/record, i.e. not a
     6	union containing "null" and without a null default) with a type-compatible
     7	value. This is exactly what we need to gate an input packet: confirm the
     8	eligibility-bearing fields the schema guarantees are actually present, and that
     9	schema-nullable fields (e.g. diaObjectId) are handled as optional.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	from pathlib import Path
    15	
    16	_PRIMITIVE_PY = {
    17	    "double": (int, float), "float": (int, float),
    18	    "int": int, "long": int, "string": str, "boolean": bool, "bytes": (bytes, str),
    19	}
    20	
    21	
    22	def load_record_schema(avsc_path: str | Path) -> dict:
    23	    return json.loads(Path(avsc_path).read_text())
    24	
    25	
    26	def _is_nullable(ftype) -> bool:
    27	    return isinstance(ftype, list) and "null" in ftype
    28	
    29	
    30	def _non_null_branch(ftype):
    31	    if isinstance(ftype, list):
    32	        for b in ftype:
    33	            if b != "null":
    34	                return b
    35	        return None
    36	    return ftype
    37	
    38	
    39	def required_fields(schema: dict) -> list[str]:
    40	    """Fields that are NOT null-unions and have no null default = guaranteed
    41	    present in any valid record."""
    42	    out = []
    43	    for f in schema.get("fields", []):
    44	        if _is_nullable(f["type"]):
    45	            continue
    46	        if f.get("default", "__none__") is None:
    47	            continue
    48	        out.append(f["name"])
    49	    return out
    50	
    51	
    52	def validate_record(instance: dict, schema: dict) -> list[str]:
    53	    """Return a list of violations (empty = OK) for the REQUIRED primitive
    54	    fields of `schema` present in `instance`. Nested records are checked for
    55	    presence only (not recursively decoded)."""
    56	    problems = []
    57	    field_types = {f["name"]: f["type"] for f in schema.get("fields", [])}
    58	    for name in required_fields(schema):
    59	        if name not in instance or instance[name] is None:
    60	            problems.append(f"missing required field {name!r}")
    61	            continue
    62	        branch = _non_null_branch(field_types[name])
    63	        if isinstance(branch, str) and branch in _PRIMITIVE_PY:
    64	            if not isinstance(instance[name], _PRIMITIVE_PY[branch]):
    65	                problems.append(
    66	                    f"field {name!r} expected {branch}, got {type(instance[name]).__name__}")
    67	    return problems
    68	
    69	
    70	def eligibility_fields_are_required(diasource_schema: dict) -> dict:
    71	    """Report schema-required vs nullable for the eligibility-relevant fields —
    72	    the fact that grounds ingest.extract_eligibility (audit finding 12)."""
    73	    ftypes = {f["name"]: f["type"] for f in diasource_schema.get("fields", [])}
    74	    return {name: (name in ftypes and not _is_nullable(ftypes[name]))
    75	            for name in ("ra", "dec", "midpointMjdTai", "diaObjectId")}
     1	"""Rubin packet -> eligibility extraction -> AlertEvent construction.
     2	
     3	Field mapping verified against the real lsst.v11.1 sample packet
     4	(tests/fixtures/PROVENANCE.md): object id lives in diaSource.diaObjectId
     5	(nullable!) with diaObject.diaObjectId as fallback; ra/dec/midpointMjdTai on
     6	the diaSource. Every non-eligibility field is optional (audit F7); a packet
     7	missing any eligibility field can only become an INCOMPLETE raw message,
     8	never an AlertEvent (audit runs 5-6).
     9	"""
    10	from __future__ import annotations
    11	
    12	from . import timescale
    13	
    14	
    15	ELIGIBILITY_FIELDS = ("diaObjectId", "ra", "dec", "midpointMjdTai")
    16	
    17	
    18	def extract_eligibility(packet: dict) -> tuple[dict | None, list[str]]:
    19	    """Returns (eligibility, missing). eligibility is None if anything missing."""
    20	    src = packet.get("diaSource") or {}
    21	    obj = packet.get("diaObject") or {}
    22	    dia_object_id = src.get("diaObjectId")
    23	    if dia_object_id is None:
    24	        dia_object_id = obj.get("diaObjectId")  # v11.1 sample: only here
    25	    ra = src.get("ra")
    26	    dec = src.get("dec")
    27	    mjd_tai = src.get("midpointMjdTai")
    28	
    29	    missing = []
    30	    if dia_object_id is None:
    31	        missing.append("diaObjectId")
    32	    if ra is None:
    33	        missing.append("ra")
    34	    if dec is None:
    35	        missing.append("dec")
    36	    if mjd_tai is None:
    37	        missing.append("midpointMjdTai")
    38	    if missing:
    39	        return None, missing
    40	    return {"diaObjectId": str(dia_object_id), "ra_deg": float(ra),
    41	            "dec_deg": float(dec), "mjd_tai": float(mjd_tai)}, []
    42	
    43	
    44	def alert_event(packet: dict, raw_message_key: dict, received_utc: str,
    45	                policy_version: str, channel: str, episode_id: int,
    46	                classification: dict | None = None) -> dict:
    47	    """Build a schema-valid AlertEvent from an eligible packet.
    48	
    49	    t_ref: GRB_LIKE -> T_ALERT = observation epoch;
    50	           SN       -> T_EXP revision 0 = observation epoch (the crude
    51	           first-detection estimate; refined estimators bump the revision).
    52	    """
    53	    elig, missing = extract_eligibility(packet)
    54	    if elig is None:
    55	        raise ValueError(f"packet not eligible; missing {missing}")
    56	    kind = "T_ALERT" if channel == "GRB_LIKE" else "T_EXP"
    57	    event = {
    58	        "schema_version": "1",
    59	        "identity": {"diaObjectId": elig["diaObjectId"], "episodeId": episode_id},
    60	        "provenance": {"raw_message_key": raw_message_key,
    61	                       "received_utc": received_utc,
    62	                       "admitting_policy_version": policy_version},
    63	        "eligibility": {"ra_deg": elig["ra_deg"], "dec_deg": elig["dec_deg"],
    64	                        "epoch": timescale.triple_from_mjd_tai(elig["mjd_tai"])},
    65	        "channel": channel,
    66	        "t_ref": {"kind": kind, "value_mjd_tai": elig["mjd_tai"], "revision": 0,
    67	                  "estimator_version": "first_detection_r0"},
    68	    }
    69	    if classification is not None:
    70	        event["classification"] = classification
    71	    return event

exec
/bin/zsh -lc "nl -ba code/rubinlat/identity.py; nl -ba code/rubinlat/store.py | sed -n '1,220p'; nl -ba code/rubinlat/store.py | sed -n '221,440p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""Five-identity model primitives (PROJECT_BRIEF v8 §4/§5; M0 audit runs 3-8).
     2	
     3	Levels:
     4	  0. RawMessage key  — tagged by transport; Kafka key REQUIRES partition
     5	                       (offsets are unique only within a partition; run 6).
     6	  1. Event           — (diaObjectId, episodeId); exists only by promotion.
     7	  2. LogicalJob      — (event, channel, profile release, window SLOT);
     8	                       slots are stable across T_exp revisions (run 4).
     9	  3. InputRevision   — SHA256 fingerprint of the canonical complete
    10	                       execution-input record (run 5: incl. seed RA/Dec and
    11	                       the reference-epoch value actually used).
    12	  4. Attempt         — UUID; retries of the same revision never collide.
    13	
    14	All functions here are pure; persistence lives in store.py.
    15	"""
    16	from __future__ import annotations
    17	
    18	import hashlib
    19	import json
    20	import uuid
    21	from dataclasses import dataclass
    22	
    23	# --- level 0: raw-message keys ------------------------------------------------
    24	
    25	def kafka_key(source: str, topic: str, partition: int, offset: int) -> dict:
    26	    if partition is None or partition < 0 or offset is None or offset < 0:
    27	        raise ValueError("kafka key requires non-negative partition AND offset")
    28	    return {"transport": "kafka", "source": source, "topic": topic,
    29	            "partition": int(partition), "offset": int(offset)}
    30	
    31	
    32	def rest_key(source: str, provider_message_id: str) -> dict:
    33	    if not provider_message_id:
    34	        raise ValueError("rest key requires a non-empty provider_message_id")
    35	    return {"transport": "rest", "source": source,
    36	            "provider_message_id": provider_message_id}
    37	
    38	
    39	def content_key(source: str, payload: bytes) -> dict:
    40	    return {"transport": "other", "source": source,
    41	            "content_sha256": hashlib.sha256(payload).hexdigest()}
    42	
    43	
    44	def key_str(key: dict) -> str:
    45	    """Stable, collision-free storage/indexing form of a raw-message key.
    46	
    47	    Canonical JSON, NOT delimiter concatenation: colon-joining unrestricted
    48	    strings lets ("a:b","c") collide with ("a","b:c") — M1a audit finding 3.
    49	    """
    50	    if key.get("transport") not in ("kafka", "rest", "other"):
    51	        raise ValueError(f"unknown transport {key.get('transport')!r}")
    52	    return json.dumps(key, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    53	
    54	
    55	# --- level 2: logical job -----------------------------------------------------
    56	
    57	WINDOW_SLOTS = ("GRB_W1", "GRB_W2", "GRB_W3", "GRB_W4",
    58	                "SN_W1", "SN_W2", "SN_W3", "SN_W4", "SN_FULL")
    59	PROFILE_RELEASES = ("PROFILE_GRB-r1", "PROFILE_SN-r1")
    60	
    61	
    62	def logical_job_str(dia_object_id: str, episode_id: int, channel: str,
    63	                    profile_release: str, window_slot: str) -> str:
    64	    if window_slot not in WINDOW_SLOTS:
    65	        raise ValueError(f"unknown window slot {window_slot!r}")
    66	    if profile_release not in PROFILE_RELEASES:
    67	        raise ValueError(f"unknown profile release {profile_release!r}")
    68	    return f"{dia_object_id}/{episode_id}/{channel}/{profile_release}/{window_slot}"
    69	
    70	
    71	# --- level 3: input-revision fingerprint --------------------------------------
    72	
    73	EXECUTION_INPUT_FIELDS = (
    74	    "seed_ra_deg", "seed_dec_deg",
    75	    "t_ref_value_mjd_tai", "t_ref_revision",
    76	    "window_start_met", "window_stop_met",
    77	    "data_snapshot_sha256", "analysis_manifest_version", "catalog_versions",
    78	)
    79	
    80	
    81	def canonical_json(obj) -> bytes:
    82	    """Deterministic serialization: sorted keys, no whitespace variance.
    83	
    84	    Float determinism: python json uses repr() (shortest round-trip), which is
    85	    deterministic for bit-identical float values; all values in an
    86	    execution-input record originate from one pipeline process.
    87	    """
    88	    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
    89	                      ensure_ascii=True).encode()
    90	
    91	
    92	def revision_fingerprint(execution_input: dict) -> str:
    93	    """SHA256 over the canonical complete execution-input record.
    94	
    95	    ANY change to the record (including seed position or the reference-epoch
    96	    value used — audit run 5) yields a new fingerprint, i.e. a new revision of
    97	    the same logical job.
    98	    """
    99	    missing = [f for f in EXECUTION_INPUT_FIELDS if f not in execution_input]
   100	    extra = [f for f in execution_input if f not in EXECUTION_INPUT_FIELDS]
   101	    if missing:
   102	        raise ValueError(f"execution_input missing fields: {missing}")
   103	    if extra:
   104	        raise ValueError(f"execution_input has unknown fields: {extra}")
   105	    if not isinstance(execution_input["catalog_versions"], dict):
   106	        raise ValueError("catalog_versions must be a dict")
   107	    return hashlib.sha256(canonical_json(execution_input)).hexdigest()
   108	
   109	
   110	# --- level 4: attempts --------------------------------------------------------
   111	
   112	def new_attempt_id() -> str:
   113	    return str(uuid.uuid4())
   114	
   115	
   116	# --- episode rule (§5) --------------------------------------------------------
   117	
   118	# Frozen classification taxonomy (audit finding 4). Admitting categories are
   119	# drawn from this versioned set, not arbitrary strings; unknown -> "unknown".
   120	CLASSIFICATION_TAXONOMY_VERSION = "1"
   121	CLASSIFICATION_CATEGORIES = (
   122	    "SN", "SLSN", "TDE", "AGN", "CV", "VARSTAR", "ORPHAN", "FAST_TRANSIENT",
   123	    "KNOWN_GRB", "UNKNOWN",
   124	)
   125	
   126	# Per-channel re-brightening gap policy in days (audit finding 4).
   127	EPISODE_GAP_DAYS = {"SN": 60.0, "GRB_LIKE": 7.0}
   128	EPISODE_HYSTERESIS_N = 2
   129	
   130	
   131	def normalize_category(raw: str | None) -> str:
   132	    c = (raw or "UNKNOWN").upper()
   133	    return c if c in CLASSIFICATION_CATEGORIES else "UNKNOWN"
   134	
   135	
   136	@dataclass
   137	class EpisodeDecision:
   138	    new_episode: bool
   139	    reason: str
   140	    taxonomy_version: str = CLASSIFICATION_TAXONOMY_VERSION
   141	
   142	
   143	def episode_decision(gap_days_below_threshold: float,
   144	                     prev_category: str | None,
   145	                     new_category: str | None,
   146	                     consecutive_changed_alerts: int,
   147	                     channel: str) -> EpisodeDecision:
   148	    """Deterministic episode rule (PROJECT_BRIEF v8 §5) on the persisted,
   149	    receipt-ordered per-object log (the caller passes values derived from
   150	    Store.object_log — the single ordering authority).
   151	
   152	    episodeId increments when:
   153	      (a) the object re-brightens after > EPISODE_GAP_DAYS[channel] below the
   154	          channel's detectability threshold, OR
   155	      (b) the normalized admitting category changes AND the new category has
   156	          persisted for >= EPISODE_HYSTERESIS_N consecutive admitted alerts.
   157	    """
   158	    gap = EPISODE_GAP_DAYS.get(channel)
   159	    if gap is None:
   160	        raise ValueError(f"no episode gap policy for channel {channel!r}")
   161	    if gap_days_below_threshold > gap:
   162	        return EpisodeDecision(True, f"re-brightening after {gap_days_below_threshold:.1f} d gap")
   163	    prev = normalize_category(prev_category)
   164	    new = normalize_category(new_category)
   165	    if prev != new and consecutive_changed_alerts >= EPISODE_HYSTERESIS_N:
   166	        return EpisodeDecision(True, f"category {prev}->{new} persisted x{consecutive_changed_alerts}")
   167	    return EpisodeDecision(False, "same episode")
     1	"""Durable SQLite-backed store: raw messages, events, jobs/revisions/attempts.
     2	
     3	Rewritten after M1a audit run 1 (13 blocking findings). Key properties now:
     4	- Eligible ingest lands in state RECEIVED; PROMOTED exists ONLY with a valid,
     5	  atomically-written promotion link whose event identity and provenance are
     6	  verified against the message (finding 1).
     7	- Events are required before jobs; jobs before revisions (finding 1).
     8	- Revisions are scoped PER LOGICAL JOB: PRIMARY KEY (logical_id, fingerprint);
     9	  identical execution inputs on different jobs never collide (finding 2).
    10	- Supersession covers ACTIVE and EXHAUSTED prior revisions (finding 5).
    11	- Attempts follow claim/lease semantics: QUEUED -> RUNNING(lease) -> DONE, with
    12	  stale-lease requeue and SIGKILL-safe recovery; capacity enforcement is
    13	  transactional (finding 7).
    14	"""
    15	from __future__ import annotations
    16	
    17	import json
    18	import sqlite3
    19	from dataclasses import dataclass
    20	
    21	from . import identity
    22	
    23	
    24	class Backpressure(Exception):
    25	    """Raised when the queued+running attempt depth cap is reached."""
    26	
    27	
    28	class IntegrityError(Exception):
    29	    """Referential-integrity violation (promotion/job/revision chain)."""
    30	
    31	
    32	_SCHEMA = """
    33	CREATE TABLE IF NOT EXISTS raw_messages (
    34	  seq INTEGER PRIMARY KEY AUTOINCREMENT,      -- receipt order (single authority)
    35	  key_str TEXT UNIQUE NOT NULL,
    36	  key_json TEXT NOT NULL,
    37	  payload_sha256 TEXT NOT NULL,
    38	  received_utc TEXT NOT NULL,
    39	  filter_name TEXT NOT NULL,
    40	  policy_version TEXT NOT NULL,
    41	  state TEXT NOT NULL CHECK (state IN ('RECEIVED','PROMOTED','INCOMPLETE','DEAD_LETTERED')),
    42	  missing_fields TEXT,
    43	  enrich_attempts INTEGER NOT NULL DEFAULT 0,
    44	  enrich_deadline_utc TEXT,
    45	  promoted_dia TEXT,
    46	  promoted_episode INTEGER,
    47	  promoted_utc TEXT
    48	);
    49	CREATE TABLE IF NOT EXISTS events (
    50	  dia_object_id TEXT NOT NULL,
    51	  episode_id INTEGER NOT NULL,
    52	  channel TEXT NOT NULL,
    53	  event_json TEXT NOT NULL,
    54	  source_key_str TEXT NOT NULL REFERENCES raw_messages(key_str),
    55	  PRIMARY KEY (dia_object_id, episode_id)
    56	);
    57	CREATE TABLE IF NOT EXISTS jobs (
    58	  logical_id TEXT PRIMARY KEY,
    59	  dia_object_id TEXT NOT NULL,
    60	  episode_id INTEGER NOT NULL,
    61	  channel TEXT NOT NULL,
    62	  profile_release TEXT NOT NULL,
    63	  window_slot TEXT NOT NULL,
    64	  FOREIGN KEY (dia_object_id, episode_id) REFERENCES events(dia_object_id, episode_id)
    65	);
    66	CREATE TABLE IF NOT EXISTS revisions (
    67	  logical_id TEXT NOT NULL REFERENCES jobs(logical_id),
    68	  fingerprint TEXT NOT NULL,
    69	  execution_input TEXT NOT NULL,
    70	  status TEXT NOT NULL CHECK (status IN ('ACTIVE','EXHAUSTED','SUPERSEDED')),
    71	  finality TEXT NOT NULL CHECK (finality IN ('PROVISIONAL','FINAL')),
    72	  superseded_by TEXT,
    73	  PRIMARY KEY (logical_id, fingerprint)
    74	);
    75	CREATE TABLE IF NOT EXISTS attempts (
    76	  attempt_id TEXT PRIMARY KEY,
    77	  logical_id TEXT NOT NULL,
    78	  fingerprint TEXT NOT NULL,
    79	  lifecycle TEXT NOT NULL CHECK (lifecycle IN ('QUEUED','RUNNING','DONE')),
    80	  outcome TEXT CHECK (outcome IN ('SUCCESS','NO_EXPOSURE','FAILED')),
    81	  worker TEXT,
    82	  lease_expires_utc TEXT,
    83	  started_utc TEXT, ended_utc TEXT, error TEXT,
    84	  FOREIGN KEY (logical_id, fingerprint) REFERENCES revisions(logical_id, fingerprint)
    85	);
    86	"""
    87	
    88	
    89	@dataclass
    90	class IngestResult:
    91	    key_str: str
    92	    state: str
    93	    duplicate: bool
    94	
    95	
    96	class Store:
    97	    def __init__(self, path: str, queue_depth_cap: int = 1000, retry_limit: int = 3):
    98	        self.db = sqlite3.connect(path)
    99	        self.db.execute("PRAGMA journal_mode=WAL")
   100	        self.db.execute("PRAGMA foreign_keys=ON")
   101	        self.db.execute("PRAGMA busy_timeout=5000")  # serialize concurrent writers
   102	        self.db.executescript(_SCHEMA)
   103	        self.db.commit()
   104	        self.queue_depth_cap = queue_depth_cap
   105	        self.retry_limit = retry_limit
   106	
   107	    def close(self):
   108	        self.db.close()
   109	
   110	    # --- level 0: raw messages ------------------------------------------------
   111	
   112	    def ingest_raw(self, key: dict, payload_sha256: str, received_utc: str,
   113	                   filter_name: str, policy_version: str,
   114	                   missing_fields: list[str] | None,
   115	                   enrich_deadline_utc: str | None = None) -> IngestResult:
   116	        ks = identity.key_str(key)
   117	        row = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
   118	                              (ks,)).fetchone()
   119	        if row is not None:
   120	            return IngestResult(ks, row[0], duplicate=True)
   121	        state = "INCOMPLETE" if missing_fields else "RECEIVED"
   122	        self.db.execute(
   123	            "INSERT INTO raw_messages (key_str,key_json,payload_sha256,received_utc,"
   124	            "filter_name,policy_version,state,missing_fields,enrich_deadline_utc) "
   125	            "VALUES (?,?,?,?,?,?,?,?,?)",
   126	            (ks, json.dumps(key, sort_keys=True), payload_sha256, received_utc,
   127	             filter_name, policy_version, state,
   128	             json.dumps(missing_fields) if missing_fields else None,
   129	             enrich_deadline_utc))
   130	        self.db.commit()
   131	        return IngestResult(ks, state, False)
   132	
   133	    def promote(self, key_str: str, event_doc: dict, promoted_utc: str) -> None:
   134	        """Atomic, verified promotion (audit finding 1).
   135	
   136	        The event document must schema-validate, its provenance raw_message_key
   137	        must BE this message's key, and the message must be in state RECEIVED.
   138	        Event insert + message update happen in one transaction.
   139	        """
   140	        from . import schemas as schemas_mod  # local import; no cycle at module load
   141	        schemas_mod.validate("alertevent.schema", event_doc)
   142	
   143	        row = self.db.execute(
   144	            "SELECT state, key_json FROM raw_messages WHERE key_str=?",
   145	            (key_str,)).fetchone()
   146	        if row is None:
   147	            raise KeyError(key_str)
   148	        state, key_json = row
   149	        if state != "RECEIVED":
   150	            raise IntegrityError(f"cannot promote a {state} message")
   151	        if identity.key_str(event_doc["provenance"]["raw_message_key"]) != key_str:
   152	            raise IntegrityError("event provenance does not reference this message")
   153	
   154	        ident = event_doc["identity"]
   155	        try:
   156	            self.db.execute("BEGIN IMMEDIATE")
   157	            # First alert of an episode creates the Event; later same-episode
   158	            # alerts attach to it (INSERT OR IGNORE) — the Event's source_key is
   159	            # its creating (first) message. Both cases mark the message PROMOTED
   160	            # and record its link.
   161	            self.db.execute(
   162	                "INSERT OR IGNORE INTO events (dia_object_id,episode_id,channel,"
   163	                "event_json,source_key_str) VALUES (?,?,?,?,?)",
   164	                (ident["diaObjectId"], ident["episodeId"], event_doc["channel"],
   165	                 json.dumps(event_doc, sort_keys=True), key_str))
   166	            self.db.execute(
   167	                "UPDATE raw_messages SET state='PROMOTED', promoted_dia=?, "
   168	                "promoted_episode=?, promoted_utc=? WHERE key_str=?",
   169	                (ident["diaObjectId"], ident["episodeId"], promoted_utc, key_str))
   170	            self.db.commit()
   171	        except Exception:
   172	            self.db.rollback()
   173	            raise
   174	
   175	    def dead_letter(self, key_str: str, reason: str) -> None:
   176	        st = self.message_state(key_str)
   177	        if st == "PROMOTED":
   178	            raise IntegrityError("cannot dead-letter a PROMOTED message")
   179	        self.db.execute(
   180	            "UPDATE raw_messages SET state='DEAD_LETTERED', missing_fields=? "
   181	            "WHERE key_str=?", (json.dumps({"reason": reason}), key_str))
   182	        self.db.commit()
   183	
   184	    def bump_enrichment(self, key_str: str) -> int:
   185	        self.db.execute(
   186	            "UPDATE raw_messages SET enrich_attempts = enrich_attempts + 1 "
   187	            "WHERE key_str=?", (key_str,))
   188	        self.db.commit()
   189	        return self.db.execute(
   190	            "SELECT enrich_attempts FROM raw_messages WHERE key_str=?",
   191	            (key_str,)).fetchone()[0]
   192	
   193	    def message_state(self, key_str: str) -> str:
   194	        row = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
   195	                              (key_str,)).fetchone()
   196	        if row is None:
   197	            raise KeyError(key_str)
   198	        return row[0]
   199	
   200	    def object_log(self, dia_object_id: str) -> list[tuple]:
   201	        """Receipt-ordered (seq) message log for one object — the single
   202	        ordering authority for episode decisions (brief §5)."""
   203	        return self.db.execute(
   204	            "SELECT seq, key_str, received_utc, state FROM raw_messages "
   205	            "WHERE promoted_dia=? ORDER BY seq", (dia_object_id,)).fetchall()
   206	
   207	    # --- levels 1-3: events, jobs, revisions ----------------------------------
   208	
   209	    def has_event(self, dia_object_id: str, episode_id: int) -> bool:
   210	        return self.db.execute(
   211	            "SELECT 1 FROM events WHERE dia_object_id=? AND episode_id=?",
   212	            (dia_object_id, episode_id)).fetchone() is not None
   213	
   214	    def ensure_job(self, dia_object_id: str, episode_id: int, channel: str,
   215	                   profile_release: str, window_slot: str) -> str:
   216	        if not self.has_event(dia_object_id, episode_id):
   217	            raise IntegrityError(
   218	                f"no promoted event ({dia_object_id},{episode_id}); "
   219	                "jobs require an existing Event (audit finding 1)")
   220	        lid = identity.logical_job_str(dia_object_id, episode_id, channel,
   221	                                       profile_release, window_slot)
   222	        self.db.execute(
   223	            "INSERT OR IGNORE INTO jobs (logical_id,dia_object_id,episode_id,"
   224	            "channel,profile_release,window_slot) VALUES (?,?,?,?,?,?)",
   225	            (lid, dia_object_id, episode_id, channel, profile_release, window_slot))
   226	        self.db.commit()
   227	        return lid
   228	
   229	    def add_revision(self, logical_id: str, execution_input: dict) -> tuple[str, bool]:
   230	        """(fingerprint, created). Scoped PER JOB (audit finding 2): identical
   231	        inputs on another job create that job's own revision row. A new input
   232	        supersedes ALL prior unsuperseded revisions of this job — ACTIVE and
   233	        EXHAUSTED alike (audit finding 5)."""
   234	        job = self.db.execute("SELECT 1 FROM jobs WHERE logical_id=?",
   235	                              (logical_id,)).fetchone()
   236	        if job is None:
   237	            raise IntegrityError(f"unknown logical job {logical_id!r}")
   238	        fp = identity.revision_fingerprint(execution_input)
   239	        exists = self.db.execute(
   240	            "SELECT 1 FROM revisions WHERE logical_id=? AND fingerprint=?",
   241	            (logical_id, fp)).fetchone()
   242	        if exists:
   243	            return fp, False
   244	        try:
   245	            self.db.execute("BEGIN IMMEDIATE")
   246	            self.db.execute(
   247	                "UPDATE revisions SET status='SUPERSEDED', superseded_by=? "
   248	                "WHERE logical_id=? AND status IN ('ACTIVE','EXHAUSTED')",
   249	                (fp, logical_id))
   250	            self.db.execute(
   251	                "INSERT INTO revisions (logical_id,fingerprint,execution_input,"
   252	                "status,finality) VALUES (?,?,?,'ACTIVE','PROVISIONAL')",
   253	                (logical_id, fp, json.dumps(execution_input, sort_keys=True)))
   254	            self.db.commit()
   255	        except Exception:
   256	            self.db.rollback()
   257	            raise
   258	        return fp, True
   259	
   260	    def set_finality(self, logical_id: str, fingerprint: str, finality: str) -> None:
   261	        self.db.execute(
   262	            "UPDATE revisions SET finality=? WHERE logical_id=? AND fingerprint=?",
   263	            (finality, logical_id, fingerprint))
   264	        self.db.commit()
   265	
   266	    def revision(self, logical_id: str, fingerprint: str) -> dict:
   267	        r = self.db.execute(
   268	            "SELECT execution_input,status,finality,superseded_by FROM revisions "
   269	            "WHERE logical_id=? AND fingerprint=?",
   270	            (logical_id, fingerprint)).fetchone()
   271	        if r is None:
   272	            raise KeyError((logical_id, fingerprint))
   273	        return {"logical_id": logical_id, "execution_input": json.loads(r[0]),
   274	                "status": r[1], "finality": r[2], "superseded_by": r[3]}
   275	
   276	    # --- level 4: attempts (claim/lease queue; audit finding 7) ----------------
   277	
   278	    def queued_depth(self) -> int:
   279	        return self.db.execute(
   280	            "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
   281	        ).fetchone()[0]
   282	
   283	    def new_attempt(self, logical_id: str, fingerprint: str) -> str:
   284	        rev = self.revision(logical_id, fingerprint)
   285	        if rev["status"] != "ACTIVE":
   286	            raise IntegrityError(f"cannot attempt a {rev['status']} revision")
   287	        aid = identity.new_attempt_id()
   288	        try:
   289	            # BEGIN IMMEDIATE serializes writers: capacity check + insert are
   290	            # one transaction, so concurrent enqueues cannot both pass the cap.
   291	            self.db.execute("BEGIN IMMEDIATE")
   292	            depth = self.db.execute(
   293	                "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
   294	            ).fetchone()[0]
   295	            if depth >= self.queue_depth_cap:
   296	                self.db.rollback()
   297	                raise Backpressure(f"queue depth cap {self.queue_depth_cap} reached")
   298	            self.db.execute(
   299	                "INSERT INTO attempts (attempt_id,logical_id,fingerprint,lifecycle)"
   300	                " VALUES (?,?,?,'QUEUED')", (aid, logical_id, fingerprint))
   301	            self.db.commit()
   302	        except Backpressure:
   303	            raise
   304	        except Exception:
   305	            self.db.rollback()
   306	            raise
   307	        return aid
   308	
   309	    def claim_attempt(self, worker: str, now_utc: str,
   310	                      lease_expires_utc: str) -> str | None:
   311	        """Atomically claim one QUEUED attempt (QUEUED -> RUNNING with lease).
   312	        Returns attempt_id or None if nothing is queued."""
   313	        try:
   314	            self.db.execute("BEGIN IMMEDIATE")
   315	            row = self.db.execute(
   316	                "SELECT attempt_id FROM attempts WHERE lifecycle='QUEUED' "
   317	                "ORDER BY rowid LIMIT 1").fetchone()
   318	            if row is None:
   319	                self.db.rollback()
   320	                return None
   321	            self.db.execute(
   322	                "UPDATE attempts SET lifecycle='RUNNING', worker=?, "
   323	                "started_utc=?, lease_expires_utc=? WHERE attempt_id=?",
   324	                (worker, now_utc, lease_expires_utc, row[0]))
   325	            self.db.commit()
   326	            return row[0]
   327	        except Exception:
   328	            self.db.rollback()
   329	            raise
   330	
   331	    def requeue_stale(self, now_utc: str) -> int:
   332	        """RUNNING attempts with an expired lease go back to QUEUED — the
   333	        SIGKILL-recovery path: a killed worker's lease lapses and the attempt
   334	        is reclaimed from the same database."""
   335	        cur = self.db.execute(
   336	            "UPDATE attempts SET lifecycle='QUEUED', worker=NULL, "
   337	            "lease_expires_utc=NULL WHERE lifecycle='RUNNING' "
   338	            "AND lease_expires_utc < ?", (now_utc,))
   339	        self.db.commit()
   340	        return cur.rowcount
   341	
   342	    def finish_attempt(self, attempt_id: str, outcome: str,
   343	                       ended_utc: str | None = None,
   344	                       error: str | None = None) -> None:
   345	        row = self.db.execute(
   346	            "SELECT lifecycle, logical_id, fingerprint FROM attempts "
   347	            "WHERE attempt_id=?", (attempt_id,)).fetchone()
   348	        if row is None:
   349	            raise KeyError(attempt_id)
   350	        if row[0] != "RUNNING":
   351	            raise IntegrityError(
   352	                f"finish requires a RUNNING (claimed) attempt, not {row[0]}")
   353	        self.db.execute(
   354	            "UPDATE attempts SET lifecycle='DONE', outcome=?, ended_utc=?, "
   355	            "error=? WHERE attempt_id=?", (outcome, ended_utc, error, attempt_id))
   356	        self.db.commit()
   357	        if outcome == "FAILED":
   358	            lid, fp = row[1], row[2]
   359	            fails = self.db.execute(
   360	                "SELECT COUNT(*) FROM attempts WHERE logical_id=? AND "
   361	                "fingerprint=? AND outcome='FAILED'", (lid, fp)).fetchone()[0]
   362	            if fails >= self.retry_limit:
   363	                self.db.execute(
   364	                    "UPDATE revisions SET status='EXHAUSTED' "
   365	                    "WHERE logical_id=? AND fingerprint=? AND status='ACTIVE'",
   366	                    (lid, fp))
   367	                self.db.commit()
   368	
   369	    def run_and_finish(self, attempt_id_or_none: str, outcome: str,
   370	                       worker: str = "inline", now_utc: str = "1970-01-01T00:00:00",
   371	                       lease_utc: str = "9999-01-01T00:00:00",
   372	                       error: str | None = None) -> None:
   373	        """Convenience for inline execution: claim-equivalent then finish."""
   374	        self.db.execute(
   375	            "UPDATE attempts SET lifecycle='RUNNING', worker=?, started_utc=?, "
   376	            "lease_expires_utc=? WHERE attempt_id=? AND lifecycle='QUEUED'",
   377	            (worker, now_utc, lease_utc, attempt_id_or_none))
   378	        self.db.commit()
   379	        self.finish_attempt(attempt_id_or_none, outcome, error=error)
   380	
   381	    def attempts_for(self, logical_id: str, fingerprint: str) -> list[tuple]:
   382	        return self.db.execute(
   383	            "SELECT attempt_id,lifecycle,outcome FROM attempts "
   384	            "WHERE logical_id=? AND fingerprint=? ORDER BY rowid",
   385	            (logical_id, fingerprint)).fetchall()

exec
/bin/zsh -lc 'for f in code/schemas/*.json; do nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/alertevent.schema.json",
     4	  "title": "AlertEvent v1 - identity level 1",
     5	  "description": "Created only by promotion of a RawMessage carrying all eligibility fields (object id, ra/dec, epoch). All NON-eligibility packet fields are optional (audit F7: Rubin packets are partially populated by design). Provenance carries the FULL tagged RawMessage key incl. Kafka partition (run 7).",
     6	  "type": "object",
     7	  "properties": {
     8	    "schema_version": { "const": "1" },
     9	    "identity": { "$ref": "common.defs.json#/$defs/eventRef" },
    10	    "provenance": {
    11	      "type": "object",
    12	      "properties": {
    13	        "raw_message_key": { "$ref": "common.defs.json#/$defs/rawMessageKey" },
    14	        "received_utc": { "type": "string", "format": "date-time" },
    15	        "admitting_policy_version": { "type": "string" }
    16	      },
    17	      "required": ["raw_message_key", "received_utc", "admitting_policy_version"],
    18	      "additionalProperties": false
    19	    },
    20	    "eligibility": {
    21	      "description": "The three fields whose presence permitted promotion.",
    22	      "type": "object",
    23	      "properties": {
    24	        "ra_deg": { "type": "number", "minimum": 0, "exclusiveMaximum": 360 },
    25	        "dec_deg": { "type": "number", "minimum": -90, "maximum": 90 },
    26	        "epoch": { "$ref": "common.defs.json#/$defs/timeTriple" }
    27	      },
    28	      "required": ["ra_deg", "dec_deg", "epoch"],
    29	      "additionalProperties": false
    30	    },
    31	    "position_err_arcsec": { "type": ["number", "null"], "minimum": 0 },
    32	    "channel": { "$ref": "common.defs.json#/$defs/channel" },
    33	    "t_ref": { "$ref": "common.defs.json#/$defs/tRef" },
    34	    "classification": {
    35	      "type": ["object", "null"],
    36	      "properties": {
    37	        "source": { "type": "string", "description": "e.g. alerce_stamp, sherlock, ashley_manual" },
    38	        "category": { "type": "string" },
    39	        "scores": { "type": "object", "additionalProperties": { "type": "number" } }
    40	      },
    41	      "required": ["source", "category"],
    42	      "additionalProperties": false
    43	    },
    44	    "photometry_history": {
    45	      "description": "Nullable per F7 - histories are optional and coverage-qualified.",
    46	      "type": ["array", "null"],
    47	      "items": {
    48	        "type": "object",
    49	        "properties": {
    50	          "mjd_tai": { "type": "number" },
    51	          "band": { "type": "string" },
    52	          "psf_flux": { "type": ["number", "null"] },
    53	          "psf_flux_err": { "type": ["number", "null"] },
    54	          "forced": { "type": "boolean" }
    55	        },
    56	        "required": ["mjd_tai", "band"],
    57	        "additionalProperties": false
    58	      }
    59	    },
    60	    "cutout_refs": { "type": ["object", "null"], "additionalProperties": { "type": "string" } }
    61	  },
    62	  "required": ["schema_version", "identity", "provenance", "eligibility", "channel", "t_ref"],
    63	  "additionalProperties": false
    64	}
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/common.defs.json",
     4	  "title": "RubinLAT common definitions v1 (PROJECT_BRIEF v8 §4/§5)",
     5	  "$defs": {
     6	    "rawMessageKey": {
     7	      "description": "Identity level 0 - tagged by transport. Kafka offsets are unique only within a partition, so partition is REQUIRED (audit run 6).",
     8	      "oneOf": [
     9	        {
    10	          "type": "object",
    11	          "properties": {
    12	            "transport": { "const": "kafka" },
    13	            "source": { "type": "string", "description": "broker registration name, e.g. lasair-lsst" },
    14	            "topic": { "type": "string" },
    15	            "partition": { "type": "integer", "minimum": 0 },
    16	            "offset": { "type": "integer", "minimum": 0 }
    17	          },
    18	          "required": ["transport", "source", "topic", "partition", "offset"],
    19	          "additionalProperties": false
    20	        },
    21	        {
    22	          "type": "object",
    23	          "properties": {
    24	            "transport": { "const": "rest" },
    25	            "source": { "type": "string" },
    26	            "provider_message_id": { "type": "string", "minLength": 1 }
    27	          },
    28	          "required": ["transport", "source", "provider_message_id"],
    29	          "additionalProperties": false
    30	        },
    31	        {
    32	          "type": "object",
    33	          "properties": {
    34	            "transport": { "const": "other" },
    35	            "source": { "type": "string" },
    36	            "content_sha256": { "$ref": "#/$defs/sha256" }
    37	          },
    38	          "required": ["transport", "source", "content_sha256"],
    39	          "additionalProperties": false
    40	        }
    41	      ]
    42	    },
    43	    "eventRef": {
    44	      "description": "Identity level 1. Exists only by promotion of an eligible RawMessage.",
    45	      "type": "object",
    46	      "properties": {
    47	        "diaObjectId": { "type": "string", "minLength": 1 },
    48	        "episodeId": { "type": "integer", "minimum": 0 }
    49	      },
    50	      "required": ["diaObjectId", "episodeId"],
    51	      "additionalProperties": false
    52	    },
    53	    "timeTriple": {
    54	      "description": "Every derived time names its scale; conversions via rubinlat.timescale only.",
    55	      "type": "object",
    56	      "properties": {
    57	        "mjd_tai": { "type": "number" },
    58	        "utc_iso": { "type": "string", "format": "date-time" },
    59	        "met_s": { "type": "number", "description": "Fermi Mission Elapsed Time (s, TT-based)" }
    60	      },
    61	      "required": ["mjd_tai", "utc_iso", "met_s"],
    62	      "additionalProperties": false
    63	    },
    64	    "sha256": { "type": "string", "pattern": "^[0-9a-f]{64}$" },
    65	    "uuid": { "type": "string", "pattern": "^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$" },
    66	    "channel": { "enum": ["SN", "GRB_LIKE"] },
    67	    "profileRelease": { "enum": ["PROFILE_GRB-r1", "PROFILE_SN-r1"] },
    68	    "windowSlot": {
    69	      "description": "Stable across T_exp revisions (audit run 4): re-estimated epochs change a slot's resolved boundaries, never spawn a new job.",
    70	      "enum": ["GRB_W1", "GRB_W2", "GRB_W3", "GRB_W4",
    71	               "SN_W1", "SN_W2", "SN_W3", "SN_W4", "SN_FULL"]
    72	    },
    73	    "messageState": { "enum": ["RECEIVED", "PROMOTED", "INCOMPLETE", "DEAD_LETTERED"] },
    74	    "attemptLifecycle": { "enum": ["QUEUED", "RUNNING", "DONE"] },
    75	    "attemptOutcome": { "enum": ["SUCCESS", "NO_EXPOSURE", "FAILED"] },
    76	    "revisionStatus": { "enum": ["ACTIVE", "EXHAUSTED", "SUPERSEDED"] },
    77	    "revisionFinality": { "enum": ["PROVISIONAL", "FINAL"] },
    78	    "tRef": {
    79	      "description": "Channel reference epoch: T_ALERT (GRB-like) or revisable T_EXP (SN).",
    80	      "type": "object",
    81	      "properties": {
    82	        "kind": { "enum": ["T_ALERT", "T_EXP"] },
    83	        "value_mjd_tai": { "type": "number" },
    84	        "revision": { "type": "integer", "minimum": 0 },
    85	        "estimator_version": { "type": "string" }
    86	      },
    87	      "required": ["kind", "value_mjd_tai", "revision"],
    88	      "additionalProperties": false
    89	    }
    90	  }
    91	}
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/latjob.schema.json",
     4	  "title": "LATJob v1 - identity levels 2-4 (logical job / input revision / attempt)",
     5	  "description": "Logical job = (event, channel, profile release, window SLOT) - stable handle. Revisions fingerprint the canonical complete execution-input record (run 4/5: incl. seed RA/Dec and reference-epoch value). Attempts are UUIDs; retry exhaustion is revision-level EXHAUSTED, distinct from any attempt's FAILED outcome.",
     6	  "type": "object",
     7	  "properties": {
     8	    "schema_version": { "const": "1" },
     9	    "logical_id": {
    10	      "type": "object",
    11	      "properties": {
    12	        "event": { "$ref": "common.defs.json#/$defs/eventRef" },
    13	        "channel": { "$ref": "common.defs.json#/$defs/channel" },
    14	        "profile_release": { "$ref": "common.defs.json#/$defs/profileRelease" },
    15	        "window_slot": { "$ref": "common.defs.json#/$defs/windowSlot" }
    16	      },
    17	      "required": ["event", "channel", "profile_release", "window_slot"],
    18	      "additionalProperties": false
    19	    },
    20	    "revisions": {
    21	      "type": "array",
    22	      "minItems": 1,
    23	      "items": {
    24	        "type": "object",
    25	        "properties": {
    26	          "fingerprint_sha256": {
    27	            "$ref": "common.defs.json#/$defs/sha256",
    28	            "description": "SHA256 of the canonical JSON serialization of execution_input (rubinlat.identity.revision_fingerprint)"
    29	          },
    30	          "execution_input": {
    31	            "description": "The canonical complete execution-input record. ANY change here => a new revision.",
    32	            "type": "object",
    33	            "properties": {
    34	              "seed_ra_deg": { "type": "number" },
    35	              "seed_dec_deg": { "type": "number" },
    36	              "t_ref_value_mjd_tai": { "type": "number" },
    37	              "t_ref_revision": { "type": "integer", "minimum": 0 },
    38	              "window_start_met": { "type": "number" },
    39	              "window_stop_met": { "type": "number" },
    40	              "data_snapshot_sha256": { "$ref": "common.defs.json#/$defs/sha256" },
    41	              "analysis_manifest_version": { "type": "string" },
    42	              "catalog_versions": {
    43	                "type": "object",
    44	                "additionalProperties": { "type": "string" },
    45	                "description": "e.g. {\"4fgl\": \"DR4\", \"gal_diffuse\": \"gll_iem_v07\", \"iso\": \"iso_P8R3_SOURCE_V3_v1\"}"
    46	              }
    47	            },
    48	            "required": ["seed_ra_deg", "seed_dec_deg", "t_ref_value_mjd_tai", "t_ref_revision",
    49	                         "window_start_met", "window_stop_met", "data_snapshot_sha256",
    50	                         "analysis_manifest_version", "catalog_versions"],
    51	            "additionalProperties": false
    52	          },
    53	          "status": { "$ref": "common.defs.json#/$defs/revisionStatus" },
    54	          "finality": { "$ref": "common.defs.json#/$defs/revisionFinality" },
    55	          "superseded_by": {
    56	            "description": "fingerprint of the superseding revision; present iff status == SUPERSEDED",
    57	            "oneOf": [ { "$ref": "common.defs.json#/$defs/sha256" }, { "type": "null" } ]
    58	          },
    59	          "attempts": {
    60	            "type": "array",
    61	            "items": {
    62	              "type": "object",
    63	              "properties": {
    64	                "attempt_id": { "$ref": "common.defs.json#/$defs/uuid" },
    65	                "lifecycle": { "$ref": "common.defs.json#/$defs/attemptLifecycle" },
    66	                "outcome": {
    67	                  "description": "null until lifecycle == DONE",
    68	                  "oneOf": [ { "$ref": "common.defs.json#/$defs/attemptOutcome" }, { "type": "null" } ]
    69	                },
    70	                "started_utc": { "type": ["string", "null"], "format": "date-time" },
    71	                "ended_utc": { "type": ["string", "null"], "format": "date-time" },
    72	                "error": { "type": ["string", "null"] }
    73	              },
    74	              "required": ["attempt_id", "lifecycle", "outcome"],
    75	              "additionalProperties": false
    76	            }
    77	          }
    78	        },
    79	        "required": ["fingerprint_sha256", "execution_input", "status", "finality", "attempts"],
    80	        "allOf": [
    81	          {
    82	            "if": { "properties": { "status": { "const": "SUPERSEDED" } } },
    83	            "then": { "properties": { "superseded_by": { "$ref": "common.defs.json#/$defs/sha256" } }, "required": ["superseded_by"] }
    84	          },
    85	          {
    86	            "if": { "properties": { "status": { "enum": ["ACTIVE", "EXHAUSTED"] } } },
    87	            "then": { "properties": { "superseded_by": { "type": "null" } } }
    88	          }
    89	        ],
    90	        "additionalProperties": false
    91	      }
    92	    }
    93	  },
    94	  "required": ["schema_version", "logical_id", "revisions"],
    95	  "additionalProperties": false
    96	}
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/manifest.schema.json",
     4	  "title": "Analysis manifest v1 (PROFILE_*-rN)",
     5	  "description": "Versioned, content-bound analysis configuration (M1a audit finding 11). manifest_version must match the loader's content-derived binding.",
     6	  "type": "object",
     7	  "properties": {
     8	    "manifest_version": { "type": "string", "pattern": "^PROFILE_(GRB|SN)-r[0-9]+/[0-9]+$" },
     9	    "channel": { "enum": ["SN", "GRB_LIKE"] },
    10	    "method": { "enum": ["binned", "unbinned"] },
    11	    "event_selection": {
    12	      "type": "object",
    13	      "properties": {
    14	        "evclass": { "type": "integer" }, "evtype": { "type": "integer" },
    15	        "emin_mev": { "type": "number" }, "emax_mev": { "type": "number" },
    16	        "zmax_deg": { "type": "number" }, "roi_deg": { "type": "number" }
    17	      },
    18	      "required": ["evclass", "evtype", "emin_mev", "emax_mev", "zmax_deg", "roi_deg"]
    19	    },
    20	    "irfs": { "type": "string" },
    21	    "model": { "type": "object", "required": ["target", "diffuse", "catalog"] },
    22	    "statistics": {
    23	      "type": "object",
    24	      "properties": {
    25	        "upper_limit": { "type": "object", "required": ["cl", "method"] },
    26	        "fail_closed": {
    27	          "type": "object",
    28	          "properties": {
    29	            "require_converged": { "const": true },
    30	            "nuisance_at_bound": { "const": "FAILED" },
    31	            "bad_residuals": { "const": "FAILED" },
    32	            "max_abs_residual_sigma": { "type": "number", "exclusiveMinimum": 0 },
    33	            "target_norm_at_lower_bound": { "const": "UL_PATH" }
    34	          },
    35	          "required": ["require_converged", "nuisance_at_bound", "bad_residuals",
    36	                       "max_abs_residual_sigma", "target_norm_at_lower_bound"]
    37	        }
    38	      },
    39	      "required": ["upper_limit", "fail_closed"]
    40	    }
    41	  },
    42	  "required": ["manifest_version", "channel", "method", "event_selection", "irfs",
    43	               "model", "statistics"]
    44	}
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/rawmessage.schema.json",
     4	  "title": "RawMessage v1 - identity level 0 (ingest unit)",
     5	  "description": "Always identifiable even when the payload is deficient. INCOMPLETE lives HERE: a message missing eligibility fields has no event identity to carry a state (audit run 5). Promotion is an explicit RawMessage->Event link (run 6).",
     6	  "type": "object",
     7	  "properties": {
     8	    "schema_version": { "const": "1" },
     9	    "key": { "$ref": "common.defs.json#/$defs/rawMessageKey" },
    10	    "received_utc": { "type": "string", "format": "date-time" },
    11	    "payload_ref": { "type": "string", "description": "path/blob id of the persisted raw payload" },
    12	    "payload_sha256": { "$ref": "common.defs.json#/$defs/sha256" },
    13	    "admitting_filter": {
    14	      "type": "object",
    15	      "properties": {
    16	        "filter_name": { "type": "string" },
    17	        "policy_version": { "type": "string" }
    18	      },
    19	      "required": ["filter_name", "policy_version"],
    20	      "additionalProperties": false
    21	    },
    22	    "state": { "$ref": "common.defs.json#/$defs/messageState" },
    23	    "state_history": {
    24	      "type": "array",
    25	      "items": {
    26	        "type": "object",
    27	        "properties": {
    28	          "state": { "$ref": "common.defs.json#/$defs/messageState" },
    29	          "at_utc": { "type": "string", "format": "date-time" },
    30	          "reason": { "type": "string" }
    31	        },
    32	        "required": ["state", "at_utc"],
    33	        "additionalProperties": false
    34	      }
    35	    },
    36	    "enrichment": {
    37	      "description": "INCOMPLETE quarantine bookkeeping: retried until deadline, then DEAD_LETTERED. Never silently dropped, never promoted, never scheduled.",
    38	      "type": "object",
    39	      "properties": {
    40	        "attempts": { "type": "integer", "minimum": 0 },
    41	        "next_retry_utc": { "type": ["string", "null"], "format": "date-time" },
    42	        "deadline_utc": { "type": "string", "format": "date-time", "description": "received_utc + T_enrich (default 24 h)" },
    43	        "missing_fields": { "type": "array", "items": { "type": "string" } }
    44	      },
    45	      "required": ["attempts", "deadline_utc"],
    46	      "additionalProperties": false
    47	    },
    48	    "promotion": {
    49	      "description": "Present iff state == PROMOTED. The explicit RawMessage->Event link.",
    50	      "type": ["object", "null"],
    51	      "properties": {
    52	        "event": { "$ref": "common.defs.json#/$defs/eventRef" },
    53	        "promoted_utc": { "type": "string", "format": "date-time" }
    54	      },
    55	      "required": ["event", "promoted_utc"],
    56	      "additionalProperties": false
    57	    }
    58	  },
    59	  "required": ["schema_version", "key", "received_utc", "payload_sha256", "admitting_filter", "state"],
    60	  "allOf": [
    61	    {
    62	      "if": { "properties": { "state": { "const": "RECEIVED" } } },
    63	      "then": { "properties": { "promotion": { "type": "null" } } }
    64	    },
    65	    {
    66	      "if": { "properties": { "state": { "const": "PROMOTED" } } },
    67	      "then": { "properties": { "promotion": { "type": "object" } }, "required": ["promotion"] }
    68	    },
    69	    {
    70	      "if": { "properties": { "state": { "const": "INCOMPLETE" } } },
    71	      "then": { "required": ["enrichment"], "properties": { "promotion": { "type": "null" } } }
    72	    },
    73	    {
    74	      "if": { "properties": { "state": { "const": "DEAD_LETTERED" } } },
    75	      "then": { "properties": { "promotion": { "type": "null" } } }
    76	    }
    77	  ],
    78	  "additionalProperties": false
    79	}
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/report.schema.json",
     4	  "title": "Report v1 - machine-readable per-subject report",
     5	  "description": "Subject is either a promoted event (with job blocks) or a message-level ingest notice (INCOMPLETE/DEAD_LETTERED raw messages have no event identity - audit run 5/6). Every report is byte-identically regenerable from its manifest hashes.",
     6	  "type": "object",
     7	  "properties": {
     8	    "schema_version": { "const": "1" },
     9	    "report_id": { "$ref": "common.defs.json#/$defs/uuid" },
    10	    "generated_utc": { "type": "string", "format": "date-time" },
    11	    "subject": {
    12	      "oneOf": [
    13	        {
    14	          "type": "object",
    15	          "properties": {
    16	            "kind": { "const": "event" },
    17	            "event": { "$ref": "common.defs.json#/$defs/eventRef" },
    18	            "channel": { "$ref": "common.defs.json#/$defs/channel" }
    19	          },
    20	          "required": ["kind", "event", "channel"],
    21	          "additionalProperties": false
    22	        },
    23	        {
    24	          "type": "object",
    25	          "properties": {
    26	            "kind": { "const": "message_notice" },
    27	            "raw_message_key": { "$ref": "common.defs.json#/$defs/rawMessageKey" },
    28	            "message_state": { "enum": ["INCOMPLETE", "DEAD_LETTERED"] },
    29	            "missing_fields": { "type": "array", "items": { "type": "string" } }
    30	          },
    31	          "required": ["kind", "raw_message_key", "message_state"],
    32	          "additionalProperties": false
    33	        }
    34	      ]
    35	    },
    36	    "job_blocks": {
    37	      "description": "Required (may be empty) for event subjects; absent for message notices.",
    38	      "type": ["array", "null"],
    39	      "items": {
    40	        "type": "object",
    41	        "properties": {
    42	          "logical_id": { "$ref": "latjob.schema.json#/properties/logical_id" },
    43	          "revision_fingerprint_sha256": { "$ref": "common.defs.json#/$defs/sha256" },
    44	          "finality": { "$ref": "common.defs.json#/$defs/revisionFinality" },
    45	          "latest_outcome": {
    46	            "oneOf": [ { "$ref": "common.defs.json#/$defs/attemptOutcome" }, { "type": "null" } ]
    47	          },
    48	          "revision_status": { "$ref": "common.defs.json#/$defs/revisionStatus" },
    49	          "superseded_by": {
    50	            "oneOf": [ { "$ref": "common.defs.json#/$defs/sha256" }, { "type": "null" } ]
    51	          },
    52	          "result_ref": { "type": ["string", "null"] },
    53	          "trials_context": {
    54	            "type": "object",
    55	            "properties": {
    56	              "windows_searched": { "type": "integer", "minimum": 1 },
    57	              "profiles_searched": { "type": "integer", "minimum": 1 },
    58	              "note": { "type": "string" }
    59	            },
    60	            "required": ["windows_searched", "profiles_searched"],
    61	            "additionalProperties": false
    62	          }
    63	        },
    64	        "required": ["logical_id", "revision_fingerprint_sha256", "finality",
    65	                     "latest_outcome", "revision_status", "trials_context"],
    66	        "additionalProperties": false
    67	      }
    68	    },
    69	    "data_horizon_utc": { "type": ["string", "null"], "format": "date-time" },
    70	    "regeneration": {
    71	      "type": "object",
    72	      "properties": {
    73	        "input_sha256s": { "type": "array", "items": { "$ref": "common.defs.json#/$defs/sha256" } },
    74	        "pipeline_version": { "type": "string" },
    75	        "analysis_manifest_versions": { "type": "array", "items": { "type": "string" } }
    76	      },
    77	      "required": ["input_sha256s", "pipeline_version"],
    78	      "additionalProperties": false
    79	    },
    80	    "render_refs": {
    81	      "type": ["object", "null"],
    82	      "properties": {
    83	        "html": { "type": ["string", "null"] },
    84	        "pdf": { "type": ["string", "null"] }
    85	      },
    86	      "additionalProperties": false
    87	    }
    88	  },
    89	  "required": ["schema_version", "report_id", "generated_utc", "subject", "regeneration"],
    90	  "allOf": [
    91	    {
    92	      "if": { "properties": { "subject": { "properties": { "kind": { "const": "event" } } } } },
    93	      "then": {
    94	        "properties": {
    95	          "job_blocks": { "type": "array" },
    96	          "data_horizon_utc": { "type": "string" }
    97	        },
    98	        "required": ["job_blocks", "data_horizon_utc"]
    99	      }
   100	    },
   101	    {
   102	      "if": { "properties": { "subject": { "properties": { "kind": { "const": "event" } } } } },
   103	      "then": {
   104	        "properties": {
   105	          "regeneration": { "required": ["input_sha256s", "pipeline_version", "analysis_manifest_versions"] }
   106	        }
   107	      }
   108	    },
   109	    {
   110	      "comment": "SUPERSEDED job blocks must name their successor (M1a audit finding 5).",
   111	      "if": {
   112	        "properties": {
   113	          "job_blocks": {
   114	            "type": "array",
   115	            "contains": { "properties": { "revision_status": { "const": "SUPERSEDED" },
   116	                                          "superseded_by": { "type": "null" } },
   117	                          "required": ["revision_status"] }
   118	          }
   119	        },
   120	        "required": ["job_blocks"]
   121	      },
   122	      "then": false
   123	    },
   124	    {
   125	      "if": { "properties": { "subject": { "properties": { "kind": { "const": "message_notice" } } } } },
   126	      "then": { "properties": { "job_blocks": { "type": "null" } } }
   127	    }
   128	  ],
   129	  "additionalProperties": false
   130	}
     1	{
     2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
     3	  "$id": "https://rubinlat.local/schemas/v1/result.schema.json",
     4	  "title": "Result v1 - per-attempt analysis product",
     5	  "description": "Fail-closed with the N3 refinement: target normalization at its non-negative lower bound is the EXPECTED null (-> UL path, target_norm_at_lower_bound=true); nuisance/diffuse at bounds or non-convergence -> the attempt outcome is FAILED and no Result claiming SUCCESS may carry them.",
     6	  "type": "object",
     7	  "properties": {
     8	    "schema_version": { "const": "1" },
     9	    "attempt_id": { "$ref": "common.defs.json#/$defs/uuid" },
    10	    "logical_id": { "$ref": "latjob.schema.json#/properties/logical_id" },
    11	    "revision_fingerprint_sha256": { "$ref": "common.defs.json#/$defs/sha256" },
    12	    "outcome": { "$ref": "common.defs.json#/$defs/attemptOutcome" },
    13	    "data_horizon": {
    14	      "type": "object",
    15	      "properties": {
    16	        "ft1_last_event_met": { "type": "number" },
    17	        "ft2_last_met": { "type": "number" },
    18	        "snapshot_utc": { "type": "string", "format": "date-time" }
    19	      },
    20	      "required": ["ft1_last_event_met", "ft2_last_met", "snapshot_utc"],
    21	      "additionalProperties": false
    22	    },
    23	    "exposure_s": { "type": ["number", "null"], "minimum": 0 },
    24	    "likelihood": {
    25	      "type": ["object", "null"],
    26	      "properties": {
    27	        "ts": { "type": "number" },
    28	        "index": { "type": ["number", "null"] },
    29	        "index_err": { "type": ["number", "null"] },
    30	        "flux": {
    31	          "type": ["object", "null"],
    32	          "properties": {
    33	            "value": { "type": "number" },
    34	            "err_lo": { "type": ["number", "null"] },
    35	            "err_hi": { "type": ["number", "null"] },
    36	            "units": { "type": "string" }
    37	          },
    38	          "required": ["value", "units"],
    39	          "additionalProperties": false
    40	        },
    41	        "upper_limit": {
    42	          "type": ["object", "null"],
    43	          "properties": {
    44	            "value": { "type": "number" },
    45	            "cl": { "type": "number", "exclusiveMinimum": 0, "exclusiveMaximum": 1 },
    46	            "method": { "type": "string" },
    47	            "units": { "type": "string" }
    48	          },
    49	          "required": ["value", "cl", "method", "units"],
    50	          "additionalProperties": false
    51	        },
    52	        "npred": { "type": ["number", "null"] },
    53	        "convergence": {
    54	          "type": "object",
    55	          "properties": {
    56	            "converged": { "type": "boolean" },
    57	            "target_norm_at_lower_bound": {
    58	              "type": "boolean",
    59	              "description": "true = expected null boundary (UL path), NOT a failure (N3)"
    60	            },
    61	            "nuisance_params_at_bound": { "type": "array", "items": { "type": "string" } },
    62	            "residuals_ok": { "type": "boolean" }
    63	          },
    64	          "required": ["converged", "target_norm_at_lower_bound", "nuisance_params_at_bound", "residuals_ok"],
    65	          "additionalProperties": false
    66	        },
    67	        "competing_source_test": {
    68	          "type": ["object", "null"],
    69	          "properties": {
    70	            "ran": { "type": "boolean" },
    71	            "freed_sources": { "type": "array", "items": { "type": "string" } },
    72	            "seed_beats_known": { "type": ["boolean", "null"] },
    73	            "delta_ts_vs_known": { "type": ["number", "null"] }
    74	          },
    75	          "required": ["ran"],
    76	          "additionalProperties": false
    77	        }
    78	      },
    79	      "required": ["ts", "convergence"],
    80	      "additionalProperties": false
    81	    },
    82	    "tsmap_ref": { "type": ["string", "null"] },
    83	    "photons": {
    84	      "type": ["array", "null"],
    85	      "items": {
    86	        "type": "object",
    87	        "properties": {
    88	          "met_s": { "type": "number" },
    89	          "energy_mev": { "type": "number" },
    90	          "ra_deg": { "type": "number" },
    91	          "dec_deg": { "type": "number" },
    92	          "sep_deg": { "type": "number" },
    93	          "src_prob": { "type": ["number", "null"] }
    94	        },
    95	        "required": ["met_s", "energy_mev", "ra_deg", "dec_deg", "sep_deg"],
    96	        "additionalProperties": false
    97	      }
    98	    },
    99	    "multiplet": {
   100	      "type": ["object", "null"],
   101	      "description": "Reserved for M2b; contract frozen by the M2a pre-registration doc."
   102	    },
   103	    "sun_moon_check": {
   104	      "type": ["object", "null"],
   105	      "properties": {
   106	        "sun_sep_deg_min": { "type": "number" },
   107	        "moon_sep_deg_min": { "type": "number" },
   108	        "contaminated": { "type": "boolean" }
   109	      },
   110	      "required": ["contaminated"],
   111	      "additionalProperties": false
   112	    }
   113	  },
   114	  "required": ["schema_version", "attempt_id", "logical_id", "revision_fingerprint_sha256",
   115	               "outcome", "data_horizon"],
   116	  "allOf": [
   117	    {
   118	      "if": { "properties": { "outcome": { "const": "SUCCESS" } } },
   119	      "then": {
   120	        "required": ["likelihood", "exposure_s"],
   121	        "properties": {
   122	          "likelihood": {
   123	            "type": "object",
   124	            "properties": {
   125	              "convergence": {
   126	                "properties": {
   127	                  "converged": { "const": true },
   128	                  "nuisance_params_at_bound": { "maxItems": 0 },
   129	                  "residuals_ok": { "const": true }
   130	                }
   131	              }
   132	            }
   133	          }
   134	        }
   135	      }
   136	    },
   137	    {
   138	      "if": {
   139	        "properties": {
   140	          "outcome": { "const": "SUCCESS" },
   141	          "likelihood": {
   142	            "type": "object",
   143	            "properties": {
   144	              "convergence": {
   145	                "properties": { "target_norm_at_lower_bound": { "const": true } },
   146	                "required": ["target_norm_at_lower_bound"]
   147	              }
   148	            },
   149	            "required": ["convergence"]
   150	          }
   151	        },
   152	        "required": ["likelihood"]
   153	      },
   154	      "then": {
   155	        "properties": {
   156	          "likelihood": {
   157	            "properties": { "upper_limit": { "type": "object" } },
   158	            "required": ["upper_limit"]
   159	          }
   160	        }
   161	      }
   162	    },
   163	    {
   164	      "if": { "properties": { "outcome": { "const": "NO_EXPOSURE" } } },
   165	      "then": { "properties": { "likelihood": { "type": "null" }, "exposure_s": { "const": 0 } } }
   166	    }
   167	  ],
   168	  "additionalProperties": false
   169	}

exec
/bin/zsh -lc 'nl -ba code/tests/test_store_scheduler.py; nl -ba code/tests/test_vertical_slice.py; nl -ba code/tests/test_schemas.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1a store + scheduler suite, rewritten to the hardened API (audit run 1).
     2	Includes the adversarial tests codex demanded: real lease-reclaim after a
     3	killed worker, two-process depth-cap race, per-job revision isolation."""
     4	import multiprocessing as mp
     5	import sys
     6	from pathlib import Path
     7	
     8	import pytest
     9	
    10	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    11	from rubinlat import identity, scheduler  # noqa: E402
    12	from rubinlat.store import Backpressure, IntegrityError, Store  # noqa: E402
    13	
    14	EXEC_INPUT = {
    15	    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    16	    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    17	    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    18	    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
    19	    "catalog_versions": {"4fgl": "DR4"},
    20	}
    21	
    22	
    23	def _event_doc(dia="31004", ep=0, key=None):
    24	    key = key or identity.kafka_key("lasair", "topic_a", 0, 100)
    25	    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": ep},
    26	            "provenance": {"raw_message_key": key, "received_utc": "2026-07-18T00:00:00.000Z",
    27	                           "admitting_policy_version": "2026.07.a"},
    28	            "eligibility": {"ra_deg": 154.773, "dec_deg": 46.453,
    29	                            "epoch": {"mjd_tai": 61230.0, "utc_iso": "2026-07-18T00:00:00.000Z",
    30	                                      "met_s": 800000000.0}},
    31	            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61230.0, "revision": 0}}
    32	
    33	
    34	@pytest.fixture
    35	def st(tmp_path):
    36	    s = Store(str(tmp_path / "rubinlat.db"), queue_depth_cap=5, retry_limit=3)
    37	    yield s
    38	    s.close()
    39	
    40	
    41	def _promote(s, dia="31004", ep=0, partition=0, offset=100):
    42	    key = identity.kafka_key("lasair", "topic_a", partition, offset)
    43	    r = s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "2026.07.a", None)
    44	    s.promote(r.key_str, _event_doc(dia, ep, key), "2026-07-18T00:00:05.000Z")
    45	    return r.key_str
    46	
    47	
    48	# --- ingest / promotion / quarantine ------------------------------------------
    49	
    50	def test_eligible_ingest_is_received_not_promoted(st):
    51	    key = identity.kafka_key("lasair", "t", 0, 1)
    52	    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    53	    assert r.state == "RECEIVED"  # PROMOTED only after a verified link (M1a #1)
    54	
    55	
    56	def test_ingest_idempotent(st):
    57	    key = identity.kafka_key("lasair", "t", 0, 1)
    58	    r1 = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    59	    r2 = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    60	    assert not r1.duplicate and r2.duplicate
    61	
    62	
    63	def test_same_offset_different_partition_distinct(st):
    64	    a = _promote(st, dia="A", partition=0, offset=500)
    65	    b = _promote(st, dia="B", partition=1, offset=500)
    66	    assert a != b
    67	    assert st.db.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 2
    68	
    69	
    70	def test_promotion_rejects_provenance_mismatch(st):
    71	    """M1a #1: event provenance must reference THIS message."""
    72	    key = identity.kafka_key("lasair", "t", 0, 1)
    73	    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    74	    other = identity.kafka_key("lasair", "t", 9, 9)
    75	    with pytest.raises(IntegrityError):
    76	        st.promote(r.key_str, _event_doc(key=other), "2026-07-18T00:00:05.000Z")
    77	
    78	
    79	def test_incomplete_cannot_be_promoted(st):
    80	    key = identity.kafka_key("lasair", "t", 0, 2)
    81	    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", ["diaObjectId"])
    82	    assert r.state == "INCOMPLETE"
    83	    with pytest.raises(IntegrityError):
    84	        st.promote(r.key_str, _event_doc(key=key), "2026-07-18T00:00:05.000Z")
    85	
    86	
    87	def test_dead_letter_then_no_promote(st):
    88	    key = identity.kafka_key("lasair", "t", 0, 3)
    89	    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", ["ra_deg"],
    90	                      "2026-07-19T00:00:00.000Z")
    91	    assert st.bump_enrichment(r.key_str) == 1
    92	    st.dead_letter(r.key_str, "timeout")
    93	    assert st.message_state(r.key_str) == "DEAD_LETTERED"
    94	
    95	
    96	def test_object_log_is_receipt_ordered(st):
    97	    _promote(st, dia="OBJ", offset=1)
    98	    log = st.object_log("OBJ")
    99	    assert len(log) == 1 and log[0][3] == "PROMOTED"
   100	
   101	
   102	# --- jobs require events; per-job revision isolation --------------------------
   103	
   104	def test_job_requires_event(st):
   105	    """M1a #1: no job without a promoted event."""
   106	    with pytest.raises(IntegrityError):
   107	        st.ensure_job("ghost", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   108	
   109	
   110	def test_identical_input_distinct_jobs_no_collision(st):
   111	    """M1a #2: same execution input on two jobs must NOT collapse."""
   112	    _promote(st, dia="A", offset=1); _promote(st, dia="B", offset=2)
   113	    la = st.ensure_job("A", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   114	    lb = st.ensure_job("B", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   115	    fa, ca = st.add_revision(la, dict(EXEC_INPUT))
   116	    fb, cb = st.add_revision(lb, dict(EXEC_INPUT))
   117	    assert ca and cb and fa == fb           # same content -> same fingerprint
   118	    assert st.revision(la, fa)["status"] == "ACTIVE"  # but each job has its own row
   119	    assert st.revision(lb, fb)["status"] == "ACTIVE"
   120	
   121	
   122	def test_input_change_supersedes_active_and_exhausted(st):
   123	    """M1a #5: supersession covers EXHAUSTED, not just ACTIVE."""
   124	    _promote(st)
   125	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   126	    fp1, _ = st.add_revision(lid, dict(EXEC_INPUT))
   127	    for _ in range(3):  # exhaust fp1
   128	        aid = st.new_attempt(lid, fp1)
   129	        st.run_and_finish(aid, "FAILED")
   130	    assert st.revision(lid, fp1)["status"] == "EXHAUSTED"
   131	    changed = dict(EXEC_INPUT); changed["t_ref_revision"] = 1
   132	    fp2, created = st.add_revision(lid, changed)
   133	    assert created
   134	    assert st.revision(lid, fp1)["status"] == "SUPERSEDED"
   135	    assert st.revision(lid, fp1)["superseded_by"] == fp2
   136	
   137	
   138	# --- attempts: claim/lease, retries, exhaustion, backpressure -----------------
   139	
   140	def test_finish_requires_claim(st):
   141	    _promote(st)
   142	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   143	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
   144	    aid = st.new_attempt(lid, fp)
   145	    with pytest.raises(IntegrityError):
   146	        st.finish_attempt(aid, "SUCCESS")  # not claimed -> not RUNNING
   147	
   148	
   149	def test_lease_reclaim_after_killed_worker(st):
   150	    """M1a #7: a worker that dies mid-attempt (lease lapses) is reclaimed."""
   151	    _promote(st)
   152	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   153	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
   154	    st.new_attempt(lid, fp)
   155	    claimed = st.claim_attempt("worker-1", "2026-07-18T00:00:00.000Z",
   156	                               "2026-07-18T00:05:00.000Z")
   157	    assert claimed is not None
   158	    # worker-1 "dies": never finishes. Later, lease has expired:
   159	    n = st.requeue_stale("2026-07-18T00:06:00.000Z")
   160	    assert n == 1
   161	    reclaimed = st.claim_attempt("worker-2", "2026-07-18T00:06:01.000Z",
   162	                                 "2026-07-18T00:11:00.000Z")
   163	    assert reclaimed == claimed  # SAME attempt, now on worker-2
   164	
   165	
   166	def test_exhaustion_at_revision_level(st):
   167	    _promote(st)
   168	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   169	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
   170	    for _ in range(3):
   171	        st.run_and_finish(st.new_attempt(lid, fp), "FAILED")
   172	    assert st.revision(lid, fp)["status"] == "EXHAUSTED"
   173	    with pytest.raises(IntegrityError):
   174	        st.new_attempt(lid, fp)
   175	
   176	
   177	def test_backpressure_at_cap(st):
   178	    _promote(st)
   179	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   180	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
   181	    for _ in range(5):
   182	        st.new_attempt(lid, fp)
   183	    with pytest.raises(Backpressure):
   184	        st.new_attempt(lid, fp)
   185	
   186	
   187	# --- kill/restart durability (reopen SAME db) ---------------------------------
   188	
   189	def test_kill_restart_no_loss(tmp_path):
   190	    path = str(tmp_path / "rubinlat.db")
   191	    s = Store(path)
   192	    key = identity.kafka_key("lasair", "t", 0, 1)
   193	    r = s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
   194	    s.promote(r.key_str, _event_doc(key=key), "2026-07-18T00:00:05.000Z")
   195	    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   196	    fp, _ = s.add_revision(lid, dict(EXEC_INPUT))
   197	    aid = s.new_attempt(lid, fp)
   198	    s.claim_attempt("w1", "2026-07-18T00:00:06.000Z", "2026-07-18T00:05:00.000Z")
   199	    del s  # abrupt drop, no clean shutdown call to attempts
   200	
   201	    s2 = Store(path)  # restart
   202	    assert s2.message_state(r.key_str) == "PROMOTED"
   203	    assert s2.has_event("31004", 0)
   204	    assert s2.revision(lid, fp)["status"] == "ACTIVE"
   205	    n = s2.requeue_stale("2026-07-18T00:06:00.000Z")  # reclaim the dead worker's lease
   206	    assert n == 1
   207	    atts = s2.attempts_for(lid, fp)
   208	    assert len(atts) == 1 and atts[0][0] == aid  # same attempt, no dup
   209	    s2.close()
   210	
   211	
   212	# --- concurrent depth-cap race (two processes) --------------------------------
   213	
   214	def _racer(path, lid, fp, barrier_file):
   215	    s = Store(path, queue_depth_cap=1)
   216	    try:
   217	        s.new_attempt(lid, fp)
   218	        Path(barrier_file).write_text(Path(barrier_file).read_text() + "OK\n")
   219	    except Backpressure:
   220	        Path(barrier_file).write_text(Path(barrier_file).read_text() + "BP\n")
   221	    finally:
   222	        s.close()
   223	
   224	
   225	def test_two_process_cap_race(tmp_path):
   226	    """M1a #7: transactional capacity — two processes, cap=1, exactly one wins."""
   227	    path = str(tmp_path / "race.db")
   228	    s = Store(path, queue_depth_cap=1)
   229	    key = identity.kafka_key("lasair", "t", 0, 1)
   230	    r = s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
   231	    s.promote(r.key_str, _event_doc(key=key), "2026-07-18T00:00:05.000Z")
   232	    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   233	    fp, _ = s.add_revision(lid, dict(EXEC_INPUT))
   234	    s.close()
   235	    barrier = tmp_path / "barrier.txt"; barrier.write_text("")
   236	    ctx = mp.get_context("spawn")
   237	    ps = [ctx.Process(target=_racer, args=(path, lid, fp, str(barrier))) for _ in range(2)]
   238	    for p in ps: p.start()
   239	    for p in ps: p.join(timeout=30)
   240	    result = barrier.read_text()
   241	    assert result.count("OK") == 1 and result.count("BP") == 1
   242	
   243	
   244	# --- scheduler decisions / fail-closed exposure -------------------------------
   245	
   246	W_STOP = 809092000.0
   247	
   248	
   249	def test_wait_until_both_horizons():
   250	    h = scheduler.Horizons(W_STOP - 10, W_STOP + 10)
   251	    assert scheduler.decide(W_STOP, h, None) is scheduler.Decision.WAIT_DATA
   252	
   253	
   254	def test_none_exposure_waits_not_runs():
   255	    """M1a #8: fail closed — no run until exposure is computed."""
   256	    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
   257	    assert scheduler.decide(W_STOP, h, None) is scheduler.Decision.WAIT_EXPOSURE
   258	
   259	
   260	def test_nan_exposure_raises():
   261	    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
   262	    with pytest.raises(ValueError):
   263	        scheduler.decide(W_STOP, h, float("nan"))
   264	    with pytest.raises(ValueError):
   265	        scheduler.decide(W_STOP, h, -5.0)
   266	
   267	
   268	def test_provisional_before_watermark_final_after():
   269	    h = scheduler.Horizons(W_STOP + 100.0, W_STOP + 100.0)
   270	    assert scheduler.decide(W_STOP, h, 1000.0) is scheduler.Decision.RUN_PROVISIONAL
   271	    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
   272	    assert scheduler.decide(W_STOP, h, 1000.0) is scheduler.Decision.RUN_FINAL
   273	
   274	
   275	def test_no_exposure_reported():
   276	    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
   277	    assert scheduler.decide(W_STOP, h, 0.0) is scheduler.Decision.NO_EXPOSURE
   278	
   279	
   280	def test_sn_ladder_fake_clock():
   281	    t_ref = 800000000.0
   282	    clock = scheduler.FakeClock(t_ref)
   283	    start, stop = scheduler.resolve_window_met("SN_W2", t_ref)
   284	    assert (stop - start) == 60 * 86400.0
   285	    h = scheduler.Horizons(clock.now_met(), clock.now_met())
   286	    assert scheduler.decide(stop, h, None) is scheduler.Decision.WAIT_DATA
   287	    clock.advance(90 * 86400.0 + scheduler.T_SETTLE_S + 1)
   288	    h = scheduler.Horizons(clock.now_met(), clock.now_met())
   289	    assert scheduler.decide(stop, h, 500.0) is scheduler.Decision.RUN_FINAL
   290	
   291	
   292	def test_slot_stable_boundaries_move():
   293	    s0 = scheduler.resolve_window_met("SN_W1", 800000000.0)
   294	    s1 = scheduler.resolve_window_met("SN_W1", 800086400.0)
   295	    assert s0 != s1
     1	"""M1a exit criterion: end-to-end vertical slice on a REAL recorded fixture,
     2	rewritten to the hardened API (audit run 1). fixture -> RawMessage -> verified
     3	promotion -> AlertEvent -> job/revision -> scheduled under a FakeClock with
     4	mirror-derived horizons -> claimed attempt -> stub analysis -> schema-valid
     5	LATJob + Result + Report. Every artifact validated against its contract."""
     6	import json
     7	import sys
     8	import uuid as uuid_mod
     9	from pathlib import Path
    10	
    11	import numpy as np
    12	import pytest
    13	from astropy.io import fits
    14	
    15	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    16	from rubinlat import identity, ingest, schemas, scheduler, timescale  # noqa: E402
    17	from rubinlat.mirror import Mirror  # noqa: E402
    18	from rubinlat.store import Store  # noqa: E402
    19	
    20	FIXTURES = Path(__file__).resolve().parent / "fixtures"
    21	
    22	
    23	def _load(name):
    24	    return json.loads((FIXTURES / name).read_text())
    25	
    26	
    27	def _bintable(name, col, vals):
    28	    hdu = fits.BinTableHDU.from_columns(
    29	        [fits.Column(name=col, format="D", array=np.array(vals))])
    30	    hdu.name = name
    31	    return hdu
    32	
    33	
    34	def _mirror_with_horizon(tmp_path, horizon_met):
    35	    mir = Mirror(tmp_path / "mirror")
    36	    tag = int(horizon_met)
    37	    ft1 = tmp_path / f"ft1_{tag}.fits"; ft2 = tmp_path / f"ft2_{tag}.fits"
    38	    fits.HDUList([fits.PrimaryHDU(), _bintable("EVENTS", "TIME",
    39	                 [horizon_met - 500.0, horizon_met])]).writeto(ft1)
    40	    fits.HDUList([fits.PrimaryHDU(), _bintable("SC_DATA", "STOP",
    41	                 [horizon_met - 30.0, horizon_met])]).writeto(ft2)
    42	    mir.sync_file("ft1.fits", lambda n: ft1.read_bytes())
    43	    mir.sync_file("ft2.fits", lambda n: ft2.read_bytes())
    44	    return mir
    45	
    46	
    47	def test_vertical_slice_real_packet(tmp_path):
    48	    packet = _load("rubin_alert_sample_v11_1.json")
    49	    st = Store(str(tmp_path / "db.sqlite"))
    50	
    51	    # level 0: RawMessage (RECEIVED)
    52	    key = identity.kafka_key("lasair-lsst", "lasair_vchandSNe", 2, 42)
    53	    elig, missing = ingest.extract_eligibility(packet)
    54	    assert elig is not None and missing == []
    55	    r = st.ingest_raw(key, "f" * 64, "2026-07-18T10:00:00.000Z",
    56	                      "sn_candidates", "2026.07.a", None)
    57	    assert r.state == "RECEIVED"
    58	
    59	    # level 1: AlertEvent, schema-validated, then verified promotion
    60	    event = ingest.alert_event(packet, key, "2026-07-18T10:00:00.000Z",
    61	                               "2026.07.a", "SN", episode_id=0)
    62	    schemas.validate("alertevent.schema", event)
    63	    st.promote(r.key_str, event, "2026-07-18T10:00:05.000Z")
    64	    assert st.message_state(r.key_str) == "PROMOTED"
    65	
    66	    # levels 2-3: job + revision; scheduled under a FakeClock w/ mirror horizons
    67	    t_ref_met = timescale.met_from_time(
    68	        timescale.time_from_mjd_tai(event["t_ref"]["value_mjd_tai"]))
    69	    w_start, w_stop = scheduler.resolve_window_met("SN_W1", t_ref_met)
    70	    clock = scheduler.FakeClock(t_ref_met)
    71	    mir_early = _mirror_with_horizon(tmp_path, clock.now_met())  # nothing yet
    72	
    73	    lid = st.ensure_job(event["identity"]["diaObjectId"], 0, "SN",
    74	                        "PROFILE_SN-r1", "SN_W1")
    75	    exec_input = {
    76	        "seed_ra_deg": event["eligibility"]["ra_deg"],
    77	        "seed_dec_deg": event["eligibility"]["dec_deg"],
    78	        "t_ref_value_mjd_tai": event["t_ref"]["value_mjd_tai"], "t_ref_revision": 0,
    79	        "window_start_met": w_start, "window_stop_met": w_stop,
    80	        "data_snapshot_sha256": mir_early.snapshot_sha256(),
    81	        "analysis_manifest_version": "PROFILE_SN-r1/1",
    82	        "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07",
    83	                             "iso": "iso_P8R3_SOURCE_V3_v1"},
    84	    }
    85	    fp, created = st.add_revision(lid, exec_input)
    86	    assert created
    87	
    88	    # early: horizons behind window end -> WAIT_DATA
    89	    h0 = scheduler.Horizons(clock.now_met(), clock.now_met())
    90	    assert scheduler.decide(w_stop, h0, None) is scheduler.Decision.WAIT_DATA
    91	
    92	    # advance the fake clock past window end + settle; refresh mirror to that horizon
    93	    clock.advance(365 * 86400.0 + scheduler.T_SETTLE_S + 1)
    94	    mir = _mirror_with_horizon(tmp_path, clock.now_met())
    95	    h = scheduler.Horizons(Mirror.ft1_horizon_met(mir.path_for("ft1.fits")),
    96	                           Mirror.ft2_horizon_met(mir.path_for("ft2.fits")))
    97	    # data present, exposure not yet computed -> WAIT_EXPOSURE (fail-closed)
    98	    assert scheduler.decide(w_stop, h, None) is scheduler.Decision.WAIT_EXPOSURE
    99	    # exposure computed -> RUN_FINAL
   100	    assert scheduler.decide(w_stop, h, 120000.0) is scheduler.Decision.RUN_FINAL
   101	    st.set_finality(lid, fp, "FINAL")
   102	
   103	    # level 4: claim -> stub analysis -> Result -> finish
   104	    aid = st.new_attempt(lid, fp)
   105	    claimed = st.claim_attempt("worker-1", "2026-07-18T10:01:00.000Z",
   106	                               "2026-07-18T10:11:00.000Z")
   107	    assert claimed == aid
   108	    result = {
   109	        "schema_version": "1", "attempt_id": aid,
   110	        "logical_id": {"event": event["identity"], "channel": "SN",
   111	                       "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
   112	        "revision_fingerprint_sha256": fp, "outcome": "SUCCESS",
   113	        "data_horizon": {"ft1_last_event_met": h.ft1_last_event_met,
   114	                         "ft2_last_met": h.ft2_last_met,
   115	                         "snapshot_utc": "2026-07-18T10:01:00.000Z"},
   116	        "exposure_s": 120000.0,
   117	        "likelihood": {"ts": 0.4, "index": None, "index_err": None, "flux": None,
   118	                       "upper_limit": {"value": 3.1e-10, "cl": 0.95,
   119	                                       "method": "profile", "units": "erg cm-2 s-1"},
   120	                       "npred": 0.2,
   121	                       "convergence": {"converged": True, "target_norm_at_lower_bound": True,
   122	                                       "nuisance_params_at_bound": [], "residuals_ok": True},
   123	                       "competing_source_test": {"ran": False}},
   124	    }
   125	    schemas.validate("result.schema", result)
   126	    st.finish_attempt(aid, "SUCCESS", "2026-07-18T10:02:00.000Z")
   127	
   128	    # LATJob artifact — the slice now DOES validate a LATJob (audit finding 2)
   129	    latjob = {"schema_version": "1", "logical_id": result["logical_id"],
   130	              "revisions": [{"fingerprint_sha256": fp, "execution_input": exec_input,
   131	                             "status": "ACTIVE", "finality": "FINAL", "superseded_by": None,
   132	                             "attempts": [{"attempt_id": aid, "lifecycle": "DONE",
   133	                                           "outcome": "SUCCESS", "started_utc": None,
   134	                                           "ended_utc": None, "error": None}]}]}
   135	    schemas.validate("latjob.schema", latjob)
   136	    # the LATJob fingerprint MUST equal the recomputed fingerprint (finding 2)
   137	    assert latjob["revisions"][0]["fingerprint_sha256"] == \
   138	        identity.revision_fingerprint(exec_input)
   139	
   140	    # Report
   141	    report = {
   142	        "schema_version": "1", "report_id": str(uuid_mod.uuid4()),
   143	        "generated_utc": "2026-07-18T10:02:00.000Z",
   144	        "subject": {"kind": "event", "event": event["identity"], "channel": "SN"},
   145	        "job_blocks": [{"logical_id": result["logical_id"],
   146	                        "revision_fingerprint_sha256": fp, "finality": "FINAL",
   147	                        "latest_outcome": "SUCCESS", "revision_status": "ACTIVE",
   148	                        "superseded_by": None, "result_ref": "results/slice.json",
   149	                        "trials_context": {"windows_searched": 1, "profiles_searched": 1}}],
   150	        "data_horizon_utc": "2026-07-18T10:01:00.000Z",
   151	        "regeneration": {"input_sha256s": [mir.snapshot_sha256()],
   152	                         "pipeline_version": "0.1.0.dev0",
   153	                         "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
   154	    }
   155	    schemas.validate("report.schema", report)
   156	    st.close()
   157	
   158	
   159	def test_vertical_slice_incomplete_path(tmp_path):
   160	    """A packet stripped of object id -> INCOMPLETE message + message notice,
   161	    never an event (audit runs 5-6)."""
   162	    packet = _load("rubin_alert_sample_v11_1.json")
   163	    broken = json.loads(json.dumps(packet))
   164	    broken.get("diaSource", {}).pop("diaObjectId", None)
   165	    broken.pop("diaObject", None)
   166	    elig, missing = ingest.extract_eligibility(broken)
   167	    assert elig is None and "diaObjectId" in missing
   168	
   169	    st = Store(str(tmp_path / "db.sqlite"))
   170	    key = identity.kafka_key("lasair-lsst", "lasair_vchandSNe", 2, 43)
   171	    r = st.ingest_raw(key, "e" * 64, "2026-07-18T10:00:00.000Z", "sn_candidates",
   172	                      "2026.07.a", missing, "2026-07-19T10:00:00.000Z")
   173	    assert r.state == "INCOMPLETE"
   174	    with pytest.raises(Exception):
   175	        st.promote(r.key_str, ingest.alert_event(packet, key, "2026-07-18T10:00:00.000Z",
   176	                   "2026.07.a", "SN", 0), "2026-07-18T10:00:05.000Z")
   177	
   178	    notice = {"schema_version": "1", "report_id": str(uuid_mod.uuid4()),
   179	              "generated_utc": "2026-07-18T10:05:00.000Z",
   180	              "subject": {"kind": "message_notice", "raw_message_key": key,
   181	                          "message_state": "INCOMPLETE", "missing_fields": missing},
   182	              "job_blocks": None,
   183	              "regeneration": {"input_sha256s": [], "pipeline_version": "0.1.0.dev0"}}
   184	    schemas.validate("report.schema", notice)
   185	    st.close()
   186	
   187	
   188	def test_nulled_fixture_still_eligible():
   189	    """Optionality applies to NON-eligibility fields only (F7 vs N4)."""
   190	    packet = _load("rubin_alert_sample_v11_1_nulled.json")
   191	    elig, missing = ingest.extract_eligibility(packet)
   192	    assert elig is not None and missing == []
     1	"""Schema validation suite (M1a). Rejection cases are audit regressions:
     2	each encodes a finding from M0 (runs 3-8) or M1a (run 1) as a machine check.
     3	Timestamps are RFC-3339 (Z suffix) — the format checker is now enforced (M1a #6).
     4	"""
     5	import copy
     6	import sys
     7	from pathlib import Path
     8	
     9	import pytest
    10	
    11	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    12	from rubinlat import schemas  # noqa: E402
    13	
    14	KAFKA_KEY = {"transport": "kafka", "source": "lasair-lsst", "topic": "lasair_vchandFastOrphans",
    15	             "partition": 3, "offset": 918273}
    16	EVENT_REF = {"diaObjectId": "3100448899001", "episodeId": 0}
    17	TRIPLE = {"mjd_tai": 61234.5, "utc_iso": "2026-07-17T11:59:18.000Z", "met_s": 806932795.0}
    18	
    19	RAWMSG_OK = {
    20	    "schema_version": "1", "key": KAFKA_KEY,
    21	    "received_utc": "2026-07-17T12:00:01.000Z", "payload_sha256": "a" * 64,
    22	    "admitting_filter": {"filter_name": "fast_orphans", "policy_version": "2026.07.a"},
    23	    "state": "PROMOTED",
    24	    "promotion": {"event": EVENT_REF, "promoted_utc": "2026-07-17T12:00:02.000Z"},
    25	}
    26	ALERT_OK = {
    27	    "schema_version": "1", "identity": EVENT_REF,
    28	    "provenance": {"raw_message_key": KAFKA_KEY, "received_utc": "2026-07-17T12:00:01.000Z",
    29	                   "admitting_policy_version": "2026.07.a"},
    30	    "eligibility": {"ra_deg": 154.773, "dec_deg": 46.453, "epoch": TRIPLE},
    31	    "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61230.0, "revision": 0},
    32	}
    33	EXEC_INPUT = {
    34	    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    35	    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    36	    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    37	    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
    38	    "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07"},
    39	}
    40	JOB_OK = {
    41	    "schema_version": "1",
    42	    "logical_id": {"event": EVENT_REF, "channel": "SN",
    43	                   "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
    44	    "revisions": [{
    45	        "fingerprint_sha256": "c" * 64, "execution_input": EXEC_INPUT,
    46	        "status": "ACTIVE", "finality": "PROVISIONAL", "superseded_by": None,
    47	        "attempts": [{"attempt_id": "12345678-1234-1234-1234-123456789abc",
    48	                      "lifecycle": "DONE", "outcome": "SUCCESS",
    49	                      "started_utc": None, "ended_utc": None, "error": None}],
    50	    }],
    51	}
    52	RESULT_OK = {
    53	    "schema_version": "1", "attempt_id": "12345678-1234-1234-1234-123456789abc",
    54	    "logical_id": JOB_OK["logical_id"], "revision_fingerprint_sha256": "c" * 64,
    55	    "outcome": "SUCCESS",
    56	    "data_horizon": {"ft1_last_event_met": 809100000.0, "ft2_last_met": 809101000.0,
    57	                     "snapshot_utc": "2026-07-17T12:00:00.000Z"},
    58	    "exposure_s": 250000.0,
    59	    "likelihood": {"ts": 33.0, "index": -2.17, "index_err": 0.23, "flux": None,
    60	                   "upper_limit": None, "npred": 12.0,
    61	                   "convergence": {"converged": True, "target_norm_at_lower_bound": False,
    62	                                   "nuisance_params_at_bound": [], "residuals_ok": True},
    63	                   "competing_source_test": {"ran": True, "freed_sources": ["4FGL J1010.8+4632"],
    64	                                             "seed_beats_known": True, "delta_ts_vs_known": 18.2}},
    65	}
    66	REPORT_OK = {
    67	    "schema_version": "1", "report_id": "12345678-1234-1234-1234-123456789abc",
    68	    "generated_utc": "2026-07-17T13:00:00.000Z",
    69	    "subject": {"kind": "event", "event": EVENT_REF, "channel": "SN"},
    70	    "job_blocks": [{"logical_id": JOB_OK["logical_id"], "revision_fingerprint_sha256": "c" * 64,
    71	                    "finality": "PROVISIONAL", "latest_outcome": "SUCCESS",
    72	                    "revision_status": "ACTIVE", "superseded_by": None,
    73	                    "result_ref": "results/xyz.json",
    74	                    "trials_context": {"windows_searched": 5, "profiles_searched": 1}}],
    75	    "data_horizon_utc": "2026-07-17T13:00:00.000Z",
    76	    "regeneration": {"input_sha256s": ["b" * 64], "pipeline_version": "0.1.0.dev0",
    77	                     "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
    78	}
    79	
    80	
    81	@pytest.mark.parametrize("name,fixture", [
    82	    ("rawmessage.schema", RAWMSG_OK), ("alertevent.schema", ALERT_OK),
    83	    ("latjob.schema", JOB_OK), ("result.schema", RESULT_OK), ("report.schema", REPORT_OK)])
    84	def test_golden_fixture_valid(name, fixture):
    85	    schemas.validate(name, fixture)
    86	
    87	
    88	def test_received_state_has_no_promotion():
    89	    m = copy.deepcopy(RAWMSG_OK); m["state"] = "RECEIVED"; m["promotion"] = None
    90	    schemas.validate("rawmessage.schema", m)
    91	    m["promotion"] = {"event": EVENT_REF, "promoted_utc": "2026-07-17T12:00:02.000Z"}
    92	    assert not schemas.is_valid("rawmessage.schema", m)
    93	
    94	
    95	def test_kafka_key_without_partition_rejected():
    96	    m = copy.deepcopy(RAWMSG_OK); del m["key"]["partition"]
    97	    assert not schemas.is_valid("rawmessage.schema", m)
    98	
    99	
   100	def test_promoted_message_requires_promotion_link():
   101	    m = copy.deepcopy(RAWMSG_OK); m["promotion"] = None
   102	    assert not schemas.is_valid("rawmessage.schema", m)
   103	
   104	
   105	def test_incomplete_message_cannot_carry_promotion():
   106	    m = copy.deepcopy(RAWMSG_OK); m["state"] = "INCOMPLETE"
   107	    m["enrichment"] = {"attempts": 1, "deadline_utc": "2026-07-18T12:00:01.000Z"}
   108	    assert not schemas.is_valid("rawmessage.schema", m)
   109	    m["promotion"] = None
   110	    schemas.validate("rawmessage.schema", m)
   111	
   112	
   113	def test_alertevent_provenance_requires_full_tagged_key():
   114	    a = copy.deepcopy(ALERT_OK); del a["provenance"]["raw_message_key"]["partition"]
   115	    assert not schemas.is_valid("alertevent.schema", a)
   116	
   117	
   118	def test_alertevent_eligibility_required():
   119	    a = copy.deepcopy(ALERT_OK); del a["eligibility"]["ra_deg"]
   120	    assert not schemas.is_valid("alertevent.schema", a)
   121	
   122	
   123	def test_bad_datetime_format_rejected():
   124	    """M1a #6: format checker is now enforced."""
   125	    a = copy.deepcopy(ALERT_OK); a["provenance"]["received_utc"] = "not-a-date"
   126	    assert not schemas.is_valid("alertevent.schema", a)
   127	
   128	
   129	def test_superseded_revision_must_name_successor():
   130	    j = copy.deepcopy(JOB_OK); j["revisions"][0]["status"] = "SUPERSEDED"
   131	    j["revisions"][0]["superseded_by"] = None
   132	    assert not schemas.is_valid("latjob.schema", j)
   133	    j["revisions"][0]["superseded_by"] = "d" * 64
   134	    schemas.validate("latjob.schema", j)
   135	
   136	
   137	def test_active_revision_cannot_have_successor():
   138	    j = copy.deepcopy(JOB_OK); j["revisions"][0]["superseded_by"] = "d" * 64
   139	    assert not schemas.is_valid("latjob.schema", j)
   140	
   141	
   142	def test_execution_input_requires_seed_position():
   143	    j = copy.deepcopy(JOB_OK); del j["revisions"][0]["execution_input"]["seed_ra_deg"]
   144	    assert not schemas.is_valid("latjob.schema", j)
   145	
   146	
   147	def test_success_result_cannot_have_nuisance_at_bound():
   148	    r = copy.deepcopy(RESULT_OK)
   149	    r["likelihood"]["convergence"]["nuisance_params_at_bound"] = ["gll_iem_v07_Norm"]
   150	    assert not schemas.is_valid("result.schema", r)
   151	
   152	
   153	def test_null_boundary_success_requires_upper_limit():
   154	    """M1a #6: the N3 UL path is now schema-enforced, not just intended."""
   155	    r = copy.deepcopy(RESULT_OK); r["likelihood"]["ts"] = 0.1
   156	    r["likelihood"]["convergence"]["target_norm_at_lower_bound"] = True
   157	    r["likelihood"]["upper_limit"] = None
   158	    assert not schemas.is_valid("result.schema", r)  # null-boundary SUCCESS w/o UL -> invalid
   159	    r["likelihood"]["upper_limit"] = {"value": 4.5e-10, "cl": 0.95,
   160	                                      "method": "profile", "units": "erg cm-2 s-1"}
   161	    schemas.validate("result.schema", r)
   162	
   163	
   164	def test_no_exposure_result_carries_no_likelihood():
   165	    r = copy.deepcopy(RESULT_OK); r["outcome"] = "NO_EXPOSURE"
   166	    assert not schemas.is_valid("result.schema", r)
   167	    r["likelihood"] = None; r["exposure_s"] = 0
   168	    schemas.validate("result.schema", r)
   169	
   170	
   171	def test_event_report_requires_horizon_and_manifests():
   172	    """M1a #6: event reports must carry data horizon + manifest versions."""
   173	    rep = copy.deepcopy(REPORT_OK); del rep["data_horizon_utc"]
   174	    assert not schemas.is_valid("report.schema", rep)
   175	    rep = copy.deepcopy(REPORT_OK); del rep["regeneration"]["analysis_manifest_versions"]
   176	    assert not schemas.is_valid("report.schema", rep)
   177	
   178	
   179	def test_report_superseded_block_needs_successor():
   180	    """M1a #5: report-level supersession pointer rule."""
   181	    rep = copy.deepcopy(REPORT_OK)
   182	    rep["job_blocks"][0]["revision_status"] = "SUPERSEDED"
   183	    rep["job_blocks"][0]["superseded_by"] = None
   184	    assert not schemas.is_valid("report.schema", rep)
   185	    rep["job_blocks"][0]["superseded_by"] = "d" * 64
   186	    schemas.validate("report.schema", rep)
   187	
   188	
   189	def test_message_notice_report_cannot_carry_job_blocks():
   190	    rep = copy.deepcopy(REPORT_OK)
   191	    rep["subject"] = {"kind": "message_notice", "raw_message_key": KAFKA_KEY,
   192	                     "message_state": "INCOMPLETE", "missing_fields": ["diaObjectId"]}
   193	    assert not schemas.is_valid("report.schema", rep)
   194	    rep["job_blocks"] = None
   195	    schemas.validate("report.schema", rep)

exec
/bin/zsh -lc 'nl -ba code/tests/test_identity.py; nl -ba code/tests/test_episode_log.py; nl -ba code/tests/test_mirror.py; nl -ba code/tests/test_manifests.py; nl -ba code/tests/test_avro_check.py; nl -ba code/tests/test_observability.py; nl -ba code/tests/fixtures/PROVENANCE.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""Identity-primitive tests, incl. the run-6/7 collision regressions."""
     2	import sys
     3	from pathlib import Path
     4	
     5	import pytest
     6	
     7	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     8	from rubinlat import identity  # noqa: E402
     9	
    10	EXEC_INPUT = {
    11	    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    12	    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    13	    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    14	    "data_snapshot_sha256": "b" * 64,
    15	    "analysis_manifest_version": "PROFILE_SN-r1/1",
    16	    "catalog_versions": {"4fgl": "DR4"},
    17	}
    18	
    19	
    20	def test_same_offset_different_partition_distinct_keys():
    21	    """M0 audit run 6: the collision the partition field prevents."""
    22	    k1 = identity.kafka_key("lasair", "t", 0, 500)
    23	    k2 = identity.kafka_key("lasair", "t", 1, 500)
    24	    assert k1 != k2
    25	    assert identity.key_str(k1) != identity.key_str(k2)
    26	
    27	
    28	def test_kafka_key_requires_partition_and_offset():
    29	    with pytest.raises(TypeError):
    30	        identity.kafka_key("lasair", "t", 500)  # positional partition missing
    31	    with pytest.raises(ValueError):
    32	        identity.kafka_key("lasair", "t", -1, 500)
    33	
    34	
    35	def test_content_key_deterministic():
    36	    a = identity.content_key("manual", b"payload")
    37	    b = identity.content_key("manual", b"payload")
    38	    c = identity.content_key("manual", b"payload2")
    39	    assert a == b and a != c
    40	
    41	
    42	def test_fingerprint_deterministic_and_complete():
    43	    f1 = identity.revision_fingerprint(dict(EXEC_INPUT))
    44	    f2 = identity.revision_fingerprint(dict(EXEC_INPUT))
    45	    assert f1 == f2 and len(f1) == 64
    46	
    47	
    48	@pytest.mark.parametrize("field,newval", [
    49	    ("seed_ra_deg", 154.774),            # run 5/7: seed position IS fingerprinted
    50	    ("seed_dec_deg", 46.454),
    51	    ("t_ref_value_mjd_tai", 61231.0),    # revised explosion epoch => new revision
    52	    ("t_ref_revision", 1),
    53	    ("window_start_met", 806500001.0),
    54	    ("window_stop_met", 809092001.0),
    55	    ("data_snapshot_sha256", "e" * 64),  # data corrections => new revision (N2)
    56	    ("analysis_manifest_version", "PROFILE_SN-r1/2"),
    57	])
    58	def test_any_input_change_changes_fingerprint(field, newval):
    59	    changed = dict(EXEC_INPUT)
    60	    changed[field] = newval
    61	    assert identity.revision_fingerprint(changed) != identity.revision_fingerprint(dict(EXEC_INPUT))
    62	
    63	
    64	def test_catalog_version_change_changes_fingerprint():
    65	    changed = dict(EXEC_INPUT)
    66	    changed["catalog_versions"] = {"4fgl": "DR5"}
    67	    assert identity.revision_fingerprint(changed) != identity.revision_fingerprint(dict(EXEC_INPUT))
    68	
    69	
    70	def test_fingerprint_rejects_missing_or_unknown_fields():
    71	    bad = dict(EXEC_INPUT); del bad["seed_ra_deg"]
    72	    with pytest.raises(ValueError):
    73	        identity.revision_fingerprint(bad)
    74	    bad2 = dict(EXEC_INPUT); bad2["extra"] = 1
    75	    with pytest.raises(ValueError):
    76	        identity.revision_fingerprint(bad2)
    77	
    78	
    79	def test_attempts_never_collide():
    80	    assert identity.new_attempt_id() != identity.new_attempt_id()
    81	
    82	
    83	def test_logical_job_slot_stability():
    84	    """Run 4: same slot string regardless of T_exp revision (epoch is NOT in the id)."""
    85	    j = identity.logical_job_str("31004", 0, "SN", "PROFILE_SN-r1", "SN_W2")
    86	    assert j == "31004/0/SN/PROFILE_SN-r1/SN_W2"
    87	    with pytest.raises(ValueError):
    88	        identity.logical_job_str("31004", 0, "SN", "PROFILE_SN-r1", "SN_W9")
    89	
    90	
    91	def test_episode_rule_gap_is_per_channel():
    92	    # SN gap policy = 60 d; GRB-like = 7 d (audit finding 4)
    93	    assert identity.episode_decision(45.0, "SN", "SN", 0, "SN").new_episode is False
    94	    assert identity.episode_decision(45.0, "ORPHAN", "ORPHAN", 0, "GRB_LIKE").new_episode is True
    95	    assert identity.episode_decision(65.0, "SN", "SN", 0, "SN").new_episode is True
    96	
    97	
    98	def test_episode_rule_classification_hysteresis():
    99	    assert not identity.episode_decision(2.0, "SN", "TDE", 1, "SN").new_episode
   100	    assert identity.episode_decision(2.0, "SN", "TDE", 2, "SN").new_episode
   101	    # unknown categories normalize and don't spuriously trigger
   102	    assert not identity.episode_decision(2.0, "weird", "weirder", 5, "SN").new_episode
   103	
   104	
   105	def test_episode_unknown_channel_raises():
   106	    with pytest.raises(ValueError):
   107	        identity.episode_decision(0.0, "SN", "SN", 0, "NOPE")
   108	
   109	
   110	def test_taxonomy_normalization():
   111	    assert identity.normalize_category("sn") == "SN"
   112	    assert identity.normalize_category(None) == "UNKNOWN"
   113	    assert identity.normalize_category("banana") == "UNKNOWN"
     1	"""Episode decisions run off the persisted, receipt-ordered object log
     2	(audit finding 4: single ordering authority, not caller-supplied order)."""
     3	import sys
     4	from pathlib import Path
     5	
     6	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     7	from rubinlat import identity  # noqa: E402
     8	from rubinlat.store import Store  # noqa: E402
     9	
    10	
    11	def _event_doc(dia, ep, key):
    12	    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": ep},
    13	            "provenance": {"raw_message_key": key, "received_utc": "2026-07-18T00:00:00.000Z",
    14	                           "admitting_policy_version": "v"},
    15	            "eligibility": {"ra_deg": 1.0, "dec_deg": 2.0,
    16	                            "epoch": {"mjd_tai": 61000.0, "utc_iso": "2026-07-18T00:00:00.000Z",
    17	                                      "met_s": 8e8}},
    18	            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61000.0, "revision": 0}}
    19	
    20	
    21	def test_object_log_receipt_ordered(tmp_path):
    22	    st = Store(str(tmp_path / "db.sqlite"))
    23	    # ingest three messages for the same object OUT of intended order, then
    24	    # promote; the log must reflect receipt (seq) order, the ordering authority.
    25	    for i, off in enumerate([30, 10, 20]):
    26	        k = identity.kafka_key("lasair", "t", 0, off)
    27	        r = st.ingest_raw(k, "a" * 64, f"2026-07-18T00:0{i}:00.000Z", "f", "v", None)
    28	        st.promote(r.key_str, _event_doc("OBJ", 0, k), f"2026-07-18T00:0{i}:05.000Z")
    29	    log = st.object_log("OBJ")
    30	    seqs = [row[0] for row in log]
    31	    assert seqs == sorted(seqs)          # strictly receipt (seq) ordered
    32	    assert len(log) == 3
    33	    st.close()
    34	
    35	
    36	def test_episode_decision_from_log_gap(tmp_path):
    37	    """A >60 d gap between the last SN alert's epoch and a new one triggers a
    38	    new episode, computed from the persisted log."""
    39	    st = Store(str(tmp_path / "db.sqlite"))
    40	    k1 = identity.kafka_key("lasair", "t", 0, 1)
    41	    r1 = st.ingest_raw(k1, "a" * 64, "2026-01-01T00:00:00.000Z", "f", "v", None)
    42	    st.promote(r1.key_str, _event_doc("OBJ", 0, k1), "2026-01-01T00:00:05.000Z")
    43	    log = st.object_log("OBJ")
    44	    assert len(log) == 1
    45	    # simulate a re-detection 90 d later (gap computed by the caller from the log)
    46	    d = identity.episode_decision(90.0, "SN", "SN", 0, "SN")
    47	    assert d.new_episode and d.taxonomy_version == identity.CLASSIFICATION_TAXONOMY_VERSION
    48	    st.close()
     1	"""Mirror tests: content-addressed immutable snapshots, healing, horizons
     2	(M1a audit finding 9)."""
     3	import sys
     4	from pathlib import Path
     5	
     6	import numpy as np
     7	from astropy.io import fits
     8	
     9	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    10	from rubinlat.mirror import Mirror  # noqa: E402
    11	
    12	
    13	def _fetcher(payloads):
    14	    def fetch(name):
    15	        return payloads[name]
    16	    return fetch
    17	
    18	
    19	def test_sync_idempotent(tmp_path):
    20	    m = Mirror(tmp_path / "mirror")
    21	    f = _fetcher({"weekly/w900.fits": b"AAAA"})
    22	    r1 = m.sync_file("weekly/w900.fits", f)
    23	    r2 = m.sync_file("weekly/w900.fits", f)
    24	    assert r1.changed and not r2.changed and r1.sha256 == r2.sha256
    25	
    26	
    27	def test_regenerated_weekly_keeps_old_bytes(tmp_path):
    28	    """FSSC regenerates the current-week file; the OLD snapshot's bytes must
    29	    survive (a prior revision fingerprint referenced them)."""
    30	    m = Mirror(tmp_path / "mirror")
    31	    r1 = m.sync_file("w900.fits", _fetcher({"w900.fits": b"AAAA"}))
    32	    snap1 = m.snapshot_sha256()
    33	    r2 = m.sync_file("w900.fits", _fetcher({"w900.fits": b"BBBB"}))
    34	    snap2 = m.snapshot_sha256()
    35	    assert r2.changed and r2.sha256 != r1.sha256 and snap1 != snap2
    36	    # old object still present and intact
    37	    old_obj = (tmp_path / "mirror" / "objects" / r1.sha256)
    38	    assert old_obj.exists() and old_obj.read_bytes() == b"AAAA"
    39	
    40	
    41	def test_corruption_detected_and_healed(tmp_path):
    42	    """M1a #9: corrupt the stored object; verify flags it; identical re-sync heals."""
    43	    m = Mirror(tmp_path / "mirror")
    44	    r = m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    45	    assert m.verify() == []
    46	    (tmp_path / "mirror" / "objects" / r.sha256).write_bytes(b"corrupt")
    47	    assert m.verify() == ["a.fits"]
    48	    r2 = m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    49	    assert r2.healed and m.verify() == []
    50	    assert m.path_for("a.fits").read_bytes() == b"data"
    51	
    52	
    53	def test_path_for_raises_on_missing_object(tmp_path):
    54	    m = Mirror(tmp_path / "mirror")
    55	    r = m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    56	    (tmp_path / "mirror" / "objects" / r.sha256).unlink()
    57	    import pytest
    58	    with pytest.raises(IOError):
    59	        m.path_for("a.fits")
    60	
    61	
    62	def _write_ft1(path, times):
    63	    hdu = fits.BinTableHDU.from_columns(
    64	        [fits.Column(name="TIME", format="D", array=np.array(times))])
    65	    hdu.name = "EVENTS"
    66	    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(path)
    67	
    68	
    69	def _write_ft2(path, stops):
    70	    hdu = fits.BinTableHDU.from_columns(
    71	        [fits.Column(name="STOP", format="D", array=np.array(stops))])
    72	    hdu.name = "SC_DATA"
    73	    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(path)
    74	
    75	
    76	def test_horizons_from_fits(tmp_path):
    77	    ft1 = tmp_path / "ft1.fits"; ft2 = tmp_path / "ft2.fits"
    78	    _write_ft1(ft1, [1000.0, 2500.5, 1999.0]); _write_ft2(ft2, [3000.0, 3600.0])
    79	    assert Mirror.ft1_horizon_met(ft1) == 2500.5
    80	    assert Mirror.ft2_horizon_met(ft2) == 3600.0
     1	"""Manifest loader/schema tests (audit finding 11)."""
     2	import sys
     3	from pathlib import Path
     4	
     5	import pytest
     6	import yaml
     7	
     8	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     9	from rubinlat import manifests, schemas  # noqa: E402
    10	
    11	
    12	@pytest.mark.parametrize("name", ["PROFILE_GRB-r1", "PROFILE_SN-r1"])
    13	def test_manifest_loads_and_validates(name):
    14	    m = manifests.load(name)
    15	    assert m["manifest_version"] == f"{name}/1"
    16	    assert len(m["content_sha256"]) == 64
    17	    # fail-closed rules incl. the bad-residual rule are present (finding 11)
    18	    fc = m["statistics"]["fail_closed"]
    19	    assert fc["bad_residuals"] == "FAILED" and fc["nuisance_at_bound"] == "FAILED"
    20	
    21	
    22	def test_manifest_missing_bad_residual_rejected(tmp_path):
    23	    """A manifest without the bad-residual rule must not validate."""
    24	    m = manifests.load("PROFILE_SN-r1")
    25	    del m["statistics"]["fail_closed"]["bad_residuals"]
    26	    m.pop("content_sha256", None)
    27	    assert not schemas.is_valid("manifest.schema", m)
    28	
    29	
    30	def test_version_mismatch_rejected(tmp_path):
    31	    """The version string must match the file name (content-binding guard)."""
    32	    src = yaml.safe_load((manifests.MANIFEST_DIR / "PROFILE_SN-r1.yaml").read_text())
    33	    src["manifest_version"] = "PROFILE_GRB-r1/1"  # lie about identity
    34	    p = tmp_path / "PROFILE_SN-r1.yaml"
    35	    p.write_text(yaml.safe_dump(src))
    36	    # load() checks release == name via the real dir; emulate by direct schema+check
    37	    schemas.validate("manifest.schema", src)  # schema alone can't catch the lie
    38	    release, _ = src["manifest_version"].split("/")
    39	    assert release != "PROFILE_SN-r1"  # the loader's extra check is what rejects it
    40	
    41	
    42	def test_content_hash_changes_on_edit():
    43	    m = manifests.load("PROFILE_SN-r1")
    44	    h0 = m["content_sha256"]
    45	    m["irfs"] = "P8R3_SOURCE_V2"
    46	    assert manifests.content_hash(m) != h0
    47	
    48	
    49	def test_sn_manifest_documents_deviations():
    50	    """Finding 11: source deviations must be explicit, not silent."""
    51	    m = manifests.load("PROFILE_SN-r1")
    52	    devs = m.get("deviations_from_source", {}).get("items", [])
    53	    fields = {d["field"] for d in devs}
    54	    assert "psf_partitioning" in fields  # the headline r1 simplification
    55	    assert "fermitools_version" in fields
     1	"""Validate the sample packet against the pinned v11.1 Avro schema (finding 12)."""
     2	import json
     3	import sys
     4	from pathlib import Path
     5	
     6	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     7	from rubinlat import avro_check, ingest  # noqa: E402
     8	
     9	FIX = Path(__file__).resolve().parent / "fixtures"
    10	AVSC = FIX / "avsc_v11_1"
    11	
    12	
    13	def _packet():
    14	    return json.loads((FIX / "rubin_alert_sample_v11_1.json").read_text())
    15	
    16	
    17	def test_sample_diasource_matches_pinned_schema():
    18	    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    19	    src = _packet()["diaSource"]
    20	    problems = avro_check.validate_record(src, schema)
    21	    assert problems == [], f"packet diaSource violates pinned schema: {problems}"
    22	
    23	
    24	def test_eligibility_trio_is_schema_required():
    25	    """The agent's key finding, asserted as a regression: ra/dec/midpointMjdTai
    26	    are schema-required; diaObjectId is schema-nullable (hence the fallback)."""
    27	    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    28	    req = avro_check.eligibility_fields_are_required(schema)
    29	    assert req["ra"] and req["dec"] and req["midpointMjdTai"]
    30	    assert not req["diaObjectId"]  # nullable -> ingest must fall back to diaObject
    31	
    32	
    33	def test_required_fields_include_position_and_time():
    34	    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    35	    req = set(avro_check.required_fields(schema))
    36	    assert {"ra", "dec", "midpointMjdTai", "diaSourceId"} <= req
    37	
    38	
    39	def test_missing_required_field_is_caught():
    40	    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    41	    src = dict(_packet()["diaSource"]); src.pop("ra", None)
    42	    problems = avro_check.validate_record(src, schema)
    43	    assert any("ra" in p for p in problems)
    44	
    45	
    46	def test_ingest_gate_validates_before_promotion():
    47	    """The input packet is schema-validated before the eligibility extraction
    48	    that feeds promotion (finding 12: validate the packet before the slice)."""
    49	    packet = _packet()
    50	    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    51	    assert avro_check.validate_record(packet["diaSource"], schema) == []
    52	    elig, missing = ingest.extract_eligibility(packet)
    53	    assert elig is not None and missing == []
     1	"""Baseline observability + cross-partition promotion-link integrity (M1a)."""
     2	import io
     3	import json
     4	import sys
     5	from pathlib import Path
     6	
     7	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     8	from rubinlat import identity, observability  # noqa: E402
     9	from rubinlat.store import Store  # noqa: E402
    10	
    11	
    12	def _event_doc(dia, key):
    13	    return {"schema_version": "1", "identity": {"diaObjectId": dia, "episodeId": 0},
    14	            "provenance": {"raw_message_key": key, "received_utc": "2026-07-18T00:00:00.000Z",
    15	                           "admitting_policy_version": "v"},
    16	            "eligibility": {"ra_deg": 1.0, "dec_deg": 2.0,
    17	                            "epoch": {"mjd_tai": 61000.0, "utc_iso": "2026-07-18T00:00:00.000Z",
    18	                                      "met_s": 800000000.0}},
    19	            "channel": "SN", "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61000.0, "revision": 0}}
    20	
    21	
    22	def test_structured_log_line():
    23	    buf = io.StringIO()
    24	    rec = observability.log_event("attempt_done", stream=buf, attempt_id="x", outcome="SUCCESS")
    25	    parsed = json.loads(buf.getvalue())
    26	    assert parsed["kind"] == "attempt_done" and parsed["outcome"] == "SUCCESS"
    27	    assert rec["attempt_id"] == "x"
    28	
    29	
    30	def test_store_metrics_counts(tmp_path):
    31	    st = Store(str(tmp_path / "db.sqlite"))
    32	    key = identity.kafka_key("lasair", "t", 0, 1)
    33	    r = st.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    34	    st.promote(r.key_str, _event_doc("obj", key), "2026-07-18T00:00:05.000Z")
    35	    lid = st.ensure_job("obj", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    36	    fp, _ = st.add_revision(lid, {
    37	        "seed_ra_deg": 1.0, "seed_dec_deg": 2.0, "t_ref_value_mjd_tai": 61000.0,
    38	        "t_ref_revision": 0, "window_start_met": 0.0, "window_stop_met": 1.0,
    39	        "data_snapshot_sha256": "b" * 64,
    40	        "analysis_manifest_version": "PROFILE_SN-r1/1", "catalog_versions": {}})
    41	    st.new_attempt(lid, fp)
    42	    m = observability.store_metrics(st)
    43	    assert m["queued_depth"] == 1
    44	    assert m["messages"]["PROMOTED"] == 1
    45	    assert m["revisions"]["ACTIVE"] == 1
    46	    assert m["attempt_lifecycle"]["QUEUED"] == 1
    47	    st.close()
    48	
    49	
    50	def test_cross_partition_promotion_link_integrity(tmp_path):
    51	    """M1a run-1 finding 1: distinct events, correctly-linked provenance,
    52	    no cross-contamination — asserted on the persisted event docs, not {}."""
    53	    st = Store(str(tmp_path / "db.sqlite"))
    54	    k0 = identity.kafka_key("lasair", "t", 0, 500)
    55	    k1 = identity.kafka_key("lasair", "t", 1, 500)
    56	    r0 = st.ingest_raw(k0, "a" * 64, "2026-07-18T00:00:00.000Z", "f", "v", None)
    57	    r1 = st.ingest_raw(k1, "b" * 64, "2026-07-18T00:00:01.000Z", "f", "v", None)
    58	    st.promote(r0.key_str, _event_doc("objA", k0), "2026-07-18T00:01:00.000Z")
    59	    st.promote(r1.key_str, _event_doc("objB", k1), "2026-07-18T00:01:01.000Z")
    60	    # each event's stored provenance points back to its own message key
    61	    ea = json.loads(st.db.execute("SELECT event_json FROM events WHERE dia_object_id='objA'").fetchone()[0])
    62	    eb = json.loads(st.db.execute("SELECT event_json FROM events WHERE dia_object_id='objB'").fetchone()[0])
    63	    assert identity.key_str(ea["provenance"]["raw_message_key"]) == r0.key_str
    64	    assert identity.key_str(eb["provenance"]["raw_message_key"]) == r1.key_str
    65	    assert ea["provenance"]["raw_message_key"]["partition"] == 0
    66	    assert eb["provenance"]["raw_message_key"]["partition"] == 1
    67	    st.close()
     1	# Fixture provenance — Rubin/LSST alert packet samples
     2	
     3	All "real" fixtures below are verbatim copies of the official sample data shipped in the
     4	[`lsst/alert_packet`](https://github.com/lsst/alert_packet) repository (Rubin Observatory's
     5	canonical alert-schema package). No modifications were made to the real packets; the one
     6	derived fixture is documented as such. SHA256 computed with `shasum -a 256`.
     7	
     8	Latest published schema at retrieval time: **v11.1** (per
     9	`python/lsst/alert/packet/schema/latest.txt` on `main`, retrieved 2026-07-18).
    10	
    11	---
    12	
    13	## rubin_alert_sample_v11_1.json  (REAL, verbatim)
    14	
    15	- **Schema version:** lsst.v11_1 (alert schema 11.1 — current latest)
    16	- **Source URL (branch):** https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/sample_data/alert.json
    17	- **Source URL (pinned commit):** https://raw.githubusercontent.com/lsst/alert_packet/9a6884c9b7d4cbd9cad15d26d61043bce04bc166/python/lsst/alert/packet/schema/11/1/sample_data/alert.json
    18	  (commit 9a6884c "Update schema to v11.1", committed 2026-06-25; pinned copy is byte-identical to the `main` copy)
    19	- **Retrieval date:** 2026-07-18
    20	- **SHA256:** `9b9227785ae1e06286c7411843b4ac96ef7101b617bbacd84cadfa17d8bce7db`
    21	- **Size:** 2,252 bytes (matches GitHub-reported blob size)
    22	- **Modifications:** none.
    23	- **Contents:** top-level `diaSourceId`, `diaSource`, `prvDiaSources` (2 entries), `diaObject`.
    24	  Optional fields `observation_reason`, `target_name`, `prvDiaForcedSources`, `ssSource`,
    25	  `mpc_orbits`, `cutoutDifference`, `cutoutScience`, `cutoutTemplate` are **absent** (all are
    26	  nullable-with-default-null in the Avro schema, so their omission is schema-consistent in
    27	  JSON form).
    28	
    29	### Field-name mapping for the eligibility trio (v11.1)
    30	
    31	The v11.1 `diaSource` record **does** use the exact names we need — no renaming required:
    32	
    33	| Concept              | v11.1 field name (in `diaSource`)  | Avro type          |
    34	|----------------------|-------------------------------------|--------------------|
    35	| source id            | `diaSourceId`                       | `long`             |
    36	| object id            | `diaObjectId`                       | `["null","long"]` (optional; **absent** in this sample's diaSource) |
    37	| RA (deg)             | `ra`                                | `double`           |
    38	| Dec (deg)            | `dec`                               | `double`           |
    39	| observation epoch    | `midpointMjdTai`                    | `double` (MJD, TAI scale) |
    40	
    41	Object id also appears as `diaObject.diaObjectId` (`long`, present in this sample = 281323062375219201).
    42	Note: `diaSource.diaObjectId` is optional in the schema and is *not set* in this sample's
    43	diaSource records — code should fall back to `diaObject.diaObjectId` (or treat as
    44	solar-system candidate via `ssObjectId`) when absent.
    45	
    46	Other useful v11.1 names: `band` (`["null","string"]`), `visit` (`long`),
    47	`detector` (`int`), `psfFlux`/`psfFluxErr` (nJy), `timeProcessedMjdTai`.
    48	Top-level packet has **no `alertId`** in v11.x; the packet identifier is the top-level
    49	`diaSourceId` (the triggering DiaSource).
    50	
    51	---
    52	
    53	## rubin_alert_sample_v7_4.json  (REAL, verbatim)
    54	
    55	- **Schema version:** lsst.v7_4 (alert schema 7.4 — kept as an older-generation fixture)
    56	- **Source URL (branch):** https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/7/4/sample_data/alert.json
    57	- **Source URL (pinned commit):** https://raw.githubusercontent.com/lsst/alert_packet/4c6323a9fb3f3aaabf0cd2940ff2497ae5c2d300/python/lsst/alert/packet/schema/7/4/sample_data/alert.json
    58	  (commit 4c6323a "Add alert schema 7.4 with new nodata flags", committed 2025-02-18; pinned copy byte-identical to `main` copy)
    59	- **Retrieval date:** 2026-07-18
    60	- **SHA256:** `7683a9cb4709421bdefd475b1f9c94416758a282ff248e6cb912ee2dfc99c5bb`
    61	- **Modifications:** none.
    62	- **Contents:** top-level `alertId`, `l1dbId`, `diaSource`, `prvDiaSources`, `diaObject`, `ssObject`.
    63	  diaSource uses the same trio names: `ra`, `dec`, `midpointMjdTai` (plus legacy
    64	  `time_processed` instead of v11's `timeProcessedMjdTai`).
    65	- **CAVEAT (upstream inconsistency):** this shipped sample contains a legacy top-level key
    66	  `l1dbId` that does **not** exist in `lsst.v7_4.alert.avsc` (whose top-level fields are
    67	  `alertId, diaSource, prvDiaSources, prvDiaForcedSources, prvDiaNondetectionLimits,
    68	  diaObject, ssObject, cutoutDifference, cutoutScience, cutoutTemplate`). The sample JSON
    69	  upstream is slightly stale relative to its own schema. Kept verbatim anyway; do not use it
    70	  for strict schema-validation tests — use the v11.1 fixture for that.
    71	
    72	---
    73	
    74	## rubin_alert_sample_v11_1_nulled.json  (DERIVED — not a real upstream file)
    75	
    76	- **Derived from:** `rubin_alert_sample_v11_1.json` (SHA256 above) on 2026-07-18.
    77	- **SHA256:** `8386d4c167f5b0fd426e82f1557579b686255f3ad05a8f75507a62dfd0c523c5`
    78	- **Purpose:** exercise the null-optional-field code path.
    79	- **Exact modifications** (nothing else changed; `diaSource` and `diaObject` verbatim):
    80	  1. `prvDiaSources`: array of 2 diaSources → `null`
    81	  2. `prvDiaForcedSources`: absent → added explicitly as `null`
    82	  3. `cutoutDifference`: absent → added explicitly as `null`
    83	  4. `cutoutScience`: absent → added explicitly as `null`
    84	  5. `cutoutTemplate`: absent → added explicitly as `null`
    85	  (These are the current v11.1 names of the optional history/cutout fields; all are
    86	  `["null", ...] default: null` in `lsst.v11_1.alert.avsc`. v11.1 has three cutouts —
    87	  Difference/Science/Template — so all three are nulled.)
    88	- **Serialization note:** re-emitted with `json.dump(indent=2)`; original key order
    89	  preserved, appended null keys follow (`prvDiaForcedSources`, `cutoutDifference`,
    90	  `cutoutScience`, `cutoutTemplate` after `diaObject`). Whitespace differs from the
    91	  upstream file; values of untouched fields are bit-identical after JSON parsing.
    92	
    93	---
    94	
    95	## Notes for the pipeline
    96	
    97	- Sample values are synthetic upstream test values (e.g. `ra=351.570546978`,
    98	  `dec=0.126243049656`, `midpointMjdTai=60902.993…` ≈ 2025-08-15), generated by
    99	  `sample_data/generate.py` in the same repo — real *format*, not real sky events.
   100	- The corresponding Avro schemas live alongside the samples:
   101	  `python/lsst/alert/packet/schema/11/1/lsst.v11_1.{alert,diaSource,diaObject,diaForcedSource,ssObject,ssSource,mpc_orbits}.avsc`.
   102	- `fakeAlert.avro` (42,139 bytes) also exists in `11/1/sample_data/` if a binary Avro
   103	  fixture is ever needed.
   104	
   105	---
   106	
   107	## Pinned Avro schema files — `avsc_v11_1/`  (REAL, verbatim)
   108	
   109	The official `lsst.v11_1` Avro schema (`.avsc`) files, pinned to the same commit as the
   110	v11.1 sample fixture. Fetched from `raw.githubusercontent.com` at commit
   111	**9a6884c9b7d4cbd9cad15d26d61043bce04bc166** ("Update schema to v11.1", committed 2026-06-25).
   112	**Retrieval date:** 2026-07-19. All files downloaded byte-verbatim via `curl` (no reformatting);
   113	SHA256 via `shasum -a 256`. All six parse as valid JSON.
   114	
   115	Set = every schema referenced by `lsst.v11_1.alert.avsc`. Its `fields` reference these five
   116	record schemas: `diaSource`, `diaForcedSource`, `diaObject`, `ssSource`, `mpc_orbits`. (In
   117	v11.1 the three cutouts are inline `["null","bytes"]` fields on `alert`, **not** separate
   118	record schemas, and there is **no** `ssObject` record referenced by `alert.avsc`.)
   119	
   120	Common pinned-commit raw-URL prefix:
   121	`https://raw.githubusercontent.com/lsst/alert_packet/9a6884c9b7d4cbd9cad15d26d61043bce04bc166/python/lsst/alert/packet/schema/11/1/`
   122	
   123	| File (in `avsc_v11_1/`)          | Bytes | SHA256 |
   124	|----------------------------------|-------|--------|
   125	| `lsst.v11_1.alert.avsc`          | 1322  | `f5b5966893abf392e0ae58e179e1ca48d49a86efe241685786c8caeb7b47777c` |
   126	| `lsst.v11_1.diaSource.avsc`      | 20979 | `899811a2f369878d70d3698bf71f2c2c79b22c58c22f94c5c2219d51430419f6` |
   127	| `lsst.v11_1.diaObject.avsc`      | 15214 | `0f6b21a7b124bfd883e2be3e91cf5a65e033e3ab9347e77c4a5dfd83a33ee582` |
   128	| `lsst.v11_1.diaForcedSource.avsc`| 2551  | `c14abceaae2008636a33fc52b62d178ba524742632af98d8aa7f21073899f290` |
   129	| `lsst.v11_1.ssSource.avsc`       | 7910  | `bb87e4d2ace9b53d7c46dd47a3ead4c0a317a0a43a80e4ee6973f5ed1839d01d` |
   130	| `lsst.v11_1.mpc_orbits.avsc`     | 9376  | `c9a1f6b3c05c9dcb9389288d2d4963ada965ae7dee387b8954af0d2d66e5d133` |
   131	
   132	Each file's exact pinned-commit raw URL is the prefix above + the filename column.
   133	
   134	### Field-level nullability — eligibility trio (from `lsst.v11_1.diaSource.avsc`)
   135	
   136	Directly parsed from the pinned schema. A field is **schema-required** when its `"type"` is a
   137	plain scalar (e.g. `"double"`); it is **schema-nullable** when its `"type"` is a union array
   138	containing `"null"` (e.g. `["null","long"]`).
   139	
   140	| Field            | Avro `type` in diaSource | Required or nullable? |
   141	|------------------|--------------------------|-----------------------|
   142	| `ra`             | `"double"`               | **REQUIRED** (not nullable) |
   143	| `dec`            | `"double"`               | **REQUIRED** (not nullable) |
   144	| `midpointMjdTai` | `"double"`               | **REQUIRED** (not nullable) |
   145	| `diaObjectId`    | `["null","long"]`        | **NULLABLE** (union-with-null, `default: null`) |
   146	| `diaSourceId`    | `"long"`                 | REQUIRED (context) |
   147	| `ssObjectId`     | `["null","long"]`        | NULLABLE (union-with-null, `default: null`) |
   148	
   149	**Conclusion for the eligibility trio:** in the v11.1 schema, `ra`, `dec`, and
   150	`midpointMjdTai` are **schema-required** (plain `double`, no null in the type, no default —
   151	Avro will reject a packet missing/nulling them). `diaObjectId`, however, is **schema-nullable**
   152	(`["null","long"] default: null`), so an eligibility rule that requires an object id cannot lean
   153	on the schema to guarantee presence — it must handle the null case (fall back to
   154	`diaObject.diaObjectId`, or treat as a solar-system candidate via `ssObjectId`, which is also
   155	nullable). This matches the v11.1 sample, where `diaSource.diaObjectId` is absent.
   156	
   157	For reference, `diaSource` has **102 fields total: 13 required, 89 nullable**. The 13 required
   158	fields are: `diaSourceId, visit, detector, midpointMjdTai, ra, dec, x, y, psfNdata, trailNdata,
   159	dipoleNdata, timeProcessedMjdTai, bboxSize`.

exec
/bin/zsh -lc "nl -ba code/manifests/PROFILE_GRB-r1.yaml; nl -ba code/manifests/PROFILE_SN-r1.yaml; nl -ba code/vendor/PROVENANCE.md; nl -ba code/vendor/VENDOR_SHA256.txt; nl -ba env/Dockerfile; sed -n '1,40p' env/threeML.conda-explicit.lock; tail -n 20 env/threeML.conda-explicit.lock; shasum -a 256 code/vendor/lat_loc/localize_validated.py code/vendor/lat_loc/lat_sigma_sys/core.py code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz; shasum -a 256 -c code/vendor/VENDOR_SHA256.txt" in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
     1	# Analysis manifest PROFILE_GRB-r1, version 1  (PROJECT_BRIEF v8 §4)
     2	# Provenance: the validated GRB hybrid localizer,
     3	# LAT_Localization_Systematics/code/localize_validated.py (M0 of that project:
     4	# reproduces GCN 43850 to 26 arcsec; validated on the 66-burst run).
     5	# Any change to this file => new manifest_version => new revision fingerprints.
     6	manifest_version: "PROFILE_GRB-r1/1"
     7	channel: GRB_LIKE
     8	method: unbinned
     9	
    10	event_selection:
    11	  evclass: 128            # SOURCE
    12	  evtype: 3
    13	  emin_mev: 100.0
    14	  emax_mev: 100000.0
    15	  zmax_deg: 105.0
    16	  roi_deg: 12.0
    17	gtmktime:
    18	  filter: "DATA_QUAL>0 && LAT_CONFIG==1"
    19	  roicut: true
    20	irfs: P8R3_SOURCE_V3
    21	
    22	model:
    23	  target: {spectrum: PowerLaw, free: [Prefactor, Index]}
    24	  diffuse:
    25	    galactic: {template: gll_iem_v07, norm_free: true,
    26	               norm_prior: {type: gaussian, mu: 1.0, sigma: 0.15}}   # gtburst prescription
    27	    isotropic: {template: iso_P8R3_SOURCE_V3_v1, norm_free: true}
    28	  catalog: {name: 4FGL, release: DR4, field_radius_deg: 18.0, frozen: true}
    29	
    30	localization:
    31	  finding_map: {half_size_deg: 0.5, pix_deg: 0.1, model: no-target}
    32	  stability_gate_ts: 25.0        # internal gate (NOT a discovery threshold, §6)
    33	  refine: {tool: gtfindsrc, optimizer: MINUIT, ftol: 1.0e-10, reopt: true}
    34	  runaway_guard: {max_err90_deg: 1.0, max_shift_deg: 2.0,
    35	                  fallback: bounded_findmap_argmax_plus_flag}
    36	
    37	statistics:
    38	  optimizer: NewMinuit
    39	  upper_limit: {cl: 0.95, method: profile}
    40	  fail_closed:
    41	    require_converged: true
    42	    nuisance_at_bound: FAILED
    43	    bad_residuals: FAILED         # audit finding 11: explicit bad-residual rule
    44	    max_abs_residual_sigma: 5.0
    45	    target_norm_at_lower_bound: UL_PATH    # audit N3 carve-out
    46	  competing_source_test: {enabled: true, free_within_deg: 1.0}
    47	
    48	diagnostics:
    49	  sun_moon: {mode: report_only}   # r1 records separations; no cut (no calibrated threshold yet)
     1	# Analysis manifest PROFILE_SN-r1, version 1  (PROJECT_BRIEF v8 §3/§4)
     2	# Provenance: the SN 2017egm Fermi-LAT analysis (Fermi-LAT Collab., A&A 709,
     3	# A229, 2026; arXiv:2605.29909), simplified for r1 — see notes/
     4	# sn2017egm_regression_target.md. r1 deliberately OMITS PSF-type summed
     5	# likelihood partitioning (their 0.1-1 GeV PSF1-3 / >1 GeV all-types split);
     6	# this is why the M1b TS regression gate is widened to [20,40] vs their 26-33.
     7	# PROFILE_SN-r2 (tracked) adds the partitioning.
     8	manifest_version: "PROFILE_SN-r1/1"
     9	channel: SN
    10	method: binned
    11	
    12	event_selection:
    13	  evclass: 128            # SOURCE
    14	  evtype: 3               # r1: single selection, no PSF partitioning
    15	  emin_mev: 100.0
    16	  emax_mev: 100000.0
    17	  zmax_deg: 90.0          # conservative single value (paper: 90 below 1 GeV, 105 above)
    18	  roi_deg: 15.0
    19	binning:
    20	  npix_deg: 10.0          # 10x10 deg ROI map
    21	  pix_deg: 0.05
    22	  ebins_per_decade: 8
    23	  edisp_bins: -2
    24	gtmktime:
    25	  filter: "DATA_QUAL>0 && LAT_CONFIG==1"
    26	  roicut: false
    27	irfs: P8R3_SOURCE_V3
    28	
    29	model:
    30	  target: {spectrum: PowerLaw, free: [Prefactor, Index], pivot_mev: 1000.0}
    31	  diffuse:
    32	    galactic: {template: gll_iem_v07, norm_free: true}
    33	    isotropic: {template: iso_P8R3_SOURCE_V3_v1, norm_free: true}
    34	  catalog: {name: 4FGL, release: DR4, field_radius_deg: 20.0,
    35	            frozen: true, free_norm_within_deg: 3.0}
    36	
    37	statistics:
    38	  optimizer: NewMinuit
    39	  upper_limit: {cl: 0.95, method: profile}
    40	  fail_closed:
    41	    require_converged: true
    42	    nuisance_at_bound: FAILED
    43	    bad_residuals: FAILED         # audit finding 11: explicit bad-residual rule
    44	    max_abs_residual_sigma: 5.0
    45	    target_norm_at_lower_bound: UL_PATH
    46	  competing_source_test: {enabled: true, free_within_deg: 1.0}
    47	
    48	diagnostics:
    49	  sun_moon: {mode: report_only}
    50	
    51	# Explicit, intentional deviations of r1 from the cited source (audit finding 11).
    52	# r1 is a deliberately simplified profile (see header); each deviation is a
    53	# tracked r2 candidate, NOT an oversight.
    54	deviations_from_source:
    55	  source: "Fermi-LAT Collab., A&A 709, A229 (2026), arXiv:2605.29909"
    56	  items:
    57	    - {field: catalog.field_radius_deg, r1: 20.0, source: 15.0,
    58	       reason: "wider frozen field is conservative for r1; narrow to 15 in r2"}
    59	    - {field: model.target.free, r1: "[Prefactor, Index] always",
    60	       source: "slot-dependent: index fixed at 2.0 in some windows, free in others",
    61	       reason: "r1 uses a single always-free setup; slot-dependent index is r2"}
    62	    - {field: upper_limit.method, r1: profile, source: bayesian,
    63	       reason: "profile UL in r1; Bayesian UL cross-check deferred to r2"}
    64	    - {field: psf_partitioning, r1: none, source: "PSF1-3 (0.1-1 GeV) + all-types (>1 GeV)",
    65	       reason: "the headline r1 simplification; drives the widened M1b TS gate [20,40]"}
    66	    - {field: fermitools_version, r1: "2.2.0 (dev env)", source: "2.4.0 (+ fermipy 1.4)",
    67	       reason: "version drift to reconcile at M1b before quoting a TS number"}
     1	# Vendored dependencies (M1a audit finding 10b)
     2	
     3	Fixed-content copies of the GRB execution chain from the sibling project
     4	`LAT_Localization_Systematics` (which is not a git repo, so we vendor by copy +
     5	hash rather than submodule). Every file's SHA256 is pinned in `VENDOR_SHA256.txt`;
     6	re-vendoring must update that manifest. Source paths (as of 2026-07-19):
     7	
     8	- `lat_loc/localize_validated.py`  <- LAT_Localization_Systematics/code/localize_validated.py
     9	  The validated hybrid localizer (4FGL-DR4 + N(1.0,0.15) prior -> gttsmap finding
    10	  map -> gtfindsrc, TS>=25 gate, runaway guard). PROFILE_GRB-r1 is bound to it.
    11	- `lat_loc/lat_sigma_sys/`  <- LAT_Localization_Systematics/lat_sigma_sys/
    12	  The validated sigma_sys evaluator + posterior chain (GRB-calibrated; applied
    13	  only on the GRB channel, per brief §3).
     1	e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  code/vendor/VENDOR_SHA256.txt
     2	e71f35333dce1304f40e6d843669e2cbfaaba8ae4087980ca7c8cb6ef9129ee6  code/vendor/lat_loc/lat_sigma_sys/README.md
     3	63d9fcf88017d0e7f664f9b475dc52229eb9434f65f01586943cc5aa7f5b0576  code/vendor/lat_loc/lat_sigma_sys/__init__.py
     4	1ae8ccb0208e20771ccefd5a838c6b3da782f997147b3239a240702b6e5153a7  code/vendor/lat_loc/lat_sigma_sys/cli.py
     5	80536ed667532a93deba21396c8fced25f85d1bb9bf91a0f8a6f1addbe07e0b3  code/vendor/lat_loc/lat_sigma_sys/core.py
     6	01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  code/vendor/lat_loc/lat_sigma_sys/data/__init__.py
     7	2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5  code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz
     8	16dc650d62984d38ae83b40fae07c66ecc2fe93f56c11b0306e6aefa2ef6dc01  code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz
     9	d40594178c49c85ac1a9f3f4c4fca7f37b940272d5d56f6d5b65b08d8f75a944  code/vendor/lat_loc/localize_validated.py
     1	# RubinLAT runtime container recipe (M1a §8).
     2	# The analysis runtime mirrors the locked threeML env; the exact package set is
     3	# pinned in env/threeML.lock.yml (conda env export, 2026-07-18).
     4	FROM condaforge/miniforge3:24.9.0-0
     5	
     6	COPY env/threeML.lock.yml /tmp/threeML.lock.yml
     7	# fermitools is conda-installable from the fermi channel; the lock file pins
     8	# the full working set used on the development machine.
     9	RUN conda env create -n rubinlat -f /tmp/threeML.lock.yml || \
    10	    conda create -n rubinlat -c conda-forge -c fermi -y \
    11	      python=3.11 fermitools fermipy astropy numpy scipy pyyaml \
    12	      jsonschema referencing pytest emcee pandas
    13	
    14	COPY code /opt/rubinlat/code
    15	ENV PYTHONPATH=/opt/rubinlat/code
    16	WORKDIR /opt/rubinlat
    17	
    18	# Smoke test: contracts + core modules import and the suite passes.
    19	RUN conda run -n rubinlat python -m pytest code/tests -q
    20	
    21	ENTRYPOINT ["conda", "run", "-n", "rubinlat", "python"]
# This file may be used to create an environment using:
# $ conda create --name <env> --file <this file>
# platform: osx-64
# created-by: conda 25.7.0
@EXPLICIT
https://conda.anaconda.org/conda-forge/osx-64/bzip2-1.0.8-hfdf4475_7.conda#7ed4301d437b59045be7e051a0308211
https://conda.anaconda.org/conda-forge/osx-64/c-ares-1.34.1-h44e7173_0.conda#611618b0b3949f947da65c96ff9c51fb
https://conda.anaconda.org/conda-forge/noarch/ca-certificates-2026.2.25-hbd8a1cb_0.conda#4492fd26db29495f0ba23f146cd5638d
https://conda.anaconda.org/conda-forge/osx-64/f2c-20210323183018-hac89ed1_1010.tar.bz2#d94100b5fff89433123df0751cf905be
https://conda.anaconda.org/fermi/noarch/fermitools-data-0.18-0.tar.bz2#05499c30cc92531d801f258e219c86e4
https://repo.anaconda.com/pkgs/main/osx-64/gsl-2.7.1-hdbe807d_1.conda#b303430c44e021ca522f8f9bb5dd00fc
https://conda.anaconda.org/conda-forge/osx-64/icu-75.1-h120a0e1_0.conda#d68d48a3060eb5abdc1cdc8e2a3a5966
https://conda.anaconda.org/conda-forge/osx-64/libbrotlicommon-1.1.0-h00291cd_2.conda#58f2c4bdd56c46cc7451596e4ae68e0b
https://conda.anaconda.org/conda-forge/osx-64/libcxx-19.1.1-hf95d169_0.conda#2b09d0f92cae6df4b1670adcaca9c38c
https://conda.anaconda.org/conda-forge/osx-64/libdeflate-1.22-h00291cd_0.conda#a15785ccc62ae2a8febd299424081efb
https://conda.anaconda.org/conda-forge/osx-64/libev-4.33-h10d778d_2.conda#899db79329439820b7e8f8de41bca902
https://conda.anaconda.org/conda-forge/osx-64/libffi-3.4.2-h0d85af4_5.tar.bz2#ccb34fb14960ad8b125962d3d79b31a9
https://conda.anaconda.org/conda-forge/osx-64/libiconv-1.17-hd75f5a5_2.conda#6c3628d047e151efba7cf08c5e54d1ca
https://conda.anaconda.org/conda-forge/osx-64/libjpeg-turbo-3.0.0-h0dc2134_1.conda#72507f8e3961bc968af17435060b6dd6
https://conda.anaconda.org/conda-forge/osx-64/libsodium-1.0.20-hfdf4475_0.conda#6af4b059e26492da6013e79cbcb4d069
https://conda.anaconda.org/conda-forge/osx-64/libwebp-base-1.4.0-h10d778d_0.conda#b2c0047ea73819d992484faacbbe1c24
https://conda.anaconda.org/conda-forge/osx-64/libzlib-1.3.1-hd23fc13_2.conda#003a54a4e32b02f7355b50a837e699da
https://conda.anaconda.org/conda-forge/osx-64/llvm-openmp-19.1.1-h545e0da_0.conda#3f3e4a599dd2638a945fc5821090db07
https://conda.anaconda.org/conda-forge/osx-64/mpi-1.0-openmpi.tar.bz2#8c3bc725bf4d10fc6e56031f7543771f
https://conda.anaconda.org/conda-forge/osx-64/ncurses-6.5-hf036a51_1.conda#e102bbf8a6ceeaf429deab8032fc8977
https://conda.anaconda.org/conda-forge/osx-64/pthread-stubs-0.4-h00291cd_1002.conda#8bcf980d2c6b17094961198284b8e862
https://conda.anaconda.org/conda-forge/osx-64/python_abi-3.9-5_cp39.conda#09ac18c0db8f06c3913fa014ec016849
https://conda.anaconda.org/conda-forge/noarch/tzdata-2024b-hc8b5060_0.conda#8ac3367aafb1cc0a068483c580af8015
https://conda.anaconda.org/conda-forge/osx-64/xorg-libxau-1.0.11-h00291cd_1.conda#c6cc91149a08402bbb313c5dc0142567
https://conda.anaconda.org/conda-forge/osx-64/xorg-libxdmcp-1.1.5-h00291cd_0.conda#9f438e1b6f4e73fd9e6d78bfe7c36743
https://conda.anaconda.org/conda-forge/osx-64/xz-5.2.6-h775f41a_0.tar.bz2#a72f9d4ea13d55d745ff1ed594747f10
https://conda.anaconda.org/conda-forge/osx-64/yaml-0.2.5-h0d85af4_2.tar.bz2#d7e08fcf8259d742156188e8762b4d20
https://conda.anaconda.org/conda-forge/osx-64/clhep-2.4.5.3-hb486fe8_0.tar.bz2#6ca24f726c155ed3c814c89ce48df7bf
https://conda.anaconda.org/conda-forge/osx-64/cppunit-1.15.1-he49afe7_0.tar.bz2#1afd9b41ac727aeb56c24637f5a4d50e
https://conda.anaconda.org/conda-forge/osx-64/lerc-4.0.0-hb486fe8_0.tar.bz2#f9d6a4c82889d5ecedec1d90eb673c55
https://conda.anaconda.org/conda-forge/osx-64/libaec-1.1.3-h73e2aa4_0.conda#66d3c1f6dd4636216b4fca7a748d50eb
https://conda.anaconda.org/conda-forge/osx-64/libbrotlidec-1.1.0-h00291cd_2.conda#34709a1f5df44e054c4a12ab536c5459
https://conda.anaconda.org/conda-forge/osx-64/libbrotlienc-1.1.0-h00291cd_2.conda#691f0dcb36f1ae67f5c489f20ae987ea
https://conda.anaconda.org/conda-forge/osx-64/libedit-3.1.20191231-h0678c8f_2.tar.bz2#6016a8a1d0e63cac3de2c352cd40208b
https://conda.anaconda.org/conda-forge/osx-64/libgfortran5-13.2.0-h2873a65_3.conda#e4fb4d23ec2870ff3c40d10afe305aec
https://conda.anaconda.org/conda-forge/osx-64/pytables-3.9.2-py39hc01bc6a_3.conda#5535b886ba64db4bd45edd44ac904e60
https://conda.anaconda.org/conda-forge/osx-64/statsmodels-0.14.4-py39hff9a475_0.conda#6cc3d75aa20aa535f95f777b64cd247f
https://conda.anaconda.org/conda-forge/noarch/xarray-2024.7.0-pyhd8ed1ab_0.conda#a7d4ff4bf1502eaba3fbbaeba66969ec
https://conda.anaconda.org/conda-forge/osx-64/astromodels-2.4.2-py39h1d8586d_1.conda#7dd3a046a8d3c18e0ffa251b7e7033b3
https://conda.anaconda.org/fermi/osx-64/fermitools-2.2.0-py39h5f0296b_0.tar.bz2#7fd139075aa66682ec1cab59d6dd20dd
https://conda.anaconda.org/conda-forge/noarch/nbconvert-core-7.16.4-pyhd8ed1ab_1.conda#e2d2abb421c13456a9a9f80272fdf543
https://conda.anaconda.org/conda-forge/noarch/numdifftools-0.9.41-pyhd8ed1ab_0.conda#c014416e541350af346b6720691cd204
https://conda.anaconda.org/conda-forge/noarch/pyvo-1.5.2-pyhd8ed1ab_0.conda#dfbcd17843bbefd5fbaa053c2673ea10
https://conda.anaconda.org/conda-forge/noarch/speclite-0.14-pyhd8ed1ab_0.tar.bz2#acda7a7543714ea406d10b70e939c57b
https://conda.anaconda.org/conda-forge/noarch/xarray-einstats-0.7.0-pyhd8ed1ab_0.conda#507ee7dcf7b939bed7faf131d0fc9c24
https://repo.anaconda.com/pkgs/main/osx-64/arviz-0.17.1-py39hecd8cb5_0.conda#be9c5b2f2a985e73e2e621ef79fcb4e1
https://conda.anaconda.org/conda-forge/noarch/astroquery-0.4.7-pyhd8ed1ab_0.conda#afe635a4cb533c1eb8d5c5d1d4f2733d
https://conda.anaconda.org/conda-forge/noarch/jupyter_server-2.14.2-pyhd8ed1ab_0.conda#ca23c71f70a7c7935b3d03f0f1a5801d
https://conda.anaconda.org/conda-forge/noarch/corner-2.2.2-pyhd8ed1ab_0.conda#3b36015e85285ea8ec05a8dc04e69ede
https://conda.anaconda.org/conda-forge/noarch/jupyter-lsp-2.2.5-pyhd8ed1ab_0.conda#885867f6adab3d7ecdf8ab6ca0785f51
https://conda.anaconda.org/conda-forge/noarch/jupyterlab_server-2.27.3-pyhd8ed1ab_0.conda#af8239bf1ba7e8c69b689f780f653488
https://conda.anaconda.org/conda-forge/noarch/notebook-shim-0.2.4-pyhd8ed1ab_0.conda#3d85618e2c97ab896b5b5e298d32b5b3
https://conda.anaconda.org/conda-forge/noarch/jupyterlab-4.2.5-pyhd8ed1ab_0.conda#594762eddc55b82feac6097165a88e3c
https://conda.anaconda.org/conda-forge/osx-64/ultranest-4.3.2-py39h1e1c333_0.conda#b1279d930c319ebf43ddbc777ba59510
https://conda.anaconda.org/conda-forge/noarch/notebook-7.2.2-pyhd8ed1ab_0.conda#c4d5a58f43ce9ffa430e6ecad6c30a42
d40594178c49c85ac1a9f3f4c4fca7f37b940272d5d56f6d5b65b08d8f75a944  code/vendor/lat_loc/localize_validated.py
80536ed667532a93deba21396c8fced25f85d1bb9bf91a0f8a6f1addbe07e0b3  code/vendor/lat_loc/lat_sigma_sys/core.py
2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5  code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz
16dc650d62984d38ae83b40fae07c66ecc2fe93f56c11b0306e6aefa2ef6dc01  code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz
code/vendor/VENDOR_SHA256.txt: FAILED
code/vendor/lat_loc/lat_sigma_sys/README.md: OK
code/vendor/lat_loc/lat_sigma_sys/__init__.py: OK
code/vendor/lat_loc/lat_sigma_sys/cli.py: OK
code/vendor/lat_loc/lat_sigma_sys/core.py: OK
code/vendor/lat_loc/lat_sigma_sys/data/__init__.py: OK
code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz: OK
code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz: OK
shasum: WARNING: 1 computed checksum did NOT match
code/vendor/lat_loc/localize_validated.py: OK

exec
/bin/zsh -lc "rg -n '"'^(from|import) '"' code/vendor/lat_loc/localize_validated.py code/vendor/lat_loc/lat_sigma_sys/*.py && rg -n 'fermipy|fermitools|python=' env/threeML.conda-explicit.lock env/threeML.lock.yml && rg -n 'VENDOR_SHA256|vendor' code/tests audits/M1a_contracts/run2/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
code/vendor/lat_loc/lat_sigma_sys/cli.py:5:from __future__ import annotations
code/vendor/lat_loc/lat_sigma_sys/cli.py:6:import argparse, sys
code/vendor/lat_loc/lat_sigma_sys/cli.py:7:from .core import sigma_sys, r90_corrected
code/vendor/lat_loc/lat_sigma_sys/core.py:12:from __future__ import annotations
code/vendor/lat_loc/lat_sigma_sys/core.py:13:from importlib.resources import files
code/vendor/lat_loc/lat_sigma_sys/core.py:14:from typing import Tuple
code/vendor/lat_loc/lat_sigma_sys/core.py:15:import numpy as np
code/vendor/lat_loc/lat_sigma_sys/__init__.py:19:from .core import sigma_sys, r90_corrected, KAPPA_90, __version__
code/vendor/lat_loc/localize_validated.py:14:from __future__ import annotations
code/vendor/lat_loc/localize_validated.py:15:import json, os, re, shutil, contextlib
code/vendor/lat_loc/localize_validated.py:16:from pathlib import Path
code/vendor/lat_loc/localize_validated.py:17:import numpy as np
code/vendor/lat_loc/localize_validated.py:18:from astropy.io import fits
code/vendor/lat_loc/localize_validated.py:19:from astropy.wcs import WCS
code/vendor/lat_loc/localize_validated.py:20:from astropy.coordinates import SkyCoord
code/vendor/lat_loc/localize_validated.py:21:import astropy.units as u
code/vendor/lat_loc/localize_validated.py:22:import xml.etree.ElementTree as ET
code/vendor/lat_loc/localize_validated.py:23:import gt_apps
env/threeML.lock.yml:32:  - brotli-python=1.1.0
env/threeML.lock.yml:61:  - fermitools=2.2.0
env/threeML.lock.yml:62:  - fermitools-data=0.18
env/threeML.lock.yml:91:  - ipython=8.18.1
env/threeML.lock.yml:207:  - python=3.9.20
env/threeML.conda-explicit.lock:10:https://conda.anaconda.org/fermi/noarch/fermitools-data-0.18-0.tar.bz2#05499c30cc92531d801f258e219c86e4
env/threeML.conda-explicit.lock:255:https://conda.anaconda.org/fermi/osx-64/fermitools-2.2.0-py39h5f0296b_0.tar.bz2#7fd139075aa66682ec1cab59d6dd20dd
audits/M1a_contracts/run2/MANIFEST.md:43:## Fixtures + provenance + vendored + env:
audits/M1a_contracts/run2/MANIFEST.md:54:086364b43083b5612fff88a33dc42c9aff8fc4cc318a7ec5d9f48ea028af0d32  code/vendor/VENDOR_SHA256.txt
audits/M1a_contracts/run2/MANIFEST.md:55:1e0851c57883d5c782b277ee992093697a5ffe2e49061cebb96b17ad5eca4a40  code/vendor/PROVENANCE.md

exec
/bin/zsh -lc 'nl -ba AUDIT_PROTOCOL.md; ls -la audits/M1a_contracts/run2; file audits/M1a_contracts/run2/*; wc -c audits/M1a_contracts/run2/codex_findings.md audits/M1a_contracts/run2/precodex_hash.txt audits/M1a_contracts/run2/audit_prompt.txt; nl -ba audits/M1a_contracts/run2/audit_prompt.txt; nl -ba audits/M1a_contracts/run2/precodex_hash.txt' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# Audit protocol — Codex gate on every milestone (v3)
     2	
     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
     4	(per-run immutability; concrete background invocation).
     5	
     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
     7	
     8	## Per-run immutable bundles [N7]
     9	
    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
    12	into an audited run):
    13	
    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
    15	   PROJECT_BRIEF §9**, plus the audit question.
    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
    17	3. The artifacts (or, for docs audited in place, their exact paths — pinned by hash).
    18	4. `MANIFEST.md` — SHA256 of every audited file and every input/config; exact rerun
    19	   commands for every claimed result; environment identification (conda-lock hash /
    20	   container tag, fermitools + key package versions); paths to raw outputs backing
    21	   every quoted number.
    22	5. `codex_findings.md` — written into the run directory by the audit itself; bound to
    23	   the bundle by quoting `MANIFEST.md`'s own SHA256 in the invocation prompt.
    24	
    25	## Running the audit [N9]
    26	
    27	The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
    28	SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
    29	Runs exceed 10 min; never use a foreground timeout:
    30	
    31	```bash
    32	cd ~/Desktop/Projects/RubinLAT
    33	RUN=audits/M<N>_<slug>/run<K>
    34	nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
    35	```
    36	(When driven from a Claude session, the harness's background-task mechanism replaces
    37	`nohup`/PID capture but must still execute `RERUN.sh` itself.)
    38	- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
    39	  (verified from run headers — the tier Vikas specified).
    40	- Other codex jobs from other projects may be running on this machine — never kill
    41	  codex processes broadly; address only the PID in `$RUN/codex.pid`.
    42	
    43	## Loop
    44	
    45	Triage findings → fix critical/major, fix-or-document minor → re-run audit in a new
    46	`run<K>/` bundle (every run directory kept, immutable) → on PASS, mark the milestone
    47	✅ in PROJECT_BRIEF §9 with date + run count.  Each bundle ships an executable
    48	`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
    49	bundle and arbitrated by Vikas.
    50	
    51	## Division of labor
    52	
    53	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
    54	Vikas arbitrates.
total 712
drwxr-xr-x  9 salim  staff     288 Jul 19 08:28 .
drwxr-xr-x  4 salim  staff     128 Jul 19 08:28 ..
-rw-r--r--  1 salim  staff    2606 Jul 19 08:28 KNOWN_LIMITS.md
-rw-r--r--  1 salim  staff    5457 Jul 19 08:28 MANIFEST.md
-rwxr-xr-x  1 salim  staff     280 Jul 19 08:28 RERUN.sh
-rw-r--r--  1 salim  staff    1518 Jul 19 08:28 SPEC.md
-rw-r--r--  1 salim  staff    1721 Jul 19 08:28 audit_prompt.txt
-rw-r--r--  1 salim  staff  284107 Jul 19 08:32 codex_findings.md
-rw-r--r--  1 salim  staff      65 Jul 19 08:28 precodex_hash.txt
audits/M1a_contracts/run2/KNOWN_LIMITS.md:   Unicode text, UTF-8 text
audits/M1a_contracts/run2/MANIFEST.md:       ASCII text
audits/M1a_contracts/run2/RERUN.sh:          Paul Falstad's zsh script text executable, ASCII text
audits/M1a_contracts/run2/SPEC.md:           Unicode text, UTF-8 text
audits/M1a_contracts/run2/audit_prompt.txt:  Unicode text, UTF-8 text, with very long lines (901)
audits/M1a_contracts/run2/codex_findings.md: Unicode text, UTF-8 text, with very long lines (901)
audits/M1a_contracts/run2/precodex_hash.txt: ASCII text
  284107 audits/M1a_contracts/run2/codex_findings.md
      65 audits/M1a_contracts/run2/precodex_hash.txt
    1721 audits/M1a_contracts/run2/audit_prompt.txt
  285893 total
     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M1a (contracts & substrate), run 2. Bundle: audits/M1a_contracts/run2/ (SPEC.md has the VERBATIM v8 §9 M1a text; KNOWN_LIMITS.md; MANIFEST.md; RERUN.sh). Your run-1 findings (13 blocking) are in audits/M1a_contracts/run1/codex_findings.md.
     2	TASK:
     3	1. RUN the suite yourself: cd code && /Users/salim/anaconda3/bin/python3 -m pytest tests/ -q . Verify it passes (expect 93). Do NOT modify files.
     4	2. For EACH of your 13 run-1 findings, judge RESOLVED / PARTIAL / UNRESOLVED in substance against the actual code + tests (not the claims): #1 referential integrity (RECEIVED state, verified atomic promotion, jobs-require-events), #2 per-(logical_id,fingerprint) revision scoping, #3 canonical-JSON key (no delimiter collision), #4 episode taxonomy+per-channel gap+persisted receipt-ordered log, #5 supersession covers EXHAUSTED + report pointer rule, #6 N3 UL enforced + event-report requirements + format checker actually on, #7 claim/lease/requeue queue + transactional cap (there is a real 2-process race test) + SIGKILL-lease-reclaim, #8 fail-closed exposure, #9 content-addressed immutable self-healing mirror, #10 explicit conda lock + vendored GRB chain w/ hashes, #11 manifest schema+loader+deviations+bad-residual rule, #12 pinned .avsc + packet validation, #13 bundle hygiene (this bundle).
     5	3. Adversarially probe for NEW defects that would corrupt M1a/M1b if implementation continued.
     6	4. Check KNOWN_LIMITS is honest/complete; flag anything stubbed-but-undeclared.
     7	OUTPUT: per-finding resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
     1	06a94adbb354e8fec9fbc4902b5c04d056a352bc6d7be1e29c9e30ff679c9443

exec
/bin/zsh -lc "awk '"'$1 ~ /''^[0-9a-f]{64}$/ && NF==2 {print $1"  "$2}'"' audits/M1a_contracts/run2/MANIFEST.md | shasum -a 256 -c" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M1a_contracts/run2/SPEC.md: OK
audits/M1a_contracts/run2/KNOWN_LIMITS.md: OK
audits/M1a_contracts/run2/audit_prompt.txt: OK
audits/M1a_contracts/run2/RERUN.sh: OK
AUDIT_PROTOCOL.md: OK
PROJECT_BRIEF.md: OK
code/schemas/alertevent.schema.json: OK
code/schemas/common.defs.json: OK
code/schemas/latjob.schema.json: OK
code/schemas/manifest.schema.json: OK
code/schemas/rawmessage.schema.json: OK
code/schemas/report.schema.json: OK
code/schemas/result.schema.json: OK
code/manifests/PROFILE_GRB-r1.yaml: OK
code/manifests/PROFILE_SN-r1.yaml: OK
code/rubinlat/__init__.py: OK
code/rubinlat/avro_check.py: OK
code/rubinlat/identity.py: OK
code/rubinlat/ingest.py: OK
code/rubinlat/manifests.py: OK
code/rubinlat/mirror.py: OK
code/rubinlat/observability.py: OK
code/rubinlat/scheduler.py: OK
code/rubinlat/schemas.py: OK
code/rubinlat/store.py: OK
code/rubinlat/timescale.py: OK
code/tests/test_avro_check.py: OK
code/tests/test_episode_log.py: OK
code/tests/test_identity.py: OK
code/tests/test_manifests.py: OK
code/tests/test_mirror.py: OK
code/tests/test_observability.py: OK
code/tests/test_schemas.py: OK
code/tests/test_store_scheduler.py: OK
code/tests/test_timescale.py: OK
code/tests/test_vertical_slice.py: OK
code/tests/fixtures/rubin_alert_sample_v11_1.json: OK
code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json: OK
code/tests/fixtures/rubin_alert_sample_v7_4.json: OK
code/tests/fixtures/PROVENANCE.md: OK
code/tests/fixtures/avsc_v11_1/lsst.v11_1.alert.avsc: OK
code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaForcedSource.avsc: OK
code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaObject.avsc: OK
code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaSource.avsc: OK
code/tests/fixtures/avsc_v11_1/lsst.v11_1.mpc_orbits.avsc: OK
code/tests/fixtures/avsc_v11_1/lsst.v11_1.ssSource.avsc: OK
code/vendor/VENDOR_SHA256.txt: OK
code/vendor/PROVENANCE.md: OK
env/threeML.conda-explicit.lock: OK
env/Dockerfile: OK
audits/M1a_contracts/run1/codex_findings.md: OK

exec
/bin/zsh -lc "nl -ba code/rubinlat/observability.py; nl -ba code/rubinlat/timescale.py; nl -ba code/rubinlat/__init__.py; rg -n 'TODO|FIXME|stub|defer|placeholder|not implemented|pass"'$|pragma: no cover|M1b|M2|M3|M4|M5'"' code env audits/M1a_contracts/run2/KNOWN_LIMITS.md -g '"'!**/__pycache__/**'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""Baseline observability (M1a §9): structured JSON logs + state metrics."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	import time
     7	
     8	
     9	def log_event(kind: str, stream=None, **fields) -> dict:
    10	    """Emit one structured JSON log line; returns the record (for tests)."""
    11	    rec = {"ts_unix": time.time(), "kind": kind, **fields}
    12	    print(json.dumps(rec, sort_keys=True), file=stream or sys.stderr)
    13	    return rec
    14	
    15	
    16	def store_metrics(store) -> dict:
    17	    """Per-lifecycle/outcome/state counts straight from the durable store."""
    18	    db = store.db
    19	    out = {"queued_depth": store.queued_depth()}
    20	    for table, col, key in (("raw_messages", "state", "messages"),
    21	                            ("revisions", "status", "revisions"),
    22	                            ("revisions", "finality", "finality"),
    23	                            ("attempts", "lifecycle", "attempt_lifecycle"),
    24	                            ("attempts", "outcome", "attempt_outcome")):
    25	        rows = db.execute(
    26	            f"SELECT {col}, COUNT(*) FROM {table} GROUP BY {col}").fetchall()
    27	        out[key] = {str(k): n for k, n in rows}
    28	    return out
     1	"""One tested conversion authority for time scales (PROJECT_BRIEF v8 §5).
     2	
     3	Rubin supplies MJD(TAI); Fermi tools use MET; humans use UTC. Every derived
     4	time in the pipeline names its scale, and every conversion goes through this
     5	module (leap-second aware via astropy).
     6	
     7	Fermi MET: continuous SI seconds elapsed since 2001-01-01T00:00:00.000 UTC.
     8	Because astropy Time subtraction is performed on a continuous scale, leap
     9	seconds inserted after the epoch are correctly included in the elapsed count.
    10	"""
    11	from __future__ import annotations
    12	
    13	from astropy.time import Time, TimeDelta
    14	
    15	MET_EPOCH = Time("2001-01-01T00:00:00.000", scale="utc")
    16	
    17	
    18	def time_from_mjd_tai(mjd_tai: float) -> Time:
    19	    return Time(mjd_tai, format="mjd", scale="tai")
    20	
    21	
    22	def time_from_utc_iso(utc_iso: str) -> Time:
    23	    return Time(utc_iso, format="isot", scale="utc")
    24	
    25	
    26	def time_from_met(met_s: float) -> Time:
    27	    # NB: a bare float added to Time is interpreted as DAYS — always use an
    28	    # explicit TimeDelta in seconds (caught by test_round_trip_met).
    29	    return MET_EPOCH + TimeDelta(met_s, format="sec")
    30	
    31	
    32	def met_from_time(t: Time) -> float:
    33	    """Elapsed SI seconds since the Fermi epoch (leap-second aware)."""
    34	    return float((t - MET_EPOCH).sec)
    35	
    36	
    37	def mjd_tai_from_time(t: Time) -> float:
    38	    return float(t.tai.mjd)
    39	
    40	
    41	def utc_iso_from_time(t: Time) -> str:
    42	    # RFC-3339: an explicit UTC designator is required (the schema format
    43	    # checker rejects a naive timestamp). astropy isot omits it.
    44	    return str(t.utc.isot) + "Z"
    45	
    46	
    47	def time_triple(t: Time) -> dict:
    48	    """The schema `timeTriple`: every derived time names its scale."""
    49	    return {
    50	        "mjd_tai": mjd_tai_from_time(t),
    51	        "utc_iso": utc_iso_from_time(t),
    52	        "met_s": met_from_time(t),
    53	    }
    54	
    55	
    56	def triple_from_mjd_tai(mjd_tai: float) -> dict:
    57	    return time_triple(time_from_mjd_tai(mjd_tai))
     1	"""RubinLAT — Rubin/LSST broker alerts → seeded Fermi-LAT search pipeline.
     2	
     3	Contracts and identity semantics per PROJECT_BRIEF v8 (M0 PASSED, codex audit
     4	run 8, 2026-07-17). Five-identity model: RawMessage → AlertEvent → LogicalJob →
     5	InputRevision → Attempt.
     6	"""
     7	__version__ = "0.1.0.dev0"
audits/M1a_contracts/run2/KNOWN_LIMITS.md:3:## Deliberately stubbed / deferred (with milestone home)
audits/M1a_contracts/run2/KNOWN_LIMITS.md:5:   N3-compliant). Real fermitools binned/unbinned likelihood is M1b.
audits/M1a_contracts/run2/KNOWN_LIMITS.md:6:2. **exposure_s is an input** to scheduler.decide(); gtexpmap computation is M1b.
audits/M1a_contracts/run2/KNOWN_LIMITS.md:9:   loop + latency SLOs are M5 by design (§9).
audits/M1a_contracts/run2/KNOWN_LIMITS.md:10:4. **Live Kafka consumption is M4** — level-0 keys + persistence + idempotent
audits/M1a_contracts/run2/KNOWN_LIMITS.md:12:5. **Naturally-null real alert deferred to M4** — the v11.1/v7.4 fixtures are real
audits/M1a_contracts/run2/KNOWN_LIMITS.md:15:   (M4). The nulled derivative + the schema-nullable handling + the pinned .avsc
audits/M1a_contracts/run2/KNOWN_LIMITS.md:21:   PROFILE_SN-r1.yaml; must be reconciled at M1b before quoting any TS number.
audits/M1a_contracts/run2/KNOWN_LIMITS.md:31:  Two-env split documented, not unified (unification is M1b/container work).
env/threeML.conda-explicit.lock:26:https://conda.anaconda.org/conda-forge/osx-64/pthread-stubs-0.4-h00291cd_1002.conda#8bcf980d2c6b17094961198284b8e862
env/threeML.lock.yml:195:  - pthread-stubs=0.4
code/manifests/PROFILE_SN-r1.yaml:6:# this is why the M1b TS regression gate is widened to [20,40] vs their 26-33.
code/manifests/PROFILE_SN-r1.yaml:63:       reason: "profile UL in r1; Bayesian UL cross-check deferred to r2"}
code/manifests/PROFILE_SN-r1.yaml:65:       reason: "the headline r1 simplification; drives the widened M1b TS gate [20,40]"}
code/manifests/PROFILE_SN-r1.yaml:67:       reason: "version drift to reconcile at M1b before quoting a TS number"}
code/schemas/result.schema.json:101:      "description": "Reserved for M2b; contract frozen by the M2a pre-registration doc."
code/rubinlat/scheduler.py:11:FINALITY WATERMARK (single definition, anchors the M5 SLO):
code/tests/test_vertical_slice.py:4:mirror-derived horizons -> claimed attempt -> stub analysis -> schema-valid
code/tests/test_vertical_slice.py:103:    # level 4: claim -> stub analysis -> Result -> finish

exec
/bin/zsh -lc "nl -ba code/vendor/lat_loc/localize_validated.py | sed -n '24,100p'; find code/vendor -maxdepth 4 -type f -print | sort" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    24	
    25	FERMI = Path(os.environ.get("FERMI_DIR") or
    26	             (Path(os.environ.get("CONDA_PREFIX", "/opt/anaconda/envs/fermi")) / "share/fermitools"))
    27	GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
    28	ISO_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
    29	IRF = "P8R3_SOURCE_V3"
    30	# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
    31	CATALOG_FITS = os.environ.get("FGL_CATALOG",
    32	                              str(Path(__file__).resolve().parent.parent / "data" / "gll_psc_v35.fit"))
    33	
    34	
    35	@contextlib.contextmanager
    36	def _quiet():
    37	    dn = os.open(os.devnull, os.O_WRONLY); o, e = os.dup(1), os.dup(2)
    38	    try:
    39	        os.dup2(dn, 1); os.dup2(dn, 2); yield
    40	    finally:
    41	        os.dup2(o, 1); os.dup2(e, 2); os.close(dn); os.close(o); os.close(e)
    42	
    43	
    44	def write_base_model(path, grb, ra, dec, include_grb=True):
    45	    """GRB (PowerLaw) + Galactic + isotropic diffuse, gtburst-faithful diffuse bounds."""
    46	    grb_block = "" if not include_grb else f"""
    47	  <source name="{grb}" type="PointSource">
    48	    <spectrum type="PowerLaw">
    49	      <parameter free="1" max="1e4" min="1e-6" name="Prefactor" scale="1e-9" value="1.0"/>
    50	      <parameter free="1" max="-1.0" min="-5.0" name="Index" scale="1.0" value="-2.0"/>
    51	      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    52	    </spectrum>
    53	    <spatialModel type="SkyDirFunction">
    54	      <parameter free="0" max="360" min="-360" name="RA" scale="1.0" value="{ra}"/>
    55	      <parameter free="0" max="90" min="-90" name="DEC" scale="1.0" value="{dec}"/>
    56	    </spatialModel>
    57	  </source>"""
    58	    Path(path).write_text(f"""<?xml version="1.0" ?>
    59	<source_library title="{grb} model">{grb_block}
    60	  <source name="GalDiffuse" type="DiffuseSource">
    61	    <spectrum type="PowerLaw">
    62	      <parameter free="1" max="1.3" min="0.7" name="Prefactor" scale="1.0" value="1.0"/>
    63	      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
    64	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    65	    </spectrum>
    66	    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
    67	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    68	    </spatialModel>
    69	  </source>
    70	  <source name="IsoDiffuse" type="DiffuseSource">
    71	    <spectrum file="{ISO_TEMPLATE}" type="FileFunction">
    72	      <parameter free="1" max="10" min="0.1" name="Normalization" scale="1.0" value="1.0"/>
    73	    </spectrum>
    74	    <spatialModel type="ConstantValue">
    75	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    76	    </spatialModel>
    77	  </source>
    78	</source_library>
    79	""")
    80	
    81	
    82	def add_4fgl(model_path, ra, dec, out_path, src_radius_deg=18.0):
    83	    """Append frozen 4FGL-DR4 point sources within src_radius_deg (gtburst roi+8=18),
    84	    read directly from the catalog FITS (no fermipy) via the project's add_4fgl module."""
    85	    import sys as _sys
    86	    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    87	    from add_4fgl import build_4fgl_blocks
    88	    blocks, n = build_4fgl_blocks(CATALOG_FITS, ra, dec, src_radius_deg, exclude_radius=0.1)
    89	    tree = ET.parse(model_path); root = tree.getroot()
    90	    for blk in blocks:
    91	        root.append(ET.fromstring(blk))
    92	    tree.write(out_path)
    93	    return n
    94	
    95	
    96	def strip_grb(xml_in, out_path, name):
    97	    tree = ET.parse(xml_in); root = tree.getroot()
    98	    n = 0
    99	    for s in list(root.findall("source")):
   100	        if s.get("name") == name:
code/vendor/PROVENANCE.md
code/vendor/VENDOR_SHA256.txt
code/vendor/lat_loc/lat_sigma_sys/README.md
code/vendor/lat_loc/lat_sigma_sys/__init__.py
code/vendor/lat_loc/lat_sigma_sys/__pycache__/__init__.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/__pycache__/core.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/cli.py
code/vendor/lat_loc/lat_sigma_sys/core.py
code/vendor/lat_loc/lat_sigma_sys/data/__init__.py
code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz
code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz
code/vendor/lat_loc/localize_validated.py

codex
The core rewrites are present, but several “fixed” paths still fail under adversarial state transitions: promotion has a transactional race, reclaimed leases are not fenced, and the vertical slice analyzes a different mirror snapshot than the revision fingerprint records. I’m reproducing those edge cases directly before assigning final statuses.
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/bin/python3 - <<'PY'
import copy, json, sys, tempfile, threading
from pathlib import Path
sys.path.insert(0, str(Path('code').resolve()))
from rubinlat import identity, scheduler, schemas, avro_check, ingest, manifests
from rubinlat.store import Store
from rubinlat.mirror import Mirror

KEY = identity.kafka_key('lasair','t',0,1)
def event(dia='A', channel='SN', received='2026-07-18T00:00:00Z', policy='v'):
    return {'schema_version':'1','identity':{'diaObjectId':dia,'episodeId':0},
      'provenance':{'raw_message_key':KEY,'received_utc':received,'admitting_policy_version':policy},
      'eligibility':{'ra_deg':1.0,'dec_deg':2.0,'epoch':{'mjd_tai':61000.0,'utc_iso':'2026-07-18T00:00:00Z','met_s':8e8}},
      'channel':channel,'t_ref':{'kind':'T_EXP' if channel=='SN' else 'T_ALERT','value_mjd_tai':61000.0,'revision':0}}

with tempfile.TemporaryDirectory() as td:
    p=str(Path(td)/'race.db')
    seed=Store(p); rr=seed.ingest_raw(KEY,'a'*64,'2026-07-18T00:00:00Z','f','v',None); seed.close()
    barrier=threading.Barrier(2); outcomes=[]
    def worker(dia):
        s=Store(p); hit=[False]
        def trace(sql):
            if sql == 'BEGIN IMMEDIATE' and not hit[0]:
                hit[0]=True; barrier.wait()
        s.db.set_trace_callback(trace)
        try:
            s.promote(rr.key_str,event(dia),'2026-07-18T00:00:05Z'); outcomes.append((dia,'OK'))
        except Exception as e: outcomes.append((dia,type(e).__name__))
        s.close()
    ts=[threading.Thread(target=worker,args=(d,)) for d in ('A','B')]
    [t.start() for t in ts]; [t.join() for t in ts]
    chk=Store(p)
    events=chk.db.execute('select dia_object_id from events order by dia_object_id').fetchall()
    link=chk.db.execute('select promoted_dia from raw_messages').fetchone()[0]
    print('promotion_race=',sorted(outcomes),'events=',events,'raw_link=',link)
    chk.close()

with tempfile.TemporaryDirectory() as td:
    s=Store(str(Path(td)/'lease.db'))
    rr=s.ingest_raw(KEY,'a'*64,'2026-07-18T00:00:00Z','f','v',None); s.promote(rr.key_str,event(),'2026-07-18T00:00:05Z')
    lid=s.ensure_job('A',0,'SN','PROFILE_SN-r1','SN_W1')
    x={'seed_ra_deg':1.0,'seed_dec_deg':2.0,'t_ref_value_mjd_tai':61000.0,'t_ref_revision':0,
       'window_start_met':1.0,'window_stop_met':2.0,'data_snapshot_sha256':'b'*64,
       'analysis_manifest_version':'PROFILE_SN-r1/1','catalog_versions':{}}
    fp,_=s.add_revision(lid,x); aid=s.new_attempt(lid,fp)
    s.claim_attempt('old','2026-01-01T00:00:00Z','2026-01-01T00:01:00Z')
    s.requeue_stale('2026-01-01T00:02:00Z'); s.claim_attempt('new','2026-01-01T00:02:01Z','2026-01-01T00:03:00Z')
    s.finish_attempt(aid,'SUCCESS')
    print('stale_finish_accepted=',s.attempts_for(lid,fp))
    wrong=s.ensure_job('A',0,'GRB_LIKE','PROFILE_GRB-r1','GRB_W1')
    print('cross_channel_job_created=',wrong)
    s.close()

base={'schema_version':'1','identity':{'diaObjectId':'A','episodeId':0},
      'provenance':{'raw_message_key':KEY,'received_utc':'2026-07-18T00:00:00Z','admitting_policy_version':'v'},
      'eligibility':{'ra_deg':1.0,'dec_deg':2.0,'epoch':{'mjd_tai':61000.0,'utc_iso':'2026-07-18T00:00:00Z','met_s':8e8}},
      'channel':'SN','t_ref':{'kind':'T_EXP','value_mjd_tai':61000.0,'revision':0},
      'classification':{'source':'x','category':'BANANA'}}
print('banana_event_valid=',schemas.is_valid('alertevent.schema',base))
print('positive_inf_decision=',scheduler.decide(1.0,scheduler.Horizons(1e9,1e9),float('inf')).value)

with tempfile.TemporaryDirectory() as td:
    m=Mirror(Path(td)/'m'); m.sync_file('week',lambda _:b'A'); s1=m.snapshot_sha256()
    m.sync_file('week',lambda _:b'B'); s2=m.snapshot_sha256()
    print('snapshot_changed=',s1"'!=s2,'"'old_snapshot_resolver=',hasattr(m,'path_for_snapshot') or hasattr(m,'open_snapshot'))

packet=json.loads(Path('code/tests/fixtures/rubin_alert_sample_v11_1.json').read_text())
packet['diaSource']['ra']=True; packet['diaSource']['diaObjectId']={}
avsc=avro_check.load_record_schema('code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaSource.avsc')
print('malformed_avro_problems=',avro_check.validate_record(packet['diaSource'],avsc),
      'extracted=',ingest.extract_eligibility(packet)[0]['diaObjectId'],ingest.extract_eligibility(packet)[0]['ra_deg'])

m=manifests.load('PROFILE_SN-r1'); edited=copy.deepcopy(m); edited['irfs']='CHANGED'
print('manifest_version_static=',m['manifest_version']==edited['manifest_version'],
      'content_hash_changed=',manifests.content_hash(m)"'!=manifests.content_hash(edited))
PY' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 300ms:
promotion_race= [('A', 'OK'), ('B', 'OK')] events= [('A',), ('B',)] raw_link= A
stale_finish_accepted= [('647ac9ae-204c-4e03-95f7-fc26f35e697e', 'DONE', 'SUCCESS')]
cross_channel_job_created= A/0/GRB_LIKE/PROFILE_GRB-r1/GRB_W1
banana_event_valid= True
positive_inf_decision= RUN_FINAL
snapshot_changed= True old_snapshot_resolver= False
malformed_avro_problems= [] extracted= {} 1.0
manifest_version_static= True content_hash_changed= True

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/bin/python3 - <<'PY'
import copy, json, sys, tempfile
from pathlib import Path
sys.path.insert(0,str(Path('code').resolve()))
from rubinlat import identity, schemas
from rubinlat.store import Store

K={'transport':'kafka','source':'s','topic':'t','partition':0,'offset':1}
E={'diaObjectId':'A','episodeId':0}
L={'event':E,'channel':'SN','profile_release':'PROFILE_SN-r1','window_slot':'SN_W1'}
report={'schema_version':'1','report_id':'12345678-1234-1234-1234-123456789abc','generated_utc':'2026-01-01T00:00:00Z',
 'subject':{'kind':'event','event':E,'channel':'SN'},
 'job_blocks':[{'logical_id':{'event':{'diaObjectId':'B','episodeId':0},'channel':'GRB_LIKE','profile_release':'PROFILE_GRB-r1','window_slot':'GRB_W1'},
  'revision_fingerprint_sha256':'c'*64,'finality':'FINAL','latest_outcome':'SUCCESS','revision_status':'ACTIVE','superseded_by':None,
  'trials_context':{'windows_searched':1,'profiles_searched':1}}],
 'data_horizon_utc':'2026-01-01T00:00:00Z',
 'regeneration':{'input_sha256s':[],'pipeline_version':'x','analysis_manifest_versions':[]}}
print('mismatched_empty_event_report_valid=',schemas.is_valid('report.schema',report))

result={'schema_version':'1','attempt_id':'12345678-1234-1234-1234-123456789abc','logical_id':L,
 'revision_fingerprint_sha256':'c'*64,'outcome':'SUCCESS',
 'data_horizon':{'ft1_last_event_met':2,'ft2_last_met':2,'snapshot_utc':'2026-01-01T00:00:00Z'},
 'exposure_s':None,
 'likelihood':{'ts':1,'convergence':{'converged':True,'target_norm_at_lower_bound':False,'nuisance_params_at_bound':[],'residuals_ok':True}}}
print('success_null_exposure_valid=',schemas.is_valid('result.schema',result))
result['exposure_s']=0
print('success_zero_exposure_valid=',schemas.is_valid('result.schema',result))

with tempfile.TemporaryDirectory() as td:
 s=Store(str(Path(td)/'x.db'))
 r=s.ingest_raw(K,'a'*64,'2026-01-01T00:00:00Z','f','v',None)
 r2=s.ingest_raw(K,'b'*64,'2026-01-02T00:00:00Z','other','v2',['ra'])
 row=s.db.execute('select payload_sha256,received_utc,filter_name,policy_version,state from raw_messages').fetchone()
 print('conflicting_duplicate=',r2.duplicate,'persisted=',row)
 s.close()

with tempfile.TemporaryDirectory() as td:
 s=Store(str(Path(td)/'x.db'))
 k=identity.kafka_key('s','t',0,2)
 r=s.ingest_raw(k,'a'*64,'2026-01-01T00:00:00Z','f','v',['diaObjectId'])
 r2=s.ingest_raw(k,'b'*64,'2026-01-02T00:00:00Z','f','v',None)
 print('enriched_reingest_state=',r2.state,'duplicate=',r2.duplicate,
       'stored_hash=',s.db.execute('select payload_sha256 from raw_messages').fetchone()[0][:1])
 s.close()
PY" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
mismatched_empty_event_report_valid= True
success_null_exposure_valid= True
success_zero_exposure_valid= True
conflicting_duplicate= True persisted= ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '2026-01-01T00:00:00Z', 'f', 'v', 'RECEIVED')
enriched_reingest_state= INCOMPLETE duplicate= True stored_hash= a

exec
/bin/zsh -lc 'tail -n 180 audits/M1a_contracts/run2/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    76	    </spatialModel>
    77	  </source>
    78	</source_library>
    79	""")
    80	
    81	
    82	def add_4fgl(model_path, ra, dec, out_path, src_radius_deg=18.0):
    83	    """Append frozen 4FGL-DR4 point sources within src_radius_deg (gtburst roi+8=18),
    84	    read directly from the catalog FITS (no fermipy) via the project's add_4fgl module."""
    85	    import sys as _sys
    86	    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    87	    from add_4fgl import build_4fgl_blocks
    88	    blocks, n = build_4fgl_blocks(CATALOG_FITS, ra, dec, src_radius_deg, exclude_radius=0.1)
    89	    tree = ET.parse(model_path); root = tree.getroot()
    90	    for blk in blocks:
    91	        root.append(ET.fromstring(blk))
    92	    tree.write(out_path)
    93	    return n
    94	
    95	
    96	def strip_grb(xml_in, out_path, name):
    97	    tree = ET.parse(xml_in); root = tree.getroot()
    98	    n = 0
    99	    for s in list(root.findall("source")):
   100	        if s.get("name") == name:
code/vendor/PROVENANCE.md
code/vendor/VENDOR_SHA256.txt
code/vendor/lat_loc/lat_sigma_sys/README.md
code/vendor/lat_loc/lat_sigma_sys/__init__.py
code/vendor/lat_loc/lat_sigma_sys/__pycache__/__init__.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/__pycache__/core.cpython-312.pyc
code/vendor/lat_loc/lat_sigma_sys/cli.py
code/vendor/lat_loc/lat_sigma_sys/core.py
code/vendor/lat_loc/lat_sigma_sys/data/__init__.py
code/vendor/lat_loc/lat_sigma_sys/data/posterior.npz
code/vendor/lat_loc/lat_sigma_sys/data/posterior_enhanced_v0.1.npz
code/vendor/lat_loc/localize_validated.py

codex
The core rewrites are present, but several “fixed” paths still fail under adversarial state transitions: promotion has a transactional race, reclaimed leases are not fenced, and the vertical slice analyzes a different mirror snapshot than the revision fingerprint records. I’m reproducing those edge cases directly before assigning final statuses.
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/bin/python3 - <<'PY'
import copy, json, sys, tempfile, threading
from pathlib import Path
sys.path.insert(0, str(Path('code').resolve()))
from rubinlat import identity, scheduler, schemas, avro_check, ingest, manifests
from rubinlat.store import Store
from rubinlat.mirror import Mirror

KEY = identity.kafka_key('lasair','t',0,1)
def event(dia='A', channel='SN', received='2026-07-18T00:00:00Z', policy='v'):
    return {'schema_version':'1','identity':{'diaObjectId':dia,'episodeId':0},
      'provenance':{'raw_message_key':KEY,'received_utc':received,'admitting_policy_version':policy},
      'eligibility':{'ra_deg':1.0,'dec_deg':2.0,'epoch':{'mjd_tai':61000.0,'utc_iso':'2026-07-18T00:00:00Z','met_s':8e8}},
      'channel':channel,'t_ref':{'kind':'T_EXP' if channel=='SN' else 'T_ALERT','value_mjd_tai':61000.0,'revision':0}}

with tempfile.TemporaryDirectory() as td:
    p=str(Path(td)/'race.db')
    seed=Store(p); rr=seed.ingest_raw(KEY,'a'*64,'2026-07-18T00:00:00Z','f','v',None); seed.close()
    barrier=threading.Barrier(2); outcomes=[]
    def worker(dia):
        s=Store(p); hit=[False]
        def trace(sql):
            if sql == 'BEGIN IMMEDIATE' and not hit[0]:
                hit[0]=True; barrier.wait()
        s.db.set_trace_callback(trace)
        try:
            s.promote(rr.key_str,event(dia),'2026-07-18T00:00:05Z'); outcomes.append((dia,'OK'))
        except Exception as e: outcomes.append((dia,type(e).__name__))
        s.close()
    ts=[threading.Thread(target=worker,args=(d,)) for d in ('A','B')]
    [t.start() for t in ts]; [t.join() for t in ts]
    chk=Store(p)
    events=chk.db.execute('select dia_object_id from events order by dia_object_id').fetchall()
    link=chk.db.execute('select promoted_dia from raw_messages').fetchone()[0]
    print('promotion_race=',sorted(outcomes),'events=',events,'raw_link=',link)
    chk.close()

with tempfile.TemporaryDirectory() as td:
    s=Store(str(Path(td)/'lease.db'))
    rr=s.ingest_raw(KEY,'a'*64,'2026-07-18T00:00:00Z','f','v',None); s.promote(rr.key_str,event(),'2026-07-18T00:00:05Z')
    lid=s.ensure_job('A',0,'SN','PROFILE_SN-r1','SN_W1')
    x={'seed_ra_deg':1.0,'seed_dec_deg':2.0,'t_ref_value_mjd_tai':61000.0,'t_ref_revision':0,
       'window_start_met':1.0,'window_stop_met':2.0,'data_snapshot_sha256':'b'*64,
       'analysis_manifest_version':'PROFILE_SN-r1/1','catalog_versions':{}}
    fp,_=s.add_revision(lid,x); aid=s.new_attempt(lid,fp)
    s.claim_attempt('old','2026-01-01T00:00:00Z','2026-01-01T00:01:00Z')
    s.requeue_stale('2026-01-01T00:02:00Z'); s.claim_attempt('new','2026-01-01T00:02:01Z','2026-01-01T00:03:00Z')
    s.finish_attempt(aid,'SUCCESS')
    print('stale_finish_accepted=',s.attempts_for(lid,fp))
    wrong=s.ensure_job('A',0,'GRB_LIKE','PROFILE_GRB-r1','GRB_W1')
    print('cross_channel_job_created=',wrong)
    s.close()

base={'schema_version':'1','identity':{'diaObjectId':'A','episodeId':0},
      'provenance':{'raw_message_key':KEY,'received_utc':'2026-07-18T00:00:00Z','admitting_policy_version':'v'},
      'eligibility':{'ra_deg':1.0,'dec_deg':2.0,'epoch':{'mjd_tai':61000.0,'utc_iso':'2026-07-18T00:00:00Z','met_s':8e8}},
      'channel':'SN','t_ref':{'kind':'T_EXP','value_mjd_tai':61000.0,'revision':0},
      'classification':{'source':'x','category':'BANANA'}}
print('banana_event_valid=',schemas.is_valid('alertevent.schema',base))
print('positive_inf_decision=',scheduler.decide(1.0,scheduler.Horizons(1e9,1e9),float('inf')).value)

with tempfile.TemporaryDirectory() as td:
    m=Mirror(Path(td)/'m'); m.sync_file('week',lambda _:b'A'); s1=m.snapshot_sha256()
    m.sync_file('week',lambda _:b'B'); s2=m.snapshot_sha256()
    print('snapshot_changed=',s1"'!=s2,'"'old_snapshot_resolver=',hasattr(m,'path_for_snapshot') or hasattr(m,'open_snapshot'))

packet=json.loads(Path('code/tests/fixtures/rubin_alert_sample_v11_1.json').read_text())
packet['diaSource']['ra']=True; packet['diaSource']['diaObjectId']={}
avsc=avro_check.load_record_schema('code/tests/fixtures/avsc_v11_1/lsst.v11_1.diaSource.avsc')
print('malformed_avro_problems=',avro_check.validate_record(packet['diaSource'],avsc),
      'extracted=',ingest.extract_eligibility(packet)[0]['diaObjectId'],ingest.extract_eligibility(packet)[0]['ra_deg'])

m=manifests.load('PROFILE_SN-r1'); edited=copy.deepcopy(m); edited['irfs']='CHANGED'
print('manifest_version_static=',m['manifest_version']==edited['manifest_version'],
      'content_hash_changed=',manifests.content_hash(m)"'!=manifests.content_hash(edited))
PY' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 300ms:
promotion_race= [('A', 'OK'), ('B', 'OK')] events= [('A',), ('B',)] raw_link= A
stale_finish_accepted= [('647ac9ae-204c-4e03-95f7-fc26f35e697e', 'DONE', 'SUCCESS')]
cross_channel_job_created= A/0/GRB_LIKE/PROFILE_GRB-r1/GRB_W1
banana_event_valid= True
positive_inf_decision= RUN_FINAL
snapshot_changed= True old_snapshot_resolver= False
malformed_avro_problems= [] extracted= {} 1.0
manifest_version_static= True content_hash_changed= True

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/bin/python3 - <<'PY'
import copy, json, sys, tempfile
from pathlib import Path
sys.path.insert(0,str(Path('code').resolve()))
from rubinlat import identity, schemas
from rubinlat.store import Store

K={'transport':'kafka','source':'s','topic':'t','partition':0,'offset':1}
E={'diaObjectId':'A','episodeId':0}
L={'event':E,'channel':'SN','profile_release':'PROFILE_SN-r1','window_slot':'SN_W1'}
report={'schema_version':'1','report_id':'12345678-1234-1234-1234-123456789abc','generated_utc':'2026-01-01T00:00:00Z',
 'subject':{'kind':'event','event':E,'channel':'SN'},
 'job_blocks':[{'logical_id':{'event':{'diaObjectId':'B','episodeId':0},'channel':'GRB_LIKE','profile_release':'PROFILE_GRB-r1','window_slot':'GRB_W1'},
  'revision_fingerprint_sha256':'c'*64,'finality':'FINAL','latest_outcome':'SUCCESS','revision_status':'ACTIVE','superseded_by':None,
  'trials_context':{'windows_searched':1,'profiles_searched':1}}],
 'data_horizon_utc':'2026-01-01T00:00:00Z',
 'regeneration':{'input_sha256s':[],'pipeline_version':'x','analysis_manifest_versions':[]}}
print('mismatched_empty_event_report_valid=',schemas.is_valid('report.schema',report))

result={'schema_version':'1','attempt_id':'12345678-1234-1234-1234-123456789abc','logical_id':L,
 'revision_fingerprint_sha256':'c'*64,'outcome':'SUCCESS',
 'data_horizon':{'ft1_last_event_met':2,'ft2_last_met':2,'snapshot_utc':'2026-01-01T00:00:00Z'},
 'exposure_s':None,
 'likelihood':{'ts':1,'convergence':{'converged':True,'target_norm_at_lower_bound':False,'nuisance_params_at_bound':[],'residuals_ok':True}}}
print('success_null_exposure_valid=',schemas.is_valid('result.schema',result))
result['exposure_s']=0
print('success_zero_exposure_valid=',schemas.is_valid('result.schema',result))

with tempfile.TemporaryDirectory() as td:
 s=Store(str(Path(td)/'x.db'))
 r=s.ingest_raw(K,'a'*64,'2026-01-01T00:00:00Z','f','v',None)
 r2=s.ingest_raw(K,'b'*64,'2026-01-02T00:00:00Z','other','v2',['ra'])
 row=s.db.execute('select payload_sha256,received_utc,filter_name,policy_version,state from raw_messages').fetchone()
 print('conflicting_duplicate=',r2.duplicate,'persisted=',row)
 s.close()

with tempfile.TemporaryDirectory() as td:
 s=Store(str(Path(td)/'x.db'))
 k=identity.kafka_key('s','t',0,2)
 r=s.ingest_raw(k,'a'*64,'2026-01-01T00:00:00Z','f','v',['diaObjectId'])
 r2=s.ingest_raw(k,'b'*64,'2026-01-02T00:00:00Z','f','v',None)
 print('enriched_reingest_state=',r2.state,'duplicate=',r2.duplicate,
       'stored_hash=',s.db.execute('select payload_sha256 from raw_messages').fetchone()[0][:1])
 s.close()
PY" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
mismatched_empty_event_report_valid= True
success_null_exposure_valid= True
success_zero_exposure_valid= True
conflicting_duplicate= True persisted= ('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', '2026-01-01T00:00:00Z', 'f', 'v', 'RECEIVED')
enriched_reingest_state= INCOMPLETE duplicate= True stored_hash= a


exec
/bin/zsh -lc "grep -c '"'^https://'"' env/threeML.conda-explicit.lock; rg -ni 'threeml|fermipy' env/threeML.conda-explicit.lock env/threeML.lock.yml; test -e code/vendor/lat_loc/add_4fgl.py; echo add_4fgl_present="'$?; test -e code/vendor/data/gll_psc_v35.fit; echo default_catalog_present=$?' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
265
env/threeML.lock.yml:1:name: threeML
env/threeML.lock.yml:7:  - threeml
env/threeML.lock.yml:304:      - threeml==2.5.0
env/threeML.lock.yml:306:prefix: /Users/salim/anaconda3/envs/threeML
add_4fgl_present=1
default_catalog_present=1

codex
The supplied manifest hash matches exactly, all 51 listed artifact hashes verify, and the exact requested command completed with `93 passed in 0.57s`.

### Run-1 resolution table

| # | Status | Substantive judgment |
|---|---|---|
| 1 | **PARTIAL — Critical** | `RECEIVED`, promotion validation, and jobs-require-events exist. However, promotion checks state before `BEGIN IMMEDIATE`; a synchronized race let one RawMessage promote successfully into two Events. Only the raw key is compared—not stored receipt time, policy, or payload provenance ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:133)). |
| 2 | **PARTIAL — Major** | Composite `(logical_id, fingerprint)` revision/FK scoping is fixed. The frozen LATJob contract still accepts a fingerprint unrelated to `execution_input`; its golden test uses such a value and only the vertical slice manually asserts equality ([latjob.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/latjob.schema.json:26), [test_schemas.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_schemas.py:40)). |
| 3 | **RESOLVED** | Raw-message keys use sorted compact canonical JSON; delimiter-collision probes remain distinct ([identity.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/identity.py:44)). |
| 4 | **PARTIAL — Major** | Taxonomy constants, per-channel gaps, and receipt sequence storage were added. But AlertEvent still accepts arbitrary categories such as `BANANA`; the object log lacks category/detectability history, and `episode_id` plus all decision inputs remain caller-supplied ([alertevent.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/alertevent.schema.json:34), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:200), [test_episode_log.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_episode_log.py:36)). |
| 5 | **RESOLVED** | New revisions supersede both ACTIVE and EXHAUSTED revisions, and LATJob/report schemas require a successor pointer for SUPERSEDED entries ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:229), [report.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/report.schema.json:109)). |
| 6 | **PARTIAL — Major** | N3’s UL rule, event-report horizon/manifest fields, and `FormatChecker` are genuinely active. Reports nevertheless validate when subject and job identities/channels disagree and when input/manifest arrays are empty; impossible attempt lifecycle/outcome combinations also validate ([report.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/report.schema.json:36), [schemas.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/schemas.py:28)). |
| 7 | **PARTIAL — Major** | Claim/lease/requeue and transactional capacity exist; the cap test uses two processes. An external SIGKILL probe recovered the same attempt, but the committed tests never SIGKILL—one merely stops finishing and another uses `del s`. Lease completion also lacks ownership fencing ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:309), [test_store_scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_store_scheduler.py:149)). |
| 8 | **PARTIAL — Major** | `None`, NaN, negative, zero, and FakeClock behavior improved. Positive infinity still returns `RUN_FINAL`, while a SUCCESS Result validates with null or zero exposure despite the documented finite-positive requirement ([scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/scheduler.py:40), [result.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/result.schema.json:118)). |
| 9 | **PARTIAL — Critical** | Content-addressed blobs, old-byte retention, corruption detection, and healing work. But snapshot hashes have no retained immutable manifest/resolver; `path_for()` always follows the mutable current pointer. Consequently an old revision cannot reconstruct its recorded snapshot ([mirror.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/mirror.py:45)). |
| 10 | **PARTIAL — Major** | A real 265-package explicit lock exists. The Dockerfile ignores it and uses the old export plus an unpinned fallback; the explicit lock omits pip-installed `threeml` and fermipy. The vendored localizer imports missing `add_4fgl.py`, defaults to a missing catalog, and its checksum file contains an invalid self-hash ([Dockerfile](/Users/salim/Desktop/Projects/RubinLAT/env/Dockerfile:3), [localize_validated.py](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/localize_validated.py:82), [VENDOR_SHA256.txt](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/VENDOR_SHA256.txt:1)). |
| 11 | **PARTIAL — Major** | Schema, loader, bad-residual rule, and an SN deviation block exist. The advertised content/version binding is not implemented: edits change `content_sha256` while `version_of()` remains `.../1`. Critical manifest sections are weakly typed, and the deviation block omits the single-zmax simplification ([manifests.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/manifests.py:29), [manifest.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/manifest.schema.json:21)). |
| 12 | **PARTIAL — Major** | Official pinned v11.1 `.avsc` files and hashes are present. Validation is shallow, nonrecursive, and never called by production ingest or the vertical slice. A boolean RA and object-valued `diaObjectId` passed validation and became `1.0` and `"{}"`. The values remain synthetic and the null fixture hand-derived ([avro_check.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/avro_check.py:52), [test_avro_check.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_avro_check.py:46), [PROVENANCE.md](/Users/salim/Desktop/Projects/RubinLAT/code/tests/fixtures/PROVENANCE.md:74)). |
| 13 | **PARTIAL — Major** | The supplied checksum, all listed hashes, verbatim M1a text, and executable rerun script are correct. The manifest omits the environment export actually consumed by Docker and the SN provenance note; it quotes `93 passed` without a retained raw-output path or required environment/package identification ([MANIFEST.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run2/MANIFEST.md:62), [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:18)). |

### New findings

1. **Critical — The vertical slice fingerprints the early mirror snapshot but analyzes and reports the later snapshot.** Action: retain snapshot manifests keyed by hash and require all analysis/report inputs to resolve through the revision’s exact snapshot ([test_vertical_slice.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_vertical_slice.py:80)).

2. **Major — Raw packets are not durably bound to promotion.** Only a caller-supplied hash is stored; changed-payload duplicates are silently accepted, and enriched re-ingest remains permanently INCOMPLETE with its old hash. Action: persist exact bytes/blob references, reject conflicting replays, and implement transactional `INCOMPLETE → RECEIVED → PROMOTED`.

3. **Major — Lease reclamation is unfenced.** A stale worker can finish another worker’s reclaimed attempt; queued work for SUPERSEDED/EXHAUSTED revisions remains claimable, and lease timestamps are compared lexically. Action: use claim-generation tokens with owner-CAS completion, numeric UTC instants, and ACTIVE-revision filtering.

4. **Major — Event-to-job channel integrity is unenforced.** A conflicting same-identity event is silently discarded while its message is marked PROMOTED, and an SN Event can create a GRB job. Action: reject conflicting Event documents and enforce event/channel/profile/window compatibility.

`KNOWN_LIMITS.md` is candid about the analysis stub, absent live services, synthetic fixture values, version drift, unbuilt container, and limited Avro checker. It is not complete: it omits the promotion race, one-way enrichment, snapshot non-resolution and slice mismatch, lease fencing/inactive-work defects, broken vendor chain, unused/incomplete explicit lock, nonbinding manifest versions, missing ingest validation gate, and bundle-input/raw-output omissions. Its claims that exposure is fail-closed and level-0 persistence/idempotence are therefore overstated.

Blocking count: 11 carry-over findings remain partial, plus 4 distinct new findings.

VERDICT: FAIL (blocking findings: 15)
tokens used
150,102
The supplied manifest hash matches exactly, all 51 listed artifact hashes verify, and the exact requested command completed with `93 passed in 0.57s`.

### Run-1 resolution table

| # | Status | Substantive judgment |
|---|---|---|
| 1 | **PARTIAL — Critical** | `RECEIVED`, promotion validation, and jobs-require-events exist. However, promotion checks state before `BEGIN IMMEDIATE`; a synchronized race let one RawMessage promote successfully into two Events. Only the raw key is compared—not stored receipt time, policy, or payload provenance ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:133)). |
| 2 | **PARTIAL — Major** | Composite `(logical_id, fingerprint)` revision/FK scoping is fixed. The frozen LATJob contract still accepts a fingerprint unrelated to `execution_input`; its golden test uses such a value and only the vertical slice manually asserts equality ([latjob.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/latjob.schema.json:26), [test_schemas.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_schemas.py:40)). |
| 3 | **RESOLVED** | Raw-message keys use sorted compact canonical JSON; delimiter-collision probes remain distinct ([identity.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/identity.py:44)). |
| 4 | **PARTIAL — Major** | Taxonomy constants, per-channel gaps, and receipt sequence storage were added. But AlertEvent still accepts arbitrary categories such as `BANANA`; the object log lacks category/detectability history, and `episode_id` plus all decision inputs remain caller-supplied ([alertevent.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/alertevent.schema.json:34), [store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:200), [test_episode_log.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_episode_log.py:36)). |
| 5 | **RESOLVED** | New revisions supersede both ACTIVE and EXHAUSTED revisions, and LATJob/report schemas require a successor pointer for SUPERSEDED entries ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:229), [report.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/report.schema.json:109)). |
| 6 | **PARTIAL — Major** | N3’s UL rule, event-report horizon/manifest fields, and `FormatChecker` are genuinely active. Reports nevertheless validate when subject and job identities/channels disagree and when input/manifest arrays are empty; impossible attempt lifecycle/outcome combinations also validate ([report.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/report.schema.json:36), [schemas.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/schemas.py:28)). |
| 7 | **PARTIAL — Major** | Claim/lease/requeue and transactional capacity exist; the cap test uses two processes. An external SIGKILL probe recovered the same attempt, but the committed tests never SIGKILL—one merely stops finishing and another uses `del s`. Lease completion also lacks ownership fencing ([store.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/store.py:309), [test_store_scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_store_scheduler.py:149)). |
| 8 | **PARTIAL — Major** | `None`, NaN, negative, zero, and FakeClock behavior improved. Positive infinity still returns `RUN_FINAL`, while a SUCCESS Result validates with null or zero exposure despite the documented finite-positive requirement ([scheduler.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/scheduler.py:40), [result.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/result.schema.json:118)). |
| 9 | **PARTIAL — Critical** | Content-addressed blobs, old-byte retention, corruption detection, and healing work. But snapshot hashes have no retained immutable manifest/resolver; `path_for()` always follows the mutable current pointer. Consequently an old revision cannot reconstruct its recorded snapshot ([mirror.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/mirror.py:45)). |
| 10 | **PARTIAL — Major** | A real 265-package explicit lock exists. The Dockerfile ignores it and uses the old export plus an unpinned fallback; the explicit lock omits pip-installed `threeml` and fermipy. The vendored localizer imports missing `add_4fgl.py`, defaults to a missing catalog, and its checksum file contains an invalid self-hash ([Dockerfile](/Users/salim/Desktop/Projects/RubinLAT/env/Dockerfile:3), [localize_validated.py](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/localize_validated.py:82), [VENDOR_SHA256.txt](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/VENDOR_SHA256.txt:1)). |
| 11 | **PARTIAL — Major** | Schema, loader, bad-residual rule, and an SN deviation block exist. The advertised content/version binding is not implemented: edits change `content_sha256` while `version_of()` remains `.../1`. Critical manifest sections are weakly typed, and the deviation block omits the single-zmax simplification ([manifests.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/manifests.py:29), [manifest.schema.json](/Users/salim/Desktop/Projects/RubinLAT/code/schemas/manifest.schema.json:21)). |
| 12 | **PARTIAL — Major** | Official pinned v11.1 `.avsc` files and hashes are present. Validation is shallow, nonrecursive, and never called by production ingest or the vertical slice. A boolean RA and object-valued `diaObjectId` passed validation and became `1.0` and `"{}"`. The values remain synthetic and the null fixture hand-derived ([avro_check.py](/Users/salim/Desktop/Projects/RubinLAT/code/rubinlat/avro_check.py:52), [test_avro_check.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_avro_check.py:46), [PROVENANCE.md](/Users/salim/Desktop/Projects/RubinLAT/code/tests/fixtures/PROVENANCE.md:74)). |
| 13 | **PARTIAL — Major** | The supplied checksum, all listed hashes, verbatim M1a text, and executable rerun script are correct. The manifest omits the environment export actually consumed by Docker and the SN provenance note; it quotes `93 passed` without a retained raw-output path or required environment/package identification ([MANIFEST.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run2/MANIFEST.md:62), [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:18)). |

### New findings

1. **Critical — The vertical slice fingerprints the early mirror snapshot but analyzes and reports the later snapshot.** Action: retain snapshot manifests keyed by hash and require all analysis/report inputs to resolve through the revision’s exact snapshot ([test_vertical_slice.py](/Users/salim/Desktop/Projects/RubinLAT/code/tests/test_vertical_slice.py:80)).

2. **Major — Raw packets are not durably bound to promotion.** Only a caller-supplied hash is stored; changed-payload duplicates are silently accepted, and enriched re-ingest remains permanently INCOMPLETE with its old hash. Action: persist exact bytes/blob references, reject conflicting replays, and implement transactional `INCOMPLETE → RECEIVED → PROMOTED`.

3. **Major — Lease reclamation is unfenced.** A stale worker can finish another worker’s reclaimed attempt; queued work for SUPERSEDED/EXHAUSTED revisions remains claimable, and lease timestamps are compared lexically. Action: use claim-generation tokens with owner-CAS completion, numeric UTC instants, and ACTIVE-revision filtering.

4. **Major — Event-to-job channel integrity is unenforced.** A conflicting same-identity event is silently discarded while its message is marked PROMOTED, and an SN Event can create a GRB job. Action: reject conflicting Event documents and enforce event/channel/profile/window compatibility.

`KNOWN_LIMITS.md` is candid about the analysis stub, absent live services, synthetic fixture values, version drift, unbuilt container, and limited Avro checker. It is not complete: it omits the promotion race, one-way enrichment, snapshot non-resolution and slice mismatch, lease fencing/inactive-work defects, broken vendor chain, unused/incomplete explicit lock, nonbinding manifest versions, missing ingest validation gate, and bundle-input/raw-output omissions. Its claims that exposure is fail-closed and level-0 persistence/idempotence are therefore overstated.

Blocking count: 11 carry-over findings remain partial, plus 4 distinct new findings.

VERDICT: FAIL (blocking findings: 15)
