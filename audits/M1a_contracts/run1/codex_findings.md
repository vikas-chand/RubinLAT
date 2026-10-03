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
              pointer; INCOMPLETE events get an ingest-level notice instead.
            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
                (finding map → gtfindsrc behind the stability gate)
              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
                later release — r1's simplification is why the M1b TS gate is
                widened  [N10]
            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
            "detection" must beat the known-source hypothesis  [F3]
            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
            normalization resting at its non-negative lower boundary is the EXPECTED
            null outcome and routes to the UL path, not FAILED.
            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
            carries: data horizon, input checksums, manifest version, the revision's
            (finality, latest-attempt outcome, status) per §4 [N8,N11],
            supersession pointer, trials context; INCOMPLETE raw messages render
            as message-level ingest notices  [F11,F12]
audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
```

## 5. Identity, time, and schemas [F9]

- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
  every derived time names its scale.  `AlertEvent` also records the RECEIPT
  timestamp, the FULL tagged RawMessage identity of §4 level 0 (for Kafka:
  source, topic, partition, offset) as its promotion provenance,
  and the filter/policy version that admitted it [F9].
- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
  the channel's detectability threshold (G per channel, default 30 d, frozen in the
  M1a schema doc), or (b) the admitting classification changes category with
  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
  Episode decisions use a single ordering authority: the locally persisted,
  receipt-ordered event log per object (cross-broker ties broken by receipt order;
  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
  per §4 [N2,N11].
- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
  ra/dec, and an observation epoch.  Missing any → message-level state
  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
  silently dropped, never promoted, never scheduled, never a job attempt.
- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
  are versioned JSON-schema files in `code/schemas/`, frozen per release; all
  NON-eligibility packet fields are optional [F7].

## 6. Detection gates — two, not one [F4]

- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
- **Science gate** (external): post-trials significance given the channel's search
  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
  **human review** — required before any GCN-style text is emitted.

## 7. Multiplet ("triplet") search — statistical requirements [F5]

M2a delivers a pre-registered design doc (audited before implementation) specifying:
the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
radius scales; overlapping-cluster handling), the trials budget, and the false-alert
rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
on the FAR curve, held-out control fields, and injection–recovery per event-class
profile. Extended event class is in scope for evaluation (public; FSSC event-data
guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].

## 8. Reproducibility & environment [F11,F16]

- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
  only from immutable snapshots referenced by hash.
- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
  file and a container recipe. Reused code from LAT_Localization_Systematics is
  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
  the source project is not a git repo.

## 9. Milestones (each ends with a codex audit; quantitative exit criteria)

- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
  ✅ **PASSED 2026-07-17, audit run 8** (trail: 15→11→1→1→1→1→1→PASS;
  `audits/M0_design/run1..8/`).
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
- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
  position within 0.1° of XRT; empty-field UL present with converged fit; injected
  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
  66-burst table), the minimum injection-recovery efficiency with CI at stated
  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
  bound), and the diagnostic tolerances for the Xing quadruplet.
- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
  finality values, an EXHAUSTED revision, a superseded-revision banner, and a
  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
  regenerates any report byte-identically from its manifest+hashes.
- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
  until the count is met); zero event loss vs broker replay cross-check; consumer
  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
  episode logic exercised by **deterministic replay of a recorded re-brightening
  fixture** (not a chance live one); all events persisted locally.
- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
  14-day live soak with ≥20 completed jobs (extend until met) — job fires ≤ 30 min
  after its run conditions become true; FINAL report ≤ 24 h after the finality
  watermark (§4) is reached; kill/restart and 24-h-backlog drills pass;
  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; a
  queue-overload drill (2× depth cap) exercises the backpressure policy [F14];
  monitoring dashboards + alerting live.
- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
  sign-off recorded.

## 10. Audit-response map (run 1 → v2)

Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
lifecycle/outcome/finality,
§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
N12→header + protocol-version labels · F9→§5 ordering authority + classification
hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
bundle: manifest-bound prompt + instantiated rerun command.
Run 4 (v5): N11 residue→§4 stable window SLOTS across T_exp revisions; fingerprint =
canonical execution-input record incl. seed RA/Dec + reference epoch; revision-level
EXHAUSTED separated from attempt FAILED; §9-M3 fixtures updated · F15/N7→run-5
RERUN.sh (executable, hashed — no quoting ambiguity) · N12→§4 audit/ label v3,
protocol run<K>/ naming.
Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE with states
PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
eligibility fields exist; §5, report/, §9-M3 relabeled message-level ·
F15/N7→protocol canonical command = the bundle's RERUN.sh · N12→run-bundle
KNOWN_LIMITS labels.
Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
inventory; §9-M1a freezes all FIVE identities and the vertical slice starts at
RawMessage with cross-partition-collision, promotion, quarantine, and
dead-letter tests.

## 11. Risks (unchanged from v1 where still true)

Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
early in LSST ops; latency expectation management (report states its data horizon);
SOURCE-vs-Extended class choice justified by injections in M2b.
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
# M1a run-1 manifest (2026-07-18 12:47 CDT)

Audited files (SHA256):
804bebb96808da9f54c74cb38646856e350f12ea1680fdda0fa048753077ac62  PROJECT_BRIEF.md
4c1e9988301e680d85e555c3a4da559f37f82820af09f7925bc2c8462bdd57a5  code/schemas/alertevent.schema.json
0bc7fb4fa2ef89e33d48babd37d1e77034e6e57ed60a0bd2e98af1c51c20f352  code/schemas/common.defs.json
76f1e8826a4af5f6f26e89669f987e2958906c6011df5af8f7382dab11c27435  code/schemas/latjob.schema.json
84aea562bd1785eb5d73ca34a1bb587ee93327efc85604314ebbc7c0722b3b6b  code/schemas/rawmessage.schema.json
8ef389cbf7ad2581dbc8a38adde3de6fea35fcdda81aad984c882a8e738d8da9  code/schemas/report.schema.json
3c5a096d73ffe1168e78de2397e5ae3ddce33c5c4f90f5e3667f7ef6da0c68c6  code/schemas/result.schema.json
cb557439aefd2856a209066d26273d9fdc38f09f98a264e228df6db17b84bb1e  code/manifests/PROFILE_GRB-r1.yaml
37cdcb5ee7921663a278fff5624db5eccd4ddfdbdaa95a8fc53013217e01e090  code/manifests/PROFILE_SN-r1.yaml
4370fbe70daccff6a49eabaa0ce3460c3522d37bb347531710c4473dc7b4bcf8  code/rubinlat/__init__.py
6f25620818b5c5ea34d125fee13440cfa82b9795032e380e20f4c86101e960db  code/rubinlat/identity.py
c2aace11fe1c2df579dee507803121cf35b46599dcc7408779dacc303f0f9144  code/rubinlat/ingest.py
921db8cbffc024c9028188edfc766a0e3a9c96c718339e1c20238e42987ab5d6  code/rubinlat/mirror.py
786f00a4b4eeafa9c5eb82a201f79bd71b375f622379586ba5f79ce440b47082  code/rubinlat/observability.py
ee3be5578ad26849cb003448a88626d97ea5c5d7c3a5a3f59a5dffe756736ee1  code/rubinlat/scheduler.py
b18e1da57cf20a09fc962c045e58edb17475471627494ff9987c4d61fd0fbb45  code/rubinlat/schemas.py
527d7bd4dd95a1f15521eb6e3f2ed6ee33915222af08c58207f91998a7b4faf8  code/rubinlat/store.py
f623f48f47e32ad66803f6767e8241a84df7fcc4aa40d221add6cb4910e52f5d  code/rubinlat/timescale.py
def9a7b68d294fb10927d4c2c022638b95b4c555d7945ff0cdcbd81197ef978f  code/tests/test_identity.py
1b2564c449f29cec06b4c2ba2f6ed8fd947e846b6d1d2e5018340b0ae9eaaa45  code/tests/test_mirror.py
79f865270c441e29f7b38aaa2f4848fc5aa0a47396d8b1040e1d600139a470dc  code/tests/test_observability.py
7b05cf1273aa6cfc84a6494177bf02ff3f498bdb9c43382b95b14f6fda743213  code/tests/test_schemas.py
b5e050d7baa5710818231462e595d543dd4a84545b9767978277d0de3cfe6bf1  code/tests/test_store_scheduler.py
7ed9a9f282f15a5ab94abf463ffdb897fead3cb6b29a01fcf1cc7a6100db84bb  code/tests/test_timescale.py
f74fea3f5fee79602dcca14f48592b3b68df6fbb53c640bf38b6382d21285166  code/tests/test_vertical_slice.py
8aa0d1fab1addd1acc1f521723dc0ec6d28704cbd8a24f9adb81f3018b40b6c5  code/tests/fixtures/PROVENANCE.md
9b9227785ae1e06286c7411843b4ac96ef7101b617bbacd84cadfa17d8bce7db  code/tests/fixtures/rubin_alert_sample_v11_1.json
8386d4c167f5b0fd426e82f1557579b686255f3ad05a8f75507a62dfd0c523c5  code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json
7683a9cb4709421bdefd475b1f9c94416758a282ff248e6cb912ee2dfc99c5bb  code/tests/fixtures/rubin_alert_sample_v7_4.json
2a01c599defb841eb20cb23269462f5b707134406d48bd91a9343d8f3b1d003b  env/threeML.lock.yml
4a3217fc42c59fd915be500b1e5547789efc781133e854a617c6cc67fbc6598d  env/Dockerfile

Test command + result at bundle time:
  cd code && /Users/salim/anaconda3/bin/python3 -m pytest tests/ -q  -> "66 passed"

Rerun: execute audits/M1a_contracts/run1/RERUN.sh from the project root.
Environment: tests via /Users/salim/anaconda3/bin/python3 (3.12); codex gpt-5.6-sol @ ultra
#!/bin/zsh
# Exact reproduction of M1a audit run 1. Run from the RubinLAT project root.
set -e
RUN=audits/M1a_contracts/run1
MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
codex exec --skip-git-repo-check --sandbox workspace-write \
  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
  < /dev/null > $RUN/codex_findings.md 2>&1

exec
/bin/zsh -lc 'for f in code/schemas/*.json code/rubinlat/*.py; do echo "FILE $f"; nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
FILE code/schemas/alertevent.schema.json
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
FILE code/schemas/common.defs.json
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
    73	    "messageState": { "enum": ["PROMOTED", "INCOMPLETE", "DEAD_LETTERED"] },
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
FILE code/schemas/latjob.schema.json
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
FILE code/schemas/rawmessage.schema.json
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
    62	      "if": { "properties": { "state": { "const": "PROMOTED" } } },
    63	      "then": { "properties": { "promotion": { "type": "object" } }, "required": ["promotion"] }
    64	    },
    65	    {
    66	      "if": { "properties": { "state": { "const": "INCOMPLETE" } } },
    67	      "then": { "required": ["enrichment"], "properties": { "promotion": { "type": "null" } } }
    68	    },
    69	    {
    70	      "if": { "properties": { "state": { "const": "DEAD_LETTERED" } } },
    71	      "then": { "properties": { "promotion": { "type": "null" } } }
    72	    }
    73	  ],
    74	  "additionalProperties": false
    75	}
FILE code/schemas/report.schema.json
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
    93	      "then": { "properties": { "job_blocks": { "type": "array" } }, "required": ["job_blocks"] }
    94	    },
    95	    {
    96	      "if": { "properties": { "subject": { "properties": { "kind": { "const": "message_notice" } } } } },
    97	      "then": { "properties": { "job_blocks": { "type": "null" } } }
    98	    }
    99	  ],
   100	  "additionalProperties": false
   101	}
FILE code/schemas/result.schema.json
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
   138	      "if": { "properties": { "outcome": { "const": "NO_EXPOSURE" } } },
   139	      "then": { "properties": { "likelihood": { "type": "null" }, "exposure_s": { "const": 0 } } }
   140	    }
   141	  ],
   142	  "additionalProperties": false
   143	}
FILE code/rubinlat/__init__.py
     1	"""RubinLAT — Rubin/LSST broker alerts → seeded Fermi-LAT search pipeline.
     2	
     3	Contracts and identity semantics per PROJECT_BRIEF v8 (M0 PASSED, codex audit
     4	run 8, 2026-07-17). Five-identity model: RawMessage → AlertEvent → LogicalJob →
     5	InputRevision → Attempt.
     6	"""
     7	__version__ = "0.1.0.dev0"
FILE code/rubinlat/identity.py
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
    45	    """Stable storage/indexing form of a raw-message key."""
    46	    t = key["transport"]
    47	    if t == "kafka":
    48	        return f"kafka:{key['source']}:{key['topic']}:{key['partition']}:{key['offset']}"
    49	    if t == "rest":
    50	        return f"rest:{key['source']}:{key['provider_message_id']}"
    51	    if t == "other":
    52	        return f"other:{key['source']}:{key['content_sha256']}"
    53	    raise ValueError(f"unknown transport {t!r}")
    54	
    55	
    56	# --- level 2: logical job -----------------------------------------------------
    57	
    58	WINDOW_SLOTS = ("GRB_W1", "GRB_W2", "GRB_W3", "GRB_W4",
    59	                "SN_W1", "SN_W2", "SN_W3", "SN_W4", "SN_FULL")
    60	PROFILE_RELEASES = ("PROFILE_GRB-r1", "PROFILE_SN-r1")
    61	
    62	
    63	def logical_job_str(dia_object_id: str, episode_id: int, channel: str,
    64	                    profile_release: str, window_slot: str) -> str:
    65	    if window_slot not in WINDOW_SLOTS:
    66	        raise ValueError(f"unknown window slot {window_slot!r}")
    67	    if profile_release not in PROFILE_RELEASES:
    68	        raise ValueError(f"unknown profile release {profile_release!r}")
    69	    return f"{dia_object_id}/{episode_id}/{channel}/{profile_release}/{window_slot}"
    70	
    71	
    72	# --- level 3: input-revision fingerprint --------------------------------------
    73	
    74	EXECUTION_INPUT_FIELDS = (
    75	    "seed_ra_deg", "seed_dec_deg",
    76	    "t_ref_value_mjd_tai", "t_ref_revision",
    77	    "window_start_met", "window_stop_met",
    78	    "data_snapshot_sha256", "analysis_manifest_version", "catalog_versions",
    79	)
    80	
    81	
    82	def canonical_json(obj) -> bytes:
    83	    """Deterministic serialization: sorted keys, no whitespace variance.
    84	
    85	    Float determinism: python json uses repr() (shortest round-trip), which is
    86	    deterministic for bit-identical float values; all values in an
    87	    execution-input record originate from one pipeline process.
    88	    """
    89	    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
    90	                      ensure_ascii=True).encode()
    91	
    92	
    93	def revision_fingerprint(execution_input: dict) -> str:
    94	    """SHA256 over the canonical complete execution-input record.
    95	
    96	    ANY change to the record (including seed position or the reference-epoch
    97	    value used — audit run 5) yields a new fingerprint, i.e. a new revision of
    98	    the same logical job.
    99	    """
   100	    missing = [f for f in EXECUTION_INPUT_FIELDS if f not in execution_input]
   101	    extra = [f for f in execution_input if f not in EXECUTION_INPUT_FIELDS]
   102	    if missing:
   103	        raise ValueError(f"execution_input missing fields: {missing}")
   104	    if extra:
   105	        raise ValueError(f"execution_input has unknown fields: {extra}")
   106	    if not isinstance(execution_input["catalog_versions"], dict):
   107	        raise ValueError("catalog_versions must be a dict")
   108	    return hashlib.sha256(canonical_json(execution_input)).hexdigest()
   109	
   110	
   111	# --- level 4: attempts --------------------------------------------------------
   112	
   113	def new_attempt_id() -> str:
   114	    return str(uuid.uuid4())
   115	
   116	
   117	# --- episode rule (§5) --------------------------------------------------------
   118	
   119	@dataclass
   120	class EpisodeDecision:
   121	    new_episode: bool
   122	    reason: str
   123	
   124	
   125	def episode_decision(gap_days_below_threshold: float,
   126	                     classification_changed: bool,
   127	                     consecutive_changed_alerts: int,
   128	                     gap_threshold_days: float = 30.0,
   129	                     hysteresis_n: int = 2) -> EpisodeDecision:
   130	    """Deterministic episode rule (PROJECT_BRIEF v8 §5).
   131	
   132	    episodeId increments when:
   133	      (a) the object re-brightens after > gap_threshold_days below the
   134	          channel's detectability threshold, OR
   135	      (b) the admitting classification changes category AND the new category
   136	          has persisted for >= hysteresis_n consecutive admitted alerts.
   137	    Decisions must be made on the locally persisted, receipt-ordered event log
   138	    (single ordering authority; caller's responsibility).
   139	    """
   140	    if gap_days_below_threshold > gap_threshold_days:
   141	        return EpisodeDecision(True, f"re-brightening after {gap_days_below_threshold:.1f} d gap")
   142	    if classification_changed and consecutive_changed_alerts >= hysteresis_n:
   143	        return EpisodeDecision(True, f"classification change persisted x{consecutive_changed_alerts}")
   144	    return EpisodeDecision(False, "same episode")
FILE code/rubinlat/ingest.py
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
FILE code/rubinlat/mirror.py
     1	"""Local LAT data mirror: atomic sync, SHA256 integrity manifest, data horizons.
     2	
     3	PROJECT_BRIEF v8 §1/§8: FSSC weekly files are MUTABLE (regenerated after every
     4	delivery), so analyses read only from immutable local snapshots referenced by
     5	hash, and every result records the data horizon + input SHA256s it used.
     6	
     7	The fetcher is injectable (callable name -> bytes) so tests never hit the
     8	network and M4+ can plug in the real FSSC FTP/HTTP fetch.
     9	"""
    10	from __future__ import annotations
    11	
    12	import hashlib
    13	import json
    14	import os
    15	from dataclasses import dataclass
    16	from pathlib import Path
    17	
    18	from astropy.io import fits
    19	
    20	MANIFEST_NAME = "MANIFEST.json"
    21	
    22	
    23	@dataclass
    24	class SyncResult:
    25	    name: str
    26	    sha256: str
    27	    changed: bool
    28	
    29	
    30	class Mirror:
    31	    def __init__(self, root: str | Path):
    32	        self.root = Path(root)
    33	        self.root.mkdir(parents=True, exist_ok=True)
    34	        self._manifest_path = self.root / MANIFEST_NAME
    35	
    36	    # --- integrity manifest ---------------------------------------------------
    37	
    38	    def manifest(self) -> dict:
    39	        if self._manifest_path.exists():
    40	            return json.loads(self._manifest_path.read_text())
    41	        return {}
    42	
    43	    def _write_manifest(self, m: dict) -> None:
    44	        tmp = self._manifest_path.with_suffix(".tmp")
    45	        tmp.write_text(json.dumps(m, indent=1, sort_keys=True))
    46	        os.replace(tmp, self._manifest_path)  # atomic
    47	
    48	    def snapshot_sha256(self) -> str:
    49	        """One hash over the sorted (name, sha256) pairs — the value that goes
    50	        into revision fingerprints as data_snapshot_sha256."""
    51	        m = self.manifest()
    52	        canon = json.dumps(sorted(m.items()), separators=(",", ":")).encode()
    53	        return hashlib.sha256(canon).hexdigest()
    54	
    55	    # --- atomic sync ----------------------------------------------------------
    56	
    57	    def sync_file(self, name: str, fetcher) -> SyncResult:
    58	        """Fetch `name` via fetcher(name)->bytes and install atomically.
    59	        Idempotent: identical content changes nothing (manifest untouched)."""
    60	        data = fetcher(name)
    61	        sha = hashlib.sha256(data).hexdigest()
    62	        m = self.manifest()
    63	        target = self.root / name
    64	        if m.get(name) == sha and target.exists():
    65	            return SyncResult(name, sha, changed=False)
    66	        tmp = target.with_suffix(target.suffix + ".tmp")
    67	        tmp.parent.mkdir(parents=True, exist_ok=True)
    68	        tmp.write_bytes(data)
    69	        os.replace(tmp, target)  # atomic install
    70	        m[name] = sha
    71	        self._write_manifest(m)
    72	        return SyncResult(name, sha, changed=True)
    73	
    74	    def verify(self) -> list[str]:
    75	        """Return names whose on-disk content no longer matches the manifest."""
    76	        bad = []
    77	        for name, sha in self.manifest().items():
    78	            p = self.root / name
    79	            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != sha:
    80	                bad.append(name)
    81	        return bad
    82	
    83	    # --- data horizons (audit F1: measured, never wall-clock) -----------------
    84	
    85	    @staticmethod
    86	    def ft1_horizon_met(ft1_path: str | Path) -> float:
    87	        """Last event TIME in the FT1 EVENTS extension (MET seconds)."""
    88	        with fits.open(ft1_path) as hdul:
    89	            times = hdul["EVENTS"].data["TIME"]
    90	            return float(times.max()) if len(times) else 0.0
    91	
    92	    @staticmethod
    93	    def ft2_horizon_met(ft2_path: str | Path) -> float:
    94	        """Last STOP in the FT2/spacecraft SC_DATA extension (MET seconds)."""
    95	        with fits.open(ft2_path) as hdul:
    96	            stops = hdul["SC_DATA"].data["STOP"]
    97	            return float(stops.max()) if len(stops) else 0.0
FILE code/rubinlat/observability.py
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
FILE code/rubinlat/scheduler.py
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
    25	    RUN_PROVISIONAL = "RUN_PROVISIONAL"
    26	    RUN_FINAL = "RUN_FINAL"
    27	    NO_EXPOSURE = "NO_EXPOSURE"
    28	
    29	
    30	@dataclass
    31	class Horizons:
    32	    ft1_last_event_met: float
    33	    ft2_last_met: float
    34	
    35	    def both_reach(self, met: float) -> bool:
    36	        return self.ft1_last_event_met >= met and self.ft2_last_met >= met
    37	
    38	
    39	def decide(window_stop_met: float, horizons: Horizons,
    40	           exposure_s: float | None) -> Decision:
    41	    """exposure_s: quality-filtered exposure at the seed within the window;
    42	    None = not yet computable (needs data), 0 = computed and absent."""
    43	    if not horizons.both_reach(window_stop_met):
    44	        return Decision.WAIT_DATA
    45	    if exposure_s is not None and exposure_s <= 0:
    46	        return Decision.NO_EXPOSURE
    47	    if horizons.both_reach(window_stop_met + T_SETTLE_S):
    48	        return Decision.RUN_FINAL
    49	    return Decision.RUN_PROVISIONAL
    50	
    51	
    52	class FakeClock:
    53	    """Injectable clock for accelerated scheduling tests (audit N5)."""
    54	
    55	    def __init__(self, start_met: float):
    56	        self.met = float(start_met)
    57	
    58	    def now_met(self) -> float:
    59	        return self.met
    60	
    61	    def advance(self, seconds: float) -> None:
    62	        self.met += seconds
    63	
    64	
    65	# --- SN window ladder (channel A reference epochs, §3) -------------------------
    66	
    67	SN_LADDER_DAYS = {
    68	    "SN_W1": (0.0, 30.0),
    69	    "SN_W2": (30.0, 90.0),
    70	    "SN_W3": (90.0, 180.0),
    71	    "SN_W4": (180.0, 365.0),
    72	    "SN_FULL": (0.0, 365.0),
    73	}
    74	GRB_LADDER_DAYS = {
    75	    "GRB_W1": (-1.0, 0.0),
    76	    "GRB_W2": (0.0, 1.0),
    77	    "GRB_W3": (0.0, 3.0),
    78	    "GRB_W4": (0.0, 7.0),
    79	}
    80	
    81	
    82	def resolve_window_met(slot: str, t_ref_met: float) -> tuple[float, float]:
    83	    """Slot -> (start_met, stop_met) given the CURRENT reference epoch.
    84	    The slot name is the stable logical-job component; the resolved boundaries
    85	    feed the revision fingerprint (a revised T_exp => new revision, same job)."""
    86	    ladder = SN_LADDER_DAYS if slot.startswith("SN") else GRB_LADDER_DAYS
    87	    d0, d1 = ladder[slot]
    88	    return t_ref_met + d0 * 86400.0, t_ref_met + d1 * 86400.0
FILE code/rubinlat/schemas.py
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
    31	    return Draft202012Validator(contents, registry=_registry())
    32	
    33	
    34	def validate(schema_name: str, instance: dict) -> None:
    35	    """Raise jsonschema.ValidationError on the first violation."""
    36	    validator(schema_name).validate(instance)
    37	
    38	
    39	def is_valid(schema_name: str, instance: dict) -> bool:
    40	    return validator(schema_name).is_valid(instance)
FILE code/rubinlat/store.py
     1	"""Durable SQLite-backed store: raw messages, events, jobs/revisions/attempts.
     2	
     3	Implements the five-identity persistence with the M1a requirements:
     4	- idempotent ingest (re-delivered messages don't duplicate),
     5	- INCOMPLETE quarantine -> enrichment deadline -> DEAD_LETTERED,
     6	- revision supersession on any execution-input change,
     7	- attempt retries on the SAME revision; >= retry_limit failures -> EXHAUSTED,
     8	- queue depth cap with an explicit Backpressure signal,
     9	- kill/restart safety (everything committed; WAL mode).
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import sqlite3
    15	from dataclasses import dataclass
    16	
    17	from . import identity
    18	
    19	
    20	class Backpressure(Exception):
    21	    """Raised when the queued-attempt depth cap is reached (PROJECT_BRIEF §9-M1a)."""
    22	
    23	
    24	_SCHEMA = """
    25	CREATE TABLE IF NOT EXISTS raw_messages (
    26	  key_str TEXT PRIMARY KEY,
    27	  key_json TEXT NOT NULL,
    28	  payload_sha256 TEXT NOT NULL,
    29	  received_utc TEXT NOT NULL,
    30	  filter_name TEXT NOT NULL,
    31	  policy_version TEXT NOT NULL,
    32	  state TEXT NOT NULL CHECK (state IN ('PROMOTED','INCOMPLETE','DEAD_LETTERED')),
    33	  missing_fields TEXT,
    34	  enrich_attempts INTEGER NOT NULL DEFAULT 0,
    35	  enrich_deadline_utc TEXT,
    36	  promoted_dia TEXT,
    37	  promoted_episode INTEGER,
    38	  promoted_utc TEXT
    39	);
    40	CREATE TABLE IF NOT EXISTS events (
    41	  dia_object_id TEXT NOT NULL,
    42	  episode_id INTEGER NOT NULL,
    43	  channel TEXT NOT NULL,
    44	  event_json TEXT NOT NULL,
    45	  PRIMARY KEY (dia_object_id, episode_id)
    46	);
    47	CREATE TABLE IF NOT EXISTS jobs (
    48	  logical_id TEXT PRIMARY KEY,
    49	  dia_object_id TEXT NOT NULL,
    50	  episode_id INTEGER NOT NULL,
    51	  channel TEXT NOT NULL,
    52	  profile_release TEXT NOT NULL,
    53	  window_slot TEXT NOT NULL
    54	);
    55	CREATE TABLE IF NOT EXISTS revisions (
    56	  fingerprint TEXT PRIMARY KEY,
    57	  logical_id TEXT NOT NULL REFERENCES jobs(logical_id),
    58	  execution_input TEXT NOT NULL,
    59	  status TEXT NOT NULL CHECK (status IN ('ACTIVE','EXHAUSTED','SUPERSEDED')),
    60	  finality TEXT NOT NULL CHECK (finality IN ('PROVISIONAL','FINAL')),
    61	  superseded_by TEXT
    62	);
    63	CREATE TABLE IF NOT EXISTS attempts (
    64	  attempt_id TEXT PRIMARY KEY,
    65	  fingerprint TEXT NOT NULL REFERENCES revisions(fingerprint),
    66	  lifecycle TEXT NOT NULL CHECK (lifecycle IN ('QUEUED','RUNNING','DONE')),
    67	  outcome TEXT CHECK (outcome IN ('SUCCESS','NO_EXPOSURE','FAILED')),
    68	  started_utc TEXT, ended_utc TEXT, error TEXT
    69	);
    70	"""
    71	
    72	
    73	@dataclass
    74	class IngestResult:
    75	    key_str: str
    76	    state: str
    77	    duplicate: bool
    78	
    79	
    80	class Store:
    81	    def __init__(self, path: str, queue_depth_cap: int = 1000, retry_limit: int = 3):
    82	        self.db = sqlite3.connect(path)
    83	        self.db.execute("PRAGMA journal_mode=WAL")
    84	        self.db.execute("PRAGMA foreign_keys=ON")
    85	        self.db.executescript(_SCHEMA)
    86	        self.db.commit()
    87	        self.queue_depth_cap = queue_depth_cap
    88	        self.retry_limit = retry_limit
    89	
    90	    def close(self):
    91	        self.db.close()
    92	
    93	    # --- level 0: raw messages ------------------------------------------------
    94	
    95	    def ingest_raw(self, key: dict, payload_sha256: str, received_utc: str,
    96	                   filter_name: str, policy_version: str,
    97	                   missing_fields: list[str] | None,
    98	                   enrich_deadline_utc: str | None = None) -> IngestResult:
    99	        ks = identity.key_str(key)
   100	        cur = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?", (ks,))
   101	        row = cur.fetchone()
   102	        if row is not None:
   103	            return IngestResult(ks, row[0], duplicate=True)
   104	        state = "INCOMPLETE" if missing_fields else "PROMOTED"
   105	        # NB: 'PROMOTED' here is provisional; promote() records the event link.
   106	        # A message with missing eligibility fields can never be promoted.
   107	        if missing_fields:
   108	            self.db.execute(
   109	                "INSERT INTO raw_messages (key_str,key_json,payload_sha256,received_utc,"
   110	                "filter_name,policy_version,state,missing_fields,enrich_deadline_utc) "
   111	                "VALUES (?,?,?,?,?,?,?,?,?)",
   112	                (ks, json.dumps(key), payload_sha256, received_utc, filter_name,
   113	                 policy_version, "INCOMPLETE", json.dumps(missing_fields),
   114	                 enrich_deadline_utc))
   115	        else:
   116	            self.db.execute(
   117	                "INSERT INTO raw_messages (key_str,key_json,payload_sha256,received_utc,"
   118	                "filter_name,policy_version,state) VALUES (?,?,?,?,?,?,?)",
   119	                (ks, json.dumps(key), payload_sha256, received_utc, filter_name,
   120	                 policy_version, "PROMOTED"))
   121	        self.db.commit()
   122	        return IngestResult(ks, "INCOMPLETE" if missing_fields else "PROMOTED", False)
   123	
   124	    def promote(self, key_str: str, dia_object_id: str, episode_id: int,
   125	                promoted_utc: str, event_json: dict, channel: str) -> None:
   126	        st = self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
   127	                             (key_str,)).fetchone()
   128	        if st is None:
   129	            raise KeyError(key_str)
   130	        if st[0] == "INCOMPLETE":
   131	            raise ValueError("cannot promote an INCOMPLETE message (audit run 5)")
   132	        if st[0] == "DEAD_LETTERED":
   133	            raise ValueError("cannot promote a DEAD_LETTERED message")
   134	        self.db.execute(
   135	            "UPDATE raw_messages SET promoted_dia=?, promoted_episode=?, promoted_utc=? "
   136	            "WHERE key_str=?", (dia_object_id, episode_id, promoted_utc, key_str))
   137	        self.db.execute(
   138	            "INSERT OR REPLACE INTO events (dia_object_id,episode_id,channel,event_json) "
   139	            "VALUES (?,?,?,?)",
   140	            (dia_object_id, episode_id, channel, json.dumps(event_json)))
   141	        self.db.commit()
   142	
   143	    def dead_letter(self, key_str: str, reason: str) -> None:
   144	        self.db.execute(
   145	            "UPDATE raw_messages SET state='DEAD_LETTERED', missing_fields=? WHERE key_str=?",
   146	            (json.dumps({"reason": reason}), key_str))
   147	        self.db.commit()
   148	
   149	    def bump_enrichment(self, key_str: str) -> int:
   150	        self.db.execute(
   151	            "UPDATE raw_messages SET enrich_attempts = enrich_attempts + 1 WHERE key_str=?",
   152	            (key_str,))
   153	        self.db.commit()
   154	        return self.db.execute("SELECT enrich_attempts FROM raw_messages WHERE key_str=?",
   155	                               (key_str,)).fetchone()[0]
   156	
   157	    def message_state(self, key_str: str) -> str:
   158	        return self.db.execute("SELECT state FROM raw_messages WHERE key_str=?",
   159	                               (key_str,)).fetchone()[0]
   160	
   161	    # --- levels 2-3: jobs and revisions ---------------------------------------
   162	
   163	    def ensure_job(self, dia_object_id: str, episode_id: int, channel: str,
   164	                   profile_release: str, window_slot: str) -> str:
   165	        lid = identity.logical_job_str(dia_object_id, episode_id, channel,
   166	                                       profile_release, window_slot)
   167	        self.db.execute(
   168	            "INSERT OR IGNORE INTO jobs (logical_id,dia_object_id,episode_id,channel,"
   169	            "profile_release,window_slot) VALUES (?,?,?,?,?,?)",
   170	            (lid, dia_object_id, episode_id, channel, profile_release, window_slot))
   171	        self.db.commit()
   172	        return lid
   173	
   174	    def add_revision(self, logical_id: str, execution_input: dict) -> tuple[str, bool]:
   175	        """Returns (fingerprint, created). Identical input -> existing revision.
   176	        A genuinely new input supersedes all prior ACTIVE revisions of the job."""
   177	        fp = identity.revision_fingerprint(execution_input)
   178	        exists = self.db.execute("SELECT 1 FROM revisions WHERE fingerprint=?",
   179	                                 (fp,)).fetchone()
   180	        if exists:
   181	            return fp, False
   182	        self.db.execute(
   183	            "UPDATE revisions SET status='SUPERSEDED', superseded_by=? "
   184	            "WHERE logical_id=? AND status='ACTIVE'", (fp, logical_id))
   185	        self.db.execute(
   186	            "INSERT INTO revisions (fingerprint,logical_id,execution_input,status,finality) "
   187	            "VALUES (?,?,?,'ACTIVE','PROVISIONAL')",
   188	            (fp, logical_id, json.dumps(execution_input, sort_keys=True)))
   189	        self.db.commit()
   190	        return fp, True
   191	
   192	    def set_finality(self, fingerprint: str, finality: str) -> None:
   193	        self.db.execute("UPDATE revisions SET finality=? WHERE fingerprint=?",
   194	                        (finality, fingerprint))
   195	        self.db.commit()
   196	
   197	    def revision(self, fingerprint: str) -> dict:
   198	        r = self.db.execute(
   199	            "SELECT logical_id,execution_input,status,finality,superseded_by "
   200	            "FROM revisions WHERE fingerprint=?", (fingerprint,)).fetchone()
   201	        return {"logical_id": r[0], "execution_input": json.loads(r[1]),
   202	                "status": r[2], "finality": r[3], "superseded_by": r[4]}
   203	
   204	    # --- level 4: attempts ----------------------------------------------------
   205	
   206	    def queued_depth(self) -> int:
   207	        return self.db.execute(
   208	            "SELECT COUNT(*) FROM attempts WHERE lifecycle IN ('QUEUED','RUNNING')"
   209	        ).fetchone()[0]
   210	
   211	    def new_attempt(self, fingerprint: str) -> str:
   212	        rev = self.revision(fingerprint)
   213	        if rev["status"] != "ACTIVE":
   214	            raise ValueError(f"cannot attempt a {rev['status']} revision")
   215	        if self.queued_depth() >= self.queue_depth_cap:
   216	            raise Backpressure(f"queue depth cap {self.queue_depth_cap} reached")
   217	        aid = identity.new_attempt_id()
   218	        self.db.execute(
   219	            "INSERT INTO attempts (attempt_id,fingerprint,lifecycle) VALUES (?,?,'QUEUED')",
   220	            (aid, fingerprint))
   221	        self.db.commit()
   222	        return aid
   223	
   224	    def finish_attempt(self, attempt_id: str, outcome: str,
   225	                       error: str | None = None) -> None:
   226	        self.db.execute(
   227	            "UPDATE attempts SET lifecycle='DONE', outcome=?, error=? WHERE attempt_id=?",
   228	            (outcome, error, attempt_id))
   229	        self.db.commit()
   230	        if outcome == "FAILED":
   231	            fp = self.db.execute("SELECT fingerprint FROM attempts WHERE attempt_id=?",
   232	                                 (attempt_id,)).fetchone()[0]
   233	            fails = self.db.execute(
   234	                "SELECT COUNT(*) FROM attempts WHERE fingerprint=? AND outcome='FAILED'",
   235	                (fp,)).fetchone()[0]
   236	            if fails >= self.retry_limit:
   237	                # exhaustion lives at the REVISION level (audit run 4)
   238	                self.db.execute(
   239	                    "UPDATE revisions SET status='EXHAUSTED' "
   240	                    "WHERE fingerprint=? AND status='ACTIVE'", (fp,))
   241	                self.db.commit()
   242	
   243	    def attempts_for(self, fingerprint: str) -> list[tuple]:
   244	        return self.db.execute(
   245	            "SELECT attempt_id,lifecycle,outcome FROM attempts WHERE fingerprint=?",
   246	            (fingerprint,)).fetchall()
FILE code/rubinlat/timescale.py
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
    42	    return str(t.utc.isot)
    43	
    44	
    45	def time_triple(t: Time) -> dict:
    46	    """The schema `timeTriple`: every derived time names its scale."""
    47	    return {
    48	        "mjd_tai": mjd_tai_from_time(t),
    49	        "utc_iso": utc_iso_from_time(t),
    50	        "met_s": met_from_time(t),
    51	    }
    52	
    53	
    54	def triple_from_mjd_tai(mjd_tai: float) -> dict:
    55	    return time_triple(time_from_mjd_tai(mjd_tai))

exec
/bin/zsh -lc 'for f in code/schemas/report.schema.json code/schemas/result.schema.json code/rubinlat/__init__.py code/rubinlat/identity.py code/rubinlat/ingest.py code/rubinlat/mirror.py code/rubinlat/observability.py; do echo "FILE $f"; nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
FILE code/schemas/report.schema.json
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
    93	      "then": { "properties": { "job_blocks": { "type": "array" } }, "required": ["job_blocks"] }
    94	    },
    95	    {
    96	      "if": { "properties": { "subject": { "properties": { "kind": { "const": "message_notice" } } } } },
    97	      "then": { "properties": { "job_blocks": { "type": "null" } } }
    98	    }
    99	  ],
   100	  "additionalProperties": false
   101	}
FILE code/schemas/result.schema.json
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
   138	      "if": { "properties": { "outcome": { "const": "NO_EXPOSURE" } } },
   139	      "then": { "properties": { "likelihood": { "type": "null" }, "exposure_s": { "const": 0 } } }
   140	    }
   141	  ],
   142	  "additionalProperties": false
   143	}
FILE code/rubinlat/__init__.py
     1	"""RubinLAT — Rubin/LSST broker alerts → seeded Fermi-LAT search pipeline.
     2	
     3	Contracts and identity semantics per PROJECT_BRIEF v8 (M0 PASSED, codex audit
     4	run 8, 2026-07-17). Five-identity model: RawMessage → AlertEvent → LogicalJob →
     5	InputRevision → Attempt.
     6	"""
     7	__version__ = "0.1.0.dev0"
FILE code/rubinlat/identity.py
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
    45	    """Stable storage/indexing form of a raw-message key."""
    46	    t = key["transport"]
    47	    if t == "kafka":
    48	        return f"kafka:{key['source']}:{key['topic']}:{key['partition']}:{key['offset']}"
    49	    if t == "rest":
    50	        return f"rest:{key['source']}:{key['provider_message_id']}"
    51	    if t == "other":
    52	        return f"other:{key['source']}:{key['content_sha256']}"
    53	    raise ValueError(f"unknown transport {t!r}")
    54	
    55	
    56	# --- level 2: logical job -----------------------------------------------------
    57	
    58	WINDOW_SLOTS = ("GRB_W1", "GRB_W2", "GRB_W3", "GRB_W4",
    59	                "SN_W1", "SN_W2", "SN_W3", "SN_W4", "SN_FULL")
    60	PROFILE_RELEASES = ("PROFILE_GRB-r1", "PROFILE_SN-r1")
    61	
    62	
    63	def logical_job_str(dia_object_id: str, episode_id: int, channel: str,
    64	                    profile_release: str, window_slot: str) -> str:
    65	    if window_slot not in WINDOW_SLOTS:
    66	        raise ValueError(f"unknown window slot {window_slot!r}")
    67	    if profile_release not in PROFILE_RELEASES:
    68	        raise ValueError(f"unknown profile release {profile_release!r}")
    69	    return f"{dia_object_id}/{episode_id}/{channel}/{profile_release}/{window_slot}"
    70	
    71	
    72	# --- level 3: input-revision fingerprint --------------------------------------
    73	
    74	EXECUTION_INPUT_FIELDS = (
    75	    "seed_ra_deg", "seed_dec_deg",
    76	    "t_ref_value_mjd_tai", "t_ref_revision",
    77	    "window_start_met", "window_stop_met",
    78	    "data_snapshot_sha256", "analysis_manifest_version", "catalog_versions",
    79	)
    80	
    81	
    82	def canonical_json(obj) -> bytes:
    83	    """Deterministic serialization: sorted keys, no whitespace variance.
    84	
    85	    Float determinism: python json uses repr() (shortest round-trip), which is
    86	    deterministic for bit-identical float values; all values in an
    87	    execution-input record originate from one pipeline process.
    88	    """
    89	    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
    90	                      ensure_ascii=True).encode()
    91	
    92	
    93	def revision_fingerprint(execution_input: dict) -> str:
    94	    """SHA256 over the canonical complete execution-input record.
    95	
    96	    ANY change to the record (including seed position or the reference-epoch
    97	    value used — audit run 5) yields a new fingerprint, i.e. a new revision of
    98	    the same logical job.
    99	    """
   100	    missing = [f for f in EXECUTION_INPUT_FIELDS if f not in execution_input]
   101	    extra = [f for f in execution_input if f not in EXECUTION_INPUT_FIELDS]
   102	    if missing:
   103	        raise ValueError(f"execution_input missing fields: {missing}")
   104	    if extra:
   105	        raise ValueError(f"execution_input has unknown fields: {extra}")
   106	    if not isinstance(execution_input["catalog_versions"], dict):
   107	        raise ValueError("catalog_versions must be a dict")
   108	    return hashlib.sha256(canonical_json(execution_input)).hexdigest()
   109	
   110	
   111	# --- level 4: attempts --------------------------------------------------------
   112	
   113	def new_attempt_id() -> str:
   114	    return str(uuid.uuid4())
   115	
   116	
   117	# --- episode rule (§5) --------------------------------------------------------
   118	
   119	@dataclass
   120	class EpisodeDecision:
   121	    new_episode: bool
   122	    reason: str
   123	
   124	
   125	def episode_decision(gap_days_below_threshold: float,
   126	                     classification_changed: bool,
   127	                     consecutive_changed_alerts: int,
   128	                     gap_threshold_days: float = 30.0,
   129	                     hysteresis_n: int = 2) -> EpisodeDecision:
   130	    """Deterministic episode rule (PROJECT_BRIEF v8 §5).
   131	
   132	    episodeId increments when:
   133	      (a) the object re-brightens after > gap_threshold_days below the
   134	          channel's detectability threshold, OR
   135	      (b) the admitting classification changes category AND the new category
   136	          has persisted for >= hysteresis_n consecutive admitted alerts.
   137	    Decisions must be made on the locally persisted, receipt-ordered event log
   138	    (single ordering authority; caller's responsibility).
   139	    """
   140	    if gap_days_below_threshold > gap_threshold_days:
   141	        return EpisodeDecision(True, f"re-brightening after {gap_days_below_threshold:.1f} d gap")
   142	    if classification_changed and consecutive_changed_alerts >= hysteresis_n:
   143	        return EpisodeDecision(True, f"classification change persisted x{consecutive_changed_alerts}")
   144	    return EpisodeDecision(False, "same episode")
FILE code/rubinlat/ingest.py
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
FILE code/rubinlat/mirror.py
     1	"""Local LAT data mirror: atomic sync, SHA256 integrity manifest, data horizons.
     2	
     3	PROJECT_BRIEF v8 §1/§8: FSSC weekly files are MUTABLE (regenerated after every
     4	delivery), so analyses read only from immutable local snapshots referenced by
     5	hash, and every result records the data horizon + input SHA256s it used.
     6	
     7	The fetcher is injectable (callable name -> bytes) so tests never hit the
     8	network and M4+ can plug in the real FSSC FTP/HTTP fetch.
     9	"""
    10	from __future__ import annotations
    11	
    12	import hashlib
    13	import json
    14	import os
    15	from dataclasses import dataclass
    16	from pathlib import Path
    17	
    18	from astropy.io import fits
    19	
    20	MANIFEST_NAME = "MANIFEST.json"
    21	
    22	
    23	@dataclass
    24	class SyncResult:
    25	    name: str
    26	    sha256: str
    27	    changed: bool
    28	
    29	
    30	class Mirror:
    31	    def __init__(self, root: str | Path):
    32	        self.root = Path(root)
    33	        self.root.mkdir(parents=True, exist_ok=True)
    34	        self._manifest_path = self.root / MANIFEST_NAME
    35	
    36	    # --- integrity manifest ---------------------------------------------------
    37	
    38	    def manifest(self) -> dict:
    39	        if self._manifest_path.exists():
    40	            return json.loads(self._manifest_path.read_text())
    41	        return {}
    42	
    43	    def _write_manifest(self, m: dict) -> None:
    44	        tmp = self._manifest_path.with_suffix(".tmp")
    45	        tmp.write_text(json.dumps(m, indent=1, sort_keys=True))
    46	        os.replace(tmp, self._manifest_path)  # atomic
    47	
    48	    def snapshot_sha256(self) -> str:
    49	        """One hash over the sorted (name, sha256) pairs — the value that goes
    50	        into revision fingerprints as data_snapshot_sha256."""
    51	        m = self.manifest()
    52	        canon = json.dumps(sorted(m.items()), separators=(",", ":")).encode()
    53	        return hashlib.sha256(canon).hexdigest()
    54	
    55	    # --- atomic sync ----------------------------------------------------------
    56	
    57	    def sync_file(self, name: str, fetcher) -> SyncResult:
    58	        """Fetch `name` via fetcher(name)->bytes and install atomically.
    59	        Idempotent: identical content changes nothing (manifest untouched)."""
    60	        data = fetcher(name)
    61	        sha = hashlib.sha256(data).hexdigest()
    62	        m = self.manifest()
    63	        target = self.root / name
    64	        if m.get(name) == sha and target.exists():
    65	            return SyncResult(name, sha, changed=False)
    66	        tmp = target.with_suffix(target.suffix + ".tmp")
    67	        tmp.parent.mkdir(parents=True, exist_ok=True)
    68	        tmp.write_bytes(data)
    69	        os.replace(tmp, target)  # atomic install
    70	        m[name] = sha
    71	        self._write_manifest(m)
    72	        return SyncResult(name, sha, changed=True)
    73	
    74	    def verify(self) -> list[str]:
    75	        """Return names whose on-disk content no longer matches the manifest."""
    76	        bad = []
    77	        for name, sha in self.manifest().items():
    78	            p = self.root / name
    79	            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != sha:
    80	                bad.append(name)
    81	        return bad
    82	
    83	    # --- data horizons (audit F1: measured, never wall-clock) -----------------
    84	
    85	    @staticmethod
    86	    def ft1_horizon_met(ft1_path: str | Path) -> float:
    87	        """Last event TIME in the FT1 EVENTS extension (MET seconds)."""
    88	        with fits.open(ft1_path) as hdul:
    89	            times = hdul["EVENTS"].data["TIME"]
    90	            return float(times.max()) if len(times) else 0.0
    91	
    92	    @staticmethod
    93	    def ft2_horizon_met(ft2_path: str | Path) -> float:
    94	        """Last STOP in the FT2/spacecraft SC_DATA extension (MET seconds)."""
    95	        with fits.open(ft2_path) as hdul:
    96	            stops = hdul["SC_DATA"].data["STOP"]
    97	            return float(stops.max()) if len(stops) else 0.0
FILE code/rubinlat/observability.py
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

exec
/bin/zsh -lc 'for f in code/tests/test_identity.py code/tests/test_store_scheduler.py code/tests/test_vertical_slice.py; do echo "FILE $f"; nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
FILE code/tests/test_identity.py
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
    91	def test_episode_rule():
    92	    d = identity.episode_decision(45.0, False, 0)
    93	    assert d.new_episode  # re-brightening after >30 d gap
    94	    d = identity.episode_decision(2.0, True, 1)
    95	    assert not d.new_episode  # classification change not yet persisted (hysteresis)
    96	    d = identity.episode_decision(2.0, True, 2)
    97	    assert d.new_episode  # persisted x2
    98	    d = identity.episode_decision(0.0, False, 0)
    99	    assert not d.new_episode
FILE code/tests/test_store_scheduler.py
     1	"""M1a collision suite + kill/restart + watermark tests (audit F14/N2/N5/N11)."""
     2	import sys
     3	from pathlib import Path
     4	
     5	import pytest
     6	
     7	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     8	from rubinlat import identity, store as store_mod, scheduler  # noqa: E402
     9	from rubinlat.store import Backpressure, Store  # noqa: E402
    10	
    11	EXEC_INPUT = {
    12	    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    13	    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    14	    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    15	    "data_snapshot_sha256": "b" * 64,
    16	    "analysis_manifest_version": "PROFILE_SN-r1/1",
    17	    "catalog_versions": {"4fgl": "DR4"},
    18	}
    19	
    20	
    21	@pytest.fixture
    22	def st(tmp_path):
    23	    s = Store(str(tmp_path / "rubinlat.db"), queue_depth_cap=5, retry_limit=3)
    24	    yield s
    25	    s.close()
    26	
    27	
    28	def _ingest(s, partition=0, offset=100, missing=None):
    29	    key = identity.kafka_key("lasair", "topic_a", partition, offset)
    30	    return s.ingest_raw(key, "a" * 64, "2026-07-18T00:00:00", "fast_orphans",
    31	                        "2026.07.a", missing, "2026-07-19T00:00:00")
    32	
    33	
    34	# --- ingest / promotion / quarantine (identity levels 0-1) ---------------------
    35	
    36	def test_ingest_idempotent(st):
    37	    r1 = _ingest(st)
    38	    r2 = _ingest(st)
    39	    assert not r1.duplicate and r2.duplicate
    40	
    41	
    42	def test_same_offset_different_partition_both_stored(st):
    43	    """Audit run 6: the collision the partition field prevents."""
    44	    r1 = _ingest(st, partition=0, offset=500)
    45	    r2 = _ingest(st, partition=1, offset=500)
    46	    assert not r1.duplicate and not r2.duplicate and r1.key_str != r2.key_str
    47	
    48	
    49	def test_incomplete_cannot_be_promoted(st):
    50	    r = _ingest(st, missing=["diaObjectId"])
    51	    assert r.state == "INCOMPLETE"
    52	    with pytest.raises(ValueError):
    53	        st.promote(r.key_str, "31004", 0, "2026-07-18T00:01:00", {}, "SN")
    54	
    55	
    56	def test_quarantine_then_dead_letter(st):
    57	    r = _ingest(st, missing=["ra_deg"])
    58	    assert st.bump_enrichment(r.key_str) == 1
    59	    st.dead_letter(r.key_str, "enrichment timeout")
    60	    assert st.message_state(r.key_str) == "DEAD_LETTERED"
    61	    with pytest.raises(ValueError):
    62	        st.promote(r.key_str, "31004", 0, "2026-07-18T00:01:00", {}, "SN")
    63	
    64	
    65	def test_promotion_records_link(st):
    66	    r = _ingest(st)
    67	    st.promote(r.key_str, "31004", 0, "2026-07-18T00:01:00", {"x": 1}, "SN")
    68	    row = st.db.execute("SELECT promoted_dia,promoted_episode FROM raw_messages "
    69	                        "WHERE key_str=?", (r.key_str,)).fetchone()
    70	    assert row == ("31004", 0)
    71	
    72	
    73	# --- revisions / attempts (identity levels 2-4) --------------------------------
    74	
    75	def test_identical_input_reuses_revision(st):
    76	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    77	    fp1, created1 = st.add_revision(lid, dict(EXEC_INPUT))
    78	    fp2, created2 = st.add_revision(lid, dict(EXEC_INPUT))
    79	    assert fp1 == fp2 and created1 and not created2
    80	
    81	
    82	def test_input_change_supersedes(st):
    83	    """Audit N2: horizon advancement / corrections => new revision of the SAME job."""
    84	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    85	    fp1, _ = st.add_revision(lid, dict(EXEC_INPUT))
    86	    changed = dict(EXEC_INPUT); changed["data_snapshot_sha256"] = "e" * 64
    87	    fp2, created = st.add_revision(lid, changed)
    88	    assert created and fp2 != fp1
    89	    old = st.revision(fp1)
    90	    assert old["status"] == "SUPERSEDED" and old["superseded_by"] == fp2
    91	    assert st.revision(fp2)["status"] == "ACTIVE"
    92	
    93	
    94	def test_retries_same_revision_distinct_attempts(st):
    95	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    96	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
    97	    a1 = st.new_attempt(fp)
    98	    st.finish_attempt(a1, "FAILED", "transient error")
    99	    a2 = st.new_attempt(fp)
   100	    assert a1 != a2
   101	    assert len(st.attempts_for(fp)) == 2
   102	
   103	
   104	def test_exhaustion_at_revision_level(st):
   105	    """Audit run 4: EXHAUSTED is revision-level, distinct from attempt FAILED."""
   106	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   107	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
   108	    for _ in range(3):
   109	        st.finish_attempt(st.new_attempt(fp), "FAILED", "boom")
   110	    assert st.revision(fp)["status"] == "EXHAUSTED"
   111	    with pytest.raises(ValueError):
   112	        st.new_attempt(fp)
   113	
   114	
   115	def test_superseded_revision_rejects_attempts(st):
   116	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   117	    fp1, _ = st.add_revision(lid, dict(EXEC_INPUT))
   118	    changed = dict(EXEC_INPUT); changed["t_ref_revision"] = 1
   119	    st.add_revision(lid, changed)
   120	    with pytest.raises(ValueError):
   121	        st.new_attempt(fp1)
   122	
   123	
   124	def test_backpressure_at_depth_cap(st):
   125	    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   126	    fp, _ = st.add_revision(lid, dict(EXEC_INPUT))
   127	    for _ in range(5):
   128	        st.new_attempt(fp)
   129	    with pytest.raises(Backpressure):
   130	        st.new_attempt(fp)
   131	
   132	
   133	def test_kill_restart_no_loss(tmp_path):
   134	    """Audit F14: durable queue survives process death with no job loss."""
   135	    path = str(tmp_path / "rubinlat.db")
   136	    s = Store(path)
   137	    r = _ingest(s)
   138	    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
   139	    fp, _ = s.add_revision(lid, dict(EXEC_INPUT))
   140	    aid = s.new_attempt(fp)
   141	    s.close()  # process dies
   142	
   143	    s2 = Store(path)  # restart
   144	    assert s2.message_state(r.key_str) == "PROMOTED"
   145	    assert s2.revision(fp)["status"] == "ACTIVE"
   146	    attempts = s2.attempts_for(fp)
   147	    assert len(attempts) == 1 and attempts[0][0] == aid and attempts[0][1] == "QUEUED"
   148	    fp_again, created = s2.add_revision(lid, dict(EXEC_INPUT))
   149	    assert fp_again == fp and not created  # no duplicate revision after restart
   150	    s2.close()
   151	
   152	
   153	# --- scheduler decisions / watermark (audit F1/N1/N5) --------------------------
   154	
   155	W_STOP = 809092000.0
   156	
   157	
   158	def test_wait_until_both_horizons(st):
   159	    h = scheduler.Horizons(ft1_last_event_met=W_STOP - 10, ft2_last_met=W_STOP + 10)
   160	    assert scheduler.decide(W_STOP, h, None) is scheduler.Decision.WAIT_DATA
   161	    h = scheduler.Horizons(ft1_last_event_met=W_STOP + 10, ft2_last_met=W_STOP - 10)
   162	    assert scheduler.decide(W_STOP, h, None) is scheduler.Decision.WAIT_DATA
   163	
   164	
   165	def test_provisional_before_watermark_final_after():
   166	    h = scheduler.Horizons(W_STOP + 100.0, W_STOP + 100.0)
   167	    assert scheduler.decide(W_STOP, h, 1000.0) is scheduler.Decision.RUN_PROVISIONAL
   168	    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
   169	    assert scheduler.decide(W_STOP, h, 1000.0) is scheduler.Decision.RUN_FINAL
   170	
   171	
   172	def test_no_exposure_is_reported_not_run():
   173	    h = scheduler.Horizons(W_STOP + scheduler.T_SETTLE_S, W_STOP + scheduler.T_SETTLE_S)
   174	    assert scheduler.decide(W_STOP, h, 0.0) is scheduler.Decision.NO_EXPOSURE
   175	
   176	
   177	def test_sn_ladder_fake_clock():
   178	    """Audit N5: the 30-365 d SN ladder is exercisable under a fake clock."""
   179	    t_ref = 800000000.0
   180	    clock = scheduler.FakeClock(t_ref)
   181	    start, stop = scheduler.resolve_window_met("SN_W2", t_ref)
   182	    assert (stop - start) == 60 * 86400.0
   183	    # nothing ready at t_ref
   184	    h = scheduler.Horizons(clock.now_met(), clock.now_met())
   185	    assert scheduler.decide(stop, h, None) is scheduler.Decision.WAIT_DATA
   186	    # advance past window end + settle: FINAL
   187	    clock.advance(90 * 86400.0 + scheduler.T_SETTLE_S + 1)
   188	    h = scheduler.Horizons(clock.now_met(), clock.now_met())
   189	    assert scheduler.decide(stop, h, 500.0) is scheduler.Decision.RUN_FINAL
   190	
   191	
   192	def test_trefs_revision_changes_boundaries_not_slot():
   193	    """Audit run 4: slot stable; boundaries move with T_exp."""
   194	    s0 = scheduler.resolve_window_met("SN_W1", 800000000.0)
   195	    s1 = scheduler.resolve_window_met("SN_W1", 800086400.0)  # T_exp revised +1 d
   196	    assert s0 != s1  # boundaries differ -> different fingerprint, same logical job
FILE code/tests/test_vertical_slice.py
     1	"""M1a exit criterion: end-to-end vertical slice on a REAL recorded fixture.
     2	
     3	fixture -> RawMessage -> promotion -> AlertEvent -> scheduled job under a fake
     4	clock -> stub analysis -> schema-valid report JSON.  Every artifact is
     5	validated against its contract along the way.
     6	"""
     7	import json
     8	import sys
     9	import uuid as uuid_mod
    10	from pathlib import Path
    11	
    12	import numpy as np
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
    27	def _mirror_with_data(tmp_path, horizon_met):
    28	    """Tiny synthetic FT1/FT2 mirror whose horizons reach `horizon_met`."""
    29	    mir = Mirror(tmp_path / "mirror")
    30	    ft1 = tmp_path / "ft1.fits"
    31	    ft2 = tmp_path / "ft2.fits"
    32	    fits.HDUList([fits.PrimaryHDU(), _bintable("EVENTS", "TIME",
    33	                 [horizon_met - 500.0, horizon_met])]).writeto(ft1)
    34	    fits.HDUList([fits.PrimaryHDU(), _bintable("SC_DATA", "STOP",
    35	                 [horizon_met - 30.0, horizon_met])]).writeto(ft2)
    36	    mir.sync_file("ft1.fits", lambda n: ft1.read_bytes())
    37	    mir.sync_file("ft2.fits", lambda n: ft2.read_bytes())
    38	    return mir
    39	
    40	
    41	def _bintable(name, col, vals):
    42	    hdu = fits.BinTableHDU.from_columns(
    43	        [fits.Column(name=col, format="D", array=np.array(vals))])
    44	    hdu.name = name
    45	    return hdu
    46	
    47	
    48	def test_vertical_slice_real_packet(tmp_path):
    49	    packet = _load("rubin_alert_sample_v11_1.json")
    50	    st = Store(str(tmp_path / "db.sqlite"))
    51	
    52	    # --- ingest: RawMessage (level 0) ---
    53	    key = identity.kafka_key("lasair-lsst", "lasair_vchandSNe", 2, 42)
    54	    elig, missing = ingest.extract_eligibility(packet)
    55	    assert elig is not None and missing == []
    56	    r = st.ingest_raw(key, "f" * 64, "2026-07-18T10:00:00.000",
    57	                      "sn_candidates", "2026.07.a", missing or None)
    58	    assert r.state == "PROMOTED" and not r.duplicate
    59	
    60	    # --- promotion: AlertEvent (level 1), schema-validated ---
    61	    event = ingest.alert_event(packet, key, "2026-07-18T10:00:00.000",
    62	                               "2026.07.a", "SN", episode_id=0)
    63	    schemas.validate("alertevent.schema", event)
    64	    st.promote(r.key_str, event["identity"]["diaObjectId"], 0,
    65	               "2026-07-18T10:00:05.000", event, "SN")
    66	
    67	    # raw message fixture also validates as a RawMessage document
    68	    raw_doc = {"schema_version": "1", "key": key,
    69	               "received_utc": "2026-07-18T10:00:00.000",
    70	               "payload_sha256": "f" * 64,
    71	               "admitting_filter": {"filter_name": "sn_candidates",
    72	                                    "policy_version": "2026.07.a"},
    73	               "state": "PROMOTED",
    74	               "promotion": {"event": event["identity"],
    75	                             "promoted_utc": "2026-07-18T10:00:05.000"}}
    76	    schemas.validate("rawmessage.schema", raw_doc)
    77	
    78	    # --- logical job + revision (levels 2-3) under a fake clock ---
    79	    t_ref_met = timescale.met_from_time(
    80	        timescale.time_from_mjd_tai(event["t_ref"]["value_mjd_tai"]))
    81	    w_start, w_stop = scheduler.resolve_window_met("SN_W1", t_ref_met)
    82	    horizon = w_stop + scheduler.T_SETTLE_S + 60.0     # past the watermark
    83	    mir = _mirror_with_data(tmp_path, horizon)
    84	
    85	    lid = st.ensure_job(event["identity"]["diaObjectId"], 0, "SN",
    86	                        "PROFILE_SN-r1", "SN_W1")
    87	    exec_input = {
    88	        "seed_ra_deg": event["eligibility"]["ra_deg"],
    89	        "seed_dec_deg": event["eligibility"]["dec_deg"],
    90	        "t_ref_value_mjd_tai": event["t_ref"]["value_mjd_tai"],
    91	        "t_ref_revision": 0,
    92	        "window_start_met": w_start, "window_stop_met": w_stop,
    93	        "data_snapshot_sha256": mir.snapshot_sha256(),
    94	        "analysis_manifest_version": "PROFILE_SN-r1/1",
    95	        "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07",
    96	                             "iso": "iso_P8R3_SOURCE_V3_v1"},
    97	    }
    98	    fp, created = st.add_revision(lid, exec_input)
    99	    assert created
   100	
   101	    h = scheduler.Horizons(Mirror.ft1_horizon_met(tmp_path / "mirror" / "ft1.fits"),
   102	                           Mirror.ft2_horizon_met(tmp_path / "mirror" / "ft2.fits"))
   103	    decision = scheduler.decide(w_stop, h, exposure_s=120000.0)
   104	    assert decision is scheduler.Decision.RUN_FINAL
   105	    st.set_finality(fp, "FINAL")
   106	
   107	    # --- attempt (level 4) + stub analysis -> Result, schema-validated ---
   108	    aid = st.new_attempt(fp)
   109	    result = {
   110	        "schema_version": "1", "attempt_id": aid,
   111	        "logical_id": {"event": event["identity"], "channel": "SN",
   112	                       "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
   113	        "revision_fingerprint_sha256": fp, "outcome": "SUCCESS",
   114	        "data_horizon": {"ft1_last_event_met": h.ft1_last_event_met,
   115	                         "ft2_last_met": h.ft2_last_met,
   116	                         "snapshot_utc": "2026-07-18T10:01:00.000"},
   117	        "exposure_s": 120000.0,
   118	        "likelihood": {"ts": 0.4, "index": None, "index_err": None, "flux": None,
   119	                       "upper_limit": {"value": 3.1e-10, "cl": 0.95,
   120	                                       "method": "profile",
   121	                                       "units": "erg cm-2 s-1"},
   122	                       "npred": 0.2,
   123	                       "convergence": {"converged": True,
   124	                                       "target_norm_at_lower_bound": True,
   125	                                       "nuisance_params_at_bound": [],
   126	                                       "residuals_ok": True},
   127	                       "competing_source_test": {"ran": False}},
   128	    }
   129	    schemas.validate("result.schema", result)
   130	    st.finish_attempt(aid, "SUCCESS")
   131	
   132	    # --- report, schema-validated ---
   133	    report = {
   134	        "schema_version": "1", "report_id": str(uuid_mod.uuid4()),
   135	        "generated_utc": "2026-07-18T10:02:00.000",
   136	        "subject": {"kind": "event", "event": event["identity"], "channel": "SN"},
   137	        "job_blocks": [{"logical_id": result["logical_id"],
   138	                        "revision_fingerprint_sha256": fp,
   139	                        "finality": "FINAL", "latest_outcome": "SUCCESS",
   140	                        "revision_status": "ACTIVE", "superseded_by": None,
   141	                        "result_ref": "results/slice.json",
   142	                        "trials_context": {"windows_searched": 1,
   143	                                           "profiles_searched": 1}}],
   144	        "data_horizon_utc": "2026-07-18T10:01:00.000",
   145	        "regeneration": {"input_sha256s": [mir.snapshot_sha256()],
   146	                         "pipeline_version": "0.1.0.dev0",
   147	                         "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
   148	    }
   149	    schemas.validate("report.schema", report)
   150	    st.close()
   151	
   152	
   153	def test_vertical_slice_incomplete_path(tmp_path):
   154	    """A packet stripped of its object id can only become an INCOMPLETE
   155	    message + message-level notice — never an event (audit runs 5-6)."""
   156	    packet = _load("rubin_alert_sample_v11_1.json")
   157	    broken = json.loads(json.dumps(packet))
   158	    broken.get("diaSource", {}).pop("diaObjectId", None)
   159	    broken.pop("diaObject", None)
   160	    elig, missing = ingest.extract_eligibility(broken)
   161	    assert elig is None and "diaObjectId" in missing
   162	
   163	    st = Store(str(tmp_path / "db.sqlite"))
   164	    key = identity.kafka_key("lasair-lsst", "lasair_vchandSNe", 2, 43)
   165	    r = st.ingest_raw(key, "e" * 64, "2026-07-18T10:00:00.000",
   166	                      "sn_candidates", "2026.07.a", missing,
   167	                      "2026-07-19T10:00:00.000")
   168	    assert r.state == "INCOMPLETE"
   169	
   170	    notice = {"schema_version": "1", "report_id": str(uuid_mod.uuid4()),
   171	              "generated_utc": "2026-07-18T10:05:00.000",
   172	              "subject": {"kind": "message_notice", "raw_message_key": key,
   173	                          "message_state": "INCOMPLETE",
   174	                          "missing_fields": missing},
   175	              "job_blocks": None,
   176	              "regeneration": {"input_sha256s": [], "pipeline_version": "0.1.0.dev0"}}
   177	    schemas.validate("report.schema", notice)
   178	    st.close()
   179	
   180	
   181	def test_nulled_fixture_still_eligible():
   182	    """The nulled derivative (histories/cutouts nulled) must still promote:
   183	    optionality applies to NON-eligibility fields only (F7 vs N4)."""
   184	    packet = _load("rubin_alert_sample_v11_1_nulled.json")
   185	    elig, missing = ingest.extract_eligibility(packet)
   186	    assert elig is not None and missing == []

exec
/bin/zsh -lc 'for f in code/tests/test_schemas.py code/tests/test_mirror.py code/tests/test_observability.py code/tests/test_timescale.py; do echo "FILE $f"; nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
FILE code/tests/test_schemas.py
     1	"""Schema validation suite (M1a). The rejection cases are audit regressions:
     2	each one encodes a finding from M0 audit runs 3-8 as a machine-checked invariant."""
     3	import copy
     4	import sys
     5	from pathlib import Path
     6	
     7	import pytest
     8	
     9	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    10	from rubinlat import schemas  # noqa: E402
    11	
    12	KAFKA_KEY = {"transport": "kafka", "source": "lasair-lsst", "topic": "lasair_vchandFastOrphans",
    13	             "partition": 3, "offset": 918273}
    14	EVENT_REF = {"diaObjectId": "3100448899001", "episodeId": 0}
    15	TRIPLE = {"mjd_tai": 61234.5, "utc_iso": "2026-07-17T11:59:18.000", "met_s": 806932795.0}
    16	
    17	RAWMSG_OK = {
    18	    "schema_version": "1",
    19	    "key": KAFKA_KEY,
    20	    "received_utc": "2026-07-17T12:00:01.000",
    21	    "payload_sha256": "a" * 64,
    22	    "admitting_filter": {"filter_name": "fast_orphans", "policy_version": "2026.07.a"},
    23	    "state": "PROMOTED",
    24	    "promotion": {"event": EVENT_REF, "promoted_utc": "2026-07-17T12:00:02.000"},
    25	}
    26	
    27	ALERT_OK = {
    28	    "schema_version": "1",
    29	    "identity": EVENT_REF,
    30	    "provenance": {"raw_message_key": KAFKA_KEY, "received_utc": "2026-07-17T12:00:01.000",
    31	                   "admitting_policy_version": "2026.07.a"},
    32	    "eligibility": {"ra_deg": 154.773, "dec_deg": 46.453, "epoch": TRIPLE},
    33	    "channel": "SN",
    34	    "t_ref": {"kind": "T_EXP", "value_mjd_tai": 61230.0, "revision": 0},
    35	}
    36	
    37	EXEC_INPUT = {
    38	    "seed_ra_deg": 154.773, "seed_dec_deg": 46.453,
    39	    "t_ref_value_mjd_tai": 61230.0, "t_ref_revision": 0,
    40	    "window_start_met": 806500000.0, "window_stop_met": 809092000.0,
    41	    "data_snapshot_sha256": "b" * 64,
    42	    "analysis_manifest_version": "PROFILE_SN-r1/1",
    43	    "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07"},
    44	}
    45	
    46	JOB_OK = {
    47	    "schema_version": "1",
    48	    "logical_id": {"event": EVENT_REF, "channel": "SN",
    49	                   "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
    50	    "revisions": [{
    51	        "fingerprint_sha256": "c" * 64,
    52	        "execution_input": EXEC_INPUT,
    53	        "status": "ACTIVE",
    54	        "finality": "PROVISIONAL",
    55	        "superseded_by": None,
    56	        "attempts": [{"attempt_id": "12345678-1234-1234-1234-123456789abc",
    57	                      "lifecycle": "DONE", "outcome": "SUCCESS",
    58	                      "started_utc": None, "ended_utc": None, "error": None}],
    59	    }],
    60	}
    61	
    62	RESULT_OK = {
    63	    "schema_version": "1",
    64	    "attempt_id": "12345678-1234-1234-1234-123456789abc",
    65	    "logical_id": JOB_OK["logical_id"],
    66	    "revision_fingerprint_sha256": "c" * 64,
    67	    "outcome": "SUCCESS",
    68	    "data_horizon": {"ft1_last_event_met": 809100000.0, "ft2_last_met": 809101000.0,
    69	                     "snapshot_utc": "2026-07-17T12:00:00.000"},
    70	    "exposure_s": 250000.0,
    71	    "likelihood": {
    72	        "ts": 33.0, "index": -2.17, "index_err": 0.23,
    73	        "flux": None,
    74	        "upper_limit": None,
    75	        "npred": 12.0,
    76	        "convergence": {"converged": True, "target_norm_at_lower_bound": False,
    77	                        "nuisance_params_at_bound": [], "residuals_ok": True},
    78	        "competing_source_test": {"ran": True, "freed_sources": ["4FGL J1010.8+4632"],
    79	                                  "seed_beats_known": True, "delta_ts_vs_known": 18.2},
    80	    },
    81	}
    82	
    83	REPORT_OK = {
    84	    "schema_version": "1",
    85	    "report_id": "12345678-1234-1234-1234-123456789abc",
    86	    "generated_utc": "2026-07-17T13:00:00.000",
    87	    "subject": {"kind": "event", "event": EVENT_REF, "channel": "SN"},
    88	    "job_blocks": [{
    89	        "logical_id": JOB_OK["logical_id"],
    90	        "revision_fingerprint_sha256": "c" * 64,
    91	        "finality": "PROVISIONAL",
    92	        "latest_outcome": "SUCCESS",
    93	        "revision_status": "ACTIVE",
    94	        "superseded_by": None,
    95	        "result_ref": "results/xyz.json",
    96	        "trials_context": {"windows_searched": 5, "profiles_searched": 1},
    97	    }],
    98	    "regeneration": {"input_sha256s": ["b" * 64], "pipeline_version": "0.1.0.dev0"},
    99	}
   100	
   101	
   102	# ---------- golden fixtures validate ----------
   103	
   104	@pytest.mark.parametrize("name,fixture", [
   105	    ("rawmessage.schema", RAWMSG_OK),
   106	    ("alertevent.schema", ALERT_OK),
   107	    ("latjob.schema", JOB_OK),
   108	    ("result.schema", RESULT_OK),
   109	    ("report.schema", REPORT_OK),
   110	])
   111	def test_golden_fixture_valid(name, fixture):
   112	    schemas.validate(name, fixture)
   113	
   114	
   115	# ---------- audit-regression rejections ----------
   116	
   117	def test_kafka_key_without_partition_rejected():
   118	    """M0 audit run 6: Kafka offsets are unique only within a partition."""
   119	    m = copy.deepcopy(RAWMSG_OK)
   120	    del m["key"]["partition"]
   121	    assert not schemas.is_valid("rawmessage.schema", m)
   122	
   123	
   124	def test_promoted_message_requires_promotion_link():
   125	    """Run 6: promotion is an explicit RawMessage->Event link."""
   126	    m = copy.deepcopy(RAWMSG_OK)
   127	    m["promotion"] = None
   128	    assert not schemas.is_valid("rawmessage.schema", m)
   129	
   130	
   131	def test_incomplete_message_cannot_carry_promotion():
   132	    """Run 5: INCOMPLETE lives at message level, never promoted."""
   133	    m = copy.deepcopy(RAWMSG_OK)
   134	    m["state"] = "INCOMPLETE"
   135	    m["enrichment"] = {"attempts": 1, "deadline_utc": "2026-07-18T12:00:01.000"}
   136	    assert not schemas.is_valid("rawmessage.schema", m)  # promotion still present
   137	    m["promotion"] = None
   138	    schemas.validate("rawmessage.schema", m)  # now fine
   139	
   140	
   141	def test_alertevent_provenance_requires_full_tagged_key():
   142	    """Run 7: provenance must carry the full tagged key incl. partition."""
   143	    a = copy.deepcopy(ALERT_OK)
   144	    del a["provenance"]["raw_message_key"]["partition"]
   145	    assert not schemas.is_valid("alertevent.schema", a)
   146	
   147	
   148	def test_alertevent_eligibility_required():
   149	    """Run 5/N4: no event without the eligibility trio."""
   150	    a = copy.deepcopy(ALERT_OK)
   151	    del a["eligibility"]["ra_deg"]
   152	    assert not schemas.is_valid("alertevent.schema", a)
   153	
   154	
   155	def test_superseded_revision_must_name_successor():
   156	    """Run 4/N2: supersession recorded."""
   157	    j = copy.deepcopy(JOB_OK)
   158	    j["revisions"][0]["status"] = "SUPERSEDED"
   159	    j["revisions"][0]["superseded_by"] = None
   160	    assert not schemas.is_valid("latjob.schema", j)
   161	    j["revisions"][0]["superseded_by"] = "d" * 64
   162	    schemas.validate("latjob.schema", j)
   163	
   164	
   165	def test_active_revision_cannot_have_successor():
   166	    j = copy.deepcopy(JOB_OK)
   167	    j["revisions"][0]["superseded_by"] = "d" * 64
   168	    assert not schemas.is_valid("latjob.schema", j)
   169	
   170	
   171	def test_execution_input_requires_seed_position():
   172	    """Run 5/7: fingerprint record must include seed RA/Dec."""
   173	    j = copy.deepcopy(JOB_OK)
   174	    del j["revisions"][0]["execution_input"]["seed_ra_deg"]
   175	    assert not schemas.is_valid("latjob.schema", j)
   176	
   177	
   178	def test_success_result_cannot_have_nuisance_at_bound():
   179	    """N3/F10: fail-closed — SUCCESS may not carry invalid-fit markers."""
   180	    r = copy.deepcopy(RESULT_OK)
   181	    r["likelihood"]["convergence"]["nuisance_params_at_bound"] = ["gll_iem_v07_Norm"]
   182	    assert not schemas.is_valid("result.schema", r)
   183	
   184	
   185	def test_success_result_may_sit_at_null_lower_bound():
   186	    """N3 carve-out: target norm at zero is the EXPECTED null (UL path)."""
   187	    r = copy.deepcopy(RESULT_OK)
   188	    r["likelihood"]["ts"] = 0.1
   189	    r["likelihood"]["convergence"]["target_norm_at_lower_bound"] = True
   190	    r["likelihood"]["upper_limit"] = {"value": 4.5e-10, "cl": 0.95,
   191	                                      "method": "profile", "units": "erg cm-2 s-1"}
   192	    schemas.validate("result.schema", r)
   193	
   194	
   195	def test_no_exposure_result_carries_no_likelihood():
   196	    r = copy.deepcopy(RESULT_OK)
   197	    r["outcome"] = "NO_EXPOSURE"
   198	    assert not schemas.is_valid("result.schema", r)  # likelihood still present
   199	    r["likelihood"] = None
   200	    r["exposure_s"] = 0
   201	    schemas.validate("result.schema", r)
   202	
   203	
   204	def test_message_notice_report_cannot_carry_job_blocks():
   205	    """Run 5/6: INCOMPLETE messages get ingest notices, not job reports."""
   206	    rep = copy.deepcopy(REPORT_OK)
   207	    rep["subject"] = {"kind": "message_notice", "raw_message_key": KAFKA_KEY,
   208	                     "message_state": "INCOMPLETE", "missing_fields": ["diaObjectId"]}
   209	    assert not schemas.is_valid("report.schema", rep)  # job_blocks still present
   210	    rep["job_blocks"] = None
   211	    schemas.validate("report.schema", rep)
FILE code/tests/test_mirror.py
     1	"""Mirror tests: atomic idempotent sync, integrity, horizon extraction (F11/F1)."""
     2	import sys
     3	from pathlib import Path
     4	
     5	import numpy as np
     6	from astropy.io import fits
     7	
     8	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     9	from rubinlat.mirror import Mirror  # noqa: E402
    10	
    11	
    12	def _fetcher(payloads):
    13	    def fetch(name):
    14	        return payloads[name]
    15	    return fetch
    16	
    17	
    18	def test_sync_idempotent(tmp_path):
    19	    m = Mirror(tmp_path / "mirror")
    20	    f = _fetcher({"weekly/photon/w900.fits": b"AAAA"})
    21	    r1 = m.sync_file("weekly/photon/w900.fits", f)
    22	    r2 = m.sync_file("weekly/photon/w900.fits", f)
    23	    assert r1.changed and not r2.changed and r1.sha256 == r2.sha256
    24	    assert m.snapshot_sha256() == m.snapshot_sha256()
    25	
    26	
    27	def test_sync_detects_regenerated_weekly(tmp_path):
    28	    """FSSC regenerates the current-week file after each delivery — content
    29	    change MUST change both the file hash and the snapshot hash."""
    30	    m = Mirror(tmp_path / "mirror")
    31	    r1 = m.sync_file("w900.fits", _fetcher({"w900.fits": b"AAAA"}))
    32	    snap1 = m.snapshot_sha256()
    33	    r2 = m.sync_file("w900.fits", _fetcher({"w900.fits": b"BBBB"}))
    34	    snap2 = m.snapshot_sha256()
    35	    assert r2.changed and r2.sha256 != r1.sha256 and snap1 != snap2
    36	
    37	
    38	def test_no_tmp_debris_and_verify(tmp_path):
    39	    m = Mirror(tmp_path / "mirror")
    40	    m.sync_file("a.fits", _fetcher({"a.fits": b"data"}))
    41	    assert not list((tmp_path / "mirror").glob("*.tmp"))
    42	    assert m.verify() == []
    43	    (tmp_path / "mirror" / "a.fits").write_bytes(b"corrupted")
    44	    assert m.verify() == ["a.fits"]
    45	
    46	
    47	def _write_ft1(path, times):
    48	    cols = [fits.Column(name="TIME", format="D", array=np.array(times))]
    49	    hdu = fits.BinTableHDU.from_columns(cols)
    50	    hdu.name = "EVENTS"
    51	    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(path)
    52	
    53	
    54	def _write_ft2(path, stops):
    55	    cols = [fits.Column(name="STOP", format="D", array=np.array(stops))]
    56	    hdu = fits.BinTableHDU.from_columns(cols)
    57	    hdu.name = "SC_DATA"
    58	    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(path)
    59	
    60	
    61	def test_horizons_from_fits(tmp_path):
    62	    ft1 = tmp_path / "ft1.fits"
    63	    ft2 = tmp_path / "ft2.fits"
    64	    _write_ft1(ft1, [1000.0, 2500.5, 1999.0])
    65	    _write_ft2(ft2, [3000.0, 3600.0])
    66	    assert Mirror.ft1_horizon_met(ft1) == 2500.5
    67	    assert Mirror.ft2_horizon_met(ft2) == 3600.0
FILE code/tests/test_observability.py
     1	"""Baseline observability + cross-partition promotion-link integrity (M1a exits)."""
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
    12	def test_structured_log_line():
    13	    buf = io.StringIO()
    14	    rec = observability.log_event("attempt_done", stream=buf,
    15	                                  attempt_id="x", outcome="SUCCESS")
    16	    parsed = json.loads(buf.getvalue())
    17	    assert parsed["kind"] == "attempt_done" and parsed["outcome"] == "SUCCESS"
    18	    assert rec["attempt_id"] == "x"
    19	
    20	
    21	def test_store_metrics_counts(tmp_path):
    22	    st = Store(str(tmp_path / "db.sqlite"))
    23	    k = identity.kafka_key("lasair", "t", 0, 1)
    24	    st.ingest_raw(k, "a" * 64, "2026-07-18T00:00:00", "f", "v", None)
    25	    lid = st.ensure_job("obj", 0, "SN", "PROFILE_SN-r1", "SN_W1")
    26	    fp, _ = st.add_revision(lid, {
    27	        "seed_ra_deg": 1.0, "seed_dec_deg": 2.0, "t_ref_value_mjd_tai": 61000.0,
    28	        "t_ref_revision": 0, "window_start_met": 0.0, "window_stop_met": 1.0,
    29	        "data_snapshot_sha256": "b" * 64,
    30	        "analysis_manifest_version": "PROFILE_SN-r1/1", "catalog_versions": {}})
    31	    st.new_attempt(fp)
    32	    m = observability.store_metrics(st)
    33	    assert m["queued_depth"] == 1
    34	    assert m["messages"]["PROMOTED"] == 1
    35	    assert m["revisions"]["ACTIVE"] == 1
    36	    assert m["attempt_lifecycle"]["QUEUED"] == 1
    37	    st.close()
    38	
    39	
    40	def test_cross_partition_promotion_link_integrity(tmp_path):
    41	    """M1a exit (audit run 7): same-offset-different-partition messages promote
    42	    to distinct events with distinct, correctly-linked provenance."""
    43	    st = Store(str(tmp_path / "db.sqlite"))
    44	    k0 = identity.kafka_key("lasair", "t", 0, 500)
    45	    k1 = identity.kafka_key("lasair", "t", 1, 500)
    46	    r0 = st.ingest_raw(k0, "a" * 64, "2026-07-18T00:00:00", "f", "v", None)
    47	    r1 = st.ingest_raw(k1, "b" * 64, "2026-07-18T00:00:01", "f", "v", None)
    48	    st.promote(r0.key_str, "objA", 0, "2026-07-18T00:01:00", {}, "SN")
    49	    st.promote(r1.key_str, "objB", 0, "2026-07-18T00:01:01", {}, "GRB_LIKE")
    50	    rowA = st.db.execute("SELECT promoted_dia FROM raw_messages WHERE key_str=?",
    51	                         (r0.key_str,)).fetchone()
    52	    rowB = st.db.execute("SELECT promoted_dia FROM raw_messages WHERE key_str=?",
    53	                         (r1.key_str,)).fetchone()
    54	    assert rowA == ("objA",) and rowB == ("objB",)  # no cross-contamination
    55	    evs = st.db.execute("SELECT dia_object_id FROM events ORDER BY 1").fetchall()
    56	    assert evs == [("objA",), ("objB",)]
    57	    st.close()
FILE code/tests/test_timescale.py
     1	"""Time-authority tests: round-trips + leap-second awareness (no external anchors)."""
     2	import sys
     3	from pathlib import Path
     4	
     5	import pytest
     6	
     7	sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
     8	from rubinlat import timescale as ts  # noqa: E402
     9	
    10	
    11	def test_round_trip_mjd_tai():
    12	    t = ts.time_from_mjd_tai(61234.5)
    13	    assert abs(ts.mjd_tai_from_time(t) - 61234.5) < 1e-9
    14	
    15	
    16	def test_round_trip_met():
    17	    t = ts.time_from_met(500_000_000.0)
    18	    assert abs(ts.met_from_time(t) - 500_000_000.0) < 1e-6
    19	
    20	
    21	def test_triple_is_self_consistent():
    22	    trip = ts.triple_from_mjd_tai(61234.5)
    23	    t_back = ts.time_from_utc_iso(trip["utc_iso"])
    24	    assert abs(ts.met_from_time(t_back) - trip["met_s"]) < 1e-3
    25	    assert abs(ts.mjd_tai_from_time(t_back) - trip["mjd_tai"]) < 1e-8
    26	
    27	
    28	def test_leap_second_awareness():
    29	    """Across the 2015-06-30 leap second, elapsed SI seconds exceed naive UTC
    30	    arithmetic by exactly 1 s. If this fails, MET conversions are broken."""
    31	    t1 = ts.time_from_utc_iso("2015-06-30T23:59:59.000")
    32	    t2 = ts.time_from_utc_iso("2015-07-01T00:00:00.000")
    33	    elapsed = ts.met_from_time(t2) - ts.met_from_time(t1)
    34	    assert abs(elapsed - 2.0) < 1e-6  # 1 naive second + 1 leap second
    35	
    36	
    37	def test_tai_utc_offset_present():
    38	    """TAI-UTC = 37 s in the post-2017 era; sanity that scales are not conflated."""
    39	    t = ts.time_from_utc_iso("2026-01-01T00:00:00.000")
    40	    tai_mjd = ts.mjd_tai_from_time(t)
    41	    utc_mjd = float(t.utc.mjd)
    42	    assert abs((tai_mjd - utc_mjd) * 86400.0 - 37.0) < 1e-3

codex
The suite is green exactly as claimed: `66 passed in 0.47s`. A first substantive discrepancy is already visible: storage marks an eligible message `PROMOTED` before any RawMessage→Event link exists, despite the schema requiring that link. That means a restart between ingest and promotion leaves a durable state the contract itself rejects; I’m testing this and other identity-collision cases directly against temporary databases.
exec
/bin/zsh -lc 'for f in code/manifests/*.yaml code/tests/fixtures/PROVENANCE.md notes/sn2017egm_regression_target.md env/DEV_ENV.txt env/Dockerfile; do echo "FILE $f"; nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
FILE code/manifests/PROFILE_GRB-r1.yaml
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
    43	    target_norm_at_lower_bound: UL_PATH    # audit N3 carve-out
    44	  competing_source_test: {enabled: true, free_within_deg: 1.0}
    45	
    46	diagnostics:
    47	  sun_moon: {mode: report_only}   # r1 records separations; no cut (no calibrated threshold yet)
FILE code/manifests/PROFILE_SN-r1.yaml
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
    43	    target_norm_at_lower_bound: UL_PATH
    44	  competing_source_test: {enabled: true, free_within_deg: 1.0}
    45	
    46	diagnostics:
    47	  sun_moon: {mode: report_only}
FILE code/tests/fixtures/PROVENANCE.md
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
FILE notes/sn2017egm_regression_target.md
     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
     2	
     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
     5	**A&A 709, A229 (2026)**, arXiv:2605.29909. Received 2025-12-12, accepted 2026-03-07.
     6	Extraction made from the arXiv HTML full text (LaTeXML rendering, generated 2026-05-28). Quotes are verbatim from that HTML; **section numbers are given instead of page numbers** (the HTML rendering carries no journal pagination).
     7	
     8	**Context/earlier-claim source:** Li, Liang, Liao, Lei & Fan, "Evidence for GeV emission of the superluminous supernova SN 2017egm", **Phys. Rev. Lett. 136, 111402 (2026)**, arXiv:2407.05968. (Referred to as "Li et al. (2026)" throughout the A&A paper.)
     9	
    10	**Rendering quirk to be aware of:** in the arXiv HTML, several in-text references read "Fig. 15" (e.g., "as is shown in Fig. 15"); these resolve to the figure whose caption is "Figure 3" (the 15-day light-curve / magnetar-model comparison figure). This is a LaTeXML cross-reference artifact, not a 15th figure.
    11	
    12	---
    13	
    14	## 1. Position and host galaxy
    15	
    16	Table 1 ("Sample of nearby (< 200 Mpc) SLSNe used in this study...", Sect. 2.1) lists for SN 2017egm:
    17	
    18	| Name | Type | RA (deg) | Dec (deg) | Discovery date | z | Distance | Peak Mag (r) | Peak date (MJD) | Fermi-LAT TS |
    19	|---|---|---|---|---|---|---|---|---|---|
    20	| SN 2017egm | I | **154.773** | **46.453** | 2017-05-23 | 0.0307 | 135 Mpc | −20.9 | 57926.4 | 25.7 |
    21	
    22	Host galaxy — verbatim (Sect. 1):
    23	
    24	> "The host galaxy of SN 2017egm (NGC 3191) is a massive, metal-rich spiral galaxy, in contrast with most Type I SLSNe, which are mostly found in metal-poor dwarf galaxies (Nicholl et al., 2017)."
    25	
    26	Discovery — verbatim (Sect. 1):
    27	
    28	> "SN 2017egm was first reported by the Gaia telescope as Gaia17biu on May 23, 2017. At a redshift of z=0.03 (135 Mpc ...), it was the closest type I SLSNe at the time of detection"
    29	
    30	The LAT analyses are run **at the SN optical position** (Table 1 note: "The TS of a putative γ-ray signal was evaluated with a Fermi-LAT analysis at the SN optical position"). The best-fit γ-ray localization (Sect. 3.3) is:
    31	
    32	> "The best localization is at RAJ2000=154.81°, DecJ2000=46.41° (∼0.05° from the optical position; see also Sect. 4) with a 95% error radius of 0.12°."
    33	
    34	(For comparison, Li et al. (2026) quote the SN optical position as RA=154.79°, Dec=46.40° and a γ-ray localization 95% error radius of 0.18° — from the Li et al. arXiv HTML, summarized retrieval; see Sect. 6 below.)
    35	
    36	## 2. Explosion / discovery epoch T0
    37	
    38	The paper anchors T0 to the **discovery date**, MJD 57896 = 2017-05-23. Verbatim (Appendix B):
    39	
    40	> "As in Sects. 3 and 5.2, T0 is set to the discovery time (57896 MJD)."
    41	
    42	Figure 3 caption states (verbatim):
    43	
    44	> "Hereafter the T0 value is taken at the discovery date 23 of March 2017."
    45	
    46	**Note:** "23 of March 2017" is an apparent typo **in the paper itself** (checked against the raw HTML); the discovery date given everywhere else (Table 1, Sect. 1, Appendix B) is 2017-05-23, and MJD 57896 = 2017-05-23. Use **T0 = MJD 57896 (2017-05-23)**.
    47	
    48	Optical r-band peak (Sect. 2.2, verbatim): "Using Gaussian process interpolation we obtained the r band peak epoch of SN 2017egm to be MJD 57926.4±1."
    49	
    50	The paper uses "post-explosion" and "post-discovery" loosely interchangeably; all quoted day offsets ("~50 days", "~120 days", "~130 days") are measured from T0 = MJD 57896. (With that T0, the Bayesian block spans days 43–155; the abstract rounds this to "between 50 and 160 days after explosion".)
    51	
    52	## 3. LAT analysis configuration (Sect. 2.3 unless noted)
    53	
    54	Energy range and event class — verbatim:
    55	
    56	> "we performed two different types of Fermi-LAT light curve analyses in the 100 MeV – 100 GeV energy range. A first one spanning the entire dataset available (16.5 years; 2008-08-05 to 2025-02-05) with a time bin of 6 months using Pass8 R3 SOURCE events (Atwood et al., 2013; Bruel et al., 2018)."
    57	
    58	> "Then a second light curve with finer 15-day time bins over 20 months around the SN (2 months before and 18 months after) is produced for the interesting candidates."
    59	
    60	Summed likelihood over PSF event types, with the zenith cuts — verbatim:
    61	
    62	> "We performed a summed likelihood with 4 components: three components (PSF1, PSF2, and PSF3) in the 100 MeV – 1 GeV energy range, with a zenith angle cut of <90° and a single component above 1 GeV with all event types and a broader maximum zenith angle cut of 105°."
    63	
    64	(Note: the preceding sentence says they "jointly fit events with different angular reconstruction quality (the so called PSF0 to PSF3 event types)"; PSF0 is dropped below 1 GeV per the quote above.)
    65	
    66	Binning, ROI, tools, energy dispersion — verbatim:
    67	
    68	> "We performed a binned analysis within a region of interest (ROI) of 10°×10° centered at the SLSN optical position with 8 energy bins per decade, and spatial bins of 0.05°. The data reduction was performed using the LAT Fermitools version 2.4.0 and fermipy (Wood et al., 2017) version 1.4."
    69	
    70	> "we used the science tools parameter edisp_bins = −2."
    71	
    72	Diffuse and catalog background model — verbatim:
    73	
    74	> "The Galactic diffuse emission was modeled by the standard file gll_iem_v07.fits (Acero et al., 2016) and the isotropic diffuse emission were described by the tabulated model in iso_P8R3_SOURCE_V3_v1.txt."
    75	
    76	> "our starting point is the latest release of the Fermi-LAT catalog (4FGL-DR4), which is based on 14 years of data (Abdollahi et al., 2022; Ballet et al., 2023). We added all sources up to a distance of 15° from the center of the ROI."
    77	
    78	Fitting procedure — verbatim:
    79	
    80	> "We then used the optimize function of fermipy ... Finally we performed another fit leaving only the normalization of the nearby sources (<3°) free to vary, together with the isotropic and diffuse components."
    81	
    82	Target source hypothesis — verbatim:
    83	
    84	> "we added a point source to the sky model at the optical SN position with a simple power-law spectrum E^−Γ with a fixed spectral index of Γ=2."
    85	
    86	Light-curve fitting — verbatim:
    87	
    88	> "we performed our light curve analysis with the lightcurve function of fermipy with 6-month and 15-day time bins where the Galactic diffuse background normalization is frozen to the best-fit value of the full time period. In order to accommodate variable sources in the ROI over time (other than our target), the normalization was set free for any source reaching TS>16 in any time bin."
    89	
    90	Upper limits: Bayesian (Helene 1983) via `IntegralUpperLimit.calc_int`; "upper limits at a 95% confidence level are reported for detections with TS<4 and flux points otherwise."
    91	
    92	### Time windows analyzed
    93	
    94	1. **Fixed discovery window (trial-minimizing detection window):** "a fixed time window (T_SN ⟹ T_SN + 12 months), and with a fixed spectral index of 2.0" (Sect. 3). With T0 = MJD 57896 this is **MJD 57896 → ~58261**.
    95	2. **Long-term light curve:** 6-month bins over 16 yr; figure spans Fermi launch to Aug 2024; dataset given as 2008-08-05 to 2025-02-05 (Sects. 2.3, 3.1).
    96	3. **Refined light curve:** 15-day bins, "starting 2 months before the SN explosion and extending to 18 months after" (Sect. 3.2), i.e., approx. MJD 57835 → 58443 (the paper's own block edges below imply the binning grid runs 57835 → 58482).
    97	4. **Bayesian-block detection window (the "50–160 d" window)** — verbatim (Sect. 3.2):
    98	
    99	> "A total of three blocks are found: two non-detections and a γ-ray signal well represented by a single block from 57939 MJD (2017-07-05) to 58051 MJD (2017-10-25) for a total duration of 112 days."
   100	
   101	5. **Spectral-analysis window** = the 112-day block, with (Sect. 3.3, verbatim): "the level of Galactic diffuse emission cannot be well constrained, and its normalization is fixed to the best-fit value derived from the 20-month analysis (norm=0.89). The isotropic diffuse emission and the normalization of the brightest source 4FGL J1015.0+4926 in the ROI was set free."
   102	
   103	## 4. Reported detection
   104	
   105	Abstract — verbatim:
   106	
   107	> "Among the sample, only SN 2017egm shows significant γ-ray emission, with likelihood test statistic (TS) values of 26-33 (i.e., >5σ) depending on the adopted time window. The signal arises between 50 and 160 days after explosion and is well described by a power-law spectrum with index Γ=2.17±0.23."
   108	
   109	Fixed one-year window (Sect. 3) — verbatim:
   110	
   111	> "only SN 2017egm shows a significant γ-ray emission within the first year with a TS of 25.7 corresponding to ∼5σ pretrial for one degree of freedom (the normalization) and 4.7σ post-trial considering that six SLSNe were tested. When the spectral index is let free (2 degrees of freedom) for SN 2017egm, the best fitted index is 2.1±0.2 for a TS of 28.1, which also corresponds to ∼5σ."
   112	
   113	15-day light curve (Sect. 3.2) — verbatim:
   114	
   115	> "no signal is detected within the first ∼50 days after the explosion. Then the γ-ray emission rises, reaching a peak significance of TS∼22 at T∼130 days post-explosion."
   116	
   117	(Also Sect. 3.2: the finer light curve "confirms the detection of a delayed γ-ray emission that peaks approximately 120 days after the SN explosion".)
   118	
   119	Bayesian-block window (Sect. 3.3) — verbatim:
   120	
   121	> "Assuming a power-law spectral model, the likelihood analysis results in a significance of TS=33 for SN 2017egm when the position is fixed at the SN optical position. With two degrees of freedom for the source (normalization and spectral index), this corresponds to a 5.4σ detection."
   122	
   123	Spectral parameters (Sect. 3.3) — verbatim:
   124	
   125	> "The SN best-fit spectral model parameters are Γ=2.17±0.23 and a normalization N0=(0.82±0.22)×10^−12 cm−2 s−1 MeV−1 for a reference energy of 1 GeV."
   126	
   127	> "We tested for spectral curvature with an exponential cutoff power-law model, which resulted in a marginal likelihood improvement of ΔlogL∼3."
   128	
   129	Robustness to single photon (Sect. 3.3) — verbatim:
   130	
   131	> "in the Bayesian block time interval, one photon of high energy (E= 6.8 GeV) has a high association probability (0.94) ... we performed a likelihood analysis where this single photon is removed. This resulted in a TS=25 (instead of 33) indicating that most of the significance does not depend on a single photon."
   132	
   133	Conclusions (Sect. 8, item 1) — verbatim:
   134	
   135	> "We found the likelihood TS to be TS=26 in a fixed one-year time window post-explosion or TS=33 in the Bayesian time block. Both TS are reported assuming a position fixed to the SN optical one. The optimal time window starts ∼50 days after the explosion and lasts for 112 days up to late October of the same year."
   136	
   137	### Associated photons (Appendix A, Table 2)
   138	
   139	Table 2 caption (verbatim): "Arrival time, energy, and distance from the nominal optical position of SN 2017egm for the list of events shown in Fig. 4 with an association probability larger than 50%. Time is provided in mission elapsed time (MET)." — **12 events** are listed over the 20-month window:
   140	
   141	| MET (s) | Prob. | Energy (GeV) | Dist. (deg) |
   142	|---|---|---|---|
   143	| 514977340.8 | 0.72 | 2.34 | 0.071 |
   144	| 525330848.1 | 0.57 | 0.76 | 0.053 |
   145	| 527775943.4 | 0.57 | 3.55 | 0.213 |
   146	| 527900219.8 | 0.71 | 1.74 | 0.142 |
   147	| 529193069.7 | 0.95 | 6.87 | 0.056 |
   148	| 529535373.0 | 0.58 | 1.56 | 0.045 |
   149	| 530258550.6 | 0.84 | 2.07 | 0.016 |
   150	| 533858313.2 | 0.91 | 6.41 | 0.054 |
   151	| 548673784.0 | 0.87 | 3.05 | 0.087 |
   152	| 559162934.5 | 0.67 | 2.03 | 0.151 |
   153	| 563875293.0 | 0.80 | 2.52 | 0.121 |
   154	| 566353118.7 | 0.66 | 1.89 | 0.180 |
   155	
   156	DERIVED (my MET→UTC conversion, not stated in the paper): 6 of the 12 events (MET ≈ 525.33e6 – 530.26e6) fall inside the Bayesian block MJD 57939–58051; the first event (MET 514977340.8 ≈ 2017-04-27) precedes T0 and lies in the "2 months before" part of the light-curve window. Treat these date assignments as approximate (leap-second-level accuracy only).
   157	
   158	### SED points (Appendix A, Table 3; Bayesian-block interval, Γ=2 fixed per bin)
   159	
   160	Caption (verbatim): "Fermi-LAT energy flux data points in the time interval defined by the Bayesian block algorithm (2017-07-05 to 2017-10-25) ... errors in parenthesis are statistical and at the 1σ level, while upper limits are provided at 2σ level."
   161	
   162	| E (GeV) [band] | E²dN/dE (10⁻¹² erg cm⁻² s⁻¹) | TS |
   163	|---|---|---|
   164	| 0.19 (0.10–0.37) | 1.07 (−0.99, +1.06) | 1.2 |
   165	| 0.72 (0.37–1.39) | 1.72 (−0.54, +0.63) | 18.2 |
   166	| 2.68 (1.39–5.18) | 1.27 (−0.58, +0.72) | 11.6 |
   167	| 10.00 (5.18–19.31) | 0.76 (−0.59, +0.98) | 5.5 |
   168	| 37.28 (19.31–71.97) | <3.8 | 0.0 |
   169	
   170	### Flux / luminosity
   171	
   172	- The paper quotes the power-law **normalization** (above) rather than an integrated photon/energy flux for its own analysis. **DERIVED (not in paper):** integrating N0=(0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹, Γ=2.17 over 0.1–100 GeV gives photon flux ≈ 1.0×10⁻⁸ ph cm⁻² s⁻¹ and energy flux ≈ 8×10⁻¹² erg cm⁻² s⁻¹, i.e., L_γ ≈ 1.7×10⁴³ erg s⁻¹ at 135 Mpc (~25% statistical uncertainty from N0 alone). Consistent with the paper's statement (Sect. 5.2, verbatim): "one can compare the energy radiated in optical and in γ-rays at ∼100 days post-SN explosion, which in our case yields Lγ/Lopt∼1 for simultaneous observations".
   173	- For context, Li et al. (2026) quote (their paper, 0.5–500 GeV): flux (1.9±0.6)×10⁻⁹ ph cm⁻² s⁻¹ and isotropic luminosity (9.0±2.4)×10⁴² erg s⁻¹. (Retrieved from the Li et al. arXiv HTML via summarization — treat exact wording as UNVERIFIED verbatim, numbers cross-checked against the A&A paper where overlapping.)
   174	
   175	## 5. Upper limits in other windows / targets
   176	
   177	- Other five SLSNe in the sample (SN 2018bsz, SN 2019ieh, SN 2020wnt, SN 2021adxl, SN 2022mma): one-year-window TS values in Table 1 are 0, 5.9, 0, 2.2, 0. Sect. 3.1 (verbatim): "besides SN 2017egm, no time bin with TS>4 is observed for other targets". For SN 2019ieh (Sect. 3): "we changed it to 1.5 (2.5), which resulted in a TS of 9.6 (4.3) for SN 2019ieh" and (Sect. 3.1) "the light curve with 6 month time bins confirms that there is no significant emission."
   178	- SN 2017egm non-detection blocks (Sect. 3.2, verbatim): "We computed upper limits for the blocks with non-detections. The first corresponds to a single bin prior to the γ-ray emission (from MJD 57835 to 57939), while the last block is divided in two bins (MJD 58051 to 58192 and MJD 58239 to 58482) as per the coverage limitations owing to recovery from the failure of one of the solar array rotator drives on Fermi." **Numeric UL values for these blocks are shown only in the figure (Fig. 3), not tabulated — UNVERIFIED numerically.**
   179	- Highest SED band UL: <3.8×10⁻¹² erg cm⁻² s⁻¹ (2σ, 19.31–71.97 GeV; Table 3).
   180	- Late-time constraint (Sect. 5.1, verbatim): "this is not possible for SN 2017egm, as the upper limits derived at later times are not sufficiently constraining."
   181	- All light-curve ULs are 95% CL, Bayesian (Helene 1983), reported when TS<4.
   182	
   183	## 6. Relation to the earlier Li et al. (2026) claim
   184	
   185	Overall: **agreement / confirmation**, with quantitative differences attributed to setup. Sect. 3.4 (verbatim):
   186	
   187	> "Our detailed study confirms the evidence found by Li et al. (2026). We note that there are some variations in the analysis setup such as energy range, time range, and spatial binning size that could explain some of the differences in TS that are observed. In particular their 1-year analysis (shown in their Fig. S2) starts on August 4, 2017, and yields a TS=23.8. As our Bayesian block analysis yields a starting date on July 5, 2017, we can assume that some signal is lost by starting in August. This difference and the fact that we carry out a joint likelihood with PSF event type (i.e., a more sensitive analysis) might explain the slight differences observed."
   188	
   189	> "Concerning the spectral parameters obtained in this study (Γ=2.17±0.23), they indicate a marginally harder spectrum compared to those reported by Li et al. (2026) of Γ=2.6±0.4. This difference may be attributed to the differing energy ranges employed; 0.5–500 GeV in the aforementioned study, whereas our analysis was conducted within the 0.1–100 GeV range. If we reproduce the same energy range of their analysis, we obtain similar results (Γ=2.6±0.3)."
   190	
   191	Localization (Sect. 3.3, verbatim): "This localization is compatible with the position reported in Li et al. (2026) with a slightly smaller 95% error compared to their study (0.18°)."
   192	
   193	Conclusions (Sect. 8, verbatim): "From the targets in our sample, only SN 2017egm is detected, confirming the report by Li et al. (2026)."
   194	
   195	On the earlier Acharyya et al. (2023) non-detection — Sect. 1 (verbatim): "in a 6 month time bin for SN 2017egm with Fermi-LAT data an interesting hint of a signal (test statistic TS of 10.1) is reported but not considered further"; and Sect. 3.4 (verbatim): "for faint sources, the coarse spatial bin size (0.1°) can significantly degrade the source significance".
   196	
   197	Counterpart caveat (Sect. 4, verbatim): "although the giga-electronvolt excess is spatially consistent with the position of several quasars, the existing multiwavelength monitoring does not strongly support any association other than SN 2017egm."
   198	
   199	Li et al. (2026) headline numbers for context (from their abstract, verbatim, and arXiv HTML): "a transient γ-ray source appearing about 2 months after this event and lasting a few months. Monte Carlo simulations show that the γ-ray signal has a global significance of at least 4σ". Their config: 0.5–500 GeV, P8R3_SOURCE_V3 (evclass=128, evtype=3), zmax=100°, 14°×14° ROI, TS≈29.6–30.1 in a window 2017-07-23 → 2017-11-23. (HTML-summarization retrieval; verbatim wording UNVERIFIED, but Γ, energy range, and 0.18° r95 independently corroborated by the A&A paper's Sects. 3.3–3.4.)
   200	
   201	---
   202	
   203	## M1 regression spec (RubinLAT pipeline)
   204	
   205	Translation of the A&A 709, A229 (2026) configuration into concrete pipeline-test parameters. Everything below is traceable to Sects. 2.3, 3, 3.2, 3.3 above unless marked DERIVED or UNVERIFIED.
   206	
   207	### Target / seed
   208	| Parameter | Value | Provenance |
   209	|---|---|---|
   210	| Seed position (SN optical) | RA=154.773°, Dec=46.453° (J2000) | Table 1 |
   211	| Cross-check localization | RA=154.81°, Dec=46.41°, r95=0.12° | Sect. 3.3 |
   212	| Host | NGC 3191, z=0.0307, d=135 Mpc | Table 1, Sect. 1 |
   213	| T0 | MJD 57896.0 = 2017-05-23 (discovery; paper's Fig. 3 caption "23 of March 2017" is a typo) | Appendix B, Table 1 |
   214	
   215	### Time windows
   216	| Window | MJD range | Purpose | Paper result |
   217	|---|---|---|---|
   218	| W1: fixed 1-yr | 57896 → 58261 (T0 + 12 months; end MJD DERIVED as T0+365 d, exact stop not stated) | detection test, Γ=2 fixed | TS=25.7 (Γ free: TS=28.1, Γ=2.1±0.2) |
   219	| W2: Bayesian block | 57939 → 58051 (112 d) | spectral window | TS=33 (5.4σ, 2 dof), Γ=2.17±0.23 |
   220	| W3: pre-block | 57835 → 57939 | UL bin | TS<4, 95% UL (numeric value UNVERIFIED) |
   221	| W4a/W4b: post-block | 58051 → 58192 and 58239 → 58482 | UL bins | TS<4, 95% ULs (numeric values UNVERIFIED) |
   222	| LC binning | 15-d bins over T0−2 months → T0+18 months | light curve | peak bin TS≈22 near T0+130 d |
   223	
   224	### Analysis configuration (replicate exactly for tightest tolerance)
   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
   226	- Events: **P8R3 SOURCE** (evclass=128). Summed likelihood, 4 components: PSF1/PSF2/PSF3 in 0.1–1 GeV with **zmax=90°**; all event types (evtype=3) in 1–100 GeV with **zmax=105°**.
   227	- Binned analysis; ROI **10°×10°**, pixel **0.05°**, centered on SN optical position.
   228	- Backgrounds: `gll_iem_v07.fits` + `iso_P8R3_SOURCE_V3_v1.txt`; **4FGL-DR4** sources to 15°; free normalizations for sources <3° + iso + Galactic diffuse in the baseline fit; for the W2 spectral fit freeze Galactic norm to 0.89 (their 20-month value) and free only iso + 4FGL J1015.0+4926.
   229	- Target model: point source at optical position, power law; Γ=2 fixed for detection/LC runs; Γ free for spectral run.
   230	- Software of record: Fermitools 2.4.0, fermipy 1.4 (fermipy `lightcurve`, `optimize`, `localize`; `gtsrcprob` for photon weights; ULs via `IntegralUpperLimit.calc_int`, 95% CL when TS<4).
   231	
   232	### Pass criteria (proposed; tolerances are DERIVED engineering choices, not from the paper)
   233	| Check | Expected | Tolerance / gate |
   234	|---|---|---|
   235	| TS in W2 (Γ free, optical position) | 33 | pass: TS in [26, 40] if PSF-type summed likelihood replicated; widen to [20, 40] for a single-component (no PSF split) pipeline — cross-study spread is documented: 23.8 (Li setup), 10.1 (Acharyya 0.1°-pixel setup) |
   236	| TS in W1 (Γ=2 fixed) | 25.7 | pass: TS in [20, 32] (same caveats) |
   237	| Photon index in W2 | 2.17 ± 0.23 | pass: within ±2σ combined, i.e. Γ in [1.7, 2.7] |
   238	| N0 @ 1 GeV in W2 | (0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹ | pass: within a factor 2 |
   239	| Photon flux 0.1–100 GeV, W2 (DERIVED) | ≈1.0e−8 ph cm⁻² s⁻¹ | sanity only, factor 2 |
   240	| Energy flux 0.1–100 GeV, W2 (DERIVED) | ≈8e−12 erg cm⁻² s⁻¹ (L_γ≈1.7e43 erg s⁻¹ @135 Mpc) | sanity only, factor 2 |
   241	| Single-photon leverage | removing the E=6.87 GeV photon (MET 529193069.7, P=0.95, 0.056° offset) drops TS 33→25 | qualitative: pipeline `gtsrcprob` should find this photon with P>0.9 |
   242	| Localization | fit within 0.12° (r95) of RA=154.81°, Dec=46.41°; consistent with optical position (ΔlogL≈0.5 only) | pass if optical position inside fitted r95 |
   243	| Null windows W3/W4 | TS<4 | pass: TS<9 (allows fluctuation); report 95% ULs |
   244	| SED shape | bin TS pattern ≈ {1.2, 18.2, 11.6, 5.5, 0.0} across the 5 Table-3 bands; signal dominated by 0.37–5.18 GeV | qualitative match |
   245	
   246	### Known systematics that move TS (document, don't fail on them)
   247	1. Spatial pixel size: 0.1° pixels can severely degrade faint-source TS (Sect. 3.4, citing Acero et al. 2022 Kepler SNR case). Use 0.05°.
   248	2. Window start: starting 2017-08-04 instead of 2017-07-05 loses signal (Li et al. TS=23.8 vs 33).
   249	3. Energy range: 0.5–500 GeV yields softer Γ=2.6±0.3 (paper reproduced Li et al. with their range).
   250	4. No PSF-type summed likelihood → less sensitive analysis, lower TS.
   251	5. Fermi solar-array anomaly: ~18 days of data lost in March–April 2018 (affects W4 coverage only, not W2).
   252	
   253	### UNVERIFIED / not stated in the paper
   254	- Exact stop MET/MJD of the W1 one-year window ("T_SN + 12 months" only).
   255	- Numeric UL values for W3/W4 blocks (figure-only).
   256	- gtmktime filter expression, DATA_QUAL/LAT_CONFIG cuts (not stated; assume standard `(DATA_QUAL>0)&&(LAT_CONFIG==1)`— UNVERIFIED assumption).
   257	- Whether the 15-day LC bins align exactly to MJD 57835 grid (inferred from block edges).
   258	- Li et al. verbatim internals (retrieved via summarization, not direct quotation).
FILE env/DEV_ENV.txt
     1	dev deps: 3.12.2
FILE env/Dockerfile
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

exec
/bin/zsh -lc 'nl -ba env/threeML.lock.yml' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	name: threeML
     2	channels:
     3	  - conda-forge
     4	  - defaults
     5	  - fermi
     6	  - xspecmodels
     7	  - threeml
     8	dependencies:
     9	  - algopy=0.6.1
    10	  - antlr-python-runtime=4.9.3
    11	  - anyio=4.6.0
    12	  - appnope=0.1.4
    13	  - argon2-cffi=23.1.0
    14	  - argon2-cffi-bindings=21.2.0
    15	  - arrow=1.3.0
    16	  - arviz=0.17.1
    17	  - astromodels=2.4.2
    18	  - astropy=6.0.1
    19	  - astropy-iers-data=0.2024.10.14.0.32.55
    20	  - astroquery=0.4.7
    21	  - asttokens=2.4.1
    22	  - async-lru=2.0.4
    23	  - attrs=24.2.0
    24	  - babel=2.14.0
    25	  - backports=1.0
    26	  - backports.tarfile=1.0.0
    27	  - beautifulsoup4=4.12.3
    28	  - bleach=6.1.0
    29	  - blosc=1.21.6
    30	  - brotli=1.1.0
    31	  - brotli-bin=1.1.0
    32	  - brotli-python=1.1.0
    33	  - bzip2=1.0.8
    34	  - c-ares=1.34.1
    35	  - c-blosc2=2.15.1
    36	  - ca-certificates=2026.2.25
    37	  - cached-property=1.5.2
    38	  - cached_property=1.5.2
    39	  - certifi=2025.8.3
    40	  - cffi=1.17.1
    41	  - cfitsio=4.1.0
    42	  - charset-normalizer=3.4.0
    43	  - clhep=2.4.5.3
    44	  - colorama=0.4.6
    45	  - comm=0.2.2
    46	  - contourpy=1.3.0
    47	  - corner=2.2.2
    48	  - cppunit=1.15.1
    49	  - cycler=0.12.1
    50	  - cython=3.0.11
    51	  - debugpy=1.8.7
    52	  - decorator=5.1.1
    53	  - defusedxml=0.7.1
    54	  - dill=0.3.9
    55	  - dynesty=2.1.4
    56	  - emcee=3.1.6
    57	  - entrypoints=0.4
    58	  - exceptiongroup=1.2.2
    59	  - executing=2.1.0
    60	  - f2c=20210323183018
    61	  - fermitools=2.2.0
    62	  - fermitools-data=0.18
    63	  - fftw=3.3.10
    64	  - fonttools=4.54.1
    65	  - fqdn=1.5.1
    66	  - freetype=2.12.1
    67	  - future=1.0.0
    68	  - getdist=1.5.3
    69	  - gsl=2.7.1
    70	  - h11=0.14.0
    71	  - h2=4.1.0
    72	  - h5netcdf=1.4.0
    73	  - h5py=3.11.0
    74	  - hdf5=1.14.3
    75	  - healpix_cxx=3.31
    76	  - hpack=4.0.0
    77	  - html5lib=1.1
    78	  - httpcore=1.0.6
    79	  - httpx=0.27.2
    80	  - hyperframe=6.0.1
    81	  - icu=75.1
    82	  - idna=3.10
    83	  - iminuit=2.30.0
    84	  - importlib-metadata=8.5.0
    85	  - importlib-resources=6.4.5
    86	  - importlib_metadata=8.5.0
    87	  - importlib_resources=6.4.5
    88	  - interpolation=2.2.7
    89	  - ipykernel=6.29.5
    90	  - ipyparallel=8.8.0
    91	  - ipython=8.18.1
    92	  - ipywidgets=8.1.5
    93	  - isoduration=20.11.0
    94	  - jaraco.classes=3.4.0
    95	  - jaraco.context=5.3.0
    96	  - jaraco.functools=4.0.0
    97	  - jedi=0.19.1
    98	  - jinja2=3.1.4
    99	  - joblib=1.4.2
   100	  - json5=0.9.25
   101	  - jsonpointer=3.0.0
   102	  - jsonschema=4.23.0
   103	  - jsonschema-specifications=2024.10.1
   104	  - jsonschema-with-format-nongpl=4.23.0
   105	  - jupyter-lsp=2.2.5
   106	  - jupyter_client=8.6.3
   107	  - jupyter_core=5.7.2
   108	  - jupyter_events=0.10.0
   109	  - jupyter_server=2.14.2
   110	  - jupyter_server_terminals=0.5.3
   111	  - jupyterlab=4.2.5
   112	  - jupyterlab_pygments=0.3.0
   113	  - jupyterlab_server=2.27.3
   114	  - jupyterlab_widgets=3.0.13
   115	  - keyring=25.4.1
   116	  - kiwisolver=1.4.7
   117	  - krb5=1.21.3
   118	  - lcms2=2.16
   119	  - lerc=4.0.0
   120	  - libaec=1.1.3
   121	  - libblas=3.9.0
   122	  - libbrotlicommon=1.1.0
   123	  - libbrotlidec=1.1.0
   124	  - libbrotlienc=1.1.0
   125	  - libcblas=3.9.0
   126	  - libcurl=8.10.1
   127	  - libcxx=19.1.1
   128	  - libdeflate=1.22
   129	  - libedit=3.1.20191231
   130	  - libev=4.33
   131	  - libevent=2.1.12
   132	  - libffi=3.4.2
   133	  - libgfortran=5.0.0
   134	  - libgfortran5=13.2.0
   135	  - libhwloc=2.11.2
   136	  - libiconv=1.17
   137	  - libjpeg-turbo=3.0.0
   138	  - liblapack=3.9.0
   139	  - libllvm14=14.0.6
   140	  - libnghttp2=1.58.0
   141	  - libopenblas=0.3.27
   142	  - libpng=1.6.44
   143	  - libsodium=1.0.20
   144	  - libsqlite=3.46.1
   145	  - libssh2=1.11.0
   146	  - libtiff=4.7.0
   147	  - libwebp-base=1.4.0
   148	  - libxcb=1.17.0
   149	  - libxml2=2.13.4
   150	  - libzlib=1.3.1
   151	  - llvm-openmp=19.1.1
   152	  - llvmlite=0.43.0
   153	  - lz4-c=1.9.4
   154	  - markdown-it-py=3.0.0
   155	  - markupsafe=3.0.1
   156	  - matplotlib-inline=0.1.7
   157	  - mdurl=0.1.2
   158	  - mistune=3.0.2
   159	  - more-itertools=10.5.0
   160	  - mpi=1.0
   161	  - mpi4py=4.0.1
   162	  - munkres=1.1.4
   163	  - nbclient=0.10.0
   164	  - nbconvert-core=7.16.4
   165	  - nbformat=5.10.4
   166	  - ncurses=6.5
   167	  - nest-asyncio=1.6.0
   168	  - notebook=7.2.2
   169	  - notebook-shim=0.2.4
   170	  - numba=0.60.0
   171	  - numdifftools=0.9.41
   172	  - numexpr=2.10.1
   173	  - numpy=1.26.4
   174	  - omegaconf=2.3.0
   175	  - openjpeg=2.5.2
   176	  - openmpi=5.0.5
   177	  - openssl=3.6.1
   178	  - overrides=7.7.0
   179	  - packaging=24.1
   180	  - pandas=2.2.3
   181	  - pandocfilters=1.5.0
   182	  - parso=0.8.4
   183	  - patsy=0.5.6
   184	  - pexpect=4.9.0
   185	  - pgplot=5.2.2
   186	  - pickleshare=0.7.5
   187	  - pillow=10.4.0
   188	  - pip=24.2
   189	  - pkgutil-resolve-name=1.3.10
   190	  - platformdirs=4.3.6
   191	  - pmw=2.0.1
   192	  - prometheus_client=0.21.0
   193	  - prompt-toolkit=3.0.48
   194	  - psutil=6.0.0
   195	  - pthread-stubs=0.4
   196	  - ptyprocess=0.7.0
   197	  - pure_eval=0.2.3
   198	  - py-cpuinfo=9.0.0
   199	  - pycparser=2.22
   200	  - pyerfa=2.0.1.4
   201	  - pygments=2.18.0
   202	  - pyobjc-core=10.3.1
   203	  - pyobjc-framework-cocoa=10.3.1
   204	  - pyparsing=3.2.0
   205	  - pysocks=1.7.1
   206	  - pytables=3.9.2
   207	  - python=3.9.20
   208	  - python-dateutil=2.9.0
   209	  - python-fastjsonschema=2.20.0
   210	  - python-json-logger=2.0.7
   211	  - python-tzdata=2024.2
   212	  - python_abi=3.9
   213	  - pytz=2024.1
   214	  - pyvo=1.5.2
   215	  - pyyaml=6.0.2
   216	  - pyzmq=26.2.0
   217	  - readline=8.2
   218	  - referencing=0.35.1
   219	  - requests=2.32.3
   220	  - rfc3339-validator=0.1.4
   221	  - rfc3986-validator=0.1.1
   222	  - rich=13.9.2
   223	  - rpds-py=0.20.0
   224	  - scipy=1.13.1
   225	  - send2trash=1.8.3
   226	  - setuptools=75.1.0
   227	  - six=1.16.0
   228	  - snappy=1.2.1
   229	  - sniffio=1.3.1
   230	  - soupsieve=2.5
   231	  - speclite=0.14
   232	  - stack_data=0.6.2
   233	  - statsmodels=0.14.4
   234	  - terminado=0.18.1
   235	  - tinycss2=1.3.0
   236	  - tk=8.6.13
   237	  - tomli=2.0.2
   238	  - tornado=6.4.1
   239	  - tqdm=4.66.5
   240	  - traitlets=5.14.3
   241	  - types-python-dateutil=2.9.0.20241003
   242	  - typing-extensions=4.12.2
   243	  - typing_extensions=4.12.2
   244	  - typing_utils=0.1.0
   245	  - tzdata=2024b
   246	  - ultranest=4.3.2
   247	  - uncertainties=3.2.2
   248	  - unicodedata2=15.1.0
   249	  - uri-template=1.3.0
   250	  - urllib3=2.2.3
   251	  - wcslib=7.12
   252	  - wcwidth=0.2.13
   253	  - webcolors=24.8.0
   254	  - webencodings=0.5.1
   255	  - websocket-client=1.8.0
   256	  - wheel=0.44.0
   257	  - widgetsnbextension=4.0.13
   258	  - xarray=2024.7.0
   259	  - xarray-einstats=0.7.0
   260	  - xerces-c=3.2.5
   261	  - xorg-libx11=1.8.13
   262	  - xorg-libxau=1.0.11
   263	  - xorg-libxdmcp=1.1.5
   264	  - xspec-modelsonly=6.30.1
   265	  - xz=5.2.6
   266	  - yaml=0.2.5
   267	  - zeromq=4.3.5
   268	  - zipp=3.20.2
   269	  - zlib=1.3.1
   270	  - zlib-ng=2.2.2
   271	  - zstandard=0.23.0
   272	  - zstd=1.5.6
   273	  - pip:
   274	      - afterglowpy==0.8.0
   275	      - bqplot==0.12.46
   276	      - gbm-drm-gen==1.2.2
   277	      - gbmgeometry==1.0.7
   278	      - grb-pipeline==0.1.0
   279	      - healpy==1.17.3
   280	      - ipydatawidgets==4.3.5
   281	      - ipython-genutils==0.2.0
   282	      - ipyvolume==0.6.3
   283	      - ipyvue==1.12.0
   284	      - ipyvuetify==1.11.3
   285	      - ipywebrtc==0.6.0
   286	      - jupyter==1.1.1
   287	      - jupyter-console==6.6.3
   288	      - jupyterthemes==0.20.0
   289	      - lesscpy==0.15.1
   290	      - libwwz==1.3.4
   291	      - linmix==0.1.0.dev1
   292	      - matplotlib==3.9.2
   293	      - mpmath==1.3.0
   294	      - ply==3.11
   295	      - pybaselines==1.2.1
   296	      - pycwt==0.4.0b0
   297	      - pypdf==6.7.4
   298	      - pythreejs==2.4.2
   299	      - responsum==1.0.2
   300	      - scikit-learn==1.6.1
   301	      - spherical-geometry==1.3.2
   302	      - sympy==1.14.0
   303	      - threadpoolctl==3.6.0
   304	      - threeml==2.5.0
   305	      - traittypes==0.2.3
   306	prefix: /Users/salim/anaconda3/envs/threeML

exec
/bin/zsh -lc "rg --files /Users/salim/Desktop/Projects | rg '("'^|/)localize_validated'"\\.py"'$|LAT_Localization_Systematics'"' | head -200" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/DRAFT_SLACK_REPLY.md
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/Assessment_ChatGPT_PublishabilityProblem_2026-05-24.pdf
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/VERIFIED_REFERENCES.md
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/DRAFT_AUDIT_2026-06-03.md
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior_reproc.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/summary_hybrid.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/summary_full.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/result_hybrid.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200219C/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB200803A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/result_hybrid.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB141028A/events.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/findsrc.txt
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/result_ourmethod.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/model.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/model_nogrb.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/model_base.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/model_fitted.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/tsmap.fits
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/validate_ourmethod/GRB150314A/events.fits

exec
/bin/zsh -lc "rg --files /Users/salim/Desktop/Projects/LAT_Localization_Systematics | rg '/localize_validated\\.py"'$'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py

exec
/bin/zsh -lc 'wc -l /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py && nl -ba /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     252 /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py
     1	"""Validated LTF-faithful localizer (our method) for the sigma_sys validation batch.
     2	
     3	Replicates Ajello+2019 (2FLGC) sec 3.2 step 1-3 and our GCN-validated GRB260226A
     4	notebook: build model {GRB + 4FGL-DR4 (frozen) + Galactic + isotropic diffuse with a
     5	gtburst Gaussian prior N(1.0,0.15) on the Galactic norm} -> UnbinnedAnalysis fit ->
     6	gttsmap finding map -> gtfindsrc (Minuit, ftol=1e-10, reopt). This is the gtfindsrc
     7	refinement the production stage2_localize.py (TS-argmax only) skips.
     8	
     9	Controlled comparison: reuses the production's SAME SOURCE-class data + window
    10	(gtmktime/ltcube/expmap from data/stage2_results/<burst>/), so the ONLY change vs the
    11	production reproc is the localization METHOD. IRF = P8R3_SOURCE_V3 (matches the reused
    12	SOURCE-class events). Each burst writes to its own dir.
    13	"""
    14	from __future__ import annotations
    15	import json, os, re, shutil, contextlib
    16	from pathlib import Path
    17	import numpy as np
    18	from astropy.io import fits
    19	from astropy.wcs import WCS
    20	from astropy.coordinates import SkyCoord
    21	import astropy.units as u
    22	import xml.etree.ElementTree as ET
    23	import gt_apps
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
   101	            root.remove(s); n += 1
   102	    if n == 0:
   103	        raise RuntimeError(f"strip_grb: {name} not found in {xml_in}")
   104	    tree.write(out_path); return out_path
   105	
   106	
   107	def run_gtdiffrsp(evfile, scfile, srcmdl):
   108	    a = gt_apps.GtApp("gtdiffrsp")
   109	    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
   110	    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF; a["evtype"] = 3; a["clobber"] = "yes"
   111	    with _quiet():
   112	        a.run()
   113	
   114	
   115	def fit_unbinned(evfile, scfile, ltcube, expmap, srcmdl, out_fitted, grb):
   116	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
   117	    obs = UnbinnedObs(str(evfile), str(scfile), expMap=str(expmap), expCube=str(ltcube), irfs=IRF)
   118	    like = UnbinnedAnalysis(obs, srcModel=str(srcmdl), optimizer="NewMinuit")
   119	    # gtburst Gaussian prior on the Galactic normalization (free-only guard)
   120	    gi = like.par_index("GalDiffuse", "Prefactor")
   121	    if like[gi].isFree():
   122	        like[gi].addGaussianPrior(1.0, 0.15)
   123	    with _quiet():
   124	        like.fit(covar=True, verbosity=0)
   125	    try:
   126	        retcode = int(like.optObject.getRetCode())
   127	    except Exception:
   128	        retcode = None
   129	    like.writeXml(str(out_fitted))
   130	    gp = like.model["GalDiffuse"].funcs["Spectrum"].getParam("Prefactor")
   131	    gv, (gmin, gmax) = float(gp.value()), gp.getBounds()
   132	    out = dict(ts=float(like.Ts(grb)), fitted_xml=str(out_fitted), retcode=retcode,
   133	               gal_norm=gv, gal_pegged=bool(abs(gv - gmin) < 1e-3 or abs(gv - gmax) < 1e-3))
   134	    try:
   135	        out["grb_index"] = abs(float(like.model[grb].funcs["Spectrum"].getParam("Index").value()))
   136	    except Exception:
   137	        out["grb_index"] = None
   138	    return out
   139	
   140	
   141	def run_gttsmap(evfile, scfile, ltcube, expmap, srcmdl, out, ra, dec, side=2.0, binsz=0.1):
   142	    n = int(np.ceil(side / binsz))
   143	    a = gt_apps.GtApp("gttsmap")
   144	    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
   145	    a["expmap"] = str(expmap); a["expcube"] = str(ltcube)
   146	    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF
   147	    a["statistic"] = "UNBINNED"; a["optimizer"] = "NEWMINUIT"; a["ftol"] = 1e-3
   148	    a["outfile"] = str(out); a["nxpix"] = n; a["nypix"] = n; a["binsz"] = binsz
   149	    a["coordsys"] = "CEL"; a["xref"] = ra; a["yref"] = dec; a["proj"] = "AIT"
   150	    a["cmap"] = str(expmap); a["bexpmap"] = str(expmap); a["chatter"] = 0; a["clobber"] = "yes"
   151	    with _quiet():
   152	        a.run()
   153	    with fits.open(out) as h:
   154	        ts = np.array(h[0].data, float); wcs = WCS(h[0].header)
   155	    j, i = np.unravel_index(np.nanargmax(ts), ts.shape)
   156	    rp, dp = [float(x) for x in wcs.all_pix2world(i, j, 0)]
   157	    return rp, dp, float(np.nanmax(ts))
   158	
   159	
   160	def run_gtfindsrc(evfile, scfile, ltcube, expmap, srcmdl, out_txt, ra, dec, grb):
   161	    a = gt_apps.GtApp("gtfindsrc")
   162	    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
   163	    a["expmap"] = str(expmap); a["expcube"] = str(ltcube)
   164	    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF; a["target"] = grb
   165	    a["ra"] = ra; a["dec"] = dec; a["coordsys"] = "CEL"
   166	    a["optimizer"] = "Minuit"; a["ftol"] = 1e-10; a["reopt"] = "yes"
   167	    a["atol"] = 1e-3; a["toltype"] = "ABS"; a["posacc"] = 1e-2
   168	    a["outfile"] = str(out_txt); a["chatter"] = 0; a["clobber"] = "yes"
   169	    with _quiet():
   170	        a.run()
   171	    txt = Path(out_txt).read_text()
   172	    m = re.search(r"final values:\s*([\d.eE+\-]+)\s+([\d.eE+\-]+)", txt)
   173	    rows = re.findall(r"^\s*[\d.eE+\-]+\s+[\d.eE+\-]+\s+[\d.eE+\-]+\s+([\d.eE+\-]+)\s*$", txt, re.M)
   174	    if m is None or not rows:
   175	        raise RuntimeError(f"gtfindsrc: no source found in {out_txt}")
   176	    return float(m.group(1)), float(m.group(2)), float(rows[-1])
   177	
   178	
   179	def findmap_r90(tsmap_path):
   180	    """Bounded finding-map estimate: argmax position + R_90 from the TS_max-4.61 contour."""
   181	    with fits.open(tsmap_path) as h:
   182	        ts = np.array(h[0].data, float); wcs = WCS(h[0].header)
   183	    j, i = np.unravel_index(np.nanargmax(ts), ts.shape)
   184	    bra, bdec = [float(x) for x in wcs.all_pix2world(i, j, 0)]
   185	    yy, xx = np.indices(ts.shape)
   186	    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
   187	    sep = SkyCoord(bra*u.deg, bdec*u.deg).separation(SkyCoord(ra_g*u.deg, dec_g*u.deg)).degree
   188	    tsmax = float(np.nanmax(ts))
   189	    mask = ts >= tsmax - 4.61
   190	    return bra, bdec, (float(np.nanmax(sep[mask])) if mask.any() else float("nan"))
   191	
   192	
   193	def localize(burst, seed_ra, seed_dec, xrt_ra, xrt_dec, ltf_r90, reuse_dir, work_dir,
   194	             tsmap_side=1.0, ts_threshold=25.0, runaway_deg=2.0, max_err90_deg=1.0):
   195	    """Hybrid LTF localizer on the reused SOURCE-class data.
   196	
   197	    gtfindsrc (precise) only when the source is detected (finding-map TS >= ts_threshold,
   198	    LTF's 5sigma); otherwise fall back to the bounded finding-map argmax + R_90 and FLAG.
   199	    Safety net: reject a gtfindsrc result that runs away (err90 > max_err90_deg or position
   200	    > runaway_deg from the LTF seed) -> fall back to bounded argmax. Returns a comparison dict.
   201	    """
   202	    reuse_dir, work_dir = Path(reuse_dir), Path(work_dir)
   203	    work_dir.mkdir(parents=True, exist_ok=True)
   204	    scfile = reuse_dir / "ft2.fits"; ltcube = reuse_dir / "ltcube.fits"; expmap = reuse_dir / "expmap.fits"
   205	    ev = work_dir / "events.fits"
   206	    shutil.copy(reuse_dir / "gtmktime.fits", ev)
   207	    seed = SkyCoord(seed_ra*u.deg, seed_dec*u.deg)
   208	
   209	    write_base_model(work_dir / "model_base.xml", burst, seed_ra, seed_dec, include_grb=True)
   210	    n4 = add_4fgl(work_dir / "model_base.xml", seed_ra, seed_dec, work_dir / "model.xml")
   211	    run_gtdiffrsp(ev, scfile, work_dir / "model.xml")
   212	    fit = fit_unbinned(ev, scfile, ltcube, expmap, work_dir / "model.xml",
   213	                       work_dir / "model_fitted.xml", burst)
   214	    strip_grb(fit["fitted_xml"], work_dir / "model_nogrb.xml", burst)
   215	    rp, dp, tsmax = run_gttsmap(ev, scfile, ltcube, expmap, work_dir / "model_nogrb.xml",
   216	                                work_dir / "tsmap.fits", seed_ra, seed_dec, side=tsmap_side)
   217	    bra, bdec, fm_r90 = findmap_r90(work_dir / "tsmap.fits")   # bounded fallback
   218	
   219	    flags = []
   220	    gf = None
   221	    if tsmax < ts_threshold:
   222	        ra, dec, err90, method = bra, bdec, fm_r90, "findmap_argmax"
   223	        flags.append(f"below_TS{int(ts_threshold)}")
   224	        if fit["ts"] < 4:
   225	            flags.append("undetected")
   226	    else:
   227	        gra, gdec, gerr68 = run_gtfindsrc(ev, scfile, ltcube, expmap, fit["fitted_xml"],
   228	                                          work_dir / "findsrc.txt", bra, bdec, burst)
   229	        gerr90 = gerr68 * 1.422
   230	        gmove = float(SkyCoord(gra*u.deg, gdec*u.deg).separation(seed).deg)
   231	        gf = dict(ra=gra, dec=gdec, err90=gerr90, move_from_seed_deg=gmove)
   232	        if gerr90 > max_err90_deg or gmove > runaway_deg:
   233	            ra, dec, err90, method = bra, bdec, fm_r90, "findmap_argmax"
   234	            flags.append("gtfindsrc_runaway_rejected")
   235	        else:
   236	            ra, dec, err90, method = gra, gdec, gerr90, "gtfindsrc"
   237	
   238	    ours = SkyCoord(ra*u.deg, dec*u.deg)
   239	    res = dict(
   240	        burst=burst, method=method, flags=flags, n_4fgl=n4,
   241	        n_events=int(fits.getval(str(ev), "NAXIS2", "EVENTS")),
   242	        our_ra=ra, our_dec=dec, our_err90_deg=err90,
   243	        TS_findmap=tsmax, ts_like=fit["ts"], grb_index=fit["grb_index"],
   244	        gal_norm=fit["gal_norm"], gal_pegged=fit["gal_pegged"], fit_retcode=fit["retcode"],
   245	        findmap_argmax=dict(ra=bra, dec=bdec, r90_deg=fm_r90), gtfindsrc=gf,
   246	        seed_ra=seed_ra, seed_dec=seed_dec, ltf_r90_deg=ltf_r90, xrt_ra=xrt_ra, xrt_dec=xrt_dec,
   247	        d_our_xrt_arcmin=float(ours.separation(SkyCoord(xrt_ra*u.deg, xrt_dec*u.deg)).arcmin),
   248	        d_our_ltf_arcmin=float(ours.separation(seed).arcmin),
   249	        d_ltf_xrt_arcmin=float(seed.separation(SkyCoord(xrt_ra*u.deg, xrt_dec*u.deg)).arcmin),
   250	    )
   251	    (work_dir / "result_ourmethod.json").write_text(json.dumps(res, indent=2))
   252	    return res

exec
/bin/zsh -lc 'nl -ba AUDIT_PROTOCOL.md && for f in audits/M0_design/run5/codex_findings.md audits/M0_design/run6/codex_findings.md audits/M0_design/run7/codex_findings.md audits/M0_design/run8/codex_findings.md; do echo "FILE $f"; sed -n '"'1,220p' \""'$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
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
FILE audits/M0_design/run5/codex_findings.md
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019f7112-8a22-77a1-a5bf-98089f78d6e7
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 5. Bundle: audits/M0_design/run5/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v5), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run4/codex_findings.md.
TASK: judge whether run-4's single blocking item (N11 residue: logical-job stability across T_exp revisions, fingerprint completeness incl. seed/event state, INCOMPLETE at ingest level, attempt-FAILED vs revision-EXHAUSTED) is now RESOLVED in substance, whether F15/N7 and N12 are closed, and whether v5 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=6faea46b74f91c0514681b924c5acd06118384fd278296d9376602bbb0547d54
codex
I’ll independently trace the run-4 blocker into the run-5 design, separately check F15/N7 and N12, and scan v5 for any new M1a/M1b-corrupting defect. I’ll also verify the supplied manifest hash and bundle consistency before applying the SPEC design-stage standard.
exec
/bin/zsh -lc "pwd && rg --files -g 'PROJECT_BRIEF.md' -g 'AUDIT_PROTOCOL.md' -g 'audits/M0_design/run*/codex_findings.md' -g 'audits/M0_design/run5/**'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
AUDIT_PROTOCOL.md
PROJECT_BRIEF.md
audits/M0_design/run1/codex_findings.md
audits/M0_design/run3/codex_findings.md
audits/M0_design/run4/codex_findings.md
audits/M0_design/run5/audit_prompt.txt
audits/M0_design/run5/SPEC.md
audits/M0_design/run5/codex_findings.md
audits/M0_design/run5/MANIFEST.md
audits/M0_design/run5/KNOWN_LIMITS.md
audits/M0_design/run5/RERUN.sh
audits/M0_design/run2/codex_findings.md

exec
/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4}/codex_findings.md audits/M0_design/run5/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh,codex_findings.md,audit_prompt.txt}' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     271 PROJECT_BRIEF.md
      54 AUDIT_PROTOCOL.md
    1064 audits/M0_design/run1/codex_findings.md
     956 audits/M0_design/run2/codex_findings.md
    1296 audits/M0_design/run3/codex_findings.md
    2620 audits/M0_design/run4/codex_findings.md
      13 audits/M0_design/run5/SPEC.md
      12 audits/M0_design/run5/KNOWN_LIMITS.md
      16 audits/M0_design/run5/MANIFEST.md
       8 audits/M0_design/run5/RERUN.sh
      37 audits/M0_design/run5/codex_findings.md
       3 audits/M0_design/run5/audit_prompt.txt
    6350 total

exec
/bin/zsh -lc 'nl -ba AUDIT_PROTOCOL.md && nl -ba PROJECT_BRIEF.md && nl -ba audits/M0_design/run5/SPEC.md && nl -ba audits/M0_design/run5/KNOWN_LIMITS.md && nl -ba audits/M0_design/run5/MANIFEST.md && nl -ba audits/M0_design/run5/RERUN.sh && nl -ba audits/M0_design/run5/audit_prompt.txt && nl -ba audits/M0_design/run5/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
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
    27	Concrete background invocation (runs exceed 10 min; never use a foreground timeout):
    28	
    29	```bash
    30	cd ~/Desktop/Projects/RubinLAT
    31	RUN=audits/M<N>_<slug>/run<K>
    32	nohup codex exec --skip-git-repo-check --sandbox read-only \
    33	  "$(cat $RUN/audit_prompt.txt)" < /dev/null > $RUN/codex_findings.md 2>&1 &
    34	echo $! > $RUN/codex.pid        # PID captured for targeted monitoring only
    35	```
    36	(When driven from a Claude session, the harness's background-task mechanism replaces
    37	`nohup`/PID capture but must preserve the same redirection into the run directory.)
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
     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
     2	
     3	**v5 — 2026-07-17.** Audit trail: run 1 FAIL/15 blocking → v2; run 2 FAIL/11 → v3;
     4	run 3 FAIL/1 → v4; run 4 (`audits/M0_design/run4/codex_findings.md`) FAIL/1
     5	(N11 residue: job/revision boundary, fingerprint completeness, INCOMPLETE level) → v5.
     6	Finding→section map in §10. v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`;
     7	later versions recoverable from the audit-run logs.
     8	
     9	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
    10	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
    11	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
    12	produce versioned, reproducible per-alert reports.
    13	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
    14	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v3) before it counts.
    15	
    16	---
    17	
    18	## 1. Verified operational constraints (researched 2026-07-17; sources inline)
    19	
    20	- Rubin alert stream live 2026-02-24; LSST began 2026-06-30; up to ~7M alerts/night,
    21	  emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io).
    22	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
    23	  diaSource/forced-photometry history and cutouts are *nullable and schema-evolving*
    24	  (prompt-products.lsst.io; lsst/alert_packet schema v11.x). Every packet field we use
    25	  is optional in our schema, with broker-REST enrichment as fallback and a persistent
    26	  local object state as the source of truth.
    27	- **LAT data latency:** in practice ~8–12 h (Cicerone/Operations; 2FLGC arXiv:1906.11403)
    28	  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
    29	  *measured data horizons*, never on wall-clock alone (§4 scheduler).
    30	- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
    31	  i.e. **mutable** [F11]; fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
    32	  We maintain a local, atomically-synced, checksummed mirror; every analysis records the
    33	  data-horizon timestamp + input SHA256s it used.
    34	- Brokers: Lasair (SQL filters, Sherlock context incl. `ORPHAN` = *no catalog match only*
    35	  [F8] — necessary, not sufficient; must be combined with rise-rate/real-bogus/|b| cuts),
    36	  Fink (topic-per-filter Kafka; **fast-transient topic availability to be confirmed at
    37	  registration** [F8]), ALeRCE (REST classifier probabilities). **All endpoints, hostnames,
    38	  and topic formulas are configuration discovered at authenticated registration time and
    39	  validated with live canaries — never hard-coded from docs** [F8]. Broker replay queues
    40	  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
    41	  offsets are persisted locally with gap monitoring [F8].
    42	
    43	## 2. Prior art (adapt, don't invent)
    44	
    45	Seeded fixed-position TS/UL: LAT GW pipeline (arXiv:1606.04901), IceCube realtime
    46	follow-up (arXiv:2401.06666). Excess monitoring: FAVA. Multiplets: gamma_transients
    47	(Galaxies 11, 88), Akerlof matched filters (arXiv:1010.1436/1010.1588), DBSCAN
    48	(A&A 549, A138); Xing et al. FRB 20240114A quadruplet (arXiv:2411.06996 — **arXiv v1,
    49	unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
    50	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
    51	regression spec in `notes/sn2017egm_regression_target.md`.
    52	No published automated optical-survey→LAT seeded pipeline found (niche open).
    53	
    54	## 3. Science channels — reference epochs differ [F2]
    55	
    56	| | Channel A: SN-like | Channel B: GRB-like / orphan |
    57	|---|---|---|
    58	| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
    59	| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
    60	| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
    61	| Multiplet search | optional, long windows | core deliverable, short windows |
    62	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
    63	
    64	## 4. Architecture
    65	
    66	```
    67	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
    68	scheduler/  AlertEvent → per-window LATJobs.
    69	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
    70	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
    71	              W > 0 (else reportable state NO_EXPOSURE).
    72	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
    73	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
    74	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
    75	              spec). Runs before that are PROVISIONAL.
    76	            IDENTITY MODEL [N2,N11] — four identities, never conflated:
    77	              1. EVENT = (diaObjectId, episodeId), with an event-level ingest
    78	                 state: ELIGIBLE | INCOMPLETE (quarantined, §5).  Only ELIGIBLE
    79	                 events produce jobs — INCOMPLETE is not an attempt outcome.
    80	              2. LOGICAL JOB = (event, channel, profile release, WINDOW SLOT):
    81	                 the slot is a named ordinal (GRB_W1..W4; SN_W1..W4, SN_FULL),
    82	                 **stable across T_exp revisions** — re-estimated epochs change a
    83	                 slot's resolved boundaries, they never spawn a new job.
    84	              3. INPUT REVISION: fingerprint = SHA256 of the canonical complete
    85	                 execution-input record {seed RA/Dec, reference-epoch value used
    86	                 (T_alert or current T_exp), resolved window boundaries,
    87	                 data-snapshot hash, analysis-manifest version,
    88	                 catalog/calibration versions}.  ANY change to that record ⇒ a
    89	                 new revision of the same logical job; later revisions supersede
    90	                 earlier ones (supersession recorded, all revisions kept).
    91	              4. ATTEMPT: unique execution id (UUID).  Retries of the same
    92	                 revision are new attempts — they cannot collide.
    93	            ORTHOGONAL FIELDS [N8,N11]:
    94	              lifecycle (per attempt): QUEUED → RUNNING → DONE
    95	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | FAILED
    96	              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
    97	                attempts — exhaustion lives at the revision level, distinct from
    98	                any single attempt's FAILED outcome) | SUPERSEDED
    99	              finality (per revision): PROVISIONAL | FINAL (watermark above)
   100	              A report presents the newest unsuperseded revision's (finality,
   101	              latest-attempt outcome, status), with a superseded-revision
   102	              pointer; INCOMPLETE events get an ingest-level notice instead.
   103	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
   104	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
   105	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
   106	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
   107	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   108	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
   109	                (finding map → gtfindsrc behind the stability gate)
FILE audits/M0_design/run6/codex_findings.md
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019f711e-68b6-7151-891b-1ae5ff7e484e
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 6. Bundle: audits/M0_design/run6/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v6), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run5/codex_findings.md.
TASK: judge whether run-5's single blocking item (INCOMPLETE attached to an EVENT identity whose fields are missing) is RESOLVED by the v6 RAW-MESSAGE identity level with promotion-to-EVENT, whether the run-5 nonblocking partials (protocol canonical command; KNOWN_LIMITS labels) are closed, and whether v6 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=6d5a029e91ca2218533901c057fe04224fda3c51711b77d6f8f14ee8d51c0498
codex
I’ll audit the v6 bundle against the design-stage standard, independently verify the supplied manifest hash, trace every prior blocking/nonblocking item, and look specifically for M1a/M1b-corrupting regressions. I’m splitting the evidence review so the cross-checks are independent.
exec
/bin/zsh -lc "pwd && rg --files -g 'PROJECT_BRIEF.md' -g 'AUDIT_PROTOCOL.md' -g 'audits/M0_design/run*/codex_findings.md' -g 'audits/M0_design/run6/**'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
AUDIT_PROTOCOL.md
audits/M0_design/run1/codex_findings.md
audits/M0_design/run6/audit_prompt.txt
audits/M0_design/run6/SPEC.md
audits/M0_design/run6/codex_findings.md
audits/M0_design/run6/MANIFEST.md
audits/M0_design/run6/KNOWN_LIMITS.md
audits/M0_design/run6/RERUN.sh
audits/M0_design/run3/codex_findings.md
audits/M0_design/run4/codex_findings.md
audits/M0_design/run5/codex_findings.md
audits/M0_design/run2/codex_findings.md
PROJECT_BRIEF.md

exec
/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4,5}/codex_findings.md audits/M0_design/run6/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh,codex_findings.md,audit_prompt.txt} && shasum -a 256 audits/M0_design/run6/MANIFEST.md && shasum -a 256 PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run6/{SPEC.md,KNOWN_LIMITS.md,RERUN.sh}' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     283 PROJECT_BRIEF.md
      54 AUDIT_PROTOCOL.md
    1064 audits/M0_design/run1/codex_findings.md
     956 audits/M0_design/run2/codex_findings.md
    1296 audits/M0_design/run3/codex_findings.md
    2620 audits/M0_design/run4/codex_findings.md
    4758 audits/M0_design/run5/codex_findings.md
      14 audits/M0_design/run6/SPEC.md
      12 audits/M0_design/run6/KNOWN_LIMITS.md
      17 audits/M0_design/run6/MANIFEST.md
       8 audits/M0_design/run6/RERUN.sh
      38 audits/M0_design/run6/codex_findings.md
       3 audits/M0_design/run6/audit_prompt.txt
   11123 total
6d5a029e91ca2218533901c057fe04224fda3c51711b77d6f8f14ee8d51c0498  audits/M0_design/run6/MANIFEST.md
cf799556f685909c25f4212635a87f79881d84088025f4d7645354fbb684b51f  PROJECT_BRIEF.md
6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
3fc76fba75c56bfadd4c0258d170ba18e2a833bb0810fe788e88c74c472c9d8e  audits/M0_design/run6/SPEC.md
6dca16f2220a7777701b5efc0f5b49e1080aecab2b18bd6f3b6d54370401f4d1  audits/M0_design/run6/KNOWN_LIMITS.md
57b36e67e501055436896821754b79d5ad6c6916cbaecf26ec5e0871f06eafda  audits/M0_design/run6/RERUN.sh

exec
/bin/zsh -lc 'nl -ba PROJECT_BRIEF.md && nl -ba AUDIT_PROTOCOL.md && nl -ba audits/M0_design/run6/SPEC.md && nl -ba audits/M0_design/run6/KNOWN_LIMITS.md && nl -ba audits/M0_design/run6/MANIFEST.md && nl -ba audits/M0_design/run6/RERUN.sh' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
     2	
     3	**v6 — 2026-07-17.** Audit trail: run 1 FAIL/15 blocking → v2; run 2 FAIL/11 → v3;
     4	run 3 FAIL/1 → v4; run 4 FAIL/1 → v5; run 5
     5	(`audits/M0_design/run5/codex_findings.md`) FAIL/1 (last N11 residue: INCOMPLETE
     6	cannot be a state of an EVENT whose identity fields are the ones missing) → v6.
     7	Finding→section map in §10. v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`;
     8	later versions recoverable from the audit-run logs.
     9	
    10	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
    11	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
    12	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
    13	produce versioned, reproducible per-alert reports.
    14	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
    15	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v3) before it counts.
    16	
    17	---
    18	
    19	## 1. Verified operational constraints (researched 2026-07-17; sources inline)
    20	
    21	- Rubin alert stream live 2026-02-24; LSST began 2026-06-30; up to ~7M alerts/night,
    22	  emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io).
    23	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
    24	  diaSource/forced-photometry history and cutouts are *nullable and schema-evolving*
    25	  (prompt-products.lsst.io; lsst/alert_packet schema v11.x). Every packet field we use
    26	  is optional in our schema, with broker-REST enrichment as fallback and a persistent
    27	  local object state as the source of truth.
    28	- **LAT data latency:** in practice ~8–12 h (Cicerone/Operations; 2FLGC arXiv:1906.11403)
    29	  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
    30	  *measured data horizons*, never on wall-clock alone (§4 scheduler).
    31	- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
    32	  i.e. **mutable** [F11]; fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
    33	  We maintain a local, atomically-synced, checksummed mirror; every analysis records the
    34	  data-horizon timestamp + input SHA256s it used.
    35	- Brokers: Lasair (SQL filters, Sherlock context incl. `ORPHAN` = *no catalog match only*
    36	  [F8] — necessary, not sufficient; must be combined with rise-rate/real-bogus/|b| cuts),
    37	  Fink (topic-per-filter Kafka; **fast-transient topic availability to be confirmed at
    38	  registration** [F8]), ALeRCE (REST classifier probabilities). **All endpoints, hostnames,
    39	  and topic formulas are configuration discovered at authenticated registration time and
    40	  validated with live canaries — never hard-coded from docs** [F8]. Broker replay queues
    41	  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
    42	  offsets are persisted locally with gap monitoring [F8].
    43	
    44	## 2. Prior art (adapt, don't invent)
    45	
    46	Seeded fixed-position TS/UL: LAT GW pipeline (arXiv:1606.04901), IceCube realtime
    47	follow-up (arXiv:2401.06666). Excess monitoring: FAVA. Multiplets: gamma_transients
    48	(Galaxies 11, 88), Akerlof matched filters (arXiv:1010.1436/1010.1588), DBSCAN
    49	(A&A 549, A138); Xing et al. FRB 20240114A quadruplet (arXiv:2411.06996 — **arXiv v1,
    50	unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
    51	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
    52	regression spec in `notes/sn2017egm_regression_target.md`.
    53	No published automated optical-survey→LAT seeded pipeline found (niche open).
    54	
    55	## 3. Science channels — reference epochs differ [F2]
    56	
    57	| | Channel A: SN-like | Channel B: GRB-like / orphan |
    58	|---|---|---|
    59	| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
    60	| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
    61	| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
    62	| Multiplet search | optional, long windows | core deliverable, short windows |
    63	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
    64	
    65	## 4. Architecture
    66	
    67	```
    68	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
    69	scheduler/  AlertEvent → per-window LATJobs.
    70	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
    71	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
    72	              W > 0 (else reportable state NO_EXPOSURE).
    73	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
    74	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
    75	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
    76	              spec). Runs before that are PROVISIONAL.
    77	            IDENTITY MODEL [N2,N11] — five identities, never conflated:
    78	              0. RAW MESSAGE = (broker, topic, offset/messageId): the ingest
    79	                 unit, always identifiable even when the payload is deficient.
    80	                 Message state: PROMOTED | INCOMPLETE (quarantined, §5) |
    81	                 DEAD_LETTERED.  INCOMPLETE lives HERE — a message missing
    82	                 eligibility fields has no event identity to carry a state.
    83	              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
    84	                 a raw message that carries all eligibility fields (§5).  Only
    85	                 events produce jobs.
    86	              2. LOGICAL JOB = (event, channel, profile release, WINDOW SLOT):
    87	                 the slot is a named ordinal (GRB_W1..W4; SN_W1..W4, SN_FULL),
    88	                 **stable across T_exp revisions** — re-estimated epochs change a
    89	                 slot's resolved boundaries, they never spawn a new job.
    90	              3. INPUT REVISION: fingerprint = SHA256 of the canonical complete
    91	                 execution-input record {seed RA/Dec, reference-epoch value used
    92	                 (T_alert or current T_exp), resolved window boundaries,
    93	                 data-snapshot hash, analysis-manifest version,
    94	                 catalog/calibration versions}.  ANY change to that record ⇒ a
    95	                 new revision of the same logical job; later revisions supersede
    96	                 earlier ones (supersession recorded, all revisions kept).
    97	              4. ATTEMPT: unique execution id (UUID).  Retries of the same
    98	                 revision are new attempts — they cannot collide.
    99	            ORTHOGONAL FIELDS [N8,N11]:
   100	              lifecycle (per attempt): QUEUED → RUNNING → DONE
   101	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | FAILED
   102	              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
   103	                attempts — exhaustion lives at the revision level, distinct from
   104	                any single attempt's FAILED outcome) | SUPERSEDED
   105	              finality (per revision): PROVISIONAL | FINAL (watermark above)
   106	              A report presents the newest unsuperseded revision's (finality,
   107	              latest-attempt outcome, status), with a superseded-revision
   108	              pointer; INCOMPLETE events get an ingest-level notice instead.
   109	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
   110	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
   111	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
   112	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
   113	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   114	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
   115	                (finding map → gtfindsrc behind the stability gate)
   116	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   117	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   118	                later release — r1's simplification is why the M1b TS gate is
   119	                widened  [N10]
   120	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   121	            "detection" must beat the known-source hypothesis  [F3]
   122	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   123	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   124	            normalization resting at its non-negative lower boundary is the EXPECTED
   125	            null outcome and routes to the UL path, not FAILED.
   126	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   127	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   128	            carries: data horizon, input checksums, manifest version, the revision's
   129	            (finality, latest-attempt outcome, status) per §4 [N8,N11],
   130	            supersession pointer, trials context; INCOMPLETE raw messages render
   131	            as message-level ingest notices  [F11,F12]
   132	audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
   133	            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
   134	```
   135	
   136	## 5. Identity, time, and schemas [F9]
   137	
   138	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   139	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   140	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
   141	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
   142	  and the filter/policy version that admitted it [F9].
   143	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
   144	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
   145	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
   146	  M1a schema doc), or (b) the admitting classification changes category with
   147	  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
   148	  Episode decisions use a single ordering authority: the locally persisted,
   149	  receipt-ordered event log per object (cross-broker ties broken by receipt order;
   150	  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
   151	  per §4 [N2,N11].
   152	- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
   153	  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
   154	  ra/dec, and an observation epoch.  Missing any → message-level state
   155	  INCOMPLETE: quarantined under its (broker, topic, offset) identity, enrichment
FILE audits/M0_design/run7/codex_findings.md
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019f7129-a718-7e13-a123-993e58586dd2
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 7. Bundle: audits/M0_design/run7/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v7), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run6/codex_findings.md.
TASK: judge whether run-6's single blocking finding (Kafka partition in the message key; RawMessage schema + promotion link; five-identity freeze; vertical slice through promotion) is RESOLVED by v7, and whether v7 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=6658e8f43fe089c12ea3d631823a5ff9254b057721b1f73ac2e487471fdc964c
codex
I’ll audit the v7 bundle against the stated design-stage PASS standard, trace run 6’s blocker item-by-item, and independently check for newly introduced M1a/M1b-corrupting defects. I’ll also verify the supplied manifest hash before issuing the verdict.
exec
/bin/zsh -lc "pwd && rg --files -g 'PROJECT_BRIEF.md' -g 'AUDIT_PROTOCOL.md' -g 'audits/M0_design/run*/codex_findings.md' -g 'audits/M0_design/run7/**' | sort && shasum -a 256 audits/M0_design/run7/MANIFEST.md && wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4,5,6}/codex_findings.md audits/M0_design/run7/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh}" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
AUDIT_PROTOCOL.md
PROJECT_BRIEF.md
audits/M0_design/run1/codex_findings.md
audits/M0_design/run2/codex_findings.md
audits/M0_design/run3/codex_findings.md
audits/M0_design/run4/codex_findings.md
audits/M0_design/run5/codex_findings.md
audits/M0_design/run6/codex_findings.md
audits/M0_design/run7/KNOWN_LIMITS.md
audits/M0_design/run7/MANIFEST.md
audits/M0_design/run7/RERUN.sh
audits/M0_design/run7/SPEC.md
audits/M0_design/run7/audit_prompt.txt
audits/M0_design/run7/codex_findings.md
6658e8f43fe089c12ea3d631823a5ff9254b057721b1f73ac2e487471fdc964c  audits/M0_design/run7/MANIFEST.md
     295 PROJECT_BRIEF.md
      54 AUDIT_PROTOCOL.md
    1064 audits/M0_design/run1/codex_findings.md
     956 audits/M0_design/run2/codex_findings.md
    1296 audits/M0_design/run3/codex_findings.md
    2620 audits/M0_design/run4/codex_findings.md
    4758 audits/M0_design/run5/codex_findings.md
    1542 audits/M0_design/run6/codex_findings.md
      13 audits/M0_design/run7/SPEC.md
      12 audits/M0_design/run7/KNOWN_LIMITS.md
      18 audits/M0_design/run7/MANIFEST.md
       8 audits/M0_design/run7/RERUN.sh
   12636 total

