"""Build RubinLAT_OrcusLAT_pipeline_status_report_r1_claims.json from the .tex claim tags.

Each claim-bearing line of the .tex ends with a comment "%claim:<id>[,<id>...]".
This script pairs every id with the value and source recorded below, takes the
sentence from the first tagged line (LaTeX stripped), records the section, and
fails if a tag has no source entry or a source entry has no tag.
"""
import json
import re
from pathlib import Path

REPORT = Path(__file__).resolve().parents[1]
TEX = REPORT / "RubinLAT_OrcusLAT_pipeline_status_report_r1.tex"
OUT = REPORT / "RubinLAT_OrcusLAT_pipeline_status_report_r1_claims.json"

RL = "/Users/salim/Desktop/Projects/RubinLAT"
SPEC = f"{RL}/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md"
PLAN = f"{RL}/notes/orcus_LAT_pipeline_plan_2026-10-23.md"
R3N = f"{RL}/notes/orcus_LAT_timescales_R3_2026-10-24.md"
SNT = f"{RL}/notes/sn2017egm_regression_target.md"
BRIEF = f"{RL}/PROJECT_BRIEF.md"
WT = f"{RL}/RubinLAT_data/worktrees/orcus-pipeline"
ENG = f"{WT}/engine"
WA = f"{WT}/audits/orcus_pipeline_2026-10-23"
R3R = f"{WA}/REPORT_phase3.md"
R1R = f"{WA}/REPORT_phase1.md"
R2R = f"{WA}/REPORT_phase2.md"
ASK = f"{WA}/ASK_PI_phase3.md"
PROD = f"{WT}/RubinLAT_data/products"
MA = f"{RL}/audits/orcus_pipeline_2026-10-23"
R0R = f"{MA}/REPORT_phase0.md"
V9 = f"{MA}/codex_phase3_round9_verify"
EBL = f"{MA}/codex_phase3_ebl_study"
EBLV = f"{MA}/codex_phase3_ebl_verify"
LIVE = f"{MA}/live_schedule_2026-10-26"
MEM = "/Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory"
SCR = ("/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/"
       "fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/report_r1")
REPLAY = f"{WT}/RubinLAT_data/test_tmp_phase3/round3_replay/r5_products/1264a35087bd13034a97d393"

