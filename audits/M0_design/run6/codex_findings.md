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
   156	  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
   157	  silently dropped, never promoted, never scheduled, never a job attempt.
   158	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
   159	  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
   160	  optional [F7].
   161	
   162	## 6. Detection gates — two, not one [F4]
   163	
   164	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   165	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   166	- **Science gate** (external): post-trials significance given the channel's search
   167	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   168	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   169	  **human review** — required before any GCN-style text is emitted.
   170	
   171	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   172	
   173	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   174	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   175	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   176	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   177	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   178	on the FAR curve, held-out control fields, and injection–recovery per event-class
   179	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   180	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   181	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   182	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   183	
   184	## 8. Reproducibility & environment [F11,F16]
   185	
   186	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   187	  only from immutable snapshots referenced by hash.
   188	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   189	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   190	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   191	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   192	  the source project is not a git repo.
   193	
   194	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   195	
   196	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   197	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   198	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   199	  set (real Rubin packets incl. null-field ones), a durable job queue with a depth
   200	  cap + backpressure policy, and baseline observability (structured logs +
   201	  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
   202	  schemas [N11]. Exit: schema validation suite green; mirror sync idempotence test;
   203	  **end-to-end vertical slice on a recorded fixture** — fixture → AlertEvent →
   204	  scheduled job under a fake clock → stub analysis → schema-valid report JSON —
   205	  plus a queue kill/restart test with no job loss, and an identity-collision test
   206	  (same-revision retry + input-change revision + supersession) [F14,N5,N11].
   207	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   208	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   209	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   210	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   211	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   212	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   213	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   214	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   215	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   216	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   217	  bound), and the diagnostic tolerances for the Xing quadruplet.
   218	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   219	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   220	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   221	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   222	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
   223	  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
   224	  finality values, an EXHAUSTED revision, a superseded-revision banner, and a
   225	  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
   226	  regenerates any report byte-identically from its manifest+hashes.
   227	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   228	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
   229	  until the count is met); zero event loss vs broker replay cross-check; consumer
   230	  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
   231	  episode logic exercised by **deterministic replay of a recorded re-brightening
   232	  fixture** (not a chance live one); all events persisted locally.
   233	- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
   234	  14-day live soak with ≥20 completed jobs (extend until met) — job fires ≤ 30 min
   235	  after its run conditions become true; FINAL report ≤ 24 h after the finality
   236	  watermark (§4) is reached; kill/restart and 24-h-backlog drills pass;
   237	  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
   238	  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; a
   239	  queue-overload drill (2× depth cap) exercises the backpressure policy [F14];
   240	  monitoring dashboards + alerting live.
   241	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   242	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   243	  sign-off recorded.
   244	
   245	## 10. Audit-response map (run 1 → v2)
   246	
   247	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   248	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   249	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   250	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   251	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   252	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   253	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   254	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   255	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   256	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   257	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   258	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   259	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   260	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   261	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   262	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   263	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
   264	§9-M1a identity freeze + collision test, §9-M3 outcome×finality renderings ·
   265	N12→header + protocol-version labels · F9→§5 ordering authority + classification
   266	hysteresis · F14→§9-M1a depth cap/backpressure + §9-M5 overload drill · F15/N7→run-4
   267	bundle: manifest-bound prompt + instantiated rerun command.
   268	Run 4 (v5): N11 residue→§4 stable window SLOTS across T_exp revisions; fingerprint =
   269	canonical execution-input record incl. seed RA/Dec + reference epoch; revision-level
   270	EXHAUSTED separated from attempt FAILED; §9-M3 fixtures updated · F15/N7→run-5
   271	RERUN.sh (executable, hashed — no quoting ambiguity) · N12→§4 audit/ label v3,
   272	protocol run<K>/ naming.
   273	Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE (broker, topic,
   274	offset) with states PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by
   275	promotion once eligibility fields exist; §5, report/, §9-M3 relabeled
   276	message-level · F15/N7→protocol canonical command = the bundle's RERUN.sh ·
   277	N12→run-bundle KNOWN_LIMITS labels.
   278	
   279	## 11. Risks (unchanged from v1 where still true)
   280	
   281	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   282	early in LSST ops; latency expectation management (report states its data horizon);
   283	SOURCE-vs-Extended class choice justified by injections in M2b.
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
     1	# M0 spec (verbatim from PROJECT_BRIEF v6 §9)
     2	
     3	> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
     4	
     5	Run-6 audit question: run 5 left ONE blocking item — the final N11 residue:
     6	INCOMPLETE was attached to an EVENT identity whose fields are exactly what an
     7	incomplete alert is missing. v6 adds identity level 0 (RAW MESSAGE = broker,
     8	topic, offset/messageId; states PROMOTED/INCOMPLETE/DEAD_LETTERED) and makes
     9	EVENT exist only by promotion once eligibility fields are present; §5, report/,
    10	and §9-M3 relabeled to message level. Also closed: F15/N7 (protocol canonical
    11	command = RERUN.sh) and N12 (bundle KNOWN_LIMITS labels).
    12	Design-stage PASS standard: deferred implementation details are acceptable when
    13	explicitly tracked in KNOWN_LIMITS or milestone exit criteria — FAIL is reserved
    14	for defects that would corrupt M1a/M1b if implementation started now.
     1	# M0 run-6 known limits (v6 brief)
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
     1	# M0 run-6 manifest (2026-07-17 12:27 CDT)
     2	
     3	Audited files (SHA256):
     4	cf799556f685909c25f4212635a87f79881d84088025f4d7645354fbb684b51f  PROJECT_BRIEF.md
     5	6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
     6	3fc76fba75c56bfadd4c0258d170ba18e2a833bb0810fe788e88c74c472c9d8e  audits/M0_design/run6/SPEC.md
     7	6dca16f2220a7777701b5efc0f5b49e1080aecab2b18bd6f3b6d54370401f4d1  audits/M0_design/run6/KNOWN_LIMITS.md
     8	4c258b72455f11c8c37326a08aa7f4cd26f3dbe069cdb994db4f93774b909f0f  audits/M0_design/run6/audit_prompt.txt
     9	57b36e67e501055436896821754b79d5ad6c6916cbaecf26ec5e0871f06eafda  audits/M0_design/run6/RERUN.sh
    10	cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
    11	7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
    12	3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md
    13	db4c3938cc42ed87caeb4c83453b2af2d1999abd80675ddc25553af4c470af49  audits/M0_design/run4/codex_findings.md
    14	85bb400b7ae8d79f3582399f49f8579b42fe87f6bfd3f963b3a5048f11e32da9  audits/M0_design/run5/codex_findings.md
    15	
    16	Rerun: execute audits/M0_design/run6/RERUN.sh from the project root (hashed above).
    17	Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)
     1	#!/bin/zsh
     2	# Exact reproduction of M0 audit run 5. Run from the RubinLAT project root.
     3	set -e
     4	RUN=audits/M0_design/run6
     5	MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
     6	codex exec --skip-git-repo-check --sandbox read-only \
     7	  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
     8	  < /dev/null > $RUN/codex_findings.md 2>&1

