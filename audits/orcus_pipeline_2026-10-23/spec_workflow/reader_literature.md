# Fermi-LAT analyses in the literature for each Orcus transient class: windows, methods, products, detections, and whether to run on every alert

I kept to the read-only rule for project files, with one exception the rule covers. My first three WebFetch calls on arXiv PDFs saved copies under /Users/salim without my asking. The papers are 1710.04736, 1506.01647 and 2401.06666, and they are at:
- /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/tool-results/webfetch-*.pdf

I did not delete them, because the rules forbid deletes. After that I downloaded every PDF with curl into the scratchpad instead.

**How each source was read:**
- **FT (full text):** pdftotext of the arXiv PDF, and I read the relevant sections. Line refs "txt:N" point to /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/txt/<arXivID>.txt.
- **AB:** abstract only.
- **SN:** web-search snippet only.

## 0. What Superphot+ actually outputs
Source: de Soto et al., arXiv:2403.07975 (FT).

- **Five classes:** SN Ia, SN II, SN Ib/c, SN IIn and SLSN-I (abstract, txt:30-33). The training set is 6,061 ZTF SNe.
- **Subclasses folded into those five:**
  - SN Ia includes 91T-like, 91bg-like and Ia-CSM (txt:254-255, 1363).
  - SN Ib/c includes Ic-BL and Ca-rich Ib (txt:266-268).
  - SN II includes IIP and IIL.
  - SN IIn includes SLSN-II (txt:290-296).
- **Excluded from training:** TDE, LBV, IIb, Iax and Ibn were pruned; AGN, CV, nova and others were dropped entirely (Table 1, txt:137-148).
- **Contamination:** TDEs tend to be labelled SLSN-I. The predicted SLSN-I class has the heaviest contamination, 12.8% (txt:1455-1458).
- **Performance:** F1 = 0.61 and accuracy 0.83 without redshift; 0.71 and 0.88 with it. It runs in real time on ANTARES (abstract).
- **Consequence:** Superphot+ can deliver SLSN-I, IIn, Ibc (including Ic-BL) and II. It cannot deliver Ia-CSM separately, TDEs, LFBOTs, novae, kilonovae or afterglows.

## 1. GRBs (GBM, Swift or EP localized): prompt and extended emission

**Papers:**
- 2FLGC, arXiv:1906.11403 (FT; DOI 10.3847/1538-4357/ab1d4e).
- Upper limits for GBM bursts, arXiv:1201.3948 (FT).
- Stacking, arXiv:2603.09179 (FT).

**Windows:**
- 2FLGC data span: −600 s to +100 ks, 0.1–100 GeV, ROI 12° (8° for 13 GRBs) (§2.3, txt:426-429).
- LAT Transient Factory (LTF) detection windows: T0 to T0+10, 100, 500, 4000 and 10000 s (txt:564-566).
- Spectral intervals: GBM [T05, T95]; LTF [T0, Tmax]; LAT [T_LAT,0, T_LAT,1]; EXT [T_GBM,95, T_LAT,1] (Table 1, txt:735-745).
- Light curves: 48 log bins from 0.01 s to 50 ks, merged until each bin has at least 3 events with p > 0.9 (txt:763-768).
- Upper limits for non-detected bursts (1201.3948): 30 s, 100 s and T100, in 0.1–10 GeV, for 288 GBM GRBs (txt:274-276, 434-437).
- Stacking (2603.09179): T0 + [0,10], [10,100], [100,1e3], [1e3,1e4] and [1e4,5e4] s (txt:142-151, 166).

**Analysis:**
- Unbinned likelihood TS, plus a TS finding-map whose grid size depends on the triggering instrument: 32° for GBM, 1.6° for Swift/INTEGRAL, 5° for IPN.
- Localization with gtfindsrc and photon probabilities with gtsrcprob.
- Detection needs TS plus N(p > 0.9) ≥ 3 (txt:640-641).
- Trials: n_trw = 110 for GBM, 12.28 for IPN, 1.25 for Swift/INTEGRAL. Across triggers they apply the Benjamini–Hochberg false-discovery-rate procedure (txt:614-639).
- A 95% profile upper limit is computed when TS < 10 (txt:773).
- LAT Low-Energy (LLE) events, 30 MeV–1 GeV, are searched with Bayesian blocks at p0 = 1e-3 (§3.4).

**Products:** TS, position, onset, duration T_LAT,100, light curves, spectra per interval, the highest-energy photon, and upper limits.

