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
session id: 019f70e2-676c-7f41-bc0f-36677842fe43
--------
user
You are the independent milestone auditor for the RubinLAT project, RE-AUDITING milestone M0 after revision (this is run 2; your run-1 findings returned VERDICT: FAIL with 15 blocking findings). Read, in this directory: PROJECT_BRIEF.md (v2), AUDIT_PROTOCOL.md (v2), audits/M0_design/SPEC.md, audits/M0_design/KNOWN_LIMITS.md, and your own run-1 findings in audits/M0_design/codex_findings.md. The v1 brief is archived at notes/archive/PROJECT_BRIEF_v1.md for comparison. TASK: (1) for EACH of your 16 run-1 findings, judge whether v2 resolves it IN SUBSTANCE (not just in words — KNOWN_LIMITS.md item 6 explicitly asks you to check for cosmetic compliance); (2) audit the NEW v2 content for fresh problems it may have introduced (over-engineering that will stall M1, internal contradictions, new unstated assumptions); (3) confirm the milestone plan's exit criteria are now testable. Output: a per-finding resolution table (F1..F16: RESOLVED / PARTIAL / UNRESOLVED with one line why), then any NEW findings (numbered N1.., severity + one-line action), then the final line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'. A design-stage document may PASS with deferred implementation details if they are explicitly tracked in KNOWN_LIMITS or milestone exit criteria.
codex
I’ll re-audit the required documents against the original 16 findings, while separately stress-testing new v2 content and exit-criteria testability. I’ll treat wording-only fixes as unresolved unless the plan, interfaces, or acceptance checks actually changed.
  → Read all required M0 v2, run-1, and archived v1 documents
  • Reassess F1–F16 for substantive resolution
  • Audit new v2 content and exit-criteria testability
  • Reconcile evidence and issue final verdict
exec
/bin/zsh -lc "wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/SPEC.md audits/M0_design/KNOWN_LIMITS.md audits/M0_design/codex_findings.md notes/archive/PROJECT_BRIEF_v1.md && rg -n '"'^#{1,6} |''^F[0-9]+|''^N[0-9]+|VERDICT|exit|Exit|accept|Acceptance|milestone|Milestone'"' PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/SPEC.md audits/M0_design/KNOWN_LIMITS.md audits/M0_design/codex_findings.md notes/archive/PROJECT_BRIEF_v1.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     183 PROJECT_BRIEF.md
      41 AUDIT_PROTOCOL.md
       5 audits/M0_design/SPEC.md
      18 audits/M0_design/KNOWN_LIMITS.md
    1064 audits/M0_design/codex_findings.md
      89 notes/archive/PROJECT_BRIEF_v1.md
    1400 total