C = {
# ---------------- title page ----------------
"t-works-read": ("GET-only Orcus client with read-only token; class and T0 assigned; XRT-style checkpoint ladder",
                 f"{R1R}:43-52 ; {MEM}/orcus-skyportal.md:25 ; {ENG}/r5_policy.py:30-38,71-98,128-157 ; {SPEC}:932-953"),
"t-works-fit": ("each checkpoint: likelihood fit, QC, new revision rN",
                f"{ENG}/r5_recipes.py:115-167 ; {SPEC}:955-962"),
"t-tests": ("752 passed / 0 failed", f"{R3R}:1 ; {R3R}:1788"),
"t-grb-regress": ("TS 3279.78528 (printed 3279.79), gate PASS", f"{R0R}:154-155,207-208"),
"t-sn-regress": ("Gamma 2.98879868 +/- 0.385647377 vs paper 2.17 +/- 0.23",
                 f"{R0R}:116-118 ; {SNT}:111,121,125"),
"t-live-date": ("schedule --live 2026-10-26T22:47:13Z, exit 0", f"{LIVE}/summary.json keys started, exit"),
"t-live-counts": ("48 active (F2 FXT 28, F1 GRB 19, F4 SLSN 1); 1292 waiting_data",
                  f"{LIVE}/summary.json keys ledger.events_active, ledger.active_by_class, ledger.r5_items.waiting_data"),
"t-live-nofit": ("attempts>0 on 0 items; daemon never run live",
                 f"{SCR}/followup/ledger_counts.json key attempts_nonzero ; {MA}/claude_phase3_round8_verify.json key next_step"),
"t-fssc-cause": ("since about 2026-10-24, TLS hostname mismatch", f"{MA}/BRIEF_phase3_followup.md:64-65 ; {MA}/BRIEF_phase3_round12.md:17-18"),
"t-fssc-watch": ("11/11 probes tls_error, rc=10", f"{MA}/fssc_watch.log:1-11"),
"t-validated": ("SHORT validated only up to 1300 s (GRB-r3 reference duration domain)", f"{ENG}/r5_policy.py:116-119"),
"t-notvalidated": ("MEDIUM and LONG NOT_VALIDATED", f"{ENG}/r5_policy.py:111-119"),
"t-orcus-write": ("annotation/comment need write-ACL token; service needs admin registration", f"{SPEC}:925-927"),
# ---------------- section 1 ----------------
"a-goal": ("automatic LAT search for every alert reaching Orcus", f"{PLAN}:3-7"),
"a-orcus": ("Eric Burns's Rubin GRB/transient platform; SkyPortal v1.4.0; orcusgate.org", f"{MEM}/orcus-skyportal.md:3,11"),
"a-timescales": ("LAT search on several timescales for every Orcus alert", f"{PLAN}:4-7"),
"a-triplet": ("triplets only for GRB prompt-scale flashes", f"{SPEC}:868-874"),
"a-products-goal": ("Swift-XRT-style products; results in one table", f"{SPEC}:895-898 ; {PLAN}:4-5"),
"a-orcus-trigger": ("triggers from Orcus since 2026-10-23; broker side a thin connector",
                    f"{MEM}/rubinlat_project.md:13-18,112"),
"a-niche": ("no published automated optical-survey to LAT seeded pipeline found", f"{BRIEF}:54"),
"a-eric": ("Eric 2026-06-29: penalty trials are enormous, so targeted searches may be interesting", f"{PLAN}:31-32"),
"a-seeded": ("windows fixed before data are looked at; every window is a trial", f"{PLAN}:24,31"),
"a-reach": ("6.5e40 erg/s at 7 Mpc; 2.4e43 at 135 Mpc; 1.3e45 at 1 Gpc (F=1e-8, Gamma=2, 0.1-100 GeV)", f"{SPEC}:64-68"),
"a-cheap": ("cheap package ~2 min (measured)", f"{SPEC}:1007-1009"),
"a-admission": ("full tier only if published GeV model/detection in window and LAT reach", f"{SPEC}:56-60"),
"a-census": ("classes with no GeV prior are a census/null sample", f"{SPEC}:56-60"),
"a-novae": ("Galactic novae only class with routine LAT detections", f"{SPEC}:359"),
"a-slsn": ("SN 2017egm signal at +50-160 d relative to T_exp; monitoring >= 1 yr", f"{BRIEF}:52,62"),
"a-inputs": ("two inputs: Superphot ZTF group and GCN events <= 1 deg", f"{PLAN}:16-19"),
"a-superphot": ("Superphot ZTF group = Ashley Villar's Superphot+ stream, 152 sources on 2026-10-23", f"{PLAN}:16-17"),
"a-gcn": ("GCN error radius <= 1 deg; GBM/Swift/SVOM -> GRB, WXT -> FXT; GBM-only out of scope",
          f"{PLAN}:18-19 ; {ENG}/r5_policy.py:74-79"),
"a-orcus-content": ("~22.8k saved sources; 8 brokers; 280 GCN events (2026-10-23)", f"{MEM}/orcus-skyportal.md:15-18"),
"a-held": ("CHIME FRBs, unclassified sources, NO_BRACKET optical, IceCube/AMON held", f"{SPEC}:1018-1024"),
"a-tab-grb": ("F1 GRB: jet prompt / external-shock afterglow; t_stop 864000 s = 10 d; 27 checkpoints",
              f"{R3N}:5 ; {ENG}/r5_policy.py:18,30-38 ; {SCR}/aims/ladder_counts.py"),
"a-tab-fxt": ("F2 FXT: heterogeneous engines, GeV kinetics UNSOURCED; 864000 s; 27",
              f"{R3N}:6 ; {ENG}/r5_policy.py:19,77"),
"a-tab-orphan": ("F3: external-shock afterglow, UNSOURCED; 1000000 s; 28", f"{R3N}:7 ; {ENG}/r5_policy.py:20"),
"a-tab-slsn": ("F4 SLSN: magnetar nebula / Bethe-Heitler opacity; 31536000 s = 365 d; 40", f"{R3N}:8 ; {ENG}/r5_policy.py:21"),
"a-tab-iin": ("F5 IIn: CSM shock; 31536000 s = 365 d; 40", f"{R3N}:9 ; {ENG}/r5_policy.py:22"),
"a-tab-ccsn": ("F6 CCSN: wind shock; 2678400 s = 31 d; 30", f"{R3N}:10 ; {ENG}/r5_policy.py:23"),
"a-tab-tde": ("F7 TDE: jet IC / hadronic outflow; 11232000 s = 130 d (pending D50); 38", f"{R3N}:11 ; {ENG}/r5_policy.py:24"),
"a-tab-lfbot": ("F8 LFBOT: jet / magnetar nebula / IC; 69811200 s = 808 d (pending clock); 43", f"{R3N}:12 ; {ENG}/r5_policy.py:25"),
"a-tab-nova": ("F9 nova: ejecta internal or external shocks; 3024000 s = 35 d (pending t_peak); 31", f"{R3N}:13 ; {ENG}/r5_policy.py:26"),
"a-tab-pending": ("TDE pending D50 block anchor; LFBOT missing peak/label clock; nova missing t_peak",
                  f"{ENG}/r5_policy.py:24-26 ; {ASK}:41-56"),
"a-xrt-model": ("products modelled on UKSSDC Swift-XRT products", f"{SPEC}:895-898"),
"a-eight-products": ("index row per event; SUMMARY, IMAGE, POSITION, LIGHTCURVE, SPECTRUM, FLASH, COINCIDENCES, DATA",
                     f"{SPEC}:906-908 ; {ENG}/product_store.py:17"),
"a-product-page": ("figure, table, FITS/JSON/CSV; Fermitools, IRF, 4FGL/diffuse versions, git sha, hashes, PROVISIONAL/FINAL, revision, date",
                   f"{SPEC}:909-911"),
"a-coinc": ("own system tied to Orcus, not COLIBRI; own provenance, no third-party rate limits",
            f"{SPEC}:856-866 ; {MEM}/rubinlat-pi-rulings.md:13-20"),
"a-coinc-def": ("GCN events whose 90% region holds the source and dateobs in [t_ln, t_fd]", f"{SPEC}:863-864"),
"a-home": ("integrated to Orcus once working smoothly", f"{SPEC}:916"),
"a-routes": ("fermilat annotation (like superphot_plus, prost_cfa, iinuclear_cfa), comment, OSG analysis service (FLEET, Fiesta, NGSF, SNID)",
             f"{SPEC}:918-927"),
"a-write": ("write-ACL token; admin registration", f"{SPEC}:926-927"),
"a-readonly": ("token RubinLAT-read has no write permissions; products private and local, Orcus-ready",
               f"{PLAN}:14-15 ; {SPEC}:916-917"),
# ---------------- section 2 ----------------
"w-cycle": ("daemon --interval default 600; --max-cycle-seconds default 1800", f"{ENG}/rubinlat_orcus.py:19-66"),
"w-poll": ("poll GCN list, trigger-clock details, optical sources; class_row; T0",
           f"{ENG}/r5_daemon.py:58-108 ; {ENG}/r5_policy.py:71-98,128-157"),
"w-grb-t0": ("GRB T0 from instrument trigger notice, not rounded Orcus dateobs (approved)", f"{SPEC}:1014-1016"),
"w-opt-t0": ("optical T0 = first detection; bracket from last same-filter non-detection with limiting mag >= first mag",
             f"{ENG}/r5_policy.py:46-59 ; {SPEC}:982-984"),
"w-sup": ("supervisor around every stage", f"{PLAN}:9-11,39-63"),
"w-sup-infra": ("infrastructure failures retry with backoff", f"{PLAN}:39-63 ; {ENG}/supervisor.py:24-25"),
"w-autofix": ("AUTO_APPROVE True; MAX_AGENTS 1; MAX_ATTEMPTS_PER_SIGNATURE 2; MAX_LAUNCHES_PER_DAY 10; own git worktree",
              f"{ENG}/pipeline_config.py:9-12 ; {PLAN}:39-63"),
"w-science": ("science outcomes recorded, never fixed", f"{PLAN}:39-63"),
"b-fssc": ("https on fermi.gsfc.nasa.gov, 2xx, valid FITS; >=30 s between submits, <=60 per 3600 s; backoff 900 s doubling to 21600 s",
           f"{ENG}/r5_data.py:26-27,34-49,64-80 ; {ENG}/fssc_rate.py:12-26 ; {ENG}/r5_runner.py:161"),
"b-idem": ("unchanged digest + plan fingerprint promote prior record without refit; at most 8 P3 reruns per cycle",
           f"{ENG}/r5_runner.py:246-252 ; {ENG}/r5_daemon.py:386-418"),
"w-xrt-like": ("follow each event like Swift-XRT follows a burst", f"{SPEC}:932-938"),
"w-ladder": ("1e3-1e4 s step 1e3 (10); 2e4-1e5 step 1e4 (9); 2e5-8e5 step 1e5 then 8.64e5 (8); 27 to 10 d",
             f"{SPEC}:944-951 ; {ENG}/r5_policy.py:30-38"),
"w-ladder-late": ("beyond 10 d every 1e6 s up to 1e7 s, then every 1e7 s, until t_stop", f"{SPEC}:951 ; {ENG}/r5_policy.py:36-38"),
"w-ended": ("at t_stop final products, status ENDED", f"{SPEC}:953"),
"w-merge": ("D55: checkpoints shorter than optical bracket merge into first beyond; 1e3 s steps only for precise T0",
            f"{SPEC}:982-984,1012 ; {ENG}/r5_policy.py:62-68"),
"w-due": ("due = T0 + t_k + LATENCY_S; LATENCY_S = 12*3600 s",
          f"{ENG}/r5_state.py:221 ; {ENG}/rubinlat_run.py:37"),
"w-horizon": ("waiting_data until delivered FT2 horizon reaches window end", f"{ENG}/r5_data.py:337-341"),
"w-latency": ("latency about 8-12 h; early checkpoints run in one burst", f"{SPEC}:979-980"),
"w-two-windows": ("cumulative [T0, T0+t_k] and bin [t_{k-1}, t_k], both kept (D53)",
                  f"{SPEC}:955-962,1010 ; {ENG}/r5_policy.py:160-170"),
"w-prov": ("PROVISIONAL first", f"{SPEC}:980-981"),
"w-final": ("FINAL needs FT1/FT2 horizons through window end + 72 h and a new query after that",
            f"{ENG}/r5_data.py:435-458 ; {SPEC}:980-981"),
"w-noview": ("1e3 s windows: zero in-view livetime 62-72% (11 FT2 files, 4000 random T0)", f"{SPEC}:965-970"),
"w-cost": ("27 x 2 = 54 fits; 1.8 h at 119.76 s per short window; ~13 new events per day per lane", f"{SPEC}:986-989"),
"w-tab-length": ("SHORT <= 100000 s; MEDIUM 100000 < d <= 2592000 s; LONG > 2592000 s", f"{ENG}/r5_policy.py:101-103"),
"w-recipe-intro": ("recipe chosen per window by duration", f"{ENG}/r5_policy.py:101-119"),
"w-recipe-common": ("evclass 128 (SOURCE), evtype 3, P8R3_SOURCE_V3, 0.1-100 GeV", f"{ENG}/profiles.py:25-26,55-56"),
"w-short-why": ("~1300 s window has no leverage to fit diffuse norms; field sources negligible in 1300 s", f"{ENG}/profiles.py:28-37"),
"w-medium-why": ("PI 2026-10-26: all 8 SN-field cumulative fits >1e5 s (2-10 d) failed QC; MEDIUM freezes nuisances",
                 f"{SPEC}:1026-1034"),
"w-medium-detail": ("7 nuisances freed with 91-335 binned counts; faint 4FGL at lower bound; isotropic at 0.01 bound",
                    f"{SPEC}:1028-1031"),
"w-tab-sun": ("sun_flag_deg 25 all; sun_cut_deg 25 MEDIUM/LONG only (gtmktime ANGSEP)",
              f"{ENG}/r5_policy.py:14-15,107-108 ; {ENG}/r5_recipes.py:47-49"),
"w-tab-likelihood": ("SHORT unbinned; MEDIUM/LONG binned 200x200 px at 0.05 deg, 24 energy bins",
                     f"{ENG}/r5_recipes.py:61-82 ; {ENG}/profiles.py:58"),
"w-tab-roi": ("SHORT 12 deg, zmax 105; SN-r3 15 deg, zmax 100", f"{ENG}/profiles.py:24-25,55"),
"w-tab-bkg": ("SHORT gal/iso norms 1.0, no field sources; MEDIUM 4FGL at catalog, norms 1, free_radius 0; LONG norms free, 4FGL within 3 deg free",
              f"{ENG}/profiles.py:36-37,62 ; {ENG}/r5_policy.py:111-113"),
"w-tab-target": ("decision fit Gamma=2; free-index refit at TS_g2 >= 10 for MEDIUM/LONG",
                 f"{ENG}/r5_recipes.py:132-137 ; {ENG}/profiles.py:65"),
"w-tab-neigh": ("neighbour_check None for SHORT; set for MEDIUM/LONG", f"{ENG}/r5_policy.py:109-110"),
"w-tab-status": ("SHORT GRB-r3 domain <=1300 s; MEDIUM NOT_VALIDATED; LONG NOT_VALIDATED (reproduction failed)",
                 f"{ENG}/r5_policy.py:115-119"),
"w-tsg": ("TS_g2: Gamma = 2 fixed, normalization >= 0 free, 1 dof", f"{SPEC}:129,133-137"),
"w-ul": ("UL one-sided 95% profile at Delta lnL = 1.355; Bayesian calc_int secondary", f"{SPEC}:133-137"),
"w-zero": ("zero counts: UL95 = 2.9957/E_int", f"{ENG}/r5_recipes.py:124-126"),
"w-display": ("point if TS_g2 >= 4 else UL95; QC-failed fits omitted", f"{ENG}/r5_render.py:92-96"),
"w-deep": ("deep trigger TS_g2 >= 9 with QC PASS or coincidence; DECADE_MARKS (1e4, 1e5, 864000, 1e7, 1e8) s and t_stop",
           f"{ENG}/r5_policy.py:13,179-185"),
"w-tsmap-cost": ("SN 2017egm TS map 5728.5 s", f"{SPEC}:960-961"),
"w-noclaim": ("pages state not trial-calibrated; no calibrated detection claim", f"{ENG}/r5_render.py:84,105 ; {R2R}:154-158"),
"w-trials": ("'not trial-calibrated; K = N' on each page", f"{ENG}/r5_render.py:84,105"),
"w-ts25": ("TS 25 gives 5.000 sigma at k = 1 (computed)", f"{SPEC}:131"),
"w-inview": ("in view = DATA_QUAL>0, LAT_CONFIG==1, target within 65 deg of LAT axis (RA_SCZ/DEC_SCZ)", f"{ENG}/r5_data.py:357"),
"w-atbound": ("within 1 sigma or 0.1% relative of a limit fails QC; missing/nonfinite error fails closed",
              f"{ENG}/r5_qc.py:6-28 ; {ENG}/r5_policy.py:109"),
"w-moon": ("Moon flag 15 deg (the ROI radius), no cut", f"{MEM}/rubinlat-pi-rulings.md:113 ; {ENG}/r5_policy.py:15"),
"w-neigh": ("MEDIUM/LONG: sources within 5 deg with Flux1000 > median or Variability_Index > VARMIN; 1 deg aperture >= 1 GeV; warn |z| > 3; no fit change",
            f"{ENG}/r5_policy.py:109-110 ; {ENG}/r5_neighbours.py:20-52,112-145 ; {R3R}:1476"),
"w-noview-rule": ("no in-view livetime: no fit, recorded 'not in LAT view', never an upper limit",
                  f"{SPEC}:977-978 ; {ENG}/r5_render.py:117"),
"w-sunexcl": ("all in-view time removed by Sun cut: outcome excluded_sun, no UL",
              f"{ENG}/r5_recipes.py:118-120 ; {ENG}/r5_data.py:377"),
"w-refit-kept": ("refit isolated; Gamma=2 model hash checked unchanged", f"{ENG}/r5_recipes.py:138-148"),
"w-atbound-exempt": ("target Prefactor at lower bound exempt (expected null, routed to UL)", f"{ENG}/r5_qc.py:6-28"),
"w-ebl-label": ("rulings 2026-10-27: label 'observed, not EBL-corrected'; fine bins 4/decade; not found in engine (products.py:24 reads 'Two bins per decade')",
                f"{MEM}/rubinlat-pi-rulings.md:117-126 ; {ENG}/products.py:24"),
# ---------------- section 3 ----------------
"b-stages": ("Phase 0 engine fix + regression; Phase 1 Orcus + supervisor; Phase 2 products; Phase 3 follow-up",
             f"{R0R}:1 ; {R1R}:1 ; {R2R}:1 ; {R3R}:1"),
"b-client": ("GET-only, redirects disabled, 900 s detail cache, at most 4 detail workers", f"{R1R}:43-52"),
"b-poller": ("GCN list, trigger-clock detail calls, optical sources with persisted round-robin cursor", f"{ENG}/r5_daemon.py:58-108"),
"b-classifier": ("WXT -> F2; GBM/Swift/SVOM -> F1; labels -> F3-F9; conflicts held", f"{ENG}/r5_policy.py:71-98"),
"b-scheduler": ("ladder per class; cum and bin windows per checkpoint", f"{ENG}/r5_policy.py:30-38,160-176"),
"b-recipes": ("gtselect, gtmktime, gtltcube, then unbinned (gtdiffrsp/gtexpmap) or binned (gtbin/gtexpcube2/gtsrcmaps)",
              f"{ENG}/r5_recipes.py:30-87"),
"b-qc": ("at-bound rule; Sun/Moon geometry from FT2; neighbour warning",
         f"{ENG}/r5_qc.py:6-29 ; {ENG}/r5_data.py:409-422 ; {ENG}/r5_moon.py:63-104 ; {ENG}/r5_neighbours.py:112-145"),
"b-products": ("8 products, 9-page REPORT PDF, local HTML site, revisions", f"{R2R}:18-53"),
"b-state": ("SQLite ledger UNIQUE(orcus_id, channel, window_label); interrupted running rows requeued at startup",
            f"{R1R}:13-37 ; {ENG}/r5_state.py:297-298"),
"b-supervisor": ("failures classed INFRA / CODE / SCIENCE", f"{PLAN}:39-63 ; {ENG}/supervisor.py:24-25"),
"b-daemon": ("supervisor.lock, fermitools.lock; SIGINT/SIGTERM stop flag; exit 75 when executed code changes",
             f"{ENG}/r5_daemon.py:22-23,132,255-263,287 ; {ENG}/r5_runner.py:68,199"),
"b-probe": ("one GET with daemon session/TLS/CA/proxy; never submits, downloads or touches state", f"{ENG}/fssc_probe.py:18,53-91"),
"b-tests": ("320 (round 1) -> 752 (round 13); 752 passed / 0 failed",
            f"{R3R}:12,260,505,706,814,995,1128,1170,1258,1445,1667,1743,1788 ; {R3R}:1"),
"b-clone": ("fresh clone of HEAD d13b1107 + 92 core paths: 752/0/0/0", f"{R3R}:1780-1782"),
"b-verify": ("rounds 2-8 verified by a Claude workflow, rounds 9-12 by separate codex verifier sessions",
             f"{MA}/claude_phase3_round2_verify.json ... claude_phase3_round8_verify.json ; {V9}/VERIFY_round9.md:1 ; {MA}/codex_phase3_round10_verify/VERIFY_round10.md:1 ; {MA}/codex_phase3_round11_verify/VERIFY_round11.md:1 ; {MA}/codex_phase3_round12_verify/VERIFY_round12.md:1"),
"b-verify-methods": ("independent solar angles differ from FT2 by <= 0.01002 deg; own response folding and Poisson likelihood for EBL",
                     f"{V9}/VERIFY_round9.md:17 ; {EBLV}/VERIFY_ebl.md:15"),
"b-verify-fixed": ("each blocking finding fixed in the next round", f"{R3R}:1449,1644,1694,1760-1762"),
"b-verify-13": ("round 13 finished by a Claude agent after codex usage limit; no separate verifier output",
                f"{R3R}:1754 ; {MA}/BRIEF_phase3_round14.md:7-8"),
"b-audit-p2": ("independent final Phase 2 artifact audit: 0 errors", f"{WA}/verification_final.json"),
"b-locks": ("supervisor.lock around schema/reconcile; fermitools.lock around measurement; host-wide FSSC limit",
            f"{ENG}/r5_daemon.py:132,255-263 ; {ENG}/fssc_rate.py:12-26"),
"b-readonly": ("token RubinLAT-read, no write permissions; payloads local, never posted", f"{PLAN}:14-15 ; {R2R}:18-53"),
"b-science": ("science outcomes recorded and never fixed", f"{PLAN}:39-63"),
# ---------------- section 4 ----------------
"d-edisp": ("isotropic apply_edisp honoured only on <spectrum>; ignored on <source> in Fermitools 2.2.0",
            f"{R0R}:1,7,9,11"),
"d-reg-pass": ("gates GRB=PASS EMPTY=PASS", f"{R0R}:1"),
"d-reg-fail": ("SN TS 32.19 in [20,40]; fails on Gamma only", f"{MA}/regress_sn2017egm_r6_isoedisp.log:318"),
"d-reg-cause": ("engine single binned component vs paper 4-component PSF-type summed likelihood; candidate cause to test",
                f"{MA}/regress_sn2017egm_r6_isoedisp.log:156 ; {SNT}:62,226 ; {SPEC}:829"),
"d-reg-grb": ("TS 3279.78528; Gamma 1.89886926 +/- 0.0461401799; refined-XRT 0.00397911925 deg; gate TS>=1000 and <=0.1 deg",
              f"{R0R}:154-155,207-208 ; {BRIEF}:222-223"),
"d-reg-empty": ("(354.0, -11.75); UL95 9.059368740062083e-07; injection TS 62.86353236564844 (>=25); PASS",
                f"{MA}/regress_emptyfield_r6_isoedisp.log:80 ; {RL}/RubinLAT_data/runs/EMPTYFIELD2_r6_isoedisp/gate.json keys ul95, ts_injected"),
"d-reg-sn": ("paper TS 33, Gamma 2.17+/-0.23; gate [1.7,2.6]; r6 TS 32.1915763, Gamma 2.98879868 +/- 0.385647377",
             f"{SNT}:111,121,125 ; {BRIEF}:219-221 ; {R0R}:116-118"),
"d-prod-intro": ("full product set for SN 2017egm and AT 2026nlu", f"{R2R}:18-53 ; {WA}/verification_final.json keys events.*.products"),
"d-prod-window": ("SN 2017egm cached span 112.0 d, matches paper Bayesian block MJD 57939-58051",
                  f"{WA}/phase2_costs.json key cached_windows ; {SNT}:3-5"),
"d-prod-pos": ("best position 0.1414 deg from optical (derived); seed delta -1.2548158608769882",
               f"{SCR}/phase12/sep.py ; {PROD}/SN2017egm/POSITION/POSITION.json keys best_ra, best_dec, seed_delta"),
"d-prod-cost": ("POSITION 5728.538 s (95.48 min) / 7802.584 s (130.04 min)", f"{R2R}:166-176 ; {WA}/phase2_costs.json key measurements"),
"d-prod-policy": ("D52: full package only when flagged", f"{SPEC}:1007-1009"),
"d-fig-sn": ("POSITION r3 51x51 at 0.1 deg; R68/R90 0.141421284438374/0.22360668422584534 deg, not gtfindsrc; LC 3 bins Gamma=2; SED 6 bands 2/decade",
             f"{PROD}/SN2017egm/POSITION/POSITION.json keys R68_contour_deg, R90_contour_deg, radius_method ; {PROD}/SN2017egm/LIGHTCURVE/LIGHTCURVE.json ; {PROD}/SN2017egm/SPECTRUM/SPECTRUM.json"),
"p-status": ("all products PROVISIONAL and NOT_VALIDATED; no trial-calibrated claim", f"{R2R}:154-158"),
"d-tab-window": ("SN 112.0 d; AT 173.61451360197944 d", f"{WA}/phase2_costs.json key cached_windows"),
"d-tab-summary": ("SN TS_g2 25.8888327, TS_free 32.1932178, Gamma 2.9979+/-0.3808, flux 7.843e-9+/-2.370e-9; AT TS_g2 3.5105980, UL95 profile 6.09031e-9",
                  f"{PROD}/SN2017egm/SUMMARY/SUMMARY.json numbers.rows[0] ; {PROD}/AT2026nlu/SUMMARY/SUMMARY.json numbers.rows[0]"),
"d-tab-position": ("SN peak TS 31.19, seed MISMATCH; AT 'no localization', peak TS 14.2",
                   f"{PROD}/SN2017egm/POSITION/POSITION.json key numbers ; {PROD}/AT2026nlu/POSITION/POSITION.json key numbers"),
"d-tab-lc": ("SN TS_g2 4.50, 3.83, 18.19; AT 0.195, 0.0, 12.28 (bin 3 fails nuisance-error gates)",
             f"{PROD}/SN2017egm/LIGHTCURVE/LIGHTCURVE.json numbers.rows ; {PROD}/AT2026nlu/LIGHTCURVE/LIGHTCURVE.json numbers.rows ; {R2R}:131-133"),
"d-tab-sed": ("SN 3 bands fail QC; AT 5 of 6 fail", f"{PROD}/SN2017egm/SPECTRUM/SPECTRUM.json numbers.rows ; {PROD}/AT2026nlu/SPECTRUM/SPECTRUM.json numbers.rows"),
"d-tab-image": ("SN 5238 counts; AT 8425 counts", f"{PROD}/SN2017egm/IMAGE/IMAGE.json key numbers.counts ; {PROD}/AT2026nlu/IMAGE/IMAGE.json key numbers.counts"),
"d-tab-coinc": ("SN no_bracket; AT live: complete, 0 matches", f"{MA}/FINDINGS_phase2_live_2026-10-24.md:4-10 ; {PROD}/SN2017egm/COINCIDENCES/COINCIDENCES.json"),
"d-tab-flash": ("FLASH not_applicable for both events", f"{PROD}/AT2026nlu/FLASH/FLASH.json ; {R2R}:114-116"),
"d-grb-replay": ("native GRB photons and in-window GTIs/FT2 preserved through 86400 s", f"{R3R}:590"),
"d-grb-17": ("64 real preparation/measurement calls; 17 GRB checkpoints verified", f"{R3R}:588,616 ; {REPLAY}/lightcurve.csv"),
"d-grb-1000": ("t_k 1000 bin: TS_g2 5.658351623002034, flux 7.482494012179292e-07, error 7.201500476031953e-07",
               f"{REPLAY}/lightcurve.csv row t_k=1000 ; {REPLAY}/1000_bin/SUMMARY/r2/record.json key numbers.photon_flux_err"),
"d-grb-noview": ("no_exposure at t_k 2000, 3000, 4000, 8000, 9000, 10000", f"{REPLAY}/lightcurve.csv ; {R3R}:599-607"),
"d-grb-ul": ("10 bins with TS<4: UL95 min 1.546203736742501e-07 (20000 s), max 9.621760593329805e-06 (7000 s)",
             f"{REPLAY}/lightcurve.csv column UL95"),
"d-grb-final": ("later GTIs/FT2 copied from SN archive to demonstrate FINAL; native FINAL coverage unverified",
                f"{R3R}:590 ; {ASK}:103-106"),
"d-long-replay": ("round-2 replay: all 32 SHORT fits passed QC; all 8 real LONG cumulative fits failed QC", f"{ASK}:108-113"),
"d-long-led": ("MEDIUM frozen recipe ruled after the 8 failures", f"{SPEC}:1026-1034"),
"d-qc-rescore": ("SHORT 54/54 pass; MEDIUM 35/35; LONG 0/5 after the at-bound rule", f"{R3R}:1465-1468"),
"d-sun-aim": ("round-9 Sun-separation experiment to measure a Sun threshold", f"{R3R}:1313-1315"),
"d-sun-setup": ("14 windows of 864000 s at blank (186.95, 8.5); archive 201 daily bins from 2026-04-06",
                f"{R3R}:1294-1309,1488 ; {V9}/outputs/daily_lightcurve.csv ; {V9}/outputs/v2_lightcurve.json key days"),
"d-sun-first": ("11/11 windows at min Sun 12.49-84.94 deg below far-Sun range of 3 references at 120.15-154.88 deg", f"{R3R}:1315"),
"d-sun-confound": ("date and Sun separation move together in one archive; confound verdict 'time'",
                   f"{MEM}/MEMORY.md:21 ; {V9}/VERIFY_round9.md:1-3"),
"d-sun-jump": ("inner 5 deg rate ratio 1.2438 +/- 0.0310 (+24.4 +/- 3.1%) at 2026-06-15; Sun at break 98.6376 deg",
               f"{V9}/outputs/v2_lightcurve.json keys inner.rate_ratio, inner.ratio_error, inner.date, inner.sun_at_break"),
"d-sun-sources": ("3C 273 2.338+/-0.421; MG1 J123931+0443 3.942+/-1.205; M 87 0.981+/-0.253 (>1 GeV, 1 deg)",
                  f"{V9}/outputs/v2_lightcurve.json sources[5]['1000'], sources[9]['1000'], sources[6]['1000']"),
"d-sun-mask": ("masked ratio 1.0976 +/- 0.0320", f"{V9}/outputs/v2_lightcurve.json key inner_excluding_variable_source_3deg_circles"),
"d-sun-spatial": ("June inner excess 75.0 counts opposite the Sun vs 8.4 sunward; residuals follow fixed sources", f"{V9}/VERIFY_round9.md:13"),
"d-sun-concl": ("time-dependent source variability supported; smaller solar component remains possible",
                f"{V9}/VERIFY_round9.md:3,15"),
"d-sun-keep": ("25 deg retained as conservative, not measured; neighbour warning only",
               f"{R3R}:1449 ; {MEM}/rubinlat-pi-rulings.md:110-115"),
"d-fig-resid": ("reference 6-16 Apr; late 20-30 Jun; stack of 11 late windows, no independent-trials significance",
                f"{V9}/figures/spatial_residuals.png ; {V9}/outputs/DETAILS.md:13"),
"d-nw-setup": ("864000 s windows; target 4FGL J1239.5+0443 (189.885406494141, 4.72840023040771)", f"{R3R}:1176,1488"),
"d-nw-3c273": ("target_june 2026-06-25; 3C 273 at 3.745 deg; 51 vs 7.3273; 10.4631 sigma", f"{R3R}:1493,1517,1559-1565"),
"d-nw-quiet": ("target_april, target_august: no warning", f"{R3R}:1559-1565"),
"d-nw-retro": ("14 round-9 windows: one warning, MG1 15 vs 5.88574, 3.04474 sigma", f"{R3R}:1567"),
"d-suncut": ("3,000,000 s LONG control; photons 9920 -> 8598 (1,322 removed); removed in-view fraction 12.23845325%; TS fixed 442.3313114 -> 352.7251878",
             f"{R3R}:1176,1180-1196"),
"d-ebl-plain": ("plain PowerLaw, no absorption anywhere; fluxes observed, not EBL-corrected",
                f"{EBL}/EBL_STUDY.md:1,5 ; {EBLV}/VERIFY_ebl.md:9 ; {EBLV}/outputs/flux_inventory.md:3,24"),
"d-ebl-windows": ("1300 s GRB 090902B SHORT; 2,000,000 s MEDIUM at MG1 J123931+0443", f"{EBL}/EBL_STUDY.md:22"),
"d-ebl-photon": ("Gamma 1.899-3.317 (5 values), z<=4: SHORT 1.50%/1.51%; MEDIUM 3.82%/3.69%",
                 f"{EBL}/outputs/headline_results.json [1],[3] all_indices_max_intrinsic_flux_bias, all_indices_max_intrinsic_UL_bias ; {EBL}/EBL_STUDY.md:29"),
"d-ebl-stat": ("SHORT 6.8136%; MEDIUM 7.2139%", f"{EBL}/outputs/METHODS.md:44 ; {EBL}/EBL_STUDY.md:29"),
"d-ebl-indep": ("independent maxima SHORT 1.509/1.514%; MEDIUM 3.832/3.695%",
                f"{EBLV}/outputs/numerical_summary.json maxima.short/medium ; {EBLV}/VERIFY_ebl.md:15,17"),
"d-ebl-energy": ("Gamma=2 energy 5% crossing: Dominguez 1.175944 (ebltable), 1.172209 (Fermitools); Gilmore 0.838120",
                 f"{EBL}/outputs/physical_flux_thresholds.csv:11,35 ; {EBLV}/outputs/thresholds_independent.json:79,319"),
"d-ebl-plan": ("add EBL-corrected energy flux for z >~ 0.8 (Dominguez default, Gilmore cross-check)",
               f"{MEM}/rubinlat-pi-rulings.md:117-124 ; {MA}/BRIEF_phase3_round14.md:40-44,88"),
"d-ebl-live": ("1 of 48 live events has redshift: SLSN ZTF26aaujcck z=0.03", f"{EBL}/outputs/live_redshifts.csv:2-49 ; {EBL}/EBL_STUDY.md:37"),
"d-ebl-bins": ("4/decade; summed 2 delta lnL SHORT 1.247, MEDIUM 0.025/0.096/0.264, 3C 273 0.0043",
               f"{EBL}/outputs/binned_model_comparison.json ; {EBL}/EBL_STUDY.md:35"),
"d-fig-ebl": ("merge to >= 3 predicted counts; background frozen; Gamma fixed; 3C 273 window target_june (25 Jun - 5 Jul 2026); z=0.158 unverified; Bayesian 95% UL",
              f"{EBL}/outputs/METHODS.md:7,54,60,68 ; {EBL}/EBL_STUDY.md:33"),
# ---------------- section 5 ----------------
"l-run": ("2026-10-26T22:47:13Z to 22:50:51Z, exit 0", f"{LIVE}/summary.json keys started, finished, exit"),
"l-poll": ("gcn_eligible 160, sources 152", f"{LIVE}/schedule_stdout.txt:2-10"),
"l-events": ("ACTIVE 48 (F2 FXT 28, F1 GRB 19, F4 SLSN 1); held 264 (unmapped stream 110, unmapped class incl. no_bracket 150, t0_conflict 3, missing T0 1)",
             f"{LIVE}/summary.json keys ledger.events_active, ledger.active_by_class, ledger.events_held, ledger.held"),
"l-checkpoints": ("waiting_data 1292; due_now 1230", f"{LIVE}/summary.json key ledger.r5_items"),
"l-short": ("bin SHORT 1279, MEDIUM 11, LONG 2; cumulative SHORT 895, MEDIUM 386, LONG 11",
            f"{MA}/codex_phase3_round12_verify/VERIFY_round12.md:17-21 ; {SCR}/followup/ledger_counts.json key waiting_windows_by_role_recipe"),
"l-backlog": ("SHORT 117.99746390791937 s, MEDIUM 328.1126448300769 s, LONG 345.08601156250006 s; backlog 109.21473039558241 lane-hours (109.2); excludes optional deep products, transfers and future refits",
              f"{LIVE}/schedule_stdout.txt:24-31 ; {LIVE}/summary.json key ledger.backlog_lane_hours"),
"l-noattempt": ("attempts>0 on 0 items", f"{SCR}/followup/ledger_counts.json key attempts_nonzero"),
"l-block": ("FSSC outage blocks data acquisition", f"{MA}/BRIEF_phase3_round12.md:17-18"),
"l-fssc": ("hostnames resolve to nasa.gov; certificate subject does not match fermi.gsfc.nasa.gov",
           f"{MA}/BRIEF_phase3_followup.md:64-65 ; {MA}/BRIEF_phase3_round12.md:17-18"),
"l-probe": ("probe every ~30 min; one GET with daemon settings; never submits", f"{MA}/fssc_watch.log:1-11 ; {ENG}/fssc_probe.py:18,53-91"),
"l-probe-result": ("11/11 probes 15:57:20Z to 20:58:55Z tls_error", f"{MA}/fssc_watch.log:1-11"),
"l-rehearse": ("mocked daemon --once on hostname mismatch: failed_infra=1, InfraError SSLError, no incident or agent",
               f"{R3R}:172-179 ; {ENG}/supervisor.py:24-25"),
"l-approval": ("exit 0 shows reachability only; daemon --once --live needs explicit go-ahead",
               f"{R3R}:1735 ; {MA}/claude_phase3_round8_verify.json key next_step"),
# ---------------- section 6 ----------------
"o-fssc": ("daemon --once --live waits for FSSC and explicit approval", f"{MA}/BRIEF_phase3_round12.md:17-18 ; {R3R}:1735"),
"o-medium": ("re-run SN-field replay to confirm QC before live use", f"{SPEC}:1037"),
"o-long": ("LONG NOT_VALIDATED: SN 2017egm Gamma 2.99 vs gate 2.6; all 8 real LONG fits failed QC", f"{SPEC}:8 ; {ASK}:108-113"),
"o-short": ("SHORT >1300 s NOT_VALIDATED; spec asks for frozen 4FGL field sources in SHORT",
            f"{ENG}/r5_policy.py:116 ; {SPEC}:155 ; {ENG}/r5_recipes.py:59-62"),
"o-gate": ("D30: gate [1.7,2.6] vs [1.7,2.7]; r6 Gamma 2.99 fails both", f"{SPEC}:828"),
"o-psf": ("PSF-type summed likelihood is one pre-registered candidate cause", f"{SPEC}:829"),
"o-loc": ("installed gtfindsrc has no binned/edisp interface; contour extents only", f"{R2R}:148-152,250-251"),
"o-triplet": ("D42 open; engine cap 100 s", f"{SPEC}:874 ; {ENG}/products.py:25 ; {ENG}/rubinlat_orcus.py:64"),
"o-flash": ("FLASH mock-tested only; not run on a real GRB", f"{R2R}:114-116"),
"o-coinc": ("no GCN dateobs fell in either optical bracket; membership step not exercised live", f"{MA}/FINDINGS_phase2_live_2026-10-24.md:4-10"),
"o-clocks": ("TDE D50; IIn peak-30 d vs t_fd; LFBOT and nova need t_peak", f"{ASK}:41-56 ; {ENG}/r5_policy.py:22-26"),
"o-r3": ("DESIGNED 6/11; UNSOURCED 5; r2 windows baseline until injection validation", f"{R3N}:1-17"),
"o-svom": ("SVOM notice parsing unvalidated against real notices", f"{ASK}:58-64"),
"o-ebl": ("EBL label and 4/decade bins not found in engine; corrected energy flux deferred",
          f"{ENG}/products.py:24 ; {MA}/BRIEF_phase3_round14.md:40-44,88"),
"o-sun": ("25 deg cut never measured; needs independent fields or seasons; solar template deferred",
          f"{R3R}:1099,1626,1631 ; {MEM}/rubinlat-pi-rulings.md:100-111"),
"o-moon": ("Moon flag to be revisited with a field near the ecliptic", f"{MEM}/rubinlat-pi-rulings.md:113"),
"o-final": ("native FINAL coverage unverified (GRB archive ends at 1 d)", f"{ASK}:103-106"),
"o-orcus": ("write-ACL token and admin registration needed", f"{SPEC}:925-927 ; {MEM}/orcus-skyportal.md:19-21"),
"o-trials": ("no trial-calibrated detection claim", f"{R2R}:154-158 ; {ENG}/r5_render.py:84"),
"o-commit": ("rounds 6-13 uncommitted; commit plan awaits approval; no separate verifier output for round 13",
             f"{R3R}:1754,1780-1782"),
# ---------------- section 7 ----------------
"p-fermitools": ("Fermitools 2.2.0, conda build py39h5f0296b_0, Python 3.9, threeML env", f"{R0R}:7"),
"p-irf": ("evclass 128, evtype 3, irf P8R3_SOURCE_V3", f"{ENG}/profiles.py:26,56"),
"p-catalog": ("4FGL-DR4 gll_psc_v35; gll_iem_v07; iso_P8R3_SOURCE_V3_v1",
              f"{SPEC}:139 ; {ENG}/paths.py:30 ; {ENG}/prep.py:29-30"),
"p-ebl": ("Dominguez 2011 and Gilmore 2012 in Fermitools and ebltable", f"{EBL}/EBL_STUDY.md:7"),
"p-fssc": ("FSSC only; local mirror and HEASARC AWS not chosen", f"{SPEC}:1004-1006 ; {MEM}/rubinlat-pi-rulings.md:81,104"),
"p-orcus": ("Orcus API, read-only token", f"{PLAN}:14-15"),
"p-figures": ("Figures 2, 5, 6, 9 generated by scripts in this report folder; others copied unchanged",
              f"{REPORT}/scripts/fig_followup_timeline.py ; {REPORT}/scripts/fig_grb261010a_followup.py ; {REPORT}/scripts/fig_background_jump.py ; {REPORT}/scripts/fig_live_status.py"),
}


