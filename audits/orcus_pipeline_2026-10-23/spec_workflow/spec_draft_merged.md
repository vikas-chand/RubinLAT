# Orcus → Fermi-LAT pipeline: merged specification (2026-10-23)

> **How this was merged.** Three designer drafts went into this spec: SCI (science first), OPS (operations first) and RIG (statistics and provenance). So did five reader reports: INV (engine inventory), LIT (literature by class), INH (in-house protocols), PROV (provenance) and TBR (Two_Breaks harness). Citations are carried over from those documents. A tag such as [LIT §5] marks a claim whose only source is a reader report.
>
> **What I re-read myself:**
> - PLAN in full.
> - TGT:85-135 and 170-240.
> - CMP:15-60, 70-95 and 115-194.
> - NP:8-11 and FXT:162-170, 228.
> - `rubinlat_search.py:114, 152-154, 194, 266`, `connector.py:76-78` and `fgl_xml.py:77-78`.
> - TB `AgentArchitecture.md:143` and `queue_gates.py:33`.
> - The `def` lines of every module that this spec names as reusable.
>
> **Two citations corrected on re-reading.** `eflux_conv(2)` is at NP:10, not NP:9. The FXT selection is at FXT:166-170, not FXT:162-164.
>
> **Literature.** I read none myself. Each arXiv citation keeps the reader's basis: FT means pdftotext full text, AB means abstract only.
>
> **Labels.**
> - **(computed)** means I did the arithmetic in this session with scipy or astropy. No Fermitools were run.
> - **DESIGN** means a choice this spec makes.
> - **UNKNOWN** means not established.
> - **RESOLVED** marks a conflict between drafts, with the choice and the reason.