notes/archive/PROJECT_BRIEF_v1.md:1:# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]
notes/archive/PROJECT_BRIEF_v1.md:3:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
notes/archive/PROJECT_BRIEF_v1.md:9:**Audit protocol:** every milestone gated by a Codex CLI audit — see `AUDIT_PROTOCOL.md`. No milestone is "done" until its audit findings are resolved.
notes/archive/PROJECT_BRIEF_v1.md:13:## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
notes/archive/PROJECT_BRIEF_v1.md:24:## 2. Prior art we adapt (not reinvent)
notes/archive/PROJECT_BRIEF_v1.md:31:## 3. What we reuse from LAT_Localization_Systematics
notes/archive/PROJECT_BRIEF_v1.md:41:## 4. Architecture (five modules)
notes/archive/PROJECT_BRIEF_v1.md:60:## 5. Milestones (each ends with a Codex audit gate)
notes/archive/PROJECT_BRIEF_v1.md:70:## 6. Risks / open questions
notes/archive/PROJECT_BRIEF_v1.md:78:## 7. Layout
AUDIT_PROTOCOL.md:1:# Audit protocol — Codex gate on every milestone (v2)
AUDIT_PROTOCOL.md:5:**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
AUDIT_PROTOCOL.md:7:## Bundle (assembled in `audits/M<N>_<slug>/`, immutable once audited)
AUDIT_PROTOCOL.md:9:1. `SPEC.md` — what the milestone was to deliver (copied from PROJECT_BRIEF §9).
AUDIT_PROTOCOL.md:10:2. `KNOWN_LIMITS.md` — **mandatory, every milestone** — what we already know is
AUDIT_PROTOCOL.md:18:## Running the audit
AUDIT_PROTOCOL.md:31:## Loop
AUDIT_PROTOCOL.md:34:(`_run2`, `_run3`, … — every findings file kept) → on PASS, mark the milestone ✅ in
AUDIT_PROTOCOL.md:38:## Division of labor
audits/M0_design/KNOWN_LIMITS.md:1:# M0 known limits (v2 brief) — for the auditor
audits/M0_design/SPEC.md:2:milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
PROJECT_BRIEF.md:1:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
PROJECT_BRIEF.md:4:(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
PROJECT_BRIEF.md:12:**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
PROJECT_BRIEF.md:16:## 1. Verified operational constraints (researched 2026-07-17; sources inline)
PROJECT_BRIEF.md:41:## 2. Prior art (adapt, don't invent)
PROJECT_BRIEF.md:47:unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
PROJECT_BRIEF.md:52:## 3. Science channels — reference epochs differ [F2]
PROJECT_BRIEF.md:62:## 4. Architecture
PROJECT_BRIEF.md:94:## 5. Identity, time, and schemas [F9]
PROJECT_BRIEF.md:105:## 6. Detection gates — two, not one [F4]
PROJECT_BRIEF.md:114:## 7. Multiplet ("triplet") search — statistical requirements [F5]
PROJECT_BRIEF.md:127:## 8. Reproducibility & environment [F11,F16]
PROJECT_BRIEF.md:137:## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
PROJECT_BRIEF.md:139:- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
PROJECT_BRIEF.md:142:  set (real Rubin packets incl. null-field ones). Exit: schema validation suite green;
PROJECT_BRIEF.md:145:  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
PROJECT_BRIEF.md:150:- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on the design.
PROJECT_BRIEF.md:151:- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
PROJECT_BRIEF.md:154:- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; all four
PROJECT_BRIEF.md:157:- **M4 — live ingest (shadow)** [F13]: Exit: ≥7-day soak; zero event loss vs broker
PROJECT_BRIEF.md:161:- **M5 — end-to-end shadow** [F13]: Exit: SLOs met over a 14-day soak — job fires
PROJECT_BRIEF.md:165:- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
PROJECT_BRIEF.md:169:## 10. Audit-response map (run 1 → v2)
PROJECT_BRIEF.md:171:F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
PROJECT_BRIEF.md:173:F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
PROJECT_BRIEF.md:175:F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
PROJECT_BRIEF.md:176:F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
PROJECT_BRIEF.md:179:## 11. Risks (unchanged from v1 where still true)
audits/M0_design/codex_findings.md:14:You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
audits/M0_design/codex_findings.md:16:I’ll audit the brief against the protocol and M0 spec, then independently check the implementation architecture, milestone ordering, and time-sensitive LAT/broker assumptions against primary sources. I’ll report only actionable findings and the required verdict.
audits/M0_design/codex_findings.md:24:# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
audits/M0_design/codex_findings.md:30:**Audit protocol:** every milestone gated by a Codex CLI audit — see `AUDIT_PROTOCOL.md`. No milestone is "done" until its audit findings are resolved.
audits/M0_design/codex_findings.md:34:## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)
audits/M0_design/codex_findings.md:45:## 2. Prior art we adapt (not reinvent)
audits/M0_design/codex_findings.md:52:## 3. What we reuse from LAT_Localization_Systematics
audits/M0_design/codex_findings.md:62:## 4. Architecture (five modules)
audits/M0_design/codex_findings.md:81:## 5. Milestones (each ends with a Codex audit gate)
audits/M0_design/codex_findings.md:91:## 6. Risks / open questions
audits/M0_design/codex_findings.md:99:## 7. Layout
audits/M0_design/codex_findings.md:111:# Audit protocol — Codex gate on every milestone
audits/M0_design/codex_findings.md:115:## Mechanics
audits/M0_design/codex_findings.md:117:1. On milestone completion, assemble a bundle in `audits/M<N>_<slug>/`:
audits/M0_design/codex_findings.md:118:   - `SPEC.md` — what the milestone was supposed to deliver (copied from PROJECT_BRIEF §5)
audits/M0_design/codex_findings.md:123:   codex exec "You are auditing milestone M<N> of the RubinLAT pipeline.
audits/M0_design/codex_findings.md:135:4. Only then mark the milestone done in PROJECT_BRIEF §5 (add ✅ + date + audit run count).
audits/M0_design/codex_findings.md:137:## Division of labor
audits/M0_design/codex_findings.md:139:- Claude (this assistant) builds the milestone, assembles the bundle, invokes codex, applies fixes.
audits/M0_design/codex_findings.md:143:milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
audits/M0_design/codex_findings.md:403:# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
audits/M0_design/codex_findings.md:626:# lat_sigma_sys
audits/M0_design/codex_findings.md:635:# σ_sys for a sparse soft-corner burst
audits/M0_design/codex_findings.md:637:# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]
audits/M0_design/codex_findings.md:639:# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
audits/M0_design/codex_findings.md:642:# → (0.530, 0.524, 0.539)  deg
audits/M0_design/codex_findings.md:897:    58	## 5. Milestones (each ends with a Codex audit gate)
audits/M0_design/codex_findings.md:927:     1	# Audit protocol — Codex gate on every milestone
audits/M0_design/codex_findings.md:933:     7	1. On milestone completion, assemble a bundle in `audits/M<N>_<slug>/`:
audits/M0_design/codex_findings.md:934:     8	   - `SPEC.md` — what the milestone was supposed to deliver (copied from PROJECT_BRIEF §5)
audits/M0_design/codex_findings.md:939:    13	   codex exec "You are auditing milestone M<N> of the RubinLAT pipeline.
audits/M0_design/codex_findings.md:951:    25	4. Only then mark the milestone done in PROJECT_BRIEF §5 (add ✅ + date + audit run count).
audits/M0_design/codex_findings.md:955:    29	- Claude (this assistant) builds the milestone, assembles the bundle, invokes codex, applies fixes.
audits/M0_design/codex_findings.md:959:     2	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
audits/M0_design/codex_findings.md:981:   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
audits/M0_design/codex_findings.md:998:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
audits/M0_design/codex_findings.md:1001:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/codex_findings.md:1004:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/codex_findings.md:1013:VERDICT: FAIL (blocking findings: 15)
audits/M0_design/codex_findings.md:1032:   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
audits/M0_design/codex_findings.md:1049:12. **major — M1 and M3 do not have reproducible exit criteria.** `TS≈26–33`, `TS≫1000`, one empty-field UL, and “full report” omit exact fixtures, configurations, tolerances, convergence expectations, schema assertions, and golden rendering tests.  
audits/M0_design/codex_findings.md:1052:13. **major — M4–M6 have no quantitative acceptance thresholds.** “Log AlertEvents,” “low-rate,” “measure latencies,” and “hardening + handoff” can pass without proving completeness, restart safety, offset recovery, latency, duplicate rate, soak duration, or operator readiness.  
audits/M0_design/codex_findings.md:1055:14. **major — Milestone ordering defers foundational integration risks too late.** Report generation precedes the live schema contract, cache/readiness logic waits until M5, and deployment, durable state, capacity limits, backpressure, and observability wait until or beyond the shadow run.  
audits/M0_design/codex_findings.md:1064:VERDICT: FAIL (blocking findings: 15)

exec
/bin/zsh -lc 'nl -ba PROJECT_BRIEF.md; nl -ba AUDIT_PROTOCOL.md; nl -ba audits/M0_design/SPEC.md; nl -ba audits/M0_design/KNOWN_LIMITS.md; nl -ba notes/archive/PROJECT_BRIEF_v1.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline
     2	
     3	**v2 — 2026-07-17.** Revised in response to the M0 codex audit run 1
     4	(`audits/M0_design/codex_findings.md`, VERDICT: FAIL, 15 blocking findings).
     5	Finding→section map at the end (§10). v1 archived at `notes/archive/PROJECT_BRIEF_v1.md`.
     6	
     7	**Goal:** interesting Rubin/LSST alerts (SN-like flagged by Ashley; GRB-like/orphan
     8	fast transients) automatically trigger seeded Fermi-LAT searches — likelihood TS /
     9	upper limit + TS map, and a pre-registered photon-multiplet ("triplet") search — and
    10	produce versioned, reproducible per-alert reports.
    11	**People:** Vikas Chand (LAT), Eric Burns, Ashley (SN flagging).
    12	**Audit gate:** every milestone audited by Codex (`AUDIT_PROTOCOL.md`, v2) before it counts.
    13	
    14	---
    15	
    16	## 1. Verified operational constraints (researched 2026-07-17; sources inline)
    17	
    18	- Rubin alert stream live 2026-02-24; LSST began 2026-06-30; up to ~7M alerts/night,
    19	  emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io).
    20	- **Alert packets are treated as PARTIALLY POPULATED by design** [F7]: previous-year
    21	  diaSource/forced-photometry history and cutouts are *nullable and schema-evolving*
    22	  (prompt-products.lsst.io; lsst/alert_packet schema v11.x). Every packet field we use
    23	  is optional in our schema, with broker-REST enrichment as fallback and a persistent
    24	  local object state as the source of truth.
    25	- **LAT data latency:** in practice ~8–12 h (Cicerone/Operations; 2FLGC arXiv:1906.11403)
    26	  but **not guaranteed** [F1] — spec permits up to 72 h. The scheduler therefore gates on
    27	  *measured data horizons*, never on wall-clock alone (§4 scheduler).
    28	- Data access: LATDataQuery CGI / weekly FT1+FT2 files (regenerated after each delivery —
    29	  i.e. **mutable** [F11]; fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
    30	  We maintain a local, atomically-synced, checksummed mirror; every analysis records the
    31	  data-horizon timestamp + input SHA256s it used.
    32	- Brokers: Lasair (SQL filters, Sherlock context incl. `ORPHAN` = *no catalog match only*
    33	  [F8] — necessary, not sufficient; must be combined with rise-rate/real-bogus/|b| cuts),
    34	  Fink (topic-per-filter Kafka; **fast-transient topic availability to be confirmed at
    35	  registration** [F8]), ALeRCE (REST classifier probabilities). **All endpoints, hostnames,
    36	  and topic formulas are configuration discovered at authenticated registration time and
    37	  validated with live canaries — never hard-coded from docs** [F8]. Broker replay queues
    38	  (~7 d) are a convenience, **not** our recovery store: all received events and Kafka
    39	  offsets are persisted locally with gap monitoring [F8].
    40	
    41	## 2. Prior art (adapt, don't invent)
    42	
    43	Seeded fixed-position TS/UL: LAT GW pipeline (arXiv:1606.04901), IceCube realtime
    44	follow-up (arXiv:2401.06666). Excess monitoring: FAVA. Multiplets: gamma_transients
    45	(Galaxies 11, 88), Akerlof matched filters (arXiv:1010.1436/1010.1588), DBSCAN
    46	(A&A 549, A138); Xing et al. FRB 20240114A quadruplet (arXiv:2411.06996 — **arXiv v1,
    47	unrefereed, a-posteriori selection: diagnostic only, never an acceptance test** [F6]).
    48	SLSN target: SN 2017egm (Fermi-LAT Collab. A&A 709, A229, 2026, arXiv:2605.29909);
    49	regression spec in `notes/sn2017egm_regression_target.md`.
    50	No published automated optical-survey→LAT seeded pipeline found (niche open).
    51	
    52	## 3. Science channels — reference epochs differ [F2]
    53	
    54	| | Channel A: SN-like | Channel B: GRB-like / orphan |
    55	|---|---|---|
    56	| Trigger | Ashley's flag; Fink SN topics; ALeRCE P(SN) | Lasair SQL (ORPHAN + fast-rise + real-bogus + \|b\| cut); Fink fast-transient tags if available |
    57	| Reference epoch | **Explosion-time estimate** T_exp (from rising lightcurve fit when history exists; else first-detection − band-typical rise; revised as photometry accrues) | Alert epoch T_alert (≈ onset for afterglow-like) |
    58	| LAT windows | [T_exp, +30 d], [+30, +90 d], [+90, +180 d], [+180, +365 d] + a full [T_exp, +365 d] integration — **the SN 2017egm signal lived at +50–160 d; monitoring runs ≥1 yr** [F2] | [T_alert−1 d, T_alert], [T_alert, +1 d], [T_alert, +3 d], [T_alert, +7 d] |
    59	| Multiplet search | optional, long windows | core deliverable, short windows |
    60	| σ_sys handling | **lat_sigma_sys NOT applied** (GRB-calibrated only [F3]) | lat_sigma_sys applies if localized |
    61	
    62	## 4. Architecture
    63	
    64	```
    65	ingest/     broker consumers → AlertEvent (versioned schema, §5) → local store (SQLite)
    66	scheduler/  AlertEvent → per-window LATJobs. A job for window W fires only when:
    67	              (a) wall-clock > W_end + latency_margin, AND
    68	              (b) local FT1 horizon (last event MET in mirror) ≥ W_end, AND
    69	              (c) quality-filtered GTI/exposure at seed position in W > 0
    70	                  (else state=NO_EXPOSURE, reported as such)  [F1]
    71	            Job states: WAITING_DATA → RUNNING → {PROVISIONAL (horizon < W_end+7d)
    72	              → FINAL} | NO_EXPOSURE | FAILED(dead-letter, retry≤N)  [F1,F9,F11]
    73	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
    74	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
    75	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
    76	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
    77	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
    78	              PROFILE_GRB: unbinned, short windows; hybrid localizer
    79	                (finding map → gtfindsrc behind the stability gate)
    80	              PROFILE_SN:  binned, long windows, fermipy-style (SN 2017egm-paper-like;
    81	                PSF partitioning deferred to v2 — hence the widened TS gate)
    82	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
    83	            "detection" must beat the known-source hypothesis  [F3]
    84	            FAIL CLOSED: non-convergence / bad residuals / parameter-at-bound →
    85	            state=FAILED, never a silent UL  [F10]
    86	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
    87	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
    88	            carries: data horizon, input checksums, manifest version, job state
    89	            (PROVISIONAL/FINAL/NO_EXPOSURE), trials context  [F11,F12]
    90	audit/      codex gate per AUDIT_PROTOCOL v2 (bundle w/ KNOWN_LIMITS, rerun cmds,
    91	            manifests+hashes, raw outputs)  [F15]
    92	```
    93	
    94	## 5. Identity, time, and schemas [F9]
    95	
    96	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
    97	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
    98	  every derived time names its scale.
    99	- **Identity:** event = (`diaObjectId`, `episodeId`) — episode increments on
   100	  re-brightening or classification revision, so dedup never suppresses new activity.
   101	  Job key = (event, channel, profile version, window, data horizon) → idempotent reruns.
   102	- Schemas (AlertEvent, LATJob, Result, Report) are versioned JSON-schema files in
   103	  `code/schemas/`, frozen per release; unknown/absent packet fields are legal [F7].
   104	
   105	## 6. Detection gates — two, not one [F4]
   106	
   107	- **Stability gate** (internal): finding-map TS ≥ 25 permits gtfindsrc refinement
   108	  (optimizer stability, from the validated GRB localizer; NOT a discovery claim).
   109	- **Science gate** (external): post-trials significance given the channel's search
   110	  budget (windows × seeds × profiles, tracked in a trials ledger), fit-quality checks,
   111	  competing-source test passed, seed-consistency (σ_sys-aware for GRB profile), and
   112	  **human review** — required before any GCN-style text is emitted.
   113	
   114	## 7. Multiplet ("triplet") search — statistical requirements [F5]
   115	
   116	M2a delivers a pre-registered design doc (audited before implementation) specifying:
   117	the complete statistic (PSF-aware clustering; energy/event-type weighting; window and
   118	radius scales; overlapping-cluster handling), the trials budget, and the false-alert
   119	rate target (FAR per channel per year). Calibration: ≥10⁴ matched pseudo-experiments
   120	via exposure/sky-matched background resampling (not 100 fields), with confidence bounds
   121	on the FAR curve, held-out control fields, and injection–recovery per event-class
   122	profile. Extended event class is in scope for evaluation (public; FSSC event-data
   123	guidance) — SOURCE-only is a v1 simplification to be justified by injection results,
   124	not assumed. Positive controls: pinned known LAT GRBs (from the 66-burst validated
   125	table, incl. flagged sub-threshold bursts); the FRB quadruplet is diagnostic only [F6].
   126	
   127	## 8. Reproducibility & environment [F11,F16]
   128	
   129	- Local LAT mirror: atomic sync, SHA256 manifest, data-horizon stamp; analyses read
   130	  only from immutable snapshots referenced by hash.
   131	- Environment: pinned via conda-lock export (fermitools/fermipy versions recorded);
   132	  the hard-coded threeML path is a bootstrap convenience only — M1a ships the lock
   133	  file and a container recipe. Reused code from LAT_Localization_Systematics is
   134	  **vendored into this repo at fixed content** (`code/vendor/`, SHA256 recorded) since
   135	  the source project is not a git repo.
   136	
   137	## 9. Milestones (each ends with a codex audit; quantitative exit criteria)
   138	
   139	- **M0 — design brief (this doc).** Exit: codex VERDICT PASS.
   140	- **M1a — contracts & substrate** [F14]: schemas (§5), analysis manifests (§4), env
   141	  lock + container recipe, LAT mirror with integrity checks, a recorded-alert fixture
   142	  set (real Rubin packets incl. null-field ones). Exit: schema validation suite green;
   143	  mirror sync idempotence test; fixture round-trip test.
   144	- **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
   145	  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
   146	  Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
   147	  `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
   148	  position within 0.1° of XRT; empty-field UL present with converged fit; injected
   149	  source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
   150	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on the design.
   151	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   152	  resamples; injection-recovery efficiency table; pinned-GRB positives detected;
   153	  held-out nulls below FAR target; Xing quadruplet reproduced *as diagnostic*.
   154	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; all four
   155	  job states rendered; trials ledger shown; one command regenerates any report
   156	  byte-identically from its manifest+hashes.
   157	- **M4 — live ingest (shadow)** [F13]: Exit: ≥7-day soak; zero event loss vs broker
   158	  replay cross-check; consumer restart mid-stream loses nothing (offset test);
   159	  duplicate-event rate < 1%; all events persisted locally with episode logic exercised
   160	  on ≥1 real re-brightening.
   161	- **M5 — end-to-end shadow** [F13]: Exit: SLOs met over a 14-day soak — job fires
   162	  ≤ 30 min after data-readiness conditions are true; FINAL report ≤ 24 h after horizon
   163	  covers the window; kill/restart and 24-h-backlog drills pass; monitoring dashboards
   164	  + alerting live.
   165	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   166	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   167	  sign-off recorded.
   168	
   169	## 10. Audit-response map (run 1 → v2)
   170	
   171	F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4 profiles +
   172	competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7 pre-registration ·
   173	F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields · F8→§1 (config-
   174	discovered endpoints, ORPHAN semantics, local persistence) · F9→§5 identity/time ·
   175	F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes · F12→§9-M1b ·
   176	F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→AUDIT_PROTOCOL v2 +
   177	M0 KNOWN_LIMITS.md · F16→§8 env pinning.
   178	
   179	## 11. Risks (unchanged from v1 where still true)
   180	
   181	Alert-rate control via filter tightness (start O(1–10)/night); classifier reliability
   182	early in LSST ops; latency expectation management (report states its data horizon);
   183	SOURCE-vs-Extended class choice justified by injections in M2b.
     1	# Audit protocol — Codex gate on every milestone (v2)
     2	
     3	v2 — 2026-07-17, revised per M0 audit finding 15 (reproducibility of the gate itself).
     4	
     5	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
     6	
     7	## Bundle (assembled in `audits/M<N>_<slug>/`, immutable once audited)
     8	
     9	1. `SPEC.md` — what the milestone was to deliver (copied from PROJECT_BRIEF §9).
    10	2. `KNOWN_LIMITS.md` — **mandatory, every milestone** — what we already know is
    11	   imperfect or deferred, so the auditor digs deeper, not shallower.
    12	3. The artifacts: design doc, or code + test outputs + regression results.
    13	4. `MANIFEST.md` — exact rerun commands for every claimed result; SHA256 of every
    14	   input data file and config; environment identification (conda-lock hash /
    15	   container tag; fermitools + key package versions); raw outputs (or paths to them)
    16	   for every number quoted in the artifacts.
    17	
    18	## Running the audit
    19	
    20	```bash
    21	cd ~/Desktop/Projects/RubinLAT
    22	codex exec --skip-git-repo-check --sandbox read-only "<audit prompt naming the bundle>" \
    23	  < /dev/null > audits/M<N>_<slug>/codex_findings_run<K>.md 2>&1
    24	```
    25	- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
    26	  (verified from run headers — this is the tier Vikas specified).
    27	- Runs can exceed 10 min: **always run in background**, never with a foreground timeout.
    28	- Other codex jobs from other projects may be running on this machine — never kill
    29	  codex processes broadly; address only our own run's PID/output file.
    30	
    31	## Loop
    32	
    33	Triage findings → fix critical/major, fix-or-document minor → re-run audit
    34	(`_run2`, `_run3`, … — every findings file kept) → on PASS, mark the milestone ✅ in
    35	PROJECT_BRIEF §9 with date + run count. Disagreements with findings are logged in the
    36	bundle and arbitrated by Vikas.
    37	
    38	## Division of labor
    39	
    40	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
    41	Vikas arbitrates.
     1	M0 deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
     2	milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
     3	Audit question: is the design sound, are the constraints correctly stated, what is
     4	missing or wrong before implementation starts (M1)?
     5	Facts in the brief were researched 2026-07-17 with sources cited inline.
     1	# M0 known limits (v2 brief) — for the auditor
     2	
     3	1. **Broker contract details remain doc-derived.** §1 now mandates config-discovery at
     4	   registration + canaries, but we have not yet registered with any broker; hostnames/
     5	   topics in our notes may be stale. Resolved for real in M4.
     6	2. **PROFILE_SN is deliberately simplified vs the SN 2017egm paper** (no PSF-type
     7	   partitioning in v1) — that is why the M1b TS gate is widened to [20,40] instead of
     8	   the paper's 26–33. Justification data will be in the M1b bundle.
     9	3. **Explosion-time estimator (Channel A reference epoch) is specified only as an
    10	   approach** (lightcurve rise fit / band-typical rise fallback), not an algorithm.
    11	   Detailed spec deferred to M1b design; its error propagates into window boundaries.
    12	4. **Trials ledger semantics** (§6 science gate) are named but not yet formalized —
    13	   the complete accounting arrives with the M2a pre-registration doc.
    14	5. **Latency margin and SLO numbers** (§4, §9-M5) are initial guesses to be tuned
    15	   against measured FSSC behavior during M5 soak.
    16	6. **The v1→v2 revision was written by the same assistant that wrote v1** — the audit
    17	   should specifically check whether any run-1 finding was addressed in words but not
    18	   in substance.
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

exec
/bin/zsh -lc "nl -ba audits/M0_design/codex_findings.md | sed -n '960,1064p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   960	     3	Audit question: is the design sound, are the constraints correctly stated, what is
   961	     4	missing or wrong before implementation starts (M1)?
   962	     5	Facts in the brief were researched 2026-07-17 with sources cited inline.
   963	
   964	codex
   965	1. **critical — The scheduler cannot produce the declared products.** At `T_alert+12 h`, the +1 d, +3 d, and +7 d windows are unfinished; ~12 h is typical LAT latency, not a guaranteed floor, and FT2 alone does not establish FT1 readiness, valid GTIs, or exposure. [FSSC Operations](https://fermi.gsfc.nasa.gov/ssc/observations/operations.html), [LAT Essentials](https://fermi.gsfc.nasa.gov/ssc/data/analysis/LAT_essentials.html)  
   966	   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.
   967	
   968	2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
   969	   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.
   970	
   971	3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
   972	   **Recommended action:** Create separately validated SN and GRB-like analysis profiles, add competing known-source hypotheses, and restrict systematic corrections to demonstrated calibration domains.
   973	
   974	4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
   975	   **Recommended action:** Keep a named internal localization-stability gate and define a separate post-trials science/communication gate with fit-quality, source-confusion, seed-consistency, and human-review requirements.
   976	
   977	5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
   978	   **Recommended action:** Pre-register the complete statistic and false-alert budget, then use matched large-scale resampling with confidence bounds, held-out controls, and injection-recovery tests for each event-class profile.
   979	
   980	6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
   981	   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
   982	
   983	7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
   984	   **Recommended action:** Make histories and cutouts optional and coverage-qualified, with persistent object state and broker/API enrichment fallbacks.
   985	
   986	8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
   987	   **Recommended action:** Discover endpoints/topics from authenticated configuration, validate filters with live canaries, and persist offsets/events locally with reconciliation and gap monitoring.
   988	
   989	9. **major — `AlertEvent` and job identity are not defined sufficiently.** Rubin supplies MJD(TAI), LAT interfaces use UTC/MET, and deduplication solely by `diaObject` can suppress rebrightenings, revised classifications, or distinct search epochs. [Rubin DiaSource schema](https://raw.githubusercontent.com/lsst/alert_packet/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.diaSource.avsc), [Fermi time systems](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Data/Time_in_ScienceTools.html)  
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
  1017	   **Recommended action:** Implement revisioned per-window jobs gated on wall-clock completion, FT1/FT2 data horizons, quality-filtered exposure, and explicit waiting/no-exposure/provisional/final states.
  1018	
  1019	2. **critical — The live SN branch misses its motivating science case.** Production windows stop at +7 d, while SN 2017egm appeared 50–160 d after explosion and the published analysis began with a one-year window; Rubin alert time is not necessarily explosion time. [SN 2017egm analysis](https://arxiv.org/html/2605.29909v1)  
  1020	   **Recommended action:** Define channel-specific reference epochs and schedule SN searches/rechecks through at least one year, including revised explosion-time estimates.
  1021	
  1022	3. **critical — The reused GRB localizer is outside its validated domain for the SN engine.** It uses unbinned SOURCE-class data, a free index, frozen 4FGL sources, and excludes catalog sources within 0.1°; the SN regression used summed binned PSF-type likelihood with different nuisance handling, while `lat_sigma_sys` is explicitly GRB-calibrated. [localize_validated.py](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/localize_validated.py:44), [lat_sigma_sys README](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/README.md:3)  
  1023	   **Recommended action:** Create separately validated SN and GRB-like analysis profiles, add competing known-source hypotheses, and restrict systematic corrections to demonstrated calibration domains.
  1024	
  1025	4. **major — `TS≥25` is assigned incompatible meanings.** In the reused code it gates `gtfindsrc` using the TS-map maximum for optimizer stability; it is not a calibrated seeded-association or post-trials discovery threshold, yet it also triggers the GCN-style output.  
  1026	   **Recommended action:** Keep a named internal localization-stability gate and define a separate post-trials science/communication gate with fit-quality, source-confusion, seed-consistency, and human-review requirements.
  1027	
  1028	5. **critical — The triplet/FAR test is not statistically defined or adequately calibratable as written.** Search scales, energy/event-type weighting, spatial freedom, overlapping clusters, and trials are unspecified; Li–Ma assumptions do not automatically hold, and 100 null fields resolve only percent-level tails and are unlikely to match sky, exposure, Sun/Moon, or catalog-source backgrounds. Public Extended files also make the SOURCE-only deferral unjustified. [FSSC event-data guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/extract_latdata.html)  
  1029	   **Recommended action:** Pre-register the complete statistic and false-alert budget, then use matched large-scale resampling with confidence bounds, held-out controls, and injection-recovery tests for each event-class profile.
  1030	
  1031	6. **major — The FRB quadruplet is unsuitable as M2’s sole positive validation.** It remains an arXiv v1 manuscript without a journal reference, and its candidate followed selection of active episodes, cluster multiplicities, and an equal-angular-distance position; reproducing it can reproduce the same selection bias. [Xing et al. manuscript and methods](https://ar5iv.org/html/2411.06996v1)  
  1032	   **Recommended action:** Treat it as a diagnostic only and add pinned known-GRB cases, blind injections, and held-out null data as acceptance tests.
  1033	
  1034	7. **major — Alert-packet completeness is overstated.** Current Rubin documentation marks fields as unpopulated/evolving, and prior detections, forced photometry, and cutouts are nullable; therefore “lightcurve ships in-packet” cannot be a report invariant. [Rubin alert packets](https://prompt-products.lsst.io/products/alerts/index.html), [current alert schema](https://github.com/lsst/alert_packet/blob/main/python/lsst/alert/packet/schema/11/1/lsst.v11_1.alert.avsc)  
  1035	   **Recommended action:** Make histories and cutouts optional and coverage-qualified, with persistent object state and broker/API enrichment fallbacks.
  1036	
  1037	8. **major — Several concrete broker contracts are wrong or assumed.** The Lasair hostname and topic formula differ from current documentation, `ORPHAN` means only “no catalog match,” Fink has no identified fast-transient topic in the brief, and broker replay must not be the recovery store. [Lasair streams](https://lasair-lsst.readthedocs.io/en/main/core_functions/alert-streams.html), [Sherlock](https://lasair-lsst.readthedocs.io/en/main/core_functions/sherlock.html), [Fink filters](https://doc.lsst.fink-broker.org/science/filters/)  
  1038	   **Recommended action:** Discover endpoints/topics from authenticated configuration, validate filters with live canaries, and persist offsets/events locally with reconciliation and gap monitoring.
  1039	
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

exec
/bin/zsh -lc "find audits/M0_design -maxdepth 1 -type f -print | sort; find code notes -maxdepth 3 -type f -print | sort | sed -n '1,240p'; git status --short --branch" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 2120ms:
2026-07-17 11:24:24.993 xcodebuild[25229:95919186]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 11:24:25.240 xcodebuild[25229:95919185] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-aCbjQhII' (errno=Operation not permitted)
2026-07-17 11:24:25.722 xcodebuild[25234:95919234]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-17 11:24:25.852 xcodebuild[25234:95919233] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
## No commits yet on main
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? notes/

codex
The first substantive issue is already clear: the revised protocol requires a per-bundle `MANIFEST.md` and a SPEC copied from §9, but the current M0 bundle has no manifest and its SPEC remains the older generic four-line description. I’m continuing the content audit before deciding how many blockers remain.
exec
/bin/zsh -lc 'nl -ba notes/sn2017egm_regression_target.md; rg -n "latency_margin|FINAL|PROVISIONAL|STALE|FT2|spacecraft|receipt|received|provenance|policy|episode|backpressure|capacity|restore|backup|RTO|RPO|vertical|canary|dead-letter|FAILED|NO_EXPOSURE|SLO|FAR target|science gate|GCN" PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/KNOWN_LIMITS.md audits/M0_design/SPEC.md' in /Users/salim/Desktop/Projects/RubinLAT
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
