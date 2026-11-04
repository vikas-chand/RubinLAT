## Claims check: Orcus → Fermi-LAT merged spec (2026-10-23)

**Basis.** I opened every cited local file myself. For the literature I read the pdftotext full text in `/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/txt/` at the cited lines (FT). ATel 11808, GCN 46004 and 45941, and four FSSC pages I fetched live. I recomputed every "(computed)" number with scipy and astropy. Nothing was written under /Users/salim.

**Not checked:** the claims whose only source is a reader report (TBR, PROV, INV, LIT §n).

### WRONG

- "Off-time regions −60 to −20 d and +20 to +75 d" | §1 F9, §3.1 F9, §7 row 8 | **WRONG** | TXT/1710.04736:288-289, 306-307, 320-327 (FT). The off-time region is the windows *more than* 60 d before and 75 d after the peak. The windows from 60 to 20 d before and from 20 to 75 d after are explicitly *not included* (a buffer). | Off-time = windows starting < −60 d or > +75 d from the peak. [−60, −20] and [+20, +75] d are excluded buffers.

- "Ackermann: TS 14.4 has p 0.0065 against a nominal 7.39e-5, a factor of 88" | §3.6 | **WRONG** | TXT/1506.01647:423-424 (FT): the SN source had "both index and normalization free", so k = 2. The 7.39e-5 is ½χ²₁. | Nominal ½χ²₂ = ½e^(−7.2) = 3.73e-4, so the factor is **17.4**. Under full χ²₂ it is 8.7.

- "Franckowiak: TS_max > 14.5 at 0.13% against a nominal 7.0e-5, a factor of 19" offered as tail understatement | §3.6 | **WRONG** (interpretation) | TXT/1710.04736:349-354, 364-367: TS_max is the maximum over the sliding windows, i.e. the 21 starts. The spec's own §3.5 gives Šidák K = 21 → TS 14.66. | The factor of about 19 is the look-elsewhere factor over 21 windows, not a tail understatement. Remove it from the "nominal understates tails" list.

- "½χ²₁ … Šidák 650 gives 1.749 → '1.7'; full χ²₁ two-sided gives 1.758 → '1.8'"; "Declare D2's convention, which gives 1.7σ" | §7 row 17, D27 | **WRONG** | CAT B-31 (FXT_LESSONS_BUG_CATALOGUE.md:990-1023). The 1.749 comes from the rounded TS 14.7. I recomputed with TS = 14.704038406929499: ½χ²₁, Šidák 650 → **1.7500545σ → "1.8"**. | FXT:228's "1.8σ" already matches the spec's own convention. Using 1.749 repeats bug B-31. Delete the two-sided explanation and keep 1.8.

- "The published LAT TS and t_ln are UNKNOWN" (AT2020kym) | §7 row 16 | **WRONG** (for t_ln) | TXT/2201.12366:351-357 (FT): first ZTF detection MJD 58993.29; "most recent nondetection was 0.84 d prior". | t_ln = MJD 58993.29 − 0.84 d. Only the LAT TS remains UNKNOWN.

- "Engine W2 gives TS 28.87, Γ 2.49±0.34 (CMP:88). Isotropic edisp unresolved." | §7 row 10 | **WRONG** (stale) | REPORT_phase0.md:1, 114-127 (codex output, written 16:52, not yet adjudicated): "CLAIM CONFIRMED". r6 gives TS 32.19, Γ 2.99±0.39, SN gate FAIL. The r5 numbers (CMP:88) are correct. | Report r5 and r6. The row's Γ window [1.7, 2.7] (TGT:237) also differs from the engine gate [1.7, 2.6] (B0:35; CMP:72). Pick one.

- "photometry {mjd, mag, limiting_mag, filter, instrument}" | §2.3 P0 | **WRONG** (field name) | B1:22-23 gives `instrument_name`. | Use `instrument_name`.

- "1.4, 1.8 and 2.3e-11 (FXT:241)" | §7 row 18 | **WRONG** (cite) | FXT_ms_canonical.tex:237 has these values; :241 has the EP241025a TS 42. | Cite FXT:237.

