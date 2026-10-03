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
session id: 019f7105-0e9c-7730-8672-e0c53cd6affc
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 4. Bundle: audits/M0_design/run4/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md). Read PROJECT_BRIEF.md (v4), AUDIT_PROTOCOL.md (v3), and the prior findings (audits/M0_design/run1/codex_findings.md, run2/codex_findings.md, run3/codex_findings.md).
TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table (N11, F9, F14, F15/N7, N8, N12), any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

MANIFEST_SHA256=093269ad29846a49ce2ca7b9718e9bdd8857d64b9ddbb0f3833eaca15615c9d7
codex
I’ll audit the bundle against the v3 protocol and the full run-1–3 finding history. I’m splitting the review into identity semantics, claimed partial resolutions, and regression/corruption risk, then I’ll reconcile all three against SPEC’s design-stage PASS threshold.
exec
/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run1/codex_findings.md audits/M0_design/run2/codex_findings.md audits/M0_design/run3/codex_findings.md audits/M0_design/run4/SPEC.md audits/M0_design/run4/KNOWN_LIMITS.md audits/M0_design/run4/MANIFEST.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     256 PROJECT_BRIEF.md
      53 AUDIT_PROTOCOL.md
    1064 audits/M0_design/run1/codex_findings.md
     956 audits/M0_design/run2/codex_findings.md
    1296 audits/M0_design/run3/codex_findings.md
      11 audits/M0_design/run4/SPEC.md
      12 audits/M0_design/run4/KNOWN_LIMITS.md
      15 audits/M0_design/run4/MANIFEST.md
    3663 total

exec
/bin/zsh -lc 'rg --files PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run1 audits/M0_design/run2 audits/M0_design/run3 audits/M0_design/run4' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
AUDIT_PROTOCOL.md
PROJECT_BRIEF.md
audits/M0_design/run4/codex_findings.md
audits/M0_design/run4/MANIFEST.md
audits/M0_design/run4/KNOWN_LIMITS.md
audits/M0_design/run4/SPEC.md
audits/M0_design/run4/audit_prompt.txt
audits/M0_design/run3/codex_findings.md
audits/M0_design/run3/MANIFEST.md
audits/M0_design/run3/KNOWN_LIMITS.md
audits/M0_design/run3/SPEC.md
audits/M0_design/run3/audit_prompt.txt
audits/M0_design/run1/codex_findings.md
audits/M0_design/run1/SPEC.md
audits/M0_design/run2/codex_findings.md
audits/M0_design/run2/KNOWN_LIMITS.md

exec
/bin/zsh -lc 'shasum -a 256 audits/M0_design/run4/MANIFEST.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
093269ad29846a49ce2ca7b9718e9bdd8857d64b9ddbb0f3833eaca15615c9d7  audits/M0_design/run4/MANIFEST.md

exec
/bin/zsh -lc "sed -n '1,400p' 'PROJECT_BRIEF.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline

**v4 — 2026-07-17.** Audit trail: run 1 FAIL/15 blocking → v2; run 2
(`audits/M0_design/run2/codex_findings.md`) FAIL/11 → v3; run 3
(`audits/M0_design/run3/codex_findings.md`) FAIL/1 (N11 identity model) → v4.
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
  offsets are persisted locally with gap monitoring [F8].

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
            IDENTITY MODEL [N2,N11] — four identities, never conflated:
              1. EVENT = (diaObjectId, episodeId): ingest eligibility (§5).
              2. LOGICAL JOB = (event, channel, profile release, window-spec):
                 the stable handle; window-spec names the T_exp revision it
                 derives from.
              3. INPUT REVISION: fingerprint = SHA256 over {data-snapshot hash,
                 analysis-manifest version, resolved window boundaries,
                 catalog/calibration versions}. ANY input change ⇒ a new
                 revision of the same logical job; later revisions supersede
                 earlier ones (supersession recorded, all revisions kept).
              4. ATTEMPT: unique execution id (UUID). Retries of the SAME
                 revision are new attempts — they cannot collide.
            ORTHOGONAL FIELDS [N8,N11]:
              lifecycle (per attempt): QUEUED → RUNNING → DONE
              outcome  (per attempt): SUCCESS | NO_EXPOSURE | INCOMPLETE |
                FAILED (dead-letter after retry ≤ N attempts)
              finality (per revision): PROVISIONAL | FINAL (watermark above)
              A report presents the (finality, outcome) of the newest
              unsuperseded revision, with a superseded-revision pointer.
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
            finality + the attempt's outcome (all combinations of §4 renderable
            [N8]), supersession pointer, trials context  [F11,F12]
audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
            manifests+hashes, raw outputs)  [F15]
```

## 5. Identity, time, and schemas [F9]

- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
  every derived time names its scale.  `AlertEvent` also records the RECEIPT
  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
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
- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
  dead-lettered — never silently dropped, never scheduled.
- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
  optional [F7].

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
  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
  **end-to-end vertical slice on a recorded fixture** — fixture → AlertEvent →
  scheduled job under a fake clock → stub analysis → schema-valid report JSON —
  plus a queue kill/restart test with no job loss, and an identity-collision test
  (same-revision retry + input-change revision + supersession) [F14,N5,N11].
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
  fixtures render **every outcome (SUCCESS/NO_EXPOSURE/INCOMPLETE/FAILED) and both
  finality values, plus a superseded-revision banner** [N8,N11]; trials ledger
  shown; one command regenerates any report byte-identically from its
  manifest+hashes.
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
Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
N12→header + protocol-version labels · F9→§5 ordering authority + classification
hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
bundle: manifest-bound prompt + instantiated rerun command.

## 11. Risks (unchanged from v1 where still true)

Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
early in LSST ops; latency expectation management (report states its data horizon);
SOURCE-vs-Extended class choice justified by injections in M2b.

exec
/bin/zsh -lc "sed -n '1,400p' 'AUDIT_PROTOCOL.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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

Concrete background invocation (runs exceed 10 min; never use a foreground timeout):

```bash
cd ~/Desktop/Projects/RubinLAT
RUN=audits/M<N>_<slug>/run<K>
nohup codex exec --skip-git-repo-check --sandbox read-only \
  "$(cat $RUN/audit_prompt.txt)" < /dev/null > $RUN/codex_findings.md 2>&1 &
