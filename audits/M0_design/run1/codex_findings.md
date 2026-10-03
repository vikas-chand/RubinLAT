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
session id: 019f70c6-c0f5-7c92-a029-c337621f4c8d
--------
user
You are the independent milestone auditor for the RubinLAT project (Rubin/LSST broker alerts -> automated Fermi-LAT seeded search -> report). Milestone M0 is the design brief. Read PROJECT_BRIEF.md, AUDIT_PROTOCOL.md, and audits/M0_design/SPEC.md in this directory. Adversarially audit the DESIGN: (1) technical correctness of the stated operational constraints (LAT data latency, broker capabilities, alert contents); (2) architectural soundness (module split, scheduler logic, the TS>=25 gate reuse, triplet-search plan with FAR calibration); (3) unstated assumptions and silent failure modes; (4) whether the milestone plan M1-M6 is ordered sensibly with testable exit criteria; (5) anything missing that will bite during implementation. Do NOT rewrite the documents. Output: a numbered findings list, each with severity (critical/major/minor) and a one-line recommended action, then a final verdict line 'VERDICT: PASS' or 'VERDICT: FAIL (blocking findings: N)'.
codex
I’ll audit the brief against the protocol and M0 spec, then independently check the implementation architecture, milestone ordering, and time-sensitive LAT/broker assumptions against primary sources. I’ll report only actionable findings and the required verdict.
exec
/bin/zsh -lc "wc -l PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M0_design/SPEC.md && sed -n '1,240p' PROJECT_BRIEF.md && sed -n '1,240p' AUDIT_PROTOCOL.md && sed -n '1,280p' audits/M0_design/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
      87 PROJECT_BRIEF.md
      31 AUDIT_PROTOCOL.md
       5 audits/M0_design/SPEC.md
     123 total
# RubinLAT — automated Rubin-broker → Fermi-LAT follow-up pipeline

**Started:** 2026-07-17, from a Slack thread (Vikas Chand ↔ Eric Burns).
**Goal:** any interesting Rubin/LSST alert (SN-like flagged by Ashley, or GRB-like/orphan-afterglow fast transient) automatically triggers a seeded Fermi-LAT search — (a) TS map + likelihood/upper limit at the alert position, (b) photon triplet/multiplet search for sub-threshold GRB-like signals — and produces a per-alert report.
**Science hooks:** the LAT detection of SLSN SN 2017egm (Fermi-LAT Collab., A&A 709, A229, 2026; arXiv:2605.29909 — TS=26–33 at 50–160 d post-explosion; earlier claim Li et al., arXiv:2407.05968); orphan-afterglow geometry (off-axis OA peaks near-simultaneous in optical and LAT above ν_m).
**People:** Vikas (LAT side), Eric Burns, Ashley (SN flagging).
**Audit protocol:** every milestone gated by a Codex CLI audit — see `AUDIT_PROTOCOL.md`. No milestone is "done" until its audit findings are resolved.

---

## 1. Verified operational constraints (sources in parentheses; researched 2026-07-17)

- **Rubin alert stream** live since 2026-02-24 (~800k alerts first night); the 10-yr LSST began 2026-06-30; up to ~7M alerts/night at full cadence, emitted ~60 s post-observation (rubinobservatory.org/news/first-alerts; dmtn-093.lsst.io). Alerts are fully public, no proprietary period.
- **Alert packet** carries: diaSource position (ra/dec + errors), band, midpointMjdTai, psfFlux, the **previous 12 months of diaSource+forced photometry** (lightcurve ships in-packet), and cutouts (dmtn-092.lsst.io).
- **Brokers** (7 full-stream). Most useful to us:
  - **Lasair** — server-side SQL filters; Sherlock context classes incl. **"Orphan"** (no catalogued host) → natural GRB-like/orphan-afterglow hook; **watchmaps** (MOC regions — could ingest LAT/GW regions); Kafka push of saved filters (`lasair-lsst-kafka_pub.lsst.ac.uk:9092`, topic `lasair_<user><filter>`); REST token = 100 calls/hr default (lasair-lsst.readthedocs.io).
  - **Fink** — LSST REST (`api.lsst.fink-portal.org`) + Kafka livestream with topic-per-filter (e.g. `fink_sn_near_galaxy_candidate_lsst`), `fink-client` python, 7-day replayable queue (doc.lsst.fink-broker.org).
  - **ALeRCE** — simplest REST + classifier probabilities (stamp: SN/AGN/VS/asteroid/bogus; lightcurve taxonomy), `pip install alerce` (alerce.readthedocs.io).