AUX = REPORT / "RubinLAT_OrcusLAT_pipeline_status_report_r1.aux"
LABELS = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", AUX.read_text())) if AUX.exists() else {}
SYMBOLS = [(r"^\circ", "°"), (r"\circ", "°"), (r"\sigma", "σ"), (r"\Gamma", "Γ"), (r"\Delta", "Δ"),
           (r"\gtrsim", "≳"), (r"\ge", "≥"), (r"\le", "≤"), (r"\times", "×"), (r"\pm", "±"),
           (r"\to", "→"), (r"\tsg", "TS_{Γ=2}"), (r"\phflux", "ph cm^-2 s^-1"), (r"\mathcal{E}", "E"),
           (r"\ln", "ln"), (r"\'i", "í")]


def strip_tex(line):
    t = line.split("%claim:")[0]
    t = re.sub(r"\\ref\{([^}]*)\}", lambda m: LABELS.get(m.group(1), "?"), t)
    for k, v in SYMBOLS:
        t = t.replace(k, v)
    t = re.sub(r"\\(textbf|textit|texttt|emph|url)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\\caption\{", "", t)
    t = re.sub(r"\\(node|draw)\[.*?\]\s*\(\w+\)\s*(at\s*\(.*?\)\s*)?\{", "", t)
    t = t.replace("\\\\", " ").replace("~", " ").replace("\\,", " ").replace("\\%", "%")
    t = re.sub(r"\\(ref|label)\{[^}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    t = t.replace("{", "").replace("}", "").replace("$", "")
    t = re.sub(r"\s+", " ", t).strip(" &;")
    return t


section = "Title page"
found, fallback = {}, {}
in_float = False
for line in TEX.read_text().splitlines():
    if re.search(r"\\begin\{(tikzpicture|figure)\}", line):
        in_float = True
    if re.search(r"\\end\{(tikzpicture|figure)\}", line):
        in_float = False
    m = re.match(r"\\(sub)?section\{(.+?)\}", line.strip())
    if m:
        section = m.group(2) if not m.group(1) else f"{section.split(' / ')[0]} / {m.group(2)}"
    m = re.search(r"%claim:([\w,\-]+)", line)
    if m:
        for cid in m.group(1).split(","):
            # Prefer the sentence in running text or tables over a figure node or caption.
            target = fallback if (in_float or "\\caption{" in line) else found
            target.setdefault(cid, (section, strip_tex(line)))
for cid, v in fallback.items():
    found.setdefault(cid, v)

# ---------------------------------------------------------------------------------------------
# Finalization 2026-10-27: corrections from the independent number check (stamp/stamp.json) and the
# independent figure/presentation review (review/REVIEW.md). Each corrected value was confirmed by the
# finalizer in the cited source. FIN = byte copy of the live ledger (sha256 d6e625317c760b18...d28d2c8),
# opened read-only (mode=ro, immutable=1).
# ---------------------------------------------------------------------------------------------
FIN = f"{SCR}/final"
LEDGER = f"{FIN}/ledger_copy.sqlite3"
C.update({
# --- the 9 FAILs of the number check, corrected to the checker's re-derived values ---
"t-live-nofit": ("R5 follow-up: 0 of 1309 r5_items have attempts>0; legacy single-window table items: 11 rows with attempts>0, "
                 "state done, 11 distinct live Orcus sources, created 2026-10-23T21:54Z, completed 2026-10-24T00:04Z to 17:08Z; "
                 "none detected (max TS 9.747)",
                 f"{LEDGER} tables r5_items (attempts), items (attempts, state, created_at, updated_at, result.likelihood) ; "
                 f"{MEM}/rubinlat_project.md:44-46 ; {LIVE}/schedule_stdout.txt:12-15 (legacy done 11)"),
"t-fssc-watch": ("13/13 probes on 2026-10-27, 15:57:20Z to 21:58:57Z, outcome tls_error rc=10", f"{MA}/fssc_watch.log:1-13"),
"a-gcn": ("cut tests the reported error radius <= 1 deg only; trigger_streams GBM/Swift/SVOM -> F1 GRB, WXT -> F2 FXT; "
          "19 active F1 events, of which 3 carry only trigger_streams ['GBM'] / streams ['Fermi'] "
          "(gcn:183 1.0 deg, gcn:233 0.05 deg, gcn:293 1.0 deg); the plan put GBM-only localizations out of scope",
          f"{ENG}/r5_policy.py:71-79 ; {LEDGER} tables r5_events (status ACTIVE), r5_items.payload.meta (streams, trigger_streams, "
          f"error_radius_deg), r5_snapshots.raw localizations ; {PLAN}:18-19"),
"a-tab-slsn": ("F4 SLSN: magnetar nebula / Bethe-Heitler opacity; GeV kinetics UNSOURCED (PARAMETRIC ONLY); 31536000 s = 365 d; 40",
               f"{R3N}:1,8,17,140 ; {ENG}/r5_policy.py:21"),
"a-tab-tde": ("F7 TDE: jet IC / hadronic outflow; GeV kinetics UNSOURCED; 11232000 s = 130 d (held, pending D50); 38",
              f"{R3N}:11,17,152 ; {ENG}/r5_policy.py:24,134-142"),
"a-tab-lfbot": ("F8 LFBOT: jet / magnetar nebula / IC; GeV kinetics UNSOURCED; 69811200 s = 808 d (held, missing clock); 43",
                f"{R3N}:12,17,156 ; {ENG}/r5_policy.py:25,134-142"),
"a-tab-pending": ("CLASS_TABLE pending keys: TDE (D50), LFBOT (missing peak/label clock), nova (missing t_peak); anchor_for() adds "
                  "the pending key to the holds and the default policy 'hold' makes it a hard hold, so these classes are not scheduled; "
                  "stop times and counts are the planned values",
                  f"{ENG}/r5_policy.py:14,24-26,133-142 ; {WA}/ASK_PI_phase3.md:41-45,52-56"),
"b-audit-p2": ("verification_final.json errors = [] (0 errors); produced by verify_phase2.py, written by the Phase 2 builder (listed "
               "among its audit helpers) and importing engine.product_validate; a separate live check reproduced the AT 2026nlu "
               "summary (TS_g2 3.510598, UL95 profile 6.090312e-9) to every printed digit",
               f"{WA}/verification_final.json key errors ; {R2R}:35-41,202 ; {WA}/verify_phase2.py:1,19 ; "
               f"{MA}/FINDINGS_phase2_live_2026-10-24.md:11-13"),
"d-reg-cause": ("engine: single binned component; paper: summed likelihood with 4 components = PSF1, PSF2, PSF3 at 0.1-1 GeV "
                "(zmax 90) plus one all-event-type component above 1 GeV (zmax 105); candidate cause to test",
                f"{SNT}:60-64,226 ; {MA}/regress_sn2017egm_r6_isoedisp.log:156"),
# --- the UNVERIFIABLE claim, qualified ---
"a-orcus-content": ("~22.8k saved sources; broker streams listed: ALeRCE, ANTARES, BOOM, Fink, Fink LSST, Lasair LSST, Lasair ZTF "
                    "(the source says '8 brokers' but lists 7 names, so the report gives no count); 280 GCN events (2026-10-23)",
                    f"{MEM}/orcus-skyportal.md:15-18"),
# --- wording revised after the independent review (values re-verified) ---
"t-notvalidated": ("SHORT > 1300 s NOT_VALIDATED (GRB-r3 has no 4FGL field sources); MEDIUM and LONG NOT_VALIDATED",
                   f"{ENG}/r5_policy.py:111-119"),
"a-eric": ("Eric Burns 2026-06-29: 'penalty trials are enormous, so targeted searches may be interesting' (paraphrased in the report "
           "and marked private communication; his consent to be quoted is not on file)", f"{PLAN}:31-32"),
"a-held": ("held: CHIME FRBs, unclassified sources, NO_BRACKET optical, IceCube/AMON; also missing T0 and T0 conflict",
           f"{SPEC}:1018-1024 ; {ENG}/r5_policy.py:139-141 ; {LIVE}/summary.json key ledger.held ; "
           f"{LEDGER} r5_events held_config 'unmapped stream' = CHIME 105 + AMON 5"),
"a-tab-orphan": ("F3: external-shock afterglow, UNSOURCED; 1000000 s = 11.574 d (printed 11.6 d); 28", f"{R3N}:7 ; {ENG}/r5_policy.py:20"),
"w-cycle": ("--interval default 600 s; --max-cycle-seconds default 1800 s; poll and claim deadlines are min(interval, "
            "max_cycle_seconds), i.e. 600 s at defaults", f"{ENG}/rubinlat_orcus.py:35,38 ; {ENG}/r5_daemon.py:295,308"),
"w-cost": ("GRB/FXT ladder to 864000 s: 27 checkpoints; cumulative windows 19 SHORT + 8 MEDIUM, bins 27 SHORT -> 46 SHORT + 8 MEDIUM "
           "fits + 27 IMAGE; measured SHORT 117.997 s, MEDIUM 328.113 s, IMAGE 1.470 s -> 8092.48 s = 2.248 h; 86400/8092.48 = "
           "10.68 events per day (Fermitools runs under one lock)",
           f"{FIN}/scripts/grb_cost_final.py (replicates {ENG}/r5_policy.py:30-38,101-103,160-170,217-219) ; "
           f"{LIVE}/schedule_stdout.txt:24-31 key cost_model ; {SCR}/review/scripts/grb_cost.py (independent reviewer, same result)"),
"b-client": ("GET-only, redirects disabled, 900 s detail cache (cache_ttl=0 in the R5 follow-up service), at most 4 detail workers",
             f"{R1R}:43-52 ; {ENG}/pipeline_config.py:15-16 ; {ENG}/r5_daemon.py:233,275,283"),
"b-supervisor": ("failure_category: INFRA (retry), ENV/CONFIG (held_config, never sent to the agent), CODE (repair agent); science "
                 "outcomes stored as results; verified patches merged automatically (AUTO_APPROVE True)",
                 f"{ENG}/supervisor.py:18-28,45-54 ; {ENG}/pipeline_config.py:9 ; {ENG}/autofix.py:179,314-330"),
"b-verify": ("rounds 2-8 verified by a Claude workflow, rounds 9-12 by separate codex verifier sessions (several sessions)",
             C["b-verify"][1]),
"b-verify-fixed": ("blocking findings (so labelled in rounds 9-12) fixed in the next round; round-13 fixes self-reported, not separately checked",
                   f"{R3R}:1449,1644,1694,1760-1762 ; {R3R}:1754"),
"d-fig-sn": ("panel (a) redrawn from POSITION r3 tsmap.fits (51x51, 0.1 deg) without the diagnostic note; contours at peak-2.30 "
             "(orange, 68%) and peak-4.61 (white, 90%), 2 dof; orange x = best_ra, best_dec; R68/R90 0.141421284438374/"
             "0.22360668422584534 deg, not gtfindsrc; dropout pixels refit with multistart (remaining_dropouts 0); the isolated "
             "low-TS pixels have dropout_mask = 0; LC reference t0_met 517190405 = MJD 57896.0 = discovery (the paper's T0); "
             "LC 3 bins Gamma=2; SED 6 bands 2/decade",
             f"{PROD}/SN2017egm/POSITION/POSITION.json keys numbers.peak_TS, best_ra, best_dec, R68_contour_deg, R90_contour_deg, "
             f"remaining_dropouts, files ; {PROD}/SN2017egm/POSITION/revisions/r3/dropout_mask.fits ; {ENG}/product_render.py:46-77 ; "
             f"{REPORT}/scripts/fig_sn2017egm_position.py ; {PROD}/SN2017egm/LIGHTCURVE/LIGHTCURVE.json key event.t0_met ; {SNT}:38-40"),
"d-long-replay": ("round-2 replay: all 32 SHORT fits passed QC; all 8 SN-field cumulative fits of 2-10 d (>1e5 s) made with the "
                  "free-nuisance SN-r3 recipe (now LONG) failed QC", f"{WA}/ASK_PI_phase3.md:108-113 ; {SPEC}:1026-1034"),
"d-fig-resid": ("redrawn from the independent check's stored maps; reference 6-16 Apr; late 20-30 Jun; stack of 11 late windows "
                "(sun_min_deg < 100), no independent-trials significance; 1 deg pixels (0.1 deg STG rebinned 10x10); Sun arrows only "
                "for the two single windows",
                f"{REPORT}/scripts/fig_spatial_residuals.py ; {V9}/outputs/spatial_maps.npz ; {V9}/outputs/source_geometry.json ; "
                f"{V9}/scripts/spatial.py (plot block) ; {V9}/outputs/DETAILS.md:13"),
"d-nw-setup": ("864000 s windows; target 4FGL J1239.5+0443 (189.885406494141, 4.72840023040771), ASSOC1 MG1 J123931+0443",
               f"{R3R}:1176,1488 ; {RL}/RubinLAT_data/catalogs/gll_psc_v35.fit row 3348"),
"d-ebl-stat": ("SHORT Prefactor (normalization) error 6.8136%; MEDIUM photon-flux error 7.2139%",
               f"{EBL}/outputs/METHODS.md:44 ; {EBL}/EBL_STUDY.md:29"),
"d-fig-ebl": ("redrawn from the study's stored outputs; merge to >= 3 predicted counts; background frozen; Gamma fixed; 3C 273 window "
              "25 Jun - 5 Jul 2026; z=0.158 adopted from the study brief, not checked; Bayesian 95% UL; N = photons >= 10 GeV within "
              "1 deg (high_energy_counts['10000.0']['within_1deg'])",
              f"{REPORT}/scripts/fig_ebl_spectra.py ; {EBL}/scripts/plot_results.py ; {EBL}/scripts/likelihood_study.py:134 ; "
              f"{EBL}/outputs/METHODS.md:7,54,60,68 ; {EBL}/EBL_STUDY.md:33"),
"l-backlog": ("SHORT 117.99746390791937 s, MEDIUM 328.1126448300769 s, LONG 345.08601156250006 s, IMAGE 1.4703597062105722 s per "
              "checkpoint; backlog 109.21473039558241 lane-hours (109.2); excludes optional deep products, transfers and future refits",
              C["l-backlog"][1] + f" ; {ENG}/r5_policy.py:217-219"),
"l-noattempt": ("R5: attempts>0 on 0 of 1309 r5_items; legacy single-window items: 11 done with attempts>0",
                f"{LEDGER} tables r5_items, items ; {SCR}/followup/ledger_counts.json key attempts_nonzero"),
"l-probe-result": ("13/13 probes 15:57:20Z to 21:58:57Z tls_error", f"{MA}/fssc_watch.log:1-13"),
"o-long": ("LONG NOT_VALIDATED: SN 2017egm Gamma 2.99 vs criterion upper edge 2.6; all 8 SN-field 2-10 d cumulative fits with the "
           "free-nuisance settings failed QC", f"{SPEC}:8 ; {WA}/ASK_PI_phase3.md:108-113 ; {SPEC}:1026-1034"),
"o-psf": ("the 4-component summed likelihood (PSF1-3 below 1 GeV, all types above) is one pre-registered candidate cause",
          f"{SPEC}:829 ; {SNT}:62"),
"o-r3": ("R3 verdict 'UNSOURCED 5' of 11 rows = F2 FXT, F3 ORPH, F4 SLSN, F7 TDE, F8 LFBOT; the 11 rows are the 9 class families "
         "plus the generic designs C2 and C4", f"{R3N}:1-17"),
"o-svom": ("10 of the 19 active F1 GRBs carry trigger_streams ['SVOM'] with T0 parsed from live notices; parsed T0 not yet compared "
           "with published values", f"{LEDGER} r5_items.payload.meta (trigger_streams, t0_source) ; {WA}/ASK_PI_phase3.md:58-64"),
"p-figures": ("Figures 2, 5, 6, 9 generated by report scripts; Figures 4(a), 7, 8 redrawn by report scripts from stored outputs "
              "(no value changed); Figures 4(b)-(d) copied unchanged",
              C["p-figures"][1] + f" ; {REPORT}/scripts/fig_sn2017egm_position.py ; {REPORT}/scripts/fig_spatial_residuals.py ; "
              f"{REPORT}/scripts/fig_ebl_spectra.py"),
# --- claims added after the number check (from the independent review; verified by the finalizer) ---
"p-stamp": ("independent number check 2026-10-27: 225 claims, 215 PASS, 9 FAIL, 1 UNVERIFIABLE; the 9 FAIL sentences now carry the "
            "checker's re-derived values (each confirmed by the finalizer in the cited source) and the unverifiable broker count is "
            "replaced by a partial list -> 224 of 225 confirmed, 1 qualified",
            f"{REPORT}/stamp/stamp.json keys n_claims, n_pass, n_fail, n_unverifiable, claims[].verdict ; {REPORT}/stamp/STAMP.md"),
"w-sup-config": ("ENV/CONFIG failures (missing credential, ConfigError, missing file, permission, import error) -> held_config, "
                 "not sent to the repair agent", f"{ENG}/supervisor.py:18-28,45-49"),
"w-automerge": ("AUTO_APPROVE = True; merge only after the reproducer test fails on base and passes on the patch, the engine unit "
                "suite passes and the cached-data smoke hook passes; the agent may change only the required files, new tests and four "
                "allow-listed plumbing files (ledger.py, supervisor.py, rubinlat_orcus.py, product_render.py), with protected R5 "
                "edits refused; the patch is committed to the live repository and the service restarts when the executed code changes",
                f"{ENG}/pipeline_config.py:8-9 ; {ENG}/autofix.py:46,179,203-231,269-330 ; {ENG}/r5_daemon.py:296"),
"o-automerge": ("pipeline_config.py comment 'PI 2026-10-23: I think at first auto approve'; no decision for live running on file",
                f"{ENG}/pipeline_config.py:8-9"),
"w-carry": ("bin fitted first; if the bin outcome is no_exposure and force_cum is false, the cumulative result is carried from the last "
            "checkpoint with a measured cumulative result; force_cum at DECADE_MARKS (1e4, 1e5, 8.64e5, 1e7, 1e8 s), at t_stop, at "
            "first_trigger_tk or coincidence_trigger_tk, or on a new coincidence; rendered as 'carried from ... s'",
            f"{ENG}/r5_runner.py:216-235 ; {ENG}/r5_policy.py:13 ; {ENG}/r5_render.py:117"),
"a-tab-held-count": ("3 of the 9 Table 1 classes held: TDE (D50), LFBOT (missing peak/label clock), nova (missing t_peak)",
                     f"{ENG}/r5_policy.py:24-26,133-142"),
"d-fig-resid-4c": ("negative residual near +13 deg north: 4FGL J1224.9+2122 = 4C +21.35 (RA 186.2277, Dec 21.3814) projects to "
                   "(east -0.68, north 12.94) deg; observed/model counts within 1 deg: reference 23/63.7, late 16/85.5, stack 164/616.0",
                   f"{RL}/RubinLAT_data/catalogs/gll_psc_v35.fit row 3285 ; {REPORT}/scripts/fig_spatial_residuals.py (printed output) ; "
                   f"{V9}/outputs/spatial_maps.npz ; {REPORT}/review/REVIEW.md (M11, reviewer's identification)"),
})
FAILED = {"t-live-nofit", "t-fssc-watch", "a-gcn", "a-tab-slsn", "a-tab-tde", "a-tab-lfbot", "a-tab-pending", "b-audit-p2", "d-reg-cause"}
QUALIFIED = {"a-orcus-content"}
ADDED = {"a-tab-held-count", "p-stamp", "w-sup-config", "w-automerge", "o-automerge", "w-carry", "d-fig-resid-4c"}
REVISED = {"t-notvalidated", "a-eric", "a-reach", "a-held", "a-tab-orphan", "w-cycle", "w-cost", "b-client", "b-supervisor",
           "b-tests", "b-clone", "b-verify", "b-verify-fixed", "b-verify-13", "b-daemon", "b-probe", "b-scheduler", "d-reg-pass",
           "d-reg-sn", "d-fig-sn", "d-tab-summary", "p-status", "d-long-replay", "d-fig-resid", "d-nw-setup", "d-ebl-stat",
           "d-fig-ebl", "d-grb-1000", "l-backlog", "l-noattempt", "l-probe", "l-probe-result", "l-rehearse", "l-approval",
           "l-events", "o-fssc", "o-long", "o-gate", "o-psf", "o-r3", "o-svom", "o-commit", "p-figures", "w-noview-rule"}


def check_status(cid):
    if cid in FAILED:
        return "CORRECTED: was FAIL in the independent number check; sentence now carries the checker's re-derived value, confirmed by the finalizer in the cited source"
    if cid in QUALIFIED:
        return "QUALIFIED: UNVERIFIABLE in the independent number check (source inconsistent); count removed, partial list given"
    if cid in ADDED:
        return "ADDED after the independent number check, from the independent review; verified by the finalizer against the cited source; not among the 225 stamped claims"
    if cid in REVISED:
        return "PASS in the independent number check; wording revised after the independent review, value re-verified by the finalizer"
    return "PASS in the independent number check (2026-10-27)"


missing = [c for c in found if c not in C]
unused = [c for c in C if c not in found]
assert not missing, f"tags without source: {missing}"
assert not unused, f"sources without tag: {unused}"

claims = [dict(id=cid, section=found[cid][0], sentence=found[cid][1], value=C[cid][0], source=C[cid][1],
               check=check_status(cid))
          for cid in found]
OUT.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n")
print(f"{len(claims)} claims written to {OUT}")