echo $! > $RUN/codex.pid        # PID captured for targeted monitoring only
```
(When driven from a Claude session, the harness's background-task mechanism replaces
`nohup`/PID capture but must preserve the same redirection into the run directory.)
- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
  (verified from run headers — the tier Vikas specified).
- Other codex jobs from other projects may be running on this machine — never kill
  codex processes broadly; address only the PID in `$RUN/codex.pid`.

## Loop

Triage findings → fix critical/major, fix-or-document minor → re-run audit
(`_run2`, `_run3`, … — every findings file kept) → on PASS, mark the milestone ✅ in
PROJECT_BRIEF §9 with date + run count. Disagreements with findings are logged in the
bundle and arbitrated by Vikas.

## Division of labor

Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
Vikas arbitrates.

exec
/bin/zsh -lc "sed -n '1,400p' 'audits/M0_design/run4/SPEC.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M0 spec (verbatim from PROJECT_BRIEF v4 §9)

> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.

Run-4 audit question: run 3 left ONE blocking finding (N11, identity-model
conflation) plus nonblocking partials (F9 episode ordering/hysteresis, F14
capacity/backpressure, F15/N7 bundle binding, N8 report states) and minor N12
(stale labels). Does v4 resolve N11 in substance, and the partials as claimed?
Design-stage PASS standard: deferred implementation details are acceptable when
explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for
defects that would corrupt M1a/M1b if implementation started now.

exec
/bin/zsh -lc "sed -n '1,400p' 'audits/M0_design/run4/KNOWN_LIMITS.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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

exec
/bin/zsh -lc "sed -n '1,400p' 'audits/M0_design/run4/MANIFEST.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M0 run-4 manifest (2026-07-17 11:59 CDT)

Audited files (SHA256):
a89096e551a9a5d269d6ef879efac5c160a98d95e767b0f55e491b1bc2c574b5  PROJECT_BRIEF.md
0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
85272b7b62e748f28ff35438cfe13b37bc6791f32b8fa895ae5bfda8a31d9291  audits/M0_design/run4/SPEC.md
ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run4/KNOWN_LIMITS.md
c540794f5e6c6b2ab172835a39003162adfdc2e14728a89dcfb8a35d2f598eff  audits/M0_design/run4/audit_prompt.txt
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md

Exact rerun command (from project root):
  codex exec --skip-git-repo-check --sandbox read-only "$(cat audits/M0_design/run4/audit_prompt.txt; echo; echo MANIFEST_SHA256=$(shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d\" \" -f1))" < /dev/null > audits/M0_design/run4/codex_findings.md 2>&1
Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)

exec
/bin/zsh -lc "shasum -a 256 PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run4/SPEC.md audits/M0_design/run4/KNOWN_LIMITS.md audits/M0_design/run4/audit_prompt.txt audits/M0_design/run1/codex_findings.md audits/M0_design/run2/codex_findings.md audits/M0_design/run3/codex_findings.md && sed -n '1,200p' audits/M0_design/run4/audit_prompt.txt" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
a89096e551a9a5d269d6ef879efac5c160a98d95e767b0f55e491b1bc2c574b5  PROJECT_BRIEF.md
0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
85272b7b62e748f28ff35438cfe13b37bc6791f32b8fa895ae5bfda8a31d9291  audits/M0_design/run4/SPEC.md
ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run4/KNOWN_LIMITS.md
c540794f5e6c6b2ab172835a39003162adfdc2e14728a89dcfb8a35d2f598eff  audits/M0_design/run4/audit_prompt.txt
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 4. Bundle: audits/M0_design/run4/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md). Read PROJECT_BRIEF.md (v4), AUDIT_PROTOCOL.md (v3), and the prior findings (audits/M0_design/run1/codex_findings.md, run2/codex_findings.md, run3/codex_findings.md).
TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
OUTPUT: short resolution table (N11, F9, F14, F15/N7, N8, N12), any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

exec
/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run1/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
24:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
34:## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
45:## 2. Prior art we adapt (not reinvent)
52:## 3. What we reuse from LAT_Localization_Systematics
62:## 4. Architecture (five modules)
81:## 5. Milestones (each ends with a Codex audit gate)
91:## 6. Risks / open questions
99:## 7. Layout
111:# Audit protocol — Codex gate on every milestone
115:## Mechanics
137:## Division of labor
403:# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
626:# lat_sigma_sys
635:# σ_sys for a sparse soft-corner burst
637:# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]
639:# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
642:# → (0.530, 0.524, 0.539)  deg
1013:VERDICT: FAIL (blocking findings: 15)
1064:VERDICT: FAIL (blocking findings: 15)

exec
/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run2/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
583:## No commits yet on main
881:### Per-finding resolution
893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
902:### New findings
917:VERDICT: FAIL (blocking findings: 11)
920:### Per-finding resolution
932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
941:### New findings
956:VERDICT: FAIL (blocking findings: 11)

exec
/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run3/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
48:# M0 run-3 manifest (2026-07-17 11:42 CDT)
1250:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1251:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1259:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1264:### NEW findings
1269:VERDICT: FAIL (blocking findings: 1)
1277:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1278:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1279:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1286:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1291:### NEW findings
1296:VERDICT: FAIL (blocking findings: 1)

codex
The bundle is internally hash-consistent, including the supplied manifest hash. I’m now tracing each claimed fix back to the exact language of the earlier findings; the key test is whether v4 defines durable identities and transitions clearly enough that M1a schemas cannot encode contradictory records.
exec
/bin/zsh -lc "sed -n '850,1064p' 'audits/M0_design/run1/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    11	## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
    12	
    13	- **Rubin alert stream** live since 2026-02-24 (~800k alerts first night); the 10-yr LSST began 2026-06-30; up to ~7M alerts/night at full cadence, emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io). Alerts are fully public, no proprietary period.
    14	- **Alert packet** carries: diaSource position (ra/dec + errors), band, midpointMjdTai, psfFlux, the **previous 12 months of diaSource+forced photometry** (lightcurve ships in-packet), and cutouts (dmtn-092.lsst.io).
    15	- **Brokers** (7 full-stream). Most useful to us:
    16	  - **Lasair** — server-side SQL filters; Sherlock context classes incl. **"Orphan"** (no catalogued host) → natural GRB-like/orphan-afterglow hook; **watchmaps** (MOC regions — could ingest LAT/GW regions); Kafka push of saved filters (`lasair-lsst-kafka_pub.lsst.ac.uk:9092`, topic `lasair_<user><filter>`); REST token = 100 calls/hr default (lasair-lsst.readthedocs.io).
    17	  - **Fink** — LSST REST (`api.lsst.fink-portal.org`) + Kafka livestream with topic-per-filter (e.g. `fink_sn_near_galaxy_candidate_lsst`), `fink-client` python, 7-day replayable queue (doc.lsst.fink-broker.org).
    18	  - **ALeRCE** — simplest REST + classifier probabilities (stamp: SN/AGN/VS/asteroid/bogus; lightcurve taxonomy), `pip install alerce` (alerce.readthedocs.io).
    19	- **LAT data latency floor:** downlink 6–7×/day (~3 h on-board); **practice ~12 h** to FSSC (Cicerone/Operations); LTF runs at **~8 h** post-trigger (2FLGC, arXiv:1906.11403). ⇒ "immediate" = a job that fires **T_alert + ~12 h**, with a data-coverage check (FT2) and retry.
    20	- **Data access:** LATDataQuery CGI / astroquery.fermi (poll ≈1 min); **weekly FT1/FT2 files regenerated after every delivery — FSSC recommends these for repeated queries** (fermi.gsfc.nasa.gov/ssc/data/access/). No documented rate limit, but be polite: weekly-file mirror for the scheduler, CGI for one-offs.
    21	
    22	## 2. Prior art we adapt (not reinvent)
    23	
    24	- **Seeded fixed-position TS + UL:** LAT GW-counterpart pipeline (per-pixel likelihood in the 90% region, adaptive time windows; arXiv:1606.04901) and the IceCube realtime follow-up (arXiv:2401.06666). Ours is simpler: point-source seed at an arcsecond-accurate optical position.
    25	- **Excess monitoring:** FAVA (photometric, weekly, 2 bands; fermi.gsfc.nasa.gov/ssc/data/access/lat/FAVA/About.html).
    26	- **Triplet/multiplet searches (exist!):** `gamma_transients` (Galaxies 11, 88, 2023; GitHub annanayjaitly/gamma_transients, `--multi_N 3`); Xing et al. FRB 20240114A seeded quadruplet, Li–Ma 6.1σ (arXiv:2411.06996); Akerlof matched-filter few-photon searches (arXiv:1010.1436/1010.1588; 11–19% of GRBs give multiple >100 MeV LAT photons); DBSCAN photon clustering (Tramacere & Vecchio, A&A 549, A138).
    27	- **No published automated optical-survey→LAT seeded pipeline found** — the niche appears open (absence-of-evidence caveat noted).
    28	
    29	## 3. What we reuse from LAT_Localization_Systematics
    30	
    31	| Asset | Role here |
    32	|---|---|
    33	| `code/localize_validated.py` (hybrid localizer: 4FGL-DR4 + N(1.0,0.15) Galactic prior → gttsmap finding map → gtfindsrc, **TS≥25 gate, runaway guard, flags**) | The likelihood/TS-map engine, re-seeded at Rubin positions |
    34	| `lat_sigma_sys` package (validated posterior) | σ_sys-corrected region consistency when the LAT excess is localized |
    35	| Stage-2 data machinery (gtselect→gtexpmap chain, SSC query wrappers) | Data prep |
    36	| Validated-paper lessons: SOURCE-class caveat, sub-threshold instability | Triplet-module design constraints (no unconstrained gtfindsrc below TS 25 — report cluster properties + FAR instead of a refined position) |
    37	| threeML conda env (`/Users/salim/anaconda3/envs/threeML/`) | Runtime |
    38	
    39	## 4. Architecture (five modules)
    40	
    41	```
    42	ingest/     broker listeners → normalized AlertEvent
    43	            ch.A "SNe": Ashley/human list + Fink SN topics + ALeRCE P(SN)
    44	            ch.B "GRB-like": Lasair SQL (Sherlock=Orphan, fast risers) + Fink fast-transient tags
    45	scheduler/  AlertEvent → LATJob queue; fire at T_alert+12h (configurable);
    46	            FT2 coverage check (was position in FoV in window?); retry/catch-up; dedup per diaObject
    47	latsearch/  (a) seeded unbinned likelihood: TS, flux or 95% UL, windows
    48	                [T0−1d,T0], [T0,T0+1d], [T0,T0+7d], + adaptive-exposure window (GW-pipeline style)
    49	            (b) TS map around seed (finding-map machinery from localize_validated.py)
    50	            (c) triplet/multiplet: PSF-aware clustering (K≥3) in [T0−1d, T0+3d],
    51	                FAR calibrated on background fields (Akerlof-style), Li–Ma reported
    52	            (d) if TS≥25: localize with the full hybrid + σ_sys check of seed-in-region
    53	report/     per-alert HTML+PDF: lightcurve (from packet), TS map, photon table w/ probs,
    54	            UL-vs-window, multiplet candidates + FAR, verdict block; GCN-draft snippet if TS≥25
    55	audit/      codex gate: bundle → codex exec → findings → fix loop (AUDIT_PROTOCOL.md)
    56	```
    57	
    58	## 5. Milestones (each ends with a Codex audit gate)
    59	
    60	- **M0 — this design brief.** Audit: is the design sound/complete; are the constraints right?
    61	- **M1 — archival engine core.** Seeded likelihood + TS map as a clean CLI (`rubinlat-search RA DEC T0 [--windows ...]`). **Regression targets:** SN 2017egm must return TS≈26–33 in the 50–160 d window (A&A 2026); GRB 090902B must return TS≫1000. Unit: UL path on an empty field.
    62	- **M2 — triplet module (archival).** Reproduce a published seeded multiplet as cross-check (Xing+24 FRB quadruplet); FAR calibration on ≥100 blank fields; trials accounting written down.
    63	- **M3 — report generator.** One command → full report from M1+M2 outputs on the archival targets.
    64	- **M4 — broker ingest (live).** Lasair filter + Kafka consumer, Fink topic consumer, ALeRCE enrichment; needs user-registered credentials. Shadow mode: log AlertEvents, no LAT jobs.
    65	- **M5 — scheduler + end-to-end shadow run.** Live alerts → queued jobs → reports on a low-rate filter; measure latencies.
    66	- **M6 — ops hardening + docs + handoff** (Eric/Ashley onboarding, deployment choice).
    67	
    68	## 6. Risks / open questions
    69	
    70	1. **Alert-rate control:** at 10^6–10^7 alerts/night, the LAT job budget is set entirely by filter tightness. Start with O(1–10) alerts/night filters (Ashley's SN list; Lasair Orphan+fast-riser with strict cuts).
    71	2. **Trials factor** for triplets across many seeds/windows — must be designed in from M2, not patched later.
    72	3. **SOURCE-class only** via SSC LATDataQuery (validated-paper lesson) — sub-threshold SNe might benefit from TRANSIENT-class; defer to v2.
    73	4. **"Immediate" expectation management:** hard floor ~8–12 h from LAT data latency; the report should state the data horizon it used.
    74	5. Sherlock/ALeRCE classifier reliability early in LSST operations (classifiers still being recalibrated for Rubin data).
    75	
    76	## 7. Layout
    77	
    78	```
    79	RubinLAT/
    80	  PROJECT_BRIEF.md      (this file)
    81	  AUDIT_PROTOCOL.md     (codex gate mechanics)
    82	  code/                 (modules per §4)
    83	  data/                 (archival test data, FT1/FT2 caches)
    84	  notes/                (design notes, long derivations)
    85	  reports/              (generated per-alert reports)
    86	  audits/               (codex audit bundles + findings, M0..M6)
    87	```
     1	# Audit protocol — Codex gate on every milestone
     2	
     3	Per Vikas's requirement: **each completed step must be audited by Codex before it counts as done.**
     4	
     5	## Mechanics
     6	
     7	1. On milestone completion, assemble a bundle in `audits/M<N>_<slug>/`:
     8	   - `SPEC.md` — what the milestone was supposed to deliver (copied from PROJECT_BRIEF §5)
     9	   - the artifact(s): design doc, or code + test outputs + regression-target results
    10	   - `KNOWN_LIMITS.md` — what we already know is imperfect (so the auditor digs deeper, not shallower)
    11	2. Run the non-interactive audit from the project root (Codex CLI ≥0.144):
    12	   ```bash
    13	   codex exec "You are auditing milestone M<N> of the RubinLAT pipeline.
    14	   Read audits/M<N>_<slug>/ and the referenced artifacts.
    15	   Adversarially verify: correctness, unstated assumptions, silent failure modes,
    16	   and whether the regression targets actually pass. Output a numbered findings
    17	   list with severity (critical/major/minor) and a final verdict PASS/FAIL." \
    18	     > audits/M<N>_<slug>/codex_findings.md
    19	   ```
    20	   Model: whatever the local Codex config pins (check with `codex exec` header output);
    21	   Vikas asked for the strongest available tier — verify the configured model and
    22	   adjust with `-m <model>` if needed.
    23	3. Triage findings: fix critical/major, document-or-fix minor. Re-run the audit after fixes
    24	   until verdict is PASS. Keep every findings file (append `_run2`, `_run3`).
    25	4. Only then mark the milestone done in PROJECT_BRIEF §5 (add ✅ + date + audit run count).
    26	
    27	## Division of labor
    28	
    29	- Claude (this assistant) builds the milestone, assembles the bundle, invokes codex, applies fixes.
    30	- Codex is the independent adversarial auditor (different model family = genuinely independent).
    31	- Vikas arbitrates any finding Claude believes is a false positive (disagreements logged in the bundle).
     1	M0 deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
     2	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
     3	Audit question: is the design sound, are the constraints correctly stated, what is
     4	missing or wrong before implementation starts (M1)?
     5	Facts in the brief were researched 2026-07-17 with sources cited inline.

codex
1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.

2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.

3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
   **Recommended action:** Create separately validated SN and GRB-like analysis profiles, add competing known-source hypotheses, and restrict systematic corrections to demonstrated calibration domains.

4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
   **Recommended action:** Keep a named internal localization-stability gate and define a separate post-trials science/communication gate with fit-quality, source-confusion, seed-consistency, and human-review requirements.

5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
   **Recommended action:** Pre-register the complete statistic and false-alert budget, then use matched large-scale resampling with confidence bounds, held-out controls, and injection-recovery tests for each event-class profile.

6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.

7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
   **Recommended action:** Make histories and cutouts optional and coverage-qualified, with persistent object state and broker/API enrichment fallbacks.

8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
   **Recommended action:** Discover endpoints/topics from authenticated configuration, validate filters with live canaries, and persist offsets/events locally with reconciliation and gap monitoring.

9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.

10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.

11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.

12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.

13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.

14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.

15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.

16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.

VERDICT: FAIL (blocking findings: 15)
tokens used
197,310
1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.

2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.

3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
   **Recommended action:** Create separately validated SN and GRB-like analysis profiles, add competing known-source hypotheses, and restrict systematic corrections to demonstrated calibration domains.

4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
   **Recommended action:** Keep a named internal localization-stability gate and define a separate post-trials science/communication gate with fit-quality, source-confusion, seed-consistency, and human-review requirements.

5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
   **Recommended action:** Pre-register the complete statistic and false-alert budget, then use matched large-scale resampling with confidence bounds, held-out controls, and injection-recovery tests for each event-class profile.

6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.

7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
   **Recommended action:** Make histories and cutouts optional and coverage-qualified, with persistent object state and broker/API enrichment fallbacks.

8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
   **Recommended action:** Discover endpoints/topics from authenticated configuration, validate filters with live canaries, and persist offsets/events locally with reconciliation and gap monitoring.

9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.

10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.

11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.

12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.

13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.

14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.

15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.

16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.

VERDICT: FAIL (blocking findings: 15)

exec
/bin/zsh -lc "sed -n '840,956p' 'audits/M0_design/run2/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
audits/M0_design/KNOWN_LIMITS.md:12:4. **Trials ledger semantics** (§6 science gate) are named but not yet formalized —
audits/M0_design/KNOWN_LIMITS.md:14:5. **Latency margin and SLO numbers** (§4, §9-M5) are initial guesses to be tuned
PROJECT_BRIEF.md:28:- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
PROJECT_BRIEF.md:38:  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
PROJECT_BRIEF.md:67:              (a) wall-clock > W_end + latency_margin, AND
PROJECT_BRIEF.md:70:                  (else state=NO_EXPOSURE, reported as such)  [F1]
PROJECT_BRIEF.md:71:            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
PROJECT_BRIEF.md:72:              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
PROJECT_BRIEF.md:85:            state=FAILED, never a silent UL  [F10]
PROJECT_BRIEF.md:89:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
PROJECT_BRIEF.md:99:- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
PROJECT_BRIEF.md:112:  **human review** — required before any GCN-style text is emitted.
PROJECT_BRIEF.md:153:  held-out nulls below FAR target; Xing quadruplet reproduced *as diagnostic*.
PROJECT_BRIEF.md:159:  duplicate-event rate < 1%; all events persisted locally with episode logic exercised
PROJECT_BRIEF.md:161:- **M5 — end-to-end shadow** [F13]: Exit: SLOs met over a 14-day soak — job fires
PROJECT_BRIEF.md:162:  ≤ 30 min after data-readiness conditions are true; FINAL report ≤ 24 h after horizon
PROJECT_BRIEF.md:166:  security/retention policy; Eric/Ashley operate one alert end-to-end without us;

web search: 
web search: site:fermi.gsfc.nasa.gov LAT data latency 72 hours public data availability ...
collab: Wait
codex
The revision is materially better: most original technical findings are substantively addressed or explicitly staged. It still cannot pass, however, because four original blockers remain and the new lifecycle/acceptance rules introduce several direct contradictions—most notably an impossible `FINAL` timing SLO and an audit bundle that is simultaneously declared immutable and expected to be modified for reruns.
Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
  ✓ Read all required M0 v2, run-1, and archived v1 documents
  ✓ Reassess F1–F16 for substantive resolution
  ✓ Audit new v2 content and exit-criteria testability
  ✓ Reconcile evidence and issue final verdict
codex
### Per-finding resolution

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
tokens used
179,890
### Per-finding resolution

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

exec
/bin/zsh -lc "sed -n '1160,1296p' 'audits/M0_design/run3/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    23	
    24	## 2. Prior art we adapt (not reinvent)
    25	
    26	- **Seeded fixed-position TS + UL:** LAT GW-counterpart pipeline (per-pixel likelihood in the 90% region, adaptive time windows; arXiv:1606.04901) and the IceCube realtime follow-up (arXiv:2401.06666). Ours is simpler: point-source seed at an arcsecond-accurate optical position.
    27	- **Excess monitoring:** FAVA (photometric, weekly, 2 bands; fermi.gsfc.nasa.gov/ssc/data/access/lat/FAVA/About.html).
    28	- **Triplet/multiplet searches (exist!):** `gamma_transients` (Galaxies 11, 88, 2023; GitHub annanayjaitly/gamma_transients, `--multi_N 3`); Xing et al. FRB 20240114A seeded quadruplet, Li–Ma 6.1σ (arXiv:2411.06996); Akerlof matched-filter few-photon searches (arXiv:1010.1436/1010.1588; 11–19% of GRBs give multiple >100 MeV LAT photons); DBSCAN photon clustering (Tramacere & Vecchio, A&A 549, A138).
    29	- **No published automated optical-survey→LAT seeded pipeline found** — the niche appears open (absence-of-evidence caveat noted).
    30	
    31	## 3. What we reuse from LAT_Localization_Systematics
    32	
    33	| Asset | Role here |
    34	|---|---|
    35	| `code/localize_validated.py` (hybrid localizer: 4FGL-DR4 + N(1.0,0.15) Galactic prior → gttsmap finding map → gtfindsrc, **TS≥25 gate, runaway guard, flags**) | The likelihood/TS-map engine, re-seeded at Rubin positions |
    36	| `lat_sigma_sys` package (validated posterior) | σ_sys-corrected region consistency when the LAT excess is localized |
    37	| Stage-2 data machinery (gtselect→gtexpmap chain, SSC query wrappers) | Data prep |
    38	| Validated-paper lessons: SOURCE-class caveat, sub-threshold instability | Triplet-module design constraints (no unconstrained gtfindsrc below TS 25 — report cluster properties + FAR instead of a refined position) |
    39	| threeML conda env (`/Users/salim/anaconda3/envs/threeML/`) | Runtime |
    40	
    41	## 4. Architecture (five modules)
    42	
    43	```
    44	ingest/     broker listeners → normalized AlertEvent
    45	            ch.A "SNe": Ashley/human list + Fink SN topics + ALeRCE P(SN)
    46	            ch.B "GRB-like": Lasair SQL (Sherlock=Orphan, fast risers) + Fink fast-transient tags
    47	scheduler/  AlertEvent → LATJob queue; fire at T_alert+12h (configurable);
    48	            FT2 coverage check (was position in FoV in window?); retry/catch-up; dedup per diaObject
    49	latsearch/  (a) seeded unbinned likelihood: TS, flux or 95% UL, windows
    50	                [T0−1d,T0], [T0,T0+1d], [T0,T0+7d], + adaptive-exposure window (GW-pipeline style)
    51	            (b) TS map around seed (finding-map machinery from localize_validated.py)
    52	            (c) triplet/multiplet: PSF-aware clustering (K≥3) in [T0−1d, T0+3d],
    53	                FAR calibrated on background fields (Akerlof-style), Li–Ma reported
    54	            (d) if TS≥25: localize with the full hybrid + σ_sys check of seed-in-region
    55	report/     per-alert HTML+PDF: lightcurve (from packet), TS map, photon table w/ probs,
    56	            UL-vs-window, multiplet candidates + FAR, verdict block; GCN-draft snippet if TS≥25
    57	audit/      codex gate: bundle → codex exec → findings → fix loop (AUDIT_PROTOCOL.md)
    58	```
    59	
    60	## 5. Milestones (each ends with a Codex audit gate)
    61	
    62	- **M0 — this design brief.** Audit: is the design sound/complete; are the constraints right?
    63	- **M1 — archival engine core.** Seeded likelihood + TS map as a clean CLI (`rubinlat-search RA DEC T0 [--windows ...]`). **Regression targets:** SN 2017egm must return TS≈26–33 in the 50–160 d window (A&A 2026); GRB 090902B must return TS≫1000. Unit: UL path on an empty field.
    64	- **M2 — triplet module (archival).** Reproduce a published seeded multiplet as cross-check (Xing+24 FRB quadruplet); FAR calibration on ≥100 blank fields; trials accounting written down.
    65	- **M3 — report generator.** One command → full report from M1+M2 outputs on the archival targets.
    66	- **M4 — broker ingest (live).** Lasair filter + Kafka consumer, Fink topic consumer, ALeRCE enrichment; needs user-registered credentials. Shadow mode: log AlertEvents, no LAT jobs.
    67	- **M5 — scheduler + end-to-end shadow run.** Live alerts → queued jobs → reports on a low-rate filter; measure latencies.
    68	- **M6 — ops hardening + docs + handoff** (Eric/Ashley onboarding, deployment choice).
    69	
    70	## 6. Risks / open questions
    71	
    72	1. **Alert-rate control:** at 10^6–10^7 alerts/night, the LAT job budget is set entirely by filter tightness. Start with O(1–10) alerts/night filters (Ashley's SN list; Lasair Orphan+fast-riser with strict cuts).
    73	2. **Trials factor** for triplets across many seeds/windows — must be designed in from M2, not patched later.
    74	3. **SOURCE-class only** via SSC LATDataQuery (validated-paper lesson) — sub-threshold SNe might benefit from TRANSIENT-class; defer to v2.
    75	4. **"Immediate" expectation management:** hard floor ~8–12 h from LAT data latency; the report should state the data horizon it used.
    76	5. Sherlock/ALeRCE classifier reliability early in LSST operations (classifiers still being recalibrated for Rubin data).
    77	
    78	## 7. Layout
    79	
    80	```
    81	RubinLAT/
    82	  PROJECT_BRIEF.md      (this file)
    83	  AUDIT_PROTOCOL.md     (codex gate mechanics)
    84	  code/                 (modules per §4)
    85	  data/                 (archival test data, FT1/FT2 caches)
    86	  notes/                (design notes, long derivations)
    87	  reports/              (generated per-alert reports)
    88	  audits/               (codex audit bundles + findings, M0..M6)
    89	```
     1	# M0 run-3 manifest (2026-07-17 11:42 CDT)
     2	
     3	Audited files (SHA256):
     4	9a841e75aface4f826d4a9a5bc241e28798a649c2bb62adeaf829af030116bcb  PROJECT_BRIEF.md
     5	0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
     6	4d93eba886df3284bac9654eb5015fc9cc8c31611eae2b4f7812e9163384b1a1  audits/M0_design/run3/SPEC.md
     7	03e4c5f3022c21a34673226650b66d0f74227d847a20daf2ae8474bb85d49619  audits/M0_design/run3/KNOWN_LIMITS.md
     8	22ce3524244bcee370204e926fd365b53d437455e2acfad69f57f450d981118b  notes/archive/PROJECT_BRIEF_v1.md
     9	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
    10	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
    11	
    12	Rerun command: see AUDIT_PROTOCOL.md v3 'Running the audit'; prompt stored as run3/audit_prompt.txt
    13	Environment: doc-only audit, no data inputs; codex gpt-5.6-sol @ ultra (from run headers)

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

exec
/bin/zsh -lc "rg -n -C 12 'N11|identity/state|attempt|retry attempts|same-revision|same input|lifecycle|outcome' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
239-    87	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
240-    88	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
241-    89	                (finding map → gtfindsrc behind the stability gate)
242-    90	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
243-    91	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
244-    92	                later release — r1's simplification is why the M1b TS gate is
245-    93	                widened  [N10]
246-    94	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
247-    95	            "detection" must beat the known-source hypothesis  [F3]
248-    96	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
249-    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
250-    98	            normalization resting at its non-negative lower boundary is the EXPECTED
251:    99	            null outcome and routes to the UL path, not FAILED.
252-   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
253-   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
254-   102	            carries: data horizon, input checksums, manifest version, job state
255-   103	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
256-   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
257-   105	            manifests+hashes, raw outputs)  [F15]
258-   106	```
259-   107	
260-   108	## 5. Identity, time, and schemas [F9]
261-   109	
262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
--
1012-+to start M1a? Design-stage PASS standard: deferred implementation details are
1013-+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
1014-PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
1015-PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
1016-PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
1017-audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
1018-audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
1020-audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
1022-
1023-codex
1024:Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
1026-exec
1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
1028- succeeded in 0ms:
1029-   175	    48	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
1030-   176	    49	regression spec in `notes/sn2017egm_regression_target.md`.
1031-   177	    50	No published automated optical-survey→LAT seeded pipeline found (niche open).
1032-   178	    51	
1033-   179	    52	## 3. Science channels — reference epochs differ [F2]
1034-   180	    53	
1035-   181	    54	| | Channel A: SN-like | Channel B: GRB-like / orphan |
1036-   182	    55	|---|---|---|
--
1248-|---|---|---|
1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1250-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1251-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1252-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1254-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1259-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1263-
1264-### NEW findings
1265-
1266:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1267-2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1268-
1269-VERDICT: FAIL (blocking findings: 1)
1270-tokens used
1271-108,690
1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
1273-
1274-| Run-2 item | Status | Substantive assessment |
1275-|---|---|---|
1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1277-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1278-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1279-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1281-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1286-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1290-
1291-### NEW findings
1292-
1293:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1294-2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1295-
1296-VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc "rg -n -C 8 'F9|F14|F15|N7|N8|N12|capacity|backpressure|hysteresis|manifest SHA' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
7-approval: never
8-sandbox: read-only
9-reasoning effort: ultra
10-reasoning summaries: none
11-session id: 019f70f5-9884-7171-a519-f6d17516d6b7
12---------
13-user
14-You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
15:TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
16-OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
17-codex
18-I’ll verify the pinned bundle first, then assess every run-2 blocker against v3 and independently scan the new design content for defects that could corrupt M1a/M1b. I’ll apply the stated design-stage deferral rule strictly.
19-exec
20-/bin/zsh -lc "pwd && rg --files audits/M0_design/run3 audits/M0_design/run2 audits/M0_design/run1 | sort && rg --files | rg '("'^|/)(PROJECT_BRIEF|AUDIT_PROTOCOL|PROJECT_BRIEF_v1)'"\\.md"'$'"'" in /Users/salim/Desktop/Projects/RubinLAT
21- succeeded in 0ms:
22-/Users/salim/Desktop/Projects/RubinLAT
23-audits/M0_design/run1/SPEC.md
--
71- succeeded in 0ms:
72-     1	# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
73-     2	
74-     3	> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
75-     4	
76-     5	Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
77-     6	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
78-     7	audit runs 1 (15 blocking) and 2 (11 blocking).
79:     8	Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
80-     9	new findings (N1-N10) in substance; is anything newly broken; is the design now fit
81-    10	to start M1a? Design-stage PASS standard: deferred implementation details are
82-    11	acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
83-     1	# M0 run-3 known limits (v3 brief)
84-     2	
85-     3	1. Broker contract details remain doc-derived until M4 registration (config-discovery
86-     4	   + canaries mandated in §1).
87-     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
--
94-    12	6. The v2->v3 revision was again written by the assistant that wrote v1/v2 — check
95-    13	   substance over wording, especially the finality watermark (N1), job-revision
96-    14	   identity (N2), and the M4/M5 sampling fixes (N5).
97-    15	7. SPEC/MANIFEST/immutable-run-dir mechanics are NEW in protocol v3 — this run 3 is
98-    16	   their first use; run1/run2 dirs were restructured retroactively (original findings
99-    17	   files preserved unmodified).
100-     1	# Audit protocol — Codex gate on every milestone (v3)
101-     2	
102:     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
103-     4	(per-run immutability; concrete background invocation).
104-     5	
105-     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
106-     7	
107:     8	## Per-run immutable bundles [N7]
108-     9	
109-    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
110-    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
111-    12	into an audited run):
112-    13	
113-    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
114-    15	   PROJECT_BRIEF §9**, plus the audit question.
115-    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
--
149-    50	## Division of labor
150-    51	
151-    52	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
152-    53	Vikas arbitrates.
153-     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
154-     2	
155-     3	**v3 — 2026-07-17.** v2 responded to audit run 1 (FAIL, 15 blocking); v3 responds to
156-     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
157:     5	F1/F9/F14/F15 + new N1–N10). Finding→section map in §10.
158-     6	v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`; v2 recoverable from the run-2 audit log.
159-     7	
160-     8	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
161-     9	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
162-    10	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
163-    11	produce versioned, reproducible per-alert reports.
164-    12	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
165-    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
--
224-    72	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
225-    73	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
226-    74	              spec). Runs before that are PROVISIONAL.
227-    75	            JOB IDENTITY [N2]: logical job ID = (event, channel, profile release,
228-    76	              window) — stable. Each execution is a RUN REVISION keyed by the input
229-    77	              snapshot hash; horizon advancement or same-horizon data corrections
230-    78	              produce a new revision of the SAME job, which supersedes prior
231-    79	              revisions (supersession recorded, old revisions kept).
232:    80	            JOB STATES [N8] — one enum: transient {WAITING_DATA, RUNNING};
233-    81	              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
234-    82	              FAILED = dead-letter after retry≤N.
235-    83	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
236-    84	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
237-    85	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
238-    86	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
239-    87	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
240-    88	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
--
249-    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
250-    98	            normalization resting at its non-negative lower boundary is the EXPECTED
251-    99	            null outcome and routes to the UL path, not FAILED.
252-   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
253-   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
254-   102	            carries: data horizon, input checksums, manifest version, job state
255-   103	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
256-   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
257:   105	            manifests+hashes, raw outputs)  [F15]
258-   106	```
259-   107	
260:   108	## 5. Identity, time, and schemas [F9]
261-   109	
262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
264-   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
266:   114	  and the filter/policy version that admitted it [F9].
267-   115	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
268:   116	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
269-   117	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
270-   118	  M1a schema doc), or (b) the admitting classification changes category.  Logical
271-   119	  job ID and run revisions per §4 [N2].
272-   120	- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
273-   121	  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
274-   122	  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
275-   123	  dead-lettered — never silently dropped, never scheduled.
276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
--
307-   155	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
308-   156	  file and a container recipe. Reused code from LAT_Localization_Systematics is
309-   157	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
310-   158	  the source project is not a git repo.
311-   159	
312-   160	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
313-   161	
314-   162	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
315:   163	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
316-   164	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
317-   165	  set (real Rubin packets incl. null-field ones), a durable job queue, and baseline
318-   166	  observability (structured logs + per-state job metrics). Exit: schema validation
319-   167	  suite green; mirror sync idempotence test; **end-to-end vertical slice on a
320-   168	  recorded fixture** — fixture → AlertEvent → scheduled job under a fake clock →
321-   169	  stub analysis → schema-valid report JSON — plus a queue kill/restart test with no
322:   170	  job loss [F14,N5].
323-   171	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
324-   172	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
325-   173	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
326-   174	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
327-   175	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
328-   176	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
329-   177	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
330-   178	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
--
332-   180	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
333-   181	  bound), and the diagnostic tolerances for the Xing quadruplet.
334-   182	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
335-   183	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
336-   184	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
337-   185	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
338-   186	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; **all
339-   187	  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
340:   188	  rendered [N8]; trials ledger shown; one command regenerates any report
341-   189	  byte-identically from its manifest+hashes.
342-   190	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
343-   191	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
344-   192	  until the count is met); zero event loss vs broker replay cross-check; consumer
345-   193	  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
346-   194	  episode logic exercised by **deterministic replay of a recorded re-brightening
347-   195	  fixture** (not a chance live one); all events persisted locally.
348-   196	- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
--
356-   204	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
357-   205	  sign-off recorded.
358-   206	
359-   207	## 10. Audit-response map (run 1 → v2)
360-   208	
361-   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
362-   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
363-   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
364:   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
365-   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
366:   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
367-   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
368-   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
369-   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
370:   218	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
371-   219	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
372:   220	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
373-   221	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
374:   222	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
375:   223	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
376-   224	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
377-   225	
378-   226	## 11. Risks (unchanged from v1 where still true)
379-   227	
380-   228	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
381-   229	early in LSST ops; latency expectation management (report states its data horizon);
382-   230	SOURCE-vs-Extended class choice justified by injections in M2b.
383-
384-exec
385:/bin/zsh -lc "rg -n '"'^#|''^##|''^###|''^'"\\| (F1|F9|F14|F15|N[0-9]+)|"'^VERDICT|blocking|Partial|PARTIAL|UNRESOLVED|Resolved|RESOLVED'"' audits/M0_design/run2/codex_findings.md | tail -n 240" in /Users/salim/Desktop/Projects/RubinLAT
386- succeeded in 0ms:
387-14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
388-31:notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
389-53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
390-80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
391-118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
392-123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
393-131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
--
401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
402-886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
411-895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
414:898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
415:899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
417-902:### New findings
418-917:VERDICT: FAIL (blocking findings: 11)
419-920:### Per-finding resolution
420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
421-925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
430-934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
433:937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
434:938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
436-941:### New findings
437-956:VERDICT: FAIL (blocking findings: 11)
438-
439-exec
440-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '875,960p'" in /Users/salim/Desktop/Projects/RubinLAT
441- succeeded in 0ms:
442-   875	Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
--
452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
453-   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
454-   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
455-   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
456-   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
457-   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
462-   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
465:   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
466:   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
468-   901	
469-   902	### New findings
470-   903	
471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
472-   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
473-   906	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
474-   907	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
475-   908	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
476-   909	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
477:   910	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
478:   911	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
479-   912	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
480-   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
481-   914	
482-   915	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
483-   916	
484-   917	VERDICT: FAIL (blocking findings: 11)
485-   918	tokens used
486-   919	179,890
--
491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
492-   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
496-   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
501-   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
504:   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
505:   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
507-   940	
508-   941	### New findings
509-   942	
510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
511-   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
512-   945	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
513-   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
514-   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
515-   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
516:   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
517:   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
518-   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
519-   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
520-   953	
521-   954	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
522-   955	
523-   956	VERDICT: FAIL (blocking findings: 11)
524-
525-exec
526:/bin/zsh -lc "rg -n '"'^([0-9]+'"\\.)? ?\\*\\*F(1|9|14|15)|F14|F15|capacity|backpressure|vertical slice|durable queue|observability' audits/M0_design/run1/codex_findings.md | tail -n 120" in /Users/salim/Desktop/Projects/RubinLAT
527- succeeded in 0ms:
528:1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
529-1005:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
530:1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
531-1056:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
532-
533-exec
534-/bin/zsh -lc "nl -ba audits/M0_design/run3/audit_prompt.txt && shasum -a 256 audits/M0_design/run3/MANIFEST.md audits/M0_design/run3/audit_prompt.txt && stat -f '%N %z bytes %Sm' audits/M0_design/run3/*" in /Users/salim/Desktop/Projects/RubinLAT
535- succeeded in 0ms:
536-     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
537:     2	TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
538-     3	OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
539-4ba4e393576e4f1470e49da1337343bc7c3f47b4fb6644111c14488af94c11e1  audits/M0_design/run3/MANIFEST.md
540-51758cab739591b9d7e1e742c9f0446e38c9b897ec00918663e0d9f657810722  audits/M0_design/run3/audit_prompt.txt
541-audits/M0_design/run3/KNOWN_LIMITS.md 1002 bytes Jul 17 11:42:42 2026
542-audits/M0_design/run3/MANIFEST.md 938 bytes Jul 17 11:42:42 2026
543-audits/M0_design/run3/SPEC.md 653 bytes Jul 17 11:42:42 2026
544-audits/M0_design/run3/audit_prompt.txt 1064 bytes Jul 17 11:42:42 2026
545-audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026
--
556-   996	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
557-   997	
558-   998	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
559-   999	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
560-  1000	
561-  1001	13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
562-  1002	    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.
563-  1003	
564:  1004	14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
565-  1005	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
566-  1006	
567-  1007	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
568-  1008	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
569-  1009	
570-  1010	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
571-  1011	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
572-  1012	
--
584-  1047	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
585-  1048	
586-  1049	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
587-  1050	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
588-  1051	
589-  1052	13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
590-  1053	    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.
591-  1054	
592:  1055	14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
593-  1056	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
594-  1057	
595-  1058	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
596-  1059	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
597-  1060	
598-  1061	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
599-  1062	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
600-  1063	
601-  1064	VERDICT: FAIL (blocking findings: 15)
602-
603-codex
604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
605-exec
606:/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
607- succeeded in 0ms:
608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
609-     2	
610-     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
611-     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
612-     5	**A&A 709, A229 (2026)**, arXiv:2605.29909. Received 2025-12-12, accepted 2026-03-07.
613-     6	Extraction made from the arXiv HTML full text (LaTeXML rendering, generated 2026-05-28). Quotes are verbatim from that HTML; **section numbers are given instead of page numbers** (the HTML rendering carries no journal pagination).
614-     7	
--
876-PROJECT_BRIEF.md:76:              window) — stable. Each execution is a RUN REVISION keyed by the input
877-PROJECT_BRIEF.md:81:              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
878-PROJECT_BRIEF.md:82:              FAILED = dead-letter after retry≤N.
879-PROJECT_BRIEF.md:83:            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
880-PROJECT_BRIEF.md:88:              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
881-PROJECT_BRIEF.md:90:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
882-PROJECT_BRIEF.md:103:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
883-PROJECT_BRIEF.md:115:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
884:PROJECT_BRIEF.md:116:  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
885-PROJECT_BRIEF.md:119:  job ID and run revisions per §4 [N2].
886-PROJECT_BRIEF.md:121:  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
887-PROJECT_BRIEF.md:123:  dead-lettered — never silently dropped, never scheduled.
888-PROJECT_BRIEF.md:133:  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
889-PROJECT_BRIEF.md:140:the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
890-PROJECT_BRIEF.md:173:  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
891-PROJECT_BRIEF.md:187:  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
892-PROJECT_BRIEF.md:198:  after its run conditions become true; FINAL report ≤ 24 h after the finality
893-PROJECT_BRIEF.md:201:  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; monitoring
894-PROJECT_BRIEF.md:216:Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
895-PROJECT_BRIEF.md:217:§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
896:PROJECT_BRIEF.md:220:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
897:PROJECT_BRIEF.md:223:bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
898-
899-web search: 
900-web search: site:fermi.gsfc.nasa.gov/ssc 72 hours LAT data latency maximum ...
901-exec
902-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '275,355p'" in /Users/salim/Desktop/Projects/RubinLAT
903- succeeded in 0ms:
904-   275	   148	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
905-   276	   149	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
--
922-   293	   166	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
923-   294	   167	  sign-off recorded.
924-   295	   168	
925-   296	   169	## 10. Audit-response map (run 1 → v2)
926-   297	   170	
927-   298	   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
928-   299	   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
929-   300	   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
930:   301	   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
931-   302	   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
933-   304	   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
934-   305	   178	
935-   306	   179	## 11. Risks (unchanged from v1 where still true)
936-   307	   180	
937-   308	   181	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
938-   309	   182	early in LSST ops; latency expectation management (report states its data horizon);
939-   310	   183	SOURCE-vs-Extended class choice justified by injections in M2b.
940-   311	     1	# Audit protocol — Codex gate on every milestone (v2)
--
1002--Facts in the brief were researched 2026-07-17 with sources cited inline.
1003-+# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
1004-+
1005-+> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
1006-+
1007-+Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
1008-+milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
1009-+audit runs 1 (15 blocking) and 2 (11 blocking).
1010:+Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
1011-+new findings (N1-N10) in substance; is anything newly broken; is the design now fit
1012-+to start M1a? Design-stage PASS standard: deferred implementation details are
1013-+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
1014-PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
1015-PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
1016-PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
1017-audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
1018-audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
1020:audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
1022-
1023-codex
1024-Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
1026-exec
1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
1028- succeeded in 0ms:
--
1045-   191	    64	```
1046-   192	    65	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
1047-   193	    66	scheduler/  AlertEvent → per-window LATJobs. A job for window W fires only when:
1048-   194	    67	              (a) wall-clock > W_end + latency_margin, AND
1049-   195	    68	              (b) local FT1 horizon (last event MET in mirror) ≥ W_end, AND
1050-   196	    69	              (c) quality-filtered GTI/exposure at seed position in W > 0
1051-   197	    70	                  (else state=NO_EXPOSURE, reported as such)  [F1]
1052-   198	    71	            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
1053:   199	    72	              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
1054-   200	    73	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
1055-   201	    74	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
1056-   202	    75	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
1057-   203	    76	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
1058-   204	    77	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
1059-   205	    78	              PROFILE_GRB: unbinned, short windows; hybrid localizer
1060-   206	    79	                (finding map → gtfindsrc behind the stability gate)
1061-   207	    80	              PROFILE_SN:  binned, long windows, fermipy-style (SN 2017egm-paper-like;
--
1064-   210	    83	            "detection" must beat the known-source hypothesis  [F3]
1065-   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
1066-   212	    85	            state=FAILED, never a silent UL  [F10]
1067-   213	    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
1068-   214	    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
1069-   215	    88	            carries: data horizon, input checksums, manifest version, job state
1070-   216	    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
1071-   217	    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
1072:   218	    91	            manifests+hashes, raw outputs)  [F15]
1073-   219	    92	```
1074-   220	    93	
1075:   221	    94	## 5. Identity, time, and schemas [F9]
1076-   222	    95	
1077-   223	    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
1078-   224	    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
1079-   225	    98	  every derived time names its scale.
1080-   226	    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
1081-   227	   100	  re-brightening or classification revision, so dedup never suppresses new activity.
1082-   228	   101	  Job key = (event, channel, profile version, window, data horizon) → idempotent reruns.
1083-   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
--
1113-   259	   132	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
1114-   260	   133	  file and a container recipe. Reused code from LAT_Localization_Systematics is
1115-   261	   134	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
1116-   262	   135	  the source project is not a git repo.
1117-   263	   136	
1118-   264	   137	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
1119-   265	   138	
1120-   266	   139	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
1121:   267	   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
1122-   268	   141	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
1123-   269	   142	  set (real Rubin packets incl. null-field ones). Exit: schema validation suite green;
1124-   270	   143	  mirror sync idempotence test; fixture round-trip test.
1125-   271	   144	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
1126-   272	   145	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
1127-   273	   146	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
1128-   274	   147	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
1129-   275	   148	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
--
1242-collab: Wait
1243-collab: Wait
1244-codex
1245-All seven SHA256 values in `MANIFEST.md` match the audited files.
1246-
1247-| Run-2 item | Status | Substantive assessment |
1248-|---|---|---|
1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1250:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1251:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1254-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1259:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1263-
1264-### NEW findings
1265-
1266-1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1267:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1268-
1269-VERDICT: FAIL (blocking findings: 1)
1270-tokens used
1271-108,690
1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
1273-
1274-| Run-2 item | Status | Substantive assessment |
1275-|---|---|---|
1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1277:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1278:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1279:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1281-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1286:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1290-
1291-### NEW findings
1292-
1293-1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1294:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1295-
1296-VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc "sed -n '870,956p' audits/M0_design/run2/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
web search: 
web search: site:fermi.gsfc.nasa.gov LAT data latency 72 hours public data availability ...
collab: Wait
codex
The revision is materially better: most original technical findings are substantively addressed or explicitly staged. It still cannot pass, however, because four original blockers remain and the new lifecycle/acceptance rules introduce several direct contradictions—most notably an impossible `FINAL` timing SLO and an audit bundle that is simultaneously declared immutable and expected to be modified for reruns.
Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
  ✓ Read all required M0 v2, run-1, and archived v1 documents
  ✓ Reassess F1–F16 for substantive resolution
  ✓ Audit new v2 content and exit-criteria testability
  ✓ Reconcile evidence and issue final verdict