**Detections:** yes. The catalogue has 186 GRBs in 10 yr, 169 of them above 100 MeV (abstract). It reports delays above 1 ks and durations above 10 ks.

**Gap in our engine:** our GRB channel (T0−300 s to T0+1000 s) covers only LTF's first three windows. It misses the 4 ks and 10 ks windows and the EXT interval.

**Verdict:** run on every alert that has LAT exposure. The windows are cheap and the class has routine detections. Note that the LAT team already posts detection circulars (for example GCN 45721 and 45162), so our added value is uniform upper limits plus EXT and stacking.

## 2. Optical and orphan afterglows (ZTF, Rubin)

**Papers:**
- Ho et al. 2022, arXiv:2201.12366 (FT, abstract plus parts).
- I found no dedicated LAT search of optically discovered afterglows in three web searches.

**What exists:**
- Ho et al. found 7 afterglow-like ZTF transients. Four had a post-facto long GRB (GRB 200524A, 210204A, 210212B and 210610B); three were orphans (AT2020blt, AT2021any and AT2021lfa) (txt:74-84).
- Their GRB search used the GBM burst catalogue, the GBM subthreshold list, Swift and the GCN archive (txt:440-450).
- AT2020kym matched LAT GRB 200524A. Its offset was 0.151° from the LAT position, and the trigger came 1.8 h before the first ZTF detection (txt:340-355).

**Windows, analysis, products:** no published LAT convention (UNKNOWN). In practice the window is the bracket from last non-detection to first detection, which can last days at survey cadence. ZTF cadence is about 2 days (2403.07975 txt:110-114).

**Detection:** only through the associated GRB.

**Verdict:** run on every candidate, because the class is rare. The analysis should be (a) a sliding LTF-style search for a missed LAT GRB inside the bracket and (b) 1e5–1e6 s afterglow windows. Windows shorter than the bracket mean nothing.

## 3. Einstein Probe fast X-ray transients

**Papers:**
- Our own FXT manuscript (in prep): /Users/salim/Desktop/Projects/FXTs/FXT_LAT_draft/FXT_ms_canonical.tex.
- Zhang et al. 2025, arXiv:2506.05920, searched keV–MeV only (GECAM, GBM, HXMT). It covered 63 EP events and found 12 above threshold and 2 subthreshold (cited at tex:67).
- I found no external LAT population paper.

**Windows:** post-trigger 10, 1e2, 1e3, 1e4 and 1e5 s, each with a symmetric pre-trigger window. Selection is unbinned, 0.1–100 GeV, 10° ROI, zmax 100° (tex:166).

**Analysis:**
- Profile-likelihood upper limits at ΔTS 2.71 (tex:170).
- Class stacks (tex:175-179).
- Triplets within 1° with a 1-yr cap and Erlang-2 statistics (tex:190-197).

**Products:** per-window upper limits, class stacks, SEDs, L_γ/L_X ratios and a triplet table.

**Detections:** none among 130 FXTs. The maximum is TS 14.7 for EP250901a at 1e4 s, which is 1.8σ after 650 trials (tex:228). Triplets reach 3.3σ pre-trial and 1.6σ post-trial (tex:245).
- tex:241 says EP241025a/GRB 241025A is detected at TS 42 in the 100 s window, citing Chen2026, which is arXiv:2603.09179.
- **Possible miscitation:** the extracted text of 2603.09179v1 contains no match for "241025", "EP24" or "Einstein". I could not find a LAT GCN for this burst either. This claim is UNVERIFIED.

**Verdict:** run the short 10 s–1e5 s ladder on every EP alert. It is cheap, the zero-count windows give exposure-only limits, and the results feed a stack. Deep follow-up only for GRB-associated or very nearby events: the luminosity limits only constrain the nearest objects, for example L ≲ 3e42 erg/s for XRT 130822 at z = 0.0066 (tex:234).

## 4. SLSNe-I

**Papers:**
- LAT Collaboration 2026, arXiv:2605.29909.
- Crnogorčević et al. 2026, arXiv:2604.16595.
- Li et al. 2024, arXiv:2407.05968.
- All three are taken from our local comparison report: /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/lat_compare_report.md (cited as "report").
- Renault-Tinacci et al. 2018, arXiv:1708.08971 (FT).
- VERITAS + LAT on SN2015bn and SN2017egm, arXiv:2302.06686 (title only).