exec
/bin/zsh -lc 'nl -ba PROJECT_BRIEF.md && nl -ba AUDIT_PROTOCOL.md && for f in audits/M0_design/run7/SPEC.md audits/M0_design/run7/KNOWN_LIMITS.md audits/M0_design/run7/MANIFEST.md audits/M0_design/run7/RERUN.sh; do nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
     2	
     3	**v7 — 2026-07-17.** Audit trail: run 1 FAIL/15 → v2; run 2 FAIL/11 → v3; run 3
     4	FAIL/1 → v4; run 4 FAIL/1 → v5; run 5 FAIL/1 → v6 (N11 fully resolved); run 6
     5	(`audits/M0_design/run6/codex_findings.md`) FAIL/1 (new: Kafka message key must
     6	include partition; RawMessage missing from schema inventory) → v7.
     7	Finding→section map in §10. v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`;
     8	later versions recoverable from the audit-run logs.
     9	
    10	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
    11	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
    12	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
    13	produce versioned, reproducible per-alert reports.
    14	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
    15	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v3) before it counts.
    16	
    17	---
    18	
    19	## 1. Verified operational constraints (researched 2026-07-17; sources inline)
    20	
    21	- Rubin alert stream live 2026-02-24; LSST began 2026-06-30; up to ~7M alerts/night,
    22	  emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io).
    23	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
    24	  diaSource/forced-photometry history and cutouts are *nullable and schema-evolving*
    25	  (prompt-products.lsst.io; lsst/alert_packet schema v11.x). Every packet field we use
    26	  is optional in our schema, with broker-REST enrichment as fallback and a persistent
    27	  local object state as the source of truth.
    28	- **LAT data latency:** in practice ~8–12 h (Cicerone/Operations; 2FLGC arXiv:1906.11403)
    29	  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
    30	  *measured data horizons*, never on wall-clock alone (§4 scheduler).
    31	- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
    32	  i.e. **mutable** [F11]; fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
    33	  We maintain a local, atomically-synced, checksummed mirror; every analysis records the
    34	  data-horizon timestamp + input SHA256s it used.
    35	- Brokers: Lasair (SQL filters, Sherlock context incl. `ORPHAN` = *no catalog match only*
    36	  [F8] — necessary, not sufficient; must be combined with rise-rate/real-bogus/|b| cuts),
    37	  Fink (topic-per-filter Kafka; **fast-transient topic availability to be confirmed at
    38	  registration** [F8]), ALeRCE (REST classifier probabilities). **All endpoints, hostnames,
    39	  and topic formulas are configuration discovered at authenticated registration time and
    40	  validated with live canaries — never hard-coded from docs** [F8]. Broker replay queues
    41	  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
    42	  offsets are persisted locally with gap monitoring [F8].
    43	
    44	## 2. Prior art (adapt, don't invent)
    45	
    46	Seeded fixed-position TS/UL: LAT GW pipeline (arXiv:1606.04901), IceCube realtime
    47	follow-up (arXiv:2401.06666). Excess monitoring: FAVA. Multiplets: gamma_transients
    48	(Galaxies 11, 88), Akerlof matched filters (arXiv:1010.1436/1010.1588), DBSCAN
    49	(A&A 549, A138); Xing et al. FRB 20240114A quadruplet (arXiv:2411.06996 — **arXiv v1,
    50	unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
    51	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
    52	regression spec in `notes/sn2017egm_regression_target.md`.
    53	No published automated optical-survey→LAT seeded pipeline found (niche open).
    54	
    55	## 3. Science channels — reference epochs differ [F2]
    56	
    57	| | Channel A: SN-like | Channel B: GRB-like / orphan |
    58	|---|---|---|
    59	| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
    60	| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
    61	| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
    62	| Multiplet search | optional, long windows | core deliverable, short windows |
    63	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
    64	
    65	## 4. Architecture
    66	
    67	```
    68	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
    69	scheduler/  AlertEvent → per-window LATJobs.
    70	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
    71	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
    72	              W > 0 (else reportable state NO_EXPOSURE).
    73	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
    74	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
    75	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
    76	              spec). Runs before that are PROVISIONAL.
    77	            IDENTITY MODEL [N2,N11] — five identities, never conflated:
    78	              0. RAW MESSAGE — tagged key by transport: Kafka = (source, topic,
    79	                 PARTITION, offset) — offsets are unique only within a
    80	                 partition; non-Kafka (REST poll, manual submission) =
    81	                 (source, provider messageId, else payload content hash).
    82	                 The ingest unit, always identifiable even when the payload is
    83	                 deficient.  Message state: PROMOTED | INCOMPLETE (quarantined,
    84	                 §5) | DEAD_LETTERED.  INCOMPLETE lives HERE — a message
    85	                 missing eligibility fields has no event identity to carry a
    86	                 state.  Promotion is recorded as an explicit RawMessage→Event
    87	                 link.
    88	              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
    89	                 a raw message that carries all eligibility fields (§5).  Only
    90	                 events produce jobs.
    91	              2. LOGICAL JOB = (event, channel, profile release, WINDOW SLOT):
    92	                 the slot is a named ordinal (GRB_W1..W4; SN_W1..W4, SN_FULL),
    93	                 **stable across T_exp revisions** — re-estimated epochs change a
    94	                 slot's resolved boundaries, they never spawn a new job.
    95	              3. INPUT REVISION: fingerprint = SHA256 of the canonical complete
    96	                 execution-input record {seed RA/Dec, reference-epoch value used
    97	                 (T_alert or current T_exp), resolved window boundaries,
    98	                 data-snapshot hash, analysis-manifest version,
    99	                 catalog/calibration versions}.  ANY change to that record ⇒ a
   100	                 new revision of the same logical job; later revisions supersede
   101	                 earlier ones (supersession recorded, all revisions kept).
   102	              4. ATTEMPT: unique execution id (UUID).  Retries of the same
   103	                 revision are new attempts — they cannot collide.
   104	            ORTHOGONAL FIELDS [N8,N11]:
   105	              lifecycle (per attempt): QUEUED → RUNNING → DONE
   106	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | FAILED
   107	              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
   108	                attempts — exhaustion lives at the revision level, distinct from
   109	                any single attempt's FAILED outcome) | SUPERSEDED
   110	              finality (per revision): PROVISIONAL | FINAL (watermark above)
   111	              A report presents the newest unsuperseded revision's (finality,
   112	              latest-attempt outcome, status), with a superseded-revision
   113	              pointer; INCOMPLETE events get an ingest-level notice instead.
   114	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
   115	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
   116	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
   117	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
   118	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   119	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
   120	                (finding map → gtfindsrc behind the stability gate)
   121	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   122	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   123	                later release — r1's simplification is why the M1b TS gate is
   124	                widened  [N10]
   125	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   126	            "detection" must beat the known-source hypothesis  [F3]
   127	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   128	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   129	            normalization resting at its non-negative lower boundary is the EXPECTED
   130	            null outcome and routes to the UL path, not FAILED.
   131	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   132	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   133	            carries: data horizon, input checksums, manifest version, the revision's
   134	            (finality, latest-attempt outcome, status) per §4 [N8,N11],
   135	            supersession pointer, trials context; INCOMPLETE raw messages render
   136	            as message-level ingest notices  [F11,F12]
   137	audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
   138	            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
   139	```
   140	
   141	## 5. Identity, time, and schemas [F9]
   142	
   143	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   144	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   145	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
   146	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
   147	  and the filter/policy version that admitted it [F9].
   148	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
   149	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
   150	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
   151	  M1a schema doc), or (b) the admitting classification changes category with
   152	  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
   153	  Episode decisions use a single ordering authority: the locally persisted,
   154	  receipt-ordered event log per object (cross-broker ties broken by receipt order;
   155	  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
   156	  per §4 [N2,N11].
   157	- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
   158	  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
   159	  ra/dec, and an observation epoch.  Missing any → message-level state
   160	  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
   161	  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
   162	  silently dropped, never promoted, never scheduled, never a job attempt.
   163	- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
   164	  are versioned JSON-schema files in `code/schemas/`, frozen per release; all
FILE audits/M0_design/run8/codex_findings.md
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019f7130-8fd2-72b1-8fbc-d368354e6f3f
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 8. Bundle: audits/M0_design/run8/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v8), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run7/codex_findings.md.
TASK: judge whether run-7's single blocking finding (partition-less source-message identity in the section-5 provenance sentence) is RESOLVED by v8, and whether v8 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=8446cbb83037e10879aeb96736ad5dcd7f8e873c842c373d7126f688dc5f4e8c
codex
I’ll verify the bundle hash and trace the exact run-7 blocker into v8, then do a focused regression audit against the M1a/M1b design-stage PASS standard. I’ll also run an independent cross-check in parallel.
exec
/bin/zsh -lc "pwd && rg --files -g 'PROJECT_BRIEF.md' -g 'AUDIT_PROTOCOL.md' -g 'audits/M0_design/run*/codex_findings.md' -g 'audits/M0_design/run8/**' | sort && shasum -a 256 audits/M0_design/run8/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
AUDIT_PROTOCOL.md
PROJECT_BRIEF.md
audits/M0_design/run1/codex_findings.md
audits/M0_design/run2/codex_findings.md
audits/M0_design/run3/codex_findings.md
audits/M0_design/run4/codex_findings.md
audits/M0_design/run5/codex_findings.md
audits/M0_design/run6/codex_findings.md
audits/M0_design/run7/codex_findings.md
audits/M0_design/run8/KNOWN_LIMITS.md
audits/M0_design/run8/MANIFEST.md
audits/M0_design/run8/RERUN.sh
audits/M0_design/run8/SPEC.md
audits/M0_design/run8/audit_prompt.txt
audits/M0_design/run8/codex_findings.md
8446cbb83037e10879aeb96736ad5dcd7f8e873c842c373d7126f688dc5f4e8c  audits/M0_design/run8/MANIFEST.md

exec
/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run8/SPEC.md audits/M0_design/run8/KNOWN_LIMITS.md audits/M0_design/run8/MANIFEST.md audits/M0_design/run8/RERUN.sh audits/M0_design/run{1,2,3,4,5,6,7}/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     299 PROJECT_BRIEF.md
      54 AUDIT_PROTOCOL.md
      12 audits/M0_design/run8/SPEC.md
      12 audits/M0_design/run8/KNOWN_LIMITS.md
      19 audits/M0_design/run8/MANIFEST.md
       8 audits/M0_design/run8/RERUN.sh
    1064 audits/M0_design/run1/codex_findings.md
     956 audits/M0_design/run2/codex_findings.md
    1296 audits/M0_design/run3/codex_findings.md
    2620 audits/M0_design/run4/codex_findings.md
    4758 audits/M0_design/run5/codex_findings.md
    1542 audits/M0_design/run6/codex_findings.md
    1799 audits/M0_design/run7/codex_findings.md
   14439 total

exec
/bin/zsh -lc "sed -n '1,360p' PROJECT_BRIEF.md && sed -n '1,120p' AUDIT_PROTOCOL.md && sed -n '1,120p' audits/M0_design/run8/SPEC.md && sed -n '1,120p' audits/M0_design/run8/KNOWN_LIMITS.md && sed -n '1,160p' audits/M0_design/run8/MANIFEST.md && sed -n '1,120p' audits/M0_design/run8/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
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
              pointer; INCOMPLETE events get an ingest-level notice instead.
            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
                (finding map → gtfindsrc behind the stability gate)
              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
                later release — r1's simplification is why the M1b TS gate is
                widened  [N10]
            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
            "detection" must beat the known-source hypothesis  [F3]
            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
            normalization resting at its non-negative lower boundary is the EXPECTED
            null outcome and routes to the UL path, not FAILED.
            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
            carries: data horizon, input checksums, manifest version, the revision's
            (finality, latest-attempt outcome, status) per §4 [N8,N11],
            supersession pointer, trials context; INCOMPLETE raw messages render
            as message-level ingest notices  [F11,F12]
audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
```

