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
session id: 019f70f5-9884-7171-a519-f6d17516d6b7
--------
user
You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
codex
I’ll verify the pinned bundle first, then assess every run-2 blocker against v3 and independently scan the new design content for defects that could corrupt M1a/M1b. I’ll apply the stated design-stage deferral rule strictly.
exec
/bin/zsh -lc "pwd && rg --files audits/M0_design/run3 audits/M0_design/run2 audits/M0_design/run1 | sort && rg --files | rg '("'^|/)(PROJECT_BRIEF|AUDIT_PROTOCOL|PROJECT_BRIEF_v1)'"\\.md"'$'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/RubinLAT
audits/M0_design/run1/SPEC.md
audits/M0_design/run1/codex_findings.md
audits/M0_design/run2/KNOWN_LIMITS.md
audits/M0_design/run2/codex_findings.md
audits/M0_design/run3/KNOWN_LIMITS.md
audits/M0_design/run3/MANIFEST.md
audits/M0_design/run3/SPEC.md
audits/M0_design/run3/audit_prompt.txt
audits/M0_design/run3/codex_findings.md
notes/archive/PROJECT_BRIEF_v1.md
AUDIT_PROTOCOL.md
PROJECT_BRIEF.md

exec
/bin/zsh -lc "wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md notes/archive/PROJECT_BRIEF_v1.md audits/M0_design/run1/codex_findings.md audits/M0_design/run2/codex_findings.md audits/M0_design/run3/SPEC.md audits/M0_design/run3/KNOWN_LIMITS.md audits/M0_design/run3/MANIFEST.md && sed -n '1,240p' audits/M0_design/run3/MANIFEST.md && shasum -a 256 PROJECT_BRIEF.md AUDIT_PROTOCOL.md notes/archive/PROJECT_BRIEF_v1.md audits/M0_design/run1/codex_findings.md audits/M0_design/run2/codex_findings.md audits/M0_design/run3/SPEC.md audits/M0_design/run3/KNOWN_LIMITS.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     230 PROJECT_BRIEF.md
      53 AUDIT_PROTOCOL.md
      89 notes/archive/PROJECT_BRIEF_v1.md
    1064 audits/M0_design/run1/codex_findings.md
     956 audits/M0_design/run2/codex_findings.md
      11 audits/M0_design/run3/SPEC.md
      17 audits/M0_design/run3/KNOWN_LIMITS.md
      13 audits/M0_design/run3/MANIFEST.md
    2433 total
# M0 run-3 manifest (2026-07-17 11:42 CDT)

Audited files (SHA256):
9a841e75aface4f826d4a9a5bc241e28798a649c2bb62adeaf829af030116bcb  PROJECT_BRIEF.md
0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
4d93eba886df3284bac9654eb5015fc9cc8c31611eae2b4f7812e9163384b1a1  audits/M0_design/run3/SPEC.md
03e4c5f3022c21a34673226650b66d0f74227d847a20daf2ae8474bb85d49619  audits/M0_design/run3/KNOWN_LIMITS.md
22ce3524244bcee370204e926fd365b53d437455e2acfad69f57f450d981118b  notes/archive/PROJECT_BRIEF_v1.md
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md

Rerun command: see AUDIT_PROTOCOL.md v3 'Running the audit'; prompt stored as run3/audit_prompt.txt
Environment: doc-only audit, no data inputs; codex gpt-5.6-sol @ ultra (from run headers)
9a841e75aface4f826d4a9a5bc241e28798a649c2bb62adeaf829af030116bcb  PROJECT_BRIEF.md
0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
22ce3524244bcee370204e926fd365b53d437455e2acfad69f57f450d981118b  notes/archive/PROJECT_BRIEF_v1.md
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
4d93eba886df3284bac9654eb5015fc9cc8c31611eae2b4f7812e9163384b1a1  audits/M0_design/run3/SPEC.md
03e4c5f3022c21a34673226650b66d0f74227d847a20daf2ae8474bb85d49619  audits/M0_design/run3/KNOWN_LIMITS.md