**Windows:**
- LAT Collaboration: 1 yr from discovery (MJD 57896), plus a Bayesian block MJD 57939–58051 (112 d) (report:48).
- Crnogorčević: [t0+0.5, t0+3]·t_BH(1+z), with control windows [t0−3, t0−0.5]·t_BH(1+z) (report:48, 133).
- Li: a post-hoc 4-month window, MJD 57957–58080 (report:48).
- Renault-Tinacci: from t_peak − 1 month to t_peak + 3 months, 6 months, 1 yr and 2 yr (txt:288-298).

**Analysis:**
- Binned likelihood TS with Helene 95% upper limits; 6-month and 15-day light curves; localization; trials ×6 (report:47-53).
- Crnogorčević builds a 2D (N0, Γ) grid TS, a joint likelihood with 6 weightings and a hierarchical η model (report:134-136).
- Renault-Tinacci uses individual fits plus a joint likelihood with N_trials = 1800 (txt:249-250).

**Products:** TS, Γ, N0, L_γ, η, upper limits, and a stacked L limit. The Renault-Tinacci stack gives L < 9.1e41 erg/s above 600 MeV for 45 SLSNe (abstract).

**Detections:**
- SN 2017egm only, at 135 Mpc (FBOT_ms_v7.tex:803). LAT finds TS 33 in the block. The 1-yr result is 4.7σ post-trial (report:91-94, 180).
- Across papers TS ranges from 19.5 to 39.1 depending on window and threshold (report:22).
- The Crnogorčević joint stack of 223 SLSNe gives TS_max = 0 (report:138).

**Verdict:** targeted subset. Run individual long-window fits only on confirmed nearby objects; the LAT Collaboration used "6 SLSNe within 200 Mpc" (report:58). Put every other SLSN into a pre-registered t_BH stack.
- A Superphot+ SLSN-I label alone is not enough: 12.8% of predicted SLSN-I come from rarer classes and TDEs are grouped into it.
- The ZTF26aaujcck case shows the label can conflict with the redshift.

## 5. Interacting SNe (IIn, Ia-CSM)

**Papers:**
- Ackermann et al. 2015, arXiv:1506.01647 (FT).
- Murase et al. 2019, arXiv:1807.01460 (AB), a reanalysis of SN 2010jl.
- iPTF14hls, arXiv:1712.01043 (FT).
- Ia-CSM: I found no LAT paper (UNKNOWN). Superphot+ folds Ia-CSM into its SN Ia class.

**Windows:**
- 147 SNe IIn, 0.1–300 GeV. Each SN gets 1 yr starting 30 d before the optical peak, or before detection when no peak is known (txt:401-403).
- A joint likelihood of the 16 closest or brightest SNe uses 1 yr, 6 months and 3 months (txt:634, 672).
- SN 2010jl was extended to 4.5 yr (abstract).

**Analysis:**
- Binned likelihood in a 20°×20° ROI (txt:413).
- Random-sky null from 1140 ROIs (txt:452-458).
- Joint likelihood (stacking).

**Products:** flux and luminosity upper limits, and L_γ/L_opt limits.

**Detections:**
- None in the Ackermann sample. The maximum TS is 14.4, with p = 0.0065 pre-trial and 0.6 post-trial (txt:466-469).
- iPTF14hls (a peculiar SN) has a tentative variable source with TS ~53 and Γ = 2.03 ± 0.16. It appears about 300 d after explosion and lasts about 850 d. A blazar candidate lies in the error circle (txt:111-120, 186-189).

**Verdict:** targeted subset, nearby and spectroscopically confirmed IIn. Feed all IIn into a 3-month/6-month/1-yr stack. Each object costs a 1-yr binned fit, and 147 objects gave a null result.

## 6. Nearby core-collapse SNe (II, Ibc, Ic-BL)

**Papers:**
- SN 2023ixf, arXiv:2404.10487 (FT).
- SN 2004dj, arXiv:2003.04795 (FT).
- Ib/c prompt search for axion-like-particle bursts, arXiv:2006.06722 (PRL 124, 231101; AB).
- Ic-BL is covered through GRB-SNe. I found no LAT paper on Ic-BL alone.

**Windows for SN 2023ixf:**
- T0 to T0+31 d, plus 1, 3, 5, 7 and 14 d. zmax 90°, Γ = 2 (txt:152-156).
- Light curves in 1, 3 and 7 d bins (txt:215).
- The LAT could not see the position at T0. It entered the field of view at T0+4.8 ks (txt:234-236).
- Triplets within 1° over 14.9 yr of data, and the shortest triplet within 14 d (txt:217-230, 297-299).