## 5. Identity, time, and schemas [F9]

- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
  every derived time names its scale.  `AlertEvent` also records the RECEIPT
  timestamp, the FULL tagged RawMessage identity of §4 level 0 (for Kafka:
  source, topic, partition, offset) as its promotion provenance,
  and the filter/policy version that admitted it [F9].
- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
  the channel's detectability threshold (G per channel, default 30 d, frozen in the
  M1a schema doc), or (b) the admitting classification changes category with
  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
  Episode decisions use a single ordering authority: the locally persisted,
  receipt-ordered event log per object (cross-broker ties broken by receipt order;
  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
  per §4 [N2,N11].

exec
/bin/zsh -lc "/Users/salim/anaconda3/bin/python3 - <<'PY'
import copy, json, math, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path('code').resolve()))
from rubinlat import identity, schemas, scheduler
from rubinlat.store import Store
from rubinlat.mirror import Mirror

X={
 'seed_ra_deg':1.0,'seed_dec_deg':2.0,'t_ref_value_mjd_tai':61000.0,'t_ref_revision':0,
 'window_start_met':0.0,'window_stop_met':1.0,'data_snapshot_sha256':'b'*64,
 'analysis_manifest_version':'PROFILE_SN-r1/1','catalog_versions':{'4fgl':'DR4'}}

