# M1b — archival engine: SPEC (audit run 4)

## Milestone definition (verbatim from PROJECT_BRIEF.md §9)

> - **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
>   Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
>   Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
>   `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
>   position within 0.1° of XRT; empty-field UL present with converged fit; injected
>   source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.

## What changed since run 3 (finding -> fix map)

Run-3 verdict: FAIL, 8 major + 3 minor. Codex again confirmed every number
genuine and no threshold softened; the failures were rigor, provenance and one
real specification violation (the injection hypothesis).

| run-3 finding | fix |
|---|---|
| F1 gates not from clean reruns | Code FROZEN, then each gate rerun into a fresh empty `*_r4` dir by exactly the manifest command, full log retained; r3 gates archived (KNOWN_LIMITS #20). |
| F2 `run_search` reset PFILES to shared /tmp | run-local PFILES threaded through likelihood/TS-map/srcprob/injection (#24). |
| F3 `irf_index.fits` wrong path + `|| true` | correct `.../lat/bcf/irf_index.fits`, mandatory (#25). |
| F4 profiles.py not sole source | prep snapshot now serialized for both channels; residual duplication DISCLOSED not claimed fixed (#27a). |
| F5 fit-quality exemption too broad, no covariance | exemption narrowed to target normalization at lower bound on the UL path only; covariance availability + finite-error checks added; injected-fit quality serialized (#22). |
| F6 UL diagnostics default-to-success | missing `peak_fitstatus` now fails; flux/energy diagnostics must be finite (#23). |
| F7 injection not 3x the matching UL | UL now computed with the index FROZEN at `ul_reference_index=2.0`, exactly the simulated spectrum; asserted in the driver; both indices recorded in gate.json (#21). |
| F8 frozen-diffuse justification materially inaccurate | Claim measured and CORRECTED with an archived 3-treatment table (#16): the effect is 42%, not <1%; freezing is justified on identifiability (iso unconstrained: fractional error 0.69-23), and every treatment stays far above TS 1000. |
| F9 INDEF class disclosure false | formal `evclass=128, evtype=3` re-selection; disclosure removed (#26). |
| F10 SN TS without reoptimize | `Ts(..., reoptimize=True)` in both channels. |
| F11 merged_raw stale checksums | DISCLOSED (#27b); all analyzed files verify. |

## Audit question

Do the run-4 fixes resolve each run-3 finding without introducing new defects?
Specifically: is the corrected diffuse justification (#16, measured table)
now accurate and is freezing defensible on identifiability grounds for a
1300 s window; does the fixed-index UL make the 3xUL injection test valid;
is the narrowed fit-quality exemption correct; and are the four explicitly
open items (#27) acceptable to close M1b, or does any of them block?
