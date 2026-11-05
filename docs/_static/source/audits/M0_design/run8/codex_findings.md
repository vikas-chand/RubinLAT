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
# Audit protocol — Codex gate on every milestone (v3)

v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
(per-run immutability; concrete background invocation).

**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**

## Per-run immutable bundles [N7]

Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
audit starts (fixes go into the working tree and the NEXT run's bundle — never back
into an audited run):

1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
   PROJECT_BRIEF §9**, plus the audit question.
2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
3. The artifacts (or, for docs audited in place, their exact paths — pinned by hash).
4. `MANIFEST.md` — SHA256 of every audited file and every input/config; exact rerun
   commands for every claimed result; environment identification (conda-lock hash /
   container tag, fermitools + key package versions); paths to raw outputs backing
   every quoted number.
5. `codex_findings.md` — written into the run directory by the audit itself; bound to
   the bundle by quoting `MANIFEST.md`'s own SHA256 in the invocation prompt.

## Running the audit [N9]

The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
Runs exceed 10 min; never use a foreground timeout:

```bash
cd ~/Desktop/Projects/RubinLAT
RUN=audits/M<N>_<slug>/run<K>
nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
```
(When driven from a Claude session, the harness's background-task mechanism replaces
`nohup`/PID capture but must still execute `RERUN.sh` itself.)
- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
  (verified from run headers — the tier Vikas specified).
- Other codex jobs from other projects may be running on this machine — never kill
  codex processes broadly; address only the PID in `$RUN/codex.pid`.

## Loop

