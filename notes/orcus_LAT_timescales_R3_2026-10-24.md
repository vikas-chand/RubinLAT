VERDICT: DESIGNED 6/11 families; UNSOURCED 5

| family | mechanism | clock zero | r2 windows | R3 windows | trials r2→R3 | efficiency r2→R3 | sources |
|---|---|---|---|---|---|---|---|
| F1 GRB | jet prompt / external-shock afterglow | external trigger | [0,10]; [0,100]; [0,500]; [0,4000]; [0,10000]; [10000,100000] s | [0.85,5.7544]; [2.0893,43.6516]; [100,251.189] s | 6 → 3 | 60.95% → 90.07% | TXT/1906.11403:2165–2189,3022–3041,4411–4418 |
| F2 FXT | heterogeneous engines; GeV kinetics UNSOURCED | X-ray onset/trigger | [0,10]; [0,100]; [0,1000]; [0,10000]; [0,100000] s | PARAMETRIC ONLY; retain r2 pending physical inputs | 5 → 5 | UNSOURCED / unavailable → UNSOURCED / unavailable | FXT:56,63–65,163–166 |
| F3 ORPH | external-shock afterglow; GeV kinetics UNSOURCED | explosion/jet launch posterior | [0,100000]; [100000,1e+06] s | PARAMETRIC ONLY; retain r2 pending physical inputs | 2 → 2 | UNSOURCED / unavailable → UNSOURCED / unavailable | TXT/2201.12366:110–122,351–359,405 |
| F4 SLSN | magnetar nebula / Bethe–Heitler opacity | explosion plus transparency time | [0,365] d | PARAMETRIC ONLY; retain r2 pending physical inputs | 1 → 1 | UNSOURCED / unavailable → UNSOURCED / unavailable | ARX/2604.16595:1; CMP:132–135,183 |
| F5 IIn | CSM shock; transparent/calorimetric conditional case | dynamical age, registered to optical peak | [-30,335] d | [0,296] d | 1 → 1 | 90.05% → 100.00% | TXT/1807.01460:432–447,716–753; TXT/1506.01647:394–403 |
| F6 CCSN | wind shock; a specified inverse-time benchmark | explosion posterior | [0,1]; [0,3]; [0,5]; [0,7]; [0,14]; [0,31] d | [1,4.92155] d | 6 → 1 | 91.39% → 100.00% | TXT/2404.10487:283–300,580–586 |
| F7 TDE | jet inverse Compton / hadronic outflow | jet onset; disruption latent | [0,1e+05]; [1e+05,1e+06]; [1e+06,1e+07] s; 130 d block | PARAMETRIC ONLY; retain r2 pending physical inputs | 4 → 4 | UNSOURCED / unavailable → UNSOURCED / unavailable | TXT/1601.02734:47–57,214–237; TXT/2005.05340:301–309 |
| F8 LFBOT | jet / magnetar nebula / inverse Compton | explosion/engine onset | Cumulative 10, 100, 1000, 1e+04, 1e+05, 1e+06, 1e+07 s; late [202, 808] d | PARAMETRIC ONLY; retain r2 pending physical inputs | 8 → 8 | UNSOURCED / unavailable → UNSOURCED / unavailable | FBM:143–146,884–910; FB-LIT:40–51 |
| F9 NOVA | ejecta/internal or external shocks | optical peak; eruption model | 15 d windows; starts -20 to +20 d, step 2 d | [-0.62,3.51705] d | 21 → 1 | 74.76% → 97.81% | TXT/1408.0735:23–31,64–66; TXT/2207.02921:257–263,320–325 |
| C2 generic ladder | no common physical mechanism; box DESIGN | known onset benchmark; operational first detection | Cumulative 1, 3, 10, 30, 100, 365 d | Cumulative 1.23457, 1.88168, 2.86797, 4.37124, 6.66246, 10.1546, 15.4773, 23.5898, 35.9546, 54.8005, 83.5246, 127.305, 194.033, 295.65 d | 6 → 14 | 72.35% → 90.00% | SPEC:84,227 |
| C4 gap scan | unknown-onset flash DESIGN | finite optical gap or external onset bound | 100, 1000, 10000 s and full 2 d, steps width/2; 10 s disabled for saved FT2 cadence | 18 widths, steps 0.19*width, plus edge-aligned starts | 3833 → 21343 | 40.88% → 90.00% | SPEC:86,228,835,868–879 |