- Line citations with correct numbers but wrong lines | various | **WRONG** (cite only) | TGT:95 is the long-term light curve (cite TGT:38-40 or 94). TXT/1906.11403:3776 → **3774** (GRB 090510 LTF). :3745 → **3746** (090227A). n_trw = 110 at :627 → **629**. N_p>0.9 ≥ 3 at :640-641 → **643-644**. TXT/2404.10487:207-208 → **209-211**. The P8R3_SOURCE_V3 IRF is at prep.py:31, not :121-124. | Fix the line numbers.

- "≥ 1.9 h sequential" Sitewide resync; "112–154 binned" windows/day | §4.4 | **WRONG** (rounding) | 22,700/152 × 45 s = 1.87 h. 38,016/247.5 = 153.6, so 153 runs fit. Elsewhere the spec uses 7 cheap windows in L-photon but 8 in the ESC load (§3.5). | Use ≥ 1.87 h and 112–153. Use one window count.

- "The 2026 S3DF flag-propagation fault was fixed on 2026-06-05" | §4.6 | **WRONG** (minor) | https://fermi.gsfc.nasa.gov/ssc/news/2026/: the Jun 5, 2026 item *announces* that it "has been resolved", with no fix date. The fault was that DATA_QUAL=2 (poor timing resolution) intervals were not propagated into the spacecraft files after the March S3DF migration. | "Announced as resolved 2026-06-05". Also note that the filter DATA_QUAL>0 already admits DATA_QUAL=2.

- "L = 4π d_L²·eflux·(1+z)^(Γ−2) (`lum_profile`, FBOT_stack.py:155-162)" | §2.3 P22 | **WRONG** (attribution) | FBOT_stack.py:159 has no (1+z) term (CAT B-37:1199-1215). | The port must add the K-correction. lum_profile does not have it.

- "Pre-trigger control stack TS ≤ 0.1 (NP; PROT A8.3)" as a universal gate | §2.3 P21 | **WRONG** | NP:32 gives ≤ 0.1 for short windows only. NP:69 gives ≤ 0.4 for the 1e6/1e7 s windows (max 0.42). PROT:541-552 (A8.3) is a FLAG about a pre-trigger TS of 4.95, not a threshold. | Make the gate window-dependent, or have it fail the FBOT archive at 0.42.

- P9 fix list (i)–(ix) presented as making the flux "0.1–100 GeV" | §2.3 P9, §2.1 | **WRONG** (incomplete) | `like.flux` defaults to emin=100, emax=3e5 (fermitools AnalysisBase.py:327). The engine calls it without a band at rubinlat_search.py:278, 280, 355, 357, so today it reports 0.1–300 GeV (CMP:51). | Add fix (x): pass emin=100, emax=1e5.

### UNSUPPORTED

- "Golden canaries … float.hex, after every merge and in a daily rotation (PLAN:59)"; "Post-merge canaries run before any parked item restarts (PLAN:59)" | §6.6 D2, §4.9 | **UNSUPPORTED** | PLAN:59 says only "a run on cached data is unchanged", and it is a *pre-merge* supervisor check. PLAN:85-86 names the three gates. | Label as DESIGN.

- "Weekly 'big log' digest covers incident categories, auto-merge outcomes, reverts, backlog and latency (PLAN:74-75)" | §4.9 | **UNSUPPORTED** (partly) | PLAN:74-75 covers recurring categories → rules and auto-approve scope only. | Mark the other contents DESIGN.

- "FINAL … and FT2 has been re-fetched (PB:71-77)" | §4.6 | **UNSUPPORTED** as cited | PB:74-77 has the 72 h watermark only. The re-fetch is supported by bti.html: corrected spacecraft files "supersede the original files". | Cite bti.html.

