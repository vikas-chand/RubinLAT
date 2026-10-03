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
   110	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   111	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   112	                later release — r1's simplification is why the M1b TS gate is
   113	                widened  [N10]
   114	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   115	            "detection" must beat the known-source hypothesis  [F3]
   116	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   117	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   118	            normalization resting at its non-negative lower boundary is the EXPECTED
   119	            null outcome and routes to the UL path, not FAILED.
   120	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   121	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   122	            carries: data horizon, input checksums, manifest version, the revision's
   123	            (finality, latest-attempt outcome, status) per §4 [N8,N11],
   124	            supersession pointer, trials context; INCOMPLETE events render as
   125	            ingest-level notices  [F11,F12]
   126	audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
   127	            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
   128	```
   129	
   130	## 5. Identity, time, and schemas [F9]
   131	
   132	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   133	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   134	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
   135	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
   136	  and the filter/policy version that admitted it [F9].
   137	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
   138	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
   139	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
   140	  M1a schema doc), or (b) the admitting classification changes category with
   141	  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
   142	  Episode decisions use a single ordering authority: the locally persisted,
   143	  receipt-ordered event log per object (cross-broker ties broken by receipt order;
   144	  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
   145	  per §4 [N2,N11].
   146	- **Minimum eligibility [N4,N11]:** an AlertEvent must carry an object identifier,
   147	  ra/dec, and an observation epoch.  Missing any → event-level ingest state
   148	  INCOMPLETE: quarantined, enrichment retried with timeout T_enrich (default
   149	  24 h), then dead-lettered — never silently dropped, never scheduled, and never
   150	  represented as a job attempt.
   151	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
   152	  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
   153	  optional [F7].
   154	
   155	## 6. Detection gates — two, not one [F4]
   156	
   157	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   158	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   159	- **Science gate** (external): post-trials significance given the channel's search
   160	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   161	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   162	  **human review** — required before any GCN-style text is emitted.
   163	
   164	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   165	
   166	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   167	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   168	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   169	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   170	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   171	on the FAR curve, held-out control fields, and injection–recovery per event-class
   172	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   173	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   174	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   175	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   176	
   177	## 8. Reproducibility & environment [F11,F16]
   178	
   179	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   180	  only from immutable snapshots referenced by hash.
   181	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   182	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   183	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   184	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   185	  the source project is not a git repo.
   186	
   187	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   188	
   189	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   190	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   191	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   192	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
   193	  cap + backpressure policy, and baseline observability (structured logs +
   194	  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
   195	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
   196	  **end-to-end vertical slice on a recorded fixture** — fixture → AlertEvent →
   197	  scheduled job under a fake clock → stub analysis → schema-valid report JSON —
   198	  plus a queue kill/restart test with no job loss, and an identity-collision test
   199	  (same-revision retry + input-change revision + supersession) [F14,N5,N11].
   200	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   201	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   202	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   203	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   204	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   205	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   206	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   207	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   208	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   209	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   210	  bound), and the diagnostic tolerances for the Xing quadruplet.
   211	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   212	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   213	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   214	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   215	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
   216	  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
   217	  finality values, an EXHAUSTED revision, a superseded-revision banner, and an
   218	  ingest-level INCOMPLETE notice** [N8,N11]; trials ledger shown; one command
   219	  regenerates any report byte-identically from its manifest+hashes.
   220	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   221	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
   222	  until the count is met); zero event loss vs broker replay cross-check; consumer
   223	  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
   224	  episode logic exercised by **deterministic replay of a recorded re-brightening
   225	  fixture** (not a chance live one); all events persisted locally.
   226	- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
   227	  14-day live soak with ≥20 completed jobs (extend until met) — job fires ≤ 30 min
   228	  after its run conditions become true; FINAL report ≤ 24 h after the finality
   229	  watermark (§4) is reached; kill/restart and 24-h-backlog drills pass;
   230	  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
   231	  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; a
   232	  queue-overload drill (2× depth cap) exercises the backpressure policy [F14];
   233	  monitoring dashboards + alerting live.
   234	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   235	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   236	  sign-off recorded.
   237	
   238	## 10. Audit-response map (run 1 → v2)
   239	
   240	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   241	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   242	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   243	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   244	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   245	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   246	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   247	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   248	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   249	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   250	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   251	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   252	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   253	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   254	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   255	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   256	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
   257	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
   258	N12→header + protocol-version labels · F9→§5 ordering authority + classification
   259	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
   260	bundle: manifest-bound prompt + instantiated rerun command.
   261	Run 4 (v5): N11 residue→§4 stable window SLOTS across T_exp revisions; fingerprint =
   262	canonical execution-input record incl. seed RA/Dec + reference epoch; INCOMPLETE
   263	moved to event-level ingest state; revision-level EXHAUSTED separated from attempt
   264	FAILED; §9-M3 fixtures updated · F15/N7→run-5 RERUN.sh (executable, hashed — no
   265	quoting ambiguity) · N12→§4 audit/ label v3, protocol run<K>/ naming.
   266	
   267	## 11. Risks (unchanged from v1 where still true)
   268	
   269	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   270	early in LSST ops; latency expectation management (report states its data horizon);
   271	SOURCE-vs-Extended class choice justified by injections in M2b.
     1	# M0 spec (verbatim from PROJECT_BRIEF v5 §9)
     2	
     3	> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
     4	
     5	Run-5 audit question: run 4 left ONE blocking finding (N11 residue) with NO new
     6	findings. v5 changes, all in §4/§5/§9-M3: window SLOTS stable across T_exp
     7	revisions; revision fingerprint = canonical execution-input record incl. seed
     8	RA/Dec + reference-epoch value; INCOMPLETE moved to event-level ingest state;
     9	revision-level EXHAUSTED separated from attempt-level FAILED; M3 golden fixtures
    10	updated accordingly; plus F15/N7 (RERUN.sh) and N12 (labels) closed.
    11	Design-stage PASS standard: deferred implementation details are acceptable when
    12	explicitly tracked in KNOWN_LIMITS or milestone exit criteria — FAIL is reserved
    13	for defects that would corrupt M1a/M1b if implementation started now.
     1	# M0 run-4 known limits (v4 brief)
     2	
     3	1. Broker contracts doc-derived until M4 registration (config-discovery + canaries).
     4	2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
     5	3. Explosion-time estimator algorithm deferred to M1b design.
     6	4. Constants (G=30 d, T_enrich=24 h, T_settle=72 h, queue depth cap value, retry N)
     7	   are defaults frozen in the M1a schema doc, tunable before M4/M5 threshold freezes.
     8	5. Trials-ledger formalization arrives with M2a.
     9	6. The classification taxonomy behind episode hysteresis is deferred to the M1a
    10	   schema doc (rule + ordering authority are specified in §5).
    11	7. Same-author revision risk: check N11's fix in substance — the four-identity model
    12	   must actually separate what run 3 said was conflated.
     1	# M0 run-5 manifest (2026-07-17 12:14 CDT)
     2	
     3	Audited files (SHA256):
     4	a551a4cad1ce5926421a039766a5fdefe8ebea953898c17e034cb567fdb331f5  PROJECT_BRIEF.md
     5	85c4adc33e2cafa86e800606b356d92e43fc1cbfa3be5a48061d307b3850379d  AUDIT_PROTOCOL.md
     6	decc7c135dc58a3dfa041436f1b9e509173d73fe9381656bbb96b32d28788f35  audits/M0_design/run5/SPEC.md
     7	ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run5/KNOWN_LIMITS.md
     8	8aecc73d7c72edc0ed17167d88b7a3e405377996e53bf64b4b43721c2e92a2be  audits/M0_design/run5/audit_prompt.txt
     9	aad30acd31b4948ef51a5e5acca76003adec18a05640affcfff475306add45d4  audits/M0_design/run5/RERUN.sh
    10	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
    11	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
    12	3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
    13	db4c3938cc42ed87caeb4c83453b2af2d1999abd80675ddc25553af4c470af49  audits/M0_design/run4/codex_findings.md
    14	
    15	Rerun: execute audits/M0_design/run5/RERUN.sh from the project root (hashed above).
    16	Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)
     1	#!/bin/zsh
     2	# Exact reproduction of M0 audit run 5. Run from the RubinLAT project root.
     3	set -e
     4	RUN=audits/M0_design/run5
     5	MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
     6	codex exec --skip-git-repo-check --sandbox read-only \
     7	  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
     8	  < /dev/null > $RUN/codex_findings.md 2>&1
     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 5. Bundle: audits/M0_design/run5/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v5), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run4/codex_findings.md.
     2	TASK: judge whether run-4's single blocking item (N11 residue: logical-job stability across T_exp revisions, fingerprint completeness incl. seed/event state, INCOMPLETE at ingest level, attempt-FAILED vs revision-EXHAUSTED) is now RESOLVED in substance, whether F15/N7 and N12 are closed, and whether v5 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
     3	OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
     1	Reading additional input from stdin...
     2	OpenAI Codex v0.144.1
     3	--------
     4	workdir: /Users/salim/Desktop/Projects/RubinLAT
     5	model: gpt-5.6-sol
     6	provider: openai
     7	approval: never
     8	sandbox: read-only
     9	reasoning effort: ultra
    10	reasoning summaries: none
    11	session id: 019f7112-8a22-77a1-a5bf-98089f78d6e7
    12	--------
    13	user
    14	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 5. Bundle: audits/M0_design/run5/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md, RERUN.sh). Read PROJECT_BRIEF.md (v5), AUDIT_PROTOCOL.md (v3), and prior findings in audits/M0_design/run1..run4/codex_findings.md.
    15	TASK: judge whether run-4's single blocking item (N11 residue: logical-job stability across T_exp revisions, fingerprint completeness incl. seed/event state, INCOMPLETE at ingest level, attempt-FAILED vs revision-EXHAUSTED) is now RESOLVED in substance, whether F15/N7 and N12 are closed, and whether v5 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
    16	OUTPUT: short resolution table, any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
    17	
    18	MANIFEST_SHA256=6faea46b74f91c0514681b924c5acd06118384fd278296d9376602bbb0547d54
    19	codex
    20	I’ll independently trace the run-4 blocker into the run-5 design, separately check F15/N7 and N12, and scan v5 for any new M1a/M1b-corrupting defect. I’ll also verify the supplied manifest hash and bundle consistency before applying the SPEC design-stage standard.
    21	exec
    22	/bin/zsh -lc "pwd && rg --files -g 'PROJECT_BRIEF.md' -g 'AUDIT_PROTOCOL.md' -g 'audits/M0_design/run*/codex_findings.md' -g 'audits/M0_design/run5/**'" in /Users/salim/Desktop/Projects/RubinLAT
    23	 succeeded in 0ms:
    24	/Users/salim/Desktop/Projects/RubinLAT
    25	AUDIT_PROTOCOL.md
    26	PROJECT_BRIEF.md
    27	audits/M0_design/run1/codex_findings.md
    28	audits/M0_design/run3/codex_findings.md
    29	audits/M0_design/run4/codex_findings.md
    30	audits/M0_design/run5/audit_prompt.txt
    31	audits/M0_design/run5/SPEC.md
    32	audits/M0_design/run5/codex_findings.md
    33	audits/M0_design/run5/MANIFEST.md
    34	audits/M0_design/run5/KNOWN_LIMITS.md
    35	audits/M0_design/run5/RERUN.sh
    36	audits/M0_design/run2/codex_findings.md
    37	
    38	exec
    39	/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4}/codex_findings.md audits/M0_design/run5/{SPEC.md,KNOWN_LIMITS.md,MANIFEST.md,RERUN.sh,codex_findings.md,audit_prompt.txt}' in /Users/salim/Desktop/Projects/RubinLAT
    40	 succeeded in 0ms:
    41	     271 PROJECT_BRIEF.md
    42	      54 AUDIT_PROTOCOL.md
    43	    1064 audits/M0_design/run1/codex_findings.md
    44	     956 audits/M0_design/run2/codex_findings.md
    45	    1296 audits/M0_design/run3/codex_findings.md
    46	    2620 audits/M0_design/run4/codex_findings.md
    47	      13 audits/M0_design/run5/SPEC.md
    48	      12 audits/M0_design/run5/KNOWN_LIMITS.md
    49	      16 audits/M0_design/run5/MANIFEST.md
    50	       8 audits/M0_design/run5/RERUN.sh
    51	      37 audits/M0_design/run5/codex_findings.md
    52	       3 audits/M0_design/run5/audit_prompt.txt
    53	    6350 total
    54	

exec
/bin/zsh -lc "rg -n -C 8 'VERDICT:|N11|N12|F15|N7|NEW findings|New findings|NEW FINDINGS|Resolution table|resolution table|Finding' audits/M0_design/run{1,2,3,4}/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-7-approval: never
audits/M0_design/run4/codex_findings.md-8-sandbox: read-only
audits/M0_design/run4/codex_findings.md-9-reasoning effort: ultra
audits/M0_design/run4/codex_findings.md-10-reasoning summaries: none
audits/M0_design/run4/codex_findings.md-11-session id: 019f7105-0e9c-7730-8672-e0c53cd6affc
audits/M0_design/run4/codex_findings.md-12---------
audits/M0_design/run4/codex_findings.md-13-user
audits/M0_design/run4/codex_findings.md-14-You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 4. Bundle: audits/M0_design/run4/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md). Read PROJECT_BRIEF.md (v4), AUDIT_PROTOCOL.md (v3), and the prior findings (audits/M0_design/run1/codex_findings.md, run2/codex_findings.md, run3/codex_findings.md).
audits/M0_design/run4/codex_findings.md:15:TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run4/codex_findings.md:16:OUTPUT: short resolution table (N11, F9, F14, F15/N7, N8, N12), any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md-17-
audits/M0_design/run4/codex_findings.md-18-MANIFEST_SHA256=093269ad29846a49ce2ca7b9718e9bdd8857d64b9ddbb0f3833eaca15615c9d7
audits/M0_design/run4/codex_findings.md-19-codex
audits/M0_design/run4/codex_findings.md-20-I’ll audit the bundle against the v3 protocol and the full run-1–3 finding history. I’m splitting the review into identity semantics, claimed partial resolutions, and regression/corruption risk, then I’ll reconcile all three against SPEC’s design-stage PASS threshold.
audits/M0_design/run4/codex_findings.md-21-exec
audits/M0_design/run4/codex_findings.md-22-/bin/zsh -lc 'wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run1/codex_findings.md audits/M0_design/run2/codex_findings.md audits/M0_design/run3/codex_findings.md audits/M0_design/run4/SPEC.md audits/M0_design/run4/KNOWN_LIMITS.md audits/M0_design/run4/MANIFEST.md' in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-23- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-24-     256 PROJECT_BRIEF.md
--
audits/M0_design/run4/codex_findings.md-58-
audits/M0_design/run4/codex_findings.md-59-exec
audits/M0_design/run4/codex_findings.md-60-/bin/zsh -lc "sed -n '1,400p' 'PROJECT_BRIEF.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-61- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-62-# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run4/codex_findings.md-63-
audits/M0_design/run4/codex_findings.md-64-**v4 — 2026-07-17.** Audit trail: run 1 FAIL/15 blocking → v2; run 2
audits/M0_design/run4/codex_findings.md-65-(`audits/M0_design/run2/codex_findings.md`) FAIL/11 → v3; run 3
audits/M0_design/run4/codex_findings.md:66:(`audits/M0_design/run3/codex_findings.md`) FAIL/1 (N11 identity model) → v4.
audits/M0_design/run4/codex_findings.md:67:Finding→section map in §10. v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`;
audits/M0_design/run4/codex_findings.md-68-later versions recoverable from the audit-run logs.
audits/M0_design/run4/codex_findings.md-69-
audits/M0_design/run4/codex_findings.md-70-**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
audits/M0_design/run4/codex_findings.md-71-fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
audits/M0_design/run4/codex_findings.md-72-upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
audits/M0_design/run4/codex_findings.md-73-produce versioned, reproducible per-alert reports.
audits/M0_design/run4/codex_findings.md-74-**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
audits/M0_design/run4/codex_findings.md-75-**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v3) before it counts.
--
audits/M0_design/run4/codex_findings.md-129-scheduler/  AlertEvent → per-window LATJobs.
audits/M0_design/run4/codex_findings.md-130-            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
audits/M0_design/run4/codex_findings.md-131-              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
audits/M0_design/run4/codex_findings.md-132-              W > 0 (else reportable state NO_EXPOSURE).
audits/M0_design/run4/codex_findings.md-133-            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
audits/M0_design/run4/codex_findings.md-134-              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
audits/M0_design/run4/codex_findings.md-135-              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
audits/M0_design/run4/codex_findings.md-136-              spec). Runs before that are PROVISIONAL.
audits/M0_design/run4/codex_findings.md:137:            IDENTITY MODEL [N2,N11] — four identities, never conflated:
audits/M0_design/run4/codex_findings.md-138-              1. EVENT = (diaObjectId, episodeId): ingest eligibility (§5).
audits/M0_design/run4/codex_findings.md-139-              2. LOGICAL JOB = (event, channel, profile release, window-spec):
audits/M0_design/run4/codex_findings.md-140-                 the stable handle; window-spec names the T_exp revision it
audits/M0_design/run4/codex_findings.md-141-                 derives from.
audits/M0_design/run4/codex_findings.md-142-              3. INPUT REVISION: fingerprint = SHA256 over {data-snapshot hash,
audits/M0_design/run4/codex_findings.md-143-                 analysis-manifest version, resolved window boundaries,
audits/M0_design/run4/codex_findings.md-144-                 catalog/calibration versions}. ANY input change ⇒ a new
audits/M0_design/run4/codex_findings.md-145-                 revision of the same logical job; later revisions supersede
audits/M0_design/run4/codex_findings.md-146-                 earlier ones (supersession recorded, all revisions kept).
audits/M0_design/run4/codex_findings.md-147-              4. ATTEMPT: unique execution id (UUID). Retries of the SAME
audits/M0_design/run4/codex_findings.md-148-                 revision are new attempts — they cannot collide.
audits/M0_design/run4/codex_findings.md:149:            ORTHOGONAL FIELDS [N8,N11]:
audits/M0_design/run4/codex_findings.md-150-              lifecycle (per attempt): QUEUED → RUNNING → DONE
audits/M0_design/run4/codex_findings.md-151-              outcome  (per attempt): SUCCESS | NO_EXPOSURE | INCOMPLETE |
audits/M0_design/run4/codex_findings.md-152-                FAILED (dead-letter after retry ≤ N attempts)
audits/M0_design/run4/codex_findings.md-153-              finality (per revision): PROVISIONAL | FINAL (watermark above)
audits/M0_design/run4/codex_findings.md-154-              A report presents the (finality, outcome) of the newest
audits/M0_design/run4/codex_findings.md-155-              unsuperseded revision, with a superseded-revision pointer.
audits/M0_design/run4/codex_findings.md-156-            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
audits/M0_design/run4/codex_findings.md-157-latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
--
audits/M0_design/run4/codex_findings.md-171-            normalization resting at its non-negative lower boundary is the EXPECTED
audits/M0_design/run4/codex_findings.md-172-            null outcome and routes to the UL path, not FAILED.
audits/M0_design/run4/codex_findings.md-173-            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run4/codex_findings.md-174-report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run4/codex_findings.md-175-            carries: data horizon, input checksums, manifest version, the revision's
audits/M0_design/run4/codex_findings.md-176-            finality + the attempt's outcome (all combinations of §4 renderable
audits/M0_design/run4/codex_findings.md-177-            [N8]), supersession pointer, trials context  [F11,F12]
audits/M0_design/run4/codex_findings.md-178-audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:179:            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run4/codex_findings.md-180-```
audits/M0_design/run4/codex_findings.md-181-
audits/M0_design/run4/codex_findings.md-182-## 5. Identity, time, and schemas [F9]
audits/M0_design/run4/codex_findings.md-183-
audits/M0_design/run4/codex_findings.md-184-- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run4/codex_findings.md-185-  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run4/codex_findings.md-186-  every derived time names its scale.  `AlertEvent` also records the RECEIPT
audits/M0_design/run4/codex_findings.md-187-  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
--
audits/M0_design/run4/codex_findings.md-189-- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
audits/M0_design/run4/codex_findings.md-190-  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
audits/M0_design/run4/codex_findings.md-191-  the channel's detectability threshold (G per channel, default 30 d, frozen in the
audits/M0_design/run4/codex_findings.md-192-  M1a schema doc), or (b) the admitting classification changes category with
audits/M0_design/run4/codex_findings.md-193-  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
audits/M0_design/run4/codex_findings.md-194-  Episode decisions use a single ordering authority: the locally persisted,
audits/M0_design/run4/codex_findings.md-195-  receipt-ordered event log per object (cross-broker ties broken by receipt order;
audits/M0_design/run4/codex_findings.md-196-  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
audits/M0_design/run4/codex_findings.md:197:  per §4 [N2,N11].
audits/M0_design/run4/codex_findings.md-198-- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
audits/M0_design/run4/codex_findings.md-199-  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
audits/M0_design/run4/codex_findings.md-200-  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
audits/M0_design/run4/codex_findings.md-201-  dead-lettered — never silently dropped, never scheduled.
audits/M0_design/run4/codex_findings.md-202-- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md-203-  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
audits/M0_design/run4/codex_findings.md-204-  optional [F7].
audits/M0_design/run4/codex_findings.md-205-
--
audits/M0_design/run4/codex_findings.md-238-## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
audits/M0_design/run4/codex_findings.md-239-
audits/M0_design/run4/codex_findings.md-240-- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run4/codex_findings.md-241-- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run4/codex_findings.md-242-  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
audits/M0_design/run4/codex_findings.md-243-  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
audits/M0_design/run4/codex_findings.md-244-  cap + backpressure policy, and baseline observability (structured logs +
audits/M0_design/run4/codex_findings.md-245-  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run4/codex_findings.md:246:  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
audits/M0_design/run4/codex_findings.md-247-  **end-to-end vertical slice on a recorded fixture** — fixture → AlertEvent →
audits/M0_design/run4/codex_findings.md-248-  scheduled job under a fake clock → stub analysis → schema-valid report JSON —
audits/M0_design/run4/codex_findings.md-249-  plus a queue kill/restart test with no job loss, and an identity-collision test
audits/M0_design/run4/codex_findings.md:250:  (same-revision retry + input-change revision + supersession) [F14,N5,N11].
audits/M0_design/run4/codex_findings.md-251-- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
audits/M0_design/run4/codex_findings.md-252-  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
audits/M0_design/run4/codex_findings.md-253-  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
audits/M0_design/run4/codex_findings.md-254-  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
audits/M0_design/run4/codex_findings.md-255-  position within 0.1° of XRT; empty-field UL present with converged fit; injected
audits/M0_design/run4/codex_findings.md-256-  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
audits/M0_design/run4/codex_findings.md-257-- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
audits/M0_design/run4/codex_findings.md-258-  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
--
audits/M0_design/run4/codex_findings.md-260-  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
audits/M0_design/run4/codex_findings.md-261-  bound), and the diagnostic tolerances for the Xing quadruplet.
audits/M0_design/run4/codex_findings.md-262-- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
audits/M0_design/run4/codex_findings.md-263-  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
audits/M0_design/run4/codex_findings.md-264-  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
audits/M0_design/run4/codex_findings.md-265-  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
audits/M0_design/run4/codex_findings.md-266-- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
audits/M0_design/run4/codex_findings.md-267-  fixtures render **every outcome (SUCCESS/NO_EXPOSURE/INCOMPLETE/FAILED) and both
audits/M0_design/run4/codex_findings.md:268:  finality values, plus a superseded-revision banner** [N8,N11]; trials ledger
audits/M0_design/run4/codex_findings.md-269-  shown; one command regenerates any report byte-identically from its
audits/M0_design/run4/codex_findings.md-270-  manifest+hashes.
audits/M0_design/run4/codex_findings.md-271-- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
audits/M0_design/run4/codex_findings.md-272-  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
audits/M0_design/run4/codex_findings.md-273-  until the count is met); zero event loss vs broker replay cross-check; consumer
audits/M0_design/run4/codex_findings.md-274-  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
audits/M0_design/run4/codex_findings.md-275-  episode logic exercised by **deterministic replay of a recorded re-brightening
audits/M0_design/run4/codex_findings.md-276-  fixture** (not a chance live one); all events persisted locally.
--
audits/M0_design/run4/codex_findings.md-288-
audits/M0_design/run4/codex_findings.md-289-## 10. Audit-response map (run 1 → v2)
audits/M0_design/run4/codex_findings.md-290-
audits/M0_design/run4/codex_findings.md-291-Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
audits/M0_design/run4/codex_findings.md-292-profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
audits/M0_design/run4/codex_findings.md-293-pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
audits/M0_design/run4/codex_findings.md-294-F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
audits/M0_design/run4/codex_findings.md-295-identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
audits/M0_design/run4/codex_findings.md:296:F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
audits/M0_design/run4/codex_findings.md-297-AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
audits/M0_design/run4/codex_findings.md-298-Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
audits/M0_design/run4/codex_findings.md-299-§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
audits/M0_design/run4/codex_findings.md-300-supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
audits/M0_design/run4/codex_findings.md-301-receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
audits/M0_design/run4/codex_findings.md-302-INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
audits/M0_design/run4/codex_findings.md-303-frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
audits/M0_design/run4/codex_findings.md:304:frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
audits/M0_design/run4/codex_findings.md-305-bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
audits/M0_design/run4/codex_findings.md-306-N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
audits/M0_design/run4/codex_findings.md:307:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run4/codex_findings.md-308-§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
audits/M0_design/run4/codex_findings.md:309:N12→header + protocol-version labels · F9→§5 ordering authority + classification
audits/M0_design/run4/codex_findings.md:310:hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
audits/M0_design/run4/codex_findings.md-311-bundle: manifest-bound prompt + instantiated rerun command.
audits/M0_design/run4/codex_findings.md-312-
audits/M0_design/run4/codex_findings.md-313-## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run4/codex_findings.md-314-
audits/M0_design/run4/codex_findings.md-315-Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run4/codex_findings.md-316-early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run4/codex_findings.md-317-SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run4/codex_findings.md-318-
audits/M0_design/run4/codex_findings.md-319-exec
audits/M0_design/run4/codex_findings.md-320-/bin/zsh -lc "sed -n '1,400p' 'AUDIT_PROTOCOL.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-321- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-322-# Audit protocol — Codex gate on every milestone (v3)
audits/M0_design/run4/codex_findings.md-323-
audits/M0_design/run4/codex_findings.md:324:v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
audits/M0_design/run4/codex_findings.md-325-(per-run immutability; concrete background invocation).
audits/M0_design/run4/codex_findings.md-326-
audits/M0_design/run4/codex_findings.md:327:**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run4/codex_findings.md-328-
audits/M0_design/run4/codex_findings.md:329:## Per-run immutable bundles [N7]
audits/M0_design/run4/codex_findings.md-330-
audits/M0_design/run4/codex_findings.md-331-Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
audits/M0_design/run4/codex_findings.md-332-audit starts (fixes go into the working tree and the NEXT run's bundle — never back
audits/M0_design/run4/codex_findings.md-333-into an audited run):
audits/M0_design/run4/codex_findings.md-334-
audits/M0_design/run4/codex_findings.md-335-1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
audits/M0_design/run4/codex_findings.md-336-   PROJECT_BRIEF §9**, plus the audit question.
audits/M0_design/run4/codex_findings.md-337-2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
--
audits/M0_design/run4/codex_findings.md-375-
audits/M0_design/run4/codex_findings.md-376-exec
audits/M0_design/run4/codex_findings.md-377-/bin/zsh -lc "sed -n '1,400p' 'audits/M0_design/run4/SPEC.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-378- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-379-# M0 spec (verbatim from PROJECT_BRIEF v4 §9)
audits/M0_design/run4/codex_findings.md-380-
audits/M0_design/run4/codex_findings.md-381-> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run4/codex_findings.md-382-
audits/M0_design/run4/codex_findings.md:383:Run-4 audit question: run 3 left ONE blocking finding (N11, identity-model
audits/M0_design/run4/codex_findings.md-384-conflation) plus nonblocking partials (F9 episode ordering/hysteresis, F14
audits/M0_design/run4/codex_findings.md:385:capacity/backpressure, F15/N7 bundle binding, N8 report states) and minor N12
audits/M0_design/run4/codex_findings.md:386:(stale labels). Does v4 resolve N11 in substance, and the partials as claimed?
audits/M0_design/run4/codex_findings.md-387-Design-stage PASS standard: deferred implementation details are acceptable when
audits/M0_design/run4/codex_findings.md-388-explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for
audits/M0_design/run4/codex_findings.md-389-defects that would corrupt M1a/M1b if implementation started now.
audits/M0_design/run4/codex_findings.md-390-
audits/M0_design/run4/codex_findings.md-391-exec
audits/M0_design/run4/codex_findings.md-392-/bin/zsh -lc "sed -n '1,400p' 'audits/M0_design/run4/KNOWN_LIMITS.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-393- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-394-# M0 run-4 known limits (v4 brief)
--
audits/M0_design/run4/codex_findings.md-396-1. Broker contracts doc-derived until M4 registration (config-discovery + canaries).
audits/M0_design/run4/codex_findings.md-397-2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run4/codex_findings.md-398-3. Explosion-time estimator algorithm deferred to M1b design.
audits/M0_design/run4/codex_findings.md-399-4. Constants (G=30 d, T_enrich=24 h, T_settle=72 h, queue depth cap value, retry N)
audits/M0_design/run4/codex_findings.md-400-   are defaults frozen in the M1a schema doc, tunable before M4/M5 threshold freezes.
audits/M0_design/run4/codex_findings.md-401-5. Trials-ledger formalization arrives with M2a.
audits/M0_design/run4/codex_findings.md-402-6. The classification taxonomy behind episode hysteresis is deferred to the M1a
audits/M0_design/run4/codex_findings.md-403-   schema doc (rule + ordering authority are specified in §5).
audits/M0_design/run4/codex_findings.md:404:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run4/codex_findings.md-405-   must actually separate what run 3 said was conflated.
audits/M0_design/run4/codex_findings.md-406-
audits/M0_design/run4/codex_findings.md-407-exec
audits/M0_design/run4/codex_findings.md-408-/bin/zsh -lc "sed -n '1,400p' 'audits/M0_design/run4/MANIFEST.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-409- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-410-# M0 run-4 manifest (2026-07-17 11:59 CDT)
audits/M0_design/run4/codex_findings.md-411-
audits/M0_design/run4/codex_findings.md-412-Audited files (SHA256):
--
audits/M0_design/run4/codex_findings.md-430-0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
audits/M0_design/run4/codex_findings.md-431-85272b7b62e748f28ff35438cfe13b37bc6791f32b8fa895ae5bfda8a31d9291  audits/M0_design/run4/SPEC.md
audits/M0_design/run4/codex_findings.md-432-ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run4/KNOWN_LIMITS.md
audits/M0_design/run4/codex_findings.md-433-c540794f5e6c6b2ab172835a39003162adfdc2e14728a89dcfb8a35d2f598eff  audits/M0_design/run4/audit_prompt.txt
audits/M0_design/run4/codex_findings.md-434-cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
audits/M0_design/run4/codex_findings.md-435-7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
audits/M0_design/run4/codex_findings.md-436-3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
audits/M0_design/run4/codex_findings.md-437-You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 4. Bundle: audits/M0_design/run4/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md). Read PROJECT_BRIEF.md (v4), AUDIT_PROTOCOL.md (v3), and the prior findings (audits/M0_design/run1/codex_findings.md, run2/codex_findings.md, run3/codex_findings.md).
audits/M0_design/run4/codex_findings.md:438:TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run4/codex_findings.md:439:OUTPUT: short resolution table (N11, F9, F14, F15/N7, N8, N12), any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md-440-
audits/M0_design/run4/codex_findings.md-441-exec
audits/M0_design/run4/codex_findings.md:442:/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run1/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-443- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-444-24:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run4/codex_findings.md-445-34:## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
audits/M0_design/run4/codex_findings.md-446-45:## 2. Prior art we adapt (not reinvent)
audits/M0_design/run4/codex_findings.md-447-52:## 3. What we reuse from LAT_Localization_Systematics
audits/M0_design/run4/codex_findings.md-448-62:## 4. Architecture (five modules)
audits/M0_design/run4/codex_findings.md-449-81:## 5. Milestones (each ends with a Codex audit gate)
audits/M0_design/run4/codex_findings.md-450-91:## 6. Risks / open questions
--
audits/M0_design/run4/codex_findings.md-453-115:## Mechanics
audits/M0_design/run4/codex_findings.md-454-137:## Division of labor
audits/M0_design/run4/codex_findings.md-455-403:# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
audits/M0_design/run4/codex_findings.md-456-626:# lat_sigma_sys
audits/M0_design/run4/codex_findings.md-457-635:# σ_sys for a sparse soft-corner burst
audits/M0_design/run4/codex_findings.md-458-637:# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]
audits/M0_design/run4/codex_findings.md-459-639:# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
audits/M0_design/run4/codex_findings.md-460-642:# → (0.530, 0.524, 0.539)  deg
audits/M0_design/run4/codex_findings.md:461:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md:462:1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-463-
audits/M0_design/run4/codex_findings.md-464-exec
audits/M0_design/run4/codex_findings.md:465:/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run2/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-466- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-467-583:## No commits yet on main
audits/M0_design/run4/codex_findings.md-468-881:### Per-finding resolution
audits/M0_design/run4/codex_findings.md-469-893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-470-898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:471:899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md:472:902:### New findings
audits/M0_design/run4/codex_findings.md:473:917:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-474-920:### Per-finding resolution
audits/M0_design/run4/codex_findings.md-475-932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-476-937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:477:938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md:478:941:### New findings
audits/M0_design/run4/codex_findings.md:479:956:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-480-
audits/M0_design/run4/codex_findings.md-481-exec
audits/M0_design/run4/codex_findings.md:482:/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run3/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-483- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-484-48:# M0 run-3 manifest (2026-07-17 11:42 CDT)
audits/M0_design/run4/codex_findings.md-485-1250:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-486-1251:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:487:1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md:488:1259:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-489-1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md:490:1264:### NEW findings
audits/M0_design/run4/codex_findings.md:491:1269:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-492-1277:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-493-1278:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:494:1279:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md:495:1286:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-496-1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md:497:1291:### NEW findings
audits/M0_design/run4/codex_findings.md:498:1296:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-499-
audits/M0_design/run4/codex_findings.md-500-codex
audits/M0_design/run4/codex_findings.md-501-The bundle is internally hash-consistent, including the supplied manifest hash. I’m now tracing each claimed fix back to the exact language of the earlier findings; the key test is whether v4 defines durable identities and transitions clearly enough that M1a schemas cannot encode contradictory records.
audits/M0_design/run4/codex_findings.md-502-exec
audits/M0_design/run4/codex_findings.md-503-/bin/zsh -lc "sed -n '850,1064p' 'audits/M0_design/run1/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-504- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-505-    11	## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
audits/M0_design/run4/codex_findings.md-506-    12	
--
audits/M0_design/run4/codex_findings.md-660-    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run4/codex_findings.md-661-
audits/M0_design/run4/codex_findings.md-662-15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run4/codex_findings.md-663-    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run4/codex_findings.md-664-
audits/M0_design/run4/codex_findings.md-665-16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run4/codex_findings.md-666-    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run4/codex_findings.md-667-
audits/M0_design/run4/codex_findings.md:668:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-669-tokens used
audits/M0_design/run4/codex_findings.md-670-197,310
audits/M0_design/run4/codex_findings.md-671-1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
audits/M0_design/run4/codex_findings.md-672-   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.
audits/M0_design/run4/codex_findings.md-673-
audits/M0_design/run4/codex_findings.md-674-2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
audits/M0_design/run4/codex_findings.md-675-   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.
audits/M0_design/run4/codex_findings.md-676-
--
audits/M0_design/run4/codex_findings.md-711-    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run4/codex_findings.md-712-
audits/M0_design/run4/codex_findings.md-713-15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run4/codex_findings.md-714-    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run4/codex_findings.md-715-
audits/M0_design/run4/codex_findings.md-716-16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run4/codex_findings.md-717-    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run4/codex_findings.md-718-
audits/M0_design/run4/codex_findings.md:719:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-720-
audits/M0_design/run4/codex_findings.md-721-exec
audits/M0_design/run4/codex_findings.md-722-/bin/zsh -lc "sed -n '840,956p' 'audits/M0_design/run2/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-723- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-724-   247	1. Spatial pixel size: 0.1° pixels can severely degrade faint-source TS (Sect. 3.4, citing Acero et al. 2022 Kepler SNR case). Use 0.05°.
audits/M0_design/run4/codex_findings.md-725-   248	2. Window start: starting 2017-08-04 instead of 2017-07-05 loses signal (Li et al. TS=23.8 vs 33).
audits/M0_design/run4/codex_findings.md-726-   249	3. Energy range: 0.5–500 GeV yields softer Γ=2.6±0.3 (paper reproduced Li et al. with their range).
audits/M0_design/run4/codex_findings.md-727-   250	4. No PSF-type summed likelihood → less sensitive analysis, lower TS.
--
audits/M0_design/run4/codex_findings.md-759-Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
audits/M0_design/run4/codex_findings.md-760-  ✓ Read all required M0 v2, run-1, and archived v1 documents
audits/M0_design/run4/codex_findings.md-761-  ✓ Reassess F1–F16 for substantive resolution
audits/M0_design/run4/codex_findings.md-762-  ✓ Audit new v2 content and exit-criteria testability
audits/M0_design/run4/codex_findings.md-763-  ✓ Reconcile evidence and issue final verdict
audits/M0_design/run4/codex_findings.md-764-codex
audits/M0_design/run4/codex_findings.md-765-### Per-finding resolution
audits/M0_design/run4/codex_findings.md-766-
audits/M0_design/run4/codex_findings.md:767:| Finding | Status | Why |
audits/M0_design/run4/codex_findings.md-768-|---|---|---|
audits/M0_design/run4/codex_findings.md-769-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-770-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-771-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-772-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-773-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-774-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-775-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-776-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-777-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-778-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-779-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-780-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-781-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-782-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:783:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-784-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-785-
audits/M0_design/run4/codex_findings.md:786:### New findings
audits/M0_design/run4/codex_findings.md-787-
audits/M0_design/run4/codex_findings.md-788-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-789-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-790-3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-791-4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-792-5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-793-6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:794:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-795-8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-796-9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-797-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md-798-
audits/M0_design/run4/codex_findings.md-799-The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run4/codex_findings.md-800-
audits/M0_design/run4/codex_findings.md:801:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-802-tokens used
audits/M0_design/run4/codex_findings.md-803-179,890
audits/M0_design/run4/codex_findings.md-804-### Per-finding resolution
audits/M0_design/run4/codex_findings.md-805-
audits/M0_design/run4/codex_findings.md:806:| Finding | Status | Why |
audits/M0_design/run4/codex_findings.md-807-|---|---|---|
audits/M0_design/run4/codex_findings.md-808-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-809-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-810-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-811-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-812-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-813-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-814-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-815-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-816-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-817-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-818-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-819-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-820-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-821-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:822:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-823-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-824-
audits/M0_design/run4/codex_findings.md:825:### New findings
audits/M0_design/run4/codex_findings.md-826-
audits/M0_design/run4/codex_findings.md-827-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-828-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-829-3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-830-4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-831-5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-832-6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:833:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-834-8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-835-9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-836-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md-837-
audits/M0_design/run4/codex_findings.md-838-The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run4/codex_findings.md-839-
audits/M0_design/run4/codex_findings.md:840:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-841-
audits/M0_design/run4/codex_findings.md-842-exec
audits/M0_design/run4/codex_findings.md-843-/bin/zsh -lc "sed -n '1160,1296p' 'audits/M0_design/run3/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-844- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-845-    23	
audits/M0_design/run4/codex_findings.md-846-    24	## 2. Prior art we adapt (not reinvent)
audits/M0_design/run4/codex_findings.md-847-    25	
audits/M0_design/run4/codex_findings.md-848-    26	- **Seeded fixed-position TS + UL:** LAT GW-counterpart pipeline (per-pixel likelihood in the 90% region, adaptive time windows; arXiv:1606.04901) and the IceCube realtime follow-up (arXiv:2401.06666). Ours is simpler: point-source seed at an arcsecond-accurate optical position.
--
audits/M0_design/run4/codex_findings.md-929-codex
audits/M0_design/run4/codex_findings.md-930-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run4/codex_findings.md-931-
audits/M0_design/run4/codex_findings.md-932-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run4/codex_findings.md-933-|---|---|---|
audits/M0_design/run4/codex_findings.md-934-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-935-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-936-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:937:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-938-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-939-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-940-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-941-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-942-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-943-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:944:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-945-| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md-946-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-947-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-948-
audits/M0_design/run4/codex_findings.md:949:### NEW findings
audits/M0_design/run4/codex_findings.md-950-
audits/M0_design/run4/codex_findings.md:951:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:952:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-953-
audits/M0_design/run4/codex_findings.md:954:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-955-tokens used
audits/M0_design/run4/codex_findings.md-956-108,690
audits/M0_design/run4/codex_findings.md-957-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run4/codex_findings.md-958-
audits/M0_design/run4/codex_findings.md-959-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run4/codex_findings.md-960-|---|---|---|
audits/M0_design/run4/codex_findings.md-961-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-962-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-963-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:964:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-965-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-966-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-967-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-968-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-969-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-970-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:971:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-972-| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md-973-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-974-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-975-
audits/M0_design/run4/codex_findings.md:976:### NEW findings
audits/M0_design/run4/codex_findings.md-977-
audits/M0_design/run4/codex_findings.md:978:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:979:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-980-
audits/M0_design/run4/codex_findings.md:981:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-982-
audits/M0_design/run4/codex_findings.md-983-exec
audits/M0_design/run4/codex_findings.md:984:/bin/zsh -lc "rg -n -C 12 'N11|identity/state|attempt|retry attempts|same-revision|same input|lifecycle|outcome' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-985- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-986-239-    87	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
audits/M0_design/run4/codex_findings.md-987-240-    88	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
audits/M0_design/run4/codex_findings.md-988-241-    89	                (finding map → gtfindsrc behind the stability gate)
audits/M0_design/run4/codex_findings.md-989-242-    90	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
audits/M0_design/run4/codex_findings.md-990-243-    91	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run4/codex_findings.md-991-244-    92	                later release — r1's simplification is why the M1b TS gate is
audits/M0_design/run4/codex_findings.md-992-245-    93	                widened  [N10]
--
audits/M0_design/run4/codex_findings.md-996-249-    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
audits/M0_design/run4/codex_findings.md-997-250-    98	            normalization resting at its non-negative lower boundary is the EXPECTED
audits/M0_design/run4/codex_findings.md-998-251:    99	            null outcome and routes to the UL path, not FAILED.
audits/M0_design/run4/codex_findings.md-999-252-   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run4/codex_findings.md-1000-253-   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run4/codex_findings.md-1001-254-   102	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run4/codex_findings.md-1002-255-   103	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run4/codex_findings.md-1003-256-   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1004:257-   105	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run4/codex_findings.md-1005-258-   106	```
audits/M0_design/run4/codex_findings.md-1006-259-   107	
audits/M0_design/run4/codex_findings.md-1007-260-   108	## 5. Identity, time, and schemas [F9]
audits/M0_design/run4/codex_findings.md-1008-261-   109	
audits/M0_design/run4/codex_findings.md-1009-262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run4/codex_findings.md-1010-263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run4/codex_findings.md-1011---
audits/M0_design/run4/codex_findings.md-1012-1012-+to start M1a? Design-stage PASS standard: deferred implementation details are
audits/M0_design/run4/codex_findings.md-1013-1013-+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run4/codex_findings.md-1014-1014-PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md-1015-1015-PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run4/codex_findings.md-1016-1016-PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md-1017-1017-audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md-1018-1018-audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run4/codex_findings.md-1019-1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1020:1020-audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run4/codex_findings.md-1021-1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1022-1022-
audits/M0_design/run4/codex_findings.md-1023-1023-codex
audits/M0_design/run4/codex_findings.md-1024-1024:Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
audits/M0_design/run4/codex_findings.md-1025-1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
audits/M0_design/run4/codex_findings.md-1026-1026-exec
audits/M0_design/run4/codex_findings.md-1027-1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1028-1028- succeeded in 0ms:
--
audits/M0_design/run4/codex_findings.md-1034-1034-   180	    53	
audits/M0_design/run4/codex_findings.md-1035-1035-   181	    54	| | Channel A: SN-like | Channel B: GRB-like / orphan |
audits/M0_design/run4/codex_findings.md-1036-1036-   182	    55	|---|---|---|
audits/M0_design/run4/codex_findings.md-1037---
audits/M0_design/run4/codex_findings.md-1038-1248-|---|---|---|
audits/M0_design/run4/codex_findings.md-1039-1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-1040-1250-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-1041-1251-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:1042:1252-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-1043-1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-1044-1254-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-1045-1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-1046-1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-1047-1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-1048-1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:1049:1259-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-1050-1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md-1051-1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-1052-1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-1053-1263-
audits/M0_design/run4/codex_findings.md:1054:1264-### NEW findings
audits/M0_design/run4/codex_findings.md-1055-1265-
audits/M0_design/run4/codex_findings.md:1056:1266:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:1057:1267-2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-1058-1268-
audits/M0_design/run4/codex_findings.md:1059:1269-VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-1060-1270-tokens used
audits/M0_design/run4/codex_findings.md-1061-1271-108,690
audits/M0_design/run4/codex_findings.md-1062-1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run4/codex_findings.md-1063-1273-
audits/M0_design/run4/codex_findings.md-1064-1274-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run4/codex_findings.md-1065-1275-|---|---|---|
audits/M0_design/run4/codex_findings.md-1066-1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-1067-1277-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-1068-1278-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:1069:1279-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-1070-1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-1071-1281-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-1072-1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-1073-1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-1074-1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-1075-1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:1076:1286-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-1077-1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md-1078-1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-1079-1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-1080-1290-
audits/M0_design/run4/codex_findings.md:1081:1291-### NEW findings
audits/M0_design/run4/codex_findings.md-1082-1292-
audits/M0_design/run4/codex_findings.md:1083:1293:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:1084:1294-2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-1085-1295-
audits/M0_design/run4/codex_findings.md:1086:1296-VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-1087-
audits/M0_design/run4/codex_findings.md-1088-exec
audits/M0_design/run4/codex_findings.md:1089:/bin/zsh -lc "rg -n -C 8 'F9|F14|F15|N7|N8|N12|capacity|backpressure|hysteresis|manifest SHA' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1090- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1091-7-approval: never
audits/M0_design/run4/codex_findings.md-1092-8-sandbox: read-only
audits/M0_design/run4/codex_findings.md-1093-9-reasoning effort: ultra
audits/M0_design/run4/codex_findings.md-1094-10-reasoning summaries: none
audits/M0_design/run4/codex_findings.md-1095-11-session id: 019f70f5-9884-7171-a519-f6d17516d6b7
audits/M0_design/run4/codex_findings.md-1096-12---------
audits/M0_design/run4/codex_findings.md-1097-13-user
audits/M0_design/run4/codex_findings.md-1098-14-You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
audits/M0_design/run4/codex_findings.md:1099:15:TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
audits/M0_design/run4/codex_findings.md:1100:16-OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md-1101-17-codex
audits/M0_design/run4/codex_findings.md-1102-18-I’ll verify the pinned bundle first, then assess every run-2 blocker against v3 and independently scan the new design content for defects that could corrupt M1a/M1b. I’ll apply the stated design-stage deferral rule strictly.
audits/M0_design/run4/codex_findings.md-1103-19-exec
audits/M0_design/run4/codex_findings.md-1104-20-/bin/zsh -lc "pwd && rg --files audits/M0_design/run3 audits/M0_design/run2 audits/M0_design/run1 | sort && rg --files | rg '("'^|/)(PROJECT_BRIEF|AUDIT_PROTOCOL|PROJECT_BRIEF_v1)'"\\.md"'$'"'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1105-21- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1106-22-/Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1107-23-audits/M0_design/run1/SPEC.md
audits/M0_design/run4/codex_findings.md-1108---
audits/M0_design/run4/codex_findings.md-1109-71- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1110-72-     1	# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
audits/M0_design/run4/codex_findings.md-1111-73-     2	
audits/M0_design/run4/codex_findings.md-1112-74-     3	> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run4/codex_findings.md-1113-75-     4	
audits/M0_design/run4/codex_findings.md-1114-76-     5	Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
audits/M0_design/run4/codex_findings.md-1115-77-     6	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
audits/M0_design/run4/codex_findings.md-1116-78-     7	audit runs 1 (15 blocking) and 2 (11 blocking).
audits/M0_design/run4/codex_findings.md:1117:79:     8	Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
audits/M0_design/run4/codex_findings.md-1118-80-     9	new findings (N1-N10) in substance; is anything newly broken; is the design now fit
audits/M0_design/run4/codex_findings.md-1119-81-    10	to start M1a? Design-stage PASS standard: deferred implementation details are
audits/M0_design/run4/codex_findings.md-1120-82-    11	acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run4/codex_findings.md-1121-83-     1	# M0 run-3 known limits (v3 brief)
audits/M0_design/run4/codex_findings.md-1122-84-     2	
audits/M0_design/run4/codex_findings.md-1123-85-     3	1. Broker contract details remain doc-derived until M4 registration (config-discovery
audits/M0_design/run4/codex_findings.md-1124-86-     4	   + canaries mandated in §1).
audits/M0_design/run4/codex_findings.md-1125-87-     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
--
audits/M0_design/run4/codex_findings.md-1127-94-    12	6. The v2->v3 revision was again written by the assistant that wrote v1/v2 — check
audits/M0_design/run4/codex_findings.md-1128-95-    13	   substance over wording, especially the finality watermark (N1), job-revision
audits/M0_design/run4/codex_findings.md-1129-96-    14	   identity (N2), and the M4/M5 sampling fixes (N5).
audits/M0_design/run4/codex_findings.md-1130-97-    15	7. SPEC/MANIFEST/immutable-run-dir mechanics are NEW in protocol v3 — this run 3 is
audits/M0_design/run4/codex_findings.md-1131-98-    16	   their first use; run1/run2 dirs were restructured retroactively (original findings
audits/M0_design/run4/codex_findings.md-1132-99-    17	   files preserved unmodified).
audits/M0_design/run4/codex_findings.md-1133-100-     1	# Audit protocol — Codex gate on every milestone (v3)
audits/M0_design/run4/codex_findings.md-1134-101-     2	
audits/M0_design/run4/codex_findings.md:1135:102:     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
audits/M0_design/run4/codex_findings.md-1136-103-     4	(per-run immutability; concrete background invocation).
audits/M0_design/run4/codex_findings.md-1137-104-     5	
audits/M0_design/run4/codex_findings.md:1138:105-     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run4/codex_findings.md-1139-106-     7	
audits/M0_design/run4/codex_findings.md:1140:107:     8	## Per-run immutable bundles [N7]
audits/M0_design/run4/codex_findings.md-1141-108-     9	
audits/M0_design/run4/codex_findings.md-1142-109-    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
audits/M0_design/run4/codex_findings.md-1143-110-    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
audits/M0_design/run4/codex_findings.md-1144-111-    12	into an audited run):
audits/M0_design/run4/codex_findings.md-1145-112-    13	
audits/M0_design/run4/codex_findings.md-1146-113-    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
audits/M0_design/run4/codex_findings.md-1147-114-    15	   PROJECT_BRIEF §9**, plus the audit question.
audits/M0_design/run4/codex_findings.md-1148-115-    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
--
audits/M0_design/run4/codex_findings.md-1150-149-    50	## Division of labor
audits/M0_design/run4/codex_findings.md-1151-150-    51	
audits/M0_design/run4/codex_findings.md-1152-151-    52	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
audits/M0_design/run4/codex_findings.md-1153-152-    53	Vikas arbitrates.
audits/M0_design/run4/codex_findings.md-1154-153-     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run4/codex_findings.md-1155-154-     2	
audits/M0_design/run4/codex_findings.md-1156-155-     3	**v3 — 2026-07-17.** v2 responded to audit run 1 (FAIL, 15 blocking); v3 responds to
audits/M0_design/run4/codex_findings.md-1157-156-     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md:1158:157:     5	F1/F9/F14/F15 + new N1–N10). Finding→section map in §10.
audits/M0_design/run4/codex_findings.md-1159-158-     6	v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`; v2 recoverable from the run-2 audit log.
audits/M0_design/run4/codex_findings.md-1160-159-     7	
audits/M0_design/run4/codex_findings.md-1161-160-     8	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
audits/M0_design/run4/codex_findings.md-1162-161-     9	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
audits/M0_design/run4/codex_findings.md-1163-162-    10	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
audits/M0_design/run4/codex_findings.md-1164-163-    11	produce versioned, reproducible per-alert reports.
audits/M0_design/run4/codex_findings.md-1165-164-    12	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
audits/M0_design/run4/codex_findings.md-1166-165-    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
--
audits/M0_design/run4/codex_findings.md-1186-249-    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
audits/M0_design/run4/codex_findings.md-1187-250-    98	            normalization resting at its non-negative lower boundary is the EXPECTED
audits/M0_design/run4/codex_findings.md-1188-251-    99	            null outcome and routes to the UL path, not FAILED.
audits/M0_design/run4/codex_findings.md-1189-252-   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run4/codex_findings.md-1190-253-   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run4/codex_findings.md-1191-254-   102	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run4/codex_findings.md-1192-255-   103	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run4/codex_findings.md-1193-256-   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1194:257:   105	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run4/codex_findings.md-1195-258-   106	```
audits/M0_design/run4/codex_findings.md-1196-259-   107	
audits/M0_design/run4/codex_findings.md-1197-260:   108	## 5. Identity, time, and schemas [F9]
audits/M0_design/run4/codex_findings.md-1198-261-   109	
audits/M0_design/run4/codex_findings.md-1199-262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run4/codex_findings.md-1200-263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run4/codex_findings.md-1201-264-   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
audits/M0_design/run4/codex_findings.md-1202-265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
--
audits/M0_design/run4/codex_findings.md-1260-358-   206	
audits/M0_design/run4/codex_findings.md-1261-359-   207	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run4/codex_findings.md-1262-360-   208	
audits/M0_design/run4/codex_findings.md-1263-361-   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
audits/M0_design/run4/codex_findings.md-1264-362-   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
audits/M0_design/run4/codex_findings.md-1265-363-   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
audits/M0_design/run4/codex_findings.md-1266-364:   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
audits/M0_design/run4/codex_findings.md-1267-365-   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
audits/M0_design/run4/codex_findings.md:1268:366:   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
audits/M0_design/run4/codex_findings.md-1269-367-   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
audits/M0_design/run4/codex_findings.md-1270-368-   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
audits/M0_design/run4/codex_findings.md-1271-369-   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
audits/M0_design/run4/codex_findings.md-1272-370:   218	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
audits/M0_design/run4/codex_findings.md-1273-371-   219	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
audits/M0_design/run4/codex_findings.md-1274-372:   220	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
audits/M0_design/run4/codex_findings.md-1275-373-   221	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
audits/M0_design/run4/codex_findings.md:1276:374:   222	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
audits/M0_design/run4/codex_findings.md-1277-375:   223	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
audits/M0_design/run4/codex_findings.md-1278-376-   224	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
audits/M0_design/run4/codex_findings.md-1279-377-   225	
audits/M0_design/run4/codex_findings.md-1280-378-   226	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run4/codex_findings.md-1281-379-   227	
audits/M0_design/run4/codex_findings.md-1282-380-   228	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run4/codex_findings.md-1283-381-   229	early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run4/codex_findings.md-1284-382-   230	SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run4/codex_findings.md-1285-383-
audits/M0_design/run4/codex_findings.md-1286-384-exec
audits/M0_design/run4/codex_findings.md:1287:385:/bin/zsh -lc "rg -n '"'^#|''^##|''^###|''^'"\\| (F1|F9|F14|F15|N[0-9]+)|"'^VERDICT|blocking|Partial|PARTIAL|UNRESOLVED|Resolved|RESOLVED'"' audits/M0_design/run2/codex_findings.md | tail -n 240" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1288-386- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md:1289:387-14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run4/codex_findings.md-1290-388-31:notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
audits/M0_design/run4/codex_findings.md:1291:389-53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run4/codex_findings.md:1292:390-80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md:1293:391-118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md:1294:392-123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md:1295:393-131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run4/codex_findings.md-1296---
audits/M0_design/run4/codex_findings.md-1297-401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1298-402-886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-1299-403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-1300-404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-1301-405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-1302-406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-1303-407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-1304-408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-1305-409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1306-410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-1307-411-895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-1308-412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-1309-413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-1310-414:898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1311:415:899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1312-416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md:1313:417-902:### New findings
audits/M0_design/run4/codex_findings.md:1314:418-917:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-1315-419-920:### Per-finding resolution
audits/M0_design/run4/codex_findings.md-1316-420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1317-421-925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-1318-422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-1319-423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-1320-424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-1321-425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-1322-426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-1323-427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-1324-428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1325-429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-1326-430-934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-1327-431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-1328-432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-1329-433:937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1330:434:938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1331-435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md:1332:436-941:### New findings
audits/M0_design/run4/codex_findings.md:1333:437-956:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-1334-438-
audits/M0_design/run4/codex_findings.md-1335-439-exec
audits/M0_design/run4/codex_findings.md-1336-440-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '875,960p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1337-441- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1338-442-   875	Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
audits/M0_design/run4/codex_findings.md-1339---
audits/M0_design/run4/codex_findings.md-1340-452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1341-453-   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
--
audits/M0_design/run4/codex_findings.md-1346-458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-1347-459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-1348-460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1349-461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-1350-462-   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-1351-463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-1352-464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-1353-465:   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1354:466:   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1355-467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-1356-468-   901	
audits/M0_design/run4/codex_findings.md:1357:469-   902	### New findings
audits/M0_design/run4/codex_findings.md-1358-470-   903	
audits/M0_design/run4/codex_findings.md-1359-471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-1360-472-   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-1361-473-   906	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-1362-474-   907	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-1363-475-   908	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-1364-476-   909	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:1365:477:   910	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-1366-478:   911	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-1367-479-   912	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-1368-480-   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md-1369-481-   914	
audits/M0_design/run4/codex_findings.md-1370-482-   915	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run4/codex_findings.md-1371-483-   916	
audits/M0_design/run4/codex_findings.md:1372:484-   917	VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-1373-485-   918	tokens used
audits/M0_design/run4/codex_findings.md-1374-486-   919	179,890
audits/M0_design/run4/codex_findings.md-1375---
audits/M0_design/run4/codex_findings.md-1376-491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1377-492-   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-1378-493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-1379-494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-1380-495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
--
audits/M0_design/run4/codex_findings.md-1382-497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-1383-498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-1384-499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1385-500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-1386-501-   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-1387-502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-1388-503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-1389-504:   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1390:505:   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1391-506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-1392-507-   940	
audits/M0_design/run4/codex_findings.md:1393:508-   941	### New findings
audits/M0_design/run4/codex_findings.md-1394-509-   942	
audits/M0_design/run4/codex_findings.md-1395-510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-1396-511-   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-1397-512-   945	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-1398-513-   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-1399-514-   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-1400-515-   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:1401:516:   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-1402-517:   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-1403-518-   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-1404-519-   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md-1405-520-   953	
audits/M0_design/run4/codex_findings.md-1406-521-   954	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run4/codex_findings.md-1407-522-   955	
audits/M0_design/run4/codex_findings.md:1408:523-   956	VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-1409-524-
audits/M0_design/run4/codex_findings.md-1410-525-exec
audits/M0_design/run4/codex_findings.md:1411:526:/bin/zsh -lc "rg -n '"'^([0-9]+'"\\.)? ?\\*\\*F(1|9|14|15)|F14|F15|capacity|backpressure|vertical slice|durable queue|observability' audits/M0_design/run1/codex_findings.md | tail -n 120" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1412-527- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1413-528:1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/run4/codex_findings.md-1414-529-1005:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run4/codex_findings.md-1415-530:1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/run4/codex_findings.md-1416-531-1056:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run4/codex_findings.md-1417-532-
audits/M0_design/run4/codex_findings.md-1418-533-exec
audits/M0_design/run4/codex_findings.md-1419-534-/bin/zsh -lc "nl -ba audits/M0_design/run3/audit_prompt.txt && shasum -a 256 audits/M0_design/run3/MANIFEST.md audits/M0_design/run3/audit_prompt.txt && stat -f '%N %z bytes %Sm' audits/M0_design/run3/*" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1420-535- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1421-536-     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
audits/M0_design/run4/codex_findings.md:1422:537:     2	TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
audits/M0_design/run4/codex_findings.md:1423:538-     3	OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md-1424-539-4ba4e393576e4f1470e49da1337343bc7c3f47b4fb6644111c14488af94c11e1  audits/M0_design/run3/MANIFEST.md
audits/M0_design/run4/codex_findings.md-1425-540-51758cab739591b9d7e1e742c9f0446e38c9b897ec00918663e0d9f657810722  audits/M0_design/run3/audit_prompt.txt
audits/M0_design/run4/codex_findings.md-1426-541-audits/M0_design/run3/KNOWN_LIMITS.md 1002 bytes Jul 17 11:42:42 2026
audits/M0_design/run4/codex_findings.md-1427-542-audits/M0_design/run3/MANIFEST.md 938 bytes Jul 17 11:42:42 2026
audits/M0_design/run4/codex_findings.md-1428-543-audits/M0_design/run3/SPEC.md 653 bytes Jul 17 11:42:42 2026
audits/M0_design/run4/codex_findings.md-1429-544-audits/M0_design/run3/audit_prompt.txt 1064 bytes Jul 17 11:42:42 2026
audits/M0_design/run4/codex_findings.md-1430-545-audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026
audits/M0_design/run4/codex_findings.md-1431---
--
audits/M0_design/run4/codex_findings.md-1459-593-  1056	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run4/codex_findings.md-1460-594-  1057	
audits/M0_design/run4/codex_findings.md-1461-595-  1058	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run4/codex_findings.md-1462-596-  1059	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run4/codex_findings.md-1463-597-  1060	
audits/M0_design/run4/codex_findings.md-1464-598-  1061	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run4/codex_findings.md-1465-599-  1062	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run4/codex_findings.md-1466-600-  1063	
audits/M0_design/run4/codex_findings.md:1467:601-  1064	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-1468-602-
audits/M0_design/run4/codex_findings.md-1469-603-codex
audits/M0_design/run4/codex_findings.md-1470-604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
audits/M0_design/run4/codex_findings.md-1471-605-exec
audits/M0_design/run4/codex_findings.md-1472-606:/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1473-607- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1474-608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
audits/M0_design/run4/codex_findings.md-1475-609-     2	
--
audits/M0_design/run4/codex_findings.md-1515-924-   295	   168	
audits/M0_design/run4/codex_findings.md-1516-925-   296	   169	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run4/codex_findings.md-1517-926-   297	   170	
audits/M0_design/run4/codex_findings.md-1518-927-   298	   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
audits/M0_design/run4/codex_findings.md-1519-928-   299	   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
audits/M0_design/run4/codex_findings.md-1520-929-   300	   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
audits/M0_design/run4/codex_findings.md-1521-930:   301	   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
audits/M0_design/run4/codex_findings.md-1522-931-   302	   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
audits/M0_design/run4/codex_findings.md:1523:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run4/codex_findings.md-1524-933-   304	   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
audits/M0_design/run4/codex_findings.md-1525-934-   305	   178	
audits/M0_design/run4/codex_findings.md-1526-935-   306	   179	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run4/codex_findings.md-1527-936-   307	   180	
audits/M0_design/run4/codex_findings.md-1528-937-   308	   181	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run4/codex_findings.md-1529-938-   309	   182	early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run4/codex_findings.md-1530-939-   310	   183	SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run4/codex_findings.md-1531-940-   311	     1	# Audit protocol — Codex gate on every milestone (v2)
--
audits/M0_design/run4/codex_findings.md-1533-1002--Facts in the brief were researched 2026-07-17 with sources cited inline.
audits/M0_design/run4/codex_findings.md-1534-1003-+# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
audits/M0_design/run4/codex_findings.md-1535-1004-+
audits/M0_design/run4/codex_findings.md-1536-1005-+> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run4/codex_findings.md-1537-1006-+
audits/M0_design/run4/codex_findings.md-1538-1007-+Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
audits/M0_design/run4/codex_findings.md-1539-1008-+milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
audits/M0_design/run4/codex_findings.md-1540-1009-+audit runs 1 (15 blocking) and 2 (11 blocking).
audits/M0_design/run4/codex_findings.md:1541:1010:+Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
audits/M0_design/run4/codex_findings.md-1542-1011-+new findings (N1-N10) in substance; is anything newly broken; is the design now fit
audits/M0_design/run4/codex_findings.md-1543-1012-+to start M1a? Design-stage PASS standard: deferred implementation details are
audits/M0_design/run4/codex_findings.md-1544-1013-+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run4/codex_findings.md-1545-1014-PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md-1546-1015-PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run4/codex_findings.md-1547-1016-PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md-1548-1017-audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md-1549-1018-audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run4/codex_findings.md-1550-1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1551:1020:audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run4/codex_findings.md-1552-1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1553-1022-
audits/M0_design/run4/codex_findings.md-1554-1023-codex
audits/M0_design/run4/codex_findings.md-1555-1024-Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
audits/M0_design/run4/codex_findings.md-1556-1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
audits/M0_design/run4/codex_findings.md-1557-1026-exec
audits/M0_design/run4/codex_findings.md-1558-1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1559-1028- succeeded in 0ms:
--
audits/M0_design/run4/codex_findings.md-1579-1064-   210	    83	            "detection" must beat the known-source hypothesis  [F3]
audits/M0_design/run4/codex_findings.md-1580-1065-   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
audits/M0_design/run4/codex_findings.md-1581-1066-   212	    85	            state=FAILED, never a silent UL  [F10]
audits/M0_design/run4/codex_findings.md-1582-1067-   213	    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run4/codex_findings.md-1583-1068-   214	    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run4/codex_findings.md-1584-1069-   215	    88	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run4/codex_findings.md-1585-1070-   216	    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run4/codex_findings.md-1586-1071-   217	    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1587:1072:   218	    91	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run4/codex_findings.md-1588-1073-   219	    92	```
audits/M0_design/run4/codex_findings.md-1589-1074-   220	    93	
audits/M0_design/run4/codex_findings.md-1590-1075:   221	    94	## 5. Identity, time, and schemas [F9]
audits/M0_design/run4/codex_findings.md-1591-1076-   222	    95	
audits/M0_design/run4/codex_findings.md-1592-1077-   223	    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run4/codex_findings.md-1593-1078-   224	    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run4/codex_findings.md-1594-1079-   225	    98	  every derived time names its scale.
audits/M0_design/run4/codex_findings.md-1595-1080-   226	    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
--
audits/M0_design/run4/codex_findings.md-1620-1244-codex
audits/M0_design/run4/codex_findings.md-1621-1245-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run4/codex_findings.md-1622-1246-
audits/M0_design/run4/codex_findings.md-1623-1247-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run4/codex_findings.md-1624-1248-|---|---|---|
audits/M0_design/run4/codex_findings.md-1625-1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-1626-1250:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-1627-1251:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:1628:1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-1629-1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-1630-1254-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-1631-1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-1632-1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-1633-1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-1634-1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:1635:1259:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-1636-1260:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md-1637-1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-1638-1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-1639-1263-
audits/M0_design/run4/codex_findings.md:1640:1264-### NEW findings
audits/M0_design/run4/codex_findings.md-1641-1265-
audits/M0_design/run4/codex_findings.md:1642:1266-1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:1643:1267:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-1644-1268-
audits/M0_design/run4/codex_findings.md:1645:1269-VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-1646-1270-tokens used
audits/M0_design/run4/codex_findings.md-1647-1271-108,690
audits/M0_design/run4/codex_findings.md-1648-1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run4/codex_findings.md-1649-1273-
audits/M0_design/run4/codex_findings.md-1650-1274-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run4/codex_findings.md-1651-1275-|---|---|---|
audits/M0_design/run4/codex_findings.md-1652-1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-1653-1277:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-1654-1278:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:1655:1279:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-1656-1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-1657-1281-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-1658-1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-1659-1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-1660-1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-1661-1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:1662:1286:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-1663-1287:| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run4/codex_findings.md-1664-1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-1665-1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-1666-1290-
audits/M0_design/run4/codex_findings.md:1667:1291-### NEW findings
audits/M0_design/run4/codex_findings.md-1668-1292-
audits/M0_design/run4/codex_findings.md:1669:1293-1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:1670:1294:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-1671-1295-
audits/M0_design/run4/codex_findings.md:1672:1296-VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-1673-
audits/M0_design/run4/codex_findings.md-1674-exec
audits/M0_design/run4/codex_findings.md-1675-/bin/zsh -lc "sed -n '870,956p' audits/M0_design/run2/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1676- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1677-web search: 
audits/M0_design/run4/codex_findings.md-1678-web search: site:fermi.gsfc.nasa.gov LAT data latency 72 hours public data availability ...
audits/M0_design/run4/codex_findings.md-1679-collab: Wait
audits/M0_design/run4/codex_findings.md-1680-codex
--
audits/M0_design/run4/codex_findings.md-1682-Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
audits/M0_design/run4/codex_findings.md-1683-  ✓ Read all required M0 v2, run-1, and archived v1 documents
audits/M0_design/run4/codex_findings.md-1684-  ✓ Reassess F1–F16 for substantive resolution
audits/M0_design/run4/codex_findings.md-1685-  ✓ Audit new v2 content and exit-criteria testability
audits/M0_design/run4/codex_findings.md-1686-  ✓ Reconcile evidence and issue final verdict
audits/M0_design/run4/codex_findings.md-1687-codex
audits/M0_design/run4/codex_findings.md-1688-### Per-finding resolution
audits/M0_design/run4/codex_findings.md-1689-
audits/M0_design/run4/codex_findings.md:1690:| Finding | Status | Why |
audits/M0_design/run4/codex_findings.md-1691-|---|---|---|
audits/M0_design/run4/codex_findings.md-1692-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1693-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-1694-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-1695-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-1696-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-1697-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-1698-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-1699-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-1700-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1701-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-1702-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-1703-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-1704-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-1705-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1706:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1707-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-1708-
audits/M0_design/run4/codex_findings.md:1709:### New findings
audits/M0_design/run4/codex_findings.md-1710-
audits/M0_design/run4/codex_findings.md-1711-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-1712-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-1713-3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-1714-4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-1715-5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-1716-6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:1717:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-1718-8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-1719-9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-1720-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md-1721-
audits/M0_design/run4/codex_findings.md-1722-The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run4/codex_findings.md-1723-
audits/M0_design/run4/codex_findings.md:1724:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-1725-tokens used
audits/M0_design/run4/codex_findings.md-1726-179,890
audits/M0_design/run4/codex_findings.md-1727-### Per-finding resolution
audits/M0_design/run4/codex_findings.md-1728-
audits/M0_design/run4/codex_findings.md:1729:| Finding | Status | Why |
audits/M0_design/run4/codex_findings.md-1730-|---|---|---|
audits/M0_design/run4/codex_findings.md-1731-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1732-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-1733-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-1734-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-1735-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-1736-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-1737-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-1738-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-1739-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1740-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-1741-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-1742-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-1743-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-1744-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1745:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-1746-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-1747-
audits/M0_design/run4/codex_findings.md:1748:### New findings
audits/M0_design/run4/codex_findings.md-1749-
audits/M0_design/run4/codex_findings.md-1750-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-1751-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-1752-3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-1753-4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-1754-5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-1755-6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:1756:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-1757-8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-1758-9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-1759-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md-1760-
audits/M0_design/run4/codex_findings.md-1761-The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run4/codex_findings.md-1762-
audits/M0_design/run4/codex_findings.md:1763:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-1764-
audits/M0_design/run4/codex_findings.md-1765-exec
audits/M0_design/run4/codex_findings.md-1766-/bin/zsh -lc "sed -n '1000,1080p' audits/M0_design/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1767- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-1768--Audit question: is the design sound, are the constraints correctly stated, what is
audits/M0_design/run4/codex_findings.md-1769--missing or wrong before implementation starts (M1)?
audits/M0_design/run4/codex_findings.md-1770--Facts in the brief were researched 2026-07-17 with sources cited inline.
audits/M0_design/run4/codex_findings.md-1771-+# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
audits/M0_design/run4/codex_findings.md-1772-+
audits/M0_design/run4/codex_findings.md-1773-+> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run4/codex_findings.md-1774-+
audits/M0_design/run4/codex_findings.md-1775-+Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
audits/M0_design/run4/codex_findings.md-1776-+milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
audits/M0_design/run4/codex_findings.md-1777-+audit runs 1 (15 blocking) and 2 (11 blocking).
audits/M0_design/run4/codex_findings.md:1778:+Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
audits/M0_design/run4/codex_findings.md-1779-+new findings (N1-N10) in substance; is anything newly broken; is the design now fit
audits/M0_design/run4/codex_findings.md-1780-+to start M1a? Design-stage PASS standard: deferred implementation details are
audits/M0_design/run4/codex_findings.md-1781-+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run4/codex_findings.md-1782-PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md-1783-PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run4/codex_findings.md-1784-PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md-1785-audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run4/codex_findings.md-1786-audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run4/codex_findings.md-1787-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1788:audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run4/codex_findings.md-1789-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1790-
audits/M0_design/run4/codex_findings.md-1791-codex
audits/M0_design/run4/codex_findings.md-1792-Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
audits/M0_design/run4/codex_findings.md-1793-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
audits/M0_design/run4/codex_findings.md-1794-exec
audits/M0_design/run4/codex_findings.md-1795-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-1796- succeeded in 0ms:
--
audits/M0_design/run4/codex_findings.md-1832-   210	    83	            "detection" must beat the known-source hypothesis  [F3]
audits/M0_design/run4/codex_findings.md-1833-   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
audits/M0_design/run4/codex_findings.md-1834-   212	    85	            state=FAILED, never a silent UL  [F10]
audits/M0_design/run4/codex_findings.md-1835-   213	    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run4/codex_findings.md-1836-   214	    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run4/codex_findings.md-1837-   215	    88	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run4/codex_findings.md-1838-   216	    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run4/codex_findings.md-1839-   217	    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:1840:   218	    91	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run4/codex_findings.md-1841-   219	    92	```
audits/M0_design/run4/codex_findings.md-1842-   220	    93	
audits/M0_design/run4/codex_findings.md-1843-   221	    94	## 5. Identity, time, and schemas [F9]
audits/M0_design/run4/codex_findings.md-1844-   222	    95	
audits/M0_design/run4/codex_findings.md-1845-   223	    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run4/codex_findings.md-1846-   224	    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run4/codex_findings.md-1847-   225	    98	  every derived time names its scale.
audits/M0_design/run4/codex_findings.md-1848-   226	    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
--
audits/M0_design/run4/codex_findings.md-2068-276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md-2069---
audits/M0_design/run4/codex_findings.md-2070-360-   208	
audits/M0_design/run4/codex_findings.md-2071-361-   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
audits/M0_design/run4/codex_findings.md-2072-362-   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
audits/M0_design/run4/codex_findings.md-2073-363-   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
audits/M0_design/run4/codex_findings.md-2074-364-   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
audits/M0_design/run4/codex_findings.md-2075-365:   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
audits/M0_design/run4/codex_findings.md:2076:366-   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
audits/M0_design/run4/codex_findings.md-2077-367-   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
audits/M0_design/run4/codex_findings.md-2078-368-   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
audits/M0_design/run4/codex_findings.md-2079-369:   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
audits/M0_design/run4/codex_findings.md-2080-370-   218	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
audits/M0_design/run4/codex_findings.md-2081-371-   219	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
audits/M0_design/run4/codex_findings.md-2082-372-   220	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
audits/M0_design/run4/codex_findings.md-2083-373-   221	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
audits/M0_design/run4/codex_findings.md:2084:374-   222	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
audits/M0_design/run4/codex_findings.md-2085---
audits/M0_design/run4/codex_findings.md-2086-382-   230	SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run4/codex_findings.md-2087-383-
audits/M0_design/run4/codex_findings.md-2088-384-exec
audits/M0_design/run4/codex_findings.md:2089:385-/bin/zsh -lc "rg -n '"'^#|''^##|''^###|''^'"\\| (F1|F9|F14|F15|N[0-9]+)|"'^VERDICT|blocking|Partial|PARTIAL|UNRESOLVED|Resolved|RESOLVED'"' audits/M0_design/run2/codex_findings.md | tail -n 240" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2090-386- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md:2091:387:14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run4/codex_findings.md-2092-388:31:notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
audits/M0_design/run4/codex_findings.md:2093:389-53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run4/codex_findings.md:2094:390-80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md:2095:391-118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md:2096:392-123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md:2097:393-131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run4/codex_findings.md-2098-394-147:    20	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
audits/M0_design/run4/codex_findings.md-2099-395-361:     5	   topics in our notes may be stale. Resolved for real in M4.
audits/M0_design/run4/codex_findings.md-2100-396:375:     1	# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
audits/M0_design/run4/codex_findings.md:2101:397-521:  1013	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md:2102:398-572:  1064	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-2103-399-583:## No commits yet on main
audits/M0_design/run4/codex_findings.md-2104-400-881:### Per-finding resolution
audits/M0_design/run4/codex_findings.md-2105-401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2106-402:886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-2107-403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-2108-404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-2109-405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-2110-406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-2111-407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-2112-408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-2113-409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2114-410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-2115-411:895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-2116-412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-2117-413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-2118-414-898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2119:415-899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2120-416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md:2121:417-902:### New findings
audits/M0_design/run4/codex_findings.md:2122:418-917:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run4/codex_findings.md-2123-419-920:### Per-finding resolution
audits/M0_design/run4/codex_findings.md-2124-420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2125-421:925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-2126-422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-2127-423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-2128-424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-2129-425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-2130-426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-2131-427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-2132-428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2133-429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-2134-430:934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-2135-431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-2136-432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-2137-433-937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2138:434-938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2139-435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-2140---
audits/M0_design/run4/codex_findings.md-2141-448-   881	### Per-finding resolution
audits/M0_design/run4/codex_findings.md-2142-449-   882	
audits/M0_design/run4/codex_findings.md:2143:450-   883	| Finding | Status | Why |
audits/M0_design/run4/codex_findings.md-2144-451-   884	|---|---|---|
audits/M0_design/run4/codex_findings.md-2145-452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2146-453:   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-2147-454-   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-2148-455-   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-2149-456-   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-2150-457-   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-2151-458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-2152-459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-2153-460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2154-461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-2155-462:   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-2156-463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-2157-464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-2158-465-   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2159:466-   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2160-467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-2161-468-   901	
audits/M0_design/run4/codex_findings.md:2162:469-   902	### New findings
audits/M0_design/run4/codex_findings.md-2163-470-   903	
audits/M0_design/run4/codex_findings.md-2164-471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-2165-472:   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-2166-473-   906	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-2167-474:   907	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-2168-475-   908	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-2169-476-   909	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:2170:477-   910	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-2171-478-   911	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-2172-479-   912	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-2173---
audits/M0_design/run4/codex_findings.md-2174-487-   920	### Per-finding resolution
audits/M0_design/run4/codex_findings.md-2175-488-   921	
audits/M0_design/run4/codex_findings.md:2176:489-   922	| Finding | Status | Why |
audits/M0_design/run4/codex_findings.md-2177-490-   923	|---|---|---|
audits/M0_design/run4/codex_findings.md-2178-491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2179-492:   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run4/codex_findings.md-2180-493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run4/codex_findings.md-2181-494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run4/codex_findings.md-2182-495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run4/codex_findings.md-2183-496-   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run4/codex_findings.md-2184-497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run4/codex_findings.md-2185-498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run4/codex_findings.md-2186-499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2187-500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run4/codex_findings.md-2188-501:   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run4/codex_findings.md-2189-502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run4/codex_findings.md-2190-503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run4/codex_findings.md-2191-504-   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2192:505-   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run4/codex_findings.md-2193-506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run4/codex_findings.md-2194-507-   940	
audits/M0_design/run4/codex_findings.md:2195:508-   941	### New findings
audits/M0_design/run4/codex_findings.md-2196-509-   942	
audits/M0_design/run4/codex_findings.md-2197-510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run4/codex_findings.md-2198-511:   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run4/codex_findings.md-2199-512-   945	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run4/codex_findings.md-2200-513:   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run4/codex_findings.md-2201-514-   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run4/codex_findings.md-2202-515-   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run4/codex_findings.md:2203:516-   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run4/codex_findings.md-2204-517-   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run4/codex_findings.md-2205-518-   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run4/codex_findings.md-2206---
audits/M0_design/run4/codex_findings.md-2207-545-audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026
audits/M0_design/run4/codex_findings.md-2208-546-
audits/M0_design/run4/codex_findings.md-2209-547-exec
audits/M0_design/run4/codex_findings.md-2210-548-/bin/zsh -lc "nl -ba audits/M0_design/run1/codex_findings.md | sed -n '990,1016p'; nl -ba audits/M0_design/run1/codex_findings.md | sed -n '1040,1064p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2211-549- succeeded in 0ms:
--
audits/M0_design/run4/codex_findings.md-2217-555:   995	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
audits/M0_design/run4/codex_findings.md-2218-556-   996	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
audits/M0_design/run4/codex_findings.md-2219-557-   997	
audits/M0_design/run4/codex_findings.md-2220-558-   998	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
audits/M0_design/run4/codex_findings.md-2221-559-   999	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
audits/M0_design/run4/codex_findings.md-2222-560-  1000	
audits/M0_design/run4/codex_findings.md-2223---
audits/M0_design/run4/codex_findings.md-2224-572-  1012	
audits/M0_design/run4/codex_findings.md:2225:573-  1013	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-2226-574-  1014	tokens used
audits/M0_design/run4/codex_findings.md-2227-575-  1015	197,310
audits/M0_design/run4/codex_findings.md-2228-576-  1016	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
audits/M0_design/run4/codex_findings.md-2229-577:  1040	9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
audits/M0_design/run4/codex_findings.md-2230-578:  1041	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
audits/M0_design/run4/codex_findings.md-2231-579-  1042	
audits/M0_design/run4/codex_findings.md-2232-580-  1043	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
audits/M0_design/run4/codex_findings.md-2233-581-  1044	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
audits/M0_design/run4/codex_findings.md-2234-582-  1045	
audits/M0_design/run4/codex_findings.md-2235-583:  1046	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
audits/M0_design/run4/codex_findings.md-2236-584-  1047	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
audits/M0_design/run4/codex_findings.md-2237-585-  1048	
audits/M0_design/run4/codex_findings.md-2238-586-  1049	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
audits/M0_design/run4/codex_findings.md-2239-587-  1050	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
audits/M0_design/run4/codex_findings.md-2240-588-  1051	
audits/M0_design/run4/codex_findings.md-2241---
audits/M0_design/run4/codex_findings.md:2242:601-  1064	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run4/codex_findings.md-2243-602-
audits/M0_design/run4/codex_findings.md-2244-603-codex
audits/M0_design/run4/codex_findings.md-2245-604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
audits/M0_design/run4/codex_findings.md-2246-605-exec
audits/M0_design/run4/codex_findings.md-2247-606:/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2248-607- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-2249-608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
audits/M0_design/run4/codex_findings.md-2250-609-     2	
--
audits/M0_design/run4/codex_findings.md-2275---
audits/M0_design/run4/codex_findings.md-2276-925-   296	   169	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run4/codex_findings.md-2277-926-   297	   170	
audits/M0_design/run4/codex_findings.md-2278-927-   298	   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
audits/M0_design/run4/codex_findings.md-2279-928-   299	   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
audits/M0_design/run4/codex_findings.md-2280-929-   300	   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
audits/M0_design/run4/codex_findings.md-2281-930:   301	   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
audits/M0_design/run4/codex_findings.md-2282-931-   302	   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
audits/M0_design/run4/codex_findings.md:2283:932-   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run4/codex_findings.md-2284-933-   304	   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
audits/M0_design/run4/codex_findings.md-2285-934-   305	   178	
audits/M0_design/run4/codex_findings.md-2286-935-   306	   179	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run4/codex_findings.md-2287---
audits/M0_design/run4/codex_findings.md-2288-1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:2289:1020-audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run4/codex_findings.md-2290-1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2291-1022-
audits/M0_design/run4/codex_findings.md-2292-1023-codex
audits/M0_design/run4/codex_findings.md-2293-1024:Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
audits/M0_design/run4/codex_findings.md-2294-1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
audits/M0_design/run4/codex_findings.md-2295-1026-exec
audits/M0_design/run4/codex_findings.md-2296-1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2297-1028- succeeded in 0ms:
--
audits/M0_design/run4/codex_findings.md-2319-1140-     3	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run4/codex_findings.md-2320-1141-     4	
audits/M0_design/run4/codex_findings.md-2321-1142-     5	**Started:** 2026-07-17, from a Slack thread (Vikas Chand ↔ Eric Burns).
audits/M0_design/run4/codex_findings.md-2322-1143-     6	**Goal:** any interesting Rubin/LSST alert (SN-like flagged by Ashley, or GRB-like/orphan-afterglow fast transient) automatically triggers a seeded Fermi-LAT search — (a) TS map + likelihood/upper limit at the alert position, (b) photon triplet/multiplet search for sub-threshold GRB-like signals — and produces a per-alert report.
audits/M0_design/run4/codex_findings.md-2323---
audits/M0_design/run4/codex_findings.md-2324-1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-2325-1250-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-2326-1251-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:2327:1252-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-2328-1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-2329-1254:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-2330-1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-2331-1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-2332-1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-2333-1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:2334:1259-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-2335---
audits/M0_design/run4/codex_findings.md-2336-1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-2337-1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-2338-1263-
audits/M0_design/run4/codex_findings.md:2339:1264-### NEW findings
audits/M0_design/run4/codex_findings.md-2340-1265-
audits/M0_design/run4/codex_findings.md:2341:1266:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:2342:1267:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-2343-1268-
audits/M0_design/run4/codex_findings.md:2344:1269-VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-2345-1270-tokens used
audits/M0_design/run4/codex_findings.md-2346-1271-108,690
audits/M0_design/run4/codex_findings.md-2347-1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run4/codex_findings.md-2348---
audits/M0_design/run4/codex_findings.md-2349-1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run4/codex_findings.md-2350-1277-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run4/codex_findings.md-2351-1278-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run4/codex_findings.md:2352:1279-| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run4/codex_findings.md-2353-1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run4/codex_findings.md-2354-1281:| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run4/codex_findings.md-2355-1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run4/codex_findings.md-2356-1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run4/codex_findings.md-2357-1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run4/codex_findings.md-2358-1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run4/codex_findings.md:2359:1286-| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run4/codex_findings.md-2360---
audits/M0_design/run4/codex_findings.md-2361-1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run4/codex_findings.md-2362-1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run4/codex_findings.md-2363-1290-
audits/M0_design/run4/codex_findings.md:2364:1291-### NEW findings
audits/M0_design/run4/codex_findings.md-2365-1292-
audits/M0_design/run4/codex_findings.md:2366:1293:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run4/codex_findings.md:2367:1294:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run4/codex_findings.md-2368-1295-
audits/M0_design/run4/codex_findings.md:2369:1296-VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-2370-
audits/M0_design/run4/codex_findings.md-2371-exec
audits/M0_design/run4/codex_findings.md-2372-/bin/zsh -lc "nl -ba PROJECT_BRIEF.md | sed -n '65,135p'; nl -ba PROJECT_BRIEF.md | sed -n '220,255p'; nl -ba AUDIT_PROTOCOL.md | sed -n '1,53p'; nl -ba audits/M0_design/run4/MANIFEST.md; nl -ba audits/M0_design/run4/audit_prompt.txt" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2373- succeeded in 0ms:
audits/M0_design/run4/codex_findings.md-2374-    65	
audits/M0_design/run4/codex_findings.md-2375-    66	```
audits/M0_design/run4/codex_findings.md-2376-    67	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
audits/M0_design/run4/codex_findings.md-2377-    68	scheduler/  AlertEvent → per-window LATJobs.
audits/M0_design/run4/codex_findings.md-2378-    69	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
audits/M0_design/run4/codex_findings.md-2379-    70	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
audits/M0_design/run4/codex_findings.md-2380-    71	              W > 0 (else reportable state NO_EXPOSURE).
audits/M0_design/run4/codex_findings.md-2381-    72	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
audits/M0_design/run4/codex_findings.md-2382-    73	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
audits/M0_design/run4/codex_findings.md-2383-    74	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
audits/M0_design/run4/codex_findings.md-2384-    75	              spec). Runs before that are PROVISIONAL.
audits/M0_design/run4/codex_findings.md:2385:    76	            IDENTITY MODEL [N2,N11] — four identities, never conflated:
audits/M0_design/run4/codex_findings.md-2386-    77	              1. EVENT = (diaObjectId, episodeId): ingest eligibility (§5).
audits/M0_design/run4/codex_findings.md-2387-    78	              2. LOGICAL JOB = (event, channel, profile release, window-spec):
audits/M0_design/run4/codex_findings.md-2388-    79	                 the stable handle; window-spec names the T_exp revision it
audits/M0_design/run4/codex_findings.md-2389-    80	                 derives from.
audits/M0_design/run4/codex_findings.md-2390-    81	              3. INPUT REVISION: fingerprint = SHA256 over {data-snapshot hash,
audits/M0_design/run4/codex_findings.md-2391-    82	                 analysis-manifest version, resolved window boundaries,
audits/M0_design/run4/codex_findings.md-2392-    83	                 catalog/calibration versions}. ANY input change ⇒ a new
audits/M0_design/run4/codex_findings.md-2393-    84	                 revision of the same logical job; later revisions supersede
audits/M0_design/run4/codex_findings.md-2394-    85	                 earlier ones (supersession recorded, all revisions kept).
audits/M0_design/run4/codex_findings.md-2395-    86	              4. ATTEMPT: unique execution id (UUID). Retries of the SAME
audits/M0_design/run4/codex_findings.md-2396-    87	                 revision are new attempts — they cannot collide.
audits/M0_design/run4/codex_findings.md:2397:    88	            ORTHOGONAL FIELDS [N8,N11]:
audits/M0_design/run4/codex_findings.md-2398-    89	              lifecycle (per attempt): QUEUED → RUNNING → DONE
audits/M0_design/run4/codex_findings.md-2399-    90	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | INCOMPLETE |
audits/M0_design/run4/codex_findings.md-2400-    91	                FAILED (dead-letter after retry ≤ N attempts)
audits/M0_design/run4/codex_findings.md-2401-    92	              finality (per revision): PROVISIONAL | FINAL (watermark above)
audits/M0_design/run4/codex_findings.md-2402-    93	              A report presents the (finality, outcome) of the newest
audits/M0_design/run4/codex_findings.md-2403-    94	              unsuperseded revision, with a superseded-revision pointer.
audits/M0_design/run4/codex_findings.md-2404-    95	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
audits/M0_design/run4/codex_findings.md-2405-    96	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
--
audits/M0_design/run4/codex_findings.md-2419-   110	            normalization resting at its non-negative lower boundary is the EXPECTED
audits/M0_design/run4/codex_findings.md-2420-   111	            null outcome and routes to the UL path, not FAILED.
audits/M0_design/run4/codex_findings.md-2421-   112	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run4/codex_findings.md-2422-   113	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run4/codex_findings.md-2423-   114	            carries: data horizon, input checksums, manifest version, the revision's
audits/M0_design/run4/codex_findings.md-2424-   115	            finality + the attempt's outcome (all combinations of §4 renderable
audits/M0_design/run4/codex_findings.md-2425-   116	            [N8]), supersession pointer, trials context  [F11,F12]
audits/M0_design/run4/codex_findings.md-2426-   117	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run4/codex_findings.md:2427:   118	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run4/codex_findings.md-2428-   119	```
audits/M0_design/run4/codex_findings.md-2429-   120	
audits/M0_design/run4/codex_findings.md-2430-   121	## 5. Identity, time, and schemas [F9]
audits/M0_design/run4/codex_findings.md-2431-   122	
audits/M0_design/run4/codex_findings.md-2432-   123	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run4/codex_findings.md-2433-   124	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run4/codex_findings.md-2434-   125	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
audits/M0_design/run4/codex_findings.md-2435-   126	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
--
audits/M0_design/run4/codex_findings.md-2452-   227	
audits/M0_design/run4/codex_findings.md-2453-   228	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run4/codex_findings.md-2454-   229	
audits/M0_design/run4/codex_findings.md-2455-   230	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
audits/M0_design/run4/codex_findings.md-2456-   231	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
audits/M0_design/run4/codex_findings.md-2457-   232	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
audits/M0_design/run4/codex_findings.md-2458-   233	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
audits/M0_design/run4/codex_findings.md-2459-   234	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
audits/M0_design/run4/codex_findings.md:2460:   235	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
audits/M0_design/run4/codex_findings.md-2461-   236	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
audits/M0_design/run4/codex_findings.md-2462-   237	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
audits/M0_design/run4/codex_findings.md-2463-   238	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
audits/M0_design/run4/codex_findings.md-2464-   239	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
audits/M0_design/run4/codex_findings.md-2465-   240	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
audits/M0_design/run4/codex_findings.md-2466-   241	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
audits/M0_design/run4/codex_findings.md-2467-   242	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
audits/M0_design/run4/codex_findings.md:2468:   243	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
audits/M0_design/run4/codex_findings.md-2469-   244	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
audits/M0_design/run4/codex_findings.md-2470-   245	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
audits/M0_design/run4/codex_findings.md:2471:   246	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run4/codex_findings.md-2472-   247	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
audits/M0_design/run4/codex_findings.md:2473:   248	N12→header + protocol-version labels · F9→§5 ordering authority + classification
audits/M0_design/run4/codex_findings.md:2474:   249	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
audits/M0_design/run4/codex_findings.md-2475-   250	bundle: manifest-bound prompt + instantiated rerun command.
audits/M0_design/run4/codex_findings.md-2476-   251	
audits/M0_design/run4/codex_findings.md-2477-   252	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run4/codex_findings.md-2478-   253	
audits/M0_design/run4/codex_findings.md-2479-   254	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run4/codex_findings.md-2480-   255	early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run4/codex_findings.md-2481-     1	# Audit protocol — Codex gate on every milestone (v3)
audits/M0_design/run4/codex_findings.md-2482-     2	
audits/M0_design/run4/codex_findings.md:2483:     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
audits/M0_design/run4/codex_findings.md-2484-     4	(per-run immutability; concrete background invocation).
audits/M0_design/run4/codex_findings.md-2485-     5	
audits/M0_design/run4/codex_findings.md:2486:     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run4/codex_findings.md-2487-     7	
audits/M0_design/run4/codex_findings.md:2488:     8	## Per-run immutable bundles [N7]
audits/M0_design/run4/codex_findings.md-2489-     9	
audits/M0_design/run4/codex_findings.md-2490-    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
audits/M0_design/run4/codex_findings.md-2491-    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
audits/M0_design/run4/codex_findings.md-2492-    12	into an audited run):
audits/M0_design/run4/codex_findings.md-2493-    13	
audits/M0_design/run4/codex_findings.md-2494-    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
audits/M0_design/run4/codex_findings.md-2495-    15	   PROJECT_BRIEF §9**, plus the audit question.
audits/M0_design/run4/codex_findings.md-2496-    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
--
audits/M0_design/run4/codex_findings.md-2542-     9	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
audits/M0_design/run4/codex_findings.md-2543-    10	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
audits/M0_design/run4/codex_findings.md-2544-    11	3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
audits/M0_design/run4/codex_findings.md-2545-    12	
audits/M0_design/run4/codex_findings.md-2546-    13	Exact rerun command (from project root):
audits/M0_design/run4/codex_findings.md-2547-    14	  codex exec --skip-git-repo-check --sandbox read-only "$(cat audits/M0_design/run4/audit_prompt.txt; echo; echo MANIFEST_SHA256=$(shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d\" \" -f1))" < /dev/null > audits/M0_design/run4/codex_findings.md 2>&1
audits/M0_design/run4/codex_findings.md-2548-    15	Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)
audits/M0_design/run4/codex_findings.md-2549-     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 4. Bundle: audits/M0_design/run4/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md). Read PROJECT_BRIEF.md (v4), AUDIT_PROTOCOL.md (v3), and the prior findings (audits/M0_design/run1/codex_findings.md, run2/codex_findings.md, run3/codex_findings.md).
audits/M0_design/run4/codex_findings.md:2550:     2	TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run4/codex_findings.md:2551:     3	OUTPUT: short resolution table (N11, F9, F14, F15/N7, N8, N12), any NEW findings (numbered, severity, one-line action), final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run4/codex_findings.md-2552-
audits/M0_design/run4/codex_findings.md-2553-exec
audits/M0_design/run4/codex_findings.md-2554-/bin/zsh -lc "git diff --no-index -- audits/M0_design/run3/MANIFEST.md audits/M0_design/run4/MANIFEST.md >/dev/null 2>&1 || true; diff -u <(sed -n '1,400p' audits/M0_design/run3/codex_findings.md | sed -n '156,382p' | sed 's/"'^ *[0-9]*'"\\t//') PROJECT_BRIEF.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run4/codex_findings.md-2555- exited 2 in 4390ms:
audits/M0_design/run4/codex_findings.md-2556-diff: /dev/fd/11: Operation not permitted
audits/M0_design/run4/codex_findings.md-2557-
audits/M0_design/run4/codex_findings.md-2558-codex
audits/M0_design/run4/codex_findings.md-2559-The substantive split is clear: retries now have distinct UUID attempts, but two identity inputs and one unscheduled-state path remain contradictory. I’m doing one final check of the stored rerun command itself, because the audit-mechanics finding turns on whether its quoting actually appends the manifest hash.
--
audits/M0_design/run4/codex_findings.md-2581-+ cut '-d"' '"' -f1
audits/M0_design/run4/codex_findings.md-2582-usage: cut -b list [-n] [file ...]
audits/M0_design/run4/codex_findings.md-2583-       cut -c list [file ...]
audits/M0_design/run4/codex_findings.md-2584-       cut -f list [-s] [-w | -d delim] [file ...]
audits/M0_design/run4/codex_findings.md-2585-
audits/M0_design/run4/codex_findings.md-2586-codex
audits/M0_design/run4/codex_findings.md-2587-All manifest-listed hashes match, including `MANIFEST_SHA256=093269ad…15c9d7`.
audits/M0_design/run4/codex_findings.md-2588-
audits/M0_design/run4/codex_findings.md:2589:| Finding | Status | Assessment |
audits/M0_design/run4/codex_findings.md-2590-|---|---|---|
audits/M0_design/run4/codex_findings.md:2591:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
audits/M0_design/run4/codex_findings.md-2592-| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
audits/M0_design/run4/codex_findings.md-2593-| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
audits/M0_design/run4/codex_findings.md:2594:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
audits/M0_design/run4/codex_findings.md:2595:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
audits/M0_design/run4/codex_findings.md:2596:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
audits/M0_design/run4/codex_findings.md-2597-
audits/M0_design/run4/codex_findings.md-2598-Blocking action: keep the logical window slot stable across `T_exp` updates, hash a canonical complete execution-input record including seed/event state, model `INCOMPLETE` at ingest level, and separate failed attempts from revision-level retry exhaustion.
audits/M0_design/run4/codex_findings.md-2599-
audits/M0_design/run4/codex_findings.md:2600:NEW findings: None; the remaining defects are failures to fully resolve existing findings.
audits/M0_design/run4/codex_findings.md-2601-
audits/M0_design/run4/codex_findings.md:2602:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md-2603-tokens used
audits/M0_design/run4/codex_findings.md-2604-147,140
audits/M0_design/run4/codex_findings.md-2605-All manifest-listed hashes match, including `MANIFEST_SHA256=093269ad…15c9d7`.
audits/M0_design/run4/codex_findings.md-2606-
audits/M0_design/run4/codex_findings.md:2607:| Finding | Status | Assessment |
audits/M0_design/run4/codex_findings.md-2608-|---|---|---|
audits/M0_design/run4/codex_findings.md:2609:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
audits/M0_design/run4/codex_findings.md-2610-| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
audits/M0_design/run4/codex_findings.md-2611-| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
audits/M0_design/run4/codex_findings.md:2612:| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
audits/M0_design/run4/codex_findings.md:2613:| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
audits/M0_design/run4/codex_findings.md:2614:| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
audits/M0_design/run4/codex_findings.md-2615-
audits/M0_design/run4/codex_findings.md-2616-Blocking action: keep the logical window slot stable across `T_exp` updates, hash a canonical complete execution-input record including seed/event state, model `INCOMPLETE` at ingest level, and separate failed attempts from revision-level retry exhaustion.
audits/M0_design/run4/codex_findings.md-2617-
audits/M0_design/run4/codex_findings.md:2618:NEW findings: None; the remaining defects are failures to fully resolve existing findings.
audits/M0_design/run4/codex_findings.md-2619-
audits/M0_design/run4/codex_findings.md:2620:VERDICT: FAIL (blocking findings: 1)
--
audits/M0_design/run1/codex_findings.md-6-provider: openai
audits/M0_design/run1/codex_findings.md-7-approval: never
audits/M0_design/run1/codex_findings.md-8-sandbox: read-only
audits/M0_design/run1/codex_findings.md-9-reasoning effort: ultra
audits/M0_design/run1/codex_findings.md-10-reasoning summaries: none
audits/M0_design/run1/codex_findings.md-11-session id: 019f70c6-c0f5-7c92-a029-c337621f4c8d
audits/M0_design/run1/codex_findings.md-12---------
audits/M0_design/run1/codex_findings.md-13-user
audits/M0_design/run1/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run1/codex_findings.md-15-codex
audits/M0_design/run1/codex_findings.md-16-I’ll audit the brief against the protocol and M0 spec, then independently check the implementation architecture, milestone ordering, and time-sensitive LAT/broker assumptions against primary sources. I’ll report only actionable findings and the required verdict.
audits/M0_design/run1/codex_findings.md-17-exec
audits/M0_design/run1/codex_findings.md-18-/bin/zsh -lc "wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/SPEC.md && sed -n '1,240p' PROJECT_BRIEF.md && sed -n '1,240p' AUDIT_PROTOCOL.md && sed -n '1,280p' audits/M0_design/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run1/codex_findings.md-19- succeeded in 0ms:
audits/M0_design/run1/codex_findings.md-20-      87 PROJECT_BRIEF.md
audits/M0_design/run1/codex_findings.md-21-      31 AUDIT_PROTOCOL.md
audits/M0_design/run1/codex_findings.md-22-       5 audits/M0_design/SPEC.md
--
audits/M0_design/run1/codex_findings.md-1005-    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run1/codex_findings.md-1006-
audits/M0_design/run1/codex_findings.md-1007-15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run1/codex_findings.md-1008-    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run1/codex_findings.md-1009-
audits/M0_design/run1/codex_findings.md-1010-16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run1/codex_findings.md-1011-    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run1/codex_findings.md-1012-
audits/M0_design/run1/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run1/codex_findings.md-1014-tokens used
audits/M0_design/run1/codex_findings.md-1015-197,310
audits/M0_design/run1/codex_findings.md-1016-1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
audits/M0_design/run1/codex_findings.md-1017-   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.
audits/M0_design/run1/codex_findings.md-1018-
audits/M0_design/run1/codex_findings.md-1019-2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
audits/M0_design/run1/codex_findings.md-1020-   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.
audits/M0_design/run1/codex_findings.md-1021-
--
audits/M0_design/run1/codex_findings.md-1056-    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run1/codex_findings.md-1057-
audits/M0_design/run1/codex_findings.md-1058-15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run1/codex_findings.md-1059-    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run1/codex_findings.md-1060-
audits/M0_design/run1/codex_findings.md-1061-16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run1/codex_findings.md-1062-    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run1/codex_findings.md-1063-
audits/M0_design/run1/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
--
audits/M0_design/run3/codex_findings.md-7-approval: never
audits/M0_design/run3/codex_findings.md-8-sandbox: read-only
audits/M0_design/run3/codex_findings.md-9-reasoning effort: ultra
audits/M0_design/run3/codex_findings.md-10-reasoning summaries: none
audits/M0_design/run3/codex_findings.md-11-session id: 019f70f5-9884-7171-a519-f6d17516d6b7
audits/M0_design/run3/codex_findings.md-12---------
audits/M0_design/run3/codex_findings.md-13-user
audits/M0_design/run3/codex_findings.md-14-You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
audits/M0_design/run3/codex_findings.md:15:TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
audits/M0_design/run3/codex_findings.md:16:OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run3/codex_findings.md-17-codex
audits/M0_design/run3/codex_findings.md-18-I’ll verify the pinned bundle first, then assess every run-2 blocker against v3 and independently scan the new design content for defects that could corrupt M1a/M1b. I’ll apply the stated design-stage deferral rule strictly.
audits/M0_design/run3/codex_findings.md-19-exec
audits/M0_design/run3/codex_findings.md-20-/bin/zsh -lc "pwd && rg --files audits/M0_design/run3 audits/M0_design/run2 audits/M0_design/run1 | sort && rg --files | rg '("'^|/)(PROJECT_BRIEF|AUDIT_PROTOCOL|PROJECT_BRIEF_v1)'"\\.md"'$'"'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-21- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md-22-/Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-23-audits/M0_design/run1/SPEC.md
audits/M0_design/run3/codex_findings.md-24-audits/M0_design/run1/codex_findings.md
--
audits/M0_design/run3/codex_findings.md-71- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md-72-     1	# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
audits/M0_design/run3/codex_findings.md-73-     2	
audits/M0_design/run3/codex_findings.md-74-     3	> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run3/codex_findings.md-75-     4	
audits/M0_design/run3/codex_findings.md-76-     5	Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
audits/M0_design/run3/codex_findings.md-77-     6	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
audits/M0_design/run3/codex_findings.md-78-     7	audit runs 1 (15 blocking) and 2 (11 blocking).
audits/M0_design/run3/codex_findings.md:79:     8	Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
audits/M0_design/run3/codex_findings.md-80-     9	new findings (N1-N10) in substance; is anything newly broken; is the design now fit
audits/M0_design/run3/codex_findings.md-81-    10	to start M1a? Design-stage PASS standard: deferred implementation details are
audits/M0_design/run3/codex_findings.md-82-    11	acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run3/codex_findings.md-83-     1	# M0 run-3 known limits (v3 brief)
audits/M0_design/run3/codex_findings.md-84-     2	
audits/M0_design/run3/codex_findings.md-85-     3	1. Broker contract details remain doc-derived until M4 registration (config-discovery
audits/M0_design/run3/codex_findings.md-86-     4	   + canaries mandated in §1).
audits/M0_design/run3/codex_findings.md-87-     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
--
audits/M0_design/run3/codex_findings.md-94-    12	6. The v2->v3 revision was again written by the assistant that wrote v1/v2 — check
audits/M0_design/run3/codex_findings.md-95-    13	   substance over wording, especially the finality watermark (N1), job-revision
audits/M0_design/run3/codex_findings.md-96-    14	   identity (N2), and the M4/M5 sampling fixes (N5).
audits/M0_design/run3/codex_findings.md-97-    15	7. SPEC/MANIFEST/immutable-run-dir mechanics are NEW in protocol v3 — this run 3 is
audits/M0_design/run3/codex_findings.md-98-    16	   their first use; run1/run2 dirs were restructured retroactively (original findings
audits/M0_design/run3/codex_findings.md-99-    17	   files preserved unmodified).
audits/M0_design/run3/codex_findings.md-100-     1	# Audit protocol — Codex gate on every milestone (v3)
audits/M0_design/run3/codex_findings.md-101-     2	
audits/M0_design/run3/codex_findings.md:102:     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
audits/M0_design/run3/codex_findings.md-103-     4	(per-run immutability; concrete background invocation).
audits/M0_design/run3/codex_findings.md-104-     5	
audits/M0_design/run3/codex_findings.md:105:     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run3/codex_findings.md-106-     7	
audits/M0_design/run3/codex_findings.md:107:     8	## Per-run immutable bundles [N7]
audits/M0_design/run3/codex_findings.md-108-     9	
audits/M0_design/run3/codex_findings.md-109-    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
audits/M0_design/run3/codex_findings.md-110-    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
audits/M0_design/run3/codex_findings.md-111-    12	into an audited run):
audits/M0_design/run3/codex_findings.md-112-    13	
audits/M0_design/run3/codex_findings.md-113-    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
audits/M0_design/run3/codex_findings.md-114-    15	   PROJECT_BRIEF §9**, plus the audit question.
audits/M0_design/run3/codex_findings.md-115-    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
--
audits/M0_design/run3/codex_findings.md-149-    50	## Division of labor
audits/M0_design/run3/codex_findings.md-150-    51	
audits/M0_design/run3/codex_findings.md-151-    52	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
audits/M0_design/run3/codex_findings.md-152-    53	Vikas arbitrates.
audits/M0_design/run3/codex_findings.md-153-     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run3/codex_findings.md-154-     2	
audits/M0_design/run3/codex_findings.md-155-     3	**v3 — 2026-07-17.** v2 responded to audit run 1 (FAIL, 15 blocking); v3 responds to
audits/M0_design/run3/codex_findings.md-156-     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run3/codex_findings.md:157:     5	F1/F9/F14/F15 + new N1–N10). Finding→section map in §10.
audits/M0_design/run3/codex_findings.md-158-     6	v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`; v2 recoverable from the run-2 audit log.
audits/M0_design/run3/codex_findings.md-159-     7	
audits/M0_design/run3/codex_findings.md-160-     8	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
audits/M0_design/run3/codex_findings.md-161-     9	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
audits/M0_design/run3/codex_findings.md-162-    10	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
audits/M0_design/run3/codex_findings.md-163-    11	produce versioned, reproducible per-alert reports.
audits/M0_design/run3/codex_findings.md-164-    12	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
audits/M0_design/run3/codex_findings.md-165-    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
--
audits/M0_design/run3/codex_findings.md-249-    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
audits/M0_design/run3/codex_findings.md-250-    98	            normalization resting at its non-negative lower boundary is the EXPECTED
audits/M0_design/run3/codex_findings.md-251-    99	            null outcome and routes to the UL path, not FAILED.
audits/M0_design/run3/codex_findings.md-252-   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run3/codex_findings.md-253-   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run3/codex_findings.md-254-   102	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run3/codex_findings.md-255-   103	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run3/codex_findings.md-256-   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run3/codex_findings.md:257:   105	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run3/codex_findings.md-258-   106	```
audits/M0_design/run3/codex_findings.md-259-   107	
audits/M0_design/run3/codex_findings.md-260-   108	## 5. Identity, time, and schemas [F9]
audits/M0_design/run3/codex_findings.md-261-   109	
audits/M0_design/run3/codex_findings.md-262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run3/codex_findings.md-263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run3/codex_findings.md-264-   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
audits/M0_design/run3/codex_findings.md-265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
--
audits/M0_design/run3/codex_findings.md-358-   206	
audits/M0_design/run3/codex_findings.md-359-   207	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run3/codex_findings.md-360-   208	
audits/M0_design/run3/codex_findings.md-361-   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
audits/M0_design/run3/codex_findings.md-362-   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
audits/M0_design/run3/codex_findings.md-363-   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
audits/M0_design/run3/codex_findings.md-364-   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
audits/M0_design/run3/codex_findings.md-365-   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
audits/M0_design/run3/codex_findings.md:366:   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
audits/M0_design/run3/codex_findings.md-367-   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
audits/M0_design/run3/codex_findings.md-368-   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
audits/M0_design/run3/codex_findings.md-369-   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
audits/M0_design/run3/codex_findings.md-370-   218	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
audits/M0_design/run3/codex_findings.md-371-   219	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
audits/M0_design/run3/codex_findings.md-372-   220	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
audits/M0_design/run3/codex_findings.md-373-   221	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
audits/M0_design/run3/codex_findings.md:374:   222	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
audits/M0_design/run3/codex_findings.md-375-   223	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
audits/M0_design/run3/codex_findings.md-376-   224	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
audits/M0_design/run3/codex_findings.md-377-   225	
audits/M0_design/run3/codex_findings.md-378-   226	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run3/codex_findings.md-379-   227	
audits/M0_design/run3/codex_findings.md-380-   228	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run3/codex_findings.md-381-   229	early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run3/codex_findings.md-382-   230	SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run3/codex_findings.md-383-
audits/M0_design/run3/codex_findings.md-384-exec
audits/M0_design/run3/codex_findings.md:385:/bin/zsh -lc "rg -n '"'^#|''^##|''^###|''^'"\\| (F1|F9|F14|F15|N[0-9]+)|"'^VERDICT|blocking|Partial|PARTIAL|UNRESOLVED|Resolved|RESOLVED'"' audits/M0_design/run2/codex_findings.md | tail -n 240" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-386- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md:387:14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run3/codex_findings.md-388-31:notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
audits/M0_design/run3/codex_findings.md:389:53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run3/codex_findings.md:390:80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run3/codex_findings.md:391:118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run3/codex_findings.md:392:123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run3/codex_findings.md:393:131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run3/codex_findings.md-394-147:    20	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
audits/M0_design/run3/codex_findings.md-395-361:     5	   topics in our notes may be stale. Resolved for real in M4.
audits/M0_design/run3/codex_findings.md-396-375:     1	# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
audits/M0_design/run3/codex_findings.md:397:521:  1013	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run3/codex_findings.md:398:572:  1064	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run3/codex_findings.md-399-583:## No commits yet on main
audits/M0_design/run3/codex_findings.md-400-881:### Per-finding resolution
audits/M0_design/run3/codex_findings.md-401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run3/codex_findings.md-402-886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run3/codex_findings.md-403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run3/codex_findings.md-404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run3/codex_findings.md-405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run3/codex_findings.md-406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run3/codex_findings.md-407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run3/codex_findings.md-408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run3/codex_findings.md-409-893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md-410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run3/codex_findings.md-411-895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run3/codex_findings.md-412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run3/codex_findings.md-413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run3/codex_findings.md-414-898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:415:899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run3/codex_findings.md-416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run3/codex_findings.md:417:902:### New findings
audits/M0_design/run3/codex_findings.md:418:917:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md-419-920:### Per-finding resolution
audits/M0_design/run3/codex_findings.md-420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run3/codex_findings.md-421-925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run3/codex_findings.md-422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run3/codex_findings.md-423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run3/codex_findings.md-424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run3/codex_findings.md-425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run3/codex_findings.md-426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run3/codex_findings.md-427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run3/codex_findings.md-428-932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md-429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run3/codex_findings.md-430-934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run3/codex_findings.md-431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run3/codex_findings.md-432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run3/codex_findings.md-433-937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:434:938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run3/codex_findings.md-435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run3/codex_findings.md:436:941:### New findings
audits/M0_design/run3/codex_findings.md:437:956:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md-438-
audits/M0_design/run3/codex_findings.md-439-exec
audits/M0_design/run3/codex_findings.md-440-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '875,960p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-441- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md-442-   875	Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
audits/M0_design/run3/codex_findings.md-443-   876	  ✓ Read all required M0 v2, run-1, and archived v1 documents
audits/M0_design/run3/codex_findings.md-444-   877	  ✓ Reassess F1–F16 for substantive resolution
audits/M0_design/run3/codex_findings.md-445-   878	  ✓ Audit new v2 content and exit-criteria testability
audits/M0_design/run3/codex_findings.md-446-   879	  ✓ Reconcile evidence and issue final verdict
audits/M0_design/run3/codex_findings.md-447-   880	codex
audits/M0_design/run3/codex_findings.md-448-   881	### Per-finding resolution
audits/M0_design/run3/codex_findings.md-449-   882	
audits/M0_design/run3/codex_findings.md:450:   883	| Finding | Status | Why |
audits/M0_design/run3/codex_findings.md-451-   884	|---|---|---|
audits/M0_design/run3/codex_findings.md-452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run3/codex_findings.md-453-   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run3/codex_findings.md-454-   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run3/codex_findings.md-455-   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run3/codex_findings.md-456-   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run3/codex_findings.md-457-   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run3/codex_findings.md-458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run3/codex_findings.md-459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run3/codex_findings.md-460-   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md-461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run3/codex_findings.md-462-   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run3/codex_findings.md-463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run3/codex_findings.md-464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run3/codex_findings.md-465-   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:466:   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run3/codex_findings.md-467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run3/codex_findings.md-468-   901	
audits/M0_design/run3/codex_findings.md:469:   902	### New findings
audits/M0_design/run3/codex_findings.md-470-   903	
audits/M0_design/run3/codex_findings.md-471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run3/codex_findings.md-472-   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run3/codex_findings.md-473-   906	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run3/codex_findings.md-474-   907	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run3/codex_findings.md-475-   908	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run3/codex_findings.md-476-   909	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run3/codex_findings.md:477:   910	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run3/codex_findings.md-478-   911	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run3/codex_findings.md-479-   912	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run3/codex_findings.md-480-   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run3/codex_findings.md-481-   914	
audits/M0_design/run3/codex_findings.md-482-   915	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run3/codex_findings.md-483-   916	
audits/M0_design/run3/codex_findings.md:484:   917	VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md-485-   918	tokens used
audits/M0_design/run3/codex_findings.md-486-   919	179,890
audits/M0_design/run3/codex_findings.md-487-   920	### Per-finding resolution
audits/M0_design/run3/codex_findings.md-488-   921	
audits/M0_design/run3/codex_findings.md:489:   922	| Finding | Status | Why |
audits/M0_design/run3/codex_findings.md-490-   923	|---|---|---|
audits/M0_design/run3/codex_findings.md-491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run3/codex_findings.md-492-   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run3/codex_findings.md-493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run3/codex_findings.md-494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run3/codex_findings.md-495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run3/codex_findings.md-496-   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run3/codex_findings.md-497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run3/codex_findings.md-498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run3/codex_findings.md-499-   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md-500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run3/codex_findings.md-501-   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run3/codex_findings.md-502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run3/codex_findings.md-503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run3/codex_findings.md-504-   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:505:   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run3/codex_findings.md-506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run3/codex_findings.md-507-   940	
audits/M0_design/run3/codex_findings.md:508:   941	### New findings
audits/M0_design/run3/codex_findings.md-509-   942	
audits/M0_design/run3/codex_findings.md-510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run3/codex_findings.md-511-   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run3/codex_findings.md-512-   945	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run3/codex_findings.md-513-   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run3/codex_findings.md-514-   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run3/codex_findings.md-515-   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run3/codex_findings.md:516:   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run3/codex_findings.md-517-   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run3/codex_findings.md-518-   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run3/codex_findings.md-519-   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run3/codex_findings.md-520-   953	
audits/M0_design/run3/codex_findings.md-521-   954	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run3/codex_findings.md-522-   955	
audits/M0_design/run3/codex_findings.md:523:   956	VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md-524-
audits/M0_design/run3/codex_findings.md-525-exec
audits/M0_design/run3/codex_findings.md:526:/bin/zsh -lc "rg -n '"'^([0-9]+'"\\.)? ?\\*\\*F(1|9|14|15)|F14|F15|capacity|backpressure|vertical slice|durable queue|observability' audits/M0_design/run1/codex_findings.md | tail -n 120" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-527- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md-528-1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/run3/codex_findings.md-529-1005:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run3/codex_findings.md-530-1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/run3/codex_findings.md-531-1056:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run3/codex_findings.md-532-
audits/M0_design/run3/codex_findings.md-533-exec
audits/M0_design/run3/codex_findings.md-534-/bin/zsh -lc "nl -ba audits/M0_design/run3/audit_prompt.txt && shasum -a 256 audits/M0_design/run3/MANIFEST.md audits/M0_design/run3/audit_prompt.txt && stat -f '%N %z bytes %Sm' audits/M0_design/run3/*" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-535- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md-536-     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
audits/M0_design/run3/codex_findings.md:537:     2	TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
audits/M0_design/run3/codex_findings.md:538:     3	OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run3/codex_findings.md-539-4ba4e393576e4f1470e49da1337343bc7c3f47b4fb6644111c14488af94c11e1  audits/M0_design/run3/MANIFEST.md
audits/M0_design/run3/codex_findings.md-540-51758cab739591b9d7e1e742c9f0446e38c9b897ec00918663e0d9f657810722  audits/M0_design/run3/audit_prompt.txt
audits/M0_design/run3/codex_findings.md-541-audits/M0_design/run3/KNOWN_LIMITS.md 1002 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/codex_findings.md-542-audits/M0_design/run3/MANIFEST.md 938 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/codex_findings.md-543-audits/M0_design/run3/SPEC.md 653 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/codex_findings.md-544-audits/M0_design/run3/audit_prompt.txt 1064 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/codex_findings.md-545-audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026
audits/M0_design/run3/codex_findings.md-546-
--
audits/M0_design/run3/codex_findings.md-565-  1005	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run3/codex_findings.md-566-  1006	
audits/M0_design/run3/codex_findings.md-567-  1007	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run3/codex_findings.md-568-  1008	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run3/codex_findings.md-569-  1009	
audits/M0_design/run3/codex_findings.md-570-  1010	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run3/codex_findings.md-571-  1011	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run3/codex_findings.md-572-  1012	
audits/M0_design/run3/codex_findings.md:573:  1013	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run3/codex_findings.md-574-  1014	tokens used
audits/M0_design/run3/codex_findings.md-575-  1015	197,310
audits/M0_design/run3/codex_findings.md-576-  1016	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
audits/M0_design/run3/codex_findings.md-577-  1040	9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
audits/M0_design/run3/codex_findings.md-578-  1041	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
audits/M0_design/run3/codex_findings.md-579-  1042	
audits/M0_design/run3/codex_findings.md-580-  1043	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
audits/M0_design/run3/codex_findings.md-581-  1044	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
--
audits/M0_design/run3/codex_findings.md-593-  1056	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run3/codex_findings.md-594-  1057	
audits/M0_design/run3/codex_findings.md-595-  1058	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run3/codex_findings.md-596-  1059	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run3/codex_findings.md-597-  1060	
audits/M0_design/run3/codex_findings.md-598-  1061	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run3/codex_findings.md-599-  1062	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run3/codex_findings.md-600-  1063	
audits/M0_design/run3/codex_findings.md:601:  1064	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run3/codex_findings.md-602-
audits/M0_design/run3/codex_findings.md-603-codex
audits/M0_design/run3/codex_findings.md-604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
audits/M0_design/run3/codex_findings.md-605-exec
audits/M0_design/run3/codex_findings.md-606-/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-607- succeeded in 0ms:
audits/M0_design/run3/codex_findings.md-608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
audits/M0_design/run3/codex_findings.md-609-     2	
--
audits/M0_design/run3/codex_findings.md-924-   295	   168	
audits/M0_design/run3/codex_findings.md-925-   296	   169	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run3/codex_findings.md-926-   297	   170	
audits/M0_design/run3/codex_findings.md-927-   298	   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
audits/M0_design/run3/codex_findings.md-928-   299	   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
audits/M0_design/run3/codex_findings.md-929-   300	   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
audits/M0_design/run3/codex_findings.md-930-   301	   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
audits/M0_design/run3/codex_findings.md-931-   302	   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run3/codex_findings.md-933-   304	   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
audits/M0_design/run3/codex_findings.md-934-   305	   178	
audits/M0_design/run3/codex_findings.md-935-   306	   179	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run3/codex_findings.md-936-   307	   180	
audits/M0_design/run3/codex_findings.md-937-   308	   181	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run3/codex_findings.md-938-   309	   182	early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run3/codex_findings.md-939-   310	   183	SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run3/codex_findings.md-940-   311	     1	# Audit protocol — Codex gate on every milestone (v2)
audits/M0_design/run3/codex_findings.md-941-   312	     2	
audits/M0_design/run3/codex_findings.md-942-   313	     3	v2 — 2026-07-17, revised per M0 audit finding 15 (reproducibility of the gate itself).
audits/M0_design/run3/codex_findings.md-943-   314	     4	
audits/M0_design/run3/codex_findings.md:944:   315	     5	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run3/codex_findings.md-945-   316	     6	
audits/M0_design/run3/codex_findings.md-946-   317	     7	## Bundle (assembled in `audits/M<N>_<slug>/`, immutable once audited)
audits/M0_design/run3/codex_findings.md-947-   318	     8	
audits/M0_design/run3/codex_findings.md-948-   319	     9	1. `SPEC.md` — what the milestone was to deliver (copied from PROJECT_BRIEF §9).
audits/M0_design/run3/codex_findings.md-949-   320	    10	2. `KNOWN_LIMITS.md` — **mandatory, every milestone** — what we already know is
audits/M0_design/run3/codex_findings.md-950-   321	    11	   imperfect or deferred, so the auditor digs deeper, not shallower.
audits/M0_design/run3/codex_findings.md-951-   322	    12	3. The artifacts: design doc, or code + test outputs + regression results.
audits/M0_design/run3/codex_findings.md-952-   323	    13	4. `MANIFEST.md` — exact rerun commands for every claimed result; SHA256 of every
--
audits/M0_design/run3/codex_findings.md-1002--Facts in the brief were researched 2026-07-17 with sources cited inline.
audits/M0_design/run3/codex_findings.md-1003-+# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
audits/M0_design/run3/codex_findings.md-1004-+
audits/M0_design/run3/codex_findings.md-1005-+> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
audits/M0_design/run3/codex_findings.md-1006-+
audits/M0_design/run3/codex_findings.md-1007-+Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
audits/M0_design/run3/codex_findings.md-1008-+milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
audits/M0_design/run3/codex_findings.md-1009-+audit runs 1 (15 blocking) and 2 (11 blocking).
audits/M0_design/run3/codex_findings.md:1010:+Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
audits/M0_design/run3/codex_findings.md-1011-+new findings (N1-N10) in substance; is anything newly broken; is the design now fit
audits/M0_design/run3/codex_findings.md-1012-+to start M1a? Design-stage PASS standard: deferred implementation details are
audits/M0_design/run3/codex_findings.md-1013-+acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run3/codex_findings.md-1014-PROJECT_BRIEF.md:4:run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run3/codex_findings.md-1015-PROJECT_BRIEF.md:13:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run3/codex_findings.md-1016-PROJECT_BRIEF.md:104:audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run3/codex_findings.md-1017-audits/M0_design/run3/codex_findings.md:156:     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
audits/M0_design/run3/codex_findings.md-1018-audits/M0_design/run3/codex_findings.md:165:    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run3/codex_findings.md-1019-audits/M0_design/run3/codex_findings.md:256:   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run3/codex_findings.md:1020:audits/M0_design/run3/codex_findings.md:932:   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run3/codex_findings.md-1021-audits/M0_design/run3/codex_findings.md:989:/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-1022-
audits/M0_design/run3/codex_findings.md-1023-codex
audits/M0_design/run3/codex_findings.md-1024-Substantively, the dual FT1/FT2 readiness gate and the M1a vertical slice are now present. The remaining close calls are contract-level: whether episode/job revision identity is deterministic enough to freeze in M1a, and whether the single state enum cleanly represents provisional versus terminal non-analysis outcomes.
audits/M0_design/run3/codex_findings.md-1025-2026-07-17T16:48:00.830679Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
audits/M0_design/run3/codex_findings.md-1026-exec
audits/M0_design/run3/codex_findings.md-1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run3/codex_findings.md-1028- succeeded in 0ms:
--
audits/M0_design/run3/codex_findings.md-1064-   210	    83	            "detection" must beat the known-source hypothesis  [F3]
audits/M0_design/run3/codex_findings.md-1065-   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
audits/M0_design/run3/codex_findings.md-1066-   212	    85	            state=FAILED, never a silent UL  [F10]
audits/M0_design/run3/codex_findings.md-1067-   213	    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run3/codex_findings.md-1068-   214	    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run3/codex_findings.md-1069-   215	    88	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run3/codex_findings.md-1070-   216	    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run3/codex_findings.md-1071-   217	    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run3/codex_findings.md:1072:   218	    91	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run3/codex_findings.md-1073-   219	    92	```
audits/M0_design/run3/codex_findings.md-1074-   220	    93	
audits/M0_design/run3/codex_findings.md-1075-   221	    94	## 5. Identity, time, and schemas [F9]
audits/M0_design/run3/codex_findings.md-1076-   222	    95	
audits/M0_design/run3/codex_findings.md-1077-   223	    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run3/codex_findings.md-1078-   224	    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run3/codex_findings.md-1079-   225	    98	  every derived time names its scale.
audits/M0_design/run3/codex_findings.md-1080-   226	    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
--
audits/M0_design/run3/codex_findings.md-1244-codex
audits/M0_design/run3/codex_findings.md-1245-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run3/codex_findings.md-1246-
audits/M0_design/run3/codex_findings.md-1247-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run3/codex_findings.md-1248-|---|---|---|
audits/M0_design/run3/codex_findings.md-1249-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run3/codex_findings.md-1250-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run3/codex_findings.md-1251-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run3/codex_findings.md:1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run3/codex_findings.md-1253-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run3/codex_findings.md-1254-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run3/codex_findings.md-1255-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run3/codex_findings.md-1256-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run3/codex_findings.md-1257-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run3/codex_findings.md-1258-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run3/codex_findings.md:1259:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run3/codex_findings.md-1260-| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run3/codex_findings.md-1261-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run3/codex_findings.md-1262-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run3/codex_findings.md-1263-
audits/M0_design/run3/codex_findings.md:1264:### NEW findings
audits/M0_design/run3/codex_findings.md-1265-
audits/M0_design/run3/codex_findings.md:1266:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run3/codex_findings.md:1267:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run3/codex_findings.md-1268-
audits/M0_design/run3/codex_findings.md:1269:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run3/codex_findings.md-1270-tokens used
audits/M0_design/run3/codex_findings.md-1271-108,690
audits/M0_design/run3/codex_findings.md-1272-All seven SHA256 values in `MANIFEST.md` match the audited files.
audits/M0_design/run3/codex_findings.md-1273-
audits/M0_design/run3/codex_findings.md-1274-| Run-2 item | Status | Substantive assessment |
audits/M0_design/run3/codex_findings.md-1275-|---|---|---|
audits/M0_design/run3/codex_findings.md-1276-| F1 | RESOLVED | Run conditions now require both FT1 and FT2 horizons through `W_end`, plus positive quality-filtered exposure. |
audits/M0_design/run3/codex_findings.md-1277-| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
audits/M0_design/run3/codex_findings.md-1278-| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
audits/M0_design/run3/codex_findings.md:1279:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
audits/M0_design/run3/codex_findings.md-1280-| N1 | RESOLVED | One dual-horizon `W_end + 72 h` watermark consistently anchors finality and the M5 SLO; 72 hours matches the [FSSC system specification](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html). |
audits/M0_design/run3/codex_findings.md-1281-| N2 | PARTIAL | Stable logical jobs and hash-keyed revisions are added, but “each execution” is keyed by input snapshot: identical-input retries collide, and revised `T_exp`/window inputs are not explicitly included in the fingerprint. |
audits/M0_design/run3/codex_findings.md-1282-| N3 | RESOLVED | Target normalization at its null lower boundary now correctly enters the UL path, while invalid nuisance/model fits fail closed. |
audits/M0_design/run3/codex_findings.md-1283-| N4 | RESOLVED | Minimum eligibility, quarantine, enrichment timeout, `INCOMPLETE`, and no-scheduling behavior are specified. |
audits/M0_design/run3/codex_findings.md-1284-| N5 | RESOLVED | Threshold freezing, minimum samples, deterministic re-brightening replay, and fake-clock long-window tests are present. |
audits/M0_design/run3/codex_findings.md-1285-| N6 | RESOLVED | M2a must freeze named positives, efficiency/CI minima, held-out-null rules, and diagnostic tolerances before M2b. |
audits/M0_design/run3/codex_findings.md:1286:| N7 | PARTIAL | Per-run immutability is structurally fixed, but the stored prompt omits the manifest SHA required by protocol v3. |
audits/M0_design/run3/codex_findings.md-1287-| N8 | PARTIAL | The five-state enum and M3 coverage exist, but `report/` still lists only three states and the model conflates finality, outcomes, and states of unscheduled events. |
audits/M0_design/run3/codex_findings.md-1288-| N9 | RESOLVED | The protocol now provides a concrete background command, output redirection, PID capture, and targeted monitoring. |
audits/M0_design/run3/codex_findings.md-1289-| N10 | RESOLVED | Explicit `PROFILE_*-r1`/`r2` identifiers remove the original release ambiguity; M1b’s generic names are nonblocking shorthand. |
audits/M0_design/run3/codex_findings.md-1290-
audits/M0_design/run3/codex_findings.md:1291:### NEW findings
audits/M0_design/run3/codex_findings.md-1292-
audits/M0_design/run3/codex_findings.md:1293:1. **N11 — major, blocking:** The new identity/state contract conflates logical jobs, immutable input revisions, and retry attempts, which would corrupt the M1a queue and schemas. **Action:** define separate ingest eligibility, logical-job, complete-input revision, and unique-attempt identities, with orthogonal lifecycle/finality/outcome fields, before M1a schema freeze.
audits/M0_design/run3/codex_findings.md:1294:2. **N12 — minor:** [PROJECT_BRIEF.md](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:4) points to a nonexistent run-2 path and still labels the current audit protocol as v2. **Action:** correct the findings path and all stale protocol/revision labels.
audits/M0_design/run3/codex_findings.md-1295-
audits/M0_design/run3/codex_findings.md:1296:VERDICT: FAIL (blocking findings: 1)
--
audits/M0_design/run2/codex_findings.md-6-provider: openai
audits/M0_design/run2/codex_findings.md-7-approval: never
audits/M0_design/run2/codex_findings.md-8-sandbox: read-only
audits/M0_design/run2/codex_findings.md-9-reasoning effort: ultra
audits/M0_design/run2/codex_findings.md-10-reasoning summaries: none
audits/M0_design/run2/codex_findings.md-11-session id: 019f70e2-676c-7f41-bc0f-36677842fe43
audits/M0_design/run2/codex_findings.md-12---------
audits/M0_design/run2/codex_findings.md-13-user
audits/M0_design/run2/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
audits/M0_design/run2/codex_findings.md-15-codex
audits/M0_design/run2/codex_findings.md-16-I’ll re-audit the required documents against the original 16 findings, while separately stress-testing new v2 content and exit-criteria testability. I’ll treat wording-only fixes as unresolved unless the plan, interfaces, or acceptance checks actually changed.
audits/M0_design/run2/codex_findings.md-17-  → Read all required M0 v2, run-1, and archived v1 documents
audits/M0_design/run2/codex_findings.md-18-  • Reassess F1–F16 for substantive resolution
audits/M0_design/run2/codex_findings.md-19-  • Audit new v2 content and exit-criteria testability
audits/M0_design/run2/codex_findings.md-20-  • Reconcile evidence and issue final verdict
audits/M0_design/run2/codex_findings.md-21-exec
audits/M0_design/run2/codex_findings.md-22-/bin/zsh -lc "wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/SPEC.md audits/M0_design/KNOWN_LIMITS.md audits/M0_design/codex_findings.md notes/archive/PROJECT_BRIEF_v1.md && rg -n '"'^#{1,6} |''^F[0-9]+|''^N[0-9]+|VERDICT|exit|Exit|accept|Acceptance|milestone|Milestone'"' PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/SPEC.md audits/M0_design/KNOWN_LIMITS.md audits/M0_design/codex_findings.md notes/archive/PROJECT_BRIEF_v1.md" in /Users/salim/Desktop/Projects/RubinLAT
--
audits/M0_design/run2/codex_findings.md-34-notes/archive/PROJECT_BRIEF_v1.md:13:## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
audits/M0_design/run2/codex_findings.md-35-notes/archive/PROJECT_BRIEF_v1.md:24:## 2. Prior art we adapt (not reinvent)
audits/M0_design/run2/codex_findings.md-36-notes/archive/PROJECT_BRIEF_v1.md:31:## 3. What we reuse from LAT_Localization_Systematics
audits/M0_design/run2/codex_findings.md-37-notes/archive/PROJECT_BRIEF_v1.md:41:## 4. Architecture (five modules)
audits/M0_design/run2/codex_findings.md-38-notes/archive/PROJECT_BRIEF_v1.md:60:## 5. Milestones (each ends with a Codex audit gate)
audits/M0_design/run2/codex_findings.md-39-notes/archive/PROJECT_BRIEF_v1.md:70:## 6. Risks / open questions
audits/M0_design/run2/codex_findings.md-40-notes/archive/PROJECT_BRIEF_v1.md:78:## 7. Layout
audits/M0_design/run2/codex_findings.md-41-AUDIT_PROTOCOL.md:1:# Audit protocol — Codex gate on every milestone (v2)
audits/M0_design/run2/codex_findings.md:42:AUDIT_PROTOCOL.md:5:**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run2/codex_findings.md-43-AUDIT_PROTOCOL.md:7:## Bundle (assembled in `audits/M<N>_<slug>/`, immutable once audited)
audits/M0_design/run2/codex_findings.md-44-AUDIT_PROTOCOL.md:9:1. `SPEC.md` — what the milestone was to deliver (copied from PROJECT_BRIEF §9).
audits/M0_design/run2/codex_findings.md-45-AUDIT_PROTOCOL.md:10:2. `KNOWN_LIMITS.md` — **mandatory, every milestone** — what we already know is
audits/M0_design/run2/codex_findings.md-46-AUDIT_PROTOCOL.md:18:## Running the audit
audits/M0_design/run2/codex_findings.md-47-AUDIT_PROTOCOL.md:31:## Loop
audits/M0_design/run2/codex_findings.md-48-AUDIT_PROTOCOL.md:34:(`_run2`, `_run3`, … — every findings file kept) → on PASS, mark the milestone ✅ in
audits/M0_design/run2/codex_findings.md-49-AUDIT_PROTOCOL.md:38:## Division of labor
audits/M0_design/run2/codex_findings.md-50-audits/M0_design/KNOWN_LIMITS.md:1:# M0 known limits (v2 brief) — for the auditor
audits/M0_design/run2/codex_findings.md-51-audits/M0_design/SPEC.md:2:milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
audits/M0_design/run2/codex_findings.md-52-PROJECT_BRIEF.md:1:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run2/codex_findings.md:53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run2/codex_findings.md-54-PROJECT_BRIEF.md:12:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run2/codex_findings.md-55-PROJECT_BRIEF.md:16:## 1. Verified operational constraints (researched 2026-07-17; sources inline)
audits/M0_design/run2/codex_findings.md-56-PROJECT_BRIEF.md:41:## 2. Prior art (adapt, don't invent)
audits/M0_design/run2/codex_findings.md-57-PROJECT_BRIEF.md:47:unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
audits/M0_design/run2/codex_findings.md-58-PROJECT_BRIEF.md:52:## 3. Science channels — reference epochs differ [F2]
audits/M0_design/run2/codex_findings.md-59-PROJECT_BRIEF.md:62:## 4. Architecture
audits/M0_design/run2/codex_findings.md-60-PROJECT_BRIEF.md:94:## 5. Identity, time, and schemas [F9]
audits/M0_design/run2/codex_findings.md-61-PROJECT_BRIEF.md:105:## 6. Detection gates — two, not one [F4]
--
audits/M0_design/run2/codex_findings.md-70-PROJECT_BRIEF.md:154:- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; all four
audits/M0_design/run2/codex_findings.md-71-PROJECT_BRIEF.md:157:- **M4 — live ingest (shadow)** [F13]: Exit: ≥7-day soak; zero event loss vs broker
audits/M0_design/run2/codex_findings.md-72-PROJECT_BRIEF.md:161:- **M5 — end-to-end shadow** [F13]: Exit: SLOs met over a 14-day soak — job fires
audits/M0_design/run2/codex_findings.md-73-PROJECT_BRIEF.md:165:- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
audits/M0_design/run2/codex_findings.md-74-PROJECT_BRIEF.md:169:## 10. Audit-response map (run 1 → v2)
audits/M0_design/run2/codex_findings.md-75-PROJECT_BRIEF.md:171:F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
audits/M0_design/run2/codex_findings.md-76-PROJECT_BRIEF.md:173:F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
audits/M0_design/run2/codex_findings.md-77-PROJECT_BRIEF.md:175:F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
audits/M0_design/run2/codex_findings.md:78:PROJECT_BRIEF.md:176:F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run2/codex_findings.md-79-PROJECT_BRIEF.md:179:## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run2/codex_findings.md:80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/run2/codex_findings.md-81-audits/M0_design/codex_findings.md:16:I’ll audit the brief against the protocol and M0 spec, then independently check the implementation architecture, milestone ordering, and time-sensitive LAT/broker assumptions against primary sources. I’ll report only actionable findings and the required verdict.
audits/M0_design/run2/codex_findings.md-82-audits/M0_design/codex_findings.md:24:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run2/codex_findings.md-83-audits/M0_design/codex_findings.md:30:**Audit protocol:** every milestone gated by a Codex CLI audit — see `AUDIT_PROTOCOL.md`. No milestone is "done" until its audit findings are resolved.
audits/M0_design/run2/codex_findings.md-84-audits/M0_design/codex_findings.md:34:## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
audits/M0_design/run2/codex_findings.md-85-audits/M0_design/codex_findings.md:45:## 2. Prior art we adapt (not reinvent)
audits/M0_design/run2/codex_findings.md-86-audits/M0_design/codex_findings.md:52:## 3. What we reuse from LAT_Localization_Systematics
audits/M0_design/run2/codex_findings.md-87-audits/M0_design/codex_findings.md:62:## 4. Architecture (five modules)
audits/M0_design/run2/codex_findings.md-88-audits/M0_design/codex_findings.md:81:## 5. Milestones (each ends with a Codex audit gate)
--
audits/M0_design/run2/codex_findings.md-110-audits/M0_design/codex_findings.md:939:    13	   codex exec "You are auditing milestone M<N> of the RubinLAT pipeline.
audits/M0_design/run2/codex_findings.md-111-audits/M0_design/codex_findings.md:951:    25	4. Only then mark the milestone done in PROJECT_BRIEF §5 (add ✅ + date + audit run count).
audits/M0_design/run2/codex_findings.md-112-audits/M0_design/codex_findings.md:955:    29	- Claude (this assistant) builds the milestone, assembles the bundle, invokes codex, applies fixes.
audits/M0_design/run2/codex_findings.md-113-audits/M0_design/codex_findings.md:959:     2	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
audits/M0_design/run2/codex_findings.md-114-audits/M0_design/codex_findings.md:981:   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
audits/M0_design/run2/codex_findings.md-115-audits/M0_design/codex_findings.md:998:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
audits/M0_design/run2/codex_findings.md-116-audits/M0_design/codex_findings.md:1001:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/run2/codex_findings.md-117-audits/M0_design/codex_findings.md:1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/run2/codex_findings.md:118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run2/codex_findings.md-119-audits/M0_design/codex_findings.md:1032:   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
audits/M0_design/run2/codex_findings.md-120-audits/M0_design/codex_findings.md:1049:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
audits/M0_design/run2/codex_findings.md-121-audits/M0_design/codex_findings.md:1052:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/run2/codex_findings.md-122-audits/M0_design/codex_findings.md:1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/run2/codex_findings.md:123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run2/codex_findings.md-124-
audits/M0_design/run2/codex_findings.md-125-exec
audits/M0_design/run2/codex_findings.md-126-/bin/zsh -lc 'nl -ba PROJECT_BRIEF.md; nl -ba AUDIT_PROTOCOL.md; nl -ba audits/M0_design/SPEC.md; nl -ba audits/M0_design/KNOWN_LIMITS.md; nl -ba notes/archive/PROJECT_BRIEF_v1.md' in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run2/codex_findings.md-127- succeeded in 0ms:
audits/M0_design/run2/codex_findings.md-128-     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/run2/codex_findings.md-129-     2	
audits/M0_design/run2/codex_findings.md-130-     3	**v2 — 2026-07-17.** Revised in response to the M0 codex audit run 1
audits/M0_design/run2/codex_findings.md:131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
audits/M0_design/run2/codex_findings.md:132:     5	Finding→section map at the end (§10). v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`.
audits/M0_design/run2/codex_findings.md-133-     6	
audits/M0_design/run2/codex_findings.md-134-     7	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
audits/M0_design/run2/codex_findings.md-135-     8	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
audits/M0_design/run2/codex_findings.md-136-     9	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
audits/M0_design/run2/codex_findings.md-137-    10	produce versioned, reproducible per-alert reports.
audits/M0_design/run2/codex_findings.md-138-    11	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
audits/M0_design/run2/codex_findings.md-139-    12	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
audits/M0_design/run2/codex_findings.md-140-    13	
--
audits/M0_design/run2/codex_findings.md-210-    83	            "detection" must beat the known-source hypothesis  [F3]
audits/M0_design/run2/codex_findings.md-211-    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
audits/M0_design/run2/codex_findings.md-212-    85	            state=FAILED, never a silent UL  [F10]
audits/M0_design/run2/codex_findings.md-213-    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
audits/M0_design/run2/codex_findings.md-214-    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
audits/M0_design/run2/codex_findings.md-215-    88	            carries: data horizon, input checksums, manifest version, job state
audits/M0_design/run2/codex_findings.md-216-    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
audits/M0_design/run2/codex_findings.md-217-    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
audits/M0_design/run2/codex_findings.md:218:    91	            manifests+hashes, raw outputs)  [F15]
audits/M0_design/run2/codex_findings.md-219-    92	```
audits/M0_design/run2/codex_findings.md-220-    93	
audits/M0_design/run2/codex_findings.md-221-    94	## 5. Identity, time, and schemas [F9]
audits/M0_design/run2/codex_findings.md-222-    95	
audits/M0_design/run2/codex_findings.md-223-    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
audits/M0_design/run2/codex_findings.md-224-    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
audits/M0_design/run2/codex_findings.md-225-    98	  every derived time names its scale.
audits/M0_design/run2/codex_findings.md-226-    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
--
audits/M0_design/run2/codex_findings.md-295-   168	
audits/M0_design/run2/codex_findings.md-296-   169	## 10. Audit-response map (run 1 → v2)
audits/M0_design/run2/codex_findings.md-297-   170	
audits/M0_design/run2/codex_findings.md-298-   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
audits/M0_design/run2/codex_findings.md-299-   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
audits/M0_design/run2/codex_findings.md-300-   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
audits/M0_design/run2/codex_findings.md-301-   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
audits/M0_design/run2/codex_findings.md-302-   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
audits/M0_design/run2/codex_findings.md:303:   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
audits/M0_design/run2/codex_findings.md-304-   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
audits/M0_design/run2/codex_findings.md-305-   178	
audits/M0_design/run2/codex_findings.md-306-   179	## 11. Risks (unchanged from v1 where still true)
audits/M0_design/run2/codex_findings.md-307-   180	
audits/M0_design/run2/codex_findings.md-308-   181	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
audits/M0_design/run2/codex_findings.md-309-   182	early in LSST ops; latency expectation management (report states its data horizon);
audits/M0_design/run2/codex_findings.md-310-   183	SOURCE-vs-Extended class choice justified by injections in M2b.
audits/M0_design/run2/codex_findings.md-311-     1	# Audit protocol — Codex gate on every milestone (v2)
audits/M0_design/run2/codex_findings.md-312-     2	
audits/M0_design/run2/codex_findings.md-313-     3	v2 — 2026-07-17, revised per M0 audit finding 15 (reproducibility of the gate itself).
audits/M0_design/run2/codex_findings.md-314-     4	
audits/M0_design/run2/codex_findings.md:315:     5	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
audits/M0_design/run2/codex_findings.md-316-     6	
audits/M0_design/run2/codex_findings.md-317-     7	## Bundle (assembled in `audits/M<N>_<slug>/`, immutable once audited)
audits/M0_design/run2/codex_findings.md-318-     8	
audits/M0_design/run2/codex_findings.md-319-     9	1. `SPEC.md` — what the milestone was to deliver (copied from PROJECT_BRIEF §9).
audits/M0_design/run2/codex_findings.md-320-    10	2. `KNOWN_LIMITS.md` — **mandatory, every milestone** — what we already know is
audits/M0_design/run2/codex_findings.md-321-    11	   imperfect or deferred, so the auditor digs deeper, not shallower.
audits/M0_design/run2/codex_findings.md-322-    12	3. The artifacts: design doc, or code + test outputs + regression results.
audits/M0_design/run2/codex_findings.md-323-    13	4. `MANIFEST.md` — exact rerun commands for every claimed result; SHA256 of every
--
audits/M0_design/run2/codex_findings.md-513-  1005	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run2/codex_findings.md-514-  1006	
audits/M0_design/run2/codex_findings.md-515-  1007	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run2/codex_findings.md-516-  1008	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run2/codex_findings.md-517-  1009	
audits/M0_design/run2/codex_findings.md-518-  1010	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run2/codex_findings.md-519-  1011	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run2/codex_findings.md-520-  1012	
audits/M0_design/run2/codex_findings.md:521:  1013	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run2/codex_findings.md-522-  1014	tokens used
audits/M0_design/run2/codex_findings.md-523-  1015	197,310
audits/M0_design/run2/codex_findings.md-524-  1016	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
audits/M0_design/run2/codex_findings.md-525-  1017	   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.
audits/M0_design/run2/codex_findings.md-526-  1018	
audits/M0_design/run2/codex_findings.md-527-  1019	2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
audits/M0_design/run2/codex_findings.md-528-  1020	   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.
audits/M0_design/run2/codex_findings.md-529-  1021	
--
audits/M0_design/run2/codex_findings.md-564-  1056	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
audits/M0_design/run2/codex_findings.md-565-  1057	
audits/M0_design/run2/codex_findings.md-566-  1058	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
audits/M0_design/run2/codex_findings.md-567-  1059	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
audits/M0_design/run2/codex_findings.md-568-  1060	
audits/M0_design/run2/codex_findings.md-569-  1061	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
audits/M0_design/run2/codex_findings.md-570-  1062	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
audits/M0_design/run2/codex_findings.md-571-  1063	
audits/M0_design/run2/codex_findings.md:572:  1064	VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run2/codex_findings.md-573-
audits/M0_design/run2/codex_findings.md-574-exec
audits/M0_design/run2/codex_findings.md-575-/bin/zsh -lc "find audits/M0_design -maxdepth 1 -type f -print | sort; find code notes -maxdepth 3 -type f -print | sort | sed -n '1,240p'; git status --short --branch" in /Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run2/codex_findings.md-576- succeeded in 2120ms:
audits/M0_design/run2/codex_findings.md-577-2026-07-17 11:24:24.993 xcodebuild[25229:95919186]  DVTFilePathFSEvents: Failed to start fs event stream.
audits/M0_design/run2/codex_findings.md-578-2026-07-17 11:24:25.240 xcodebuild[25229:95919185] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
audits/M0_design/run2/codex_findings.md-579-git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
audits/M0_design/run2/codex_findings.md-580-git: error: couldn't create cache file '/tmp/xcrun_db-aCbjQhII' (errno=Operation not permitted)
--
audits/M0_design/run2/codex_findings.md-875-Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
audits/M0_design/run2/codex_findings.md-876-  ✓ Read all required M0 v2, run-1, and archived v1 documents
audits/M0_design/run2/codex_findings.md-877-  ✓ Reassess F1–F16 for substantive resolution
audits/M0_design/run2/codex_findings.md-878-  ✓ Audit new v2 content and exit-criteria testability
audits/M0_design/run2/codex_findings.md-879-  ✓ Reconcile evidence and issue final verdict
audits/M0_design/run2/codex_findings.md-880-codex
audits/M0_design/run2/codex_findings.md-881-### Per-finding resolution
audits/M0_design/run2/codex_findings.md-882-
audits/M0_design/run2/codex_findings.md:883:| Finding | Status | Why |
audits/M0_design/run2/codex_findings.md-884-|---|---|---|
audits/M0_design/run2/codex_findings.md-885-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run2/codex_findings.md-886-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run2/codex_findings.md-887-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run2/codex_findings.md-888-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run2/codex_findings.md-889-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run2/codex_findings.md-890-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run2/codex_findings.md-891-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run2/codex_findings.md-892-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run2/codex_findings.md-893-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run2/codex_findings.md-894-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run2/codex_findings.md-895-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run2/codex_findings.md-896-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run2/codex_findings.md-897-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run2/codex_findings.md-898-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run2/codex_findings.md:899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run2/codex_findings.md-900-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run2/codex_findings.md-901-
audits/M0_design/run2/codex_findings.md:902:### New findings
audits/M0_design/run2/codex_findings.md-903-
audits/M0_design/run2/codex_findings.md-904-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run2/codex_findings.md-905-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run2/codex_findings.md-906-3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run2/codex_findings.md-907-4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run2/codex_findings.md-908-5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run2/codex_findings.md-909-6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run2/codex_findings.md:910:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run2/codex_findings.md-911-8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run2/codex_findings.md-912-9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run2/codex_findings.md-913-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run2/codex_findings.md-914-
audits/M0_design/run2/codex_findings.md-915-The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run2/codex_findings.md-916-
audits/M0_design/run2/codex_findings.md:917:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run2/codex_findings.md-918-tokens used
audits/M0_design/run2/codex_findings.md-919-179,890
audits/M0_design/run2/codex_findings.md-920-### Per-finding resolution
audits/M0_design/run2/codex_findings.md-921-
audits/M0_design/run2/codex_findings.md:922:| Finding | Status | Why |
audits/M0_design/run2/codex_findings.md-923-|---|---|---|
audits/M0_design/run2/codex_findings.md-924-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
audits/M0_design/run2/codex_findings.md-925-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
audits/M0_design/run2/codex_findings.md-926-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
audits/M0_design/run2/codex_findings.md-927-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
audits/M0_design/run2/codex_findings.md-928-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
audits/M0_design/run2/codex_findings.md-929-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
audits/M0_design/run2/codex_findings.md-930-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
audits/M0_design/run2/codex_findings.md-931-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
audits/M0_design/run2/codex_findings.md-932-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run2/codex_findings.md-933-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
audits/M0_design/run2/codex_findings.md-934-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
audits/M0_design/run2/codex_findings.md-935-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
audits/M0_design/run2/codex_findings.md-936-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
audits/M0_design/run2/codex_findings.md-937-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
audits/M0_design/run2/codex_findings.md:938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
audits/M0_design/run2/codex_findings.md-939-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
audits/M0_design/run2/codex_findings.md-940-
audits/M0_design/run2/codex_findings.md:941:### New findings
audits/M0_design/run2/codex_findings.md-942-
audits/M0_design/run2/codex_findings.md-943-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
audits/M0_design/run2/codex_findings.md-944-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
audits/M0_design/run2/codex_findings.md-945-3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
audits/M0_design/run2/codex_findings.md-946-4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
audits/M0_design/run2/codex_findings.md-947-5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
audits/M0_design/run2/codex_findings.md-948-6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
audits/M0_design/run2/codex_findings.md:949:7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
audits/M0_design/run2/codex_findings.md-950-8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
audits/M0_design/run2/codex_findings.md-951-9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
audits/M0_design/run2/codex_findings.md-952-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run2/codex_findings.md-953-
audits/M0_design/run2/codex_findings.md-954-The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
audits/M0_design/run2/codex_findings.md-955-
audits/M0_design/run2/codex_findings.md:956:VERDICT: FAIL (blocking findings: 11)

exec
/bin/zsh -lc 'for f in audits/M0_design/run{1,2,3,4}/codex_findings.md; do echo "$f"; tail -n 140 "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run1/codex_findings.md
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
audits/M0_design/run2/codex_findings.md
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
audits/M0_design/run3/codex_findings.md
    20	  - **ALeRCE** — simplest REST + classifier probabilities (stamp: SN/AGN/VS/asteroid/bogus; lightcurve taxonomy), `pip install alerce` (alerce.readthedocs.io).
    21	- **LAT data latency floor:** downlink 6–7×/day (~3 h on-board); **practice ~12 h** to FSSC (Cicerone/Operations); LTF runs at **~8 h** post-trigger (2FLGC, arXiv:1906.11403). ⇒ "immediate" = a job that fires **T_alert + ~12 h**, with a data-coverage check (FT2) and retry.
    22	- **Data access:** LATDataQuery CGI / astroquery.fermi (poll ≈1 min); **weekly FT1/FT2 files regenerated after every delivery — FSSC recommends these for repeated queries** (fermi.gsfc.nasa.gov/ssc/data/access/). No documented rate limit, but be polite: weekly-file mirror for the scheduler, CGI for one-offs.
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
audits/M0_design/run4/codex_findings.md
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

exec
/bin/zsh -lc 'for f in audits/M0_design/run{1,2,3,4}/codex_findings.md; do echo "$f"; rg -n '"'"'^VERDICT:'"' \""'$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run1/codex_findings.md
1013:VERDICT: FAIL (blocking findings: 15)
1064:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/run2/codex_findings.md
917:VERDICT: FAIL (blocking findings: 11)
956:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md
1269:VERDICT: FAIL (blocking findings: 1)
1296:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md
668:VERDICT: FAIL (blocking findings: 15)
719:VERDICT: FAIL (blocking findings: 15)
801:VERDICT: FAIL (blocking findings: 11)
840:VERDICT: FAIL (blocking findings: 11)
954:VERDICT: FAIL (blocking findings: 1)
981:VERDICT: FAIL (blocking findings: 1)
1724:VERDICT: FAIL (blocking findings: 11)
1763:VERDICT: FAIL (blocking findings: 11)
2602:VERDICT: FAIL (blocking findings: 1)
2620:VERDICT: FAIL (blocking findings: 1)

codex
The core v5 identity/state contract is now materially cleaner: window slots remain stable, every result-changing execution input is intended to drive a revision, and ingest eligibility is no longer masquerading as an analysis attempt. I’m checking whether the “canonical complete record” wording is sufficiently enforceable and whether the run-5 rerun mechanics introduce any remaining protocol inconsistency.
exec
/bin/zsh -lc "shasum -a 256 audits/M0_design/run5/MANIFEST.md PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run5/SPEC.md audits/M0_design/run5/KNOWN_LIMITS.md audits/M0_design/run5/audit_prompt.txt audits/M0_design/run5/RERUN.sh audits/M0_design/run{1,2,3,4}/codex_findings.md && stat -f '%Sp %N' audits/M0_design/run5/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
6faea46b74f91c0514681b924c5acd06118384fd278296d9376602bbb0547d54  audits/M0_design/run5/MANIFEST.md
a551a4cad1ce5926421a039766a5fdefe8ebea953898c17e034cb567fdb331f5  PROJECT_BRIEF.md
85c4adc33e2cafa86e800606b356d92e43fc1cbfa3be5a48061d307b3850379d  AUDIT_PROTOCOL.md
decc7c135dc58a3dfa041436f1b9e509173d73fe9381656bbb96b32d28788f35  audits/M0_design/run5/SPEC.md
ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run5/KNOWN_LIMITS.md
8aecc73d7c72edc0ed17167d88b7a3e405377996e53bf64b4b43721c2e92a2be  audits/M0_design/run5/audit_prompt.txt
aad30acd31b4948ef51a5e5acca76003adec18a05640affcfff475306add45d4  audits/M0_design/run5/RERUN.sh
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
db4c3938cc42ed87caeb4c83453b2af2d1999abd80675ddc25553af4c470af49  audits/M0_design/run4/codex_findings.md
-rwxr-xr-x audits/M0_design/run5/RERUN.sh

exec
/bin/zsh -lc "rg -n -C 12 'immutable event-state|event-state|seed RA/Dec|fingerprint.*omit|logical-job key embeds|T_exp revision|window slot|EXHAUSTED|dead-letter' audits/M0_design/run4/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
128-ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
129-scheduler/  AlertEvent → per-window LATJobs.
130-            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
131-              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
132-              W > 0 (else reportable state NO_EXPOSURE).
133-            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
134-              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
135-              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
136-              spec). Runs before that are PROVISIONAL.
137-            IDENTITY MODEL [N2,N11] — four identities, never conflated:
138-              1. EVENT = (diaObjectId, episodeId): ingest eligibility (§5).
139-              2. LOGICAL JOB = (event, channel, profile release, window-spec):
140:                 the stable handle; window-spec names the T_exp revision it
141-                 derives from.
142-              3. INPUT REVISION: fingerprint = SHA256 over {data-snapshot hash,
143-                 analysis-manifest version, resolved window boundaries,
144-                 catalog/calibration versions}. ANY input change ⇒ a new
145-                 revision of the same logical job; later revisions supersede
146-                 earlier ones (supersession recorded, all revisions kept).
147-              4. ATTEMPT: unique execution id (UUID). Retries of the SAME
148-                 revision are new attempts — they cannot collide.
149-            ORTHOGONAL FIELDS [N8,N11]:
150-              lifecycle (per attempt): QUEUED → RUNNING → DONE
151-              outcome  (per attempt): SUCCESS | NO_EXPOSURE | INCOMPLETE |
152:                FAILED (dead-letter after retry ≤ N attempts)
153-              finality (per revision): PROVISIONAL | FINAL (watermark above)
154-              A report presents the (finality, outcome) of the newest
155-              unsuperseded revision, with a superseded-revision pointer.
156-            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
157-latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
158-            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
159-            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
160-            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
161-              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
162-                (finding map → gtfindsrc behind the stability gate)
163-              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
164-                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
--
189-- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
190-  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
191-  the channel's detectability threshold (G per channel, default 30 d, frozen in the
192-  M1a schema doc), or (b) the admitting classification changes category with
193-  hysteresis — the new category must persist for ≥ 2 consecutive admitted alerts.
194-  Episode decisions use a single ordering authority: the locally persisted,
195-  receipt-ordered event log per object (cross-broker ties broken by receipt order;
196-  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
197-  per §4 [N2,N11].
198-- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
199-  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
200-  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
201:  dead-lettered — never silently dropped, never scheduled.
202-- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
203-  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
204-  optional [F7].
205-
206-## 6. Detection gates — two, not one [F4]
207-
208-- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
209-  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
210-- **Science gate** (external): post-trials significance given the channel's search
211-  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
212-  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
213-  **human review** — required before any GCN-style text is emitted.
--
457-635:# σ_sys for a sparse soft-corner burst
458-637:# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]
459-639:# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
460-642:# → (0.530, 0.524, 0.539)  deg
461-1013:VERDICT: FAIL (blocking findings: 15)
462-1064:VERDICT: FAIL (blocking findings: 15)
463-
464-exec
465-/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run2/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
466- succeeded in 0ms:
467-583:## No commits yet on main
468-881:### Per-finding resolution
469:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
470-898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
471-899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
472-902:### New findings
473-917:VERDICT: FAIL (blocking findings: 11)
474-920:### Per-finding resolution
475:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
476-937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
477-938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
478-941:### New findings
479-956:VERDICT: FAIL (blocking findings: 11)
480-
481-exec
482-/bin/zsh -lc "rg -n '"'^(#|##|###|####|VERDICT:|'"\\| (F9|F14|F15|N7|N8|N11|N12)\\b|\\*\\*(F9|F14|F15|N7|N8|N11|N12)\\b)' 'audits/M0_design/run3/codex_findings.md'" in /Users/salim/Desktop/Projects/RubinLAT
483- succeeded in 0ms:
484-48:# M0 run-3 manifest (2026-07-17 11:42 CDT)
485-1250:| F9 | PARTIAL | Receipt/source/policy provenance is added, but `episodeId` still lacks canonical cross-broker ordering, tie rules, and classification taxonomy/hysteresis. |
486-1251:| F14 | PARTIAL | M1a now has the vertical slice, durable queue, restart test, and observability; capacity/backpressure and overload acceptance remain untracked, though nonblocking for M1b. |
487-1252:| F15 | PARTIAL | The bundle and valid hashes now exist, but the manifest gives no exact instantiated rerun command and the prompt is not cryptographically bound to the manifest. |
--
633-   **Recommended action:** Pre-register the complete statistic and false-alert budget, then use matched large-scale resampling with confidence bounds, held-out controls, and injection-recovery tests for each event-class profile.
634-
635-6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
636-   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
637-
638-7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
639-   **Recommended action:** Make histories and cutouts optional and coverage-qualified, with persistent object state and broker/API enrichment fallbacks.
640-
641-8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
642-   **Recommended action:** Discover endpoints/topics from authenticated configuration, validate filters with live canaries, and persist offsets/events locally with reconciliation and gap monitoring.
643-
644-9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
645:   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
646-
647-10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
648-    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
649-
650-11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
651-    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
652-
653-12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
654-    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
655-
656-13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
657-    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.
--
684-   **Recommended action:** Pre-register the complete statistic and false-alert budget, then use matched large-scale resampling with confidence bounds, held-out controls, and injection-recovery tests for each event-class profile.
685-
686-6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
687-   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
688-
689-7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
690-   **Recommended action:** Make histories and cutouts optional and coverage-qualified, with persistent object state and broker/API enrichment fallbacks.
691-
692-8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
693-   **Recommended action:** Discover endpoints/topics from authenticated configuration, validate filters with live canaries, and persist offsets/events locally with reconciliation and gap monitoring.
694-
695-9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
696:   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
697-
698-10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
699-    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
700-
701-11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
702-    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
703-
704-12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
705-    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
706-
707-13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
708-    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.
--
731-   254	- Exact stop MET/MJD of the W1 one-year window ("T_SN + 12 months" only).
732-   255	- Numeric UL values for W3/W4 blocks (figure-only).
733-   256	- gtmktime filter expression, DATA_QUAL/LAT_CONFIG cuts (not stated; assume standard `(DATA_QUAL>0)&&(LAT_CONFIG==1)`— UNVERIFIED assumption).
734-   257	- Whether the 15-day LC bins align exactly to MJD 57835 grid (inferred from block edges).
735-   258	- Li et al. verbatim internals (retrieved via summarization, not direct quotation).
736-audits/M0_design/KNOWN_LIMITS.md:12:4. **Trials ledger semantics** (§6 science gate) are named but not yet formalized —
737-audits/M0_design/KNOWN_LIMITS.md:14:5. **Latency margin and SLO numbers** (§4, §9-M5) are initial guesses to be tuned
738-PROJECT_BRIEF.md:28:- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
739-PROJECT_BRIEF.md:38:  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
740-PROJECT_BRIEF.md:67:              (a) wall-clock > W_end + latency_margin, AND
741-PROJECT_BRIEF.md:70:                  (else state=NO_EXPOSURE, reported as such)  [F1]
742-PROJECT_BRIEF.md:71:            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
743:PROJECT_BRIEF.md:72:              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
744-PROJECT_BRIEF.md:85:            state=FAILED, never a silent UL  [F10]
745-PROJECT_BRIEF.md:89:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
746-PROJECT_BRIEF.md:99:- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
747-PROJECT_BRIEF.md:112:  **human review** — required before any GCN-style text is emitted.
748-PROJECT_BRIEF.md:153:  held-out nulls below FAR target; Xing quadruplet reproduced *as diagnostic*.
749-PROJECT_BRIEF.md:159:  duplicate-event rate < 1%; all events persisted locally with episode logic exercised
750-PROJECT_BRIEF.md:161:- **M5 — end-to-end shadow** [F13]: Exit: SLOs met over a 14-day soak — job fires
751-PROJECT_BRIEF.md:162:  ≤ 30 min after data-readiness conditions are true; FINAL report ≤ 24 h after horizon
752-PROJECT_BRIEF.md:166:  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
753-
754-web search: 
755-web search: site:fermi.gsfc.nasa.gov LAT data latency 72 hours public data availability ...
--
765-### Per-finding resolution
766-
767-| Finding | Status | Why |
768-|---|---|---|
769-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
770-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
771-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
772-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
773-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
774-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
775-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
776-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
777:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
778-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
779-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
780-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
781-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
782-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
783-| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
784-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
785-
786-### New findings
787-
788-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
789-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
804-### Per-finding resolution
805-
806-| Finding | Status | Why |
807-|---|---|---|
808-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
809-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
810-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
811-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
812-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
813-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
814-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
815-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
816:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
817-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
818-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
819-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
820-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
821-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
822-| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
823-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
824-
825-### New findings
826-
827-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
828-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
1166-165-    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
1167---
1168-224-    72	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
1169-225-    73	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
1170-226-    74	              spec). Runs before that are PROVISIONAL.
1171-227-    75	            JOB IDENTITY [N2]: logical job ID = (event, channel, profile release,
1172-228-    76	              window) — stable. Each execution is a RUN REVISION keyed by the input
1173-229-    77	              snapshot hash; horizon advancement or same-horizon data corrections
1174-230-    78	              produce a new revision of the SAME job, which supersedes prior
1175-231-    79	              revisions (supersession recorded, old revisions kept).
1176-232:    80	            JOB STATES [N8] — one enum: transient {WAITING_DATA, RUNNING};
1177-233-    81	              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
1178:234-    82	              FAILED = dead-letter after retry≤N.
1179-235-    83	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
1180-236-    84	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
1181-237-    85	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
1182-238-    86	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
1183-239-    87	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
1184-240-    88	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
1185---
1186-249-    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
1187-250-    98	            normalization resting at its non-negative lower boundary is the EXPECTED
1188-251-    99	            null outcome and routes to the UL path, not FAILED.
1189-252-   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
1190-253-   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
--
1200-263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
1201-264-   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
1202-265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
1203-266:   114	  and the filter/policy version that admitted it [F9].
1204-267-   115	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
1205-268:   116	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
1206-269-   117	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
1207-270-   118	  M1a schema doc), or (b) the admitting classification changes category.  Logical
1208-271-   119	  job ID and run revisions per §4 [N2].
1209-272-   120	- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
1210-273-   121	  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
1211-274-   122	  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
1212:275-   123	  dead-lettered — never silently dropped, never scheduled.
1213-276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
1214---
1215-307-   155	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
1216-308-   156	  file and a container recipe. Reused code from LAT_Localization_Systematics is
1217-309-   157	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
1218-310-   158	  the source project is not a git repo.
1219-311-   159	
1220-312-   160	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
1221-313-   161	
1222-314-   162	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
1223-315:   163	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
1224-316-   164	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
--
1293-391-118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
1294-392-123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
1295-393-131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
1296---
1297-401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1298-402-886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1299-403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1300-404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1301-405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1302-406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1303-407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1304-408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1305:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1306-410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1307-411-895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1308-412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1309-413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1310-414:898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1311-415:899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1312-416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1313-417-902:### New findings
1314-418-917:VERDICT: FAIL (blocking findings: 11)
1315-419-920:### Per-finding resolution
1316-420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1317-421-925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1318-422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1319-423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1320-424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1321-425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1322-426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1323-427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1324:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1325-429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1326-430-934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1327-431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1328-432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1329-433:937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1330-434:938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1331-435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1332-436-941:### New findings
1333-437-956:VERDICT: FAIL (blocking findings: 11)
1334-438-
1335-439-exec
1336-440-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '875,960p'" in /Users/salim/Desktop/Projects/RubinLAT
1337-441- succeeded in 0ms:
1338-442-   875	Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
1339---
1340-452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1341-453-   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1342-454-   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1343-455-   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1344-456-   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1345-457-   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1346-458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1347-459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1348:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1349-461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1350-462-   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1351-463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1352-464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1353-465:   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1354-466:   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1355-467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1356-468-   901	
1357-469-   902	### New findings
1358-470-   903	
1359-471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
1360-472-   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
1372-484-   917	VERDICT: FAIL (blocking findings: 11)
1373-485-   918	tokens used
1374-486-   919	179,890
1375---
1376-491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1377-492-   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1378-493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1379-494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1380-495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1381-496-   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1382-497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1383-498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1384:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1385-500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1386-501-   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1387-502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1388-503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1389-504:   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1390-505:   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1391-506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1392-507-   940	
1393-508-   941	### New findings
1394-509-   942	
1395-510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
1396-511-   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
1460-594-  1057	
1461-595-  1058	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
1462-596-  1059	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
1463-597-  1060	
1464-598-  1061	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
1465-599-  1062	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
1466-600-  1063	
1467-601-  1064	VERDICT: FAIL (blocking findings: 15)
1468-602-
1469-603-codex
1470-604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
1471-605-exec
1472:606:/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
1473-607- succeeded in 0ms:
1474-608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
1475-609-     2	
1476-610-     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
1477-611-     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
1478-612-     5	**A&A 709, A229 (2026)**, arXiv:2605.29909. Received 2025-12-12, accepted 2026-03-07.
1479-613-     6	Extraction made from the arXiv HTML full text (LaTeXML rendering, generated 2026-05-28). Quotes are verbatim from that HTML; **section numbers are given instead of page numbers** (the HTML rendering carries no journal pagination).
1480-614-     7	
1481---
1482-876-PROJECT_BRIEF.md:76:              window) — stable. Each execution is a RUN REVISION keyed by the input
1483-877-PROJECT_BRIEF.md:81:              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
1484:878-PROJECT_BRIEF.md:82:              FAILED = dead-letter after retry≤N.
1485-879-PROJECT_BRIEF.md:83:            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
1486-880-PROJECT_BRIEF.md:88:              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
1487-881-PROJECT_BRIEF.md:90:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
1488-882-PROJECT_BRIEF.md:103:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
1489-883-PROJECT_BRIEF.md:115:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
1490-884:PROJECT_BRIEF.md:116:  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
1491-885-PROJECT_BRIEF.md:119:  job ID and run revisions per §4 [N2].
1492-886-PROJECT_BRIEF.md:121:  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
1493:887-PROJECT_BRIEF.md:123:  dead-lettered — never silently dropped, never scheduled.
1494-888-PROJECT_BRIEF.md:133:  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
1495-889-PROJECT_BRIEF.md:140:the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
1496-890-PROJECT_BRIEF.md:173:  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
1497-891-PROJECT_BRIEF.md:187:  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
1498-892-PROJECT_BRIEF.md:198:  after its run conditions become true; FINAL report ≤ 24 h after the finality
1499-893-PROJECT_BRIEF.md:201:  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; monitoring
1500-894-PROJECT_BRIEF.md:216:Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
1501-895-PROJECT_BRIEF.md:217:§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
1502-896:PROJECT_BRIEF.md:220:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
1503-897:PROJECT_BRIEF.md:223:bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
1504-898-
1505-899-web search: 
--
1557-1026-exec
1558-1027-/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '175,278p'" in /Users/salim/Desktop/Projects/RubinLAT
1559-1028- succeeded in 0ms:
1560---
1561-1045-   191	    64	```
1562-1046-   192	    65	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
1563-1047-   193	    66	scheduler/  AlertEvent → per-window LATJobs. A job for window W fires only when:
1564-1048-   194	    67	              (a) wall-clock > W_end + latency_margin, AND
1565-1049-   195	    68	              (b) local FT1 horizon (last event MET in mirror) ≥ W_end, AND
1566-1050-   196	    69	              (c) quality-filtered GTI/exposure at seed position in W > 0
1567-1051-   197	    70	                  (else state=NO_EXPOSURE, reported as such)  [F1]
1568-1052-   198	    71	            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
1569:1053:   199	    72	              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
1570-1054-   200	    73	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
1571-1055-   201	    74	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
1572-1056-   202	    75	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
1573-1057-   203	    76	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
1574-1058-   204	    77	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
1575-1059-   205	    78	              PROFILE_GRB: unbinned, short windows; hybrid localizer
1576-1060-   206	    79	                (finding map → gtfindsrc behind the stability gate)
1577-1061-   207	    80	              PROFILE_SN:  binned, long windows, fermipy-style (SN 2017egm-paper-like;
1578---
1579-1064-   210	    83	            "detection" must beat the known-source hypothesis  [F3]
1580-1065-   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
1581-1066-   212	    85	            state=FAILED, never a silent UL  [F10]
--
1688-### Per-finding resolution
1689-
1690-| Finding | Status | Why |
1691-|---|---|---|
1692-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1693-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1694-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1695-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1696-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1697-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1698-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1699-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1700:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1701-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1702-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1703-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1704-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1705-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1706-| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1707-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1708-
1709-### New findings
1710-
1711-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
1712-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
1727-### Per-finding resolution
1728-
1729-| Finding | Status | Why |
1730-|---|---|---|
1731-| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
1732-| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
1733-| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
1734-| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
1735-| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
1736-| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
1737-| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
1738-| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
1739:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
1740-| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
1741-| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
1742-| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
1743-| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
1744-| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
1745-| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
1746-| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
1747-
1748-### New findings
1749-
1750-1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
1751-2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
1809-   187	    60	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
1810-   188	    61	
1811-   189	    62	## 4. Architecture
1812-   190	    63	
1813-   191	    64	```
1814-   192	    65	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
1815-   193	    66	scheduler/  AlertEvent → per-window LATJobs. A job for window W fires only when:
1816-   194	    67	              (a) wall-clock > W_end + latency_margin, AND
1817-   195	    68	              (b) local FT1 horizon (last event MET in mirror) ≥ W_end, AND
1818-   196	    69	              (c) quality-filtered GTI/exposure at seed position in W > 0
1819-   197	    70	                  (else state=NO_EXPOSURE, reported as such)  [F1]
1820-   198	    71	            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
1821:   199	    72	              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
1822-   200	    73	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
1823-   201	    74	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
1824-   202	    75	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
1825-   203	    76	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
1826-   204	    77	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
1827-   205	    78	              PROFILE_GRB: unbinned, short windows; hybrid localizer
1828-   206	    79	                (finding map → gtfindsrc behind the stability gate)
1829-   207	    80	              PROFILE_SN:  binned, long windows, fermipy-style (SN 2017egm-paper-like;
1830-   208	    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
1831-   209	    82	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
1832-   210	    83	            "detection" must beat the known-source hypothesis  [F3]
1833-   211	    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
--
2036-100-     1	# Audit protocol — Codex gate on every milestone (v3)
2037-101-     2	
2038---
2039-225-    73	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
2040-226-    74	              spec). Runs before that are PROVISIONAL.
2041-227-    75	            JOB IDENTITY [N2]: logical job ID = (event, channel, profile release,
2042-228-    76	              window) — stable. Each execution is a RUN REVISION keyed by the input
2043-229-    77	              snapshot hash; horizon advancement or same-horizon data corrections
2044-230:    78	              produce a new revision of the SAME job, which supersedes prior
2045-231:    79	              revisions (supersession recorded, old revisions kept).
2046-232-    80	            JOB STATES [N8] — one enum: transient {WAITING_DATA, RUNNING};
2047-233-    81	              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
2048:234-    82	              FAILED = dead-letter after retry≤N.
2049-235-    83	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
2050-236-    84	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
2051---
2052-260-   108	## 5. Identity, time, and schemas [F9]
2053-261-   109	
2054-262-   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
2055-263-   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
2056-264-   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
2057-265:   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
2058-266-   114	  and the filter/policy version that admitted it [F9].
2059-267-   115	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
2060-268-   116	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
2061-269-   117	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
2062-270-   118	  M1a schema doc), or (b) the admitting classification changes category.  Logical
2063-271:   119	  job ID and run revisions per §4 [N2].
2064-272-   120	- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
2065-273-   121	  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
2066-274-   122	  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
2067:275-   123	  dead-lettered — never silently dropped, never scheduled.
2068-276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
2069---
2070-360-   208	
2071-361-   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
2072-362-   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
2073-363-   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
2074-364-   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
2075-365:   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
2076-366-   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
2077-367-   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
2078-368-   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
2079-369:   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
--
2101-397-521:  1013	VERDICT: FAIL (blocking findings: 15)
2102-398-572:  1064	VERDICT: FAIL (blocking findings: 15)
2103-399-583:## No commits yet on main
2104-400-881:### Per-finding resolution
2105-401-885:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
2106-402:886:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
2107-403-887:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
2108-404-888:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
2109-405-889:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
2110-406-890:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
2111-407-891:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
2112-408-892:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
2113:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
2114-410-894:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
2115-411:895:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
2116-412-896:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
2117-413-897:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
2118-414-898:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
2119-415-899:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
2120-416-900:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
2121-417-902:### New findings
2122-418-917:VERDICT: FAIL (blocking findings: 11)
2123-419-920:### Per-finding resolution
2124-420-924:| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
2125-421:925:| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
2126-422-926:| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
2127-423-927:| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
2128-424-928:| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
2129-425-929:| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
2130-426-930:| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
2131-427-931:| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
2132:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
2133-429-933:| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
2134-430:934:| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
2135-431-935:| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
2136-432-936:| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
2137-433-937:| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
2138-434-938:| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
2139-435-939:| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
2140---
2141-448-   881	### Per-finding resolution
2142-449-   882	
2143-450-   883	| Finding | Status | Why |
2144-451-   884	|---|---|---|
2145-452-   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
2146-453:   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
2147-454-   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
2148-455-   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
2149-456-   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
2150-457-   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
2151-458-   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
2152-459-   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
2153:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
2154-461-   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
2155-462:   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
2156-463-   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
2157-464-   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
2158-465-   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
2159-466-   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
2160-467-   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
2161-468-   901	
2162-469-   902	### New findings
2163-470-   903	
2164-471-   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
2165-472:   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
2174-487-   920	### Per-finding resolution
2175-488-   921	
2176-489-   922	| Finding | Status | Why |
2177-490-   923	|---|---|---|
2178-491-   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
2179-492:   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
2180-493-   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
2181-494-   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
2182-495-   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
2183-496-   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
2184-497-   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
2185-498-   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
2186:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
2187-500-   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
2188-501:   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
2189-502-   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
2190-503-   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
2191-504-   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
2192-505-   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
2193-506-   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
2194-507-   940	
2195-508-   941	### New findings
2196-509-   942	
2197-510-   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
2198-511:   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
--
2200-513:   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
2201-514-   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
2202-515-   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
2203-516-   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
2204-517-   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
2205-518-   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
2206---
2207-545-audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026
2208-546-
2209-547-exec
2210-548-/bin/zsh -lc "nl -ba audits/M0_design/run1/codex_findings.md | sed -n '990,1016p'; nl -ba audits/M0_design/run1/codex_findings.md | sed -n '1040,1064p'" in /Users/salim/Desktop/Projects/RubinLAT
2211-549- succeeded in 0ms:
2212:550:   990	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
2213-551-   991	
2214-552-   992	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
2215-553-   993	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
2216-554-   994	
2217-555:   995	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
2218-556-   996	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
2219-557-   997	
2220-558-   998	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
2221-559-   999	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
2222-560-  1000	
2223---
2224-572-  1012	
2225-573-  1013	VERDICT: FAIL (blocking findings: 15)
2226-574-  1014	tokens used
2227-575-  1015	197,310
2228-576-  1016	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
2229-577:  1040	9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
2230:578:  1041	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
2231-579-  1042	
2232-580-  1043	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
2233-581-  1044	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
2234-582-  1045	
2235-583:  1046	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
2236-584-  1047	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
2237-585-  1048	
2238-586-  1049	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
2239-587-  1050	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
2240-588-  1051	
2241---
2242-601-  1064	VERDICT: FAIL (blocking findings: 15)
2243-602-
2244-603-codex
2245-604-The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
2246-605-exec
2247:606:/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
2248-607- succeeded in 0ms:
2249-608-     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
2250-609-     2	
2251-610-     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
2252-611-     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
2253---
2254-880-PROJECT_BRIEF.md:88:              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
2255-881-PROJECT_BRIEF.md:90:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
2256-882-PROJECT_BRIEF.md:103:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
2257-883-PROJECT_BRIEF.md:115:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
2258-884-PROJECT_BRIEF.md:116:  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
2259-885:PROJECT_BRIEF.md:119:  job ID and run revisions per §4 [N2].
2260-886-PROJECT_BRIEF.md:121:  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
2261:887-PROJECT_BRIEF.md:123:  dead-lettered — never silently dropped, never scheduled.
2262-888-PROJECT_BRIEF.md:133:  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
2263-889-PROJECT_BRIEF.md:140:the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
2264-890-PROJECT_BRIEF.md:173:  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
2265-891-PROJECT_BRIEF.md:187:  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
2266-892-PROJECT_BRIEF.md:198:  after its run conditions become true; FINAL report ≤ 24 h after the finality
2267-893-PROJECT_BRIEF.md:201:  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; monitoring
2268-894-PROJECT_BRIEF.md:216:Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
2269-895:PROJECT_BRIEF.md:217:§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
2270-896-PROJECT_BRIEF.md:220:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
2271-897-PROJECT_BRIEF.md:223:bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
2272-898-
2273-899-web search: 
--
2376-    67	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
2377-    68	scheduler/  AlertEvent → per-window LATJobs.
2378-    69	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
2379-    70	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
2380-    71	              W > 0 (else reportable state NO_EXPOSURE).
2381-    72	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
2382-    73	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
2383-    74	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
2384-    75	              spec). Runs before that are PROVISIONAL.
2385-    76	            IDENTITY MODEL [N2,N11] — four identities, never conflated:
2386-    77	              1. EVENT = (diaObjectId, episodeId): ingest eligibility (§5).
2387-    78	              2. LOGICAL JOB = (event, channel, profile release, window-spec):
2388:    79	                 the stable handle; window-spec names the T_exp revision it
2389-    80	                 derives from.
2390-    81	              3. INPUT REVISION: fingerprint = SHA256 over {data-snapshot hash,
2391-    82	                 analysis-manifest version, resolved window boundaries,
2392-    83	                 catalog/calibration versions}. ANY input change ⇒ a new
2393-    84	                 revision of the same logical job; later revisions supersede
2394-    85	                 earlier ones (supersession recorded, all revisions kept).
2395-    86	              4. ATTEMPT: unique execution id (UUID). Retries of the SAME
2396-    87	                 revision are new attempts — they cannot collide.
2397-    88	            ORTHOGONAL FIELDS [N8,N11]:
2398-    89	              lifecycle (per attempt): QUEUED → RUNNING → DONE
2399-    90	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | INCOMPLETE |
2400:    91	                FAILED (dead-letter after retry ≤ N attempts)
2401-    92	              finality (per revision): PROVISIONAL | FINAL (watermark above)
2402-    93	              A report presents the (finality, outcome) of the newest
2403-    94	              unsuperseded revision, with a superseded-revision pointer.
2404-    95	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
2405-    96	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
2406-    97	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
2407-    98	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
2408-    99	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
2409-   100	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
2410-   101	                (finding map → gtfindsrc behind the stability gate)
2411-   102	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
2412-   103	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
--
2579- exited 1 in 0ms:
2580-+ shasum -a 256 audits/M0_design/run4/MANIFEST.md
2581-+ cut '-d"' '"' -f1
2582-usage: cut -b list [-n] [file ...]
2583-       cut -c list [file ...]
2584-       cut -f list [-s] [-w | -d delim] [file ...]
2585-
2586-codex
2587-All manifest-listed hashes match, including `MANIFEST_SHA256=093269ad…15c9d7`.
2588-
2589-| Finding | Status | Assessment |
2590-|---|---|---|
2591:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
2592-| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
2593-| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
2594-| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
2595-| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
2596-| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
2597-
2598:Blocking action: keep the logical window slot stable across `T_exp` updates, hash a canonical complete execution-input record including seed/event state, model `INCOMPLETE` at ingest level, and separate failed attempts from revision-level retry exhaustion.
2599-
2600-NEW findings: None; the remaining defects are failures to fully resolve existing findings.
2601-
2602-VERDICT: FAIL (blocking findings: 1)
2603-tokens used
2604-147,140
2605-All manifest-listed hashes match, including `MANIFEST_SHA256=093269ad…15c9d7`.
2606-
2607-| Finding | Status | Assessment |
2608-|---|---|---|
2609:| N11 | **PARTIAL — blocking** | UUID attempts fix retry collisions, but the logical-job key embeds the `T_exp` revision while changed boundaries are also revisions of the same job. The fingerprint also omits seed RA/Dec or an immutable event-state hash, allowing result-changing inputs to collide. |
2610-| F9 | **RESOLVED** | Receipt ordering, deterministic hysteresis, and M1a-frozen taxonomy/constants satisfy the design-stage requirement. |
2611-| F14 | **RESOLVED** | M1a now owns durable capacity/backpressure and observability; M5 adds the 2×-capacity drill. |
2612-| F15/N7 | **PARTIAL** | The actual audit is manifest-bound, but [MANIFEST.md:14](/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run4/MANIFEST.md:14) uses broken `cut -d\" \"` quoting and reproduces `MANIFEST_SHA256=` empty. |
2613-| N8 | **PARTIAL** | `INCOMPLETE` remains a per-attempt outcome although incomplete events are never scheduled and have no attempt, revision, or meaningful finality; M3’s full outcome×finality requirement is therefore impossible. Counted under N11’s blocking state-contract defect. |
2614-| N12 | **PARTIAL — minor** | The header is fixed, but [PROJECT_BRIEF.md:117](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:117) still says `AUDIT_PROTOCOL v2`; the protocol also retains obsolete `_run2`/`_run3` naming. |
2615-
2616:Blocking action: keep the logical window slot stable across `T_exp` updates, hash a canonical complete execution-input record including seed/event state, model `INCOMPLETE` at ingest level, and separate failed attempts from revision-level retry exhaustion.
2617-
2618-NEW findings: None; the remaining defects are failures to fully resolve existing findings.
2619-
2620-VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc "sed -n '62,317p' audits/M0_design/run4/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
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

collab: Wait
exec
/bin/zsh -lc "nl -ba PROJECT_BRIEF.md | sed -n '72,128p;142,153p;187,220p;238,266p'; nl -ba AUDIT_PROTOCOL.md | sed -n '8,49p'; nl -ba audits/M0_design/run5/KNOWN_LIMITS.md; nl -ba audits/M0_design/run5/RERUN.sh; nl -ba audits/M0_design/run5/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
   110	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   111	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   112	                later release — r1's simplification is why the M1b TS gate is
   113	                widened  [N10]
   114	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   115	            "detection" must beat the known-source hypothesis  [F3]
   116	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   117	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   118	            normalization resting at its non-negative lower boundary is the EXPECTED
   119	            null outcome and routes to the UL path, not FAILED.
   120	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   121	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   122	            carries: data horizon, input checksums, manifest version, the revision's
   123	            (finality, latest-attempt outcome, status) per §4 [N8,N11],
   124	            supersession pointer, trials context; INCOMPLETE events render as
   125	            ingest-level notices  [F11,F12]
   126	audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
   127	            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
   128	```
   142	  Episode decisions use a single ordering authority: the locally persisted,
   143	  receipt-ordered event log per object (cross-broker ties broken by receipt order;
   144	  taxonomy frozen in the M1a schema doc).  Logical jobs / revisions / attempts
   145	  per §4 [N2,N11].
   146	- **Minimum eligibility [N4,N11]:** an AlertEvent must carry an object identifier,
   147	  ra/dec, and an observation epoch.  Missing any → event-level ingest state
   148	  INCOMPLETE: quarantined, enrichment retried with timeout T_enrich (default
   149	  24 h), then dead-lettered — never silently dropped, never scheduled, and never
   150	  represented as a job attempt.
   151	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
   152	  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
   153	  optional [F7].
   187	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   188	
   189	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   190	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   191	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   192	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
   193	  cap + backpressure policy, and baseline observability (structured logs +
   194	  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
   195	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
   196	  **end-to-end vertical slice on a recorded fixture** — fixture → AlertEvent →
   197	  scheduled job under a fake clock → stub analysis → schema-valid report JSON —
   198	  plus a queue kill/restart test with no job loss, and an identity-collision test
   199	  (same-revision retry + input-change revision + supersession) [F14,N5,N11].
   200	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   201	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   202	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   203	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   204	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   205	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   206	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   207	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   208	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   209	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   210	  bound), and the diagnostic tolerances for the Xing quadruplet.
   211	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   212	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   213	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   214	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   215	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
   216	  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
   217	  finality values, an EXHAUSTED revision, a superseded-revision banner, and an
   218	  ingest-level INCOMPLETE notice** [N8,N11]; trials ledger shown; one command
   219	  regenerates any report byte-identically from its manifest+hashes.
   220	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   238	## 10. Audit-response map (run 1 → v2)
   239	
   240	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   241	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   242	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   243	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   244	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   245	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   246	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   247	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   248	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   249	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   250	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   251	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   252	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   253	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   254	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   255	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   256	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
   257	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
   258	N12→header + protocol-version labels · F9→§5 ordering authority + classification
   259	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
   260	bundle: manifest-bound prompt + instantiated rerun command.
   261	Run 4 (v5): N11 residue→§4 stable window SLOTS across T_exp revisions; fingerprint =
   262	canonical execution-input record incl. seed RA/Dec + reference epoch; INCOMPLETE
   263	moved to event-level ingest state; revision-level EXHAUSTED separated from attempt
   264	FAILED; §9-M3 fixtures updated · F15/N7→run-5 RERUN.sh (executable, hashed — no
   265	quoting ambiguity) · N12→§4 audit/ label v3, protocol run<K>/ naming.
   266	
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
     1	# M0 run-4 known limits (v4 brief)
     2	
     3	1. Broker contracts doc-derived until M4 registration (config-discovery + canaries).
     4	2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
     5	3. Explosion-time estimator algorithm deferred to M1b design.
     6	4. Constants (G=30 d, T_enrich=24 h, T_settle=72 h, queue depth cap value, retry N)
     7	   are defaults frozen in the M1a schema doc, tunable before M4/M5 threshold freezes.
     8	5. Trials-ledger formalization arrives with M2a.
     9	6. The classification taxonomy behind episode hysteresis is deferred to the M1a
    10	   schema doc (rule + ordering authority are specified in §5).
    11	7. Same-author revision risk: check N11's fix in substance — the four-identity model
    12	   must actually separate what run 3 said was conflated.
     1	#!/bin/zsh
     2	# Exact reproduction of M0 audit run 5. Run from the RubinLAT project root.
     3	set -e
     4	RUN=audits/M0_design/run5
     5	MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
     6	codex exec --skip-git-repo-check --sandbox read-only \
     7	  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
     8	  < /dev/null > $RUN/codex_findings.md 2>&1
     1	# M0 run-5 manifest (2026-07-17 12:14 CDT)
     2	
     3	Audited files (SHA256):
     4	a551a4cad1ce5926421a039766a5fdefe8ebea953898c17e034cb567fdb331f5  PROJECT_BRIEF.md
     5	85c4adc33e2cafa86e800606b356d92e43fc1cbfa3be5a48061d307b3850379d  AUDIT_PROTOCOL.md
     6	decc7c135dc58a3dfa041436f1b9e509173d73fe9381656bbb96b32d28788f35  audits/M0_design/run5/SPEC.md
     7	ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run5/KNOWN_LIMITS.md
     8	8aecc73d7c72edc0ed17167d88b7a3e405377996e53bf64b4b43721c2e92a2be  audits/M0_design/run5/audit_prompt.txt
     9	aad30acd31b4948ef51a5e5acca76003adec18a05640affcfff475306add45d4  audits/M0_design/run5/RERUN.sh
    10	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
    11	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
    12	3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
    13	db4c3938cc42ed87caeb4c83453b2af2d1999abd80675ddc25553af4c470af49  audits/M0_design/run4/codex_findings.md
    14	
    15	Rerun: execute audits/M0_design/run5/RERUN.sh from the project root (hashed above).
    16	Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)

collab: Wait
codex
The hash chain and executable rerun script check out. One substantive edge case remains under reconciliation: an `INCOMPLETE` input may be missing the very `diaObjectId`/epoch needed to construct the declared event key, so I’m treating the distinction between a raw ingest record and an eligible event as part of the M1a identity contract—not merely a coding detail.
exec
/bin/zsh -lc "zsh -n audits/M0_design/run5/RERUN.sh && zsh -c 'RUN=audits/M0_design/run5; MSHA="'$(shasum -a 256 $RUN/MANIFEST.md | awk "{print '"\\\\\\"'$1}"); print -r -- $MSHA'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
awk: syntax error at source line 1
 context is
	{print >>>  \ <<< $1}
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
