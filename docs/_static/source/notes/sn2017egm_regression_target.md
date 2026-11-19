# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)

**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
**A&A 709, A229 (2026)**, arXiv:2605.29909. Received 2025-12-12, accepted 2026-03-07.
Extraction made from the arXiv HTML full text (LaTeXML rendering, generated 2026-05-28). Quotes are verbatim from that HTML; **section numbers are given instead of page numbers** (the HTML rendering carries no journal pagination).

**Context/earlier-claim source:** Li, Liang, Liao, Lei & Fan, "Evidence for GeV emission of the superluminous supernova SN 2017egm", **Phys. Rev. Lett. 136, 111402 (2026)**, arXiv:2407.05968. (Referred to as "Li et al. (2026)" throughout the A&A paper.)

**Rendering quirk to be aware of:** in the arXiv HTML, several in-text references read "Fig. 15" (e.g., "as is shown in Fig. 15"); these resolve to the figure whose caption is "Figure 3" (the 15-day light-curve / magnetar-model comparison figure). This is a LaTeXML cross-reference artifact, not a 15th figure.

---

## 1. Position and host galaxy

Table 1 ("Sample of nearby (< 200 Mpc) SLSNe used in this study...", Sect. 2.1) lists for SN 2017egm:

| Name | Type | RA (deg) | Dec (deg) | Discovery date | z | Distance | Peak Mag (r) | Peak date (MJD) | Fermi-LAT TS |
|---|---|---|---|---|---|---|---|---|---|
| SN 2017egm | I | **154.773** | **46.453** | 2017-05-23 | 0.0307 | 135 Mpc | −20.9 | 57926.4 | 25.7 |

Host galaxy — verbatim (Sect. 1):

> "The host galaxy of SN 2017egm (NGC 3191) is a massive, metal-rich spiral galaxy, in contrast with most Type I SLSNe, which are mostly found in metal-poor dwarf galaxies (Nicholl et al., 2017)."

Discovery — verbatim (Sect. 1):

> "SN 2017egm was first reported by the Gaia telescope as Gaia17biu on May 23, 2017. At a redshift of z=0.03 (135 Mpc ...), it was the closest type I SLSNe at the time of detection"

The LAT analyses are run **at the SN optical position** (Table 1 note: "The TS of a putative γ-ray signal was evaluated with a Fermi-LAT analysis at the SN optical position"). The best-fit γ-ray localization (Sect. 3.3) is:

> "The best localization is at RAJ2000=154.81°, DecJ2000=46.41° (∼0.05° from the optical position; see also Sect. 4) with a 95% error radius of 0.12°."

(For comparison, Li et al. (2026) quote the SN optical position as RA=154.79°, Dec=46.40° and a γ-ray localization 95% error radius of 0.18° — from the Li et al. arXiv HTML, summarized retrieval; see Sect. 6 below.)

## 2. Explosion / discovery epoch T0

The paper anchors T0 to the **discovery date**, MJD 57896 = 2017-05-23. Verbatim (Appendix B):

> "As in Sects. 3 and 5.2, T0 is set to the discovery time (57896 MJD)."

Figure 3 caption states (verbatim):

> "Hereafter the T0 value is taken at the discovery date 23 of March 2017."

**Note:** "23 of March 2017" is an apparent typo **in the paper itself** (checked against the raw HTML); the discovery date given everywhere else (Table 1, Sect. 1, Appendix B) is 2017-05-23, and MJD 57896 = 2017-05-23. Use **T0 = MJD 57896 (2017-05-23)**.

Optical r-band peak (Sect. 2.2, verbatim): "Using Gaussian process interpolation we obtained the r band peak epoch of SN 2017egm to be MJD 57926.4±1."

The paper uses "post-explosion" and "post-discovery" loosely interchangeably; all quoted day offsets ("~50 days", "~120 days", "~130 days") are measured from T0 = MJD 57896. (With that T0, the Bayesian block spans days 43–155; the abstract rounds this to "between 50 and 160 days after explosion".)

## 3. LAT analysis configuration (Sect. 2.3 unless noted)

Energy range and event class — verbatim:

> "we performed two different types of Fermi-LAT light curve analyses in the 100 MeV – 100 GeV energy range. A first one spanning the entire dataset available (16.5 years; 2008-08-05 to 2025-02-05) with a time bin of 6 months using Pass8 R3 SOURCE events (Atwood et al., 2013; Bruel et al., 2018)."

> "Then a second light curve with finer 15-day time bins over 20 months around the SN (2 months before and 18 months after) is produced for the interesting candidates."

Summed likelihood over PSF event types, with the zenith cuts — verbatim:

> "We performed a summed likelihood with 4 components: three components (PSF1, PSF2, and PSF3) in the 100 MeV – 1 GeV energy range, with a zenith angle cut of <90° and a single component above 1 GeV with all event types and a broader maximum zenith angle cut of 105°."

(Note: the preceding sentence says they "jointly fit events with different angular reconstruction quality (the so called PSF0 to PSF3 event types)"; PSF0 is dropped below 1 GeV per the quote above.)

Binning, ROI, tools, energy dispersion — verbatim:

> "We performed a binned analysis within a region of interest (ROI) of 10°×10° centered at the SLSN optical position with 8 energy bins per decade, and spatial bins of 0.05°. The data reduction was performed using the LAT Fermitools version 2.4.0 and fermipy (Wood et al., 2017) version 1.4."

> "we used the science tools parameter edisp_bins = −2."

Diffuse and catalog background model — verbatim:

> "The Galactic diffuse emission was modeled by the standard file gll_iem_v07.fits (Acero et al., 2016) and the isotropic diffuse emission were described by the tabulated model in iso_P8R3_SOURCE_V3_v1.txt."

> "our starting point is the latest release of the Fermi-LAT catalog (4FGL-DR4), which is based on 14 years of data (Abdollahi et al., 2022; Ballet et al., 2023). We added all sources up to a distance of 15° from the center of the ROI."

Fitting procedure — verbatim:

> "We then used the optimize function of fermipy ... Finally we performed another fit leaving only the normalization of the nearby sources (<3°) free to vary, together with the isotropic and diffuse components."

Target source hypothesis — verbatim:

> "we added a point source to the sky model at the optical SN position with a simple power-law spectrum E^−Γ with a fixed spectral index of Γ=2."

Light-curve fitting — verbatim:

> "we performed our light curve analysis with the lightcurve function of fermipy with 6-month and 15-day time bins where the Galactic diffuse background normalization is frozen to the best-fit value of the full time period. In order to accommodate variable sources in the ROI over time (other than our target), the normalization was set free for any source reaching TS>16 in any time bin."

Upper limits: Bayesian (Helene 1983) via `IntegralUpperLimit.calc_int`; "upper limits at a 95% confidence level are reported for detections with TS<4 and flux points otherwise."

### Time windows analyzed