- "a new FILENAME or DATE alone does not count (DataServer_caveats.html)" | §4.7 | **UNSUPPORTED** (partly) | The page covers DATE (file creation time) only. It does not mention FILENAME. It also says photon files are now *sorted by time* and that "DATASUM may be the same", so a row reorder changes a data-block digest without new data. | The data digest must be order-invariant (sort by RUN_ID/EVENT_ID), or reruns will fire falsely. Drop FILENAME from the citation.

- "The FSSC weekly page is archived and was last updated in 2019 (WEEKLY:22, 38)" | §4.8 | **UNSUPPORTED** | make_cones_from_weekly.py:1-38 says nothing about archiving or 2019. | It rests on PROV §5 only.

- "P4 maps: 1.57 MB/day; 10.5 GB for the mission" as the P4 disk cost | §4.8 | **UNSUPPORTED** (omission) | P4 also holds an all-sky gtltcube at binsz 0.25. A binsz-1 cube is 16.5 MB at nside 64 (GRB090902B_r5/ltcube.fits). By my inference binsz 0.25 means nside 256 (16× the pixels), about **265 MB/day, about 1.76 TB for the mission**. The 1.57 MB itself is correct (49152 × 8 × 4 B). | Add the ltcube storage, which breaks the 157 GiB budget (D16).

- "One T3 event (25 binned runs plus a TS map) costs 6,320–8,623 s; 2.5–3.4 deep events/day" | §4.4 | **UNSUPPORTED** | The 132.56 s TS map (LOG-GRB:36-38) is a 50×50, 0.02°, unbinned, 1300 s map. P13 specifies 51×51 at 0.1° on the window, including LONG binned windows. That cost was never measured. The arithmetic itself is correct. | Mark the T3 cost UNKNOWN.

- "6 (× n_trw 1.25 for arcminute triggers, giving K_eff 7.5)" | §3.1 F1, §3.5 | **UNSUPPORTED** | TXT/1906.11403:627-630 (FT): n_trw "reflects the size of the finding map". F1 is a seeded fixed-position fit with no finding map. | K = 6, or justify 1.25 by a position scan F1 does not perform.

- "Sum of ΔlnL profiles with pre-registered weightings (PS/stack_utils.py:77-86)" | §1 B1 | **UNSUPPORTED** | `stack()` is an unweighted sum (stack_utils.py:82-86). | Weightings are NEW (precedent CMP:135).

- "The map value at the seed equals the likelihood TS … (G/lat/tsmaps.py:48-56)" | §2.3 P13 | **UNSUPPORTED** as cited | tsmaps.py:48-56 only records `ts_at_xrt_pixel`. The rule is in MEM/gttsmap-silent-dropouts.md:34. | Cite the memory file.

- "Bayesian blocks only if Monte-Carlo calibrated (CAT B-51)" | §1 D3, §2.3 P15 | **UNSUPPORTED** by B-51 | CAT:1784-1833: B-51 is about FT2 flags vs FT1 GTIs. The MC calibration is in DD/bayesian_blocks_v1.py:21-25. | Cite DD only.

- "CANDIDATE: Benjamini–Hochberg at q = 0.05 (TXT/1906.11403:614-639)" | §3.3 | **UNSUPPORTED** (q only) | TXT:622-625 gives the BH method; α is not given there. | Label q = 0.05 DESIGN.

- iPTF14hls as an F5 (IIn) validation row | §7 row 13 | **UNSUPPORTED** | TXT/1712.01043 never calls it IIn. Its numbers (TS ~53, Γ 2.03±0.16, (140.21, 50.65), r95 0.073°, blazar candidate) are correct at :34, 86-88, 100-119. | Give a source for the class or move the row.

### CORRECT (grouped; each sub-claim opened)

- **rubinlat_search.py** | §2, §6 | **CORRECT** | The "5-sigma gate" comment at :114. UL :117-160. The `cl` check at :152-154 is dead: calc_int returns `ul_frac` and has no `cl` key (IntegralUpperLimit.py:773-798). Also `_fit_with_status` :166-247, the 1e-2 clamp :194, `seeded_likelihood` :252-304, `Ts(name)` not reoptimized :266 and :293, npred :267 vs refit :291, energyFlux False :278, binned :309-366, exempt not set :334/:346, free-Γ UL at TS ≥ 10 :343-349, TS map :373-416 with reuse :400, `find_observable_t0` without DATA_QUAL :421-444, srcprob :447-477 dropped from the report :100-111, `--emax-gev` skip :573 vs :590-591, triplet :500-527 with 50 photons kept :527, median only :543, QC ignored in the verdict :595-604, `write_report` :616-644. | none