**Products:** luminosity limits L(>100 MeV) < 8.4e40 to 4.8e41 erg/s at 6.85 Mpc; the maximum TS is 4.8 and 4.9, on days 3 and 24 (txt:211-224).

**Detections:** none secure. SN 2004dj (a IIP) shows a fading source in an 11.4-yr serendipitous survey. Its variability significance is 3.3σ with 4 bins and 2.7σ with 8 bins, and the energy is about 6e47 erg (abstract; txt:194-198).

**Verdict:** targeted subset only.
- Run the individual 1–31 d ladder and triplets only on the nearest events. Even at 6.85 Mpc there was no detection, and flux falls as d⁻².
- Run the GRB-style ladder on Ic-BL only when the explosion epoch is known to within about 1 day.
- Do not run on every SN II, which is Superphot+'s largest class.

## 7. TDEs, including jetted ones

**Papers:**
- Peng et al. 2016, arXiv:1601.02734 (FT).
- Stein et al. 2021 on AT2019dsg, arXiv:2005.05340 (FT).
- Pasham et al. on AT2022cmc, arXiv:2211.16537 (FT, LAT section).
- Peng et al. 2022, Universe 8, 433 (SN only).

**Windows:**
- Peng 2016: 0–1e5 s, 1e5–1e6 s and 1e6–1e7 s after the BAT trigger, in 0.1–10 GeV (Table 1, txt:326-334).
- AT2019dsg:
  - G1: 2019 Apr 4 – Aug 12 (130 d).
  - G2: Aug 12 – Nov 20.
  - G3: Apr 4 – 2020 Jan 31.
  - Plus 1 day and 1 month before the neutrino arrival (txt:1016-1043).
- AT2022cmc: one 24 h window on days 15–16 (txt:1111-1116).

**Analysis:** likelihood TS and Γ = 2 upper limits. AT2019dsg used a binned 15° ROI, 0.1–800 GeV, zmax 90°.

**Products:** flux and fluence upper limits.
- The LAT fluence is less than 1% of the X-ray fluence for jetted TDEs (abstract).
- ASASSN-14li: L ≤ 4.4e42 erg/s over the first 1e7 s.
- AT2019dsg: TS = 0 in all windows.
- AT2022cmc: upper limit 2.76e-7 ph/cm²/s.

**Detections:** none.

**Verdict:** targeted subset. Run the full ladder (0–1e7 s plus months-long windows) on jetted, X-ray-loud or neutrino-coincident TDEs. Optical TDEs only enter a stack. Superphot+ does not label TDEs, so another classifier is needed.

## 8. LFBOTs (AT2018cow-like)

**Papers:**
- ATel 11808 (Kocevski; fetched).
- Our FBOT manuscript (in prep): /Users/salim/Desktop/Projects/FBOTs_LAT/paper/FBOT_ms_v7.tex.
- Fang et al. 2019, arXiv:1812.11673, via the local README.

**Windows:**
- ATel: 2018 June 19.5–26.0, with an upper limit of 3.5e-8 ph/cm²/s above 100 MeV at 95%. On June 23 alone the limit is 8e-8.
- The FBOT manuscript quotes these dates as "days 3.1–9.6" (tex:149), which implies an anchor of June 16.4.
- Our manuscript: 10 s to 1e7 s, pre and post (tex:265-268). It adds 5-day aperture light curves and a 1-yr photon-cluster search (tex:468-520).

**Products:** a 13-LFBOT stack with F95 < 8.2e-13 erg/cm²/s and L < 4.1e42 erg/s (tex:81-82).

**Detections:** none.

**Physics note:** by our own evaluation of Fang's Eq. 30, the γγ opacity reaches 1 at about 404 d for P_i = 9.1 ms. That argues for a window later than 1 yr (literature/README.md:34, 53-57).

**Verdict:** run on every confirmed LFBOT, because the class is rare. Add a late window beyond 1 yr. Superphot+ has no FBOT class.

## 9. Classical novae

**Papers:**
- Ackermann et al. 2014, arXiv:1408.0735 (FT).
- Cheung et al. 2016, arXiv:1605.04216 (AB).
- Franckowiak et al. 2018, arXiv:1710.04736 (FT).
- Cheung et al. 2022 on RS Oph, arXiv:2207.02921 (AB).