**Scope of the verdict.** DESIGNED counts 6 completed, explicitly bounded benchmark/mathematical designs; it does not count complete physical-class solutions. The number of physical families certified over their full shape, clock and real-exposure ranges is 0. UNSOURCED counts 5 missing numerical GeV temporal-model ranges, even where a mechanism is sourced. Table efficiencies are the minimum over each declared domain, not population detection probabilities. r2 remains the operational baseline until injection validation. A compact benchmark ladder and the retained union are distinct comparisons; the latter pays its own trials. F1/F2 are retained, and a failing F1 benchmark is not called adequate.

## Local source key

| key | local path |
|---|---|
| SPEC | /Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md |
| TXT/<id> | /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/txt/<id>.txt |
| ARX/<id> | /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/arx/<id>.txt |
| CMP | /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/lat_compare_report.md |
| TGT | /Users/salim/Desktop/Projects/RubinLAT/notes/sn2017egm_regression_target.md |
| FXT | /Users/salim/Desktop/Projects/FXTs/FXT_LAT_draft/FXT_ms_canonical.tex |
| FBM | /Users/salim/Desktop/Projects/FBOTs_LAT/paper/FBOT_ms_v7.tex |
| FB-LIT | /Users/salim/Desktop/Projects/FBOTs_LAT/literature/README.md |
| ORCUS | /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/runs/ac79a0dd4ddc427b_sn_800967295_814448978/d13b1107b583_attempt2 |

TXT and ARX citations retain the source's actual line numbering; ARX primary-text extracts are single-line files. A citation to an observing interval supplies a baseline, not a physical light-curve range. Scripts and the JSON sidecar are in `audits/orcus_pipeline_2026-10-23/timescales_R3/`.

## Clock inference and missing nondetections

Use t_last_nondet as a censored flux measurement in its own filter, not an unconditional physical-explosion bound. Fit the photometry and the reported peak (mjd, mag, filter) jointly, including peak interpolation error and a physical-to-optical lag. For a posterior [t_lo,t_hi], a candidate physical interval [a,b] becomes the conservative union [t_lo+a,t_hi+b], or a preregistered bank of shifted intervals. Widening loses background-limited sensitivity; shifting adds trials. Recompute coverage for the clock posterior rather than applying the table's zero-uncertainty efficiencies unchanged. With no last nondetection, a known external trigger or identifiable rise can constrain the clock; otherwise the earlier age is unbounded and full timing coverage is unavailable. Multiple peaks and alternative trigger associations remain separate hypotheses.

## Optimization and minimum-window certificates

Let f(t) be the normalized temporal shape, e(t) the source response and b(t)e(t) the background count rate in the chosen counting statistic. For a window W, set X_W=∫_W f e dt, B_W=∫_W b e dt and S_W=F X_W. In the background limit maximize X_W²/B_W. For few photons use TS_A=2[(S_W+B_W)ln(1+S_W/B_W)−S_W], with a separately treated zero-background limit. Free interval endpoints satisfy f/b=X_W/(2B_W) in the background limit; real GTI boundaries must also be candidates. Optimize each shape's continuous/numerical interval first, then minimize the number of candidate windows meeting the recorded efficiency criteria. Exact-Poisson optima depend on amplitude; checks at named threshold amplitudes do not establish all-flux coverage. Finite set-cover minimality applies only to its stored candidates, shapes and amplitude constraints. Independent intermediate-grid and exposure-phase tests remain necessary; the cheap box ladders also have separate analytic domain certificates.