- **prep.py, profiles.py, rubinlat_run.py, connector.py, fetch.py, fgl_xml.py** | §2.2, §3.2, §4 | **CORRECT** | Iso edisp is at prep.py:88. Also skip-if-exists :116-161, zmax 105 / evclass 128 / evtype 3 :124, GTI filter :128-129, ltcube binsz 1.0 :141, gtexpmap :151-161, CCUBE :214-218, gtexpcube2 :224-228. The triplet reads the 1300 s file (:130-133) while reporting ±3 d. profiles.py :55-62. rubinlat_run.py :37, :76-77, :79-91, :85-87. connector.py :63-69, :76-78 (both branches "sn"), :123-124, :129-134, :263-265. fetch.py :33-51, :97-101, `sc_urls[0]` :121. fgl_xml.py :77-78, :91. Catalog gll_psc_v35 (paths.py:30). | none

- **TGT and CMP numbers** | §1, §2, §7 | **CORRECT** | TGT:20, 32, 88, 90, 94, 107, 111, 121, 125, 131, 177, 228, 235-238. CMP:48, 49, 51, 58, 76, 80, 88, 122, 132-135, 180. | none

- **Computed values** | §1, §2.1, §3, §5, D | **CORRECT** | 5.000σ, 4.626σ, TS 28.744, 5.396σ, 4.717σ, 1.3528, 2.9957, 1.1e-4, Planck18 (67.66, 0.30966). Reach row 6.5e40–1.3e45 with eflux 1.1077e-3 (NP:10). Every §3.5 threshold. 20.91/37.29. 2.19e5 → 32.43/48.96. FAR 20.8/17.4 vs 22.2/18.7. The §3.6 floor table (6654 d; 1/19 → 1.62σ; 1/18 → 1.59). §3.7 values 0.188, 14.8, 49/148/493. M_i = −17.91 (d_L = 135.95 Mpc). 2.13×. 0.008 mag. 3,832 windows → 5.3 d. 23,100; 47,520/38,016/9,504; 688–689 s/day. | none

- **SN 2023ixf, TXT/2404.10487 (FT)** | §1, §5, §7 rows 4-6 | **CORRECT** | :145-157, 196-202, 215, 222-236, 290-303, 849-854. | none

- **2FLGC, TXT/1906.11403 (FT)** | §1, §3, §7 rows 1-3 | **CORRECT** (apart from the cites above) | :426-429, 564-569, 613-639, 765-767, 3492, 3783-3786, 4789. | none

- **Franckowiak, other numbers (FT)** | §7 row 8 | **CORRECT** | :46-47 (21 starts), :238, :240, :352-361, :367-376, P8R2 with PSF types :152-171. | none

- **Ackermann (FT)** | §1, §7 row 12 | **CORRECT** | :294, 401-403, 452-458, 466-470, 672. | none

- **Other literature** | §1, §5, §7 | **CORRECT** | Cheung 2207.02921:50, 158, 172-178. 1408.0735:315-329. 1601.02734:32, 326-334. 2005.05340:1017-1019, 1042. 2211.16537:1112-1115. 1710.05450:142-147. 2403.07975:33, 137-150, 1455-1458. 2401.06666:117-126. 2205.08566:47-58 (abstract). ATel 11808 (<3.5e-8, >100 MeV, 95%, June 19.5–26.0). GCN 46004 and 45941 are LAT follow-ups of IceCube-261020A and IceCube-261012A. | none