exec
/bin/zsh -lc 'for f in audits/M0_design/run{1,2,3,4,5}/codex_findings.md; do echo "$f"; rg -n "''^(#|##|###|'"\\|.*(Finding|Status)|\\*\\*?(F|N)[0-9]+|FINDING|VERDICT:|Resolution|PARTIAL|BLOCK|Major|Minor|Critical)\" \""'$f" | tail -n 120; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run1/codex_findings.md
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
audits/M0_design/run2/codex_findings.md
583:## No commits yet on main
881:### Per-finding resolution
883:| Finding | Status | Why |
902:### New findings
917:VERDICT: FAIL (blocking findings: 11)
920:### Per-finding resolution
922:| Finding | Status | Why |
941:### New findings
956:VERDICT: FAIL (blocking findings: 11)
audits/M0_design/run3/codex_findings.md
48:# M0 run-3 manifest (2026-07-17 11:42 CDT)
1247:| Run-2 item | Status | Substantive assessment |
1264:### NEW findings
1269:VERDICT: FAIL (blocking findings: 1)
1274:| Run-2 item | Status | Substantive assessment |
1291:### NEW findings
1296:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run4/codex_findings.md
62:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
79:## 1. Verified operational constraints (researched 2026-07-17; sources inline)
104:## 2. Prior art (adapt, don't invent)
115:## 3. Science channels — reference epochs differ [F2]
125:## 4. Architecture
182:## 5. Identity, time, and schemas [F9]
206:## 6. Detection gates — two, not one [F4]
215:## 7. Multiplet ("triplet") search — statistical requirements [F5]
228:## 8. Reproducibility & environment [F11,F16]
238:## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
289:## 10. Audit-response map (run 1 → v2)
313:## 11. Risks (unchanged from v1 where still true)
322:# Audit protocol — Codex gate on every milestone (v3)
329:## Per-run immutable bundles [N7]
346:## Running the audit [N9]
364:## Loop
371:## Division of labor
379:# M0 spec (verbatim from PROJECT_BRIEF v4 §9)
394:# M0 run-4 known limits (v4 brief)
410:# M0 run-4 manifest (2026-07-17 11:59 CDT)
668:VERDICT: FAIL (blocking findings: 15)
719:VERDICT: FAIL (blocking findings: 15)
765:### Per-finding resolution
767:| Finding | Status | Why |
786:### New findings
801:VERDICT: FAIL (blocking findings: 11)
804:### Per-finding resolution
806:| Finding | Status | Why |
825:### New findings
840:VERDICT: FAIL (blocking findings: 11)
932:| Run-2 item | Status | Substantive assessment |
949:### NEW findings
954:VERDICT: FAIL (blocking findings: 1)
959:| Run-2 item | Status | Substantive assessment |
976:### NEW findings
981:VERDICT: FAIL (blocking findings: 1)
1688:### Per-finding resolution
1690:| Finding | Status | Why |
1709:### New findings
1724:VERDICT: FAIL (blocking findings: 11)
1727:### Per-finding resolution
1729:| Finding | Status | Why |
1748:### New findings
1763:VERDICT: FAIL (blocking findings: 11)
2589:| Finding | Status | Assessment |
2602:VERDICT: FAIL (blocking findings: 1)
2607:| Finding | Status | Assessment |
2620:VERDICT: FAIL (blocking findings: 1)
audits/M0_design/run5/codex_findings.md
2902:VERDICT: FAIL (blocking findings: 15)
2953:VERDICT: FAIL (blocking findings: 15)
3019:### Per-finding resolution
3021:| Finding | Status | Why |
3040:### New findings
3055:VERDICT: FAIL (blocking findings: 11)
3058:### Per-finding resolution
3060:| Finding | Status | Why |
3079:### New findings
3094:VERDICT: FAIL (blocking findings: 11)
3186:| Run-2 item | Status | Substantive assessment |
3203:### NEW findings
3208:VERDICT: FAIL (blocking findings: 1)
3213:| Run-2 item | Status | Substantive assessment |
3230:### NEW findings
3235:VERDICT: FAIL (blocking findings: 1)
3345:| Finding | Status | Assessment |
3358:VERDICT: FAIL (blocking findings: 1)
3363:| Finding | Status | Assessment |
3376:VERDICT: FAIL (blocking findings: 1)
4243:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
4260:## 1. Verified operational constraints (researched 2026-07-17; sources inline)
4285:## 2. Prior art (adapt, don't invent)
4296:## 3. Science channels — reference epochs differ [F2]
4306:## 4. Architecture
4363:## 5. Identity, time, and schemas [F9]
4387:## 6. Detection gates — two, not one [F4]
4396:## 7. Multiplet ("triplet") search — statistical requirements [F5]
4409:## 8. Reproducibility & environment [F11,F16]
4419:## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
4470:## 10. Audit-response map (run 1 → v2)
4494:## 11. Risks (unchanged from v1 where still true)
4735:| Item | Status | Assessment / action |
4744:VERDICT: FAIL (blocking findings: 1)
4749:| Item | Status | Assessment / action |
4758:VERDICT: FAIL (blocking findings: 1)