- **LAT data latency floor:** downlink 6–7×/day (~3 h on-board); **practice ~12 h** to FSSC (Cicerone/Operations); LTF runs at **~8 h** post-trigger (2FLGC, arXiv:1906.11403). ⇒ "immediate" = a job that fires **T_alert + ~12 h**, with a data-coverage check (FT2) and retry.
- **Data access:** LATDataQuery CGI / astroquery.fermi (poll ≈1 min); **weekly FT1/FT2 files regenerated after every delivery — FSSC recommends these for repeated queries** (fermi.gsfc.nasa.gov/ssc/data/access/). No documented rate limit, but be polite: weekly-file mirror for the scheduler, CGI for one-offs.

## 2. Prior art we adapt (not reinvent)

- **Seeded fixed-position TS + UL:** LAT GW-counterpart pipeline (per-pixel likelihood in the 90% region, adaptive time windows; arXiv:1606.04901) and the IceCube realtime follow-up (arXiv:2401.06666). Ours is simpler: point-source seed at an arcsecond-accurate optical position.
- **Excess monitoring:** FAVA (photometric, weekly, 2 bands; fermi.gsfc.nasa.gov/ssc/data/access/lat/FAVA/About.html).
- **Triplet/multiplet searches (exist!):** `gamma_transients` (Galaxies 11, 88, 2023; GitHub annanayjaitly/gamma_transients, `--multi_N 3`); Xing et al. FRB 20240114A seeded quadruplet, Li–Ma 6.1σ (arXiv:2411.06996); Akerlof matched-filter few-photon searches (arXiv:1010.1436/1010.1588; 11–19% of GRBs give multiple >100 MeV LAT photons); DBSCAN photon clustering (Tramacere & Vecchio, A&A 549, A138).
- **No published automated optical-survey→LAT seeded pipeline found** — the niche appears open (absence-of-evidence caveat noted).

## 3. What we reuse from LAT_Localization_Systematics

| Asset | Role here |
|---|---|
| `code/localize_validated.py` (hybrid localizer: 4FGL-DR4 + N(1.0,0.15) Galactic prior → gttsmap finding map → gtfindsrc, **TS≥25 gate, runaway guard, flags**) | The likelihood/TS-map engine, re-seeded at Rubin positions |
| `lat_sigma_sys` package (validated posterior) | σ_sys-corrected region consistency when the LAT excess is localized |
| Stage-2 data machinery (gtselect→gtexpmap chain, SSC query wrappers) | Data prep |
| Validated-paper lessons: SOURCE-class caveat, sub-threshold instability | Triplet-module design constraints (no unconstrained gtfindsrc below TS 25 — report cluster properties + FAR instead of a refined position) |
| threeML conda env (`/Users/salim/anaconda3/envs/threeML/`) | Runtime |

## 4. Architecture (five modules)

```
ingest/     broker listeners → normalized AlertEvent
            ch.A "SNe": Ashley/human list + Fink SN topics + ALeRCE P(SN)
            ch.B "GRB-like": Lasair SQL (Sherlock=Orphan, fast risers) + Fink fast-transient tags
scheduler/  AlertEvent → LATJob queue; fire at T_alert+12h (configurable);
            FT2 coverage check (was position in FoV in window?); retry/catch-up; dedup per diaObject
latsearch/  (a) seeded unbinned likelihood: TS, flux or 95% UL, windows
                [T0−1d,T0], [T0,T0+1d], [T0,T0+7d], + adaptive-exposure window (GW-pipeline style)
            (b) TS map around seed (finding-map machinery from localize_validated.py)
            (c) triplet/multiplet: PSF-aware clustering (K≥3) in [T0−1d, T0+3d],
                FAR calibrated on background fields (Akerlof-style), Li–Ma reported
            (d) if TS≥25: localize with the full hybrid + σ_sys check of seed-in-region
report/     per-alert HTML+PDF: lightcurve (from packet), TS map, photon table w/ probs,
            UL-vs-window, multiplet candidates + FAR, verdict block; GCN-draft snippet if TS≥25
audit/      codex gate: bundle → codex exec → findings → fix loop (AUDIT_PROTOCOL.md)
```

## 5. Milestones (each ends with a Codex audit gate)

