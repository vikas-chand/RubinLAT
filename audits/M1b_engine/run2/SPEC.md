# M1b — archival engine: SPEC (audit run 2)

## Milestone definition (verbatim from PROJECT_BRIEF.md §9)

> - **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
>   Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
>   Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
>   `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
>   position within 0.1° of XRT; empty-field UL present with converged fit; injected
>   source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.

## What changed since run 1 (finding -> fix map)

Run-1 verdict: FAIL, 10 major + 3 minor (audits/M1b_engine/run1/codex_findings.md).

| run-1 finding | fix in this bundle |
|---|---|
| MANIFEST provenance incomplete; 3-vs-4 gate wording | make_manifest.sh extended: diffuse templates, CALDB files, IRF/fermitools build, helper modules (profiles.py, fgl_xml.py, lat_sigma_sys core+posterior), every cached chain product, every preserved log and historical gate. SPEC now states THREE gate.json files covering the six §9 criteria. |
| Γ gate fails open | regress_sn2017egm gate requires finite index ∈ [1.7,2.6] AND fit_status==0 unconditionally; binned refit failure records fit_status=-2 instead of being swallowed. |
| SN gate config ≠ CLI config | engine/profiles.py is the single config source; rubinlat_run.py and the regressions consume it. The GATED SN run uses PROFILE_SN_R2 exactly as the CLI does; the paper-recipe run is a disclosed, non-gating cross-check (REGRESSION_OVERRIDES). |
| PL-only catalog simplifier | engine/fgl_xml.py writes native DR4 shapes (LogParabola / PLSuperExpCutoff4); prep_sn uses it; shape counts recorded in prep_meta.json. |
| Convergence not captured | LikelihoodResult carries fit_status (NewMinuit retCode via optObject) + ul_method/ul_status; all three gates require fit_status==0; empty-field additionally requires ul_status=="ok". |
| UL estimator mutable/undisclosed | profiles.py predeclares bayesian_calc_int_95 as the sole estimator, NO fallback (fail closed); gate.json records method+status; the run-1 profile→Bayesian switch is disclosed in KNOWN_LIMITS #4. |
| "Empty" field had a 0.51° FSRQ | New seed (354.0, −11.75): nearest DR4 source 4.375°, b=−66.6° (grid search over the pinned catalog, script in MANIFEST). Clean rerun from fresh fetch. |
| Connector not nullable-safe | _pick_finite/_finite: finite-value search across candidate keys AND rows; position falls back to older rows; provenance (matched keys, row offset) in AlertTarget.meta. |
| TAI/UTC/leap seconds | fetch.mjd_to_met/met_to_mjd/met_now use astropy Time with explicit scales; verified to ±0.000 s against the GRB 090902B trigger anchor (2009-09-02T11:05:08.31 UTC = MET 273582310.31); LSST midpointMjdTai parsed as TAI (epoch_scale in AlertTarget). |
| σ_sys proxy covariates | rubinlat_search.srcprob_covariates: N_phot/E_max from gtsrcprob P>0.90 photons on the FITTED model; if unavailable, σ_sys is OMITTED — no proxies. |
| --broker fink KeyError | "fink" alias routes by ID shape; CLI choices list actual connector names. |
| Triplet used pre-mktime events | prep_grb copies the GTI-filtered file to ft1.fits. |
| Injection merge unfiltered | merge_sim_into_ft1 applies the analysis selection (energy/ROI/time) to sim rows; n_injected_analyzed is the analyzed count. |

## Deliverable under audit

engine/ (fetch.py, prep.py, rubinlat_search.py, connector.py, rubinlat_run.py,
profiles.py, fgl_xml.py, regress_*.py, search_at2026wki.py). The parked code/
substrate remains out of scope (KNOWN_LIMITS #10).

## Exit-criterion mapping (THREE gate files cover the six §9 criteria)

| §9 criterion | gate file |
|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6] (finite, fail-closed), pinned window, CLI profile | `data/runs/SN2017egm_W2_r2/gate.json` |
| 090902B TS ≥ 1000 + refined ≤ 0.1° from XRT + converged | `data/runs/GRB090902B_r2/gate.json` |
| empty-field UL (converged, predeclared estimator) + 3×UL recovery TS ≥ 25 | `data/runs/EMPTYFIELD2/gate.json` |
| input hashes pinned | MANIFEST.md |

## Audit question

Same as run 1, plus: do the run-2 fixes resolve each run-1 finding without
introducing new defects, and is gating the SN fixture on the general CLI
profile (with the paper recipe as disclosed cross-check) the correct reading
of "both profiles as CLI on pinned fixtures"?