| family | templates | coverage domain | minimum certificate |
|---|---|---|---|
| F1 | 3 | Observed post-peak (t_peak, α) pairs: (0.85 s, 1.3); (8 s, 1.2); (110 s, 2.7); f=(t/t_peak)^−α. Instant onset at peak and cutoff 1e+05 s are DESIGN. Rise, prompt pulses, flares and slope uncertainty are excluded. | exact finite candidate set-cover MILP; selected 3; lower bound 3; constraints 15; candidates 14706; solver gap 0 |
| F5 | 1 | Conditional transparent, calorimetric SN2010jl model: f=[(t_peakrel+20 d)/20 d]^−0.375 on peak-relative [0, 296] d. Model ages [20, 316] d are sourced. Peak=breakout-age registration and transparent escape are DESIGN conditions; no rise or evolving-opacity coverage. | exact finite candidate set-cover MILP; selected 1; lower bound 1; constraints 1; candidates 10878; solver gap 0 |
| F6 | 2 | Wind-shock f=(t/1 d)^−1; cutoff at 7, 14 d. Abrupt onset/cutoff are DESIGN. Other CCSN mechanisms and clock/exposure uncertainty are excluded. | exact finite candidate set-cover MILP; selected 1; lower bound 1; constraints 2; candidates 7875; solver gap 0 |
| F9 | 27 | RS Oph: u=t_since_optical_peak+p. Zero before 0.35 d; rise (u/0.745)^a to 0.745 d; flat through 2.5 d; tail (u/2.5)^−b through 45 d. rise={0.89, 1.58, 2.27}; decay={1.42, 1.53, 1.64}; optical_peak_d={0.97, 1.09, 1.21}. Interpolation and cutoff at last detection are DESIGN; not classical-nova population bounds. | exact finite candidate set-cover MILP; selected 1; lower bound 1; constraints 27; candidates 10011; solver gap 0 |
| C2 | 1006 | Synthetic known-start constant boxes with duration 1 through 365 d, flat response. No generic physical emission prior is asserted. Parameters: duration_s=8.64e+04, 3.154e+07; start_s=0 | analytic minimum distinct duration rungs for constant-exposure known-start boxes; minimum 14; ceil(log(Tmax/Tmin)/log(eta^-4)); each rung covers duration [eta²*w,w/eta²] |
| C4 | 2585 | Constant-flux rectangular pulses, duration 100 s through 2 d, wholly contained in a known 2 d bracket, constant response. Synthetic operational domain, not measured GeV family shapes. | analytic minimum distinct duration rungs for constant-exposure known-start boxes; minimum 18; ceil(log(Tmax/Tmin)/log(eta^-4)); each rung covers duration [eta²*w,w/eta²] |

The coverage target is η=0.9 (D44), not a recovery probability. For the analytic box ladders, q=η^−4 and w_i=T_min η^−2 q^i; adjust the last rung to η²T_max. The gap scan also requires its recorded start-step fraction and edge-aligned windows. This certifies the number of distinct widths, not minimum total scan cost. For rectangular pulses with constant known background, the corresponding Poisson-TS retention is at least the squared background-limit retention; that statement excludes an estimated aperture background and exposure modulation.

## Exposure and measured run scales

The run products provide real aggregate count/exposure scales but do not supply a source-effective background history or a common aperture on/off calibration. Whole-ROI events include neighboring sources and, for detected regressions, the target itself. They are used only as explicitly labelled counting-surrogate backgrounds, never as fitted LAT effective backgrounds. Source-response maps or target predicted counts divided by fitted flux provide response estimates under their recorded spectrum/ROI assumptions. Spectral, spatial and nuisance-parameter profiling change the likelihood information, so calibrated likelihood fluxes remain unavailable. Below about 10⁴ s, survey rocking, SAA and direction-dependent response invalidate average-exposure timing guarantees. Before adoption, integrate actual good-time FT2 histories with the source's energy-dependent response, including zero-exposure gaps, and re-optimize/inject at different spacecraft phases. The aggregate proxy does not perform that validation.

| run | wall duration (s) | ROI events | source exposure proxy (cm² s) | ROI rate (s⁻¹) | median FT2 row (s) | limits |
|---|---|---|---|---|---|---|
| SN2017egm | 9.677e+06 | 42039 | 8.491e+09 | 0.004344 | 30 | Full ROI counts contain sources and are NOT likelihood-effective background. Map is time-integrated; no validated subwindow response, edisp or angular-background likelihood is reconstructed. |
| GRB090902B | 1300 | 360 | 5.251e+06 | 0.2769 | 30 | Full ROI counts contain sources and are NOT likelihood-effective background. Map is time-integrated; no validated subwindow response, edisp or angular-background likelihood is reconstructed. |
| emptyfield | 1300 | 12 | 4.006e+06 | 0.009231 | 30 | Full ROI counts contain sources and are NOT likelihood-effective background. Map is time-integrated; no validated subwindow response, edisp or angular-background likelihood is reconstructed. |
| Orcus_first | 1.348e+07 | 50621 | 6.872e+09 | 0.003755 | 30 | Full ROI counts contain sources and are NOT likelihood-effective background. Map is time-integrated; no validated subwindow response, edisp or angular-background likelihood is reconstructed. |