1. **Fixed discovery window (trial-minimizing detection window):** "a fixed time window (T_SN ⟹ T_SN + 12 months), and with a fixed spectral index of 2.0" (Sect. 3). With T0 = MJD 57896 this is **MJD 57896 → ~58261**.
2. **Long-term light curve:** 6-month bins over 16 yr; figure spans Fermi launch to Aug 2024; dataset given as 2008-08-05 to 2025-02-05 (Sects. 2.3, 3.1).
3. **Refined light curve:** 15-day bins, "starting 2 months before the SN explosion and extending to 18 months after" (Sect. 3.2), i.e., approx. MJD 57835 → 58443 (the paper's own block edges below imply the binning grid runs 57835 → 58482).
4. **Bayesian-block detection window (the "50–160 d" window)** — verbatim (Sect. 3.2):

> "A total of three blocks are found: two non-detections and a γ-ray signal well represented by a single block from 57939 MJD (2017-07-05) to 58051 MJD (2017-10-25) for a total duration of 112 days."

5. **Spectral-analysis window** = the 112-day block, with (Sect. 3.3, verbatim): "the level of Galactic diffuse emission cannot be well constrained, and its normalization is fixed to the best-fit value derived from the 20-month analysis (norm=0.89). The isotropic diffuse emission and the normalization of the brightest source 4FGL J1015.0+4926 in the ROI was set free."

## 4. Reported detection

Abstract — verbatim:

> "Among the sample, only SN 2017egm shows significant γ-ray emission, with likelihood test statistic (TS) values of 26-33 (i.e., >5σ) depending on the adopted time window. The signal arises between 50 and 160 days after explosion and is well described by a power-law spectrum with index Γ=2.17±0.23."

Fixed one-year window (Sect. 3) — verbatim:

> "only SN 2017egm shows a significant γ-ray emission within the first year with a TS of 25.7 corresponding to ∼5σ pretrial for one degree of freedom (the normalization) and 4.7σ post-trial considering that six SLSNe were tested. When the spectral index is let free (2 degrees of freedom) for SN 2017egm, the best fitted index is 2.1±0.2 for a TS of 28.1, which also corresponds to ∼5σ."

15-day light curve (Sect. 3.2) — verbatim:

> "no signal is detected within the first ∼50 days after the explosion. Then the γ-ray emission rises, reaching a peak significance of TS∼22 at T∼130 days post-explosion."

(Also Sect. 3.2: the finer light curve "confirms the detection of a delayed γ-ray emission that peaks approximately 120 days after the SN explosion".)

Bayesian-block window (Sect. 3.3) — verbatim:

> "Assuming a power-law spectral model, the likelihood analysis results in a significance of TS=33 for SN 2017egm when the position is fixed at the SN optical position. With two degrees of freedom for the source (normalization and spectral index), this corresponds to a 5.4σ detection."

Spectral parameters (Sect. 3.3) — verbatim:

> "The SN best-fit spectral model parameters are Γ=2.17±0.23 and a normalization N0=(0.82±0.22)×10^−12 cm−2 s−1 MeV−1 for a reference energy of 1 GeV."

> "We tested for spectral curvature with an exponential cutoff power-law model, which resulted in a marginal likelihood improvement of ΔlogL∼3."

Robustness to single photon (Sect. 3.3) — verbatim:

> "in the Bayesian block time interval, one photon of high energy (E= 6.8 GeV) has a high association probability (0.94) ... we performed a likelihood analysis where this single photon is removed. This resulted in a TS=25 (instead of 33) indicating that most of the significance does not depend on a single photon."

Conclusions (Sect. 8, item 1) — verbatim:

> "We found the likelihood TS to be TS=26 in a fixed one-year time window post-explosion or TS=33 in the Bayesian time block. Both TS are reported assuming a position fixed to the SN optical one. The optimal time window starts ∼50 days after the explosion and lasts for 112 days up to late October of the same year."

### Associated photons (Appendix A, Table 2)

Table 2 caption (verbatim): "Arrival time, energy, and distance from the nominal optical position of SN 2017egm for the list of events shown in Fig. 4 with an association probability larger than 50%. Time is provided in mission elapsed time (MET)." — **12 events** are listed over the 20-month window:

| MET (s) | Prob. | Energy (GeV) | Dist. (deg) |
|---|---|---|---|
| 514977340.8 | 0.72 | 2.34 | 0.071 |
| 525330848.1 | 0.57 | 0.76 | 0.053 |
| 527775943.4 | 0.57 | 3.55 | 0.213 |
| 527900219.8 | 0.71 | 1.74 | 0.142 |
| 529193069.7 | 0.95 | 6.87 | 0.056 |
| 529535373.0 | 0.58 | 1.56 | 0.045 |
| 530258550.6 | 0.84 | 2.07 | 0.016 |
| 533858313.2 | 0.91 | 6.41 | 0.054 |
| 548673784.0 | 0.87 | 3.05 | 0.087 |
| 559162934.5 | 0.67 | 2.03 | 0.151 |
| 563875293.0 | 0.80 | 2.52 | 0.121 |
| 566353118.7 | 0.66 | 1.89 | 0.180 |

DERIVED (my MET→UTC conversion, not stated in the paper): 6 of the 12 events (MET ≈ 525.33e6 – 530.26e6) fall inside the Bayesian block MJD 57939–58051; the first event (MET 514977340.8 ≈ 2017-04-27) precedes T0 and lies in the "2 months before" part of the light-curve window. Treat these date assignments as approximate (leap-second-level accuracy only).

### SED points (Appendix A, Table 3; Bayesian-block interval, Γ=2 fixed per bin)

Caption (verbatim): "Fermi-LAT energy flux data points in the time interval defined by the Bayesian block algorithm (2017-07-05 to 2017-10-25) ... errors in parenthesis are statistical and at the 1σ level, while upper limits are provided at 2σ level."

| E (GeV) [band] | E²dN/dE (10⁻¹² erg cm⁻² s⁻¹) | TS |
|---|---|---|
| 0.19 (0.10–0.37) | 1.07 (−0.99, +1.06) | 1.2 |
| 0.72 (0.37–1.39) | 1.72 (−0.54, +0.63) | 18.2 |
| 2.68 (1.39–5.18) | 1.27 (−0.58, +0.72) | 11.6 |
| 10.00 (5.18–19.31) | 0.76 (−0.59, +0.98) | 5.5 |
| 37.28 (19.31–71.97) | <3.8 | 0.0 |

### Flux / luminosity

- The paper quotes the power-law **normalization** (above) rather than an integrated photon/energy flux for its own analysis. **DERIVED (not in paper):** integrating N0=(0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹, Γ=2.17 over 0.1–100 GeV gives photon flux ≈ 1.0×10⁻⁸ ph cm⁻² s⁻¹ and energy flux ≈ 8×10⁻¹² erg cm⁻² s⁻¹, i.e., L_γ ≈ 1.7×10⁴³ erg s⁻¹ at 135 Mpc (~25% statistical uncertainty from N0 alone). Consistent with the paper's statement (Sect. 5.2, verbatim): "one can compare the energy radiated in optical and in γ-rays at ∼100 days post-SN explosion, which in our case yields Lγ/Lopt∼1 for simultaneous observations".
- For context, Li et al. (2026) quote (their paper, 0.5–500 GeV): flux (1.9±0.6)×10⁻⁹ ph cm⁻² s⁻¹ and isotropic luminosity (9.0±2.4)×10⁴² erg s⁻¹. (Retrieved from the Li et al. arXiv HTML via summarization — treat exact wording as UNVERIFIED verbatim, numbers cross-checked against the A&A paper where overlapping.)

## 5. Upper limits in other windows / targets

- Other five SLSNe in the sample (SN 2018bsz, SN 2019ieh, SN 2020wnt, SN 2021adxl, SN 2022mma): one-year-window TS values in Table 1 are 0, 5.9, 0, 2.2, 0. Sect. 3.1 (verbatim): "besides SN 2017egm, no time bin with TS>4 is observed for other targets". For SN 2019ieh (Sect. 3): "we changed it to 1.5 (2.5), which resulted in a TS of 9.6 (4.3) for SN 2019ieh" and (Sect. 3.1) "the light curve with 6 month time bins confirms that there is no significant emission."
- SN 2017egm non-detection blocks (Sect. 3.2, verbatim): "We computed upper limits for the blocks with non-detections. The first corresponds to a single bin prior to the γ-ray emission (from MJD 57835 to 57939), while the last block is divided in two bins (MJD 58051 to 58192 and MJD 58239 to 58482) as per the coverage limitations owing to recovery from the failure of one of the solar array rotator drives on Fermi." **Numeric UL values for these blocks are shown only in the figure (Fig. 3), not tabulated — UNVERIFIED numerically.**
- Highest SED band UL: <3.8×10⁻¹² erg cm⁻² s⁻¹ (2σ, 19.31–71.97 GeV; Table 3).
- Late-time constraint (Sect. 5.1, verbatim): "this is not possible for SN 2017egm, as the upper limits derived at later times are not sufficiently constraining."
- All light-curve ULs are 95% CL, Bayesian (Helene 1983), reported when TS<4.

## 6. Relation to the earlier Li et al. (2026) claim

Overall: **agreement / confirmation**, with quantitative differences attributed to setup. Sect. 3.4 (verbatim):

> "Our detailed study confirms the evidence found by Li et al. (2026). We note that there are some variations in the analysis setup such as energy range, time range, and spatial binning size that could explain some of the differences in TS that are observed. In particular their 1-year analysis (shown in their Fig. S2) starts on August 4, 2017, and yields a TS=23.8. As our Bayesian block analysis yields a starting date on July 5, 2017, we can assume that some signal is lost by starting in August. This difference and the fact that we carry out a joint likelihood with PSF event type (i.e., a more sensitive analysis) might explain the slight differences observed."

> "Concerning the spectral parameters obtained in this study (Γ=2.17±0.23), they indicate a marginally harder spectrum compared to those reported by Li et al. (2026) of Γ=2.6±0.4. This difference may be attributed to the differing energy ranges employed; 0.5–500 GeV in the aforementioned study, whereas our analysis was conducted within the 0.1–100 GeV range. If we reproduce the same energy range of their analysis, we obtain similar results (Γ=2.6±0.3)."

Localization (Sect. 3.3, verbatim): "This localization is compatible with the position reported in Li et al. (2026) with a slightly smaller 95% error compared to their study (0.18°)."

Conclusions (Sect. 8, verbatim): "From the targets in our sample, only SN 2017egm is detected, confirming the report by Li et al. (2026)."

On the earlier Acharyya et al. (2023) non-detection — Sect. 1 (verbatim): "in a 6 month time bin for SN 2017egm with Fermi-LAT data an interesting hint of a signal (test statistic TS of 10.1) is reported but not considered further"; and Sect. 3.4 (verbatim): "for faint sources, the coarse spatial bin size (0.1°) can significantly degrade the source significance".

Counterpart caveat (Sect. 4, verbatim): "although the giga-electronvolt excess is spatially consistent with the position of several quasars, the existing multiwavelength monitoring does not strongly support any association other than SN 2017egm."

Li et al. (2026) headline numbers for context (from their abstract, verbatim, and arXiv HTML): "a transient γ-ray source appearing about 2 months after this event and lasting a few months. Monte Carlo simulations show that the γ-ray signal has a global significance of at least 4σ". Their config: 0.5–500 GeV, P8R3_SOURCE_V3 (evclass=128, evtype=3), zmax=100°, 14°×14° ROI, TS≈29.6–30.1 in a window 2017-07-23 → 2017-11-23. (HTML-summarization retrieval; verbatim wording UNVERIFIED, but Γ, energy range, and 0.18° r95 independently corroborated by the A&A paper's Sects. 3.3–3.4.)

---

## M1 regression spec (RubinLAT pipeline)

Translation of the A&A 709, A229 (2026) configuration into concrete pipeline-test parameters. Everything below is traceable to Sects. 2.3, 3, 3.2, 3.3 above unless marked DERIVED or UNVERIFIED.

### Target / seed
| Parameter | Value | Provenance |
|---|---|---|
| Seed position (SN optical) | RA=154.773°, Dec=46.453° (J2000) | Table 1 |
| Cross-check localization | RA=154.81°, Dec=46.41°, r95=0.12° | Sect. 3.3 |
| Host | NGC 3191, z=0.0307, d=135 Mpc | Table 1, Sect. 1 |
| T0 | MJD 57896.0 = 2017-05-23 (discovery; paper's Fig. 3 caption "23 of March 2017" is a typo) | Appendix B, Table 1 |

### Time windows
| Window | MJD range | Purpose | Paper result |
|---|---|---|---|
| W1: fixed 1-yr | 57896 → 58261 (T0 + 12 months; end MJD DERIVED as T0+365 d, exact stop not stated) | detection test, Γ=2 fixed | TS=25.7 (Γ free: TS=28.1, Γ=2.1±0.2) |
| W2: Bayesian block | 57939 → 58051 (112 d) | spectral window | TS=33 (5.4σ, 2 dof), Γ=2.17±0.23 |
| W3: pre-block | 57835 → 57939 | UL bin | TS<4, 95% UL (numeric value UNVERIFIED) |
| W4a/W4b: post-block | 58051 → 58192 and 58239 → 58482 | UL bins | TS<4, 95% ULs (numeric values UNVERIFIED) |
| LC binning | 15-d bins over T0−2 months → T0+18 months | light curve | peak bin TS≈22 near T0+130 d |

### Analysis configuration (replicate exactly for tightest tolerance)
- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
- Events: **P8R3 SOURCE** (evclass=128). Summed likelihood, 4 components: PSF1/PSF2/PSF3 in 0.1–1 GeV with **zmax=90°**; all event types (evtype=3) in 1–100 GeV with **zmax=105°**.
- Binned analysis; ROI **10°×10°**, pixel **0.05°**, centered on SN optical position.
- Backgrounds: `gll_iem_v07.fits` + `iso_P8R3_SOURCE_V3_v1.txt`; **4FGL-DR4** sources to 15°; free normalizations for sources <3° + iso + Galactic diffuse in the baseline fit; for the W2 spectral fit freeze Galactic norm to 0.89 (their 20-month value) and free only iso + 4FGL J1015.0+4926.
- Target model: point source at optical position, power law; Γ=2 fixed for detection/LC runs; Γ free for spectral run.
- Software of record: Fermitools 2.4.0, fermipy 1.4 (fermipy `lightcurve`, `optimize`, `localize`; `gtsrcprob` for photon weights; ULs via `IntegralUpperLimit.calc_int`, 95% CL when TS<4).

### Pass criteria (proposed; tolerances are DERIVED engineering choices, not from the paper)
| Check | Expected | Tolerance / gate |
|---|---|---|
| TS in W2 (Γ free, optical position) | 33 | pass: TS in [26, 40] if PSF-type summed likelihood replicated; widen to [20, 40] for a single-component (no PSF split) pipeline — cross-study spread is documented: 23.8 (Li setup), 10.1 (Acharyya 0.1°-pixel setup) |
| TS in W1 (Γ=2 fixed) | 25.7 | pass: TS in [20, 32] (same caveats) |
| Photon index in W2 | 2.17 ± 0.23 | pass: within ±2σ combined, i.e. Γ in [1.7, 2.7] |
| N0 @ 1 GeV in W2 | (0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹ | pass: within a factor 2 |
| Photon flux 0.1–100 GeV, W2 (DERIVED) | ≈1.0e−8 ph cm⁻² s⁻¹ | sanity only, factor 2 |
| Energy flux 0.1–100 GeV, W2 (DERIVED) | ≈8e−12 erg cm⁻² s⁻¹ (L_γ≈1.7e43 erg s⁻¹ @135 Mpc) | sanity only, factor 2 |
| Single-photon leverage | removing the E=6.87 GeV photon (MET 529193069.7, P=0.95, 0.056° offset) drops TS 33→25 | qualitative: pipeline `gtsrcprob` should find this photon with P>0.9 |
| Localization | fit within 0.12° (r95) of RA=154.81°, Dec=46.41°; consistent with optical position (ΔlogL≈0.5 only) | pass if optical position inside fitted r95 |
| Null windows W3/W4 | TS<4 | pass: TS<9 (allows fluctuation); report 95% ULs |
| SED shape | bin TS pattern ≈ {1.2, 18.2, 11.6, 5.5, 0.0} across the 5 Table-3 bands; signal dominated by 0.37–5.18 GeV | qualitative match |

### Known systematics that move TS (document, don't fail on them)
1. Spatial pixel size: 0.1° pixels can severely degrade faint-source TS (Sect. 3.4, citing Acero et al. 2022 Kepler SNR case). Use 0.05°.
2. Window start: starting 2017-08-04 instead of 2017-07-05 loses signal (Li et al. TS=23.8 vs 33).
3. Energy range: 0.5–500 GeV yields softer Γ=2.6±0.3 (paper reproduced Li et al. with their range).
4. No PSF-type summed likelihood → less sensitive analysis, lower TS.
5. Fermi solar-array anomaly: ~18 days of data lost in March–April 2018 (affects W4 coverage only, not W2).

### UNVERIFIED / not stated in the paper
- Exact stop MET/MJD of the W1 one-year window ("T_SN + 12 months" only).
- Numeric UL values for W3/W4 blocks (figure-only).
- gtmktime filter expression, DATA_QUAL/LAT_CONFIG cuts (not stated; assume standard `(DATA_QUAL>0)&&(LAT_CONFIG==1)`— UNVERIFIED assumption).
- Whether the 15-day LC bins align exactly to MJD 57835 grid (inferred from block edges).
- Li et al. verbatim internals (retrieved via summarization, not direct quotation).
