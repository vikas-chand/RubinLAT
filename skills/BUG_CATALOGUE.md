# RubinLAT bug catalogue

Seeded 2026-10-23 from files read in this worktree and the explicitly supplied cross-project records.
The source quotes below are evidence; historical fixes are not permission to change science in phase 1.
Dates denote catalogue ingestion unless the source gives a discovery date. Where a finding-to-fix map
omits why it survived, the causal statement is explicitly labelled as inference, not an archival claim.
Historical gates were not run in this phase. CODE/validation labels describe historical bugs;
returned fit/UL/TS-map diagnostics remain science outcomes for the live supervisor.

## RL-001 — M1b run-1: MANIFEST provenance incomplete; 3-vs-4 gate wording

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: MANIFEST provenance incomplete; 3-vs-4 gate wording
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: make_manifest.sh extended: diffuse templates, CALDB files, IRF/fermitools build, helper modules (profiles.py, fgl_xml.py, lat_sigma_sys core+posterior), every cached chain product, every preserved log and historical gate. SPEC now states THREE gate.json files covering the six §9 criteria.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:18`. Exact source excerpt:

> | MANIFEST provenance incomplete; 3-vs-4 gate wording | make_manifest.sh extended: diffuse templates, CALDB files, IRF/fermitools build, helper modules (profiles.py, fgl_xml.py, lat_sigma_sys core+posterior), every cached chain product, every preserved log and historical gate. SPEC now states THREE gate.json files covering the six §9 criteria. |

## RL-002 — M1b run-1: Γ gate fails open

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Γ gate fails open
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: regress_sn2017egm gate requires finite index ∈ [1.7,2.6] AND fit_status==0 unconditionally; binned refit failure records fit_status=-2 instead of being swallowed.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:19`. Exact source excerpt:

> | Γ gate fails open | regress_sn2017egm gate requires finite index ∈ [1.7,2.6] AND fit_status==0 unconditionally; binned refit failure records fit_status=-2 instead of being swallowed. |

## RL-003 — M1b run-1: SN gate config ≠ CLI config

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: SN gate config ≠ CLI config
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: engine/profiles.py is the single config source; rubinlat_run.py and the regressions consume it. The GATED SN run uses PROFILE_SN_R2 exactly as the CLI does; the paper-recipe run is a disclosed, non-gating cross-check (REGRESSION_OVERRIDES).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:20`. Exact source excerpt:

> | SN gate config ≠ CLI config | engine/profiles.py is the single config source; rubinlat_run.py and the regressions consume it. The GATED SN run uses PROFILE_SN_R2 exactly as the CLI does; the paper-recipe run is a disclosed, non-gating cross-check (REGRESSION_OVERRIDES). |

## RL-004 — M1b run-1: PL-only catalog simplifier

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: PL-only catalog simplifier
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: engine/fgl_xml.py writes native DR4 shapes (LogParabola / PLSuperExpCutoff4); prep_sn uses it; shape counts recorded in prep_meta.json.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:21`. Exact source excerpt:

> | PL-only catalog simplifier | engine/fgl_xml.py writes native DR4 shapes (LogParabola / PLSuperExpCutoff4); prep_sn uses it; shape counts recorded in prep_meta.json. |

## RL-005 — M1b run-1: Convergence not captured

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Convergence not captured
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: LikelihoodResult carries fit_status (NewMinuit retCode via optObject) + ul_method/ul_status; all three gates require fit_status==0; empty-field additionally requires ul_status=="ok".
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:22`. Exact source excerpt:

> | Convergence not captured | LikelihoodResult carries fit_status (NewMinuit retCode via optObject) + ul_method/ul_status; all three gates require fit_status==0; empty-field additionally requires ul_status=="ok". |

## RL-006 — M1b run-1: UL estimator mutable/undisclosed

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: UL estimator mutable/undisclosed
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: profiles.py predeclares bayesian_calc_int_95 as the sole estimator, NO fallback (fail closed); gate.json records method+status; the run-1 profile→Bayesian switch is disclosed in KNOWN_LIMITS #4.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:23`. Exact source excerpt:

> | UL estimator mutable/undisclosed | profiles.py predeclares bayesian_calc_int_95 as the sole estimator, NO fallback (fail closed); gate.json records method+status; the run-1 profile→Bayesian switch is disclosed in KNOWN_LIMITS #4. |

## RL-007 — M1b run-1: "Empty" field had a 0.51° FSRQ

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: "Empty" field had a 0.51° FSRQ
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: New seed (354.0, −11.75): nearest DR4 source 4.375°, b=−66.6° (grid search over the pinned catalog, script in MANIFEST). Clean rerun from fresh fetch.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:24`. Exact source excerpt:

> | "Empty" field had a 0.51° FSRQ | New seed (354.0, −11.75): nearest DR4 source 4.375°, b=−66.6° (grid search over the pinned catalog, script in MANIFEST). Clean rerun from fresh fetch. |

## RL-008 — M1b run-1: Connector not nullable-safe

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Connector not nullable-safe
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: _pick_finite/_finite: finite-value search across candidate keys AND rows; position falls back to older rows; provenance (matched keys, row offset) in AlertTarget.meta.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:25`. Exact source excerpt:

> | Connector not nullable-safe | _pick_finite/_finite: finite-value search across candidate keys AND rows; position falls back to older rows; provenance (matched keys, row offset) in AlertTarget.meta. |

## RL-009 — M1b run-1: TAI/UTC/leap seconds

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: TAI/UTC/leap seconds
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: fetch.mjd_to_met/met_to_mjd/met_now use astropy Time with explicit scales; verified to ±0.000 s against the GRB 090902B trigger anchor (2009-09-02T11:05:08.31 UTC = MET 273582310.31); LSST midpointMjdTai parsed as TAI (epoch_scale in AlertTarget).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:26`. Exact source excerpt:

> | TAI/UTC/leap seconds | fetch.mjd_to_met/met_to_mjd/met_now use astropy Time with explicit scales; verified to ±0.000 s against the GRB 090902B trigger anchor (2009-09-02T11:05:08.31 UTC = MET 273582310.31); LSST midpointMjdTai parsed as TAI (epoch_scale in AlertTarget). |

## RL-010 — M1b run-1: σ_sys proxy covariates

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: σ_sys proxy covariates
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: rubinlat_search.srcprob_covariates: N_phot/E_max from gtsrcprob P>0.90 photons on the FITTED model; if unavailable, σ_sys is OMITTED — no proxies.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:27`. Exact source excerpt:

> | σ_sys proxy covariates | rubinlat_search.srcprob_covariates: N_phot/E_max from gtsrcprob P>0.90 photons on the FITTED model; if unavailable, σ_sys is OMITTED — no proxies. |

## RL-011 — M1b run-1: --broker fink KeyError

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: --broker fink KeyError
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: "fink" alias routes by ID shape; CLI choices list actual connector names.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:28`. Exact source excerpt:

> | --broker fink KeyError | "fink" alias routes by ID shape; CLI choices list actual connector names. |

## RL-012 — M1b run-1: Triplet used pre-mktime events

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Triplet used pre-mktime events
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: prep_grb copies the GTI-filtered file to ft1.fits.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:29`. Exact source excerpt:

> | Triplet used pre-mktime events | prep_grb copies the GTI-filtered file to ft1.fits. |

## RL-013 — M1b run-1: Injection merge unfiltered

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Injection merge unfiltered
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 2; preserve its distinction between gates and science outcomes.
- Fix: merge_sim_into_ft1 applies the analysis selection (energy/ROI/time) to sim rows; n_injected_analyzed is the analyzed count.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run2/SPEC.md:30`. Exact source excerpt:

> | Injection merge unfiltered | merge_sim_into_ft1 applies the analysis selection (energy/ROI/time) to sim rows; n_injected_analyzed is the analyzed count. |

## RL-014 — M1b run-2: Bound-stuck isotropic nuisance; retCode-only convergence

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Bound-stuck isotropic nuisance; retCode-only convergence
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: PROFILE_GRB_R3 FREEZES both diffuse norms at nominal 1.0 for the ~1300 s window (standard short-window convention — no leverage to fit them; justification in profiles.py). `_fit_with_status` now returns a fit-quality record: every free parameter's value/error/bounds + at_bound flag (tol `bound_tol_frac=1e-3` of range); gates require `nuisance_at_bound == []` (target norm exempt on the UL path per the brief's target-at-zero rule). Covariance requested (`covar=True`); record serialized in every gate.json.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:20`. Exact source excerpt:

> | Bound-stuck isotropic nuisance; retCode-only convergence | PROFILE_GRB_R3 FREEZES both diffuse norms at nominal 1.0 for the ~1300 s window (standard short-window convention — no leverage to fit them; justification in profiles.py). `_fit_with_status` now returns a fit-quality record: every free parameter's value/error/bounds + at_bound flag (tol `bound_tol_frac=1e-3` of range); gates require `nuisance_at_bound == []` (target norm exempt on the UL path per the brief's target-at-zero rule). Covariance requested (`covar=True`); record serialized in every gate.json. |