exec
/bin/zsh -lc 'nl -ba audits/M0_design/run3/SPEC.md && nl -ba audits/M0_design/run3/KNOWN_LIMITS.md && nl -ba AUDIT_PROTOCOL.md && nl -ba PROJECT_BRIEF.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# M0 spec (verbatim from PROJECT_BRIEF v3 §9)
     2	
     3	> **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
     4	
     5	Deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
     6	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline, revised through
     7	audit runs 1 (15 blocking) and 2 (11 blocking).
     8	Audit question for run 3: does v3 resolve the run-2 partials (F1, F9, F14, F15) and
     9	new findings (N1-N10) in substance; is anything newly broken; is the design now fit
    10	to start M1a? Design-stage PASS standard: deferred implementation details are
    11	acceptable if explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
     1	# M0 run-3 known limits (v3 brief)
     2	
     3	1. Broker contract details remain doc-derived until M4 registration (config-discovery
     4	   + canaries mandated in §1).
     5	2. PROFILE_SN-r1 deliberately omits PSF-type partitioning (widened M1b TS gate);
     6	   r2 tracked in §4.
     7	3. Explosion-time estimator: approach specified, algorithm deferred to M1b design.
     8	4. Episode-rule constants (G=30 d, T_enrich=24 h) and latency margin are initial
     9	   defaults, frozen in the M1a schema doc and tunable before M4-entry threshold
    10	   freezing.
    11	5. Trials-ledger formalization arrives with M2a pre-registration.
    12	6. The v2->v3 revision was again written by the assistant that wrote v1/v2 — check
    13	   substance over wording, especially the finality watermark (N1), job-revision
    14	   identity (N2), and the M4/M5 sampling fixes (N5).
    15	7. SPEC/MANIFEST/immutable-run-dir mechanics are NEW in protocol v3 — this run 3 is
    16	   their first use; run1/run2 dirs were restructured retroactively (original findings
    17	   files preserved unmodified).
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
     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
     2	
     3	**v3 — 2026-07-17.** v2 responded to audit run 1 (FAIL, 15 blocking); v3 responds to
     4	run 2 (`audits/M0_design/codex_findings_run2.md`, FAIL, 11 blocking: partials
     5	F1/F9/F14/F15 + new N1–N10). Finding→section map in §10.
     6	v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`; v2 recoverable from the run-2 audit log.
     7	
     8	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
     9	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
    10	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
    11	produce versioned, reproducible per-alert reports.
    12	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
    13	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
    14	
    15	---
    16	
    17	## 1. Verified operational constraints (researched 2026-07-17; sources inline)
    18	
    19	- Rubin alert stream live 2026-02-24; LSST began 2026-06-30; up to ~7M alerts/night,
    20	  emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io).
    21	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
    22	  diaSource/forced-photometry history and cutouts are *nullable and schema-evolving*
    23	  (prompt-products.lsst.io; lsst/alert_packet schema v11.x). Every packet field we use
    24	  is optional in our schema, with broker-REST enrichment as fallback and a persistent
    25	  local object state as the source of truth.
    26	- **LAT data latency:** in practice ~8–12 h (Cicerone/Operations; 2FLGC arXiv:1906.11403)
    27	  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
    28	  *measured data horizons*, never on wall-clock alone (§4 scheduler).
    29	- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
    30	  i.e. **mutable** [F11]; fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
    31	  We maintain a local, atomically-synced, checksummed mirror; every analysis records the
    32	  data-horizon timestamp + input SHA256s it used.
    33	- Brokers: Lasair (SQL filters, Sherlock context incl. `ORPHAN` = *no catalog match only*
    34	  [F8] — necessary, not sufficient; must be combined with rise-rate/real-bogus/|b| cuts),
    35	  Fink (topic-per-filter Kafka; **fast-transient topic availability to be confirmed at
    36	  registration** [F8]), ALeRCE (REST classifier probabilities). **All endpoints, hostnames,
    37	  and topic formulas are configuration discovered at authenticated registration time and
    38	  validated with live canaries — never hard-coded from docs** [F8]. Broker replay queues
    39	  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
    40	  offsets are persisted locally with gap monitoring [F8].
    41	
    42	## 2. Prior art (adapt, don't invent)
    43	
    44	Seeded fixed-position TS/UL: LAT GW pipeline (arXiv:1606.04901), IceCube realtime
    45	follow-up (arXiv:2401.06666). Excess monitoring: FAVA. Multiplets: gamma_transients
    46	(Galaxies 11, 88), Akerlof matched filters (arXiv:1010.1436/1010.1588), DBSCAN
    47	(A&A 549, A138); Xing et al. FRB 20240114A quadruplet (arXiv:2411.06996 — **arXiv v1,
    48	unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
    49	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
    50	regression spec in `notes/sn2017egm_regression_target.md`.
    51	No published automated optical-survey→LAT seeded pipeline found (niche open).
    52	
    53	## 3. Science channels — reference epochs differ [F2]
    54	
    55	| | Channel A: SN-like | Channel B: GRB-like / orphan |
    56	|---|---|---|
    57	| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
    58	| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
    59	| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
    60	| Multiplet search | optional, long windows | core deliverable, short windows |
    61	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
    62	
    63	## 4. Architecture
    64	
    65	```
    66	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
    67	scheduler/  AlertEvent → per-window LATJobs.
    68	            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
    69	              horizons ≥ W_end, (b) quality-filtered GTI/exposure at the seed in
    70	              W > 0 (else reportable state NO_EXPOSURE).
    71	            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
    72	              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
    73	              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
    74	              spec). Runs before that are PROVISIONAL.
    75	            JOB IDENTITY [N2]: logical job ID = (event, channel, profile release,
    76	              window) — stable. Each execution is a RUN REVISION keyed by the input
    77	              snapshot hash; horizon advancement or same-horizon data corrections
    78	              produce a new revision of the SAME job, which supersedes prior
    79	              revisions (supersession recorded, old revisions kept).
    80	            JOB STATES [N8] — one enum: transient {WAITING_DATA, RUNNING};
    81	              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
    82	              FAILED = dead-letter after retry≤N.
    83	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
    84	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
    85	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
    86	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
    87	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
    88	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
    89	                (finding map → gtfindsrc behind the stability gate)
    90	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
    91	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
    92	                later release — r1's simplification is why the M1b TS gate is
    93	                widened  [N10]
    94	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
    95	            "detection" must beat the known-source hypothesis  [F3]
    96	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
    97	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
    98	            normalization resting at its non-negative lower boundary is the EXPECTED
    99	            null outcome and routes to the UL path, not FAILED.
   100	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   101	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   102	            carries: data horizon, input checksums, manifest version, job state
   103	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
   104	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
   105	            manifests+hashes, raw outputs)  [F15]
   106	```
   107	
   108	## 5. Identity, time, and schemas [F9]
   109	
   110	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   111	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   112	  every derived time names its scale.  `AlertEvent` also records the RECEIPT
   113	  timestamp, the source-message identity (broker, topic, Kafka offset / message ID),
   114	  and the filter/policy version that admitted it [F9].
   115	- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
   116	  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
   117	  the channel's detectability threshold (G per channel, default 30 d, frozen in the
   118	  M1a schema doc), or (b) the admitting classification changes category.  Logical
   119	  job ID and run revisions per §4 [N2].
   120	- **Minimum eligibility [N4]:** an AlertEvent must carry an object identifier,
   121	  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
   122	  quarantined, enrichment retried with timeout T_enrich (default 24 h), then
   123	  dead-lettered — never silently dropped, never scheduled.
   124	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
   125	  `code/schemas/`, frozen per release; all NON-eligibility packet fields are
   126	  optional [F7].
   127	
   128	## 6. Detection gates — two, not one [F4]
   129	
   130	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   131	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   132	- **Science gate** (external): post-trials significance given the channel's search
   133	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   134	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   135	  **human review** — required before any GCN-style text is emitted.
   136	
   137	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   138	
   139	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   140	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   141	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   142	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   143	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   144	on the FAR curve, held-out control fields, and injection–recovery per event-class
   145	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   146	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   147	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   148	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   149	
   150	## 8. Reproducibility & environment [F11,F16]
   151	
   152	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   153	  only from immutable snapshots referenced by hash.
   154	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   155	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   156	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   157	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   158	  the source project is not a git repo.
   159	
   160	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   161	
   162	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   163	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   164	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   165	  set (real Rubin packets incl. null-field ones), a durable job queue, and baseline
   166	  observability (structured logs + per-state job metrics). Exit: schema validation
   167	  suite green; mirror sync idempotence test; **end-to-end vertical slice on a
   168	  recorded fixture** — fixture → AlertEvent → scheduled job under a fake clock →
   169	  stub analysis → schema-valid report JSON — plus a queue kill/restart test with no
   170	  job loss [F14,N5].
   171	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   172	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   173	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   174	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   175	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   176	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   177	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   178	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   179	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   180	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   181	  bound), and the diagnostic tolerances for the Xing quadruplet.
   182	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   183	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   184	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   185	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   186	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; **all
   187	  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
   188	  rendered [N8]; trials ledger shown; one command regenerates any report
   189	  byte-identically from its manifest+hashes.
   190	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   191	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
   192	  until the count is met); zero event loss vs broker replay cross-check; consumer
   193	  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
   194	  episode logic exercised by **deterministic replay of a recorded re-brightening
   195	  fixture** (not a chance live one); all events persisted locally.
   196	- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
   197	  14-day live soak with ≥20 completed jobs (extend until met) — job fires ≤ 30 min
   198	  after its run conditions become true; FINAL report ≤ 24 h after the finality
   199	  watermark (§4) is reached; kill/restart and 24-h-backlog drills pass;
   200	  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
   201	  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; monitoring
   202	  dashboards + alerting live.
   203	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   204	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   205	  sign-off recorded.
   206	
   207	## 10. Audit-response map (run 1 → v2)
   208	
   209	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   210	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   211	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   212	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   213	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   214	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   215	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   216	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   217	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   218	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   219	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   220	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   221	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   222	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   223	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   224	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   225	
   226	## 11. Risks (unchanged from v1 where still true)
   227	
   228	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   229	early in LSST ops; latency expectation management (report states its data horizon);
   230	SOURCE-vs-Extended class choice justified by injections in M2b.

exec
/bin/zsh -lc "rg -n '"'^#|''^##|''^###|''^'"\\| (F1|F9|F14|F15|N[0-9]+)|"'^VERDICT|blocking|Partial|PARTIAL|UNRESOLVED|Resolved|RESOLVED'"' audits/M0_design/run2/codex_findings.md | tail -n 240" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
14:You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
31:notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
53:PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
80:audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
118:audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
123:audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)
131:     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
147:    20	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
361:     5	   topics in our notes may be stale. Resolved for real in M4.
375:     1	# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
521:  1013	VERDICT: FAIL (blocking findings: 15)
572:  1064	VERDICT: FAIL (blocking findings: 15)
583:## No commits yet on main
881:### Per-finding resolution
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
902:### New findings
917:VERDICT: FAIL (blocking findings: 11)
920:### Per-finding resolution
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
941:### New findings
956:VERDICT: FAIL (blocking findings: 11)

exec
/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '875,960p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   875	Completed the document comparison, independent parallel checks, and reconciliation under the explicit design-stage deferral allowance.
   876	  ✓ Read all required M0 v2, run-1, and archived v1 documents
   877	  ✓ Reassess F1–F16 for substantive resolution
   878	  ✓ Audit new v2 content and exit-criteria testability
   879	  ✓ Reconcile evidence and issue final verdict
   880	codex
   881	### Per-finding resolution
   882	
   883	| Finding | Status | Why |
   884	|---|---|---|
   885	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
   886	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
   887	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
   888	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
   889	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
   890	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
   891	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
   892	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
   893	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
   894	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
   895	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
   896	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
   897	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
   898	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
   899	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
   900	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
   901	
   902	### New findings
   903	
   904	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
   905	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
   906	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
   907	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
   908	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
   909	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
   910	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
   911	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
   912	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
   913	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
   914	
   915	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
   916	
   917	VERDICT: FAIL (blocking findings: 11)
   918	tokens used
   919	179,890
   920	### Per-finding resolution
   921	
   922	| Finding | Status | Why |
   923	|---|---|---|
   924	| F1 | PARTIAL | Window completion, FT1 horizon, exposure checks, and states were added, but no FT2/spacecraft horizon must cover `W_end`; incomplete windows can still run. **Blocking.** |
   925	| F2 | RESOLVED | SN processing now uses revisable `T_exp`, segmented plus full-year windows, and refires after epoch revisions; estimator details are explicitly deferred. |
   926	| F3 | RESOLVED | Separate SN/GRB profiles, SN regression, competing-source fitting, and GRB-only `lat_sigma_sys` are substantive changes; simplification is tracked for M1b. |
   927	| F4 | RESOLVED | The TS≥25 stability gate is separated from the post-trials, fit-quality, association, and human-review communication gate; trials formalization is assigned to M2a. |
   928	| F5 | RESOLVED | M2a now pre-registers the statistic, trials/FAR target, matched resampling, confidence bounds, controls, injections, and event-class evaluation. |
   929	| F6 | RESOLVED | The Xing quadruplet is diagnostic only; pinned LAT GRBs, injections, and held-out nulls supply independent validation. |
   930	| F7 | RESOLVED | Histories and cutouts are nullable, with enrichment and persistent object state; the new blanket-optionality defect is reported as N4. |
   931	| F8 | RESOLVED | ORPHAN semantics, configuration discovery, live canaries, local event/offset persistence, and gap monitoring are now required; live details are tracked for M4. |
   932	| F9 | PARTIAL | Time scales, episode identity, schemas, retry/dead-letter behavior, and job keys were added, but receipt time, source-message identity, filter-policy provenance, and deterministic episode rules remain absent. **Blocking.** |
   933	| F10 | RESOLVED | Versioned manifests and fail-closed analysis behavior are required, with exact profile values appropriately staged in M1a; the new boundary-rule contradiction is N3. |
   934	| F11 | RESOLVED | Immutable hashed snapshots, data horizons, manifests, and versioned reports prevent silent mutation; the newly introduced revision-key defect is N2. |
   935	| F12 | RESOLVED | M1b/M3 now specify pinned inputs, numerical tolerances, convergence/injection checks, schemas, golden renders, and deterministic regeneration. |
   936	| F13 | RESOLVED | Bounded soaks, latency SLOs, restart/backlog drills, monitoring, policies, operator exercise, and sign-off replace the former open-ended criteria; defects in those new tests are N1/N5. |
   937	| F14 | PARTIAL | M1a moves schemas, manifests, environment, mirror, and fixtures earlier, but fixture round-trip is not an end-to-end vertical slice; durable queue behavior, capacity/backpressure, and observability remain late or absent. **Blocking.** |
   938	| F15 | PARTIAL | Protocol v2 requires limits, manifests, hashes, environment, commands, and raw evidence, but the current M0 bundle has no `MANIFEST.md`, and its `SPEC.md` is not the required §9 copy. **Blocking.** |
   939	| F16 | RESOLVED | M1a explicitly delivers a lockfile, container recipe, pinned dependencies/models, and fixed-content vendoring. |
   940	
   941	### New findings
   942	
   943	1. **N1 — critical:** `FINAL` requires horizon ≥`W_end+7d`, while M5 requires `FINAL` within 24 hours of first covering `W_end`; define one finality watermark and anchor the SLO to it.
   944	2. **N2 — major:** Job identity uses data horizon rather than snapshot hash, so same-horizon corrections collide and horizon advancement creates a new job instead of a `PROVISIONAL→FINAL` transition; introduce stable logical job IDs plus hash-keyed run revisions and supersession. Same-horizon spacecraft-data corrections are operationally real, as shown by the [2026 FSSC quality-flag correction](https://fermi.gsfc.nasa.gov/ssc/news/2026/).
   945	3. **N3 — major:** “Any parameter at bound ⇒ FAILED” conflicts with valid empty-field ULs, where target normalization commonly reaches its nonnegative lower boundary; distinguish expected null boundaries from fatal nuisance/model bounds.
   946	4. **N4 — major:** Every used alert field may be absent, yet identity, scheduling, and searching require an identifier, coordinates, and time; define minimum eligibility fields plus `INCOMPLETE`/quarantine/enrichment-timeout behavior.
   947	5. **N5 — major:** Live acceptance is not validly sampled: SLOs are tuned on their acceptance soak, no minimum event/job counts exist, M4 depends on a chance real re-brightening, and 14 days cannot exercise 30–365-day SN scheduling; freeze thresholds before a held-out minimum-N soak and add deterministic replay/fake-clock tests.
   948	6. **N6 — major:** M2b can pass with a zero-efficiency table, unspecified GRB positives, and undefined held-out-null criteria; require M2a to freeze benchmark sets, minimum efficiency with CIs, null exposure/upper-bound rules, and diagnostic tolerances.
   949	7. **N7 — major:** The audit bundle is declared immutable once audited, but the same directory must then receive fixes and later findings; create immutable per-run snapshots/manifests and bind each findings file to its manifest hash.
   950	8. **N8 — minor:** The architecture enumerates six job states, reports name three, and M3 requires “all four”; define one enum separating transient and reportable states.
   951	9. **N9 — minor:** The protocol shows a foreground audit command while mandating background execution; provide the actual background command with PID/output capture.
   952	10. **N10 — minor:** PROFILE_SN says PSF partitioning is “deferred to v2” inside the v2 brief, while KNOWN_LIMITS calls the simplified profile “v1”; use explicit profile-release identifiers.
   953	
   954	The milestone exits are therefore more measurable but not yet consistently testable, especially M2b, M4, and M5.
   955	
   956	VERDICT: FAIL (blocking findings: 11)

exec
/bin/zsh -lc "rg -n '"'^([0-9]+'"\\.)? ?\\*\\*F(1|9|14|15)|F14|F15|capacity|backpressure|vertical slice|durable queue|observability' audits/M0_design/run1/codex_findings.md | tail -n 120" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
1005:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
1056:    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.

exec
/bin/zsh -lc "nl -ba audits/M0_design/run3/audit_prompt.txt && shasum -a 256 audits/M0_design/run3/MANIFEST.md audits/M0_design/run3/audit_prompt.txt && stat -f '%N %z bytes %Sm' audits/M0_design/run3/*" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	You are the independent milestone auditor for the RubinLAT project, auditing milestone M0, run 3. Bundle: audits/M0_design/run3/ (SPEC.md, KNOWN_LIMITS.md, MANIFEST.md — the manifest pins SHA256 of every audited file). Read PROJECT_BRIEF.md (v3), AUDIT_PROTOCOL.md (v3), and your run-1 and run-2 findings (audits/M0_design/run1/codex_findings.md, audits/M0_design/run2/codex_findings.md). v1 archived at notes/archive/PROJECT_BRIEF_v1.md.
     2	TASK: (1) for each run-2 blocking item (partials F1, F9, F14, F15 and new findings N1-N10), judge RESOLVED / PARTIAL / UNRESOLVED in substance; (2) audit v3's new content for fresh defects; (3) apply the design-stage PASS standard stated in SPEC.md: deferred implementation details are acceptable when explicitly tracked in KNOWN_LIMITS or milestone exit criteria — reserve FAIL for defects that would corrupt M1a/M1b if implementation started now.
     3	OUTPUT: resolution table for the run-2 items; any NEW findings (numbered, severity, one-line action); final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
4ba4e393576e4f1470e49da1337343bc7c3f47b4fb6644111c14488af94c11e1  audits/M0_design/run3/MANIFEST.md
51758cab739591b9d7e1e742c9f0446e38c9b897ec00918663e0d9f657810722  audits/M0_design/run3/audit_prompt.txt
audits/M0_design/run3/KNOWN_LIMITS.md 1002 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/MANIFEST.md 938 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/SPEC.md 653 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/audit_prompt.txt 1064 bytes Jul 17 11:42:42 2026
audits/M0_design/run3/codex_findings.md 50856 bytes Jul 17 11:43:50 2026

exec
/bin/zsh -lc "nl -ba audits/M0_design/run1/codex_findings.md | sed -n '990,1016p'; nl -ba audits/M0_design/run1/codex_findings.md | sed -n '1040,1064p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   990	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
   991	
   992	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
   993	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
   994	
   995	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
   996	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
   997	
   998	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
   999	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
  1000	
  1001	13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
  1002	    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.
  1003	
  1004	14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
  1005	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
  1006	
  1007	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
  1008	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
  1009	
  1010	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
  1011	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
  1012	
  1013	VERDICT: FAIL (blocking findings: 15)
  1014	tokens used
  1015	197,310
  1016	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
  1040	9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
  1041	   **Recommended action:** Freeze versioned event/result schemas with time scale, observation/receipt epochs, provenance, policy version, episode identity, idempotent stage keys, retry limits, and dead-letter semantics.
  1042	
  1043	10. **major — The likelihood and upper-limit hypotheses are under-specified.** Energy range, ROI, event types, IRFs, zenith/quality cuts, spectral parameters, nuisance-source freedom, diffuse treatment, optimizer diagnostics, UL construction, and Sun/Moon handling are absent, allowing fit failure or contamination to appear as a null result. [LAT temporal caveats](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_caveats_temporal.html)  
  1044	    **Recommended action:** Require a versioned analysis manifest and fail closed unless convergence, parameter bounds, model residuals, exposure, and temporal-caveat checks pass.
  1045	
  1046	11. **major — Mutable LAT inputs can silently change published results.** Current weekly files are regenerated after deliveries and spacecraft quality flags can be revised later, but jobs and reports carry no input checksums, delivery horizon, or immutable snapshot identity. [Weekly-file behavior](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html), [bad-time revisions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_BTI/)  
  1047	    **Recommended action:** Sync atomically, checksum every input/configuration, record the data horizon and software/catalog versions, and visibly distinguish stale, provisional, final, no-exposure, and failed analyses.
  1048	
  1049	12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
  1050	    **Recommended action:** Pin data and configuration manifests and assert numerical ranges, map peaks, UL behavior, failure paths, machine-readable report schema, and HTML/PDF golden outputs.
  1051	
  1052	13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
  1053	    **Recommended action:** Define bounded live samples, SLOs, outage/restart/backlog fault tests, deployment and recovery drills, monitoring, security/retention policy, runbooks, ownership, and operator sign-off.
  1054	
  1055	14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
  1056	    **Recommended action:** Add pre-M1 contracts and data-cache integrity, then require an early recorded-alert vertical slice and a minimal durable production substrate before M3/M5.
  1057	
  1058	15. **major — The audit gate is presently nonconformant and insufficiently reproducible.** M0 lacks the required `KNOWN_LIMITS.md`, and the protocol does not require exact rerun commands, immutable data/environment manifests, hashes, or raw evidence. [AUDIT_PROTOCOL.md](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:7)  
  1059	    **Recommended action:** Complete the M0 bundle and require rerunnable commands, manifests, hashes, and raw outputs in every future audit bundle.
  1060	
  1061	16. **minor — The hard-coded personal conda path is not a portable runtime contract.** It prevents clean CI, deployment, and handoff validation.  
  1062	    **Recommended action:** Pin Fermitools, Python dependencies, IRFs, diffuse models, catalogs, and reused-project commits in a reproducible portable environment.
  1063	
  1064	VERDICT: FAIL (blocking findings: 15)

codex
The manifest hashes match the current audited files. One provenance detail is already under scrutiny: protocol v3 requires the invocation prompt to quote the manifest’s own SHA256, but the stored run-3 prompt does not; I’m separating that audit-mechanics issue from defects that could actually misdirect M1a/M1b.
exec
/bin/zsh -lc "nl -ba notes/sn2017egm_regression_target.md 2>/dev/null || true; rg -n 'T_settle|72 h|episodeId|input snapshot|run revision|INCOMPLETE|dead-letter|backpressure|capacity|reportable|PROVISIONAL|FINAL|window' PROJECT_BRIEF.md audits/M0_design/run3/KNOWN_LIMITS.md AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
PROJECT_BRIEF.md:27:  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
PROJECT_BRIEF.md:59:| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
PROJECT_BRIEF.md:60:| Multiplet search | optional, long windows | core deliverable, short windows |
PROJECT_BRIEF.md:67:scheduler/  AlertEvent → per-window LATJobs.
PROJECT_BRIEF.md:68:            RUN CONDITIONS for window W [F1]: (a) BOTH local FT1 and FT2/spacecraft
PROJECT_BRIEF.md:70:              W > 0 (else reportable state NO_EXPOSURE).
PROJECT_BRIEF.md:71:            FINALITY WATERMARK [N1] — single definition used everywhere incl. the
PROJECT_BRIEF.md:72:              M5 SLO: a window becomes FINALIZABLE when both horizons ≥
PROJECT_BRIEF.md:73:              W_end + T_settle, with T_settle = 72 h (the FSSC maximum-latency
PROJECT_BRIEF.md:74:              spec). Runs before that are PROVISIONAL.
PROJECT_BRIEF.md:76:              window) — stable. Each execution is a RUN REVISION keyed by the input
PROJECT_BRIEF.md:81:              reportable {PROVISIONAL, FINAL, NO_EXPOSURE, INCOMPLETE, FAILED}.
PROJECT_BRIEF.md:82:              FAILED = dead-letter after retry≤N.
PROJECT_BRIEF.md:83:            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
PROJECT_BRIEF.md:88:              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
PROJECT_BRIEF.md:90:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
PROJECT_BRIEF.md:103:            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
PROJECT_BRIEF.md:115:- **Identity:** event = (`diaObjectId`, `episodeId`).  Deterministic episode rule
PROJECT_BRIEF.md:116:  [F9]: `episodeId` increments when (a) the object re-brightens after > G days below
PROJECT_BRIEF.md:119:  job ID and run revisions per §4 [N2].
PROJECT_BRIEF.md:121:  ra/dec, and an observation epoch.  Missing any → reportable state INCOMPLETE:
PROJECT_BRIEF.md:123:  dead-lettered — never silently dropped, never scheduled.
PROJECT_BRIEF.md:133:  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
PROJECT_BRIEF.md:140:the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
PROJECT_BRIEF.md:173:  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
PROJECT_BRIEF.md:187:  five reportable states** (PROVISIONAL/FINAL/NO_EXPOSURE/INCOMPLETE/FAILED)
PROJECT_BRIEF.md:198:  after its run conditions become true; FINAL report ≤ 24 h after the finality
PROJECT_BRIEF.md:201:  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; monitoring
PROJECT_BRIEF.md:216:Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
PROJECT_BRIEF.md:217:§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
PROJECT_BRIEF.md:220:INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
PROJECT_BRIEF.md:223:bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·

web search: 
web search: site:fermi.gsfc.nasa.gov/ssc 72 hours LAT data latency maximum ...
exec
/bin/zsh -lc "nl -ba audits/M0_design/run2/codex_findings.md | sed -n '275,355p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   275	   148	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   276	   149	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   277	   150	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on the design.
   278	   151	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   279	   152	  resamples; injection-recovery efficiency table; pinned-GRB positives detected;
   280	   153	  held-out nulls below FAR target; Xing quadruplet reproduced *as diagnostic*.
   281	   154	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; all four
   282	   155	  job states rendered; trials ledger shown; one command regenerates any report
   283	   156	  byte-identically from its manifest+hashes.
   284	   157	- **M4 — live ingest (shadow)** [F13]: Exit: ≥7-day soak; zero event loss vs broker
   285	   158	  replay cross-check; consumer restart mid-stream loses nothing (offset test);
   286	   159	  duplicate-event rate < 1%; all events persisted locally with episode logic exercised
   287	   160	  on ≥1 real re-brightening.
   288	   161	- **M5 — end-to-end shadow** [F13]: Exit: SLOs met over a 14-day soak — job fires
   289	   162	  ≤ 30 min after data-readiness conditions are true; FINAL report ≤ 24 h after horizon
   290	   163	  covers the window; kill/restart and 24-h-backlog drills pass; monitoring dashboards
   291	   164	  + alerting live.
   292	   165	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   293	   166	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   294	   167	  sign-off recorded.
   295	   168	
   296	   169	## 10. Audit-response map (run 1 → v2)
   297	   170	
   298	   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
   299	   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
   300	   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
   301	   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
   302	   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
   303	   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
   304	   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
   305	   178	
   306	   179	## 11. Risks (unchanged from v1 where still true)
   307	   180	
   308	   181	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   309	   182	early in LSST ops; latency expectation management (report states its data horizon);
   310	   183	SOURCE-vs-Extended class choice justified by injections in M2b.
   311	     1	# Audit protocol — Codex gate on every milestone (v2)
   312	     2	
   313	     3	v2 — 2026-07-17, revised per M0 audit finding 15 (reproducibility of the gate itself).
   314	     4	
   315	     5	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
   316	     6	
   317	     7	## Bundle (assembled in `audits/M<N>_<slug>/`, immutable once audited)
   318	     8	
   319	     9	1. `SPEC.md` — what the milestone was to deliver (copied from PROJECT_BRIEF §9).
   320	    10	2. `KNOWN_LIMITS.md` — **mandatory, every milestone** — what we already know is
   321	    11	   imperfect or deferred, so the auditor digs deeper, not shallower.
   322	    12	3. The artifacts: design doc, or code + test outputs + regression results.
   323	    13	4. `MANIFEST.md` — exact rerun commands for every claimed result; SHA256 of every
   324	    14	   input data file and config; environment identification (conda-lock hash /
   325	    15	   container tag; fermitools + key package versions); raw outputs (or paths to them)
   326	    16	   for every number quoted in the artifacts.
   327	    17	
   328	    18	## Running the audit
   329	    19	
   330	    20	```bash
   331	    21	cd ~/Desktop/Projects/RubinLAT
   332	    22	codex exec --skip-git-repo-check --sandbox read-only "<audit prompt naming the bundle>" \
   333	    23	  < /dev/null > audits/M<N>_<slug>/codex_findings_run<K>.md 2>&1
   334	    24	```
   335	    25	- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
   336	    26	  (verified from run headers — this is the tier Vikas specified).
   337	    27	- Runs can exceed 10 min: **always run in background**, never with a foreground timeout.
   338	    28	- Other codex jobs from other projects may be running on this machine — never kill
   339	    29	  codex processes broadly; address only our own run's PID/output file.
   340	    30	
   341	    31	## Loop
   342	    32	
   343	    33	Triage findings → fix critical/major, fix-or-document minor → re-run audit
   344	    34	(`_run2`, `_run3`, … — every findings file kept) → on PASS, mark the milestone ✅ in
   345	    35	PROJECT_BRIEF §9 with date + run count. Disagreements with findings are logged in the
   346	    36	bundle and arbitrated by Vikas.
   347	    37	
   348	    38	## Division of labor
   349	    39	
   350	    40	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
   351	    41	Vikas arbitrates.
   352	     1	M0 deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
   353	     2	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
   354	     3	Audit question: is the design sound, are the constraints correctly stated, what is
   355	     4	missing or wrong before implementation starts (M1)?

web search: 
web search: site:fermi.gsfc.nasa.gov/ssc "MET" "TT" time system Fermi ...
exec
/bin/zsh -lc "git status --short 2>/dev/null || true; diff -u audits/M0_design/run1/SPEC.md audits/M0_design/run3/SPEC.md || true; rg -n 'audits/M0_design/codex_findings_run2|AUDIT_PROTOCOL.md.*, v2|AUDIT_PROTOCOL v2' PROJECT_BRIEF.md audits/M0_design/run3/* AUDIT_PROTOCOL.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 1878ms:
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? notes/
--- audits/M0_design/run1/SPEC.md	2026-07-17 11:42:42
+++ audits/M0_design/run3/SPEC.md	2026-07-17 11:42:42
@@ -1,5 +1,11 @@
-M0 deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
-milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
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