s=Store(':memory:', retry_limit=1)
k=identity.kafka_key('lasair','topic',0,1)
r=s.ingest_raw(k,'a'*64,'2026-07-18T00:00:00','f','v',None)
row=s.db.execute('SELECT state,promoted_dia,promoted_episode FROM raw_messages').fetchone()
print('eligible_ingest_before_link=', row)

# Jobs can be made with no event, including after incomplete ingest.
k2=identity.kafka_key('lasair','topic',0,2)
s.ingest_raw(k2,'c'*64,'2026-07-18T00:00:01','f','v',['diaObjectId'],'2026-07-19T00:00:01')
lid_orphan=s.ensure_job('never-promoted',0,'SN','PROFILE_SN-r1','SN_W1')
fp_orphan,_=s.add_revision(lid_orphan,X)
aid_orphan=s.new_attempt(fp_orphan)
print('orphan_job_attempt=', lid_orphan, aid_orphan, 'event_count=',s.db.execute('SELECT COUNT(*) FROM events').fetchone()[0])

# Globally keyed revision collision across jobs.
X2=dict(X); X2['seed_ra_deg']=3.0
l1=s.ensure_job('A',0,'SN','PROFILE_SN-r1','SN_W1')
l2=s.ensure_job('B',0,'SN','PROFILE_SN-r1','SN_W1')
f1,c1=s.add_revision(l1,X2); f2,c2=s.add_revision(l2,X2)
owners=s.db.execute('SELECT logical_id FROM revisions WHERE fingerprint=?',(f1,)).fetchall()
print('cross_job_same_input=',(f1==f2,c1,c2,owners))