**Windows:**
- Ackermann 2014: daily bins. Detections last 17–27 d above 2σ (txt:99); the abstract describes them as 2–3 week sources.
- Cheung 2016: onset about 2 d after the optical peak; emission lasts 39–55 d.
- Franckowiak 2018: a 15-d window in 2-d steps from −20 to +20 d around the optical peak. Off-time control comes from the −60/+75 d regions.
- Zenith cuts by PSF type: PSF0 at 100° but only from 1 GeV, PSF1 and PSF2 at 85°, PSF3 at 90° (txt:150-165).

**Analysis:** binned likelihood. A trials-corrected 2σ result needs TS_max > 18.0. The stack is a plain sum of TS over 69 novae, giving TS_sum = 249.5 (txt:355-376).

**Products:** fluxes, upper limits, SEDs, durations and total energy.

**Detections:** yes.
- 26 definitive plus 5 possible LAT novae, per the Mukai list updated 2026-02-25.
- RS Oph peaked at about 6e-6 ph/cm²/s, starting on day 0.745, and was detected until day 45.

**Verdict:** run on every Galactic nova alert. It is the only class here with routine detections. Two caveats: Superphot+ excludes novae, and it is UNKNOWN whether Orcus brokers deliver them.

## 10. Kilonovae and GW counterparts

**Papers:**
- GW150914, arXiv:1602.04488 (FT).
- Racusin et al. 2017, arXiv:1606.04901 (FT).
- GW170817, arXiv:1710.05450 (FT).
- GRB 211211A, arXiv:2205.08566 (AB).
- I found no LAT O3 paper (UNKNOWN).

**Windows:**
- GW150914: t_GW+4442–4867 s. A long-baseline search covers 2 months centred on t_GW in 10 ks bins, with TS maps over 9 ROIs. Automatic Science Processing (ASP) runs on 6 h, 24 h and 7 d; FAVA runs on 7 d.
- Racusin: fixed windows 0–8 ks and 0–10 ks; adaptive windows 130–4500 s and 350–2900 s; FAVA over ±1 week (Table 1, txt:340-350).
- GW170817: t_GW+1153 to +2027 s, with an upper limit of 4.5e-10 erg/cm²/s in 0.1–1 GeV. Per-passage limits run from t−1 d to t+45 d. The 9-yr upper limit is 1.32e-12 (txt:121-178).

**Analysis:** likelihood. Upper limits are Bayesian and marginalized over the GW sky map.

**Detections:** none for a GW event. GRB 211211A, with its kilonova, showed GeV emission above 5σ from 1e3 s, with a plateau at about 5e-10 erg/cm²/s lasting about 2e4 s.

**Gap in Orcus:** the Orcus GCN streams listed in the context include no LVK stream.

**Verdict:** run on every BNS or NSBH alert, once a GW stream exists. Run on kilonova-only alerts only when the merger time is known.

## 11. IceCube neutrino alerts

**Paper:** Garrappa et al. 2024, arXiv:2401.06666 (FT).

**Windows:** all are before T0, unlike every other class.
- 1 day before T0.
- 1 month before T0.
- The full mission up to T0.
- After a detection, a light curve starting 1 yr before T0 (txt:110-150).

**Analysis:** binned likelihood, 0.1 GeV–1 TeV, ROI of at least 15°×15°, with Sun cuts. It also searches for new sources.

**Coverage:** the 1.0 alert system issued 21 alerts; the 2.0 system issued 101 (37 Gold, 64 Bronze).

**Products and detections:** 19 new sources above 4σ were found. TXS 0506+056 is the landmark coincidence.

**Verdict:** this is already done for every alert. The LAT team posts a GCN for each one (for example 46004 and 45941). We should consume their results rather than duplicate them, and run class-specific searches only on optical transients inside the error region, as Stein et al. did.

## Cross-cutting points for the pipeline

**Our triplet search:**
- Published triplet uses: FRBs over 10–1e4 s (arXiv:2305.09428 txt:436-440), SN 2023ixf over 14 d, and FXTs with a 1-yr cap.
- The analytic Erlang p-value overstates significance. A same-position control null cannot go beyond about 1.5σ (SKILL_lat_transient_search.md:766-772). This matters because our triplet search has no false-alarm calibration.

**Engine gaps:**
- The GRB channel lacks the 4 ks, 10 ks and EXT windows.
- The SN channel lacks stacking and control windows (report:24).