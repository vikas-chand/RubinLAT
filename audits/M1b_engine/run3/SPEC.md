# M1b — archival engine: SPEC (audit run 3)

## Milestone definition (verbatim from PROJECT_BRIEF.md §9)

> - **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
>   Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
>   Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
>   `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
>   position within 0.1° of XRT; empty-field UL present with converged fit; injected
>   source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.

## What changed since run 2 (finding -> fix map)

Run-2 verdict: FAIL, 7 major + 5 minor (audits/M1b_engine/run2/codex_findings.md),
with the science explicitly verified (no fabrication; CLI-profile gating ruled
the correct reading; shapes/injection/anchor all confirmed).

| run-2 finding | fix in this bundle |
|---|---|
| Bound-stuck isotropic nuisance; retCode-only convergence | PROFILE_GRB_R3 FREEZES both diffuse norms at nominal 1.0 for the ~1300 s window (standard short-window convention — no leverage to fit them; justification in profiles.py). `_fit_with_status` now returns a fit-quality record: every free parameter's value/error/bounds + at_bound flag (tol `bound_tol_frac=1e-3` of range); gates require `nuisance_at_bound == []` (target norm exempt on the UL path per the brief's target-at-zero rule). Covariance requested (`covar=True`); record serialized in every gate.json. |
| Provenance gaps (ph_list, PSF/EDISP/caldb.indx/irf_index, build lock, PFILES, RERUN.sh hash) | make_manifest.sh hashes all of these; exact builds recorded (fermitools 2.2.0 py39h5f0296b_0 + fermitools-data 0.18 — deviation from the paper's 2.4.0 software-of-record DISCLOSED in KNOWN_LIMITS #14); per-run PFILES directories (`fermi_env(pfiles_dir=<run>/pfiles)`) in every gated driver. |
| profiles.py not the single source | Profile threading extended (windows/radii/zmax/edisp/model freedoms/UL method all profile-fed); full prep configuration snapshot written to prep_meta.json for BOTH channels and echoed into gate.json. Remaining duplication (energy bounds, IRF name as prep constants) is disclosed in KNOWN_LIMITS #15 rather than claimed solved. |
| SN edisp silent fail-open | `seeded_binned_likelihood` now REQUIRES prep_meta.json and honors its edisp_bins with no exception swallowing — any failure raises. |
| UL diagnostics discarded | `_upper_limit_95` validates finite positive UL AND `peak_fitstatus == 0` from calc_int's returned diagnostics; diagnostics serialized in gate.json; failures fail closed. |
| `fink_lsst_resolve` undefined `_pick` | `_pick_id` (value-verbatim picker — never float(), preserving 18-digit IDs). |
| σ_sys Γ frozen | GRB target index now FREE in the model (validated stage2 convention restored); detections report fitted Γ, which σ_sys consumes. |
| SN pinned window 5 s short | New fixture `data/fetch/SN2017egm_W2_v2` fetched on the astropy-correct MET bounds; SN gate consumes it. |
| npred pre-refit | Recomputed after the final accepted fit. |
| θ from nearest START | Interval-containing FT2 row (midpoint fallback only in gaps). |
| Injection merge partial selection + stale checksums | `merge_and_select`: superpose ALL sim rows, then formal `gtselect` (energy/ROI/time/zmax) + `gtmktime` (GTI) on the merged file — tool-regenerated checksums; `n_injected_analyzed` = post-selection count. evclass/evtype INDEF for the re-selection (documented: sim events are IRF-generated source-class but carry no bitmask). |
| Aux search naive time + pre-mktime triplets | `search_at2026wki.py` uses `fetch.met_now()` and scans `gtmktime.fits`. |

## Exit-criterion mapping (THREE gate files cover the six §9 criteria)

| §9 criterion | gate file |
|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], pinned window, CLI profile, no nuisance at bound | `data/runs/SN2017egm_W2_r3/gate.json` |
| 090902B TS ≥ 1000 + refined ≤ 0.1° + converged, no nuisance at bound | `data/runs/GRB090902B_r3/gate.json` |
| empty-field UL (converged, validated diagnostics) + 3×UL recovery TS ≥ 25 | `data/runs/EMPTYFIELD2_r3/gate.json` |
| input hashes pinned | MANIFEST.md |

## Audit question

Do the run-3 fixes resolve each run-2 finding without introducing new defects?
Is freezing the GRB-channel diffuse norms at nominal a scientifically sound
resolution of the bound-stuck-nuisance finding for ~1300 s windows (vs. the
alternatives: wider bounds or a profiled prior)? Are the remaining disclosed
limitations (KNOWN_LIMITS) acceptable for M1b?