# Exhausted revision not superseded by later input.
X3=dict(X); X3['seed_ra_deg']=4.0
lx=s.ensure_job('E',0,'SN','PROFILE_SN-r1','SN_W1')
fe,_=s.add_revision(lx,X3); s.finish_attempt(s.new_attempt(fe),'FAILED')
X4=dict(X3); X4['data_snapshot_sha256']='d'*64
fn,_=s.add_revision(lx,X4)
print('exhausted_then_new=',s.revision(fe),s.revision(fn))
s.close()

# N3 lower-bound success without UL; queue lifecycle contradictions; report pointer omission.
base_result={
 'schema_version':'1','attempt_id':'12345678-1234-1234-1234-123456789abc',
 'logical_id':{'event':{'diaObjectId':'x','episodeId':0},'channel':'SN','profile_release':'PROFILE_SN-r1','window_slot':'SN_W1'},
 'revision_fingerprint_sha256':'c'*64,'outcome':'SUCCESS',
 'data_horizon':{'ft1_last_event_met':2,'ft2_last_met':2,'snapshot_utc':'2026-07-18T00:00:00Z'},
 'exposure_s':1,
 'likelihood':{'ts':0.0,'upper_limit':None,'convergence':{'converged':True,'target_norm_at_lower_bound':True,'nuisance_params_at_bound':[],'residuals_ok':True}}
}
print('n3_null_without_ul_valid=',schemas.is_valid('result.schema',base_result))
job={'schema_version':'1','logical_id':base_result['logical_id'],'revisions':[{
 'fingerprint_sha256':'c'*64,'execution_input':X,'status':'ACTIVE','finality':'PROVISIONAL','superseded_by':None,
 'attempts':[{'attempt_id':'12345678-1234-1234-1234-123456789abc','lifecycle':'QUEUED','outcome':'SUCCESS'}]}]}
