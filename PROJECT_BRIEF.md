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