## Nominal post-trial counting sensitivity

The displayed thresholds use nominal one-sided Gaussian tail probabilities and Bonferroni accounting: p_z=1−Φ(z), τ_K(z)=[Φ⁻¹(1−p_z/K)]². Solve the Poisson TS equation for each window's F, then take the least required F in that ladder; this can select a different window than the background-limit optimizer. The range reported over shapes is an Asimov counting sensitivity, not a recovery quantile or a calibrated LAT discovery flux. The retained operational union pays for all its unique windows. Controls are not additional signal trials, while alternative clocks, new spectral hypotheses and source/period multiplicity add trials beyond these per-object figures. The spec requires empirical nulls and documents limitations of nominal tails (SPEC:304–326); no post-trial significance claim is authorized by this planning calculation.

All fluxes below are peak photon fluxes in ph cm⁻² s⁻¹ over 0.1–100 GeV at photon index Γ=2, with max(f)=1. Each entry is **3σ / 5σ**. Ranges are extrema over the stored sensitivity subset, whose size is shown; they are not extrema over an unsampled continuum. These are nominal Asimov-plus-Bonferroni counting proxies; calibrated LAT likelihood fluxes are unavailable for every family. Corrections cover within-object temporal windows only. Survey/source/quarter multiplicities and the ESC selection penalty remain additional (SPEC:241,274–298).

| family | r2 F₃ / F₅ | R3 benchmark F₃ / F₅ | retained union F₃ / F₅ | proxy field | flux templates | union trials |
|---|---|---|---|---|---|---|
| F1 | 5.098e-05–0.0005485 / 8.459e-05–0.00103 | 3.655e-05–0.0005052 / 6.531e-05–0.001013 | 4.07e-05–0.0005733 / 6.867e-05–0.001052 | emptyfield | 3 | 9 |
| F2 | UNAVAILABLE; parametric | UNAVAILABLE; parametric | UNAVAILABLE; parametric | — | 0 | 5 |
| F3 | UNAVAILABLE; parametric | UNAVAILABLE; parametric | UNAVAILABLE; parametric | — | 0 | 2 |
| F4 | UNAVAILABLE; parametric | UNAVAILABLE; parametric | UNAVAILABLE; parametric | — | 0 | 1 |
| F5 | 9.937e-08 / 1.658e-07 | 8.95e-08 / 1.493e-07 | 9.563e-08 / 1.533e-07 | SN2017egm | 1 | 2 |
| F6 | 1.233e-06 / 1.886e-06 | 9.65e-07 / 1.622e-06 | 1.144e-06 / 1.742e-06 | SN2017egm | 2 | 7 |
| F7 | UNAVAILABLE; parametric | UNAVAILABLE; parametric | UNAVAILABLE; parametric | — | 0 | 4 |
| F8 | UNAVAILABLE; parametric | UNAVAILABLE; parametric | UNAVAILABLE; parametric | — | 0 | 8 |
| F9 | 1.191e-06–1.339e-06 / 1.736e-06–1.951e-06 | 7.548e-07–7.945e-07 / 1.269e-06–1.336e-06 | 9.698e-07–1.021e-06 / 1.416e-06–1.491e-06 | Orcus_first | 27 | 22 |
| C2 | 7.524e-08–1.481e-06 / 1.145e-07–2.287e-06 | 8.885e-08–1.746e-06 / 1.309e-07–2.605e-06 | 8.885e-08–1.746e-06 / 1.309e-07–2.605e-06 | Orcus_first | 26 | 14 |
| C4 | 3.797e-07–2.604e-05 / 4.931e-07–3.697e-05 | 4.51e-07–3.038e-05 / 5.722e-07–4.166e-05 | 4.51e-07–3.038e-05 / 5.722e-07–4.166e-05 | emptyfield | 12 | 21343 |

Paired ratios compare the same injected shape. A ratio below unity lowers the required flux; above unity worsens it. The last column measures sqrt(TS_A/TS_A,opt) at each ladder's own nominal threshold flux and applies only to the stored amplitude checks.