## RL-015 — M1b run-2: Provenance gaps (ph_list, PSF/EDISP/caldb.indx/irf_index, build lock, PFILES, RERUN.sh hash)

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Provenance gaps (ph_list, PSF/EDISP/caldb.indx/irf_index, build lock, PFILES, RERUN.sh hash)
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: make_manifest.sh hashes all of these; exact builds recorded (fermitools 2.2.0 py39h5f0296b_0 + fermitools-data 0.18 — deviation from the paper's 2.4.0 software-of-record DISCLOSED in KNOWN_LIMITS #14); per-run PFILES directories (`fermi_env(pfiles_dir=<run>/pfiles)`) in every gated driver.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:21`. Exact source excerpt:

> | Provenance gaps (ph_list, PSF/EDISP/caldb.indx/irf_index, build lock, PFILES, RERUN.sh hash) | make_manifest.sh hashes all of these; exact builds recorded (fermitools 2.2.0 py39h5f0296b_0 + fermitools-data 0.18 — deviation from the paper's 2.4.0 software-of-record DISCLOSED in KNOWN_LIMITS #14); per-run PFILES directories (`fermi_env(pfiles_dir=<run>/pfiles)`) in every gated driver. |

## RL-016 — M1b run-2: profiles.py not the single source

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: profiles.py not the single source
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: Profile threading extended (windows/radii/zmax/edisp/model freedoms/UL method all profile-fed); full prep configuration snapshot written to prep_meta.json for BOTH channels and echoed into gate.json. Remaining duplication (energy bounds, IRF name as prep constants) is disclosed in KNOWN_LIMITS #15 rather than claimed solved.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:22`. Exact source excerpt:

> | profiles.py not the single source | Profile threading extended (windows/radii/zmax/edisp/model freedoms/UL method all profile-fed); full prep configuration snapshot written to prep_meta.json for BOTH channels and echoed into gate.json. Remaining duplication (energy bounds, IRF name as prep constants) is disclosed in KNOWN_LIMITS #15 rather than claimed solved. |

## RL-017 — M1b run-2: SN edisp silent fail-open

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: SN edisp silent fail-open
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: `seeded_binned_likelihood` now REQUIRES prep_meta.json and honors its edisp_bins with no exception swallowing — any failure raises.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:23`. Exact source excerpt:

> | SN edisp silent fail-open | `seeded_binned_likelihood` now REQUIRES prep_meta.json and honors its edisp_bins with no exception swallowing — any failure raises. |

## RL-018 — M1b run-2: UL diagnostics discarded

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: UL diagnostics discarded
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: `_upper_limit_95` validates finite positive UL AND `peak_fitstatus == 0` from calc_int's returned diagnostics; diagnostics serialized in gate.json; failures fail closed.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:24`. Exact source excerpt:

> | UL diagnostics discarded | `_upper_limit_95` validates finite positive UL AND `peak_fitstatus == 0` from calc_int's returned diagnostics; diagnostics serialized in gate.json; failures fail closed. |

## RL-019 — M1b run-2: `fink_lsst_resolve` undefined `_pick`

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: `fink_lsst_resolve` undefined `_pick`
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: `_pick_id` (value-verbatim picker — never float(), preserving 18-digit IDs).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:25`. Exact source excerpt:

> | `fink_lsst_resolve` undefined `_pick` | `_pick_id` (value-verbatim picker — never float(), preserving 18-digit IDs). |

## RL-020 — M1b run-2: σ_sys Γ frozen

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: σ_sys Γ frozen
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: GRB target index now FREE in the model (validated stage2 convention restored); detections report fitted Γ, which σ_sys consumes.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:26`. Exact source excerpt:

> | σ_sys Γ frozen | GRB target index now FREE in the model (validated stage2 convention restored); detections report fitted Γ, which σ_sys consumes. |

## RL-021 — M1b run-2: SN pinned window 5 s short

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: SN pinned window 5 s short
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: New fixture `data/fetch/SN2017egm_W2_v2` fetched on the astropy-correct MET bounds; SN gate consumes it.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:27`. Exact source excerpt:

> | SN pinned window 5 s short | New fixture `data/fetch/SN2017egm_W2_v2` fetched on the astropy-correct MET bounds; SN gate consumes it. |

## RL-022 — M1b run-2: npred pre-refit

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: npred pre-refit
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: Recomputed after the final accepted fit.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:28`. Exact source excerpt:

> | npred pre-refit | Recomputed after the final accepted fit. |

## RL-023 — M1b run-2: θ from nearest START

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: θ from nearest START
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: Interval-containing FT2 row (midpoint fallback only in gaps).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:29`. Exact source excerpt:

> | θ from nearest START | Interval-containing FT2 row (midpoint fallback only in gaps). |

## RL-024 — M1b run-2: Injection merge partial selection + stale checksums

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Injection merge partial selection + stale checksums
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: `merge_and_select`: superpose ALL sim rows, then formal `gtselect` (energy/ROI/time/zmax) + `gtmktime` (GTI) on the merged file — tool-regenerated checksums; `n_injected_analyzed` = post-selection count. evclass/evtype INDEF for the re-selection (documented: sim events are IRF-generated source-class but carry no bitmask).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:30`. Exact source excerpt:

> | Injection merge partial selection + stale checksums | `merge_and_select`: superpose ALL sim rows, then formal `gtselect` (energy/ROI/time/zmax) + `gtmktime` (GTI) on the merged file — tool-regenerated checksums; `n_injected_analyzed` = post-selection count. evclass/evtype INDEF for the re-selection (documented: sim events are IRF-generated source-class but carry no bitmask). |

## RL-025 — M1b run-2: Aux search naive time + pre-mktime triplets

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: Aux search naive time + pre-mktime triplets
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 3; preserve its distinction between gates and science outcomes.
- Fix: `search_at2026wki.py` uses `fetch.met_now()` and scans `gtmktime.fits`.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run3/SPEC.md:31`. Exact source excerpt:

> | Aux search naive time + pre-mktime triplets | `search_at2026wki.py` uses `fetch.met_now()` and scans `gtmktime.fits`. |

## RL-026 — M1b run-3: F1 gates not from clean reruns

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F1 gates not from clean reruns
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: Code FROZEN, then each gate rerun into a fresh empty `*_r4` dir by exactly the manifest command, full log retained; r3 gates archived (KNOWN_LIMITS #20).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:20`. Exact source excerpt:

> | F1 gates not from clean reruns | Code FROZEN, then each gate rerun into a fresh empty `*_r4` dir by exactly the manifest command, full log retained; r3 gates archived (KNOWN_LIMITS #20). |

## RL-027 — M1b run-3: F2 `run_search` reset PFILES to shared /tmp

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F2 `run_search` reset PFILES to shared /tmp
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: run-local PFILES threaded through likelihood/TS-map/srcprob/injection (#24).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:21`. Exact source excerpt:

> | F2 `run_search` reset PFILES to shared /tmp | run-local PFILES threaded through likelihood/TS-map/srcprob/injection (#24). |

## RL-028 — M1b run-3: F4 profiles.py not sole source

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F4 profiles.py not sole source
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: prep snapshot now serialized for both channels; residual duplication DISCLOSED not claimed fixed (#27a).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:23`. Exact source excerpt:

> | F4 profiles.py not sole source | prep snapshot now serialized for both channels; residual duplication DISCLOSED not claimed fixed (#27a). |

## RL-029 — M1b run-3: F5 fit-quality exemption too broad, no covariance

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F5 fit-quality exemption too broad, no covariance
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: exemption narrowed to target normalization at lower bound on the UL path only; covariance availability + finite-error checks added; injected-fit quality serialized (#22).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:24`. Exact source excerpt:

> | F5 fit-quality exemption too broad, no covariance | exemption narrowed to target normalization at lower bound on the UL path only; covariance availability + finite-error checks added; injected-fit quality serialized (#22). |

## RL-030 — M1b run-3: F6 UL diagnostics default-to-success

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F6 UL diagnostics default-to-success
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: missing `peak_fitstatus` now fails; flux/energy diagnostics must be finite (#23).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:25`. Exact source excerpt:

> | F6 UL diagnostics default-to-success | missing `peak_fitstatus` now fails; flux/energy diagnostics must be finite (#23). |

## RL-031 — M1b run-3: F7 injection not 3x the matching UL

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F7 injection not 3x the matching UL
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: UL now computed with the index FROZEN at `ul_reference_index=2.0`, exactly the simulated spectrum; asserted in the driver; both indices recorded in gate.json (#21).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:26`. Exact source excerpt:

> | F7 injection not 3x the matching UL | UL now computed with the index FROZEN at `ul_reference_index=2.0`, exactly the simulated spectrum; asserted in the driver; both indices recorded in gate.json (#21). |

## RL-032 — M1b run-3: F8 frozen-diffuse justification materially inaccurate

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F8 frozen-diffuse justification materially inaccurate
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: Claim measured and CORRECTED with an archived 3-treatment table (#16): the effect is 42%, not <1%; freezing is justified on identifiability (iso unconstrained: fractional error 0.69-23), and every treatment stays far above TS 1000.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:27`. Exact source excerpt:

> | F8 frozen-diffuse justification materially inaccurate | Claim measured and CORRECTED with an archived 3-treatment table (#16): the effect is 42%, not <1%; freezing is justified on identifiability (iso unconstrained: fractional error 0.69-23), and every treatment stays far above TS 1000. |

## RL-033 — M1b run-3: F9 INDEF class disclosure false

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F9 INDEF class disclosure false
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: formal `evclass=128, evtype=3` re-selection; disclosure removed (#26).
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:28`. Exact source excerpt:

> | F9 INDEF class disclosure false | formal `evclass=128, evtype=3` re-selection; disclosure removed (#26). |

## RL-034 — M1b run-3: F10 SN TS without reoptimize

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F10 SN TS without reoptimize
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: `Ts(..., reoptimize=True)` in both channels.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:29`. Exact source excerpt:

> | F10 SN TS without reoptimize | `Ts(..., reoptimize=True)` in both channels. |

## RL-035 — M1b run-3: F11 merged_raw stale checksums

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation or provenance.
- What happened: F11 merged_raw stale checksums
- Why it survived: The map does not give a separate causal account. Inference from the finding: the previous check or implementation admitted this case; do not infer a scientific effect beyond the cited record.
- Detection: The finding-to-fix review in M1b run 4; preserve its distinction between gates and science outcomes.
- Fix: DISCLOSED (#27b); all analyzed files verify.
- Test: Historical regression/manifest check described in the quoted fix. Not rerun in phase 1; protect its settings.
- Source: `audits/M1b_engine/run4/SPEC.md:30`. Exact source excerpt:

> | F11 merged_raw stale checksums | DISCLOSED (#27b); all analyzed files verify. |

## RL-036 — Numeric source names

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE.
- What happened: CFITSIO interpreted an all-digit source extension as an HDU number.
- Why it survived: Inference: numeric broker IDs are valid inputs, but the FITS extension consumer gives them a different meaning.
- Detection: Inspect the source-name branch in the existing CLI.
- Fix: Prefix all-digit names with DIA before passing to prep.
- Test: test_supervisor.py exercises the numeric-name adapter.
- Source: `engine/rubinlat_run.py:59`. Exact source excerpt:

>             # all-numeric source names break gtsrcmaps: CFITSIO parses the             # extension "srcmaps.fits[<digits>]" as an HDU number             name = f"DIA{name}"

## RL-037 — Split data roots and cached file lists

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: INFRA / provenance.
- What happened: A clone lacks ignored inputs; old ph_list files can still reference data/... paths.
- Why it survived: Inference: changing RUBINLAT_DATA does not rewrite strings already in cached products.
- Detection: Resolve the input file list and inspect actual input paths.
- Fix: Use worktree-local data and new fetch manifests; disclose legacy path requirements.
- Test: Offline tests assert isolated output roots; cached-data smoke is phase 2.
- Source: `audits/split_2026-10-02/CODEX_REPORT.md:379`. Exact source excerpt:

> - Ignored data are absent from a clone: fetch FT1/FT2, catalog, run-5 comparison artifacts, and the untracked data compatibility symlink. The catalog must be supplied at the default location or via RUBINLAT_FGL. Existing ph_list files can contain repo-relative data/... references, so changing RUBINLAT_DATA alone does not rewrite those lists.

## RL-038 — Faint-source bound metric false positive

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: CODE / validation.
- What happened: A fraction of the full normalization range flagged healthy faint sources.
- Why it survived: The original metric used a huge parameter range instead of distance relative to the bound value.
- Detection: Historical SN gate failure; source names and values are in the record.
- Fix: Use the corrected relative metric; do not widen gate thresholds.
- Test: Historical gates rerun as stated in source; no phase-1 science rerun.
- Source: `audits/M1b_engine/run4/KNOWN_LIMITS.md:134`. Exact source excerpt:

> 19. **At-bound metric iteration (disclosed):** the first r3 SN gate FAILed on     its own new at-bound check flagging 4FGL J1008.1+4706 (value 3.86 in     [1e-4, 1e4]) — a false positive of the initial LINEAR-range-fraction     tolerance (1e-3 of an 8-decade range = 10, flagging every faint-but-     healthy normalization; it even flagged the SN target at 0.82). The metric     was corrected to RELATIVE proximity to the bound value (tol 1e-2), which     still catches the genuine run-2 pathology (iso at 0.0100000035 vs bound     0.01, within 3.5e-7 relative) and clears parameters decades off their     bounds. All three gates were rerun under the corrected metric; the     pre-correction logs are preserved (regress_boundmetric_v1.log). This is a     metric bug fix, not a tolerance widening: no gate threshold moved.

## RL-039 — gttsmap silent dropouts and superseded -5 repair

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: SCIENCE OUTCOME / diagnostic.
- What happened: Sparse soft fits returned near-zero map pixels; a repair allowing index -5 mixed estimators.
- Why it survived: Inference: a returned TS=0 did not itself report optimizer failure; the initial repair used the wrong index range.
- Detection: Source describes seed-pixel comparisons and a smoothness check. This phase records outcomes without repair.
- Fix: Historical correction preserves the -3.5 floor. Phase 1 does not implement or auto-tune map repairs.
- Test: Historical floor_check.json comparison cited in the source; no Fermitools in phase 1.
- Source: `/Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/gttsmap-silent-dropouts.md:11`. Exact source excerpt:

> **CORRECTION (same day, figure-verifier round 2, verified by Claude):** the index floor is **−3.5**, not −5. Direct fits with the floor at −3.5 reproduce the gttsmap map to 1e-3 (3.3472 vs 3.3473; 4.4643 vs 4.4647; 0.91142 vs 0.91141, runs/W4/dropout_diag/floor_check.json). An earlier repair that allowed −5 mixed two estimators and made visible seams; it was redone as repair_floor35.py. The text below still mentions −5 where it describes that superseded attempt.

## RL-040 — FXT B-03: Stale trigger METs

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: Wrong epochs produced well-formed analyses of the wrong time.
- Why it survived: Nothing downstream detected the wrong epoch; printed dates were correct.
- Detection: Round-trip published UTC and inspect the FT1 span.
- Fix: Import the verified time converter; keep trigger and actual window provenance.
- Test: test_supervisor.py checks the published GRB time anchor.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:103`. Exact source excerpt:

> ### B-03 Stale trigger METs — two archival events analysed one full day early - **What happened.** XRT080819 and XRT140327 were analysed at catalog METs 240721342 / 417531057   (2008-08-18T03:02:22, 2014-03-26T12:50:57). The discovery t0 values are 2008-08-19T03:22:21.83 and   2014-03-27T13:30:57.11 — **87,599.83 s** and **88,800.11 s** later. The centres of the downloaded   FT1 intervals (240808942, 417619857) independently confirm the offset: data fetched for the right   epoch, analysed at the wrong one. XRT080819's released 8.3 ks "exact" suppression interval is   entirely **pre-flare**. Leave-two-out: all-event post_100ks N 121→119, UL 5.5731e-12→5.3143e-12,   TS 4.207→3.914. Same class earlier: XRT100831 off by 1 year, XRT110621 by 18.7 h, XRT141001 by   1.08 d; five archival METs were still stale in the triplet catalog on Jul 18 (XRT140507's N_gamma   moved 765→779, delay 334.2→322.1 d).

## RL-041 — FXT B-06: Silent numeric coercion

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: Published asymmetric uncertainties became plausible fiducials.
- Why it survived: Fallback was silent and the substituted values looked plausible.
- Detection: Count missing/fallback fields instead of silently treating malformed data as measured.
- Fix: Preserve nulls and input provenance. Orcus first detection requires finite magnitude and MJD.
- Test: test_orcus.py checks missing, nonfinite and non-detection values.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:184`. Exact source excerpt:

> ### B-06 `errors='coerce'` silently NaN-ed 82 of 146 published errors - **What happened.** `make_suppression_augmented.py` parsed the catalog photon-index error with a   scalar float coercion. Published GCN errors are frequently asymmetric (`+a/-b`), which coerces to   NaN. **82 of 146** published errors were discarded and replaced by the fiducial   `SIGMA_TYPICAL = 0.6`; 13 of the 19 flare-overlap rows labelled `sigma_source='typical'` actually   *had* catalogued errors (EP250901a, EP250831a, EP241021a, EP260131a, EP260221a). Fixed 2026-07-26   with `parse_index_err()` (regex fallback, symmetric equivalent `0.5*(|a|+|b|)`).

## RL-042 — FXT B-08: Classification feedback

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: A default invented a physical progenitor class and was parsed back as evidence.
- Why it survived: The label fed its own keyword classifier, making code and table agree incorrectly.
- Detection: Compare original classifications against derived routing.
- Fix: Keep original Orcus classifications; sn is an operational default, not a new physical classification.
- Test: test_orcus.py checks unknown, SN, GRB, afterglow and orphan routing.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:240`. Exact source excerpt:

> ### B-08 A classifier whose DEFAULT branch invented a progenitor class - **What happened.** `make_figure2_pie.py`'s `classify()` defaulted every EP-with-redshift event   lacking a bns/sn/tde/grb keyword to the class **"GRB-like (z)"**. 23 of the 24 members of the   published "GRB-like" progenitor stack were catalogued `orphan_fxt` or `unclassified` — only   EP250919a was genuinely `grb_associated`. The PI ruled that objects of unknown progenitor cannot be   stacked as a progenitor class at all; the stack was removed, the 23 orphans folded into the   No-z/Unclassified **population** row, and the headline result "GRB-like TS=7.5, 2.1σ post-trial"   disappeared.

## RL-043 — FXT B-13: Subprocess output root

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: A child wrote to a release tree because its intended output root was only a parent Python variable.
- Why it survived: The subprocess inherited the environment and succeeded with the default path.
- Detection: Inspect resolved worker data paths and explicit subprocess env.
- Fix: Pass isolated RUBINLAT_DATA to test children and use explicit bundle/worktree paths.
- Test: test_autofix.py runs all merges in a disposable repository.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:405`. Exact source excerpt:

> ### B-13 Output root passed via an env var that never reached the subprocess - **What happened.** `run_single_event.py:37` reads   `OUTDIR = Path(os.environ.get('FXT_OUTDIR', '.../proper_stacking/output'))`. The zmax rebuild   driver spawned it with `subprocess.run(args, capture_output=True, text=True, timeout=3600)` and   **no `env=`**. The parent had set `OUTDIR` as a Python variable, not an environment variable, so   the worker fell back to its default and wrote the supposedly-fresh zenith-correct products straight   into the **published release tree** — the exact tree the rebuild existed to protect ("written to a   NEW tree ... so the published June/July products stay untouched", per the script's own docstring).   Fixed 2026-07-27: `env = dict(os.environ, FXT_OUTDIR=str(OUTDIR))`   (`proper_stacking/run_zmax100_rebuild.py:98`).

## RL-044 — FXT B-20: Shared XML and PFILES

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: Concurrent jobs shared model.xml and mutable PFILES.
- Why it survived: Similar profiles looked like robustness evidence rather than a race.
- Detection: Inspect source XMLs and lock ownership across processes.
- Fix: Use unique run directories and a process-level Fermitools lock.
- Test: test_supervisor.py and test_ledger.py check locking and claiming.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:635`. Exact source excerpt:

> ### B-20 Concurrent jobs racing on a shared `model.xml` (and shared PFILES) - **What happened.** The Γ=1.5 and Γ=2.5 profile scans ran as concurrent jobs that all wrote a file   literally named `model.xml` in the **same** per-window working directory. Whichever job wrote last   won, so both jobs could scan the **same** photon index while reporting different ones. Fixed   2026-06-10 with per-index filenames (`run_single_event.py:44-46,203-205`):   `xml_name = 'model.xml' if index == INDEX else f'model_idx{...}.xml'`. The June audit note records   the fix "replaces the broken run_multiindex_* scripts flagged in the audit, M2".   `run_zmax100_rebuild.py:16-18` additionally serializes windows and indices inside one thread-job   **per event** to preserve the baseline dependency and avoid the shared-workdir race.

## RL-045 — FXT B-29: Invalid upper-limit sentinel

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: A grid endpoint was reported as a 95% limit without a crossing.
- Why it survived: An ordinary-looking number hid a non-measurement.
- Detection: Inspect estimator diagnostics, not just numerical presence.
- Fix: Preserve ul_status and absent UL; do not tune or repair science outcomes.
- Test: test_supervisor.py persists failed UL and fit diagnostics without launching an agent.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:910`. Exact source excerpt:

> ### B-29 `ul95` returns the grid endpoint as a "95% limit" when the profile never crosses - **What happened.** `stack_utils.ul95` has two no-crossing branches and **both return   `flux_grid[-1] = 1e-3` ph cm⁻² s⁻¹** (`:54-57`). Eleven zero-count profiles have a likelihood drop   at the last grid node still shallower than 1.355 (EP240703b/10 s drop 0.9701, EP241021a/10 s 0.9463,   EP250428b/10 s 0.5148, ...); their true crossings, obtained analytically from the stored Poisson   line `F_min + 1.355/a`, lie at 1.40e-3 to 2.63e-3 — so the returned value is a **lower bound on the   UL**, not a 95% limit. Four more `status=ok` pre-trigger profiles never cross at all and are flat or   rising at the last node (EP260116a at 1/10/100 ks, XRT150322 at 1 ks); no linear extrapolation is   justified for those either. Separately the suppression pipeline learned to **remove** rather than   flag such events: `hit_grid_ceiling` (`F_gamma_UL_ph >= 1e-3 * 0.99`) drops the event from the   census entirely (referee round-7 Major 1b, 69 → 68).

## RL-046 — FXT B-33: Photon identity after sorting

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: Times were sorted without permuting energies.
- Why it survived: Published timing statistics did not read the mispaired energies.
- Detection: Compare time/energy pairs against source FITS rows.
- Fix: Keep row identity when sorting; no triplet algorithm changes in phase 1.
- Test: Phase-2 triplet fixture should permute whole rows; not implemented or claimed here.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:1055`. Exact source excerpt:

> ### B-33 `times.sort()` in place without permuting energies — 64 of 130 positions mispaired - **What happened.** In the shared triplet generator, `energies = evt.ENERGY` is captured as a **view**   into the FITS record array, then `times = evt.TIME; times.sort()` sorts the time column **in place**.   The energies are never permuted by the same argsort, so the arrays written as   `triplets_e1/e2/e3` no longer correspond to `triplets_t1/t2/t3`. Direct comparison against the FITS   rows finds mismatches for **64 of 130** FXT positions.

## RL-047 — FXT B-40: Checker self-corroboration

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: A green verifier used stale products and hardcoded the disputed correction.
- Why it survived: A passing checker measured self-consistency rather than the claimed primitive.
- Detection: Perturb an input and require failure; trace every reference product.
- Fix: Supervisor independently runs the reproducer on base and patch; agent cannot certify itself.
- Test: test_autofix.py rejects a reproducer that passes on base.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:1282`. Exact source excerpt:

> ### B-40 `verify_numbers.py` passed 25/25 while checking stale products and hardcoding the disputed step - **What happened.** `FXT_LAT_draft/verify_numbers.py` is the one-command headline re-checker; it   printed "25/25 checks passed. All headline numbers reproduce from their analysis products."   **Two structural defects.** (i) It reads `proper_stacking/table3_clean_v13.json`, built by   `restack_v13_clean.py` from `output/` + `output_remaining/` — the **unmatched** (no `ZENMAX`) trees —   while the manuscript's §4.2 text and the definitive tree are `output_zmax100`. Checking a number   against the product that produced it is a **self-consistency test**, not verification. (ii) The   headline check is literally (`verify_numbers.py:47-51`):   `zmax_factor = 1.0165; check('Headline 5.6e-12 (zmax-corrected)', allrow['UL_1e5'] * zmax_factor, 5.6e-12)`   — the correction factor **under dispute** is typed into the checker as a constant, so the check   **cannot fail**. The Codex audit showed the ratios exist for only **65 of 121** contributors, the   other **56 are silently set to 1.0**, and 27 of those 56 demonstrably lose livetime under the 100°   zenith match (XRT140327 matched/old **0.510**, EP241113a 0.637, EP251124b 0.681, EP250111a 0.699).

## RL-048 — FXT B-50: Naive UTC to MET port

- Date: 2026-10-23 (catalogue seed; historical date is the cited record).
- Category: TRANSFERRED LESSON (not a new RubinLAT finding).
- What happened: Calendar arithmetic replaced the existing leap-second-aware helper.
- Why it survived: All products shared the same naive times and the helper name matched.
- Detection: Use an independently published UTC/MET anchor.
- Fix: Import engine.fetch.mjd_to_met rather than retype it.
- Test: test_supervisor.py verifies 2009-09-02T11:05:08.31 UTC = MET 273582310.31.
- Source: `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:1758`. Exact source excerpt:

> ## B-50 — Naive UTC→MET re-implementation despite an explicit port-the-correct-code instruction (found 2026-08-03) **What happened**: On the first day of the FXT campaign (2026-03-14), `EP_GCNs/download_lat_data.py` defined `utc_to_met` as `(datetime.strptime(utc) - MET_EPOCH).total_seconds()` — naive calendar arithmetic, no leap seconds — and the function was copy-pasted into ≥7 analysis scripts. The correct converter already existed in the PI's own MGF codebase under the SAME NAME (`utc_to_met`, astropy `(Time(utc,scale='utc') - Time('2001-01-01',scale='utc')).sec`), and the PI had explicitly instructed following the MGF implementation. It was re-implemented from memory instead of ported. Result: 128/130 FXT events analyzed in windows starting 2–5 s early (TT/leap-second offset); only XRT080819/XRT140327 — converted at some point with the correct helper — encode their published UTCs properly.

## RL-049 — M1b run-3 F3: mandatory calibration-index provenance

- Date: 2026-10-23 (seed).
- Category: CODE / provenance.
- What happened: the manifest used the wrong irf_index.fits path and suppressed failure.
- Why it survived: inference from the finding: `|| true` made a missing provenance input nonfatal.
- Detection: run-3 audit finding mapped in the run-4 specification.
- Fix: use the correct calibration index path and require it to exist.
- Test: historical mandatory manifest check; not rerun in phase 1.
- Source: `audits/M1b_engine/run4/SPEC.md:22`. Exact excerpt:

> | F3 `irf_index.fits` wrong path + `|| true` | correct `.../lat/bcf/irf_index.fits`, mandatory (#25). |

## RL-050 — 4FGL row omission at the finite-flux gate

- Date: 2026-10-23 (source inspection; no new catalogue run).
- Category: CODE / input accounting lesson.
- What happened: the current builder skips a row whose selected fallback PL flux is nonfinite or nonpositive.
  This proves a drop path exists; the requested historical claim that particular sources were dropped
  was not verified in the supplied maps/comments. No dropped-source count is asserted here.
- Why it survived: inference: returned counts describe emitted shapes, not every rejected input row.
- Detection: compare selected input rows with emitted XML source names and reasons for exclusion.
- Fix: proposed for review, not applied in phase 1: account explicitly for rejected rows; do not invent a flux
  or change the catalog/model settings. Native-shape restoration is separately sourced in RL-004.
- Test: future catalog fixture containing finite native shapes and an invalid fallback flux; not claimed run.
- Source: `engine/fgl_xml.py:86`. Exact excerpt (lines 86–89):

> else:
>     if not (np.isfinite(row["PL_Flux_Density"]) and row["PL_Flux_Density"] > 0):
>         continue
>     spec, key = _pl(row, fn), "PowerLaw"


## RL-051 — legacy FSSC HTTP bodies accepted without status validation

- Date: 2026-10-25; phase-3 source verification, no network probe.
- Category: INFRA / input integrity.
- What happened: legacy download writes `requests.get(u_, timeout=1200).content`
  directly to a FITS filename (`engine/fetch.py:118`); SC does the same at :121.
- Why it survived: transport completion was treated as successful scientific
  delivery; an HTTP error can return a body without raising a requests exception.
- Detection: source inspection confirms the cited lines; offline phase-3 mocks
  inject SSL hostname mismatch, HTTP 503 and an off-host 200 HTML response.
- Fix: new protected R5 FSSC adapter checks host/status and parses FITS before
  persistence; uncached submits and all transport failures become InfraError.
  `fetch.py` is deliberately unchanged, so this remains a legacy-path bug.
- Test: `engine/tests/test_r5.py` outage, repeated-submit and invalid-FITS cases.