Triage findings → fix critical/major, fix-or-document minor → re-run audit in a new
`run<K>/` bundle (every run directory kept, immutable) → on PASS, mark the milestone
✅ in PROJECT_BRIEF §9 with date + run count.  Each bundle ships an executable
`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
bundle and arbitrated by Vikas.

## Division of labor

Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
Vikas arbitrates.
# M0 spec (verbatim from PROJECT_BRIEF v8 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-8 audit question: run 7 resolved everything except ONE new finding — the §5
AlertEvent-provenance sentence still carried the partition-less message key. v8
fixes it (provenance = the full tagged §4 level-0 RawMessage identity incl.
partition), adds promotion-link referential-integrity testing across equal
offsets in different partitions to M1a, and a full-document sweep hardened the
remaining offset mentions (per-topic-partition consumer offsets) and clarified
the historical four→five identity note in §10. Design-stage PASS standard as
before.
# M0 run-8 known limits (v8 brief)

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
# M0 run-8 manifest (2026-07-17 12:47 CDT)

Audited files (SHA256):
1b4cce56d4bdaccbfd4ecfc0df5350d0edc1eaef1df9524a17402bd5ad2ed94a  PROJECT_BRIEF.md
6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
d6e75a744dfb7e6d10b480d1ff5e5dd29ca7a3d0831a9a5a8282cecb537786c4  audits/M0_design/run8/SPEC.md
73a76c00aa7f8301950b55cf118b6d80b988c07f87c02d1804619118b03cdd1a  audits/M0_design/run8/KNOWN_LIMITS.md
ddc11c7d401452453b898db84bcc9b1ae19f8712e1f3648465ac9ec61c78ead6  audits/M0_design/run8/audit_prompt.txt
4cc18addd73f8ed62fc84bc38eeeeef7145735f270684cb985c98244351682d2  audits/M0_design/run8/RERUN.sh
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
db4c3938cc42ed87caeb4c83453b2af2d1999abd80675ddc25553af4c470af49  audits/M0_design/run4/codex_findings.md
85bb400b7ae8d79f3582399f49f8579b42fe87f6bfd3f963b3a5048f11e32da9  audits/M0_design/run5/codex_findings.md
8ef6b4e7a6c854a452f99081f30b52b72f682139782aa3af14852b7b4e6ee74f  audits/M0_design/run6/codex_findings.md
27fc48eb40c22f8023bed57b93744978c5e4dabc390abb73ddef0cf4b84b8c1d  audits/M0_design/run7/codex_findings.md

Rerun: execute audits/M0_design/run8/RERUN.sh from the project root (hashed above).
Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)
#!/bin/zsh
# Exact reproduction of M0 audit run 8. Run from the RubinLAT project root.
set -e
RUN=audits/M0_design/run8
MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
codex exec --skip-git-repo-check --sandbox read-only \
  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
  < /dev/null > $RUN/codex_findings.md 2>&1

exec
/bin/zsh -lc 'for f in audits/M0_design/run{1,2,3,4,5,6,7}/codex_findings.md; do echo "$f"; rg -n "''^(VERDICT:|'"\\| (Run|Finding|F[0-9]|N[0-9])|##? (Findings|Resolution|Final)|[0-9]+\\. \\*\\*|\\*\\*(F|N)[0-9])\" \""'$f" | tail -80; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run1/codex_findings.md
93:1. **Alert-rate control:** at 10^6–10^7 alerts/night, the LAT job budget is set entirely by filter tightness. Start with O(1–10) alerts/night filters (Ashley's SN list; Lasair Orphan+fast-riser with strict cuts).
94:2. **Trials factor** for triplets across many seeds/windows — must be designed in from M2, not patched later.
95:3. **SOURCE-class only** via SSC LATDataQuery (validated-paper lesson) — sub-threshold SNe might benefit from TRANSIENT-class; defer to v2.
96:4. **"Immediate" expectation management:** hard floor ~8–12 h from LAT data latency; the report should state the data horizon it used.
965:1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
968:2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
971:3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
974:4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
977:5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
980:6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
983:7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
986:8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
989:9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
992:10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
995:11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
998:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
1001:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
1007:15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
1010:16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
1013:VERDICT: FAIL (blocking findings: 15)
1016:1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
1019:2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
1022:3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
1025:4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
1028:5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
1031:6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
1034:7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
1037:8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
1040:9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
1043:10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
1046:11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
1049:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
1052:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
1058:15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
1061:16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run2/codex_findings.md
883:| Finding | Status | Why |
885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
904:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
905:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
906:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
907:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
908:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
909:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
910:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
911:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
912:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
913:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
917:VERDICT: FAIL (blocking findings: 11)
922:| Finding | Status | Why |
924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
943:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
944:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
945:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
946:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
947:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
948:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
949:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
950:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
951:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
952:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
956:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md
1247:| Run-2 item | Status | Substantive assessment |
1249:| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1250:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1251:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1253:| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1254:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1255:| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1256:| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1257:| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1258:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1259:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1261:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1262:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1266:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1267:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1269:VERDICT: FAIL (blocking findings: 1)
1274:| Run-2 item | Status | Substantive assessment |
1276:| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1277:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1278:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1279:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1280:| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1281:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1282:| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1283:| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1284:| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1285:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1286:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1288:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1289:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1293:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1294:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1296:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md
970:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
971:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
972:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
973:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
974:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
978:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
979:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
981:VERDICT: FAIL (blocking findings: 1)
1690:| Finding | Status | Why |
1692:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1693:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1694:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1695:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1696:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1697:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1698:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1699:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1700:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1701:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1702:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1703:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1704:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1705:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1706:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1707:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1711:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
1712:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
1713:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
1714:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
1715:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
1716:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
1717:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
1718:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
1719:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
1720:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
1724:VERDICT: FAIL (blocking findings: 11)
1729:| Finding | Status | Why |
1731:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1732:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1733:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1734:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1735:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1736:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1737:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1738:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1739:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1740:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1741:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1742:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1743:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1744:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1745:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1746:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1750:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
1751:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
1752:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
1753:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
1754:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
1755:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
1756:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
1757:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
1758:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
1759:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
1763:VERDICT: FAIL (blocking findings: 11)
2589:| Finding | Status | Assessment |
2591:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
2592:| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
2593:| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
2594:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
2595:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
2596:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
2602:VERDICT: FAIL (blocking findings: 1)
2607:| Finding | Status | Assessment |
2609:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
2610:| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
2611:| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
2612:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
2613:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
2614:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
2620:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run5/codex_findings.md
3069:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
3070:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
3071:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
3072:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
3073:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
3074:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
3075:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
3076:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
3077:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
3081:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
3082:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
3083:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
3084:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
3085:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
3086:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
3087:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
3088:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
3089:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
3090:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
3094:VERDICT: FAIL (blocking findings: 11)
3186:| Run-2 item | Status | Substantive assessment |
3188:| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
3189:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
3190:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
3191:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
3192:| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
3193:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
3194:| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
3195:| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
3196:| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
3197:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
3198:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
3199:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
3200:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
3201:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
3205:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
3206:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
3208:VERDICT: FAIL (blocking findings: 1)
3213:| Run-2 item | Status | Substantive assessment |
3215:| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
3216:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
3217:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
3218:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
3219:| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
3220:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
3221:| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
3222:| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
3223:| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
3224:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
3225:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
3226:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
3227:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
3228:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
3232:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
3233:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
3235:VERDICT: FAIL (blocking findings: 1)
3345:| Finding | Status | Assessment |
3347:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
3348:| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
3349:| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
3350:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
3351:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
3352:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
3358:VERDICT: FAIL (blocking findings: 1)
3363:| Finding | Status | Assessment |
3365:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
3366:| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
3367:| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
3368:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
3369:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
3370:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
3376:VERDICT: FAIL (blocking findings: 1)
4737:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
4738:| F15/N7 | **PARTIAL — nonblocking** | Run 5 itself is correctly hashed and manifest-bound, but the protocol’s canonical command omits the required manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:22)). **Action:** make that command invoke `RERUN.sh` or append the computed SHA. |
4739:| N12 | **PARTIAL — minor** | Main v5/v3 labels and `run<K>/` naming are fixed, but [KNOWN_LIMITS.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/KNOWN_LIMITS.md:1) still says run 4/v4. **Action:** relabel it run 5/v5. |
4744:VERDICT: FAIL (blocking findings: 1)
4751:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
4752:| F15/N7 | **PARTIAL — nonblocking** | Run 5 itself is correctly hashed and manifest-bound, but the protocol’s canonical command omits the required manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:22)). **Action:** make that command invoke `RERUN.sh` or append the computed SHA. |
4753:| N12 | **PARTIAL — minor** | Main v5/v3 labels and `run<K>/` naming are fixed, but [KNOWN_LIMITS.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/KNOWN_LIMITS.md:1) still says run 4/v4. **Action:** relabel it run 5/v5. |
4758:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run6/codex_findings.md
765:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
766:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
767:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
768:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
772:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
773:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
774:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
775:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
776:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
777:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
778:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
779:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
780:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
781:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
785:VERDICT: FAIL (blocking findings: 11)
790:| Finding | Status | Why |
792:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
793:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
794:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
795:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
796:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
797:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
798:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
799:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
800:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
801:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
802:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
803:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
804:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
805:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
806:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
807:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
811:1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
812:2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
813:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
814:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
815:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
816:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
817:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
818:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
819:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
820:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
824:VERDICT: FAIL (blocking findings: 11)
827:10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
830:11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
833:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
836:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
839:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
842:15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
845:16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
848:VERDICT: FAIL (blocking findings: 15)
851:1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
854:2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
857:3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
860:4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
863:5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
866:6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
869:7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
872:8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
875:9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
878:10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
881:11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
884:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
887:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
890:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
893:15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
896:16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
899:VERDICT: FAIL (blocking findings: 15)
1512:| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
1513:| F15/N7 | RESOLVED | The protocol’s canonical command invokes `RERUN.sh`, which binds the manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:27), [script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:4)). |
1514:| N12 | RESOLVED | KNOWN_LIMITS correctly says run-6/v6 ([file](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/KNOWN_LIMITS.md:1)). |
1519:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
1521:2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.
1523:VERDICT: FAIL (blocking findings: 1)
1531:| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
1532:| F15/N7 | RESOLVED | The protocol’s canonical command invokes `RERUN.sh`, which binds the manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:27), [script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:4)). |
1533:| N12 | RESOLVED | KNOWN_LIMITS correctly says run-6/v6 ([file](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/KNOWN_LIMITS.md:1)). |
1538:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
1540:2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.
1542:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run7/codex_findings.md
1588:3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
1589:4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
1590:5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
1591:6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
1592:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
1593:8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
1594:9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
1595:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
1599:VERDICT: FAIL (blocking findings: 11)
1603:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1604:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1605:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1609:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1610:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1612:VERDICT: FAIL (blocking findings: 1)
1617:| Run-2 item | Status | Substantive assessment |
1619:| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1620:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1621:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1622:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1623:| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1624:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1625:| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1626:| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1627:| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1628:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1629:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1630:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1631:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1632:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1636:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1637:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1639:VERDICT: FAIL (blocking findings: 1)
1652:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
1653:| F15/N7 | **PARTIAL — nonblocking** | Run 5 itself is correctly hashed and manifest-bound, but the protocol’s canonical command omits the required manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:22)). **Action:** make that command invoke `RERUN.sh` or append the computed SHA. |
1654:| N12 | **PARTIAL — minor** | Main v5/v3 labels and `run<K>/` naming are fixed, but [KNOWN_LIMITS.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/KNOWN_LIMITS.md:1) still says run 4/v4. **Action:** relabel it run 5/v5. |
1659:VERDICT: FAIL (blocking findings: 1)
1666:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
1667:| F15/N7 | **PARTIAL — nonblocking** | Run 5 itself is correctly hashed and manifest-bound, but the protocol’s canonical command omits the required manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:22)). **Action:** make that command invoke `RERUN.sh` or append the computed SHA. |
1668:| N12 | **PARTIAL — minor** | Main v5/v3 labels and `run<K>/` naming are fixed, but [KNOWN_LIMITS.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/KNOWN_LIMITS.md:1) still says run 4/v4. **Action:** relabel it run 5/v5. |
1673:VERDICT: FAIL (blocking findings: 1)
1693:| Finding | Status | Assessment |
1695:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
1696:| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
1697:| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
1698:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
1699:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
1700:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
1706:VERDICT: FAIL (blocking findings: 1)
1711:| Finding | Status | Assessment |
1713:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
1714:| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
1715:| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
1716:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
1717:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
1718:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
1724:VERDICT: FAIL (blocking findings: 1)
1737:| Run-2 item | Status | Substantive assessment |
1739:| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1740:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1741:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1742:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1743:| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1744:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1745:| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1746:| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1747:| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1748:| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1749:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1750:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1751:| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1752:| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1756:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1757:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1759:VERDICT: FAIL (blocking findings: 1)
1764:| Run-2 item | Status | Substantive assessment |
1781:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
1783:VERDICT: FAIL (blocking findings: 1)
1797:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
1799:VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc 'tail -70 audits/M0_design/run7/codex_findings.md && for f in audits/M0_design/run{2,3,4,5,6}/codex_findings.md; do echo "$f"; tail -35 "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:

collab: Wait
collab: Wait
collab: Wait
codex
All seven SHA256 values in `MANIFEST.md` match the audited files.

| Run-2 item | Status | Substantive assessment |
|---|---|---|
| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |

### NEW findings

1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.

VERDICT: FAIL (blocking findings: 1)
tokens used
108,690
All seven SHA256 values in `MANIFEST.md` match the audited files.

| Run-2 item | Status | Substantive assessment |

collab: Wait
collab: Wait
collab: Wait
codex
| Item | Status | Assessment |
|---|---|---|
| Manifest | VERIFIED | Supplied SHA and all listed file hashes match. |
| Kafka message key | RESOLVED | RawMessage uses `(source, topic, partition, offset)`. |
| RawMessage schema + promotion link | RESOLVED | Both are explicitly included in the versioned schema contract. |
| Five-identity freeze | RESOLVED | Levels 0–4 are defined and frozen by M1a. |
| Vertical slice through promotion | RESOLVED | M1a covers RawMessage→promotion→AlertEvent and cross-partition/dead-letter paths. |
| M1b | CLEAR | No v7 archival-engine regression found. |

NEW findings:

1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.

VERDICT: FAIL (blocking findings: 1)
tokens used
76,995
| Item | Status | Assessment |
|---|---|---|
| Manifest | VERIFIED | Supplied SHA and all listed file hashes match. |
| Kafka message key | RESOLVED | RawMessage uses `(source, topic, partition, offset)`. |
| RawMessage schema + promotion link | RESOLVED | Both are explicitly included in the versioned schema contract. |
| Five-identity freeze | RESOLVED | Levels 0–4 are defined and frozen by M1a. |
| Vertical slice through promotion | RESOLVED | M1a covers RawMessage→promotion→AlertEvent and cross-partition/dead-letter paths. |
| M1b | CLEAR | No v7 archival-engine regression found. |

NEW findings:

1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.

VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run2/codex_findings.md
| Finding | Status | Why |
|---|---|---|
| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |

### New findings

1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.

The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.

VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md
| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |

### NEW findings

1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.

VERDICT: FAIL (blocking findings: 1)
tokens used
108,690
All seven SHA256 values in `MANIFEST.md` match the audited files.

| Run-2 item | Status | Substantive assessment |
|---|---|---|
| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |

### NEW findings

1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.

VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md
codex
All manifest-listed hashes match, including `MANIFEST_SHA256=093269ad…15c9d7`.

| Finding | Status | Assessment |
|---|---|---|
| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |

Blocking action: keep the logical window slot stable across `T_exp` updates, hash a canonical complete execution-input record including seed/event state, model `INCOMPLETE` at ingest level, and separate failed attempts from revision-level retry exhaustion.

NEW findings: None; the remaining defects are failures to fully resolve existing findings.

VERDICT: FAIL (blocking findings: 1)
tokens used
147,140
All manifest-listed hashes match, including `MANIFEST_SHA256=093269ad…15c9d7`.

| Finding | Status | Assessment |
|---|---|---|
| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |

Blocking action: keep the logical window slot stable across `T_exp` updates, hash a canonical complete execution-input record including seed/event state, model `INCOMPLETE` at ingest level, and separate failed attempts from revision-level retry exhaustion.

NEW findings: None; the remaining defects are failures to fully resolve existing findings.

VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run5/codex_findings.md
awk: illegal statement at source line 1


exec
/bin/zsh -lc 'RUN=audits/M0_design/run5; MSHA=$(shasum -a 256 "$RUN/MANIFEST.md" | awk '"'{print "'$1}'"'); print -r -- \""'$MSHA"' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
6faea46b74f91c0514681b924c5acd06118384fd278296d9376602bbb0547d54

codex
Manifest SHA and all 10 listed hashes match; `RERUN.sh` is executable and valid.

| Item | Status | Assessment / action |
|---|---|---|
| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
| F15/N7 | **PARTIAL — nonblocking** | Run 5 itself is correctly hashed and manifest-bound, but the protocol’s canonical command omits the required manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:22)). **Action:** make that command invoke `RERUN.sh` or append the computed SHA. |
| N12 | **PARTIAL — minor** | Main v5/v3 labels and `run<K>/` naming are fixed, but [KNOWN_LIMITS.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/KNOWN_LIMITS.md:1) still says run 4/v4. **Action:** relabel it run 5/v5. |
| M1b regression | **None found** | No new defect affecting the archival engine. |

NEW findings: None; the blocking issue is unresolved N11 residue.

VERDICT: FAIL (blocking findings: 1)
tokens used
113,694
Manifest SHA and all 10 listed hashes match; `RERUN.sh` is executable and valid.

| Item | Status | Assessment / action |
|---|---|---|
| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
| F15/N7 | **PARTIAL — nonblocking** | Run 5 itself is correctly hashed and manifest-bound, but the protocol’s canonical command omits the required manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:22)). **Action:** make that command invoke `RERUN.sh` or append the computed SHA. |
| N12 | **PARTIAL — minor** | Main v5/v3 labels and `run<K>/` naming are fixed, but [KNOWN_LIMITS.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/KNOWN_LIMITS.md:1) still says run 4/v4. **Action:** relabel it run 5/v5. |
| M1b regression | **None found** | No new defect affecting the archival engine. |

NEW findings: None; the blocking issue is unresolved N11 residue.

VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run6/codex_findings.md

| Item | Status | Resolution |
|---|---|---|
| Manifest | VERIFIED | Supplied SHA matches; every listed file hash matches. |
| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
| F15/N7 | RESOLVED | The protocol’s canonical command invokes `RERUN.sh`, which binds the manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:27), [script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:4)). |
| N12 | RESOLVED | KNOWN_LIMITS correctly says run-6/v6 ([file](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/KNOWN_LIMITS.md:1)). |
| M1b | CLEAR | No new archival-engine defect found. |

New findings:

1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.

2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.

VERDICT: FAIL (blocking findings: 1)
tokens used
72,532
Run 5’s direct `INCOMPLETE`/`EVENT` contradiction is fixed, but v6 contains one new M1a-blocking contract defect.

| Item | Status | Resolution |
|---|---|---|
| Manifest | VERIFIED | Supplied SHA matches; every listed file hash matches. |
| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
| F15/N7 | RESOLVED | The protocol’s canonical command invokes `RERUN.sh`, which binds the manifest SHA ([protocol](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:27), [script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:4)). |
| N12 | RESOLVED | KNOWN_LIMITS correctly says run-6/v6 ([file](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/KNOWN_LIMITS.md:1)). |
| M1b | CLEAR | No new archival-engine defect found. |

New findings:

1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.

2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.

VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc "sed -n '1,160p' audits/M0_design/run8/audit_prompt.txt && shasum -a 256 PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run8/SPEC.md audits/M0_design/run8/KNOWN_LIMITS.md audits/M0_design/run8/audit_prompt.txt audits/M0_design/run8/RERUN.sh audits/M0_design/run{1,2,3,4,5,6,7}/codex_findings.md && stat -f '%Sp %N' audits/M0_design/run8/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 8. Bundle: audits/M0_design/run8/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v8), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run7/codex_findings.md.
TASK: judge whether run-7's single blocking finding (partition-less source-message identity in the section-5 provenance sentence) is RESOLVED by v8, and whether v8 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
1b4cce56d4bdaccbfd4ecfc0df5350d0edc1eaef1df9524a17402bd5ad2ed94a  PROJECT_BRIEF.md
6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
d6e75a744dfb7e6d10b480d1ff5e5dd29ca7a3d0831a9a5a8282cecb537786c4  audits/M0_design/run8/SPEC.md
73a76c00aa7f8301950b55cf118b6d80b988c07f87c02d1804619118b03cdd1a  audits/M0_design/run8/KNOWN_LIMITS.md
ddc11c7d401452453b898db84bcc9b1ae19f8712e1f3648465ac9ec61c78ead6  audits/M0_design/run8/audit_prompt.txt
4cc18addd73f8ed62fc84bc38eeeeef7145735f270684cb985c98244351682d2  audits/M0_design/run8/RERUN.sh
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
db4c3938cc42ed87caeb4c83453b2af2d1999abd80675ddc25553af4c470af49  audits/M0_design/run4/codex_findings.md
85bb400b7ae8d79f3582399f49f8579b42fe87f6bfd3f963b3a5048f11e32da9  audits/M0_design/run5/codex_findings.md
8ef6b4e7a6c854a452f99081f30b52b72f682139782aa3af14852b7b4e6ee74f  audits/M0_design/run6/codex_findings.md
27fc48eb40c22f8023bed57b93744978c5e4dabc390abb73ddef0cf4b84b8c1d  audits/M0_design/run7/codex_findings.md
-rwxr-xr-x audits/M0_design/run8/RERUN.sh

codex
The supplied manifest SHA matches, every listed file hash verifies, and the run-7 blocker’s two required changes are present: section 5 now points to the full tagged RawMessage identity, and M1a explicitly tests cross-partition promotion-link integrity. I’m checking the v7→v8 delta and all remaining identity/offset references for contradictions before deciding PASS.
exec
/bin/zsh -lc 'git status --short && git log --oneline --decorate -12 -- PROJECT_BRIEF.md audits/M0_design/run8 2>/dev/null || true && rg -n -i "offset|partition|source[- ]message|RawMessage|promotion|four.identit|five identit|message key|provider messageId|payload content hash" PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run8/*.md audits/M0_design/run8/RERUN.sh' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 11779ms:
2026-07-17 12:48:40.312 xcodebuild[46511:96061222]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 12:48:40.812 xcodebuild[46511:96061221] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-Gv2ng1Yh' (errno=Operation not permitted)
2026-07-17 12:48:41.856 xcodebuild[46515:96061241]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 12:48:42.357 xcodebuild[46515:96061240] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? notes/
audits/M0_design/run8/SPEC.md:6:AlertEvent-provenance sentence still carried the partition-less message key. v8
audits/M0_design/run8/SPEC.md:7:fixes it (provenance = the full tagged §4 level-0 RawMessage identity incl.
audits/M0_design/run8/SPEC.md:8:partition), adds promotion-link referential-integrity testing across equal
audits/M0_design/run8/SPEC.md:9:offsets in different partitions to M1a, and a full-document sweep hardened the
audits/M0_design/run8/SPEC.md:10:remaining offset mentions (per-topic-partition consumer offsets) and clarified
audits/M0_design/run8/SPEC.md:11:the historical four→five identity note in §10. Design-stage PASS standard as
audits/M0_design/run8/KNOWN_LIMITS.md:4:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run8/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
PROJECT_BRIEF.md:4:run 6 FAIL/1 (partition in message key) → v7; run 7
PROJECT_BRIEF.md:6:still carried the partition-less key — same fix, second location) → v8.
PROJECT_BRIEF.md:42:  consumer offsets (per topic-partition) are persisted locally with gap
PROJECT_BRIEF.md:78:            IDENTITY MODEL [N2,N11] — five identities, never conflated:
PROJECT_BRIEF.md:80:                 PARTITION, offset) — offsets are unique only within a
PROJECT_BRIEF.md:81:                 partition; non-Kafka (REST poll, manual submission) =
PROJECT_BRIEF.md:82:                 (source, provider messageId, else payload content hash).
PROJECT_BRIEF.md:87:                 state.  Promotion is recorded as an explicit RawMessage→Event
PROJECT_BRIEF.md:89:              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
PROJECT_BRIEF.md:123:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
PROJECT_BRIEF.md:147:  timestamp, the FULL tagged RawMessage identity of §4 level 0 (for Kafka:
PROJECT_BRIEF.md:148:  source, topic, partition, offset) as its promotion provenance,
PROJECT_BRIEF.md:162:  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
PROJECT_BRIEF.md:165:- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
PROJECT_BRIEF.md:210:  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
PROJECT_BRIEF.md:211:  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
PROJECT_BRIEF.md:214:  supersession; same-offset-different-partition messages incl. promotion-link
PROJECT_BRIEF.md:215:  referential integrity across them; promotion, INCOMPLETE-quarantine, and
PROJECT_BRIEF.md:240:  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
PROJECT_BRIEF.md:273:Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
PROJECT_BRIEF.md:285:PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
PROJECT_BRIEF.md:289:Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
PROJECT_BRIEF.md:290:(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
PROJECT_BRIEF.md:291:inventory; §9-M1a freezes all FIVE identities and the vertical slice starts at
PROJECT_BRIEF.md:292:RawMessage with cross-partition-collision, promotion, quarantine, and
audits/M0_design/run8/codex_findings.md:15:TASK: judge whether run-7's single blocking finding (partition-less source-message identity in the section-5 provenance sentence) is RESOLVED by v8, and whether v8 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run8/codex_findings.md:66:run 6 FAIL/1 (partition in message key) → v7; run 7
audits/M0_design/run8/codex_findings.md:68:still carried the partition-less key — same fix, second location) → v8.
audits/M0_design/run8/codex_findings.md:104:  consumer offsets (per topic-partition) are persisted locally with gap
audits/M0_design/run8/codex_findings.md:140:            IDENTITY MODEL [N2,N11] — five identities, never conflated:
audits/M0_design/run8/codex_findings.md:142:                 PARTITION, offset) — offsets are unique only within a
audits/M0_design/run8/codex_findings.md:143:                 partition; non-Kafka (REST poll, manual submission) =
audits/M0_design/run8/codex_findings.md:144:                 (source, provider messageId, else payload content hash).
audits/M0_design/run8/codex_findings.md:149:                 state.  Promotion is recorded as an explicit RawMessage→Event
audits/M0_design/run8/codex_findings.md:151:              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
audits/M0_design/run8/codex_findings.md:185:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run8/codex_findings.md:209:  timestamp, the FULL tagged RawMessage identity of §4 level 0 (for Kafka:
audits/M0_design/run8/codex_findings.md:210:  source, topic, partition, offset) as its promotion provenance,
audits/M0_design/run8/codex_findings.md:224:  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
audits/M0_design/run8/codex_findings.md:227:- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
audits/M0_design/run8/codex_findings.md:272:  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
audits/M0_design/run8/codex_findings.md:273:  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
audits/M0_design/run8/codex_findings.md:276:  supersession; same-offset-different-partition messages incl. promotion-link
audits/M0_design/run8/codex_findings.md:277:  referential integrity across them; promotion, INCOMPLETE-quarantine, and
audits/M0_design/run8/codex_findings.md:302:  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
audits/M0_design/run8/codex_findings.md:335:Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
audits/M0_design/run8/codex_findings.md:347:PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
audits/M0_design/run8/codex_findings.md:351:Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
audits/M0_design/run8/codex_findings.md:352:(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
audits/M0_design/run8/codex_findings.md:353:inventory; §9-M1a freezes all FIVE identities and the vertical slice starts at
audits/M0_design/run8/codex_findings.md:354:RawMessage with cross-partition-collision, promotion, quarantine, and
audits/M0_design/run8/codex_findings.md:421:AlertEvent-provenance sentence still carried the partition-less message key. v8
audits/M0_design/run8/codex_findings.md:422:fixes it (provenance = the full tagged §4 level-0 RawMessage identity incl.
audits/M0_design/run8/codex_findings.md:423:partition), adds promotion-link referential-integrity testing across equal
audits/M0_design/run8/codex_findings.md:424:offsets in different partitions to M1a, and a full-document sweep hardened the
audits/M0_design/run8/codex_findings.md:425:remaining offset mentions (per-topic-partition consumer offsets) and clarified
audits/M0_design/run8/codex_findings.md:426:the historical four→five identity note in §10. Design-stage PASS standard as
audits/M0_design/run8/codex_findings.md:431:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run8/codex_findings.md:438:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run8/codex_findings.md:488:1001:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/run8/codex_findings.md:505:1052:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/run8/codex_findings.md:519:892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:520:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:537:913:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:547:931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:548:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:565:952:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:621:1699:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:622:1700:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:639:1720:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:649:1738:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:650:1739:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:667:1759:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:686:3069:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:687:3070:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:704:3090:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:780:781:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:790:799:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:791:800:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:808:820:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:813:836:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/run8/codex_findings.md:830:887:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/run8/codex_findings.md:835:1512:| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
audits/M0_design/run8/codex_findings.md:838:1519:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
audits/M0_design/run8/codex_findings.md:841:1531:| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
audits/M0_design/run8/codex_findings.md:844:1538:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
audits/M0_design/run8/codex_findings.md:855:1595:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:924:1781:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
audits/M0_design/run8/codex_findings.md:926:1797:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
audits/M0_design/run8/codex_findings.md:975:| Kafka message key | RESOLVED | RawMessage uses `(source, topic, partition, offset)`. |
audits/M0_design/run8/codex_findings.md:976:| RawMessage schema + promotion link | RESOLVED | Both are explicitly included in the versioned schema contract. |
audits/M0_design/run8/codex_findings.md:978:| Vertical slice through promotion | RESOLVED | M1a covers RawMessage→promotion→AlertEvent and cross-partition/dead-letter paths. |
audits/M0_design/run8/codex_findings.md:983:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
audits/M0_design/run8/codex_findings.md:991:| Kafka message key | RESOLVED | RawMessage uses `(source, topic, partition, offset)`. |
audits/M0_design/run8/codex_findings.md:992:| RawMessage schema + promotion link | RESOLVED | Both are explicitly included in the versioned schema contract. |
audits/M0_design/run8/codex_findings.md:994:| Vertical slice through promotion | RESOLVED | M1a covers RawMessage→promotion→AlertEvent and cross-partition/dead-letter paths. |
audits/M0_design/run8/codex_findings.md:999:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
audits/M0_design/run8/codex_findings.md:1012:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run8/codex_findings.md:1013:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run8/codex_findings.md:1033:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run8/codex_findings.md:1151:| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
audits/M0_design/run8/codex_findings.md:1158:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
audits/M0_design/run8/codex_findings.md:1170:| N11 | RESOLVED | `INCOMPLETE` now belongs to RAW MESSAGE; EVENT exists only after promotion ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:77)). |
audits/M0_design/run8/codex_findings.md:1177:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
audits/M0_design/run8/codex_findings.md:1187:TASK: judge whether run-7's single blocking finding (partition-less source-message identity in the section-5 provenance sentence) is RESOLVED by v8, and whether v8 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run8/codex_findings.md:1205:The supplied manifest SHA matches, every listed file hash verifies, and the run-7 blocker’s two required changes are present: section 5 now points to the full tagged RawMessage identity, and M1a explicitly tests cross-partition promotion-link integrity. I’m checking the v7→v8 delta and all remaining identity/offset references for contradictions before deciding PASS.
audits/M0_design/run8/codex_findings.md:1207:/bin/zsh -lc 'git status --short && git log --oneline --decorate -12 -- PROJECT_BRIEF.md audits/M0_design/run8 2>/dev/null || true && rg -n -i "offset|partition|source[- ]message|RawMessage|promotion|four.identit|five identit|message key|provider messageId|payload content hash" PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run8/*.md audits/M0_design/run8/RERUN.sh' in /Users/salim/Desktop/Projects/RubinLAT

exec
/bin/zsh -lc 'rg -n -i "offset|partition|source[- ]message|RawMessage|promotion|four.identit|five identit|message key|provider messageId|payload content hash" PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run8/SPEC.md audits/M0_design/run8/KNOWN_LIMITS.md audits/M0_design/run8/MANIFEST.md audits/M0_design/run8/RERUN.sh' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run8/KNOWN_LIMITS.md:4:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run8/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run8/SPEC.md:6:AlertEvent-provenance sentence still carried the partition-less message key. v8
audits/M0_design/run8/SPEC.md:7:fixes it (provenance = the full tagged §4 level-0 RawMessage identity incl.
audits/M0_design/run8/SPEC.md:8:partition), adds promotion-link referential-integrity testing across equal
audits/M0_design/run8/SPEC.md:9:offsets in different partitions to M1a, and a full-document sweep hardened the
audits/M0_design/run8/SPEC.md:10:remaining offset mentions (per-topic-partition consumer offsets) and clarified
audits/M0_design/run8/SPEC.md:11:the historical four→five identity note in §10. Design-stage PASS standard as
PROJECT_BRIEF.md:4:run 6 FAIL/1 (partition in message key) → v7; run 7
PROJECT_BRIEF.md:6:still carried the partition-less key — same fix, second location) → v8.
PROJECT_BRIEF.md:42:  consumer offsets (per topic-partition) are persisted locally with gap
PROJECT_BRIEF.md:78:            IDENTITY MODEL [N2,N11] — five identities, never conflated:
PROJECT_BRIEF.md:80:                 PARTITION, offset) — offsets are unique only within a
PROJECT_BRIEF.md:81:                 partition; non-Kafka (REST poll, manual submission) =
PROJECT_BRIEF.md:82:                 (source, provider messageId, else payload content hash).
PROJECT_BRIEF.md:87:                 state.  Promotion is recorded as an explicit RawMessage→Event
PROJECT_BRIEF.md:89:              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
PROJECT_BRIEF.md:123:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
PROJECT_BRIEF.md:147:  timestamp, the FULL tagged RawMessage identity of §4 level 0 (for Kafka:
PROJECT_BRIEF.md:148:  source, topic, partition, offset) as its promotion provenance,
PROJECT_BRIEF.md:162:  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
PROJECT_BRIEF.md:165:- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
PROJECT_BRIEF.md:210:  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
PROJECT_BRIEF.md:211:  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
PROJECT_BRIEF.md:214:  supersession; same-offset-different-partition messages incl. promotion-link
PROJECT_BRIEF.md:215:  referential integrity across them; promotion, INCOMPLETE-quarantine, and
PROJECT_BRIEF.md:240:  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
PROJECT_BRIEF.md:273:Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
PROJECT_BRIEF.md:285:PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
PROJECT_BRIEF.md:289:Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
PROJECT_BRIEF.md:290:(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
PROJECT_BRIEF.md:291:inventory; §9-M1a freezes all FIVE identities and the vertical slice starts at
PROJECT_BRIEF.md:292:RawMessage with cross-partition-collision, promotion, quarantine, and

exec
/bin/zsh -lc "for f in audits/M0_design/run{3,4,5,6,7,8}/SPEC.md; do sed -n '1,80p' \""'$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M0 spec (verbatim from PROJECT_BRIEF v3 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
audit runs 1 (15 blocking) and 2 (11 blocking).
Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
new findings (N1-N10) in substance; is anything newly broken; is the design now fit
to start M1a? Design-stage PASS standard: deferred implementation details are
acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
# M0 spec (verbatim from PROJECT_BRIEF v4 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-4 audit question: run 3 left ONE blocking finding (N11, identity-model
conflation) plus nonblocking partials (F9 episode ordering/hysteresis, F14
capacity/backpressure, F15/N7 bundle binding, N8 report states) and minor N12
(stale labels). Does v4 resolve N11 in substance, and the partials as claimed?
Design-stage PASS standard: deferred implementation details are acceptable when
explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for
defects that would corrupt M1a/M1b if implementation started now.
# M0 spec (verbatim from PROJECT_BRIEF v5 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-5 audit question: run 4 left ONE blocking finding (N11 residue) with NO new
findings. v5 changes, all in §4/§5/§9-M3: window SLOTS stable across T_exp
revisions; revision fingerprint = canonical execution-input record incl. seed
RA/Dec + reference-epoch value; INCOMPLETE moved to event-level ingest state;
revision-level EXHAUSTED separated from attempt-level FAILED; M3 golden fixtures
updated accordingly; plus F15/N7 (RERUN.sh) and N12 (labels) closed.
Design-stage PASS standard: deferred implementation details are acceptable when
explicitly tracked in KNOWN_LIMITS or milestone exit criteria — FAIL is reserved
for defects that would corrupt M1a/M1b if implementation started now.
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
# M0 spec (verbatim from PROJECT_BRIEF v7 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-7 audit question: run 6 RESOLVED N11, F15/N7, N12 and found ONE new blocking
defect — the Kafka message key omitted partition, RawMessage was absent from the
schema inventory, M1a still said "four-identity", and the vertical slice bypassed
promotion. v7 fixes all four (tagged transport-specific message keys incl.
partition; RawMessage + promotion link in schemas; five-identity freeze; vertical
slice from RawMessage with cross-partition/promotion/quarantine/dead-letter
tests). Is anything still broken that would corrupt M1a/M1b if implementation
started now? Design-stage PASS standard as before: deferred implementation
details are acceptable when explicitly tracked.
# M0 spec (verbatim from PROJECT_BRIEF v8 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-8 audit question: run 7 resolved everything except ONE new finding — the §5
AlertEvent-provenance sentence still carried the partition-less message key. v8
fixes it (provenance = the full tagged §4 level-0 RawMessage identity incl.
partition), adds promotion-link referential-integrity testing across equal
offsets in different partitions to M1a, and a full-document sweep hardened the
remaining offset mentions (per-topic-partition consumer offsets) and clarified
the historical four→five identity note in §10. Design-stage PASS standard as
before.

exec
/bin/zsh -lc 'rg -n -C 5 "source-message identity|FULL tagged|consumer offsets|four-identity model|same-offset-different-partition|promotion-link referential" audits/M0_design/run7/codex_findings.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
197-   141	## 5. Identity, time, and schemas [F9]
198-   142	
199-   143	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
200-   144	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
201-   145	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
202:   146	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
203-   147	  and the filter/policy version that admitted it [F9].
204-   148	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
205-   149	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
206-   150	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
207-   151	  M1a schema doc), or (b) the admitting classification changes category with
--
263-   207	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
264-   208	  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
265-   209	  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
266-   210	  schema-valid report JSON — plus a queue kill/restart test with no job loss, and
267-   211	  an identity-collision suite (same-revision retry; input-change revision +
268:   212	  supersession; same-offset-different-partition messages; promotion,
269-   213	  INCOMPLETE-quarantine, and dead-letter paths) [F14,N5,N11].
270-   214	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
271-   215	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
272-   216	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
273-   217	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
--
321-   265	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
322-   266	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
323-   267	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
324-   268	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
325-   269	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
326:   270	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
327-   271	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
328-   272	N12→header + protocol-version labels · F9→§5 ordering authority + classification
329-   273	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
330-   274	bundle: manifest-bound prompt + instantiated rerun command.
331-   275	Run 4 (v5): N11 residue→§4 stable window SLOTS across T_exp revisions; fingerprint =
--
424-     6	4. Constants (G=30 d, T_enrich=24 h, T_settle=72 h, queue depth cap value, retry N)
425-     7	   are defaults frozen in the M1a schema doc, tunable before M4/M5 threshold freezes.
426-     8	5. Trials-ledger formalization arrives with M2a.
427-     9	6. The classification taxonomy behind episode hysteresis is deferred to the M1a
428-    10	   schema doc (rule + ordering authority are specified in §5).
429:    11	7. Same-author revision risk: check N11's fix in substance — the four-identity model
430-    12	   must actually separate what run 3 said was conflated.
431-     1	# M0 run-7 manifest (2026-07-17 12:39 CDT)
432-     2	
433-     3	Audited files (SHA256):
434-     4	b86b241f41544bb9e6a25450f6b11773430bd1f84397c8f6ab7d9704be143ace  PROJECT_BRIEF.md
--
573-397:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
574-398:3. Explosion-time estimator algorithm deferred to M1b design.
575-399:4. Constants (G=30 d, T_enrich=24 h, T_settle=72 h, queue depth cap value, retry N)
576-401:5. Trials-ledger formalization arrives with M2a.
577-402:6. The classification taxonomy behind episode hysteresis is deferred to the M1a
578:404:7. Same-author revision risk: check N11's fix in substance — the four-identity model
579-410:# M0 run-4 manifest (2026-07-17 11:59 CDT)
580-620:1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
581-623:2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
582-626:3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
583-629:4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
--
864-1429:F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
865-1431:F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
866-1441:N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
867-1444:N12→header + protocol-version labels · F9→§5 ordering authority + classification
868-1448:## 11. Risks (unchanged from v1 where still true)
869:1519:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
870-1521:2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.
871-1523:VERDICT: FAIL (blocking findings: 1)
872:1538:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
873-1540:2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.
874-1542:VERDICT: FAIL (blocking findings: 1)
875-
876-codex
877-The supplied `MANIFEST_SHA256` matches `run7/MANIFEST.md`. The four advertised v7 edits are present; I’m now checking whether older wording elsewhere still contradicts the new identity contract, since that is the main way a nominal fix could still misdirect M1a.
--
893--rwxr-xr-x audits/M0_design/run7/RERUN.sh
894-     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 7. Bundle: audits/M0_design/run7/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v7), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run6/codex_findings.md.
895-     2	TASK: judge whether run-6's single blocking finding (Kafka partition in the message key; RawMessage schema + promotion link; five-identity freeze; vertical slice through promotion) is RESOLVED by v7, and whether v7 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
896-     3	OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
897-audits/M0_design/run7/KNOWN_LIMITS.md:4:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
898:audits/M0_design/run7/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
899-audits/M0_design/run7/audit_prompt.txt:2:TASK: judge whether run-6's single blocking finding (Kafka partition in the message key; RawMessage schema + promotion link; five-identity freeze; vertical slice through promotion) is RESOLVED by v7, and whether v7 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
900-audits/M0_design/run7/SPEC.md:6:defect — the Kafka message key omitted partition, RawMessage was absent from the
901-audits/M0_design/run7/SPEC.md:7:schema inventory, M1a still said "four-identity", and the vertical slice bypassed
902-audits/M0_design/run7/SPEC.md:8:promotion. v7 fixes all four (tagged transport-specific message keys incl.
903-audits/M0_design/run7/SPEC.md:9:partition; RawMessage + promotion link in schemas; five-identity freeze; vertical
--
915-PROJECT_BRIEF.md:89:                 a raw message that carries all eligibility fields (§5).  Only
916-PROJECT_BRIEF.md:107:              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
917-PROJECT_BRIEF.md:113:              pointer; INCOMPLETE events get an ingest-level notice instead.
918-PROJECT_BRIEF.md:122:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
919-PROJECT_BRIEF.md:135:            supersession pointer, trials context; INCOMPLETE raw messages render
920:PROJECT_BRIEF.md:146:  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
921-PROJECT_BRIEF.md:157:- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
922-PROJECT_BRIEF.md:158:  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
923-PROJECT_BRIEF.md:160:  INCOMPLETE: quarantined under its tagged message key (§4 level 0), enrichment
924-PROJECT_BRIEF.md:161:  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
925-PROJECT_BRIEF.md:162:  silently dropped, never promoted, never scheduled, never a job attempt.
926-PROJECT_BRIEF.md:163:- Schemas (RawMessage + its promotion link, AlertEvent, LATJob, Result, Report)
927-PROJECT_BRIEF.md:206:  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
928-PROJECT_BRIEF.md:208:  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
929-PROJECT_BRIEF.md:209:  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
930:PROJECT_BRIEF.md:212:  supersession; same-offset-different-partition messages; promotion,
931-PROJECT_BRIEF.md:213:  INCOMPLETE-quarantine, and dead-letter paths) [F14,N5,N11].
932-PROJECT_BRIEF.md:232:  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
933-PROJECT_BRIEF.md:237:  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
934-PROJECT_BRIEF.md:265:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
935:PROJECT_BRIEF.md:270:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
936-PROJECT_BRIEF.md:280:Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE with states
937-PROJECT_BRIEF.md:281:PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
938-PROJECT_BRIEF.md:285:Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
939-PROJECT_BRIEF.md:286:(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
940-PROJECT_BRIEF.md:288:RawMessage with cross-partition-collision, promotion, quarantine, and
--
1412-| N12 | RESOLVED | KNOWN_LIMITS correctly says run-6/v6 ([file](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/KNOWN_LIMITS.md:1)). |
1413-| M1b | CLEAR | No new archival-engine defect found. |
1414-
1415-New findings:
1416-
1417:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
1418-
1419-2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.
1420-
1421-VERDICT: FAIL (blocking findings: 1)
1422-tokens used
--
1431-| N12 | RESOLVED | KNOWN_LIMITS correctly says run-6/v6 ([file](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/KNOWN_LIMITS.md:1)). |
1432-| M1b | CLEAR | No new archival-engine defect found. |
1433-
1434-New findings:
1435-
1436:1. **Major, blocking — RAW-MESSAGE contract is not safe to freeze in M1a.** Its Kafka key omits partition ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:78)); Kafka offsets are unique only within a partition ([Apache Kafka](https://kafka.apache.org/40/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)). Additionally, the schema inventory omits RawMessage and M1a still freezes a “four-identity model” while bypassing promotion in its vertical slice ([brief](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:158), [M1a](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:197)). **Action:** define a tagged Kafka `(source, topic, partition, offset)`/non-Kafka message key, add a versioned RawMessage contract and promotion link, freeze all five identities, and test cross-partition collisions plus promotion/dead-letter paths.
1437-
1438-2. **Minor, nonblocking — stale rerun comment.** `RERUN.sh` says “run 5” although it correctly executes run 6 ([script](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run6/RERUN.sh:2)). **Action:** relabel the comment as run 6.
1439-
1440-VERDICT: FAIL (blocking findings: 1)
1441-
--
1528-   136	## 5. Identity, time, and schemas [F9]
1529-   137	
1530-   138	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
1531-   139	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
1532-   140	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
1533:   141	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
1534-   142	  and the filter/policy version that admitted it [F9].
1535-   143	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
1536-   144	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
1537-   145	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
1538-   146	  M1a schema doc), or (b) the admitting classification changes category with
--
1570-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1571-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1572-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1573-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1574-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1575:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1576-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1577-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1578-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1579-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1580-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
--
1776-| Vertical slice through promotion | RESOLVED | M1a covers RawMessage→promotion→AlertEvent and cross-partition/dead-letter paths. |
1777-| M1b | CLEAR | No v7 archival-engine regression found. |
1778-
1779-NEW findings:
1780-
1781:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
1782-
1783-VERDICT: FAIL (blocking findings: 1)
1784-tokens used
1785-76,995
1786-| Item | Status | Assessment |
--
1792-| Vertical slice through promotion | RESOLVED | M1a covers RawMessage→promotion→AlertEvent and cross-partition/dead-letter paths. |
1793-| M1b | CLEAR | No v7 archival-engine regression found. |
1794-
1795-NEW findings:
1796-
1797:1. **Major, blocking — AlertEvent provenance reintroduces the partition collision.** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146) separately defines source-message identity as broker/topic/Kafka offset, omitting partition; this conflicts with the corrected RawMessage key and could corrupt promotion provenance in the frozen M1a schemas. **Action:** reference the complete tagged RawMessage identity, including partition, and test promotion-link referential integrity across equal offsets in different partitions.
1798-
1799-VERDICT: FAIL (blocking findings: 1)

collab: Wait
exec
/bin/zsh -lc "nl -ba PROJECT_BRIEF.md | sed -n '74,96p;140,169p;202,219p;282,296p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
   202	
   203	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   204	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   205	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   206	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
   207	  cap + backpressure policy, and baseline observability (structured logs +
   208	  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
   209	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
   210	  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
   211	  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
   212	  schema-valid report JSON — plus a queue kill/restart test with no job loss, and
   213	  an identity-collision suite (same-revision retry; input-change revision +
   214	  supersession; same-offset-different-partition messages incl. promotion-link
   215	  referential integrity across them; promotion, INCOMPLETE-quarantine, and
   216	  dead-letter paths) [F14,N5,N11].
   217	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   218	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   219	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   282	RERUN.sh (executable, hashed — no quoting ambiguity) · N12→§4 audit/ label v3,
   283	protocol run<K>/ naming.
   284	Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE with states
   285	PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
   286	eligibility fields exist; §5, report/, §9-M3 relabeled message-level ·
   287	F15/N7→protocol canonical command = the bundle's RERUN.sh · N12→run-bundle
   288	KNOWN_LIMITS labels.
   289	Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
   290	(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
   291	inventory; §9-M1a freezes all FIVE identities and the vertical slice starts at
   292	RawMessage with cross-partition-collision, promotion, quarantine, and
   293	dead-letter tests.
   294	
   295	## 11. Risks (unchanged from v1 where still true)
   296	

exec
/bin/zsh -lc "sed -n '45,355p' audits/M0_design/run7/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
   165	  NON-eligibility packet fields are optional [F7].
   166	
   167	## 6. Detection gates — two, not one [F4]
   168	
   169	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   170	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   171	- **Science gate** (external): post-trials significance given the channel's search
   172	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   173	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   174	  **human review** — required before any GCN-style text is emitted.
   175	
   176	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   177	
   178	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   179	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   180	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   181	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   182	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   183	on the FAR curve, held-out control fields, and injection–recovery per event-class
   184	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   185	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   186	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   187	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   188	
   189	## 8. Reproducibility & environment [F11,F16]
   190	
   191	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   192	  only from immutable snapshots referenced by hash.
   193	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   194	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   195	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   196	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   197	  the source project is not a git repo.
   198	
   199	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   200	
   201	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   202	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   203	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   204	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
   205	  cap + backpressure policy, and baseline observability (structured logs +
   206	  per-lifecycle/outcome metrics). The §4 five-identity model is frozen in these
   207	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
   208	  **end-to-end vertical slice on a recorded fixture** — fixture → RawMessage →
   209	  promotion → AlertEvent → scheduled job under a fake clock → stub analysis →
   210	  schema-valid report JSON — plus a queue kill/restart test with no job loss, and
   211	  an identity-collision suite (same-revision retry; input-change revision +
   212	  supersession; same-offset-different-partition messages; promotion,
   213	  INCOMPLETE-quarantine, and dead-letter paths) [F14,N5,N11].
   214	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   215	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   216	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   217	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   218	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   219	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   220	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   221	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   222	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   223	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   224	  bound), and the diagnostic tolerances for the Xing quadruplet.
   225	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   226	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   227	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   228	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   229	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
   230	  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
   231	  finality values, an EXHAUSTED revision, a superseded-revision banner, and a
   232	  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
   233	  regenerates any report byte-identically from its manifest+hashes.
   234	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   235	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
   236	  until the count is met); zero event loss vs broker replay cross-check; consumer
   237	  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
   238	  episode logic exercised by **deterministic replay of a recorded re-brightening
   239	  fixture** (not a chance live one); all events persisted locally.
   240	- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
   241	  14-day live soak with ≥20 completed jobs (extend until met) — job fires ≤ 30 min
   242	  after its run conditions become true; FINAL report ≤ 24 h after the finality
   243	  watermark (§4) is reached; kill/restart and 24-h-backlog drills pass;
   244	  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
   245	  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; a
   246	  queue-overload drill (2× depth cap) exercises the backpressure policy [F14];
   247	  monitoring dashboards + alerting live.
   248	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   249	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   250	  sign-off recorded.
   251	
   252	## 10. Audit-response map (run 1 → v2)
   253	
   254	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   255	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   256	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   257	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   258	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   259	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   260	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   261	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   262	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   263	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   264	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   265	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   266	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   267	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   268	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   269	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   270	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
   271	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
   272	N12→header + protocol-version labels · F9→§5 ordering authority + classification
   273	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
   274	bundle: manifest-bound prompt + instantiated rerun command.
   275	Run 4 (v5): N11 residue→§4 stable window SLOTS across T_exp revisions; fingerprint =
   276	canonical execution-input record incl. seed RA/Dec + reference epoch; revision-level
   277	EXHAUSTED separated from attempt FAILED; §9-M3 fixtures updated · F15/N7→run-5
   278	RERUN.sh (executable, hashed — no quoting ambiguity) · N12→§4 audit/ label v3,
   279	protocol run<K>/ naming.
   280	Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE with states
   281	PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by promotion once
   282	eligibility fields exist; §5, report/, §9-M3 relabeled message-level ·
   283	F15/N7→protocol canonical command = the bundle's RERUN.sh · N12→run-bundle
   284	KNOWN_LIMITS labels.
   285	Run 6 (v7): message key gains PARTITION (Kafka) / provider-id-or-content-hash
   286	(non-Kafka) tagged forms; RawMessage + promotion link added to the §5 schema
   287	inventory; §9-M1a freezes all FIVE identities and the vertical slice starts at
   288	RawMessage with cross-partition-collision, promotion, quarantine, and
   289	dead-letter tests.
   290	
   291	## 11. Risks (unchanged from v1 where still true)
   292	
   293	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   294	early in LSST ops; latency expectation management (report states its data horizon);
   295	SOURCE-vs-Extended class choice justified by injections in M2b.
     1	# Audit protocol — Codex gate on every milestone (v3)
     2	
     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
     4	(per-run immutability; concrete background invocation).

codex
| Item | Status | Basis |
|---|---|---|
| Manifest | VERIFIED | Supplied SHA and all listed file hashes match. |
| Run-7 provenance blocker | RESOLVED | §5 uses the full tagged RawMessage identity, including Kafka partition. |
| M1a | CLEAR | Cross-partition promotion-link referential integrity is explicitly tested. |
| M1b | CLEAR | No corrupting regression introduced by v8. |

NEW findings: None.

VERDICT: PASS
tokens used
67,153
| Item | Status | Basis |
|---|---|---|
| Manifest | VERIFIED | Supplied SHA and all listed file hashes match. |
| Run-7 provenance blocker | RESOLVED | §5 uses the full tagged RawMessage identity, including Kafka partition. |
| M1a | CLEAR | Cross-partition promotion-link referential integrity is explicitly tested. |
| M1b | CLEAR | No corrupting regression introduced by v8. |

NEW findings: None.

VERDICT: PASS