| family | R3/r2 flux ratio, 3σ / 5σ | operational/r2 flux ratio, 3σ / 5σ | minimum R3 Poisson retention, 3σ / 5σ |
|---|---|---|---|
| F1 | 0.717–0.9524 / 0.7721–1.021 | 0.7983–1.045 / 0.8118–1.021 | 0.949 / 0.9404 |
| F5 | 0.9007 / 0.9008 | 0.9624 / 0.9246 | 1 / 1 |
| F6 | 0.7826 / 0.8602 | 0.9282 / 0.924 | 0.9999 / 0.9997 |
| F9 | 0.5884–0.6448 / 0.6789–0.744 | 0.7561–0.8286 / 0.7576–0.8302 | 0.9785 / 0.9788 |
| C2 | 0.7753–1.181 / 0.7506–1.143 | 0.7753–1.181 / 0.7506–1.143 | 0.9 / 0.9 |
| C4 | 0.4571–1.188 / 0.4478–1.16 | 0.4571–1.188 / 0.4478–1.16 | 0.9 / 0.9 |

For rows without a physical temporal domain, F_z=min_W S_required(B_W,τ_K(z))/X_W remains the comparison rule. Its numerical value is unavailable until f, timing priors, source response and the background statistic are specified. Equal retained windows imply equal tests; they do not imply a known efficiency.

## Paired injection–recovery allocation

Run paired r2/R3/operational injections into the same real LAT off-time data, with identical injected photons and nuisance treatment. Draw the family-specific clock posterior and cover background, exposure and spacecraft-phase strata. Include null injections and intermediate/adversarial shapes withheld from set-cover construction. The bank sizes and flux multipliers below are DESIGN allocations; unresolved physical shapes must be supplied before those banks become scientifically executable. Use the actual LAT likelihood for full families and the conditional aperture statistic for the cheap routes. Measure detection fraction, flux bias and the empirical distribution of the maximum over the entire ladder. A modest injection bank tests recovery and coverage but cannot directly establish the extreme null tail needed for a calibrated 5σ claim. No Fermitools or injection jobs were run in this pass.

Per family: 3 representative shapes × 3 spectra (indices [1.5, 2.0, 2.5]) × 5 flux levels × 200 realizations = 9000 injections. The levels are ["0", "0.5*F3", "F3", "F5", "2*F5"], anchored to the retained operational bank's per-template F₃/F₅, not a mean over the reported range. Allocate those realizations across 4 spacecraft phases and 2 background strata; those strata do not multiply the total. For UNSOURCED rows the allocation is reserved, with fluxes and shapes pending. The spectral grid tests response sensitivity; the decision fit remains the spec's fixed index.

| family | planned injections | specific recovery/holdout tests |
|---|---|---|
| F1 | 9000 | Prompt/afterglow transition, trigger timing, survey/SAA and no-exposure phases; include excluded subsecond cases as holdouts. |
| F2 | 9000 | Early flare and late off-axis/TDE holdouts; an X-ray duration is not a GeV injection prior. |
| F3 | 9000 | Pre-discovery age, missed nondetection and post-jet-break optical fits. |
| F4 | 9000 | Explosion uncertainty, spin-down/transparency ordering and energy-dependent escaping spectrum. |
| F5 | 9000 | Peak-time uncertainty, delayed opacity, interaction shutoff and multi-year tail. |
| F6 | 9000 | Wind-shock benchmark, dense-CSM exit and missing explosion bracket. |
| F7 | 9000 | Delayed jet onset, neutrino-conditioned secondary anchor and absorption evolution. |
| F8 | 9000 | Non-spherical geometry, engine activity and energy-dependent opacity. |
| F9 | 9000 | RS Oph benchmark plus classical-nova holdouts, optical clock and spectral curvature. |
| C2 | 9000 | Box duration between rungs; separately rising, falling and delayed holdouts. |
| C4 | 9000 | Pulse at bracket edges, between start-grid points and between width rungs; all subwindow trials. |

## Baseline conventions requiring PI resolution

| family | comparison convention and unresolved choice |
|---|---|
| F3 | Spec +1 for a matched GRB is a family-routing label; its six-window F1 internal trials must still be paid. Numeric r2 row covers only two orphan windows. |
| F5 | Interpret one year as 365-day duration starting peak-30d =>[-30,+335]d; table phrase peak-30,+1yr could instead mean endpoint+365d (395-day duration). Source fallback detection-30d differs from spec fallback t_fd. |
| F7 | 130-day block anchor is not specified in table; numeric encoding assumes discovery0 and is not adopted as physical disruption zero. |