print('queued_with_success_valid=',schemas.is_valid('latjob.schema',job))
report={'schema_version':'1','report_id':'12345678-1234-1234-1234-123456789abc','generated_utc':'2026-07-18T00:00:00Z',
 'subject':{'kind':'event','event':{'diaObjectId':'x','episodeId':0},'channel':'SN'},
 'job_blocks':[{'logical_id':base_result['logical_id'],'revision_fingerprint_sha256':'c'*64,'finality':'FINAL','latest_outcome':'SUCCESS','revision_status':'SUPERSEDED','trials_context':{'windows_searched':1,'profiles_searched':1}}],
 'regeneration':{'input_sha256s':[],'pipeline_version':'v'}}
print('superseded_report_without_pointer_valid=',schemas.is_valid('report.schema',report))

h=scheduler.Horizons(1+ scheduler.T_SETTLE_S,1+scheduler.T_SETTLE_S)
print('scheduler_none=',scheduler.decide(1,h,None).value,'scheduler_nan=',scheduler.decide(1,h,float('nan')).value)

with tempfile.TemporaryDirectory() as td:
 m=Mirror(td)
 m.sync_file('w.fits',lambda _:b'GOOD')
 Path(td,'w.fits').write_bytes(b'CORRUPT')
 rr=m.sync_file('w.fits',lambda _:b'GOOD')
 print('corrupt_resync=',rr.changed,Path(td,'w.fits').read_bytes(),m.verify())