codex
### Per-finding resolution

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
tokens used
179,890
### Per-finding resolution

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

exec
/bin/zsh -lc "sed -n '1000,1080p' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
-Audit question: is the design sound, are the constraints correctly stated, what is
-missing or wrong before implementation starts (M1)?
-Facts in the brief were researched 2026-07-17 with sources cited inline.
+# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
+
+> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
+
+Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
+milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
+audit runs 1 (15 blocking) and 2 (11 blocking).
+Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
+new findings (N1-N10) in substance; is anything newly broken; is the design now fit
+to start M1a? Design-stage PASS standard: deferred implementation details are
+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT

codex
Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
exec
/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   175	    48	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
   176	    49	regression spec in `notes/sn2017egm_regression_target.md`.
   177	    50	No published automated optical-survey→LAT seeded pipeline found (niche open).
   178	    51	
   179	    52	## 3. Science channels — reference epochs differ [F2]
   180	    53	
   181	    54	| | Channel A: SN-like | Channel B: GRB-like / orphan |
   182	    55	|---|---|---|
   183	    56	| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
   184	    57	| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
   185	    58	| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
   186	    59	| Multiplet search | optional, long windows | core deliverable, short windows |
   187	    60	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
   188	    61	
   189	    62	## 4. Architecture
   190	    63	
   191	    64	```
   192	    65	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
   193	    66	scheduler/  AlertEvent → per-window LATJobs. A job for window W fires only when:
   194	    67	              (a) wall-clock > W_end + latency_margin, AND
   195	    68	              (b) local FT1 horizon (last event MET in mirror) ≥ W_end, AND
   196	    69	              (c) quality-filtered GTI/exposure at seed position in W > 0
   197	    70	                  (else state=NO_EXPOSURE, reported as such)  [F1]
   198	    71	            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
   199	    72	              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
   200	    73	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
   201	    74	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
   202	    75	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
   203	    76	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
   204	    77	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   205	    78	              PROFILE_GRB: unbinned, short windows; hybrid localizer
   206	    79	                (finding map → gtfindsrc behind the stability gate)
   207	    80	              PROFILE_SN:  binned, long windows, fermipy-style (SN 2017egm-paper-like;
   208	    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
   209	    82	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   210	    83	            "detection" must beat the known-source hypothesis  [F3]
   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
   212	    85	            state=FAILED, never a silent UL  [F10]
   213	    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   214	    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   215	    88	            carries: data horizon, input checksums, manifest version, job state
   216	    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
   217	    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
   218	    91	            manifests+hashes, raw outputs)  [F15]
   219	    92	```
   220	    93	
   221	    94	## 5. Identity, time, and schemas [F9]
   222	    95	
   223	    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   224	    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   225	    98	  every derived time names its scale.
   226	    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on