- **In-house FXT/FBOT** | §1, §2, §7 | **CORRECT** | FXT:166, 168, 170 (ΔTS 2.71 = ΔlnL 1.355), 228, 241, 245. FBM:79-82, 263-268. README:34. NP:10-11. FCL:77-85. SKILL:307-309, 476-484, 494-509, 628-629, 722, 736-772, 816-824, 942-953. Also stack_utils.py :10-11, 21-30, 50-74, 91; fill_zero_events.py :38, 83-127, 205; FBOT_stack.py :81-86, 105-152, 165, 192-200; FBOT_likelihood_windows.py :213, 311-312, 335-336; the TA lines; CAT B-37 and B-39. | none

- **Logs, sizes, machine** | §4.3, §4.8 | **CORRECT** | All `time -p` values in the three logs. The sums 119.76, 247.53 and 339.58 s. GRB run directory 17,976 KiB. SN directories 522,316–605,164 KiB (535–620 MB SI), srcmaps 80–84% of them. 4.11e5–5.00e5 events/day, 100% SOURCE bit. 40–49 MB/day. FT2 0.40 MB/day. 16 CPUs, 64 GiB, 157 GiB free of 1.8 TiB. | none

- **KL, B0, B1, PLAN, PB** | §2-§6 | **CORRECT** | KL:43-47, 79-84, 98-104, 115-118, 148-150. B0:22, 35, 37. B1:14-31, 43-49, 50-82. PLAN:4-7, 18-19, 24-32, 36, 45-48, 52-58, 63, 69-73. PB:28-30, 62, 71-77, 89-114, 126-131, 144-146, 173-176. | none

- **Two_Breaks and APPROVALS.json** | §6 | **CORRECT** | AgentArchitecture.md:29-41, 68-70, 104, 140, 143, 154, 192. action_event.py:16-19, 48-49, 68-102. Schema additionalProperties false. provenance_stamp.py:38-49 (untracked files excluded today). dep_shas.py:43. live_report.py:142-153, 545-550, 700-716, 1058-1061; step `--approve` re-hashes without comparing (:1215-1216). approval_currency.py:25-38, 302-306. build_report.py:157-164. determinism_probe.py:23. queue_gates.py:33. test_lessons.py:1-12. APPROVALS.json keys status/by/utc/opener/products{path, sha256, manifest_version, step, bytes}, with no provenance block. | none

- **RL code, audits, G, LS, MEM** | §1, §2, §6 | **CORRECT** | identity.py:57-113 (fingerprint lacks dep_set and env_lock), manifests.py:44-54, mirror.py:36, 55-68, 93-96, 130-139 (not imported by the engine), store.py:320-324, common.defs.json:73-77. The YAML contradictions (SN-r1 zmax 90, radius 20, profile UL). PROFILE_GRB-r1.yaml:30-35. split CODEX_REPORT:19-21, 296, 377. codex_findings:10209. MANIFEST fermitools 2.2.0. G photons.py:8-20, analyze.py:23-68, 115-122, tsmaps.py:21-41, repair_floor35.py:42, 49, audit_data.py:33-51, 89, build_pdf_report.py:31, 159. LS:18, 39, 74 (the SOURCE-class domain is in MEM/paper_status.md:28 #3, not LS:6-10). MEM dropouts:26-35, filenames:11-23. | none

- **FSSC pages** | §4.6 | **CORRECT** | Cicerone Operations page: "permit 72 hours" and "in practice … ~12 hours". bti.html: BTIs "reviewed only after the fact"; new spacecraft files supersede the old ones. | none

**Counts (list items; grouped items count once):** CORRECT 15 · WRONG 14 · UNSUPPORTED 13.

**What matters most:**
- The Franckowiak off-time windows are reversed.
- The Ackermann ×88 uses the wrong degrees of freedom; it is ×17.4.
- D27 reintroduces bug B-31: FXT's 1.8σ is already right.
- P4 storage omits the daily all-sky ltcubes, about 1.76 TB for the mission.
- The P9 flux band default is 0.1–300 GeV, not 0.1–100 GeV.
- §7 row 10 is stale against REPORT_phase0.md.