PY" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 178ms:
eligible_ingest_before_link= ('PROMOTED', None, None)
orphan_job_attempt= never-promoted/0/SN/PROFILE_SN-r1/SN_W1 9a3cb042-ed43-4103-b8a6-233b09ce1835 event_count= 0
cross_job_same_input= (True, True, False, [('A/0/SN/PROFILE_SN-r1/SN_W1',)])
exhausted_then_new= {'logical_id': 'E/0/SN/PROFILE_SN-r1/SN_W1', 'execution_input': {'analysis_manifest_version': 'PROFILE_SN-r1/1', 'catalog_versions': {'4fgl': 'DR4'}, 'data_snapshot_sha256': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'seed_dec_deg': 2.0, 'seed_ra_deg': 4.0, 't_ref_revision': 0, 't_ref_value_mjd_tai': 61000.0, 'window_start_met': 0.0, 'window_stop_met': 1.0}, 'status': 'EXHAUSTED', 'finality': 'PROVISIONAL', 'superseded_by': None} {'logical_id': 'E/0/SN/PROFILE_SN-r1/SN_W1', 'execution_input': {'analysis_manifest_version': 'PROFILE_SN-r1/1', 'catalog_versions': {'4fgl': 'DR4'}, 'data_snapshot_sha256': 'dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd', 'seed_dec_deg': 2.0, 'seed_ra_deg': 4.0, 't_ref_revision': 0, 't_ref_value_mjd_tai': 61000.0, 'window_start_met': 0.0, 'window_stop_met': 1.0}, 'status': 'ACTIVE', 'finality': 'PROVISIONAL', 'superseded_by': None}
n3_null_without_ul_valid= True
queued_with_success_valid= True
superseded_report_without_pointer_valid= True
scheduler_none= RUN_FINAL scheduler_nan= RUN_FINAL
corrupt_resync= False b'CORRUPT' ['w.fits']

