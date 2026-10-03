# [ARCHIVED v1 — superseded by PROJECT_BRIEF.md v2 after M0 codex audit run 1 (FAIL, 15 blocking findings). Kept verbatim for the audit trail.]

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