exec
/bin/zsh -lc "sed -n '4720,4765p' audits/M0_design/run5/codex_findings.md && sed -n '2570,2630p' audits/M0_design/run4/codex_findings.md && sed -n '1235,1305p' audits/M0_design/run3/codex_findings.md && sed -n '870,965p' audits/M0_design/run2/codex_findings.md && sed -n '990,1070p' audits/M0_design/run1/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
/bin/zsh -lc "rg -n -i \"partition|offset/message|messageId|message ID|RAW MESSAGE|four-identity|five identit|schemas \\(\" PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run{1,2,3,4,5,6}/*.md audits/M0_design/run6/RERUN.sh" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run4/KNOWN_LIMITS.md:4:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run4/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run2/KNOWN_LIMITS.md:7:   partitioning in v1) — that is why the M1b TS gate is widened to [20,40] instead of
audits/M0_design/run2/codex_findings.md:208:    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
audits/M0_design/run2/codex_findings.md:229:   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run2/codex_findings.md:267:   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run2/codex_findings.md:363:     7	   partitioning in v1) — that is why the M1b TS gate is widened to [20,40] instead of
audits/M0_design/run2/codex_findings.md:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run2/codex_findings.md:913:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run2/codex_findings.md:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run2/codex_findings.md:952:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run3/codex_findings.md:87:     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
audits/M0_design/run3/codex_findings.md:243:    91	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run3/codex_findings.md:265:   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run3/codex_findings.md:276:   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run3/codex_findings.md:315:   163	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run3/codex_findings.md:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:480:   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run3/codex_findings.md:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run3/codex_findings.md:519:   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run3/codex_findings.md:1062:   208	    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
audits/M0_design/run3/codex_findings.md:1083:   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run3/codex_findings.md:1121:   267	   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run5/KNOWN_LIMITS.md:4:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run5/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run3/KNOWN_LIMITS.md:5:2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
audits/M0_design/run6/SPEC.md:7:incomplete alert is missing. v6 adds identity level 0 (RAW MESSAGE = broker,
audits/M0_design/run6/SPEC.md:8:topic, offset/messageId; states PROMOTED/INCOMPLETE/DEAD_LETTERED) and makes
audits/M0_design/run6/KNOWN_LIMITS.md:4:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run6/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
PROJECT_BRIEF.md:77:            IDENTITY MODEL [N2,N11] — five identities, never conflated:
PROJECT_BRIEF.md:78:              0. RAW MESSAGE = (broker, topic, offset/messageId): the ingest
PROJECT_BRIEF.md:84:                 a raw message that carries all eligibility fields (§5).  Only
PROJECT_BRIEF.md:117:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
PROJECT_BRIEF.md:130:            supersession pointer, trials context; INCOMPLETE raw messages render
PROJECT_BRIEF.md:141:  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
PROJECT_BRIEF.md:152:- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
PROJECT_BRIEF.md:158:- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
PROJECT_BRIEF.md:197:- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
PROJECT_BRIEF.md:201:  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
PROJECT_BRIEF.md:263:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
PROJECT_BRIEF.md:273:Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE (broker, topic,
audits/M0_design/run6/codex_findings.md:15:TASK: judge whether run-5's single blocking item (INCOMPLETE attached to an EVENT identity whose fields are missing) is RESOLVED by the v6 RAW-MESSAGE identity level with promotion-to-EVENT, whether the run-5 nonblocking partials (protocol canonical command; KNOWN_LIMITS labels) are closed, and whether v6 introduced any defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run6/codex_findings.md:142:    77	            IDENTITY MODEL [N2,N11] — five identities, never conflated:
audits/M0_design/run6/codex_findings.md:143:    78	              0. RAW MESSAGE = (broker, topic, offset/messageId): the ingest
audits/M0_design/run6/codex_findings.md:149:    84	                 a raw message that carries all eligibility fields (§5).  Only
audits/M0_design/run6/codex_findings.md:182:   117	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run6/codex_findings.md:195:   130	            supersession pointer, trials context; INCOMPLETE raw messages render
audits/M0_design/run6/codex_findings.md:206:   141	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run6/codex_findings.md:217:   152	- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
audits/M0_design/run6/codex_findings.md:223:   158	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run6/codex_findings.md:262:   197	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run6/codex_findings.md:266:   201	  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run6/codex_findings.md:328:   263	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run6/codex_findings.md:338:   273	Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE (broker, topic,
audits/M0_design/run6/codex_findings.md:409:     7	incomplete alert is missing. v6 adds identity level 0 (RAW MESSAGE = broker,
audits/M0_design/run6/codex_findings.md:410:     8	topic, offset/messageId; states PROMOTED/INCOMPLETE/DEAD_LETTERED) and makes
audits/M0_design/run6/codex_findings.md:420:     4	2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run6/codex_findings.md:427:    11	7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run6/codex_findings.md:603:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
audits/M0_design/run6/codex_findings.md:617:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
audits/M0_design/run6/codex_findings.md:761:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run6/codex_findings.md:781:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run6/codex_findings.md:800:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run6/codex_findings.md:820:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:15:TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run4/codex_findings.md:164:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run4/codex_findings.md:187:  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run4/codex_findings.md:202:- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md:241:- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run4/codex_findings.md:245:  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run4/codex_findings.md:307:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run4/codex_findings.md:397:2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run4/codex_findings.md:404:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run4/codex_findings.md:438:TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run4/codex_findings.md:469:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:475:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:777:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:797:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:816:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:836:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:990:243-    91	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run4/codex_findings.md:1125:87-     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
audits/M0_design/run4/codex_findings.md:1202:265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run4/codex_findings.md:1213:276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md:1223:315:   163	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run4/codex_findings.md:1305:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1324:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1348:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1368:480-   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:1384:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1404:519-   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:1598:1083-   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md:1608:1121:   267	   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run4/codex_findings.md:1700:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1720:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:1739:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:1759:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run4/codex_findings.md:1830:   208	    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
audits/M0_design/run4/codex_findings.md:1855:   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md:1893:   267	   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run4/codex_findings.md:2057:265:   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run4/codex_findings.md:2068:276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md:2113:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2132:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2153:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2186:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run4/codex_findings.md:2307:1083-   229	   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run4/codex_findings.md:2412:   103	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run4/codex_findings.md:2435:   126	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run4/codex_findings.md:2471:   246	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run4/codex_findings.md:2550:     2	TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run5/codex_findings.md:222:   111	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run5/codex_findings.md:246:   135	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:262:   151	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:301:   190	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run5/codex_findings.md:305:   194	  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run5/codex_findings.md:367:   256	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run5/codex_findings.md:399:     4	2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run5/codex_findings.md:406:    11	7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run5/codex_findings.md:501:audits/M0_design/run4/codex_findings.md:15:TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run5/codex_findings.md:577:audits/M0_design/run4/codex_findings.md-187-  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:592:audits/M0_design/run4/codex_findings.md-202-- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:600:audits/M0_design/run4/codex_findings.md-241-- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run5/codex_findings.md:604:audits/M0_design/run4/codex_findings.md-245-  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run5/codex_findings.md:656:audits/M0_design/run4/codex_findings.md:307:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run5/codex_findings.md:710:audits/M0_design/run4/codex_findings.md-397-2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run5/codex_findings.md:717:audits/M0_design/run4/codex_findings.md:404:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run5/codex_findings.md:735:audits/M0_design/run4/codex_findings.md:438:TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run5/codex_findings.md:765:audits/M0_design/run4/codex_findings.md-469-893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:771:audits/M0_design/run4/codex_findings.md-475-932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:858:audits/M0_design/run4/codex_findings.md-777-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:878:audits/M0_design/run4/codex_findings.md-797-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:897:audits/M0_design/run4/codex_findings.md-816-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:917:audits/M0_design/run4/codex_findings.md-836-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:992:audits/M0_design/run4/codex_findings.md-990-243-    91	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run5/codex_findings.md:1121:audits/M0_design/run4/codex_findings.md-1125-87-     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
audits/M0_design/run5/codex_findings.md:1180:audits/M0_design/run4/codex_findings.md-1202-265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:1227:audits/M0_design/run4/codex_findings.md-1305-409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1246:audits/M0_design/run4/codex_findings.md-1324-428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1267:audits/M0_design/run4/codex_findings.md-1348-460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1287:audits/M0_design/run4/codex_findings.md-1368-480-   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:1303:audits/M0_design/run4/codex_findings.md-1384-499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1323:audits/M0_design/run4/codex_findings.md-1404-519-   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:1514:audits/M0_design/run4/codex_findings.md-1700-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1534:audits/M0_design/run4/codex_findings.md-1720-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:1553:audits/M0_design/run4/codex_findings.md-1739-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1573:audits/M0_design/run4/codex_findings.md-1759-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:1630:audits/M0_design/run4/codex_findings.md-2068-276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:1675:audits/M0_design/run4/codex_findings.md-2113-409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1694:audits/M0_design/run4/codex_findings.md-2132-428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1715:audits/M0_design/run4/codex_findings.md-2153-460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1748:audits/M0_design/run4/codex_findings.md-2186-499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:1938:audits/M0_design/run4/codex_findings.md-2435-   126	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:1959:audits/M0_design/run4/codex_findings.md:2471:   246	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run5/codex_findings.md:1994:audits/M0_design/run4/codex_findings.md:2550:     2	TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run5/codex_findings.md:2127:audits/M0_design/run3/codex_findings.md-87-     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
audits/M0_design/run5/codex_findings.md:2186:audits/M0_design/run3/codex_findings.md-265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:2239:audits/M0_design/run3/codex_findings.md-409-893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:2258:audits/M0_design/run3/codex_findings.md-428-932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:2290:audits/M0_design/run3/codex_findings.md-460-   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:2310:audits/M0_design/run3/codex_findings.md-480-   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:2329:audits/M0_design/run3/codex_findings.md-499-   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:2349:audits/M0_design/run3/codex_findings.md-519-   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:2745:audits/M0_design/run2/codex_findings.md-893-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:2765:audits/M0_design/run2/codex_findings.md-913-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:2784:audits/M0_design/run2/codex_findings.md-932-| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:2804:audits/M0_design/run2/codex_findings.md-952-10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:3031:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3051:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:3070:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3090:10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
audits/M0_design/run5/codex_findings.md:3306:     2	TASK: (1) judge whether run-3's single blocking finding N11 (identity/state conflation) is RESOLVED in substance by the v4 four-identity model (event / logical job / input revision / attempt, with orthogonal lifecycle/outcome/finality); (2) judge the run-3 partials F9, F14, F15/N7, N8 and minor N12 as claimed in PROJECT_BRIEF section 10; (3) check v4 introduced no new defect that would corrupt M1a/M1b if implementation started now. Apply the design-stage PASS standard in SPEC.md.
audits/M0_design/run5/codex_findings.md:3459:164-                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run5/codex_findings.md:3474:202-- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:3499:469:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3505:475:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3609:777:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3635:816:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3677:1202-265-   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:3688:1213-276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:3698:1223-315:   163	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run5/codex_findings.md:3713:1305:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3732:1324:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3756:1348:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3782:1384:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3881:1700:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3907:1739:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:3942:1830-   208	    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
audits/M0_design/run5/codex_findings.md:3968:2057-265:   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:3979:2068-276-   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:4004:2113:409:893:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:4023:2132:428:932:| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:4044:2153:460:   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:4070:2186:499:   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
audits/M0_design/run5/codex_findings.md:4195:2412-   103	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run5/codex_findings.md:4345:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run5/codex_findings.md:4368:  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
audits/M0_design/run5/codex_findings.md:4383:- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:4422:- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run5/codex_findings.md:4426:  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run5/codex_findings.md:4488:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run5/codex_findings.md:4543:   111	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
audits/M0_design/run5/codex_findings.md:4570:   151	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
audits/M0_design/run5/codex_findings.md:4576:   190	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
audits/M0_design/run5/codex_findings.md:4580:   194	  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
audits/M0_design/run5/codex_findings.md:4625:   256	Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
audits/M0_design/run5/codex_findings.md:4681:     4	2. PROFILE_SN-r1 omits PSF partitioning (widened M1b gate); r2 tracked.
audits/M0_design/run5/codex_findings.md:4688:    11	7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run5/codex_findings.md:4737:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |
audits/M0_design/run5/codex_findings.md:4751:| N11 | **PARTIAL — major, blocking** | Stable slots, fingerprinting, UUID attempts, and revision-level `EXHAUSTED` are resolved. However, `INCOMPLETE` belongs to an `EVENT` keyed by `(diaObjectId, episodeId)`, while missing `diaObjectId` or epoch causes `INCOMPLETE` ([§4](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:76), [§5](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:146)). Such input cannot form the declared event identity. **Action:** define a raw-ingest/message identity with an optional event reference, promoting it to `EVENT` only after eligibility fields exist. |

codex
The prior procedural partials are closed: the protocol now makes the bundle script canonical, the script binds the manifest SHA, and the run-6/v6 KNOWN_LIMITS label is correct. The remaining scrutiny is on whether the new raw-message key is actually collision-safe and fully carried into M1a’s contracts.
web search: 
web search: site:kafka.apache.org documentation offset unique within each partition topic partition offset message identity
exec
/bin/zsh -lc 'rg -n "INCOMPLETE|PROMOTED|DEAD_LETTERED|RAW MESSAGE|raw message|four-identity|five identities|object identifier|diaObjectId" PROJECT_BRIEF.md audits/M0_design/run6/{SPEC.md,KNOWN_LIMITS.md}' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M0_design/run6/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run6/SPEC.md:6:INCOMPLETE was attached to an EVENT identity whose fields are exactly what an
audits/M0_design/run6/SPEC.md:7:incomplete alert is missing. v6 adds identity level 0 (RAW MESSAGE = broker,
audits/M0_design/run6/SPEC.md:8:topic, offset/messageId; states PROMOTED/INCOMPLETE/DEAD_LETTERED) and makes
PROJECT_BRIEF.md:5:(`audits/M0_design/run5/codex_findings.md`) FAIL/1 (last N11 residue: INCOMPLETE
PROJECT_BRIEF.md:77:            IDENTITY MODEL [N2,N11] — five identities, never conflated:
PROJECT_BRIEF.md:78:              0. RAW MESSAGE = (broker, topic, offset/messageId): the ingest
PROJECT_BRIEF.md:80:                 Message state: PROMOTED | INCOMPLETE (quarantined, §5) |
PROJECT_BRIEF.md:81:                 DEAD_LETTERED.  INCOMPLETE lives HERE — a message missing
PROJECT_BRIEF.md:83:              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
PROJECT_BRIEF.md:84:                 a raw message that carries all eligibility fields (§5).  Only
PROJECT_BRIEF.md:108:              pointer; INCOMPLETE events get an ingest-level notice instead.
PROJECT_BRIEF.md:130:            supersession pointer, trials context; INCOMPLETE raw messages render
PROJECT_BRIEF.md:143:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
PROJECT_BRIEF.md:152:- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
PROJECT_BRIEF.md:153:  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
PROJECT_BRIEF.md:155:  INCOMPLETE: quarantined under its (broker, topic, offset) identity, enrichment
PROJECT_BRIEF.md:156:  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
PROJECT_BRIEF.md:201:  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
PROJECT_BRIEF.md:225:  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
PROJECT_BRIEF.md:258:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
PROJECT_BRIEF.md:263:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
PROJECT_BRIEF.md:273:Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE (broker, topic,
PROJECT_BRIEF.md:274:offset) with states PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by

exec
/bin/zsh -lc "awk '/"'^[0-9a-f]{64}  / {print}'"' audits/M0_design/run6/MANIFEST.md | shasum -a 256 -c && ls -l audits/M0_design/run6/RERUN.sh && zsh -n audits/M0_design/run6/RERUN.sh && tail -n 25 audits/M0_design/run6/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
PROJECT_BRIEF.md: OK
AUDIT_PROTOCOL.md: OK
audits/M0_design/run6/SPEC.md: OK
audits/M0_design/run6/KNOWN_LIMITS.md: OK
audits/M0_design/run6/audit_prompt.txt: OK
audits/M0_design/run6/RERUN.sh: OK
audits/M0_design/run1/codex_findings.md: OK
audits/M0_design/run2/codex_findings.md: OK
audits/M0_design/run3/codex_findings.md: OK
audits/M0_design/run4/codex_findings.md: OK
audits/M0_design/run5/codex_findings.md: OK
-rwxr-xr-x  1 salim  staff  346 Jul 17 12:27 audits/M0_design/run6/RERUN.sh
audits/M0_design/run6/KNOWN_LIMITS.md:11:7. Same-author revision risk: check N11's fix in substance — the four-identity model
audits/M0_design/run6/SPEC.md:6:INCOMPLETE was attached to an EVENT identity whose fields are exactly what an
audits/M0_design/run6/SPEC.md:7:incomplete alert is missing. v6 adds identity level 0 (RAW MESSAGE = broker,
audits/M0_design/run6/SPEC.md:8:topic, offset/messageId; states PROMOTED/INCOMPLETE/DEAD_LETTERED) and makes
PROJECT_BRIEF.md:5:(`audits/M0_design/run5/codex_findings.md`) FAIL/1 (last N11 residue: INCOMPLETE
PROJECT_BRIEF.md:77:            IDENTITY MODEL [N2,N11] — five identities, never conflated:
PROJECT_BRIEF.md:78:              0. RAW MESSAGE = (broker, topic, offset/messageId): the ingest
PROJECT_BRIEF.md:80:                 Message state: PROMOTED | INCOMPLETE (quarantined, §5) |
PROJECT_BRIEF.md:81:                 DEAD_LETTERED.  INCOMPLETE lives HERE — a message missing
PROJECT_BRIEF.md:83:              1. EVENT = (diaObjectId, episodeId): created only by PROMOTION of
PROJECT_BRIEF.md:84:                 a raw message that carries all eligibility fields (§5).  Only
PROJECT_BRIEF.md:108:              pointer; INCOMPLETE events get an ingest-level notice instead.
PROJECT_BRIEF.md:130:            supersession pointer, trials context; INCOMPLETE raw messages render
PROJECT_BRIEF.md:143:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
PROJECT_BRIEF.md:152:- **Minimum eligibility [N4,N11]:** ingest operates on RAW MESSAGES (§4, level 0).
PROJECT_BRIEF.md:153:  A message is PROMOTED to an AlertEvent only if it carries an object identifier,
PROJECT_BRIEF.md:155:  INCOMPLETE: quarantined under its (broker, topic, offset) identity, enrichment
PROJECT_BRIEF.md:156:  retried with timeout T_enrich (default 24 h), then DEAD_LETTERED — never
PROJECT_BRIEF.md:201:  per-lifecycle/outcome metrics). The §4 four-identity model is frozen in these
PROJECT_BRIEF.md:225:  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
PROJECT_BRIEF.md:258:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
PROJECT_BRIEF.md:263:Run 3 (v4): N11→§4 four-identity model with orthogonal lifecycle/outcome/finality,
PROJECT_BRIEF.md:273:Run 5 (v6): N11 final residue→§4 identity level 0 RAW MESSAGE (broker, topic,
PROJECT_BRIEF.md:274:offset) with states PROMOTED/INCOMPLETE/DEAD_LETTERED; EVENT created only by


exec
/bin/zsh -lc "sed -n '4240,4525p' audits/M0_design/run5/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'git status --short && git log --oneline --decorate -8 -- PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/run6' in /Users/salim/Desktop/Projects/RubinLAT
 exited 128 in 9138ms:
2026-07-17 12:31:56.023 xcodebuild[40734:96030133]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 12:31:56.736 xcodebuild[40734:96030132] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-MKZavuc8' (errno=Operation not permitted)
2026-07-17 12:31:57.944 xcodebuild[40804:96030396]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 12:31:58.291 xcodebuild[40804:96030395] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? notes/
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-Uys8s6Tn' (errno=Operation not permitted)
2026-07-17 12:32:00.752 xcodebuild[40810:96030424]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 12:32:01.105 xcodebuild[40810:96030423] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-OsDOo0id' (errno=Operation not permitted)
2026-07-17 12:32:01.977 xcodebuild[40814:96030446]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 12:32:02.318 xcodebuild[40814:96030445] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
fatal: your current branch 'main' does not have any commits yet

web search: 
web search: site:kafka.apache.org/40 Kafka offsets unique within partition official
codex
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