exec
/bin/zsh -lc "shasum -a 256 code/tests/fixtures/*.json code/tests/fixtures/PROVENANCE.md env/* notes/sn2017egm_regression_target.md /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py && wc -c code/tests/fixtures/*.json && /Users/salim/anaconda3/bin/python3 - <<'PY'
import json
from pathlib import Path
p=Path('code/tests/fixtures')
a=json.loads((p/'rubin_alert_sample_v11_1.json').read_text())
b=json.loads((p/'rubin_alert_sample_v11_1_nulled.json').read_text())
changes=[]
for k in sorted(set(a)|set(b)):
    if a.get(k,'<ABSENT>') "'!= b.get(k,'"'<ABSENT>'):
        changes.append((k,a.get(k,'<ABSENT>'),b.get(k,'<ABSENT>')))
print('derived_top_level_changes=',[(k, 'absent' if x=='<ABSENT>' else ('null' if x is None else type(x).__name__), 'absent' if y=='<ABSENT>' else ('null' if y is None else type(y).__name__)) for k,x,y in changes])
PY" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
9b9227785ae1e06286c7411843b4ac96ef7101b617bbacd84cadfa17d8bce7db  code/tests/fixtures/rubin_alert_sample_v11_1.json
8386d4c167f5b0fd426e82f1557579b686255f3ad05a8f75507a62dfd0c523c5  code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json
7683a9cb4709421bdefd475b1f9c94416758a282ff248e6cb912ee2dfc99c5bb  code/tests/fixtures/rubin_alert_sample_v7_4.json
8aa0d1fab1addd1acc1f521723dc0ec6d28704cbd8a24f9adb81f3018b40b6c5  code/tests/fixtures/PROVENANCE.md
0ad75c44d4f506443d6aa8a07c534e2c58c25c6420a9922febf703cfedfcd0f3  env/DEV_ENV.txt
4a3217fc42c59fd915be500b1e5547789efc781133e854a617c6cc67fbc6598d  env/Dockerfile
2a01c599defb841eb20cb23269462f5b707134406d48bd91a9343d8f3b1d003b  env/threeML.lock.yml
fcc2ed9d3aea4babc55b99beaceed1c6066049f6c7a958f86368ceeb9a124996  notes/sn2017egm_regression_target.md
d40594178c49c85ac1a9f3f4c4fca7f37b940272d5d56f6d5b65b08d8f75a944  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py
    2252 code/tests/fixtures/rubin_alert_sample_v11_1.json
    1268 code/tests/fixtures/rubin_alert_sample_v11_1_nulled.json
    2320 code/tests/fixtures/rubin_alert_sample_v7_4.json
    5840 total
derived_top_level_changes= [('cutoutDifference', 'absent', 'null'), ('cutoutScience', 'absent', 'null'), ('cutoutTemplate', 'absent', 'null'), ('prvDiaForcedSources', 'absent', 'null'), ('prvDiaSources', 'list', 'null')]

codex
The adversarial probes confirm the concern is broader than test coverage: an `INCOMPLETE` message can be followed by a queued attempt with zero event rows, two logical jobs can collapse onto one globally keyed revision, an exhausted revision remains unsuperseded after changed input, corrupt mirror bytes survive an “idempotent” resync, and the schemas accept both `QUEUED + SUCCESS` and a superseded report with no successor pointer. I’m finishing source/provenance and bundle-integrity checks before consolidating blockers.
web search: 
web search: site:arxiv.org 2605.29909 SN 2017egm Fermi LAT ...
web search: 
web search: https://arxiv.org/html/2605.29909
web search: 
web search: 
web search: 
web search: https://github.com/lsst/alert_packet/blob/9a6884c9b7d4cbd9cad15d26d61043bce04bc166/python/lsst/alert/packet/schema/11/1/sample_data/alert.json
web search: 
web search: https://api.github.com/repos/lsst/alert_packet/contents/python/lsst/alert/packet/schema/11/1/sample_data/alert.json?ref=9a6884c9b7d4cbd9cad15d26d61043bce04bc166
exec
/bin/zsh -lc "/Users/salim/anaconda3/bin/python3 - <<'PY'
import hashlib,re
from pathlib import Path
m=Path('audits/M1a_contracts/run1/MANIFEST.md').read_text().splitlines()
rows=[]
for line in m:
    x=re.fullmatch(r'([0-9a-f]{64})  (.+)',line)
    if x:
        want,p=x.groups(); path=Path(p)
        got=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else 'MISSING'
        rows.append((p,want==got,got))
print('manifest_entries=',len(rows),'all_match=',all(x[1] for x in rows))
for p,ok,got in rows:
    if not ok: print('MISMATCH',p,got)
PY
rg -n \"fermipy|fermitools|python=|prefix:|conda-lock|code/vendor|localize_validated|RERUN.sh|four-identity|five-identity\" env audits/M1a_contracts/run1 PROJECT_BRIEF.md AUDIT_PROTOCOL.md code/manifests code/tests code/rubinlat code/schemas" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
manifest_entries= 31 all_match= True
PROJECT_BRIEF.md:122:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
PROJECT_BRIEF.md:195:- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
PROJECT_BRIEF.md:198:  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
PROJECT_BRIEF.md:210:  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
PROJECT_BRIEF.md:275:Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
PROJECT_BRIEF.md:284:RERUN.sh (executable, hashed — no quoting ambiguity) · N12→§4 audit/ label v3,
PROJECT_BRIEF.md:289:F15/N7→protocol canonical command = the bundle's RERUN.sh · N12→run-bundle
AUDIT_PROTOCOL.md:19:   commands for every claimed result; environment identification (conda-lock hash /
AUDIT_PROTOCOL.md:20:   container tag, fermitools + key package versions); paths to raw outputs backing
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