## F1 GRB

Jet prompt emission and external-shock afterglow motivate different clocks (TXT/1906.11403:3022–3041). The catalog describes a late power-law decay and a broad index distribution (:2165–2189); neither establishes a universal rise law. Use the independently recorded gamma-ray trigger, including timing uncertainty. Optical last nondetection is unnecessary with that trigger; without it, use the orphan/gap route. The finite templates use observed post-peak tails (:4411–4418), with an instantaneous start and terminal cutoff imposed as DESIGN restrictions. Retain the published ladder operationally and compare additional benchmark windows using their union trial count. A failed r2 benchmark efficiency is evidence against a universal coverage claim. Re-randomize spacecraft phase in paired injections; an ideal constant-exposure result cannot certify the shortest windows, and few-photon optimization is amplitude-dependent.

## F2 FXT

The local manuscript calls the population “heterogeneous” and names merger, magnetar, off-axis jet and disruption channels (FXT:63–65). It reports no significant GeV detection (FXT:56). Consequently, numeric GeV onset, rise, duration and decay ranges are **UNSOURCED**; X-ray durations do not supply those ranges. Anchor to the independently measured X-ray onset/trigger (FXT:163), propagate onset uncertainty and optical-model lag, and retain r2. A missing optical nondetection is harmless with a reliable X-ray onset; without either, the physical age is unbounded. Optimize a supplied channel-specific f(t−t_on;θ), paying for each window and clock hypothesis. The comparison table therefore gives formulas and unavailable flux thresholds. Recovery injections await that physical template; test the existing ladder on the measured X-ray history only as an explicitly conditional cross-band proxy.

## F3 ORPH

An external shock can produce an orphan afterglow, but optical orphan does not uniquely mean off-axis (TXT/2201.12366:110–122). The source warns that estimated onset is uncertain (:405). Numeric GeV rise, peak delay and decay ranges are **UNSOURCED**. Estimate jet/explosion time from a joint optical-rise/decay fit including censored nondetections, with an explicit optical-to-physical lag. First detection is not jet launch: the local example has a preceding GRB trigger (TXT/2201.12366:351–359). Without a useful nondetection or identifiable rise, retain an unbounded earlier age and do not claim gap coverage. Preserve r2 as a baseline; optimize f_jet(t−t_j;θ_view,θ_jet,E,n) only after a sourced GeV model fixes its range. Injections must vary viewing angle and clock posterior; matched external triggers reuse the GRB route with explicit cross-family accounting.

## F4 SLSN

The local primary text identifies Bethe–Heitler absorption and magnetar spin-down, with L_sd=L_0/(1+t/T_sd)^2 (ARX/2604.16595:1). It also says T_sd exceeds the transparency time for named targets; a late t^−2 limit is not generally valid at transparency. MOSFiT ejecta/velocity/spin-down posteriors are absent from Orcus, and the transparency estimates themselves differ between text and table (CMP:132–135,183). Thus class-wide numeric onset, rise and decay remain **UNSOURCED**. Fit an explosion posterior from the photometry and nondetection likelihood, retaining optical-emergence lag; missing nondetection leaves an earlier bound unidentified. Parametrically optimize L_sd(t) times energy-dependent transmission, applying cosmological time dilation. The reported delayed block is an event benchmark, not a population range (TGT:99,115–117). Keep r2 until template-specific, opacity-aware injections constrain the missing parameters.

## F5 IIn

Collisionless CSM shocks produce pions and escaping gamma rays (TXT/1506.01647:213–229). A local SN2010jl model specifies L_sh∝t^−α with “α = 3 − a(5 − w)” and model parameters (TXT/1807.01460:432–447,716–719). The conditional benchmark assumes calorimetry and transparent escape, making gamma luminosity track shock power (:737–753). It does not model attenuation, which the source says can remain important (:728–735), or establish family-wide onset/rise/decay bounds. The model clock is dynamical age. Registering optical peak to its breakout age is DESIGN, motivated by the approximate peak–breakout relation (TXT/1506.01647:394–395). Estimate peak from same-filter photometry and preserve alternatives; missing nondetection is acceptable with a bracketed peak, otherwise the offset remains uncertain. Optimize the conditional template while retaining r2; include energy-dependent absorption and clock offsets in injections. The baseline endpoint/fallback ambiguity is listed above (SPEC:92,233; TXT/1506.01647:401–403).