- **M0 — this design brief.** Audit: is the design sound/complete; are the constraints right?
- **M1 — archival engine core.** Seeded likelihood + TS map as a clean CLI (`rubinlat-search RA DEC T0 [--windows ...]`). **Regression targets:** SN 2017egm must return TS≈26–33 in the 50–160 d window (A&A 2026); GRB 090902B must return TS≫1000. Unit: UL path on an empty field.
- **M2 — triplet module (archival).** Reproduce a published seeded multiplet as cross-check (Xing+24 FRB quadruplet); FAR calibration on ≥100 blank fields; trials accounting written down.
- **M3 — report generator.** One command → full report from M1+M2 outputs on the archival targets.
- **M4 — broker ingest (live).** Lasair filter + Kafka consumer, Fink topic consumer, ALeRCE enrichment; needs user-registered credentials. Shadow mode: log AlertEvents, no LAT jobs.
- **M5 — scheduler + end-to-end shadow run.** Live alerts → queued jobs → reports on a low-rate filter; measure latencies.
- **M6 — ops hardening + docs + handoff** (Eric/Ashley onboarding, deployment choice).

## 6. Risks / open questions

1. **Alert-rate control:** at 10^6–10^7 alerts/night, the LAT job budget is set entirely by filter tightness. Start with O(1–10) alerts/night filters (Ashley's SN list; Lasair Orphan+fast-riser with strict cuts).
2. **Trials factor** for triplets across many seeds/windows — must be designed in from M2, not patched later.
3. **SOURCE-class only** via SSC LATDataQuery (validated-paper lesson) — sub-threshold SNe might benefit from TRANSIENT-class; defer to v2.
4. **"Immediate" expectation management:** hard floor ~8–12 h from LAT data latency; the report should state the data horizon it used.
5. Sherlock/ALeRCE classifier reliability early in LSST operations (classifiers still being recalibrated for Rubin data).

## 7. Layout

```
RubinLAT/
  PROJECT_BRIEF.md      (this file)
  AUDIT_PROTOCOL.md     (codex gate mechanics)
  code/                 (modules per §4)
  data/                 (archival test data, FT1/FT2 caches)
  notes/                (design notes, long derivations)
  reports/              (generated per-alert reports)
  audits/               (codex audit bundles + findings, M0..M6)
```
# Audit protocol — Codex gate on every milestone

Per Vikas's requirement: **each completed step must be audited by Codex before it counts as done.**

## Mechanics

1. On milestone completion, assemble a bundle in `audits/M<N>_<slug>/`:
   - `SPEC.md` — what the milestone was supposed to deliver (copied from PROJECT_BRIEF §5)
   - the artifact(s): design doc, or code + test outputs + regression-target results
   - `KNOWN_LIMITS.md` — what we already know is imperfect (so the auditor digs deeper, not shallower)
2. Run the non-interactive audit from the project root (Codex CLI ≥0.144):
   ```bash
   codex exec "You are auditing milestone M<N> of the RubinLAT pipeline.
   Read audits/M<N>_<slug>/ and the referenced artifacts.
   Adversarially verify: correctness, unstated assumptions, silent failure modes,
   and whether the regression targets actually pass. Output a numbered findings
   list with severity (critical/major/minor) and a final verdict PASS/FAIL." \
     > audits/M<N>_<slug>/codex_findings.md
   ```
   Model: whatever the local Codex config pins (check with `codex exec` header output);
   Vikas asked for the strongest available tier — verify the configured model and
   adjust with `-m <model>` if needed.
3. Triage findings: fix critical/major, document-or-fix minor. Re-run the audit after fixes
   until verdict is PASS. Keep every findings file (append `_run2`, `_run3`).
4. Only then mark the milestone done in PROJECT_BRIEF §5 (add ✅ + date + audit run count).

## Division of labor

- Claude (this assistant) builds the milestone, assembles the bundle, invokes codex, applies fixes.
- Codex is the independent adversarial auditor (different model family = genuinely independent).
- Vikas arbitrates any finding Claude believes is a false positive (disagreements logged in the bundle).
M0 deliverable: PROJECT_BRIEF.md — architecture + verified operational constraints +
milestone plan for the Rubin-broker -> Fermi-LAT follow-up pipeline.
Audit question: is the design sound, are the constraints correctly stated, what is
missing or wrong before implementation starts (M1)?
Facts in the brief were researched 2026-07-17 with sources cited inline.

codex
The documents make several “verified” claims that are actually design-critical, especially the 12-hour trigger rule and what historical photometry arrives in every alert. I’m separating those from softer science assumptions so the final blocker count reflects implementation risk, not stylistic incompleteness.
web search: 
web search: site:fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone LAT data latency public data hours downlink weekly files delivery ...
web search: 
web search: DMTN-092 LSST alert packet contents 12 months forced photometry ...
web search: 
web search: site:rubinobservatory.org June 30 2026 LSST began 10 year survey ...
web search: 
web search: site:lasair-lsst.readthedocs.io lsst kafka saved filters topic server SQL Sherlock Orphan watchmaps ...
web search: 
web search: site:lasair-lsst.readthedocs.io "Orphan" Sherlock ...
exec
/bin/zsh -lc "rg --files -g '"'!data/**'"' -g '"'!reports/**'"' | sort && find .. -maxdepth 2 -type d -name 'LAT_Localization_Systematics' -print" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
AUDIT_PROTOCOL.md
PROJECT_BRIEF.md
audits/M0_design/SPEC.md
audits/M0_design/codex_findings.md
../LAT_Localization_Systematics

exec
/bin/zsh -lc "rg --files ../LAT_Localization_Systematics | sed -n '1,160p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
../LAT_Localization_Systematics/DRAFT_SLACK_REPLY.md
../LAT_Localization_Systematics/Assessment_ChatGPT_PublishabilityProblem_2026-05-24.pdf
../LAT_Localization_Systematics/VERIFIED_REFERENCES.md
../LAT_Localization_Systematics/DRAFT_AUDIT_2026-06-03.md
../LAT_Localization_Systematics/data/stage3_summary.json
../LAT_Localization_Systematics/data/stage3_posterior_reproc.npz
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100728A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB200524A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB131231A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160816A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB180210A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/summary_hybrid.csv
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160521B/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB170510A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150627A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210822A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB080916C/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB160325A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB100414A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/summary_full.csv
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB150403A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190531B/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB210410A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190511A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171124A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB120729A/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/findsrc.txt
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/result_ourmethod.json
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model_nogrb.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model_base.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/model_fitted.xml
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/tsmap.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB190114C/events.fits
../LAT_Localization_Systematics/data/validate_ourmethod/GRB171120A/findsrc.txt

exec
/bin/zsh -lc 'rg --files ../LAT_Localization_Systematics/code ../LAT_Localization_Systematics/lat_sigma_sys 2>/dev/null | sort' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
../LAT_Localization_Systematics/code/__pycache__/add_4fgl.cpython-39.pyc
../LAT_Localization_Systematics/code/__pycache__/localize_validated.cpython-312.pyc
../LAT_Localization_Systematics/code/__pycache__/localize_validated.cpython-39.pyc
../LAT_Localization_Systematics/code/__pycache__/stage2_localize.cpython-39.pyc
../LAT_Localization_Systematics/code/add_4fgl.py
../LAT_Localization_Systematics/code/error_ellipse.py
../LAT_Localization_Systematics/code/localize_validated.py
../LAT_Localization_Systematics/code/run_one_burst.py
../LAT_Localization_Systematics/code/run_validate.py
../LAT_Localization_Systematics/code/stage1_crossmatch.py
../LAT_Localization_Systematics/code/stage2_aggregate.py
../LAT_Localization_Systematics/code/stage2_bulk_download.py
../LAT_Localization_Systematics/code/stage2_chunk_runner.py
../LAT_Localization_Systematics/code/stage2_finalize.sh
../LAT_Localization_Systematics/code/stage2_localize.py
../LAT_Localization_Systematics/code/stage2_reprocess.py
../LAT_Localization_Systematics/code/stage2_runner.py
../LAT_Localization_Systematics/code/stage2_submit_all.py
../LAT_Localization_Systematics/code/stage3_core_tail.py
../LAT_Localization_Systematics/code/stage3_enhanced_only.py
../LAT_Localization_Systematics/code/stage3_hierarchical.py
../LAT_Localization_Systematics/code/stage3_reproc.py
../LAT_Localization_Systematics/code/stage3_validated.py
../LAT_Localization_Systematics/code/stage3_with_zenith.py
../LAT_Localization_Systematics/lat_sigma_sys/README.md
../LAT_Localization_Systematics/lat_sigma_sys/__init__.py
../LAT_Localization_Systematics/lat_sigma_sys/__pycache__/__init__.cpython-312.pyc
../LAT_Localization_Systematics/lat_sigma_sys/__pycache__/core.cpython-312.pyc
../LAT_Localization_Systematics/lat_sigma_sys/cli.py
../LAT_Localization_Systematics/lat_sigma_sys/core.py
../LAT_Localization_Systematics/lat_sigma_sys/data/__init__.py
../LAT_Localization_Systematics/lat_sigma_sys/data/__pycache__/__init__.cpython-312.pyc
../LAT_Localization_Systematics/lat_sigma_sys/data/posterior.npz
../LAT_Localization_Systematics/lat_sigma_sys/data/posterior_enhanced_v0.1.npz

exec
/bin/zsh -lc "sed -n '1,280p' ../LAT_Localization_Systematics/code/localize_validated.py && sed -n '1,240p' ../LAT_Localization_Systematics/lat_sigma_sys/README.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
"""Validated LTF-faithful localizer (our method) for the sigma_sys validation batch.

Replicates Ajello+2019 (2FLGC) sec 3.2 step 1-3 and our GCN-validated GRB260226A
notebook: build model {GRB + 4FGL-DR4 (frozen) + Galactic + isotropic diffuse with a
gtburst Gaussian prior N(1.0,0.15) on the Galactic norm} -> UnbinnedAnalysis fit ->
gttsmap finding map -> gtfindsrc (Minuit, ftol=1e-10, reopt). This is the gtfindsrc
refinement the production stage2_localize.py (TS-argmax only) skips.

Controlled comparison: reuses the production's SAME SOURCE-class data + window
(gtmktime/ltcube/expmap from data/stage2_results/<burst>/), so the ONLY change vs the
production reproc is the localization METHOD. IRF = P8R3_SOURCE_V3 (matches the reused
SOURCE-class events). Each burst writes to its own dir.
"""
from __future__ import annotations
import json, os, re, shutil, contextlib
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
import xml.etree.ElementTree as ET
import gt_apps

FERMI = Path(os.environ.get("FERMI_DIR") or
             (Path(os.environ.get("CONDA_PREFIX", "/opt/anaconda/envs/fermi")) / "share/fermitools"))
GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
ISO_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
IRF = "P8R3_SOURCE_V3"
# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
CATALOG_FITS = os.environ.get("FGL_CATALOG",
                              str(Path(__file__).resolve().parent.parent / "data" / "gll_psc_v35.fit"))


@contextlib.contextmanager
def _quiet():
    dn = os.open(os.devnull, os.O_WRONLY); o, e = os.dup(1), os.dup(2)
    try:
        os.dup2(dn, 1); os.dup2(dn, 2); yield
    finally:
        os.dup2(o, 1); os.dup2(e, 2); os.close(dn); os.close(o); os.close(e)


def write_base_model(path, grb, ra, dec, include_grb=True):
    """GRB (PowerLaw) + Galactic + isotropic diffuse, gtburst-faithful diffuse bounds."""
    grb_block = "" if not include_grb else f"""
  <source name="{grb}" type="PointSource">
    <spectrum type="PowerLaw">
      <parameter free="1" max="1e4" min="1e-6" name="Prefactor" scale="1e-9" value="1.0"/>
      <parameter free="1" max="-1.0" min="-5.0" name="Index" scale="1.0" value="-2.0"/>
      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    </spectrum>
    <spatialModel type="SkyDirFunction">
      <parameter free="0" max="360" min="-360" name="RA" scale="1.0" value="{ra}"/>
      <parameter free="0" max="90" min="-90" name="DEC" scale="1.0" value="{dec}"/>
    </spatialModel>
  </source>"""
    Path(path).write_text(f"""<?xml version="1.0" ?>
<source_library title="{grb} model">{grb_block}
  <source name="GalDiffuse" type="DiffuseSource">
    <spectrum type="PowerLaw">
      <parameter free="1" max="1.3" min="0.7" name="Prefactor" scale="1.0" value="1.0"/>
      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    </spectrum>
    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    </spatialModel>
  </source>
  <source name="IsoDiffuse" type="DiffuseSource">
    <spectrum file="{ISO_TEMPLATE}" type="FileFunction">
      <parameter free="1" max="10" min="0.1" name="Normalization" scale="1.0" value="1.0"/>
    </spectrum>
    <spatialModel type="ConstantValue">
      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    </spatialModel>
  </source>
</source_library>
""")


def add_4fgl(model_path, ra, dec, out_path, src_radius_deg=18.0):
    """Append frozen 4FGL-DR4 point sources within src_radius_deg (gtburst roi+8=18),
    read directly from the catalog FITS (no fermipy) via the project's add_4fgl module."""
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    from add_4fgl import build_4fgl_blocks
    blocks, n = build_4fgl_blocks(CATALOG_FITS, ra, dec, src_radius_deg, exclude_radius=0.1)
    tree = ET.parse(model_path); root = tree.getroot()
    for blk in blocks:
        root.append(ET.fromstring(blk))
    tree.write(out_path)
    return n


def strip_grb(xml_in, out_path, name):
    tree = ET.parse(xml_in); root = tree.getroot()
    n = 0
    for s in list(root.findall("source")):
        if s.get("name") == name:
            root.remove(s); n += 1
    if n == 0:
        raise RuntimeError(f"strip_grb: {name} not found in {xml_in}")
    tree.write(out_path); return out_path


def run_gtdiffrsp(evfile, scfile, srcmdl):
    a = gt_apps.GtApp("gtdiffrsp")
    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF; a["evtype"] = 3; a["clobber"] = "yes"
    with _quiet():
        a.run()


def fit_unbinned(evfile, scfile, ltcube, expmap, srcmdl, out_fitted, grb):
    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
    obs = UnbinnedObs(str(evfile), str(scfile), expMap=str(expmap), expCube=str(ltcube), irfs=IRF)
    like = UnbinnedAnalysis(obs, srcModel=str(srcmdl), optimizer="NewMinuit")
    # gtburst Gaussian prior on the Galactic normalization (free-only guard)
    gi = like.par_index("GalDiffuse", "Prefactor")
    if like[gi].isFree():
        like[gi].addGaussianPrior(1.0, 0.15)
    with _quiet():
        like.fit(covar=True, verbosity=0)
    try:
        retcode = int(like.optObject.getRetCode())
    except Exception:
        retcode = None
    like.writeXml(str(out_fitted))
    gp = like.model["GalDiffuse"].funcs["Spectrum"].getParam("Prefactor")
    gv, (gmin, gmax) = float(gp.value()), gp.getBounds()
    out = dict(ts=float(like.Ts(grb)), fitted_xml=str(out_fitted), retcode=retcode,
               gal_norm=gv, gal_pegged=bool(abs(gv - gmin) < 1e-3 or abs(gv - gmax) < 1e-3))
    try:
        out["grb_index"] = abs(float(like.model[grb].funcs["Spectrum"].getParam("Index").value()))
    except Exception:
        out["grb_index"] = None
    return out


def run_gttsmap(evfile, scfile, ltcube, expmap, srcmdl, out, ra, dec, side=2.0, binsz=0.1):
    n = int(np.ceil(side / binsz))
    a = gt_apps.GtApp("gttsmap")
    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
    a["expmap"] = str(expmap); a["expcube"] = str(ltcube)
    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF
    a["statistic"] = "UNBINNED"; a["optimizer"] = "NEWMINUIT"; a["ftol"] = 1e-3
    a["outfile"] = str(out); a["nxpix"] = n; a["nypix"] = n; a["binsz"] = binsz
    a["coordsys"] = "CEL"; a["xref"] = ra; a["yref"] = dec; a["proj"] = "AIT"
    a["cmap"] = str(expmap); a["bexpmap"] = str(expmap); a["chatter"] = 0; a["clobber"] = "yes"
    with _quiet():
        a.run()
    with fits.open(out) as h:
        ts = np.array(h[0].data, float); wcs = WCS(h[0].header)
    j, i = np.unravel_index(np.nanargmax(ts), ts.shape)
    rp, dp = [float(x) for x in wcs.all_pix2world(i, j, 0)]
    return rp, dp, float(np.nanmax(ts))


def run_gtfindsrc(evfile, scfile, ltcube, expmap, srcmdl, out_txt, ra, dec, grb):
    a = gt_apps.GtApp("gtfindsrc")
    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
    a["expmap"] = str(expmap); a["expcube"] = str(ltcube)
    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF; a["target"] = grb
    a["ra"] = ra; a["dec"] = dec; a["coordsys"] = "CEL"
    a["optimizer"] = "Minuit"; a["ftol"] = 1e-10; a["reopt"] = "yes"
    a["atol"] = 1e-3; a["toltype"] = "ABS"; a["posacc"] = 1e-2
    a["outfile"] = str(out_txt); a["chatter"] = 0; a["clobber"] = "yes"
    with _quiet():
        a.run()
    txt = Path(out_txt).read_text()
    m = re.search(r"final values:\s*([\d.eE+\-]+)\s+([\d.eE+\-]+)", txt)
    rows = re.findall(r"^\s*[\d.eE+\-]+\s+[\d.eE+\-]+\s+[\d.eE+\-]+\s+([\d.eE+\-]+)\s*$", txt, re.M)
    if m is None or not rows:
        raise RuntimeError(f"gtfindsrc: no source found in {out_txt}")
    return float(m.group(1)), float(m.group(2)), float(rows[-1])


def findmap_r90(tsmap_path):
    """Bounded finding-map estimate: argmax position + R_90 from the TS_max-4.61 contour."""
    with fits.open(tsmap_path) as h:
        ts = np.array(h[0].data, float); wcs = WCS(h[0].header)
    j, i = np.unravel_index(np.nanargmax(ts), ts.shape)
    bra, bdec = [float(x) for x in wcs.all_pix2world(i, j, 0)]
    yy, xx = np.indices(ts.shape)
    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
    sep = SkyCoord(bra*u.deg, bdec*u.deg).separation(SkyCoord(ra_g*u.deg, dec_g*u.deg)).degree
    tsmax = float(np.nanmax(ts))
    mask = ts >= tsmax - 4.61
    return bra, bdec, (float(np.nanmax(sep[mask])) if mask.any() else float("nan"))


def localize(burst, seed_ra, seed_dec, xrt_ra, xrt_dec, ltf_r90, reuse_dir, work_dir,
             tsmap_side=1.0, ts_threshold=25.0, runaway_deg=2.0, max_err90_deg=1.0):
    """Hybrid LTF localizer on the reused SOURCE-class data.

    gtfindsrc (precise) only when the source is detected (finding-map TS >= ts_threshold,
    LTF's 5sigma); otherwise fall back to the bounded finding-map argmax + R_90 and FLAG.
    Safety net: reject a gtfindsrc result that runs away (err90 > max_err90_deg or position
    > runaway_deg from the LTF seed) -> fall back to bounded argmax. Returns a comparison dict.
    """
    reuse_dir, work_dir = Path(reuse_dir), Path(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    scfile = reuse_dir / "ft2.fits"; ltcube = reuse_dir / "ltcube.fits"; expmap = reuse_dir / "expmap.fits"
    ev = work_dir / "events.fits"
    shutil.copy(reuse_dir / "gtmktime.fits", ev)
    seed = SkyCoord(seed_ra*u.deg, seed_dec*u.deg)

    write_base_model(work_dir / "model_base.xml", burst, seed_ra, seed_dec, include_grb=True)
    n4 = add_4fgl(work_dir / "model_base.xml", seed_ra, seed_dec, work_dir / "model.xml")
    run_gtdiffrsp(ev, scfile, work_dir / "model.xml")
    fit = fit_unbinned(ev, scfile, ltcube, expmap, work_dir / "model.xml",
                       work_dir / "model_fitted.xml", burst)
    strip_grb(fit["fitted_xml"], work_dir / "model_nogrb.xml", burst)
    rp, dp, tsmax = run_gttsmap(ev, scfile, ltcube, expmap, work_dir / "model_nogrb.xml",
                                work_dir / "tsmap.fits", seed_ra, seed_dec, side=tsmap_side)
    bra, bdec, fm_r90 = findmap_r90(work_dir / "tsmap.fits")   # bounded fallback

    flags = []
    gf = None
    if tsmax < ts_threshold:
        ra, dec, err90, method = bra, bdec, fm_r90, "findmap_argmax"
        flags.append(f"below_TS{int(ts_threshold)}")
        if fit["ts"] < 4:
            flags.append("undetected")
    else:
        gra, gdec, gerr68 = run_gtfindsrc(ev, scfile, ltcube, expmap, fit["fitted_xml"],
                                          work_dir / "findsrc.txt", bra, bdec, burst)
        gerr90 = gerr68 * 1.422
        gmove = float(SkyCoord(gra*u.deg, gdec*u.deg).separation(seed).deg)
        gf = dict(ra=gra, dec=gdec, err90=gerr90, move_from_seed_deg=gmove)
        if gerr90 > max_err90_deg or gmove > runaway_deg:
            ra, dec, err90, method = bra, bdec, fm_r90, "findmap_argmax"
            flags.append("gtfindsrc_runaway_rejected")
        else:
            ra, dec, err90, method = gra, gdec, gerr90, "gtfindsrc"

    ours = SkyCoord(ra*u.deg, dec*u.deg)
    res = dict(
        burst=burst, method=method, flags=flags, n_4fgl=n4,
        n_events=int(fits.getval(str(ev), "NAXIS2", "EVENTS")),
        our_ra=ra, our_dec=dec, our_err90_deg=err90,
        TS_findmap=tsmax, ts_like=fit["ts"], grb_index=fit["grb_index"],
        gal_norm=fit["gal_norm"], gal_pegged=fit["gal_pegged"], fit_retcode=fit["retcode"],
        findmap_argmax=dict(ra=bra, dec=bdec, r90_deg=fm_r90), gtfindsrc=gf,
        seed_ra=seed_ra, seed_dec=seed_dec, ltf_r90_deg=ltf_r90, xrt_ra=xrt_ra, xrt_dec=xrt_dec,
        d_our_xrt_arcmin=float(ours.separation(SkyCoord(xrt_ra*u.deg, xrt_dec*u.deg)).arcmin),
        d_our_ltf_arcmin=float(ours.separation(seed).arcmin),
        d_ltf_xrt_arcmin=float(seed.separation(SkyCoord(xrt_ra*u.deg, xrt_dec*u.deg)).arcmin),
    )
    (work_dir / "result_ourmethod.json").write_text(json.dumps(res, indent=2))
    return res
# lat_sigma_sys

Calibrated Fermi-LAT GRB localization-systematic-floor evaluator.

Usage:

```python
from lat_sigma_sys import sigma_sys, r90_corrected

# σ_sys for a sparse soft-corner burst
s50, s16, s84 = sigma_sys(theta_off=65, N_phot=10, Emax_GeV=0.5, gamma=-2.5)
# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]

# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
R50, R16, R84 = r90_corrected(0.5, theta_off=65, N_phot=10,
                                Emax_GeV=0.5, gamma=-2.5)
# → (0.530, 0.524, 0.539)  deg
```

CLI:

```
lat-sigma-sys --theta 65 --N 10 --Emax 0.5 --gamma -2.5 --R90 0.5
```

Reference: Chand et al. (2026), "An Empirical Calibration of Fermi-LAT GRB
Localization Systematics", in preparation.

web search: 
web search: site:fermi.gsfc.nasa.gov "latency should be ~12 hours" LAT ...
web search: 
web search: site:arxiv.org/abs/1906.11403 Fermi LAT 2FLGC localization TS 25 8 hours ...
web search: 
web search: https://arxiv.org/abs/1906.11403
web search: 
web search: 'quadruplet'
web search: 
web search: 
web search: 
web search: 
web search: 
web search: 
web search: 
web search: https://arxiv.org/html/2605.29909v1
web search: 
web search: 'P8R3_SOURCE'
web search: 
web search: site:doc.lsst.fink-broker.org "fink_sn_near_galaxy_candidate_lsst" ...
web search: 
web search: site:alerce.readthedocs.io/en/latest LSST stamp classifier classes SN AGN VS asteroid bogus ...
codex
Two design-level contradictions are now clear: the “single job at +12 h” cannot produce the +1 d/+7 d outputs, and the live SN path ends at +7 d even though its motivating signal appears at 50–160 d. I’m checking whether the reused LAT method can actually reproduce the stated SN regression before fixing the severity count.
2026-07-17T16:13:15.108343Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
collab: Wait
collab: Wait
web search: 
web search: site:astroquery.readthedocs.io fermi LATDataQuery astroquery.fermi 2026 ...
exec
/bin/zsh -lc "nl -ba ../LAT_Localization_Systematics/code/localize_validated.py | sed -n '35,95p;185,275p' && nl -ba ../LAT_Localization_Systematics/lat_sigma_sys/README.md | sed -n '1,80p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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
     1	# lat_sigma_sys
     2	
     3	Calibrated Fermi-LAT GRB localization-systematic-floor evaluator.
     4	
     5	Usage:
     6	
     7	```python
     8	from lat_sigma_sys import sigma_sys, r90_corrected
     9	
    10	# σ_sys for a sparse soft-corner burst
    11	s50, s16, s84 = sigma_sys(theta_off=65, N_phot=10, Emax_GeV=0.5, gamma=-2.5)
    12	# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]
    13	
    14	# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
    15	R50, R16, R84 = r90_corrected(0.5, theta_off=65, N_phot=10,
    16	                                Emax_GeV=0.5, gamma=-2.5)
    17	# → (0.530, 0.524, 0.539)  deg
    18	```
    19	
    20	CLI:
    21	
    22	```
    23	lat-sigma-sys --theta 65 --N 10 --Emax 0.5 --gamma -2.5 --R90 0.5
    24	```
    25	
    26	Reference: Chand et al. (2026), "An Empirical Calibration of Fermi-LAT GRB
    27	Localization Systematics", in preparation.

collab: Wait
exec
/bin/zsh -lc "nl -ba PROJECT_BRIEF.md | sed -n '8,87p' && nl -ba AUDIT_PROTOCOL.md | sed -n '1,35p' && nl -ba audits/M0_design/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     8	
     9	---
    10	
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