exec
/bin/zsh -lc "sed -n '1081,1160p' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   227	   100	  re-brightening or classification revision, so dedup never suppresses new activity.
   228	   101	  Job key = (event, channel, profile version, window, data horizon) → idempotent reruns.
   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
   230	   103	  `code/schemas/`, frozen per release; unknown/absent packet fields are legal [F7].
   231	   104	
   232	   105	## 6. Detection gates — two, not one [F4]
   233	   106	
   234	   107	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   235	   108	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   236	   109	- **Science gate** (external): post-trials significance given the channel's search
   237	   110	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   238	   111	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   239	   112	  **human review** — required before any GCN-style text is emitted.
   240	   113	
   241	   114	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   242	   115	
   243	   116	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   244	   117	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   245	   118	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   246	   119	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   247	   120	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   248	   121	on the FAR curve, held-out control fields, and injection–recovery per event-class
   249	   122	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   250	   123	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   251	   124	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   252	   125	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   253	   126	
   254	   127	## 8. Reproducibility & environment [F11,F16]
   255	   128	
   256	   129	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   257	   130	  only from immutable snapshots referenced by hash.
   258	   131	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   259	   132	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   260	   133	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   261	   134	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   262	   135	  the source project is not a git repo.
   263	   136	
   264	   137	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   265	   138	
   266	   139	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   267	   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   268	   141	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   269	   142	  set (real Rubin packets incl. null-field ones). Exit: schema validation suite green;
   270	   143	  mirror sync idempotence test; fixture round-trip test.
   271	   144	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   272	   145	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   273	   146	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   274	   147	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   275	   148	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   276	   149	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   277	   150	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on the design.
   278	   151	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched

collab: Wait
exec
/bin/zsh -lc "nl -ba notes/archive/PROJECT_BRIEF_v1.md | sed -n '1,140p'; nl -ba audits/M0_design/run3/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
     2	
     3	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
     4	
     5	**Started:** 2026-07-17, from a Slack thread (Vikas Chand ↔ Eric Burns).
     6	**Goal:** any interesting Rubin/LSST alert (SN-like flagged by Ashley, or GRB-like/orphan-afterglow fast transient) automatically triggers a seeded Fermi-LAT search — (a) TS map + likelihood/upper limit at the alert position, (b) photon triplet/multiplet search for sub-threshold GRB-like signals — and produces a per-alert report.
     7	**Science hooks:** the LAT detection of SLSN SN 2017egm (Fermi-LAT Collab., A&A 709, A229, 2026; arXiv:2605.29909 — TS=26–33 at 50–160 d post-explosion; earlier claim Li et al., arXiv:2407.05968); orphan-afterglow geometry (off-axis OA peaks near-simultaneous in optical and LAT above ν_m).
     8	**People:** Vikas (LAT side), Eric Burns, Ashley (SN flagging).
     9	**Audit protocol:** every milestone gated by a Codex CLI audit — see `AUDIT_PROTOCOL.md`. No milestone is "done" until its audit findings are resolved.
    10	
    11	---
    12	
    13	## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
    14	
    15	- **Rubin alert stream** live since 2026-02-24 (~800k alerts first night); the 10-yr LSST began 2026-06-30; up to ~7M alerts/night at full cadence, emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io). Alerts are fully public, no proprietary period.
    16	- **Alert packet** carries: diaSource position (ra/dec + errors), band, midpointMjdTai, psfFlux, the **previous 12 months of diaSource+forced photometry** (lightcurve ships in-packet), and cutouts (dmtn-092.lsst.io).
    17	- **Brokers** (7 full-stream). Most useful to us:
    18	  - **Lasair** — server-side SQL filters; Sherlock context classes incl. **"Orphan"** (no catalogued host) → natural GRB-like/orphan-afterglow hook; **watchmaps** (MOC regions — could ingest LAT/GW regions); Kafka push of saved filters (`lasair-lsst-kafka_pub.lsst.ac.uk:9092`, topic `lasair_<user><filter>`); REST token = 100 calls/hr default (lasair-lsst.readthedocs.io).
    19	  - **Fink** — LSST REST (`api.lsst.fink-portal.org`) + Kafka livestream with topic-per-filter (e.g. `fink_sn_near_galaxy_candidate_lsst`), `fink-client` python, 7-day replayable queue (doc.lsst.fink-broker.org).
    20	  - **ALeRCE** — simplest REST + classifier probabilities (stamp: SN/AGN/VS/asteroid/bogus; lightcurve taxonomy), `pip install alerce` (alerce.readthedocs.io).
    21	- **LAT data latency floor:** downlink 6–7×/day (~3 h on-board); **practice ~12 h** to FSSC (Cicerone/Operations); LTF runs at **~8 h** post-trigger (2FLGC, arXiv:1906.11403). ⇒ "immediate" = a job that fires **T_alert + ~12 h**, with a data-coverage check (FT2) and retry.
    22	- **Data access:** LATDataQuery CGI / astroquery.fermi (poll ≈1 min); **weekly FT1/FT2 files regenerated after every delivery — FSSC recommends these for repeated queries** (fermi.gsfc.nasa.gov/ssc/data/access/). No documented rate limit, but be polite: weekly-file mirror for the scheduler, CGI for one-offs.
    23	