## F6 CCSN

The wind-shock model has f∝t^−1 (TXT/2404.10487:283–289), evaluated starting after explosion (:293–300). The dense-CSM crossing estimate supplies the finite benchmark horizon (:580–586). This is a specified wind/Type-II case, not a range for every II/IIb/Ib/Ic event. The benchmark uses an abrupt onset and terminal truncation as DESIGN approximations; its scale is held fixed while endpoints are optimized. Estimate explosion time from a censored early-light-curve fit and propagate emergence lag. Without nondetection or constrained rise, first detection supplies only a one-sided age bound, so the displayed coverage fails to extend to the operational clock. The compact R3 interval concentrates exposure on the bright early decline; r2 already performs well for this benchmark. Inject the stated shape over the clock posterior and real exposure/background strata before changing the class ladder.

## F7 TDE

Jet electrons predict inverse Compton emission: “One would naturally expect inverse-Compton scattering” (TXT/1601.02734:49–51). Local text also supplies gamma-gamma suppression and hadronic alternatives (:214–237; TXT/2005.05340:301–309). Numeric GeV onset, rise, duration and decay are **UNSOURCED**. The long published block was “motivated by the multi-wavelength behavior,” not a measured emission duration (TXT/2005.05340:1017–1021). Anchor jet emission to an independent X-ray/BAT onset; disruption remains latent. Optical peak and first detection do not identify it. Fit optical emergence plus a physically supplied disruption lag; missing nondetection otherwise leaves no finite earlier bound. Parametrically optimize L_jet T_γ or L_shock T_γ, counting any neutrino-clock alternative. Preserve r2, leave numerical sensitivities unavailable, and require the missing time-dependent model before class-representative injections.

## F8 LFBOT

Jet afterglow and inverse Compton channels are stated locally (FBM:143–146); the magnetar alternative includes opacity, asymmetric escape and cascades (:884–910). The source warning is explicit: “do NOT convert exp(-tau) into a band transmission” (FB-LIT:40–45). Therefore a characteristic transparency epoch cannot supply LAT-band onset, rise, width or decay: those ranges are **UNSOURCED**. The clock is explosion/engine onset, inferred from an optical-emergence fit with censored nondetections and a model-dependent lag. Without a nondetection or identifiable rise, retain the unknown earlier bound; do not start short triggered windows at first detection by assumption (FBM:240–248). Optimize the spectrum-integrated L_engine(t;θ)T(E,t;θ) through the response. Keep the r2 early ladder and late box as references, and require energy-dependent jet/nebula models before physical injection tests.

## F9 NOVA

Shocks in ejecta or the companion wind power GeV emission (TXT/1408.0735:23–31). Classical examples have peaks lasting 2–3 days, reached 3–5 days after first LAT detection (:64–66), while reported detected durations span 17–55 days (TXT/1710.04736:235–240). Exposure affects those durations (TXT/1408.0735:565–568). The fast benchmark uses the RS Oph onset, rise, plateau and power-law tail (TXT/2207.02921:257–263,320–325); its interpolation and cutoff at last detection are DESIGN, not population bounds. Fit optical peak per filter, preserving alternatives. Missing nondetection is acceptable with an observed peak; otherwise propagate the uncertain peak rather than equating it to discovery. Add the compact fast benchmark only as a candidate alongside the retained classical scan. Injections include RS Oph parameter variations and classical light curves, treating upper limits as censored values; optical decline time alone cannot predict gamma duration (TXT/1710.04736:78–83).

## C2 generic ladder

No common emission mechanism exists across admitted objects. This ladder is an explicit mathematical DESIGN for a constant-flux box with known start and duration inside the spec's search horizon (SPEC:84,227), not a physical population prediction. Fit the clock before choosing intervals; operational first detection is only a proxy. With no nondetection, neither the earlier start nor a rising source's peak is identified. For uniform exposure/background the box efficiency is sqrt(min(T,w)/max(T,w)); equal spacing in log duration gives an analytic minimum-cardinality covering ladder. The sidecar stores its continuous-domain certificate. Unknown onset, non-box shapes and actual exposure modulation fall outside that certificate. Inject box durations including between-rung adversaries on real LAT backgrounds, then test non-box shapes separately. Aperture on/off significance requires the actual off-region exposure and counts, unavailable in these likelihood-run summaries.