| key | path |
|---|---|
| RL; engine files cited bare (`prep.py:88`) | /Users/salim/Desktop/Projects/RubinLAT/ ; RL/engine/ |
| PLAN, TGT, PB | RL/notes/orcus_LAT_pipeline_plan_2026-10-23.md ; RL/notes/sn2017egm_regression_target.md (SCI's "SNT") ; RL/PROJECT_BRIEF.md |
| B0, B1 | RL/audits/orcus_pipeline_2026-10-23/BRIEF_phase0_iso_edisp.md, BRIEF_phase1_orcus_supervisor.md |
| KL, MAN | RL/audits/M1b_engine/run4/KNOWN_LIMITS.md, MANIFEST.md |
| LOG-GRB, LOG-SN, LOG-REP | RL/RubinLAT_data/runs/GRB090902B_r5/regress.log ; SN2017egm_W2_r5/regress.log ; _replay_AT2026qhy/replay.log |
| FETCH-SN, FETCH-REP | RL/RubinLAT_data/fetch/SN2017egm_W2_v2/ ; fetch/DIA170587117705494629_sn_804161276_807167094/ |
| CMP ; TXT/<arXiv> | /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/lat_compare_report.md ; same scratchpad, txt/<arXiv>.txt |
| FB and children | /Users/salim/Desktop/Projects/FBOTs_LAT/. SKILL = SKILL_lat_transient_search.md; CAT = notes/FXT_LESSONS_BUG_CATALOGUE.md (entries B-nn); PROT = notes/AUDIT_AND_WRITING_PROTOCOL.md; FCL = CLAUDE.md; PS = proper_stacking/; TA = triplet_analysis/; DD = lfbot_deepdive/; NP = NUMBERS_PROVENANCE.md; WEEKLY = cluster/make_cones_from_weekly.py |
| FXT ; FBM | /Users/salim/Desktop/Projects/FXTs/FXT_LAT_draft/FXT_ms_canonical.tex ; FB/paper/FBOT_ms_v7.tex |
| G ; TB ; APR | /Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/ ; /Users/salim/Desktop/Projects/SingleRest/Two_Breaks/ ; /Users/salim/Desktop/Projects/GRB260924A/sweep106/APPROVALS.json |
| LS ; MEM | /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py ; /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/ |

---

## 1. Analysis menu

**Admission rule (DESIGN, from SCI).** Every alert gets the cheap tier, because the PI asked for every alert (PLAN:4-7). A class gets the full tier only when two things hold:
- a published model or detection puts GeV emission inside the window;
- the LAT can reach the class at its typical distance.

For classes with no GeV prior, the cheap tier is a census and a null sample, not a search.

**Reach (computed).** Inputs: F = 1e-8 ph cm⁻² s⁻¹ at Γ = 2 over 0.1–100 GeV, and eflux_conv(2) = 1.1077e-3 erg/ph (NP:10). This flux is close to the SN 2023ixf 31-day upper limit of 1.1e-8 (TXT/2404.10487:854).

| distance | 7 Mpc | 10 Mpc | 40 Mpc | 135 Mpc | 200 Mpc | 1 Gpc |
|---|---|---|---|---|---|---|
| L (erg s⁻¹) | 6.5e40 | 1.3e41 | 2.1e42 | 2.4e43 | 5.3e43 | 1.3e45 |

**Published benchmarks:**
- SN 2023ixf: L < 8.4e40–4.8e41 erg/s at 6.85 Mpc (TXT/2404.10487:207-208).
- 13-LFBOT stack: L < 4.1e42 erg/s (FBM:79-81).
- Novae: 2.6–8.6e35 erg/s at 2.7–4.5 kpc (TXT/1408.0735:315-328).

**Rules (RIG, DESIGN):**
- **M1:** each analysis has exactly one decision statistic. Every other number is characterization.
- **M2:** an analysis goes live only after its §7 rows pass under the same profile release.
- **M3:** the live recipe is the recipe that was reproduced.

| id | trigger classes | window(s) (§3) | method | products (§2) | tier |
|---|---|---|---|---|---|
| C0 CTX | Every admitted Orcus source. Every GCN event with error ≤ 1° (PLAN:18-19). | Bracket [t_ln, t_fd]; error circle | Cross-match 4FGL-DR4 within 1°. Find GRBs and GCNs in the bracket with error-circle overlap (method of TXT/2201.12366:440-450). Check LAT GCN circulars and Sun/Moon separation (Sun first in `.separation()`, CAT B-39). Check that label, z and M_peak are consistent. | P1, P2 | cheap |
| C1 VIS | Every C0 object | Every registered window, plus controls | Census from FT2 only: GTI `(DATA_QUAL>0)&&(LAT_CONFIG==1)` (`prep.py:128-129`), θ, zenith, livetime, and seed exposure from shared daily maps. Emits WAITING_DATA and NO_EXPOSURE as states (PB:71-73; CAT B-01, B-15). | P3, P4, P5 | cheap |
| C2 APH | Every object with exposure > 0 in the window | Generic L ladder, the family's class windows, and the gap bracket | On/off aperture photometry in PSF95(E, θ) (G/lat/photons.py:8-20). Off-source: same aperture at off-times. Conditional-binomial p. | P6 | cheap |
| C3 TRIP | Every object with exposure. Mandatory for GCN events, orphan candidates and nearby CCSNe. | First 14 d after t_ref (TXT/2404.10487:296-298); gap bracket; class span capped at 1 yr (SKILL:741); GCN [T0−1 d, T0+1 d] (PB:62) | Minimum dead-time-corrected Δt of 3 photons within 1°. Significance comes only from the same-position control and the random-sky null. Erlang-2 is labelled indicative (SKILL:736-772). | P7 | cheap |
| C4 GAP | Afterglow/orphan candidates. Ic-BL with explosion bracket ≤ 1 d [LIT §6]. | Sub-windows Δ ∈ {10, 1e2, 1e3, 1e4 s, full bracket}, stepped by Δ/2 inside [t_ln, t_fd] | C2 statistic in each sub-window. The scan maximum is calibrated on off-time brackets at the same position (DESIGN; there is no published LAT convention, LIT §2). | P8 | cheap |
| F1 GRB | GCN GRBs (Swift; EP-WXT with a GRB) with error ≤ 1°. A GRB that C0 matches to an orphan candidate (one trial). | T0+[0,10], [0,100], [0,500], [0,4000], [0,1e4] s (TXT/1906.11403:564-566), plus [1e4, 1e5] s (the 2FLGC span runs to +100 ks, TXT/1906.11403:426-429). Mirrored pre-T0 controls. | SHORT unbinned profile (§2.2) | P9–P12, P18; deep P13–P17 | full |
| F2 FXT | EP-WXT FXTs with no GRB | Post 10, 1e2, 1e3, 1e4, 1e5 s, plus symmetric pre-trigger controls (FXT:166) | SHORT | P9–P12, P18, P21, P22 | full |
| F3 ORPH | Optical afterglow candidates; Ic-BL with bracket ≤ 1 d | C4 escalations (each one as SHORT, family ESC); [t_fd, t_fd+1e5 s] and [t_fd+1e5, t_fd+1e6 s] [LIT §2 verdict] | SHORT up to 1e5 s; LONG beyond | P9–P12 | full |
| F4 SLSN | SLSN-I admitted under D5, d_L ≤ 200 Mpc (CMP:58) | [t_disc, t_disc+365 d] at Γ = 2 (TGT:94); equal-length pre-T0 control (CMP:133). The t_BH window [t0+0.5, t0+3]·t_BH(1+z) (CMP:48) goes to the stack only. | LONG binned SN profile | P9–P12, P18, P22; deep P13, P15 (15 d), P16 | full |
| F5 IIn | Spectroscopic IIn (and Ia-CSM where labelled) ≤ 200 Mpc (D6) | [t_peak−30 d, +1 yr] (TXT/1506.01647:401-403). 3- and 6-month windows go to the stack only (TXT/1506.01647:634, 672). | LONG | P9–P12, P21 | full |
| F6 CCSN | SN II, IIb, Ib, Ic with d ≤ 10 Mpc; SNEWS Galactic SN on demand | T0+{1, 3, 5, 7, 14, 31} d (TXT/2404.10487:153-157). The first LAT-visible stretch after T0 is characterization (TXT:236-237). | SHORT for rungs ≤ 1e5 s, LONG above | P9–P12; deep P15 (1, 3 and 7 d bins, TXT:215) | full |
| F7 TDE | Jetted, X-ray-loud or ν-coincident TDEs | Disjoint [0, 1e5], [1e5, 1e6], [1e6, 1e7] s (TXT/1601.02734:326-334); a 130-d block (TXT/2005.05340:1016-1022) | SHORT then LONG | P9–P12, P22 | full |
| F7s TDE-opt | Optical TDEs (FLEET label) | [T0, T0+1e7 s] (DESIGN) | LONG profile, stack only | P10, P21 | full, batch |
| F8 LFBOT | Confirmed LFBOTs, curated by hand: no classifier delivers them [LIT §0] | Post 10–1e5 s by decade, plus 1e6 and 1e7 s, plus pre-trigger controls (FBM:263-268). Late window [t+202 d, t+808 d] (DESIGN: 0.5–2 × the τγγ = 1 epoch of 404 d, FB/literature/README.md:34). | SHORT/LONG | P9–P12, P21 | full |
| F9 NOVA | Galactic novae. Whether Orcus delivers them is UNKNOWN [LIT §9]. | 15-d windows in 2-d steps over ±20 d of the optical peak (21 starts, computed). Off-time regions −60 to −20 d and +20 to +75 d (TXT/1710.04736:46-47, 286-307). | LONG; ECPL as characterization (TXT/2207.02921:170-178) | P9–P12, P15 (daily), P16 | full |
| F10 ESC | Any cheap-tier escalation (§4.5) that is not already in a family | The flagged window only | SHORT if ≤ 1e5 s, else LONG | P9–P12 | full |
| D1 LOC | A FINAL F window with TS_g2 ≥ 25, or CANDIDATE and above | That window | gttsmap on the model without the target; dropout repair; gtfindsrc R68/R90 (RL/code/manifests/PROFILE_GRB-r1.yaml:30-35) | P13 | deep |
| D2 SSYS | F1 windows that reached D1 (calibration domain: SOURCE-class GRBs with TS ≥ 25, LS:6-10) | That window | R_tot² = R90² + (κ90·σ_sys)² | P14 | deep |
| D3 LC/SED | CANDIDATE and above | The class baseline | The P9 recipe in each bin. Bayesian blocks only if Monte-Carlo calibrated (CAT B-51). | P15, P16 | deep |
| D4 ROB | CANDIDATE and above | The flagged window | Variant fits (P17) | P17 | deep |
| B1 STACK | FINAL members of each family | Family windows | Sum of ΔlnL profiles with pre-registered weightings (PS/stack_utils.py:77-86) | P21, P22 | batch, no Fermitools |
| B2 NULL | Each (release, analysis, window length, sky stratum, exposure bin) | The same ladder | Identical code on same-position off-time windows and on random off-source positions matched in \|b\| | P19 | batch |
| Z0 | SN Ia, UNCLASSIFIED, ML-only labels, SN II beyond 10 Mpc, AGN, label/z conflicts | Cheap ladder only | — | C0–C3 as a null sample | cheap |
| X | IceCube: consume the LAT GCNs ([LIT §11]; e.g. GCN 46004, 45941). GW: dormant, Orcus has no LVK stream [LIT §10]. GBM-only: excluded (PLAN:18-19; n_trw = 110, TXT/1906.11403:627). | IceCube: optical transients in the error region follow their own route, and C2 adds [T_ν−1 d, T_ν] and [T_ν−30 d, T_ν] (TXT/2401.06666:110-150 [LIT]) | — | P2 | cheap |

**RESOLVED (GRB vs FXT windows):** F1 uses the LTF windows plus one afterglow window, and F2 uses the FXT decade ladder. Each family uses the windows of the published work it must reproduce (PI plan item 1). OPS and RIG had one decade ladder for both.

**RESOLVED (gap search):** the likelihood never scans the bracket. Only C4 does, and its escalations go to F10. A full-likelihood scan of a 2-d bracket at 100, 1e3 and 1e4 s windows stepped by half their length is 3,832 windows × 119.76 s = 4.6e5 s, which is 5.3 days of the single Fermitools lane per alert (computed; per-window cost from LOG-GRB:3-28).

**RESOLVED (generic ladder):** the 1–365 d ladder runs in the cheap tier only. The full tier runs class windows only, because uniform windows add trials with no physics (SCI §3). OPS's T2 "L-opt + class windows" would spend 6 of 8 SLSN windows on such windows.

**RESOLVED (IIn and SLSN):** each has one individual decision window (K = 1), matching the published individual tests (TXT/1506.01647:401-403; TGT:94). Secondary windows go to stacks.
- Science and Rigor drafts had K = 3 for IIn.
- t_BH needs MOSFiT posteriors (CMP §5b), which Orcus does not supply.

## 2. Product definitions

### 2.1 Conventions for every product

| item | convention | basis |
|---|---|---|
| Decision statistic | **TS_g2**: Γ = 2 fixed, normalization ≥ 0 free, k = 1. **RESOLVED:** this applies to every family, including short GRB windows (OPS D4 wanted Γ free with 2 dof there). Reasons: one TS convention (CAT B-30), and only k = 1 reproduces LAT's 4.7σ (computed below). | TGT:94, 111; TXT/2404.10487:152-156 |
| TS | TS = 2(lnL₁ − lnL₀). The null is fitted twice and re-evaluated after the profile scan. `Ts(reoptimize=True)` is used on every path. | CAT B-18. Today the unbinned path calls `like.Ts(name)` without reoptimizing (`rubinlat_search.py:266`). |
| p and σ | p_nom = ½·P(χ²_k ≥ TS), the Chernoff half-χ² (TXT/1906.11403:613-618); z = Φ⁻¹(1 − p_nom), one-sided. This is the same formula as OPS's Φ⁻¹(1 − p/2) with p = P(χ²_k ≥ TS), so the drafts do not conflict here. | (computed): TS 25 gives 5.000σ at k = 1 and 4.626σ at k = 2; 5σ at k = 2 needs TS 28.744; LAT's TS 33 at k = 2 gives 5.396σ against the paper's "5.4σ" (TGT:121); TS 25.7 at k = 1 with ×6 Šidák gives 4.717σ against "4.7σ" (TGT:111). The "5-sigma gate" comment at `rubinlat_search.py:114` is retired. |
| Reported p | Always the calibrated p from P19/P20. p_nom is stored but never quoted alone. | §3.6 |
| Upper limit, primary | One-sided 95% profile limit: ΔlnL = 1.355 below the peak, at the first downward crossing, log-linear interpolation; Γ = 2 frozen; nuisances re-optimized at each grid point; grid logspace(−11, −3, 80) ph cm⁻² s⁻¹. The exact χ²₁ value would be 1.3528 (computed); 1.355 is kept for continuity with the FXT/FBOT archive (DESIGN). | FXT:170; PS/stack_utils.py:55-74 |
| Upper limit, secondary | Bayesian (Helene) `calc_int`, cl = 0.95, **always at Γ = 2**. This ends the mixed-Γ path (`rubinlat_search.py:343-349`; CMP §3 row 12). Its CL check must read `ul_frac`, because the check on a `cl` key is dead code (`:152-154`). | `rubinlat_search.py:117-160`; TGT:90 |
| **RESOLVED (UL)** | Profile is primary (SCI, RIG) and Bayesian is secondary (OPS had Bayesian primary). Reasons: profiles can be stacked and match the FXT/FBOT archive; Bayesian is kept for comparisons with LAT Collaboration papers. | — |
| Zero-count UL | 2.9957/E_int (= −ln 0.05), with E_int from exact power-law quadrature. A stack mixing zero-count and other members uses 1.355; this discontinuity is declared. | PS/stack_utils.py:21-30; fill_zero_events.py:99-127; INH A4 |
| Band and units | Photon flux over 0.1–100 GeV in ph cm⁻² s⁻¹. Energy flux = F·eflux_conv(Γ), valid only at the profile's Γ; eflux_conv(2) = 1.1077e-3 erg/ph. One MeV→erg constant, 1.602176634e-6, replaces the 1.602e-3 erg/GeV at stack_utils.py:91 (relative difference 1.1e-4, INH). | NP:10; SKILL:628-629; G/lat/build_pdf_report.py:31 |
| Γ templates | Profiles are also stored at Γ = 1.5 and 2.5, for characterization only | FXT:168; fill_zero_events.py:38 |
| Background | 4FGL-DR4 with the file hashed (DR4 went through v32→v35, PROV §5.11). A source within 0.1° of the seed is **kept and flagged CONFUSED**; today it is dropped (`fgl_xml.py:77-78`). Extended sources are modelled as templates; today all are written as PointSource (`fgl_xml.py:91`). | INV §1.A |
| Time | One imported MJD→MET converter. Every time carries its scale (LSST epochs are TAI). | `fetch.py:33-51`; CAT B-50; PB:144-146; `connector.py:63-69` |
| Status vocabulary | ok, ok_zero_counts, no_exposure, waiting_data, deferred_capacity, fit_failed, error. Coverage and convergence are separate flags. | CAT B-15, B-01 |
| Configuration | Parameters are read only from the content-hashed profile release. The YAML manifests are retired because they contradict `profiles.py`: zmax 90 vs 100, profile vs Bayesian UL, 4FGL radius 20° vs 15° (PROV §1). Today most keys are literals in the code (INV §1.12). | M3 |
| Cosmology | astropy Planck18 (H0 = 67.66, Ωm = 0.30966, computed), stamped on every luminosity | D20 |

### 2.2 The two likelihood profiles

| setting | SHORT (unbinned; windows ≤ 1e5 s) | LONG (binned; windows > 1e5 s) |
|---|---|---|
| events | SOURCE, evclass 128, evtype 3, P8R3_SOURCE_V3 (`prep.py:121-124`) | same (`profiles.py:56`) |
| energy, ROI | 0.1–100 GeV; 12° (`prep.py:121-124`; 2FLGC also uses 12°, TXT/1906.11403:426-429) | 0.1–100 GeV; 15° cone; CCUBE 200×200 at 0.05°, STG projection, 24 bins (8 per decade) (`profiles.py:55, 58`; `prep.py:214-218`) |
| zmax; GTI | 105 (`prep.py:121-124`); roicut yes (`prep.py:128-129`) | 100 (`profiles.py:55`); roicut no (`profiles.py:57`) |
| livetime | gtltcube per window, dcostheta 0.025, **binsz 0.25** (FCL:77-85; the engine uses 1, `prep.py:140-141`) | Summed shared daily cubes (P4), gated by canary equality (DESIGN) |
| exposure | gtexpmap: srcrad roi+10, 120×120, 20 energies; gtdiffrsp (`prep.py:151-161`) | gtexpcube2 700×700 with edisp_bins −2 (`prep.py:224-228`) |
| model | Target PowerLaw2. Galactic and isotropic norms fixed at 1. **4FGL-DR4 field sources added, frozen** (precedent: GRB 261010A W3/W4, G/lat/analyze.py:33-68). If 9 ≤ TS_g2 < 25, refit with the diffuse norms free and report both (G/lat/analyze.py:115-122). | Target at Γ = 2. Galactic, isotropic and 4FGL norms within 3° free (TGT:228; `profiles.py:62`). Isotropic edisp placement per phase 0 (B0; `prep.py:88`). |
| engine function | `seeded_likelihood` (`rubinlat_search.py:252-304`) with the P9 fixes | `seeded_binned_likelihood` (`:309-366`) with the P9 fixes |

**RESOLVED (event class):** live runs use SOURCE class for every family. TRANSIENT020E/010E (SCI's 2FLGC analogue) appears only as a D4 cross-check and in validation row 1. The reason is that σ_sys is calibrated on SOURCE-class gtfindsrc positions (LS:6-10), and applying it to TRANSIENT radii is an open referee issue (MEM/paper_status.md:27-28).

**RESOLVED (diffuse in short windows):** norms are fixed at 1, with a free-norm sensitivity rerun; this code exists in G. RIG's off-window anchor waits until it is built (KL:115-118). Freeing the norms moved the GRB 090902B TS by 42% (KL:98-104), so both values are reported.

**RESOLVED (SHORT ROI and zmax):** one SHORT profile with the engine's 12° ROI and zmax 105, not FXT's 10° and 100. The FXT rows in §7 therefore carry a ΔTS ≤ 3 tolerance (OPS).

### 2.3 Products

| id | definition | recipe | units | QC gate | code (existing function, or NEW) |
|---|---|---|---|---|---|
| P0 ORCUS_SNAPSHOT | Canonical JSON of the consumed fields, plus its sha256 | GET `/api/sources/<id>` and `/photometry` (B1:16-23). Fields: ra, dec, redshift, redshift_origin, tns_name, classifications[{classification, probability, ml, author_name, created_at}], photometry {mjd, mag, limiting_mag, filter, instrument}. Incremental `saved_after` polls (B1:31) plus a weekly full resync. | deg; MJD | Schema-valid. Field diff against the previous snapshot. The token never appears in any record (B1:14-15). | NEW. `connector.resolve` has no Orcus client (`connector.py:263-265`). |
| P1 TRIGGER_FACTS | Seed, t_fd, t_ln, t_ref per family, the admitting classification row, z, z_origin, M_peak, conflict flags | Deterministic, content-hashed deriver. t_fd = earliest row with non-null mag. t_ln = latest null-mag row before t_fd with limiting_mag ≥ mag(t_fd) (DESIGN). Seed = newest finite position (`connector.py:129-134`), rounded to 0.001°. Time scale per instrument. Orcus `t0` is null (B1:20-21). | deg; MJD with scale; MET s | t_ln < t_fd, else NO_BRACKET. MET round trip (CAT B-03). Default is UNCLASSIFIED, never "sn" (`connector.py:78`; CAT B-08). Luminosity only with a spectroscopic redshift_origin (CAT B-10). Conflicts are recorded, never resolved silently. | NEW deriver. Replaces the t0 rule at `connector.py:123-124`; reuses `fetch.mjd_to_met`. |
| P2 CONTEXT | 4FGL-DR4 within 1° (separation, class, variability); GRBs/GCNs in the bracket; LAT GCN result; Sun/Moon separation per window; M_peak | TXT/2201.12366:440-450 method. Sun first in `.separation()` (B-39). M_peak = m_peak − DM(z, Planck18). | deg; mag | A conflict raises a flag, never an edit | NEW |
| P3 DATA_SNAPSHOT | The FT1/FT2 files of a window. Per file: sha256, bytes, a digest of the EVENTS and GTI data blocks, PROC_VER, PASS_VER, CREATOR, DATE. FT1/FT2 horizons. | Mirror snapshot (mirror.py:55-68; horizons :129-139) or a server query. **All** spacecraft files, not `sc_urls[0]` (`fetch.py:121`). Cache keyed by query parameters plus horizon; today any "ok" manifest is reused (`fetch.py:97-101`). | MET | FT2 gaps vs FT1 GTIs (G/lat/audit_data.py:89; CAT B-51). EVENT_CLASS bits decoded (audit_data.py:44-51). FITS checksums (:33-34). The digest excludes volatile header cards such as DATE and CHECKSUM (PROV §3). | `Mirror` (RL/code/rubinlat/mirror.py:36; not imported by the engine today), a patched `fetch.py:76-133`, and a port of G/lat/audit_data.py |
| P4 SHARED_EXPOSURE (per UTC day) | All-sky livetime cube and exposure map | gtltcube with dcostheta 0.025, binsz 0.25 (FCL:77-85) and the profile's zmax. gtexpcube2 at HEALPix nside 64 in 8 log bands over 0.1–100 GeV (OPS DESIGN). Valid only for roicut = no (`profiles.py:57`; PROV §4.2). | s; cm² s | ZENMAX header equals the profile (SKILL:476-484). Summed daily cubes equal a direct gtltcube on canary windows. Seed exposure within 5% of a per-window gtexpcube2 (DESIGN, to be measured). No zero-livetime pixel inside the exposed region (D31, FCL:77-85). | NEW |
| P5 VIS_CENSUS | Per window: exposure at the seed (Γ = 2), livetime fraction, θ and zenith ranges, FT2 coverage fraction, status | E_int by exact quadrature: `fill_zero_events.exposure_at_source` (:83-96) and `exposure_integral` (:99-127). Sub-day windows are computed inside the lock; a 1300 s gtltcube took 0.25 s (LOG-GRB:13). | cm² s; fraction | The census closes: eligible = ok + ok_zero_counts + no_exposure + waiting + deferred (CAT B-24). no_exposure is not a trial (TXT/1906.11403:630-636). | NEW. `find_observable_t0` (`:421-444`) is not used because it ignores DATA_QUAL (INV §1.9). |
| P6 APERTURE | Per window and band (B1 = 0.1–1 GeV, B2 = 1–100 GeV): n_on, n_off, α = E_on/E_off, b = α·n_off; p_bin = P(X ≥ n_on given n_on+n_off and success probability α/(1+α)); F_UL95 at Γ = 2 | SOURCE class, zmax 100, PSF95(E, θ) aperture. Off-source: the same aperture over [W_start−365 d, W_start−30 d]. Bayesian known-background UL with a flat prior (OPS DESIGN). | counts; p; ph cm⁻² s⁻¹ | E_off ≥ 10 E_on (DESIGN). Unit test: zero counts with b → 0 give s_UL = 2.9957. The tier stays inactive until p_bin is uniform on Z0 (KS test, threshold fixed before the run; SCI). Confusion flag from P2. | NEW. Reuses `SourcePSF` (G/lat/photons.py:8). |
| P7 TRIPLET | n_photons; best Δt₃ (dead-time-corrected, B-35) and its epoch; **all** photons (the engine keeps 50, `:527`); p_erlang (`calibrated:false`); p_ctrl; p_sky; n_indep; the ceiling | Radius 1°, 0.1–100 GeV, zmax 100, SOURCE class. (a) First triplet after t_ref. (b) Minimum Δt in the span, with p = 1 − [1−F(Δt)]^n_trip for Erlang-2 F (SKILL:736-750). Control p = (#≤obs + 1)/(N + 1) from non-overlapping, count-matched windows (TA/fbot_control_position_null.py:85-106). Scramble with NREAL 20000 (TA/fbot_scramble_conventions.py:27-28, 52-61). Random-sky null (DESIGN). | s; p | Strict window mask (B-32). Energies permuted together with times (B-33). Seeds recorded. Ceiling printed (B-36). `window_s` equals the span actually read (INV §1.6). Energy pairing (SKILL:816-824). | Replaces `triplet_search` (`:500-527`). Ports `F` (:34) and `fixed_scramble` (:52) from fbot_scramble_conventions.py, and `control_windows` (fbot_control_position_null.py:44). |
| P8 GAP_SCAN | Best (t_s, Δ), the scan maximum, p_scan | The P6 statistic per sub-window over the C4 grid. p_scan comes from the same scan on off-time brackets at the same position and on off-source brackets. | s; p | Exposure > 0 in the bracket. DATA_QUAL respected. Scan grid fixed in the P23 plan. | NEW |
| P9 LIKE_WINDOW | TS_g2 with σ; F̂ ± err in photon and energy flux; UL95 profile and Bayesian at Γ = 2; npred; fit-QC block; status | §2.2 profile, with these fixes: (i) 4FGL sources in the SHORT model; (ii) `Ts(reoptimize=True)` (`:266`); (iii) UL always at Γ = 2; (iv) `energyFlux` (today False, `:278`); (v) CL check reads `ul_frac` (`:152-154`); (vi) fit QC enforced in the verdict (ignored today, `:595-604`); (vii) npred from the Γ = 2 fit (`:267` vs `:291`); (viii) bound tolerance from the profile's 1e-3, not the 1e-2 clamp (`:194`); (ix) `target_norm_lower_exempt` set on the LONG path (`:334, :346`) | TS; ph cm⁻² s⁻¹; erg cm⁻² s⁻¹ | fit_status 0. Covariance present. No nuisance parameter at a bound; the target norm at 0 is exempt on the UL path (PB:128-131). Free-parameter count asserted (SKILL:307-309; B-17). Diffuse sources matched by exact name (SKILL:494-509). ZENMAX in the ltcube. CONFUSED flag. Sun separation. Enforced on **every** alert; today only the regression drivers enforce it (INV §1.4). | `seeded_likelihood`, `seeded_binned_likelihood`, `_fit_with_status` (`:166-247`), `_upper_limit_95` (`:117-160`) |
| P10 LIKE_PROFILE | ΔlnL(F) at Γ = 2 (also at Γ = 1.5 and 2.5) on logspace(−11, −3, 80) | FBOT A1 recipe: null optimized twice (FBOT_likelihood_windows.py:311-312) and re-evaluated after the scan (:335-336). Zero-count windows use the analytic ΔlnL = −F·E_int. | ΔlnL | The profile's TS agrees with P9 TS_g2 within 0.1 (OPS DESIGN). The profile is referenced to the first grid point (stack_utils.py:10-11, 50-52), so a mismatch is flagged. NO_CROSSING sentinel (PS/FBOT_stack.py:196-200). | NEW in the engine. Ports `analyze_event` (FBOT_likelihood_windows.py:213), `ul95` (stack_utils.py:55) and `ts_max` (:50). |
| P11 FREE_INDEX | TS_free (k = 2), Γ ± σ, N0 at 1 GeV. ECPL and TS_curve for novae (TXT/2207.02921:170-178). | P9 recipe with Γ free in [1, 5]. Runs only when TS_g2 ≥ 9 (DESIGN). | — | Γ not at a bound. Never used for a decision (M1). | Refactor of `seeded_binned_likelihood :343-349`, which today triggers at TS ≥ 10 |
| P12 PHOTONS | Photons with p > 0.9 (t, E, separation), N_p>0.9, E_max, the PSF95 list | gtsrcprob on the fitted model | MeV; s | Written to the report; today it is dropped (`:100-111`). A claim needs N_p>0.9 ≥ 3 (TXT/1906.11403:640-641). Fix the `--emax-gev` skip (`:573` vs `:590-591`). | `srcprob_covariates` (`:447-477`) plus new fields; G/lat/photons.py:28-35 |
| P13 LOCALIZATION | TS map, dropout mask, best position, R68/R90 | gttsmap on the model without the target, 51×51 at 0.1°, descriptive (G/lat/tsmaps.py:21-41). Dropout smoothness rule plus multi-start refits (MEM/gttsmap-silent-dropouts.md:26-35; G/lat/repair_floor35.py:36-95). gtfindsrc R68/R90. No cached-map reuse (`:400`). | deg | The map value at the seed equals the likelihood TS of the same test-source model (G/lat/tsmaps.py:48-56). R90 comes from gtfindsrc, not the pixel radius (INV §1.8). Edge flag. | `refine_position` (`:393-416`) and `_fit_r90` (`:373-390`) for the map. gtfindsrc is NEW. Ports `flagged` and `test_source` (repair_floor35.py:42, 49). |
| P14 SIGMA_SYS | σ_sys at its 16th, 50th and 84th percentiles; R_tot | `sigma_sys` (LS:39) and `r90_corrected` (LS:74); κ90 = √(−2 ln 0.1) (LS:18) | deg | F1 only, SOURCE class, TS ≥ 25 (LS:6-10). θ at the LAT window, not the optical epoch (INV §1.7). | `sigma_sys_region` (`:532-543`), keeping all percentiles (today only the median, `:543`) |
| P15 LIGHTCURVE | A P9 record per bin, plus the bin edges | GRB: log bins merged until each has ≥ 3 events with p > 0.9 (TXT/1906.11403:763-768). SLSN: 15 d at Γ = 2, freeing any source that reaches TS > 16 (TGT:88). Nova: daily. CCSN: 1, 3 and 7 d. UL when TS < 4 (TGT:90). | ph cm⁻² s⁻¹ | Census per bin. Bayesian blocks only with a Monte-Carlo calibration (B-51; DD/bayesian_blocks_v1.py:1-25). | NEW |
| P16 SED | A P9 record per energy band | SLSN: edges 0.10/0.37/1.39/5.18/19.31/71.97 GeV (CMP §5a step 5). Others: 2 bins per decade (TXT/2404.10487:205). | erg cm⁻² s⁻¹ | Per-bin TS reported | NEW |
| P17 ROBUSTNESS | ΔTS and ΔΓ for each variant | Variants: competing 4FGL source or blazar point source freed (PB:126-127); Galactic norm free vs fixed (KL:98-104); the top-probability photon removed (TGT:131; SN 2017egm went from TS 33 to 25); PLEC and LogParabola; PSF-type summed likelihood once built; TRANSIENT020E for windows ≤ 100 s (G/lat/analyze.py:23, 39, 48-51); Sun/Moon. | — | Verdict computed by a stated rule. The generator never contains the answer (CAT B-40). | NEW; G/lat/analyze.py `sensitivity` (:115) is the precedent |
| P18 CONTROL | A P9 record on a control window | Equal-length pre-trigger windows, at most 2 per object (OPS DESIGN). Precedents: CMP:49, 133; FXT:166. | as P9 | Never a trial; feeds P19 | Same functions as P9 |
| P19 NULL_LIBRARY | Empirical survival S(TS) per (release, analysis, window length, sky stratum, exposure bin), for single windows and for the max over the ladder | Identical code on non-overlapping same-position off-time windows and on random off-source positions matched in \|b\|. Precedents: 1140 random ROIs (TXT/1506.01647:452-458), 20000 random-sky trials (CMP:49), off-time windows (TXT/1710.04736:352-363). | p | The library's dependency-set sha equals the result's. N and the ceiling are stored. Tail values beyond the library are labelled EXTRAPOLATED (§3.6). | NEW |
| P20 POSTTRIAL | p_local, p_alert, p_family, K_eff, BH rank | §3.3 | p, z | The library ladder equals the result ladder. FINAL data only. The period is closed for p_family. | NEW |
| P21 STACK | Summed profile, TS_stack, UL95, census (eligible / stacked / no_exposure / missing), N_eff, leave-one-out | `stack` (stack_utils.py:77-86). Census `collect` (FBOT_stack.py:105-152). `in_window` gate (:81-86). A zero-count-only stack uses 2.9957/ΣE (:192-194). Weightings are pre-registered, each one a trial (CMP:135). | ph cm⁻² s⁻¹; erg s⁻¹ | n_missing = 0 (SKILL:722). One tree of record (SKILL:942-953). Pre-trigger control stack TS ≤ 0.1 (NP; PROT A8.3). | Ports of stack_utils.py and FBOT_stack.py |
| P22 LUMINOSITY | L or L_UL; L_γ/L_opt; L_γ/L_X | L = 4π d_L²·eflux·(1+z)^(Γ−2) (`lum_profile`, FBOT_stack.py:155-162). Exact only at Γ = 2 (B-37). Planck18. | erg s⁻¹ | Spectroscopic z_origin only (B-10). Cosmology stamped. No `np.interp` clamp at the grid edges (B-29). | Ports `lum_profile` and `n_eff` (:165) |
| P23 PLAN | Canonical JSON of {jobs, resolved windows, statistics, thresholds, families}, with plan_sha | A deterministic function of P1 and the profile release | — | Re-derivable from P1 to the same sha. Fetch refuses to run without a plan_sha. | NEW |
| P24 TRIALS_ROW | plan_sha, family, statistic, window, result sha, finality | One row per evaluated hypothesis | — | Append-only | NEW |
| P25 QC_VERDICT | {product_sha, check_id, verdict, utc instant, verifier} | Typed JSONL, replacing markdown-ledger parsing (TBR §4c; approval_currency.py:25-38) | — | Full instants only (TBR O5) | NEW |
| P26 REPORT | JSON (schema-versioned) plus MD/PDF, named `<object>_FermiLAT_<type>_rN` (MEM/discoverable-filenames.md:11-23) | The fields of the GRB 261010A JSON: schema, revision, supersedes, generated_utc, outcome, data_horizon, input_sha256, engine commit, trials (G/report/…_r1.json:1-101). Also the result ids it renders and its regeneration command. | — | Verdict derived, never hard-coded (counter-example: G/lat/build_pdf_report.py:159). Every printed number re-derived by a mutation-tested checker, ROUND_HALF_UP at the printed precision (PROT:64-77, 388-405). Required fields per RL/code/schemas/report.schema.json:89, 106. | Replaces `write_report` (`:616-644`) |
| P27 APPROVAL, P28 INCIDENT, P29 ACTION_EVENT | §6 | TB/dev/action_event.py `build`/`append` (:68-102); provenance_stamp.py `stamp` (:38-49) | — | §6 | Port from TB |

## 3. Timescale ladder and trials accounting

### 3.1 Ladders. Windows are cumulative from t_ref unless stated.

| family | t_ref | decision windows | K | controls (never trials) | source |
|---|---|---|---|---|---|
| Generic (cheap only) | t_fd | 1, 3, 10, 30, 100, 365 d | 6 | Off-time aperture | PLAN:27. **RESOLVED:** 365 d, not 300, so the window matches the 1-yr windows of the LAT Collaboration, Ackermann and Renault-Tinacci (RIG D6). |
| Gap (cheap) | [t_ln, t_fd] | C4 scan | 1 calibrated scan | Off-time brackets | PLAN:25-26 |
| F1 GRB | trigger | 10, 100, 500, 4000, 1e4 s; [1e4, 1e5] s | 6 (× n_trw 1.25 for arcminute triggers, giving K_eff 7.5) | Mirrored pre-T0 windows | TXT/1906.11403:564-566, 625-628 |
| F2 FXT | trigger | 10, 1e2, 1e3, 1e4, 1e5 s | 5 | Symmetric pre-trigger windows | FXT:166 |
| F3 ORPH | t_fd | [t_fd, t_fd+1e5 s], [t_fd+1e5, t_fd+1e6 s]. A matched GRB adds the F1 ladder as one trial. | 2 (+1) | — | [LIT §2] |
| F4 SLSN | discovery / t_fd | 365 d | 1 | Equal-length pre-T0 window | TGT:94; CMP:133 |
| F5 IIn | t_peak − 30 d, or t_fd if there is no peak | 1 yr | 1 | Pre-T0 window | TXT/1506.01647:401-403 |
| F6 CCSN | t_fd or an explosion estimate | 1, 3, 5, 7, 14, 31 d | 6 | Pre-T0 window | TXT/2404.10487:152-157 |
| F7 TDE | trigger / discovery | [0, 1e5], [1e5, 1e6], [1e6, 1e7] s; 130-d block | 4 | Pre-T0 window | TXT/1601.02734:326-334; TXT/2005.05340:1016-1043 |
| F8 LFBOT | t_fd | 10–1e5 s by decade; 1e6 and 1e7 s; late [202, 808] d | 8 | Pre-trigger windows | FBM:263-268; FB/literature/README.md:34 |
| F9 NOVA | optical peak | 15-d windows in 2-d steps from −20 to +20 d | 21 starts, calibrated as one scan | −60 to −20 d and +20 to +75 d | TXT/1710.04736:46-47, 286-307, 352-363 |
| F10 ESC | as flagged | The flagged cheap window | Carried from the cheap tier | — | §3.3 |
| Stacks | as the family | SLSN t_BH window; IIn 3 and 6 months; other family windows | One per (class, window, weighting) | Pre-trigger control stack | CMP:132-135; TXT/1506.01647:634, 672 |

Superphot+ has no TDE, LFBOT or nova class, so F7–F9 need another label source (TXT/2403.07975:30-33, 137-148 [LIT §0]).

### 3.2 Window rules (DESIGN)

- Windows depend only on P1, never on the wall clock. Today the SN window ends at now − 12 h (`rubinlat_run.py:85-87`).
- A no_exposure window is not a trial (TXT/1906.11403:629-636).
- The legacy [T0−300 s, T0+1000 s] window (`rubinlat_run.py:76-77`) is kept for regression only and adds no live trial.
- A change in t_ref makes a new revision of the same logical job (§6.3).

### 3.3 Trials hierarchy

| level | statistic | formula |
|---|---|---|
| Window | TS_g2 | p_local = (n_{≥TS} + 1)/(N + 1) from the P19 single-window library. Beyond the library's reach, §3.6 applies. |
| Alert × family | max over the K decision windows | p_alert from a P19 library built on **the same ladder**, which captures the correlation of nested windows. Fallback: 1 − (1 − min p_local)^K_eff, conservative for nested windows (TXT/1906.11403:629-634). |
| Alert, both statistics | likelihood and triplet | Šidák with k = 2, at claim time only |
| Family × period (class stream × calendar quarter) | the set of p_alert | CANDIDATE: Benjamini–Hochberg at q = 0.05 (TXT/1906.11403:614-639). EVIDENCE/DETECTION: Šidák 1 − (1 − p_alert)^N_family. |
| ESC family | p of the flagged window | N_family = **all** cheap window tests in the period. This is a union bound: P(any escalated window has p < x) ≤ N·x, whatever the selection. |
| Stack | each (class, window, weighting) | One trial each; Crnogorčević's 6 weightings count as 6 (CMP:135) |

**RESOLVED (primary window):** SCI's "primary window with no penalty" becomes K = 1 for SLSN and IIn. Every family follows one rule: K is pre-registered and the maximum is taken over the ladder (M1).

**RESOLVED (escalated alerts):** they can reach a claim through ESC with N = all cheap tests (OPS). RIG wanted "characterization only", but the union bound already makes the selection conservative.

**RESOLVED (accounting period):** calendar quarter per class stream, with claims made only at period close (RIG D7). SCI used a year and OPS used monthly BH; the quarter is shorter than a year, and BH needs a closed set of tests.

### 3.4 Ledger rules

- **Unit of trial:** one (object, family, window) row, registered in P23 before any data are read (PLAN:24).
- **Data revisions:** a rerun on more complete data, or a code-only revision, is the same trial. The value reported is the newest FINAL revision, **never the maximum over revisions** (PROV §3).
- **Profile releases:** a new profile release creates new trials (RIG).
- **Class changes:** new jobs are created; the old ones are kept and marked not-applicable.
- **Controls** are recorded but are never trials.
- **Significance:** only FINAL rows carry significance.

### 3.5 Thresholds (computed; TS_g2, k = 1, one-sided Šidák)

| K (within an alert) | 1 | 3 | 4 | 5 | 6 | 7.5 (F1) | 8 | 21 |
|---|---|---|---|---|---|---|---|---|
| 3σ | 9.00 | 11.02 | 11.56 | 11.97 | 12.31 | 12.73 | 12.85 | 14.66 |
| 5σ | 25.00 | 27.12 | 27.68 | 28.11 | 28.46 | 28.89 | 29.02 | 30.89 |

The K = 21 3σ value of 14.66 is close to Franckowiak's empirical TS_max > 14.5 for 3σ (TXT/1710.04736:353).

| N tests in a family-period | 1 | 10 | 1e2 | 1e3 | 1e4 | 1e5 | 1e6 |
|---|---|---|---|---|---|---|---|
| 3σ | 9.00 | 13.27 | 17.62 | 22.02 | 26.45 | 30.91 | 35.39 |
| 5σ | 25.00 | 29.45 | 33.92 | 38.41 | 42.91 | 47.42 | 51.94 |

**Design-load examples (computed; the loads are OPS DESIGN, and real rates are UNKNOWN):**
- GCN family: 75 alerts/quarter × K_eff 7.5 needs TS_g2 20.91 for 3σ and 37.29 for 5σ.
- ESC family: 300 objects/day × 8 cheap windows over a quarter is 2.19e5 tests, which needs 32.43 for 3σ and 48.96 for 5σ.

This quantifies Eric Burns' "penalty trials are enormous" (PLAN:32).

OPS's FAR table used the full χ² instead of the ½χ² of §2.1. Under §2.1, FAR 1/yr at 30 objects/day × 6 windows needs TS₂ 20.8 or TS₁ 17.4, against OPS's 22.2 / 18.7 (computed).

### 3.6 Empirical nulls, ceilings and extrapolation

**Nominal p understates the tails:**
- Ackermann: TS 14.4 has p 0.0065 against a nominal 7.39e-5, a factor of 88 (TXT/1506.01647:466-469; computed).
- Franckowiak: TS_max > 14.5 occurs at 0.13% against a nominal 7.0e-5, a factor of 19 (TXT/1710.04736:352-357; computed).
- Crnogorčević: 5 control sources with TS > 9 where 1.3 were expected (CMP §3 row 8).

**The same-position off-time null has a floor of 1/(N_indep + 1)** (SKILL:766-772). On the baseline MJD 54682–61336, which is 6654 d (computed):

| window | 1 d | 3 d | 10 d | 14 d | 30 d | 100 d | 365 d |
|---|---|---|---|---|---|---|---|
| N_indep | 6654 | 2218 | 665 | 475 | 221 | 66 | 18 |
| p floor | 1.50e-4 | 4.51e-4 | 1.50e-3 | 2.10e-3 | 4.50e-3 | 0.0149 | 0.0526 |
| z ceiling | 3.61 | 3.32 | 2.97 | 2.86 | 2.61 | 2.17 | 1.62 |

RIG (17 windows) and SCI (1/18, 1.59σ) used slightly shorter baselines.

**Rule (DESIGN):**
- Tails come from the off-source library. The same-position null is a consistency check only within its ceiling.
- p_local is empirical when the stratum has ≥ 10 exceedances.
- Otherwise p_local = min(1, R·p_nom), labelled EXTRAPOLATED. R = max(1, empirical/nominal) at the deepest library quantile that has ≥ 10 exceedances.
- DETECTION may rest on an EXTRAPOLATED p only if R was measured with library N ≥ 1000.

### 3.7 Expected false rates (computed, nominal ½χ²; a lower bound given §3.6)

| load | nominal TS_g2 ≥ 25 per year | FLAGs (p_alert < 1.35e-3) per year under the null |
|---|---|---|
| 300 alerts/day × 6 windows | 0.188 | — |
| 30 T2 objects/day | — | 14.8 |
| 100 / 300 / 1000 alerts/day (one analysis each) | 0.0105 / 0.031 / 0.105 per window-test | 49 / 148 / 493 |

The FLAG rate measured under the null is a calibration monitor (§6.6 D8).

## 4. Tiering, scheduling and data maturity

### 4.1 Tiers (DESIGN)

| tier | content | reads LAT data? | engine |
|---|---|---|---|
| T0 ingest | P0, P1, P2, P23 | no | NEW Orcus client |
| T1 cheap | C1–C4 from the local mirror plus P4. No per-alert Fermitools call for windows ≥ 1 d. | photons | numpy only, apart from the daily P4 |
| T2 full | F1–F10 and P18, in the single Fermitools lane (B1:49) | yes | §2.2 |
| T3 deep | D1–D4, on CANDIDATE and above (or TS_g2 ≥ 25) | yes | §2.3 |
| Batch | B1, B2 and the §7 reproductions, nightly at the lowest priority | yes (B2) | — |

### 4.2 Routing (DESIGN; the cuts are D5 and D6)

| route | T1 | automatic T2 |
|---|---|---|
| GCN event with error ≤ 1° (Swift, EP-WXT) | yes | F1 or F2 at P0 priority |
| SLSN-I with spectroscopic z and d_L ≤ 200 Mpc (CMP:58) | yes | F4 |
| Spectroscopic IIn ≤ 200 Mpc | yes | F5 |
| II, IIb or Ibc ≤ 10 Mpc | yes | F6 |
| Galactic nova | yes | F9 (the only class with routine detections [LIT §9]) |
| Jetted, X-ray-loud or ν TDE; confirmed LFBOT | yes | F7, F8 |
| Optical TDE | yes | F7s (stack only) |
| ML-only label, UNCLASSIFIED or a P1 conflict | yes | **no**; only through ESC |

**Unknown classes go to Z0.** Today they take the most expensive path, the 365-d SN route (`connector.py:78`; re-read: both branches return "sn"). The Sitewide group's 22.7k sources are mostly TNS AT objects (task context).

### 4.3 Measured Fermitools costs

Real seconds from `time -p` (OPS). Fit and fetch time are excluded and UNKNOWN.

| step | GRB 090902B, 1300 s (LOG-GRB) | SN 2017egm, 112 d (LOG-SN) | AT2026qhy replay, 35 d (LOG-REP) |
|---|---|---|---|
| gtselect / gtmktime | 0.08 / 0.06 | 0.90 / 0.27 | 0.61 / 0.17 |
| gtltcube | 0.25 | 136.43 | 66.30 |
| gtdiffrsp / gtexpmap | 6.33 / 113.04 | — | — |
| gtbin / gtexpcube2 | — | 0.21 / 22.39 | 0.20 / 33.84 |
| gtsrcmaps | — | 223.76 | 304.76 |
| gtsrcprob / gttsmap | 2.29 / 132.56 | — | — |
| per-window cost (computed) | 119.76 s (no TS map or srcprob) | 247.5 s with a shared ltcube | 339.6 s with a shared ltcube |

- **365-d windows:** the cost of a 365-d LONG window is UNKNOWN; none was measured.
- **Run-directory size:** an SN run directory is 521–620 MB, and `srcmaps.fits` is 80% of it (OPS, computed). A GRB run directory is 17,976 KiB.

### 4.4 Lanes and capacity (DESIGN, with computed capacities)

| lane | runs | concurrency | budget and capacity |
|---|---|---|---|
| L-ingest | Orcus poll, snapshots, plans | 1 process, ≤ 4 HTTP threads (B1:27-28) | Every 15 min. 152 sources took over 45 s in sequence (B1:27), so a full Sitewide resync takes ≥ 1.9 h sequential (OPS, computed). That is why polls are incremental. |
| L-data | Mirror sync, horizons | 1 | Current week every 3 h. Network-bound; UNKNOWN. |
| L-photon | C1–C4, B1 | 8 workers | 300 objects × 7 windows × (1 on + 10 controls) = 23,100 evaluations/day (OPS, computed) |
| L-fermi | T2, T3, P4, canaries | **one lock** (B1:49) | 86,400 s/day: 5% shared products and canaries, 1% GCN, 55% T2, 25% T3, 14% reruns. T2 is 47,520 s, split 80% targeted (38,016 s: 112–154 binned or 317 unbinned windows/day) and 20% ESC (9,504 s: 28–38 binned or 79 unbinned windows/day) (computed). GCN demand at 300 events/yr × 7 windows is 688 s/day against an 864 s budget (computed). One T3 event (25 binned runs plus a TS map) costs 6,320–8,623 s, so 2.5–3.4 deep events/day fit (computed). |
| L-agent | Autofix and reports | 1 autofix (B1:81) | ≤ 10 autofix launches/day (B1:82); ≤ 5 reports/day |

Machine (OPS, `sysctl`/`df` on 2026-10-23): 16 CPUs, 64 GiB RAM, 157 GiB free of 1.8 TiB.

### 4.5 Escalation, priorities and admission

**Escalation (DESIGN; it is a compute decision, never a significance claim).** A cheap window escalates to F10 if either holds:
- its calibrated p_bin ≤ 1.35e-3;
- its C3 p_ctrl is at its floor **and** p_sky ≤ 1.35e-3.

Escalations are ranked by p and capped at the ESC lane budget. Any overflow is set to DEFERRED_CAPACITY. The day's cheap tests are logged as the look-elsewhere context.

**RESOLVED (escalation threshold):** SCI's fixed 3σ threshold, combined with OPS's budget cap.

**Priorities (OPS):**
- **P0:** GCN SHORT at PROVISIONAL, and post-merge canaries.
- **P1:** T3 work for CANDIDATE, then FLAG.
- **P2:** targeted T2 at FINAL, then ESC.
- **P3:** reruns, ordered approved first, then candidates, then stack members.
- **P4:** backfill and P4 products.

**Admission:**
- If the predicted P2 backlog exceeds 48 h, new work becomes DEFERRED_CAPACITY. It is never dropped, because registered windows cannot be removed (CAT B-24).
- A deferral lasting 30 d becomes an ask-pi question (D15).
- T2 admissions stop when free disk falls below 50 GiB.

### 4.6 Data maturity

| state | entered when |
|---|---|
| PLANNED | P23 is registered |
| WAITING_DATA | The measured FT1 or FT2 horizon is below W_end. This replaces the 12 h constant (`rubinlat_run.py:37`) and the exit-2 path (`:79-91`). |
| PROVISIONAL | Both horizons are ≥ W_end. It can give at most a FLAG and a "watch" note. |
| FINAL | Both horizons are ≥ W_end + 72 h, **and** FT2 has been re-fetched after that point (PB:71-77). The 72 h is the FSSC specification (Cicerone Operations page, https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Introduction/Operations.html); in practice latency is 8–12 h (PB:28-30). DATA_QUAL is set retroactively (https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/bti.html). The 2026 S3DF flag-propagation fault was fixed on 2026-06-05 (https://fermi.gsfc.nasa.gov/ssc/news/2026/). |
| SUPERSEDED | A newer revision of the same logical job has reached FINAL |
| DEFERRED_CAPACITY | §4.5 |

| product | at PROVISIONAL | at FINAL |
|---|---|---|
| T1 (C1–C4) | yes | Rerun only if the window's data digest changed (D6 check) |
| F1/F2 SHORT windows | yes (P0) | Rerun only if the digest changed |
| F windows ≥ 1 d | no | One run |
| D1–D4 | CANDIDATE only | Required before any PI approval |

**RESOLVED (long windows):** they run once, at FINAL (OPS). SCI wanted monthly PROVISIONAL revisions. The cumulative rungs of each ladder already provide the interim looks, and those looks are counted trials. The cost is 72 h of delay on signals that live at +50–160 d (TGT, LAT block at MJD 57939–58051).

### 4.7 What triggers a rerun

| event | effect |
|---|---|
| New earlier detection, or a new last non-detection | t_ref moves: a new revision of every window; the same logical jobs (PB:92-95) |
| Position shift > 0.05° (D23) | New revision |
| Class label change | New logical jobs; the old ones are marked not-applicable and kept |
| Probability-only change | Snapshot only |
| z change | Report revision only; P22 recomputed |
| Data-block digest change (a new FILENAME or DATE alone does not count; https://fermi.gsfc.nasa.gov/ssc/data/analysis/DataServer_caveats.html) | New revision |
| PROC_VER change (reprocessing) | New revision |
| Code dependency-set change (§6.9) | CODE_STALE, then a rerun |
| Null-library change | P20 re-derived only |

### 4.8 Mirror and disk (OPS, computed from FETCH-SN and FETCH-REP headers)

| item | size |
|---|---|
| SOURCE-class events ≥ 100 MeV, all sky | 4.11e5–5.00e5 per day (high-latitude scaling, so probably low for the Galactic plane) |
| Raw photons | 40–49 MB/day; 14.7–17.9 GB/yr; 268–326 GB for 18.2 yr; 29–36 GB for 2 yr |
| Pruned store (40 B/row: TIME, ENERGY, RA, DEC, ZENITH_ANGLE, THETA, EVENT_TYPE, RUN_ID, EVENT_ID) | 6.0–7.3 GB/yr; 109–133 GB for the mission |
| FT2 | 0.40 MB/day; about 2.7 GB for the mission |
| P4 maps | 1.57 MB/day; 10.5 GB for the mission |
| Weekly-file content | UNKNOWN until the first download. The FSSC weekly page is archived and was last updated in 2019 (WEEKLY:22, 38; PROV §5). |

**Storage policy (D16, D17):**
- Full-mission FT2, plus a rolling 2-year raw photon mirror (content-addressed, mirror.py).
- A HEALPix-partitioned pruned store for C2–C4.
- Run directories keep results, XMLs, P10, logs and records. srcmaps, bexpmap and event copies are kept only as {sha, data digest, bytes, recipe} and are regenerated on audit.

### 4.9 Supervisor (PLAN:39-63; OPS)

| class | examples | action | agent? |
|---|---|---|---|
| INFRA | Network, LAT server pending, Orcus down (B1:43-44) | Backoff starting at 5 min, doubling up to 6 h | no |
| RESOURCE | Disk below 50 GiB; a stale lock (no heartbeat for 3 × p95 runtime) | Stop admissions; garbage-collect | no |
| DATA | WAITING_DATA, NO_EXPOSURE, FT2/GTI mismatch (B-51) | Recorded as a state | no |
| SCIENCE | fit_status ≠ 0, nuisance at a bound, UL failure, TS-map dropout | Recorded as an outcome, **never "fixed"** (PLAN:45-46) | no |
| CODE | Any other exception | Bundle, signature and park; one agent per signature (B1:50-60; PLAN:48) | yes |
| TIMEOUT | A tool runs past 3 × its p95 | First time INFRA; second time on the same input CODE | on repeat |

**Circuit breaker (DESIGN).** The lane pauses and writes an ask-pi receipt on either trigger:
- ≥ 3 new CODE signatures within 1 h;
- ≥ 20% failed attempts among the last 100.

An upstream format change looks like a code bug, so the pipeline should stop rather than spawn agents.

**Canaries and digest.** Post-merge canaries run before any parked item restarts (PLAN:59). The weekly "big log" digest covers incident categories, auto-merge outcomes, reverts, backlog and latency (PLAN:74-75).

## 5. What counts as "interesting", and agent-report triggers

| level | criterion (all on FINAL data unless stated; DESIGN) | action | expected false rate |
|---|---|---|---|
| QC_HOLD | Any of: a P7/P9 gate fails; Sun inside the ROI during the window (B-39); FT2/GTI mismatch; a CONFUSED 4FGL source left unmodelled; zero exposure; PROVISIONAL and FINAL disagree | No science level. A code fault becomes an incident; a science question goes to ask-pi; a science outcome is never fixed (PLAN:45-46). | — |
| SCREEN | A §4.5 escalation | F10 at P2. Never a significance claim. | Capped by the budget |
| FLAG | p_alert < 1.35e-3 (3σ), at PROVISIONAL or FINAL, and the null can resolve that p (§3.6) | Short triage note, AUTO_ACCEPTED, not posted | About 14.8/yr at 30 T2 objects/day (computed) |
| CANDIDATE | Passes BH at q = 0.05 in its family at period close; N_p>0.9 ≥ 3 (TXT/1906.11403:640-641); D4 competing-source test passed | Full agent report, PRESENTED. D1–D3 queued at P1. | q = 0.05 FDR |
| EVIDENCE | Family Šidák p_post ≤ 1.35e-3 (≥ 3σ), plus CANDIDATE QC | ask-pi with the opener; PI_APPROVED required | ≤ 1.35e-3 per family-period |
| DETECTION | Family Šidák p_post ≤ 2.87e-7 (≥ 5σ); D1 r95 contains the optical position; the D4 single-photon test passes; no unmodelled 4FGL confusion | PI_APPROVED before any external text (PB:173-176) | ≤ 2.87e-7 per family-period |
| KNOWN_CLASS | TS_g2 ≥ 25 for a GCN GRB or a Galactic nova | Short confirmation report, cross-checked against the LAT-team GCN; no discovery language | n/a |
| DEEP_LIMIT | An upper limit deeper than the best published for the class: CCSN L < 8.4e40 erg/s (TXT/2404.10487:207-208); TDE below ASASSN-14li's L ≤ 4.4e42 (TXT/1601.02734:32); LFBOT stack L < 4.1e42 (FBM:79-81). Also any F1 photon with p > 0.9 above 10 GeV (2FLGC Table 7, TXT/1906.11403:4780-4790). | Short limit report | n/a |
| OPS | Incident, canary drift, data mismatch, capacity breach, a retired approval | Ops digest; ask-pi when an item is held | — |

**RESOLVED (vocabulary):** RIG's FLAG/CANDIDATE/EVIDENCE/DETECTION ladder, plus OPS's SCREEN, KNOWN_CLASS and OPS levels and SCI's constraining-null level (DEEP_LIMIT). Why DETECTION needs the post-trial threshold: LAT's abstract says ">5σ", but the trials-corrected result is 4.7σ (CMP open questions, LAT "Significance" row).

**Never interesting on their own:**
- triplets: the same-position null caps at about 1.6σ for 1-yr windows (§3.6; SKILL:764-772);
- p_bin;
- any PROVISIONAL result.

**Example (QC/conflict).** ZTF26aaujcck has FLEET II-SLSN at p = 0.575 with z = 0.03. That gives M_i ≈ −17.9 (computed: Planck18 d_L = 135.9 Mpc, no K-correction), against −20.9 for SN 2017egm (TGT:20 per SCI). It fails D5, so it runs in the cheap tier only.

**Agent-report triggers:**
1. CANDIDATE or above.
2. FLAG in a small family (F3, F8, F9), where BH with a small N is nearly a per-alert test.
3. KNOWN_CLASS.
4. DEEP_LIMIT.
5. An incident (autofix).
6. Monthly calibration drift: KS of p_local over unflagged tests, and the FLAG rate against §3.7.
7. A failed §7 reproduction.
8. The weekly digest.

**Report content:**
- The opener with the keys WHAT I DID / WHAT I FOUND / WHAT I NEED FROM YOU / WHAT HAPPENS NEXT (TB/dev/live_report.py:550; APR "0a").
- The product table with shas.
- The trials family, p_local, p_alert and p_family.
- The finality state.
- Which §7 row validated the analysis.
- The physics benchmark.
- Falsifiers: the 4FGL neighbour, the Sun, and single-photon leverage (SN 2017egm went from TS 33 to 25 without its 6.8 GeV photon, TGT:131).

**Report rules:**
- The agent writes prose only. Numbers come from product JSON (B-40).
- Agent output is a hypothesis (B-46). The supervisor re-derives every number before the report becomes BOUND.
- An opener that the records do not support is NR-117 (TBR §5).

## 6. Provenance, on the PI's harness model

**Principle.** NR-68 (TB/dev/ai_guides/AgentArchitecture.md:143): "AN APPROVAL IS A STATEMENT ABOUT A PRODUCT VERSION". A later FAIL or a change in product bytes retires it. Products bind by hash and generators bind by commit (TB/dev/action_event.py:18-19; NR-29 "a blank sha is a STOP", AgentArchitecture.md:104). The **supervisor fills every record; the agent fills none** (PROV §2).

### 6.1 Envelope on every record (`<product>.prov.json` plus one action event)

| group | fields | source |
|---|---|---|
| id | record_id (uuid4), record_type, schema_version, utc as a **full instant** (date-only values refused) | TB/dev/action_event.py:68-90; TBR O5 |
| identity | object_id, logical_id, revision_fp, attempt_id, plan_sha | PB:89-104; RL/code/rubinlat/identity.py:57-113 |
| inputs/outputs | {role, path, sha256, bytes, data_digest} | TB/dev/live_report.py:700-716 |
| generator | git_commit; tree_dirty (must be false, else refuse; untracked files count, TBR O4); dep_set_sha (transitive imports, TB/dev/dep_shas.py:1-40, `for_script` :43); driver_sha; profile `<release>/<N>+<content12>` (RL/code/rubinlat/manifests.py:44-54); exec_set_sha (optional, §6.9) | PROV §2E |
| environment | conda lock sha, fermitools version and build, python, numpy, astropy, erfa, platform, CALDB/diffuse/4FGL shas | MAN:5-100; PROV §5.11 |
| execution | host, start/end utc, PFILES `.par` sha (unpinned today, run-4 codex_findings.md:10209), seeds, optimizer and ftol, exit status, log sha | PROV §2E |
| state | lifecycle, outcome, finality, revision_status, supersedes, superseded_by | PB:105-114; RL/code/schemas/common.defs.json:73-77 |
| stamp | model_id, harness, session_id, git_head, tree_dirty | TB/dev/provenance_stamp.py:38-49 |
| qc[] | {gate_id, value, threshold, verdict}, mirrored as P25 rows | DESIGN |

### 6.2 Per-product additions

| product | extra required fields |
|---|---|
| P0 | api_base, endpoints, fetched_utc, snapshot_sha256 |
| P1 | deriver_version, snapshot_sha256, facts_sha256, the admitting classification row |
| P3 | query parameters or mirror snapshot id; per file {sha, bytes, PROC_VER, PASS_VER, CREATOR, DATE}; horizons; FT2/GTI audit |
| P4 | day, zmax, binsz, tool parameters, input FT2 digest |
| P5–P11, P18 | window label and resolved MET range; t_ref {value, kind, source field, scale}; **effective coverage actually read** (today the GRB triplet claims ±3 d but reads 1300 s, `rubinlat_search.py:500-501` with `prep.py:121-124`); ts_dof and σ; UL method and CL; the decision flag |
| P7, P8, P19 | RNG seeds, NREAL, N_indep, ceiling, library stratum keys |
| P20 | null_library_id, family_id, period_id, BH rank, K_eff |
| P23, P24 | as §2.3 |
| P26 | the result ids rendered, renderer sha, regeneration command |
| P28 | signature, bundle shas, base and patch commits, the failing-then-passing test id, bug-catalogue id, affected result ids taken from dependency sets (not prose; B1:64-65) |

### 6.3 Identities and versions

- **object_id:** `orcus:<id>` or `gcn:<dateobs>`. It never changes.
- **Snapshot:** P0 sha.
- **Trigger facts:** P1 sha. A change triggers re-planning.
- **logical_id:** (object, family, profile release, window label). This extends the B1:37-39 key.
- **revision_fp:** sha256 over canonical JSON of {seed, t_ref, resolved window, data snapshot id, profile content sha, catalog/diffuse/CALDB shas, **dep_set_sha**, **env_lock_sha**}. The M1a fingerprint lacks the last two (`identity.py:73-78`).
- **attempt_id:** uuid4 (`identity.new_attempt_id`, :112).
- **Human labels** (r1, r2) map to revisions in a registry, never to hand-edited constants (the `_r6_isoedisp` constants in `regress_*.py`).
- **Lesson and incident ids** (`RL-B-nnn`) are allocated once from the ledger and superseded in place, never renumbered (NR-65, AgentArchitecture.md:140).

**Pre-registration (RIG, DESIGN).** The fetch stage refuses to run without a plan_sha, and a result whose window is not in its plan is invalid. LAT data are public before the plan exists, so time order cannot prove the plan was blind. The proof instead is that the plan is re-derived from P1 and the profile alone.

### 6.4 Immutability

1. **Write-once run directories:** `runs/<obj>/<logical>/<rev12>/<attempt>/`, created with `exist_ok=False` (TB/dev/determinism_probe.py:23).
2. **No skip-if-exists outside content-addressed caches.** Today `prep.py:116-158` reuses stale products, which produced "fit-only reruns over products built by an earlier code revision" (KL:148-150).
3. **Shared ltcube keys:** (FT2 digest, GTI digest, zmax, binsz, tool version). GRB prep uses roicut = yes, so its ltcube is position-specific (PROV §4.2).
4. **Raw inputs** go only into the content-addressed store (mirror.py:1-14, atomic write at :93-96).
5. **Append-only logs:** `pipeline_events.jsonl`, `autofix_ledger.jsonl` and `results.csv`, each line one O_APPEND write (action_event.py:93-102). A correction is a new row with `supersedes`. The atomicity rationale cited there is PIPE_BUF, which is a guarantee for pipes, not regular files (TBR O4). Use a lock or SQLite at volume (TBR §4b).
6. **Approvals are retired by stamp, never deleted** (TB/dev/approval_currency.py:302-306). Repairs keep `original_before` (NR-79).
7. **Finality changes are logged events** (counter-example: store.py:320-324).
8. **Each attempt runs from an immutable worktree** of its commit.
9. **Posting to Orcus later:** embed the full record in the payload. SkyPortal's `calc_hash` hashes the filename, not the content (PROV §4.8, read on `main`, not v1.4.0).

### 6.5 Event log

`pipeline_events.jsonl` uses the action_event envelope:
- event_id, utc, primitive, phase, actor {kind, identity, model_id, harness}, trigger_scope = object_id;
- inputs/outputs {path, sha256}, verdict, provenance.

**Additions to the schema:**
- Extend the primitive enum with `exception`, `patch`, `retry`, `auto_accept`, `preregister` and `calibrate`. Today these would have to be "other" (TBR §4).
- Fix `**extra`, which the schema forbids (TBR O4).

**Volume.** At most 4 KB per event (action_event.py:16-17). Files roll monthly. A daily seal event carries the Merkle root of that day's AUTO_ACCEPTED product shas (OPS DESIGN).

### 6.6 Rerun and calibration checks

| check | what it does |
|---|---|
| D1 | Same-tree rerun into a fresh directory. Canonical JSON must be byte-equal and FITS data blocks equal, excluding DATE, CHECKSUM and HISTORY. Precedent: a byte-identical split audit, TS = 3279.785282101896 (RL/audits/split_2026-10-02/CODEX_REPORT.md:19-21, 296). |
| D2 | Golden canaries (GRB 090902B, SN 2017egm, empty field) compared with float.hex, after every merge and in a daily rotation (PLAN:59) |
| D3 | Mutation-test each checker (B-40) |
| D4 | TS-map dropout repair (MEM/gttsmap-silent-dropouts.md:26-35) |
| D5 | Rebuild the null library deterministically from its seeds |
| D6 | FINAL reconfirmation: if the window digest is unchanged, the PROVISIONAL result is reconfirmed rather than rerun. A regenerated intermediate must reproduce its digest; a mismatch is a nondeterminism incident. |
| D7 | Injection-recovery with many realizations (the engine has one, KL:43-47). **UL coverage:** the fraction of injections with true F > UL95 must be ≤ 5% within binomial error. |
| D8 | Uniformity of p_local and the FLAG rate (§5 trigger 6) |
| D9 | The §7 rows, rerun on every release change |
| Cross-platform | UNKNOWN: the lock file is osx-64 only (CODEX_REPORT.md:377) |

### 6.7 Approval tiers

| tier | by | binds | word written | retired when |
|---|---|---|---|---|
| BOUND | supervisor | product sha, generator commit, dependencies, environment, plus an event | BOUND | the bytes change |
| AUTO_ACCEPTED | `pipeline:<release>` (actor kind script) | BOUND, all QC gates PASS, under a current RELEASE_APPROVED. Covers nulls, limits, FLAG notes and KNOWN_CLASS. | never "APPROVED" (avoids the fabricated-approval class, TB/dev/build_report.py:158-164) | release retired; a later QC FAIL; CODE_STALE with a rerun that differs |
| RELEASE_APPROVED | PI | A hash-chained declaration of: profile content sha, dep_set shas, env lock, null-library ids, trials policy, and the §7 result shas. Pattern: TB/dev/live_report.py:142-153, 1058-1061. | APPROVED by Vikas Chand | any bound element changes |
| PI_APPROVED | PI, after PRESENT | The report and product bytes as presented, compared again at APPROVE. This fixes TBR O1, where `--approve` re-hashes without comparing. | APPROVED | NR-68: the bytes change or a later FAIL |
| AUTOFIX_MERGED | `AUTO_APPROVE` policy (B1:74-78) | patch commit, reproducing test, D2 canaries | MERGED_AUTO | a revert, or a later FAIL (§6.9) |

**The only allowlisted human** is `("VIKAS", "Vikas Chand")` (queue_gates.py:33, re-read).

**Stamp schema** (extends APR: status, by, utc, opener, products[] with path, sha256, bytes, manifest_version and step):

```json
{"logical_id":"…","revision_fp":"…","attempt_id":"…",
 "status":"BOUND|AUTO_ACCEPTED|PRESENTED|PI_APPROVED|SUPERSEDED_BY_FAILED_VERIFICATION|SUPERSEDED_BY_REVISION",
 "by":"pipeline:<release> | Vikas Chand","utc":"YYYY-MM-DDTHH:MM:SSZ",
 "release_id":"…","release_sha256":"…",
 "opener":{"WHAT I DID":"…","WHAT I FOUND":"…","WHAT I NEED FROM YOU":"…","WHAT HAPPENS NEXT":"…"},
 "products":[{"path":"…","sha256":"…","bytes":0,"manifest_version":1,"step":"<family>/<window>"}],
 "presented_binding_sha256":"…","qc":[{"gate_id":"…","value":0,"threshold":0,"verdict":"PASS"}],
 "provenance":{"model_id":"…","harness":"…","session_id":"…","git_head":"…","tree_dirty":false},
 "superseded_by":null,"superseded_utc":null}
```

Today, step stamps carry no provenance stamp (TBR §1A, O2); this schema adds one. Stamps are validated before they are written; today `save()` does a plain `json.dump` (live_report.py:545-548).

### 6.8 Currency (one function, DESIGN)

`currency(record) → CURRENT | DRIFTED | FAILED | CODE_STALE | RELEASE_DRIFTED | CALIBRATION_STALE | PROVISIONAL | SUPERSEDED`

- **CURRENT** requires all of the following:
  - the bytes are unchanged;
  - no later typed FAIL row exists in P25;
  - the release is undrifted;
  - the dependency set is unaffected by any later commit;
  - the null library and period are unchanged (for P20);
  - the result is FINAL;
  - every instant is full.
- **One reader.** Two_Breaks spreads this check over four readers (TBR O3); here it is one function.
- **Cascades are mechanical.** Downstream products of a non-current record become stale automatically (TBR §4g).

### 6.9 Effect of an autofix commit C that changes file set F

**Agent deliverables** (PLAN:52-54): cause, patch, a test that reproduces the crash, the list of affected runs, and a bug-catalogue entry.

**Supervisor checks** (PLAN:55-59):
- the test fails without the patch and passes with it;
- every engine test passes;
- no protected path is touched (`profiles.py`, gate thresholds, skill rulings, `.env`; B1:70-71);
- the D2 canaries are float.hex-identical.

**Merging and holding:**
- A patch that passes all checks merges as its own revertible commit.
- **Any patch that changes a canary number is held, whatever path it touches.** The edisp move lives in `prep.py:88`, which is not a protected path (PROV §6).
- Limits: one agent, two attempts per signature, a daily cap (PLAN:63).

**Effect on each existing result R:**
- **F ∩ depset(R) is empty:** R stays CURRENT, stamped "unaffected by C".
- **Otherwise:** R becomes CODE_STALE and is rerun at P3 priority as R′.
  - If R′ equals R under D1, R is reconfirmed and its approval kept.
  - If not, R is superseded, its approval retired, and R′ needs a new approval.
- **Null libraries** with the same depset are invalidated too, because a p-value is valid only when the result and its null come from the same code (RIG).
- **Crashed attempts** stay as FAILED attempts with the incident id. Parked items rerun from scratch.

**RESOLVED (merge gate):** canaries before the merge (OPS). RIG wanted every affected result to be bit-identical **before** merging; here that comparison runs after the merge. Any difference other than a previously crashed attempt now completing retires AUTOFIX_MERGED and opens ask-pi. Rerunning all affected results before the merge would consume the T2 budget, and the PI asked for auto-approve first.

**RESOLVED (code binding):** module dependency sets (TB dep_shas.py) are mandatory now. OPS's execution sets come later, as a refinement that narrows "affected".

### 6.10 Lessons

Bug-catalogue entries carry: what happened, why it survived, detection, fix, test and category (PLAN:69-73). Each guard row has a `keep:` clause and a sensor (TBR §3; AgentArchitecture.md:62-73).

The distiller places each fix at the strongest layer, in the order code > hook > caveat > agent (AgentArchitecture.md:29-41). A lesson counts as learned only once it is a claim and a test (TB tests/test_lessons.py:1-12). Weekly, recurring categories become rules, and the log decides which categories stay auto-approved (PLAN:74-75).

## 7. Archival validation

**The PI's plan:** "first test on some existing works … 5. Test on archival data".

**Preconditions:**
- The P9 fixes are in.
- Phase 0 isotropic edisp is resolved (B0).
- One configuration source (M3).
- Every row runs on FINAL archival data under the release being approved.

**Tolerance rules (DESIGN, fixed before each run):**
- Γ and F within 2σ combined (OPS, RIG).
- TS ratio in [0.8, 1.25] when the recipe differs (IRF, catalog or event class); |ΔTS| ≤ 3 when it matches.
- Upper limits within ×1.5.
- Published nulls: ours must have TS < 4.
- In-house product re-reads: exact at the printed precision (PROT:64-77).

**RESOLVED (tolerances):** these replace SCI's 1σ / 30% / 10%, because the papers' UL constructions and IRFs are often UNKNOWN or older.

**Order of the rows:** machinery, then the highest-S/N detections, upper limits, triplets, classes by detection yield, in-house products, localization, and the cheap-tier null.

| # | analysis | paper (basis) | object, window | published number | tolerance | status |
|---|---|---|---|---|---|---|
| 0 | P9, P10, D7 | `regress_emptyfield.py:5, 139-197` | Empty field | Injection at 3 × UL recovered at TS ≥ 25; UL coverage ≤ 5% | as stated | One realization only (KL:43-47) |
| 1 | F1, P12, D1 | 2FLGC, arXiv:1906.11403 (FT) | GRB 090902B: LTF 0–100 s; EXT 22.1–884.2 s | LTF: TS 5006, Γ −1.94±0.05, F (84±4)e-5. EXT: TS 1723, Γ −1.92±0.06, F (4.1±0.3)e-5 ph cm⁻² s⁻¹ (TXT:3783-3786; band TXT:745). E_max 40.0 GeV at 81.7 s (TXT:4789). T_LAT,1 = 884.2 s (TXT:3492). | Ratio and 2σ rules. The E_max photon at p > 0.9. Existing gate: TS ≥ 1000 and position ≤ 0.1° (`regress_grb090902b.py:7`). | Only the −300 to +1000 s regression exists (TS 3279.785), which is not comparable. Whether 2FLGC's TRANSIENT020E/010E class (TXT:567-569) applies to Table 4 is UNVERIFIED; run it as a D4 variant. |
| 2 | F1 | same | GRB 090510: LTF 0–10 s | TS 3618, Γ −1.99±0.07, F (310±20)e-5 (TXT:3776) | same | not run |
| 3 | F1, near threshold | same | GRB 090227A: LTF 0–500 s | TS 33, Γ −2.0±0.4, F (0.3±0.1)e-5 (TXT:3745) | ratio rule | not run |
| 4 | P9 UL, short window | arXiv:2404.10487 (FT); arXiv:1710.05450 (FT) | SN 2023ixf, T0+4.8 to ~8 ks; GW170817, t_GW+1153–2027 s | SN 2023ixf: TS 2.0, F_e < 5.2e-10 (TXT/2404.10487:196-202, 236-237). GW170817: < 4.5e-10 erg cm⁻² s⁻¹ in 0.1–1 GeV (TXT/1710.05450:142-147). | ×1.5; TS < 4 | not run |
| 5 | F6 ladder | arXiv:2404.10487 (FT) | SN 2023ixf: T0 = MET 706125000; 1–31 d; zmax 90; Γ = 2 | TS 0.0, 1.9, 0.9, 3.5, 1.1, 2.0. UL 6.3, 5.4, 3.1, 3.6, 1.9, 1.1 × 1e-8 ph cm⁻² s⁻¹ (>100 MeV, "2σ"; TXT:151-157, 849-854). | ×1.5. Run once in the paper's 0.1–500 GeV band with zmax 90, and once with the LONG profile, recording the delta. | Their UL construction is UNKNOWN. not run |
| 6 | C3 | same | SN 2023ixf: 1°, 0.1–500 GeV, 14.9-yr baseline | First triplet after T0: Δt ≈ 181900 s, < 2σ. Shortest within 14 d: Δt = 14062 s on 2023-05-24 09:26 UTC, < 2.4σ (TXT:225-232, 290-302). | The same three photons; Δt within 1%; C2 must not escalate | not run |
| 7 | C3 (in-house) | FXT | EP 260306a | Δt 1817 s, p 4.1e-4, p_pop 0.05 (FXT:245) | exact | product exists |
| 8 | F9, P19 | Franckowiak 2018, arXiv:1710.04736 (FT) | V339 Del, MET 398304003–400636803; V5668 Sgr; off-time scan; 69 novae | V339 Del: TS 364.0, Γ 1.68±0.22, Ecut 3.0±1.8 GeV, F 1.45±0.19e-7 (TXT:238). V5668 Sgr: TS 87.5, Γ 2.11±0.12 (TXT:240). Off-time TS_max > 14.5 at 0.13%, > 9.0 at 2.3%; trials-corrected 2σ at TS > 18.0 (TXT:352-363). TS_sum 249.5 (TXT:367-376). | ECPL; ratio rule; off-time thresholds ±1.5 TS; stack ±10%. They used P8R2 with PSF types (TXT:222), so the recipe delta is recorded. | not built |
| 9 | F9, C2 | Cheung 2022, arXiv:2207.02921 (SCI: FT txt:158, 173-178; OPS: AB) | RS Oph, 2021 Aug 8.5–18.5 | ECPL: TS 2856, Γ 1.66±0.05, Ecut 6.0±1.2 GeV, F(0.1–300 GeV) 2.16±0.09e-6. Peak ≈ 6e-6 from day 0.745 (AB). | Ratio and 2σ rules. C2 escalates in the first daily window containing day 0.745–1.745. | not run |
| 10 | F4 | LAT Collab 2026, arXiv:2605.29909 (via TGT, CMP) | SN 2017egm: W1 MJD 57896–58261; W2 MJD 57939–58051 | W1: TS 25.7 at Γ = 2; TS 28.1 with Γ 2.1±0.2 (TGT:111). W2: TS 33, Γ 2.17±0.23, N0 (0.82±0.22)e-12 (TGT:121, 125). | **Pre-registered at TGT:235-238.** W2 TS in [26, 40] (PSF-summed) or [20, 40] (single component); W1 TS in [20, 32]; Γ in [1.7, 2.7]; N0 within ×2. | Engine W2 gives TS 28.87, Γ 2.49±0.34 (CMP:88). Isotropic edisp unresolved. |
| 11 | F4 null | same | The 5 other SLSNe, 1 yr | TS 0, 5.9, 0, 2.2, 0 (TGT:177) | each TS < 9 | not run |
| 12 | F5, P19 | Ackermann 2015, arXiv:1506.01647 (FT) | SN 2010bt: 1 yr from peak − 30 d; random sky | TS 14.4, p = 0.0065, post-trial 0.6 (TXT:294, 466-469); 1140 ROIs (TXT:452-458) | Ratio rule; our library p for TS 14.4 within ×2 | not built |
| 13 | F5, D1 | arXiv:1712.01043 (FT) | iPTF14hls, 2014-09-22 to 2017-11-16 | TS ~53, Γ 2.03±0.16, position (140.21, 50.65), r95 0.073° (TXT:100-119). A blazar candidate lies in the error circle [LIT §5]. | Ratio rule; the position inside our r95 | Whether 4FGL-DR4 lists a source there is UNKNOWN; check first |
| 14 | F7 | arXiv:1601.02734, 2005.05340, 2211.16537 (FT) | Sw J1644+57 (three windows, 0.1–10 GeV); AT2019dsg G1–G3; AT2022cmc, 24 h on days 15–16 | Sw J1644+57: < 2.41e-11, 7.63e-12, 1.18e-12 erg cm⁻² s⁻¹ (TXT/1601.02734:102-115, 331). AT2019dsg: TS = 0 (TXT/2005.05340:1042). AT2022cmc: < 2.76e-7 ph cm⁻² s⁻¹ and 5.46e-3 MeV cm⁻² s⁻¹ (TXT/2211.16537:1111-1115; CL and Γ UNKNOWN). | ×1.5; TS < 4 | not run |
| 15 | F8 | ATel 11808 [LIT] | AT2018cow, 2018 June 19.5–26.0 | UL 3.5e-8 ph cm⁻² s⁻¹ above 100 MeV, 95% | ×1.5 | not run |
| 16 | F3, C0, C4 | Ho 2022, arXiv:2201.12366 (FT) | AT2020kym and GRB 200524A | LAT GRB 1.8 h before the first ZTF detection; offset 0.151° inside the 0.2° 90% circle (TXT:340-356) | C0 finds the GRB; the C4 best window contains the trigger; D1 within 0.2° | The published LAT TS and t_ln are UNKNOWN |
| 17 | F2 (in-house) | FXT | EP 250901a at 1e3 and 1e4 s | TS 13.2 and 14.7; "1.8σ" after 650 trials (FXT:228) | ΔTS ≤ 3 under SHORT (FXT used a 10° ROI and 4FGL within 20° frozen, FXT:166-168). Exact on the frozen FXT tree. | σ (computed): ½χ²₁ one-sided with Šidák 650 gives 1.749 → "1.7"; full χ²₁ with a two-sided conversion gives 1.758 → "1.8" (D27). EP241025a's TS 42 (FXT:241) is UNVERIFIED and excluded [LIT §3]. |
| 18 | B1 (in-house) | FXT; FBM | FXT class stacks at 1e5 s; the 13-LFBOT stack | 1.4, 1.8 and 2.3e-11 (FXT:241). F95 < 8.2e-13 erg cm⁻² s⁻¹; L < 4.1e42 (FBM:79-82). | Exact on PS/output_v2 (PROT:64-77) | This is a regression, not independent corroboration (CAT:1646-1749) |
| 19 | D1 | LAT Collab | SN 2017egm W2 | (154.81, 46.41), r95 0.12° (TGT:32) | Optical position inside our r95 | No SN localization yet |
| 20 | D2 | LS calibration | Held-out GRBs | Coverage number UNKNOWN; MAJOR REVISION open (MEM/paper_status.md:27-28) | — | blocked; D2 is not live until this closes |
| 21 | C2, C3, C4 null | none (DESIGN) | The Z0 SN Ia sample, plus fixtures 1, 6, 8 and 10 | Recall on the published detections; p_bin and p_ctrl uniform on Z0 | KS threshold set before the run | not built |
| 22 | GW (dormant) | arXiv:2205.08566 (AB) | GRB 211211A | > 5σ from 1e3 s; plateau ~5e-10 erg cm⁻² s⁻¹ for ~2e4 s | — | Waits for an LVK stream |

**Not validated:** Ia-CSM, kilonovae and GW events. They have no LAT reproduction target, or Orcus has no stream for them ([LIT §5, §10]). They run in the cheap tier only.

## 8. Decisions for the PI (ask-pi style)

| # | question | proposed answer | derivation |
|---|---|---|---|
| D1 | Which statistic decides? | TS_g2 (Γ = 2, k = 1) everywhere. TS_free is characterization only. | Only k = 1 reproduces LAT's 4.7σ (4.717, computed). The engine's TS ≥ 25 with 2 free parameters is 4.626σ (computed). One convention, per CAT B-30. |
| D2 | How is σ quoted? | p = ½P(χ²_k ≥ TS), one-sided z. Fix the comment at `rubinlat_search.py:114`. | Gives 5.396σ and 4.717σ against LAT's 5.4σ and 4.7σ (computed; TGT:111, 121). The three drafts already use the same formula. |
| D3 | Primary UL? | Profile 95% at Γ = 2; Bayesian `calc_int` at Γ = 2 always reported too | Profiles can be stacked (stack_utils.py:77-86). The engine mixes Γ hypotheses today (CMP §3 row 12). LAT used Helene (TGT:90). |
| D4 | Unknown class? | Z0, cheap tier only | `connector.py:76-78` returns "sn" in both branches |
| D5 | What admits an SLSN-I to F4? | Spectroscopic SLSN-I, or a label plus a spectroscopic z_origin plus M_peak ≤ −20. A conflict makes it UNCLASSIFIED. | Superphot+ SLSN-I has 12.8% contamination, TDEs included (TXT/2403.07975:1455-1458). ZTF26aaujcck is at M ≈ −17.9 (computed). |
| D6 | Distance cuts? | SLSN ≤ 200 Mpc; CCSN ≤ 10 Mpc; IIn ≤ 200 Mpc provisionally, until the Ackermann joint-sample table is read (RIG) | The LAT sample cut is 200 Mpc (CMP:58). SN 2023ixf at 6.85 Mpc was not detected; at 10 Mpc the same luminosity limit loosens 2.13× (computed). |
| D7 | Top of the generic ladder? | 365 d | It matches the 1-yr windows in §7 rows 10 and 12 (TGT:94; TXT/1506.01647:401-403) |
| D8 | Decision windows per family? | The K values in §3.1 | Every window is a trial (PLAN:31) |
| D9 | When is a result FINAL? | Horizons ≥ W_end + 72 h, plus an FT2 re-fetch. Windows ≥ 1 d run only at FINAL. | FSSC 72 h specification; DATA_QUAL is retroactive (bti.html) |
| D10 | BH period? | Calendar quarter per class stream, q = 0.05; claims at period close | BH needs a closed set (TXT/1906.11403:614-639). Time-critical GRBs are already covered by LAT GCNs [LIT §1]. |
| D11 | Thresholds? | The §5 table | §3.5 and §3.7 (computed) |
| D12 | Can escalated alerts make claims? | Yes, in ESC with N = all cheap tests (TS_g2 about 49 for 5σ at the design load) | Union bound; computed, §3.5 |
| D13 | Auto-approve scope? | AUTO_ACCEPTED only under RELEASE_APPROVED, for nulls, limits, FLAG notes and KNOWN_CLASS. CANDIDATE and above need PI_APPROVED. | NR-68; TB/dev/build_report.py:158-164; PI: "I think at first auto approve" |
| D14 | Autofix merge gate? | Canaries float.hex-identical and no protected path touched, with post-merge D1 comparison of CODE_STALE results. Anything that moves a canary is held. | PLAN:55-62; `prep.py:88` precedent |
| D15 | Fermitools concurrency? | One lock for now. Two lanes after per-job PFILES (B-20) passes D1 under concurrency. | T2 holds 112–154 binned targeted windows/day (computed). The reason for the one-process rule is not stated in B0:22, 37 or B1:49 (UNKNOWN). |
| D16 | Where do photons live? | Full-mission FT2 plus a 2-yr raw mirror on the internal disk. The full-mission photon store goes on an external volume. | 157 GiB free against 268–326 GB for raw mission photons (OPS, computed) |
| D17 | Keep the bytes of intermediates? | No: keep the sha, digest and recipe, and regenerate on audit (D6 check) | srcmaps is 80% of an SN run; 100 SN runs/day is 52–62 GB/day (OPS, computed). Approvals bind results (NR-68). |
| D18 | Event class and zmax? | SOURCE class. zmax 105 for SHORT, 100 for LONG. The PSF-type split (90/105) only after summed likelihood is built. | M3; σ_sys domain (LS:6-10); CMP §3 rows 3 and 6 |
| D19 | Fermitools version? | 2.2.0 until phase 0 closes. Any upgrade is a release event that reruns §7. | LAT used 2.4.0 (KL:79-84); 2.5.3 includes a srcmap fix (PROV §5) |
| D20 | Cosmology? | Planck18 | LAT used H0 = 67.66 (CMP §2 table). FBOT uses 67.4/0.315 (NP:11), which changes M at z = 0.03 by 0.008 mag (computed). |
| D21 | IceCube? | Consume the LAT GCNs | The LAT team runs every alert (TXT/2401.06666 [LIT §11]) |
| D22 | GBM-only events? | Keep them excluded | n_trw = 110 (TXT/1906.11403:627); PLAN:18-19 |
| D23 | Position materiality? | Rerun only if the shift is > 0.05°; seed rounded to 0.001° | 0.05° is one LONG pixel (`profiles.py:58`); PROV §3 left this to the PI |
| D24 | SLSN T0 and t_BH? | Discovery or first detection; t_BH windows for stacks only | LAT used discovery (TGT:95); MOSFiT t_BH is UNKNOWN for Orcus objects |
| D25 | Triplet radius? | 1° until §7 row 6 passes; an energy-dependent radius (PLAN:36) after that | Every published triplet result used 1° |
| D26 | 4FGL source near the seed? | Never drop it; flag CONFUSED and run D4 | `fgl_xml.py:77-78` drops sources < 0.1° today; iPTF14hls had a blazar in its circle [LIT §5] |
| D27 | The FXT "1.8σ"? | Declare D2's convention, which gives 1.7σ (1.749, computed). The quoted 1.8 matches full χ²₁ with a two-sided conversion (1.758, computed). | FXT:228 |
| D28 | Data source for fast GCN windows? | The mirror is the system of record. P0 work may query the server, then reruns from the mirror at FINAL with a digest comparison. | Whether the current weekly file is regenerated after each delivery is UNKNOWN (page archived 2019; PROV §5) |
| D29 | Full-likelihood gap scans? | No; C4 cheap scan plus escalation | 5.3 lane-days per 2-d bracket (computed, §1) |