exec
/bin/zsh -lc "sed -n '1161,1244p' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    24	## 2. Prior art we adapt (not reinvent)
    25	
    26	- **Seeded fixed-position TS + UL:** LAT GW-counterpart pipeline (per-pixel likelihood in the 90% region, adaptive time windows; arXiv:1606.04901) and the IceCube realtime follow-up (arXiv:2401.06666). Ours is simpler: point-source seed at an arcsecond-accurate optical position.
    27	- **Excess monitoring:** FAVA (photometric, weekly, 2 bands; fermi.gsfc.nasa.gov/ssc/data/access/lat/FAVA/About.html).
    28	- **Triplet/multiplet searches (exist!):** `gamma_transients` (Galaxies 11, 88, 2023; GitHub annanayjaitly/gamma_transients, `--multi_N 3`); Xing et al. FRB 20240114A seeded quadruplet, Li–Ma 6.1σ (arXiv:2411.06996); Akerlof matched-filter few-photon searches (arXiv:1010.1436/1010.1588; 11–19% of GRBs give multiple >100 MeV LAT photons); DBSCAN photon clustering (Tramacere & Vecchio, A&A 549, A138).
    29	- **No published automated optical-survey→LAT seeded pipeline found** — the niche appears open (absence-of-evidence caveat noted).
    30	
    31	## 3. What we reuse from LAT_Localization_Systematics
    32	
    33	| Asset | Role here |
    34	|---|---|
    35	| `code/localize_validated.py` (hybrid localizer: 4FGL-DR4 + N(1.0,0.15) Galactic prior → gttsmap finding map → gtfindsrc, **TS≥25 gate, runaway guard, flags**) | The likelihood/TS-map engine, re-seeded at Rubin positions |
    36	| `lat_sigma_sys` package (validated posterior) | σ_sys-corrected region consistency when the LAT excess is localized |
    37	| Stage-2 data machinery (gtselect→gtexpmap chain, SSC query wrappers) | Data prep |
    38	| Validated-paper lessons: SOURCE-class caveat, sub-threshold instability | Triplet-module design constraints (no unconstrained gtfindsrc below TS 25 — report cluster properties + FAR instead of a refined position) |
    39	| threeML conda env (`/Users/salim/anaconda3/envs/threeML/`) | Runtime |
    40	
    41	## 4. Architecture (five modules)
    42	
    43	```
    44	ingest/     broker listeners → normalized AlertEvent
    45	            ch.A "SNe": Ashley/human list + Fink SN topics + ALeRCE P(SN)
    46	            ch.B "GRB-like": Lasair SQL (Sherlock=Orphan, fast risers) + Fink fast-transient tags
    47	scheduler/  AlertEvent → LATJob queue; fire at T_alert+12h (configurable);
    48	            FT2 coverage check (was position in FoV in window?); retry/catch-up; dedup per diaObject
    49	latsearch/  (a) seeded unbinned likelihood: TS, flux or 95% UL, windows
    50	                [T0−1d,T0], [T0,T0+1d], [T0,T0+7d], + adaptive-exposure window (GW-pipeline style)
    51	            (b) TS map around seed (finding-map machinery from localize_validated.py)
    52	            (c) triplet/multiplet: PSF-aware clustering (K≥3) in [T0−1d, T0+3d],
    53	                FAR calibrated on background fields (Akerlof-style), Li–Ma reported
    54	            (d) if TS≥25: localize with the full hybrid + σ_sys check of seed-in-region
    55	report/     per-alert HTML+PDF: lightcurve (from packet), TS map, photon table w/ probs,
    56	            UL-vs-window, multiplet candidates + FAR, verdict block; GCN-draft snippet if TS≥25
    57	audit/      codex gate: bundle → codex exec → findings → fix loop (AUDIT_PROTOCOL.md)
    58	```
    59	
    60	## 5. Milestones (each ends with a Codex audit gate)
    61	
    62	- **M0 — this design brief.** Audit: is the design sound/complete; are the constraints right?
    63	- **M1 — archival engine core.** Seeded likelihood + TS map as a clean CLI (`rubinlat-search RA DEC T0 [--windows ...]`). **Regression targets:** SN 2017egm must return TS≈26–33 in the 50–160 d window (A&A 2026); GRB 090902B must return TS≫1000. Unit: UL path on an empty field.
    64	- **M2 — triplet module (archival).** Reproduce a published seeded multiplet as cross-check (Xing+24 FRB quadruplet); FAR calibration on ≥100 blank fields; trials accounting written down.
    65	- **M3 — report generator.** One command → full report from M1+M2 outputs on the archival targets.
    66	- **M4 — broker ingest (live).** Lasair filter + Kafka consumer, Fink topic consumer, ALeRCE enrichment; needs user-registered credentials. Shadow mode: log AlertEvents, no LAT jobs.
    67	- **M5 — scheduler + end-to-end shadow run.** Live alerts → queued jobs → reports on a low-rate filter; measure latencies.
    68	- **M6 — ops hardening + docs + handoff** (Eric/Ashley onboarding, deployment choice).
    69	
    70	## 6. Risks / open questions
    71	
    72	1. **Alert-rate control:** at 10^6–10^7 alerts/night, the LAT job budget is set entirely by filter tightness. Start with O(1–10) alerts/night filters (Ashley's SN list; Lasair Orphan+fast-riser with strict cuts).
    73	2. **Trials factor** for triplets across many seeds/windows — must be designed in from M2, not patched later.
    74	3. **SOURCE-class only** via SSC LATDataQuery (validated-paper lesson) — sub-threshold SNe might benefit from TRANSIENT-class; defer to v2.
    75	4. **"Immediate" expectation management:** hard floor ~8–12 h from LAT data latency; the report should state the data horizon it used.
    76	5. Sherlock/ALeRCE classifier reliability early in LSST operations (classifiers still being recalibrated for Rubin data).
    77	
    78	## 7. Layout
    79	
    80	```
    81	RubinLAT/
    82	  PROJECT_BRIEF.md      (this file)
    83	  AUDIT_PROTOCOL.md     (codex gate mechanics)
    84	  code/                 (modules per §4)
    85	  data/                 (archival test data, FT1/FT2 caches)
    86	  notes/                (design notes, long derivations)
    87	  reports/              (generated per-alert reports)
    88	  audits/               (codex audit bundles + findings, M0..M6)
    89	```
     1	# M0 run-3 manifest (2026-07-17 11:42 CDT)
     2	
     3	Audited files (SHA256):
     4	9a841e75aface4f826d4a9a5bc241e28798a649c2bb62adeaf829af030116bcb  PROJECT_BRIEF.md
     5	0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
     6	4d93eba886df3284bac9654eb5015fc9cc8c31611eae2b4f7812e9163384b1a1  audits/M0_design/run3/SPEC.md
     7	03e4c5f3022c21a34673226650b66d0f74227d847a20daf2ae8474bb85d49619  audits/M0_design/run3/KNOWN_LIMITS.md
     8	22ce3524244bcee370204e926fd365b53d437455e2acfad69f57f450d981118b  notes/archive/PROJECT_BRIEF_v1.md
     9	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
    10	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
    11	
    12	Rerun command: see AUDIT_PROTOCOL.md v3 'Running the audit'; prompt stored as run3/audit_prompt.txt
    13	Environment: doc-only audit, no data inputs; codex gpt-5.6-sol @ ultra (from run headers)

collab: Wait
collab: Wait
collab: Wait
codex

exec
/bin/zsh -lc "rg -n -C 5 'Message Type|FINAL_ANSWER|identity|collision|supersed|revision' audits/M0_design/run3/codex_findings.md | sed -n '1,500p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
89-     7	3. Explosion-time estimator: approach specified, algorithm deferred to M1b design.
90-     8	4. Episode-rule constants (G=30 d, T_enrich=24 h) and latency margin are initial
91-     9	   defaults, frozen in the M1a schema doc and tunable before M4-entry threshold
92-    10	   freezing.
93-    11	5. Trials-ledger formalization arrives with M2a pre-registration.
94:    12	6. The v2->v3 revision was again written by the assistant that wrote v1/v2 — check
95:    13	   substance over wording, especially the finality watermark (N1), job-revision
96:    14	   identity (N2), and the M4/M5 sampling fixes (N5).
97-    15	7. SPEC/MANIFEST/immutable-run-dir mechanics are NEW in protocol v3 — this run 3 is
98-    16	   their first use; run1/run2 dirs were restructured retroactively (original findings
99-    17	   files preserved unmodified).
100-     1	# Audit protocol — Codex gate on every milestone (v3)
101-     2	
--
225-    73	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
226-    74	              spec). Runs before that are PROVISIONAL.
227-    75	            JOB IDENTITY [N2]: logical job ID = (event, channel, profile release,
228-    76	              window) — stable. Each execution is a RUN REVISION keyed by the input
229-    77	              snapshot hash; horizon advancement or same-horizon data corrections
230:    78	              produce a new revision of the SAME job, which supersedes prior
231:    79	              revisions (supersession recorded, old revisions kept).
232-    80	            JOB STATES [N8] — one enum: transient {WAITING_DATA, RUNNING};
233-    81	              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
234-    82	              FAILED = dead-letter after retry≤N.
235-    83	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
236-    84	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
--
260-   108	## 5. Identity, time, and schemas [F9]
261-   109	
262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
264-   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
265:   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
266-   114	  and the filter/policy version that admitted it [F9].
267-   115	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
268-   116	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
269-   117	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
270-   118	  M1a schema doc), or (b) the admitting classification changes category.  Logical
271:   119	  job ID and run revisions per §4 [N2].
272-   120	- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
273-   121	  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
274-   122	  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
275-   123	  dead-lettered — never silently dropped, never scheduled.
276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
--
360-   208	
361-   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
362-   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
363-   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
364-   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
365:   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
366-   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
367-   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
368-   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
369:   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
370-   218	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
371-   219	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
372-   220	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
373-   221	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
374-   222	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
--
382-   230	SOURCE-vs-Extended class choice justified by injections in M2b.
383-
384-exec
385-/bin/zsh -lc "rg -n '"'^#|''^##|''^###|''^'"\\| (F1|F9|F14|F15|N[0-9]+)|"'^VERDICT|blocking|Partial|PARTIAL|UNRESOLVED|Resolved|RESOLVED'"' audits/M0_design/run2/codex_findings.md | tail -n 240" in /Users/salim/Desktop/Projects/RubinLAT
386- succeeded in 0ms:
387:14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
388:31:notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
389-53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
390-80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
391-118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
392-123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
393-131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
394-147:    20	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
395-361:     5	   topics in our notes may be stale. Resolved for real in M4.
396:375:     1	# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
397-521:  1013	VERDICT: FAIL (blocking findings: 15)
398-572:  1064	VERDICT: FAIL (blocking findings: 15)
399-583:## No commits yet on main
400-881:### Per-finding resolution
401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
402:886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
411:895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
414-898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
415-899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
417-902:### New findings
418-917:VERDICT: FAIL (blocking findings: 11)
419-920:### Per-finding resolution
420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
421:925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
430:934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
433-937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
434-938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
--
448-   881	### Per-finding resolution
449-   882	
450-   883	| Finding | Status | Why |
451-   884	|---|---|---|
452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
453:   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
454-   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
455-   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
456-   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
457-   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
462:   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
465-   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
466-   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
468-   901	
469-   902	### New findings
470-   903	
471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
472:   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
473-   906	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
474:   907	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
475-   908	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
476-   909	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
477-   910	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
478-   911	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
479-   912	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
--
487-   920	### Per-finding resolution
488-   921	
489-   922	| Finding | Status | Why |
490-   923	|---|---|---|
491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
492:   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
496-   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
501:   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
504-   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
505-   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
507-   940	
508-   941	### New findings
509-   942	
510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
511:   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
512-   945	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
513:   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
514-   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
515-   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
516-   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
517-   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
518-   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
--
545-audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026
546-
547-exec
548-/bin/zsh -lc "nl -ba audits/M0_design/run1/codex_findings.md | sed -n '990,1016p'; nl -ba audits/M0_design/run1/codex_findings.md | sed -n '1040,1064p'" in /Users/salim/Desktop/Projects/RubinLAT
549- succeeded in 0ms:
550:   990	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
551-   991	
552-   992	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
553-   993	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
554-   994	
555:   995	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
556-   996	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
557-   997	
558-   998	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
559-   999	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
560-  1000	
--
572-  1012	
573-  1013	VERDICT: FAIL (blocking findings: 15)
574-  1014	tokens used
575-  1015	197,310
576-  1016	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
577:  1040	9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
578:  1041	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
579-  1042	
580-  1043	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
581-  1044	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
582-  1045	
583:  1046	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
584-  1047	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
585-  1048	
586-  1049	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
587-  1050	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
588-  1051	
--
601-  1064	VERDICT: FAIL (blocking findings: 15)
602-
603-codex
604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
605-exec
606:/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
607- succeeded in 0ms:
608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
609-     2	
610-     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
611-     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
--
880-PROJECT_BRIEF.md:88:              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
881-PROJECT_BRIEF.md:90:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
882-PROJECT_BRIEF.md:103:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
883-PROJECT_BRIEF.md:115:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
884-PROJECT_BRIEF.md:116:  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
885:PROJECT_BRIEF.md:119:  job ID and run revisions per §4 [N2].
886-PROJECT_BRIEF.md:121:  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
887-PROJECT_BRIEF.md:123:  dead-lettered — never silently dropped, never scheduled.
888-PROJECT_BRIEF.md:133:  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
889-PROJECT_BRIEF.md:140:the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
890-PROJECT_BRIEF.md:173:  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
891-PROJECT_BRIEF.md:187:  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
892-PROJECT_BRIEF.md:198:  after its run conditions become true; FINAL report ≤ 24 h after the finality
893-PROJECT_BRIEF.md:201:  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; monitoring
894-PROJECT_BRIEF.md:216:Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
895:PROJECT_BRIEF.md:217:§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
896-PROJECT_BRIEF.md:220:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
897-PROJECT_BRIEF.md:223:bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
898-
899-web search: 
900-web search: site:fermi.gsfc.nasa.gov/ssc 72 hours LAT data latency maximum ...
--
925-   296	   169	## 10. Audit-response map (run 1 → v2)
926-   297	   170	
927-   298	   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
928-   299	   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
929-   300	   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
930:   301	   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
931-   302	   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
932-   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
933-   304	   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
934-   305	   178	
935-   306	   179	## 11. Risks (unchanged from v1 where still true)
--
1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
1020-audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
1022-
1023-codex
1024:Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
1026-exec
1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
1028- succeeded in 0ms:
1029-   175	    48	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
--
1076-   222	    95	
1077-   223	    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
1078-   224	    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
1079-   225	    98	  every derived time names its scale.
1080-   226	    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
1081:   227	   100	  re-brightening or classification revision, so dedup never suppresses new activity.
1082-   228	   101	  Job key = (event, channel, profile version, window, data horizon) → idempotent reruns.
1083-   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
1084-   230	   103	  `code/schemas/`, frozen per release; unknown/absent packet fields are legal [F7].
1085-   231	   104	
1086-   232	   105	## 6. Detection gates — two, not one [F4]
--
1133-
1134-collab: Wait
1135-exec
1136-/bin/zsh -lc "nl -ba notes/archive/PROJECT_BRIEF_v1.md | sed -n '1,140p'; nl -ba audits/M0_design/run3/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
1137- succeeded in 0ms:
1138:     1	# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
1139-     2	
1140-     3	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
1141-     4	
1142-     5	**Started:** 2026-07-17, from a Slack thread (Vikas Chand ↔ Eric Burns).
1143-     6	**Goal:** any interesting Rubin/LSST alert (SN-like flagged by Ashley, or GRB-like/orphan-afterglow fast transient) automatically triggers a seeded Fermi-LAT search — (a) TS map + likelihood/upper limit at the alert position, (b) photon triplet/multiplet search for sub-threshold GRB-like signals — and produces a per-alert report.
--
1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1250-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1251-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1252-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1254:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1259-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
--
1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1263-
1264-### NEW findings
1265-
1266:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1267:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1268-
1269-VERDICT: FAIL (blocking findings: 1)
1270-tokens used
1271-108,690
1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
--
1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
1277-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
1278-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
1279-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
1281:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
1286-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
--
1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
1290-
1291-### NEW findings
1292-
1293:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
1294:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
1295-
1296-VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc "nl -ba PROJECT_BRIEF.md | sed -n '65,135p'; nl -ba PROJECT_BRIEF.md | sed -n '220,255p'; nl -ba AUDIT_PROTOCOL.md | sed -n '1,53p'; nl -ba audits/M0_design/run4/MANIFEST.md; nl -ba audits/M0_design/run4/audit_prompt.txt" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
    77	              1. EVENT = (diaObjectId, episodeId): ingest eligibility (§5).
    78	              2. LOGICAL JOB = (event, channel, profile release, window-spec):
    79	                 the stable handle; window-spec names the T_exp revision it
    80	                 derives from.
    81	              3. INPUT REVISION: fingerprint = SHA256 over {data-snapshot hash,
    82	                 analysis-manifest version, resolved window boundaries,
    83	                 catalog/calibration versions}. ANY input change ⇒ a new
    84	                 revision of the same logical job; later revisions supersede
    85	                 earlier ones (supersession recorded, all revisions kept).
    86	              4. ATTEMPT: unique execution id (UUID). Retries of the SAME
    87	                 revision are new attempts — they cannot collide.
    88	            ORTHOGONAL FIELDS [N8,N11]:
    89	              lifecycle (per attempt): QUEUED → RUNNING → DONE
    90	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | INCOMPLETE |
    91	                FAILED (dead-letter after retry ≤ N attempts)
    92	              finality (per revision): PROVISIONAL | FINAL (watermark above)
    93	              A report presents the (finality, outcome) of the newest
    94	              unsuperseded revision, with a superseded-revision pointer.
    95	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
    96	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
    97	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
    98	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
    99	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   100	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
   101	                (finding map → gtfindsrc behind the stability gate)
   102	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   103	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   104	                later release — r1's simplification is why the M1b TS gate is
   105	                widened  [N10]
   106	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   107	            "detection" must beat the known-source hypothesis  [F3]
   108	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   109	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   110	            normalization resting at its non-negative lower boundary is the EXPECTED
   111	            null outcome and routes to the UL path, not FAILED.
   112	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   113	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   114	            carries: data horizon, input checksums, manifest version, the revision's
   115	            finality + the attempt's outcome (all combinations of §4 renderable
   116	            [N8]), supersession pointer, trials context  [F11,F12]
   117	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
   118	            manifests+hashes, raw outputs)  [F15]
   119	```
   120	
   121	## 5. Identity, time, and schemas [F9]
   122	
   123	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   124	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   125	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
   126	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
   127	  and the filter/policy version that admitted it [F9].
   128	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
   129	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
   130	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
   131	  M1a schema doc), or (b) the admitting classification changes category with
   132	  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
   133	  Episode decisions use a single ordering authority: the locally persisted,
   134	  receipt-ordered event log per object (cross-broker ties broken by receipt order;
   135	  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
   220	  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
   221	  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; a
   222	  queue-overload drill (2× depth cap) exercises the backpressure policy [F14];
   223	  monitoring dashboards + alerting live.
   224	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   225	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   226	  sign-off recorded.
   227	
   228	## 10. Audit-response map (run 1 → v2)
   229	
   230	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   231	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   232	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   233	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   234	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   235	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   236	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   237	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   238	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   239	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   240	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   241	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   242	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   243	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   244	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   245	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   246	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
   247	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
   248	N12→header + protocol-version labels · F9→§5 ordering authority + classification
   249	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
   250	bundle: manifest-bound prompt + instantiated rerun command.
   251	
   252	## 11. Risks (unchanged from v1 where still true)
   253	
   254	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   255	early in LSST ops; latency expectation management (report states its data horizon);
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
    45	Triage findings → fix critical/major, fix-or-document minor → re-run audit
    46	(`_run2`, `_run3`, … — every findings file kept) → on PASS, mark the milestone ✅ in
    47	PROJECT_BRIEF §9 with date + run count. Disagreements with findings are logged in the
    48	bundle and arbitrated by Vikas.
    49	
    50	## Division of labor
    51	
    52	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
    53	Vikas arbitrates.
     1	# M0 run-4 manifest (2026-07-17 11:59 CDT)
     2	
     3	Audited files (SHA256):
     4	a89096e551a9a5d269d6ef879efac5c160a98d95e767b0f55e491b1bc2c574b5  PROJECT_BRIEF.md
     5	0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
     6	85272b7b62e748f28ff35438cfe13b37bc6791f32b8fa895ae5bfda8a31d9291  audits/M0_design/run4/SPEC.md
     7	ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run4/KNOWN_LIMITS.md
     8	c540794f5e6c6b2ab172835a39003162adfdc2e14728a89dcfb8a35d2f598eff  audits/M0_design/run4/audit_prompt.txt
     9	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
    10	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
    11	3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
    12	
    13	Exact rerun command (from project root):
    14	  codex exec --skip-git-repo-check --sandbox read-only "$(cat audits/M0_design/run4/audit_prompt.txt; echo; echo MANIFEST_SHA256=$(shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d\" \" -f1))" < /dev/null > audits/M0_design/run4/codex_findings.md 2>&1
    15	Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)
     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 4. Bundle: audits/M0_design/run4/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md). Read PROJECT_BRIEF.md (v4), AUDIT_PROTOCOL.md (v3), and the prior findings (audits/M0_design/run1/codex_findings.md, run2/codex_findings.md, run3/codex_findings.md).
     2	TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
     3	OUTPUT: short resolution table (N11, F9, F14, F15/N7, N8, N12), any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.

exec
/bin/zsh -lc "git diff --no-index -- audits/M0_design/run3/MANIFEST.md audits/M0_design/run4/MANIFEST.md >/dev/null 2>&1 || true; diff -u <(sed -n '1,400p' audits/M0_design/run3/codex_findings.md | sed -n '156,382p' | sed 's/"'^ *[0-9]*'"\\t//') PROJECT_BRIEF.md" in /Users/salim/Desktop/Projects/RubinLAT
 exited 2 in 4390ms:
diff: /dev/fd/11: Operation not permitted

codex
The substantive split is clear: retries now have distinct UUID attempts, but two identity inputs and one unscheduled-state path remain contradictory. I’m doing one final check of the stored rerun command itself, because the audit-mechanics finding turns on whether its quoting actually appends the manifest hash.
exec
/bin/zsh -lc "zsh -x -c 'shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d\\\" \\\" -f1'" in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
+zsh:1> cut '-d"' '"' -f1
+zsh:1> shasum -a 256 audits/M0_design/run4/MANIFEST.md
usage: cut -b list [-n] [file ...]
       cut -c list [file ...]
       cut -f list [-s] [-w | -d delim] [file ...]

exec
/bin/zsh -lc "zsh -c 'payload=\""'$(cat audits/M0_design/run4/audit_prompt.txt; echo; echo MANIFEST_SHA256=$(shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d'"\\\" \\\" -f1))\"; print -r -- \""'${payload##*$'"'\"'\\n'\"'}\"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
usage: cut -b list [-n] [file ...]
       cut -c list [file ...]
       cut -f list [-s] [-w | -d delim] [file ...]
MANIFEST_SHA256=

exec
/bin/zsh -lc "bash -x -c 'shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d\\\" \\\" -f1'" in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
+ shasum -a 256 audits/M0_design/run4/MANIFEST.md
+ cut '-d"' '"' -f1
usage: cut -b list [-n] [file ...]
       cut -c list [file ...]
       cut -f list [-s] [-w | -d delim] [file ...]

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