## C4 gap scan

This is a cheap scan for a short unknown-onset flash, not a new GeV mechanism or a triplet test (SPEC:86,868–879). Use a finite last-nondetection/first-detection bracket only when photometry and a source model justify the physical-onset bound. Missing nondetection means NO_BRACKET unless independent observations supply a bound. The analytic design covers continuous box duration and arbitrary onset within its stated constant-exposure domain, with pulses fully contained in the gap and explicit boundary windows. Its minimum certificate concerns the number of distinct widths, not the total scanned intervals. Account for every interval and any likelihood escalation; one calibrated scan statistic retains the internal search penalty. Refine endpoints using real exposure and verify the shortest rung against FT2 cadence. Injections randomize onset, between-rung duration, clock edges and spacecraft phase; confirm performance with the aperture statistic and its matched off-time null.

## Papers and source models to fetch

- **F1.** Quantitative prompt/rise and multi-component GeV templates; existing catalog provides decay examples but not a full rise domain.

- **F2, F3.** Quantitative off-axis jet/SSC GeV temporal grids and optical-to-GeV clock mapping; FXT refs QuirolaVasquez2023,Wichern2024 are finding pointers, not verified numeric inputs.

- **F4.** Energy-dependent magnetar transport and joint t_sd,t_BH posteriors; reconcile transparency-range differences before setting bounds. Additional primary text: Vurm & Metzger, arXiv:2101.05299, ‘Gamma-Ray Thermalization and Leakage from Millisecond Magnetar Nebulae’; identifier verified in ARX/2605.29909:1. The cached SLSN primary papers are already available; the missing input is a usable transport grid and joint physical-parameter posterior.

- **F5.** GeV interaction/opacity light curves and shock-breakout clock distributions. Already consulted locally: Murase et al., arXiv:1807.01460, SN2010jl time-dependent model (TXT/1807.01460:432–447,716–753). Additional primary texts to locate/fetch: Murase et al., arXiv:1012.2834 and arXiv:1311.6778, with identifiers verified in ARX/2605.29909:1.

- **F6.** GeV onset, opacity and decay grids for stripped-envelope and other CCSN classes; the Type II wind benchmark is not family-wide.

- **F7.** Time-dependent jet/shock GeV models including turn-on and absorption relative to disruption/optical peak.

- **F8.** Time- and energy-dependent transport with geometry; characteristic tau cannot supply LAT-band transmission. Already present as local PDFs, to consult for full energy-dependent temporal models: Fang et al., arXiv:1812.11673, and Liu et al., arXiv:2206.03303, in /Users/salim/Desktop/Projects/FBOTs_LAT/literature/ (FB-LIT:8–10). They are not missing PDFs; the current local-text summaries do not supply the required LAT-band shape grid.

- **F9.** Classical-nova GeV shape grids to cover populations unlike RS Oph; retained r2 remains until then.

## Open PI decisions

**D44.** eta coverage target; default 0.90, configurable via --eta.

**D45.** Approve finite benchmark domains and exclusions; do not treat six designed rows as whole-class coverage.

**D46.** Retain baseline windows and add benchmark minima for F1/F5/F6/F9; budget the union trials and compute cost.

**D47.** Clock-prior policy including missing nondetection, off-axis onset and optical-to-physical offset uncertainty.

**D48.** Approve actual exposure/background calibration before using the proxy flux thresholds.

**D49.** C4 physical gap admission, 100 s floor and minimum-width scan; total subwindow count is not globally minimized.

**D50.** Resolve F5 one-year endpoint/fallback and F7 130-day anchor ambiguities.

**D51.** Approve null-library/tail treatment; nominal 3σ/5σ planning values are not discovery calibration.

## Reproduction and limits

Run `PYTHONDONTWRITEBYTECODE=1 python compute_timescales.py`, then `PYTHONDONTWRITEBYTECODE=1 python render_note.py` from the computation directory, using an environment with NumPy, SciPy and Astropy. The first script reads the named run products and uses locally verified source constants recorded in the sidecar; the second enriches that sidecar with sourced report statements and renders this note. No network, Fermitools, engine/spec/worktree edits, or injection jobs are part of these scripts. The sidecar retains template parameters, individual windows, optimization certificates, flux normalization, calibration inputs and residual limitations.
