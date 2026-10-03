Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019fbb7d-e10c-7212-9f52-29db17aa43a4
--------
user
READ-ONLY AUDIT of milestone M1b (archival engine) for the RubinLAT project.
Work from the repository root. Do NOT modify any files.

Read, in this order:
  1. audits/M1b_engine/run4/SPEC.md          (milestone definition + audit question)
  2. audits/M1b_engine/run4/KNOWN_LIMITS.md  (documented deviations — judge them)
  3. audits/M1b_engine/run4/MANIFEST.md      (hashes, rerun commands, artifact paths)
  4. The engine sources: engine/fetch.py, engine/prep.py, engine/rubinlat_search.py,
     engine/connector.py, engine/rubinlat_run.py, engine/regress_*.py
  5. The gate artifacts listed in MANIFEST.md (gate.json files, reports, logs)

Answer the SPEC's audit question. Specifically verify:
  (1) each gate.json is the genuine product of its stated rerun command on the
      pinned inputs (spot-check hashes from MANIFEST.md);
  (2) the gate implementations enforce the §9 criteria faithfully — no
      threshold softening beyond what KNOWN_LIMITS discloses; scrutinize
      KNOWN_LIMITS #2 (TS convention + configuration iteration) especially:
      is the 2-dof TS convention and the paper-recipe rebuild scientifically
      legitimate, or does it constitute gate-shopping?
  (3) the physics of each chain (GRB unbinned: gtselect/gtmktime/ltcube/
      diffrsp/expmap consistency, zmax vs roicut logic, IRF match; SN binned:
      ccube/bexpmap geometry, edisp consistency across expcube2/srcmaps/
      BinnedConfig, diffuse handling, frozen-Gal justification; TS-map
      refinement: null-model convention, Delta-TS radii; injection: gtobssim
      flux units m^-2 vs cm^-2, event superposition validity, seed handling);
  (4) the connector's tolerant schema parsing and the latency-floor logic in
      rubinlat_run.py.

Output format (markdown):
  ## VERDICT: PASS | FAIL
  ## Findings
  For each finding: [severity: critical/major/minor] [file:line] problem,
  evidence, and the minimal fix. A finding backed by a misreading of the code
  is worse than no finding — verify line numbers and quoted code before
  reporting. If a criterion is met, say so explicitly with the artifact that
  proves it.
  ## Criterion-by-criterion table
  §9 criterion | met? | evidence artifact

RUN-2 ADDENDUM: this is the re-gate after your run-1 FAIL
(audits/M1b_engine/run1/codex_findings.md — read it). SPEC.md maps each run-1
finding to its fix. For each of the 13 run-1 findings, verify the fix is real
and complete (not cosmetic), then judge the new gate results. Also audit the
NEW code paths introduced by the fixes: profiles.py (single config source),
fgl_xml.py (native DR4 shapes — check parameter/scale conventions for
LogParabola and PLSuperExpCutoff4 against the fermitools XML spec),
_fit_with_status, srcprob_covariates, _pick_finite, the astropy time-scale
conversion (anchor: 090902B trigger 2009-09-02T11:05:08.31 UTC = MET
273582310.31), and the filtered injection merge.

RUN-3 ADDENDUM: this is the second re-gate. Read BOTH prior findings files
(audits/M1b_engine/run1/codex_findings.md, run2/codex_findings.md). run4/SPEC.md
maps each run-2 finding to its fix. Verify each fix is real; scrutinize
especially: (a) the frozen-diffuse GRB treatment (KNOWN_LIMITS #16) — sound
for 1300 s windows?; (b) the fit-quality/at-bound machinery (_fit_with_status)
— complete and correctly exempting only the target on the UL path?;
(c) the UL diagnostics validation; (d) the formal injection re-selection with
its INDEF class disclosure (#17); (e) the new SN fixture window completeness.

RUN-4 ADDENDUM: third re-gate. Read run1/, run2/ AND run3/codex_findings.md.
run4/SPEC.md maps every run-3 finding to its fix. Verify each; scrutinize
especially (a) the corrected diffuse-sensitivity table in KNOWN_LIMITS #16
against the archived audits/M1b_engine/diffuse_sensitivity_090902B.json —
is the identifiability argument sound and are the numbers right; (b) the
fixed-index UL and whether the injection now genuinely tests 3xUL; (c) the
narrowed at-bound exemption and the covariance/finite-error checks; (d) that
the gates really are products of clean code-frozen reruns. State explicitly
whether the four open items in KNOWN_LIMITS #27 block M1b or are acceptable
disclosures for an archival-engine milestone.

MANIFEST_SHA256=edc2526313c37b242ad6a19a57a4bf9e02cf13075d01866931636247daf18cf0
codex
I’ll treat this as a forensic, read-only re-gate. I’ll first consume the run-4 audit packet in the exact order given, then inspect sources and artifacts, reproduce the safe rerun/hash checks, and trace every prior finding through its claimed fix. No files will be changed.
exec
/bin/zsh -lc "sed -n '1,240p' audits/M1b_engine/run4/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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

exec
/bin/zsh -lc "sed -n '1,360p' audits/M1b_engine/run4/KNOWN_LIMITS.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M1b — KNOWN LIMITS (audit run 2)

Carried-forward and new disclosures. Run-1 findings and their fixes are mapped
in SPEC.md; items below are what REMAINS imperfect by design or disclosure.

1. **SN channel is single-component binned** (no PSF-type summed likelihood) —
   unchanged from run 1, still the documented tolerance case (TS gate
   [20,40]). One zmax=100 for the whole band (Li et al. configuration; the
   reference paper splits 90/105 at 1 GeV) — a disclosed approximation.

2. **SN gate now runs the general CLI profile** (PROFILE_SN_R2: Gal+iso free,
   field-source norms free <3°, native shapes). The reference paper's W2
   recipe runs as a disclosed informational cross-check. Consequence: the
   gated TS is NOT the paper's exact configuration and may sit lower in the
   [20,40] window; the tolerance was defined for exactly this class of
   configuration difference.

3. **Configuration iteration history (full disclosure, cumulative).**
   SN: run A zmax=90/no-edisp/Gal-free/1-dof TS=18.6 FAIL; run B same
   products, 2-dof TS convention (paper's stated dof) TS=19.9 FAIL; run C
   paper-recipe rebuild TS=30.1 (gate of audit run 1); run D (this bundle)
   CLI-profile + native shapes — see gate.json. Every change moved toward
   either the reference configuration or the CLI configuration; thresholds
   never moved. Preserved logs listed in MANIFEST.

4. **UL estimator history (run-1 major, now disclosed).** The engine first
   used profile-likelihood UpperLimits; the empty-field injection fixture
   exposed its under-coverage at the zero-count floor (UL 3.83e-7 -> 2 sim
   photons). The estimator was then fixed to the convention already named in
   the regression spec (Bayesian calc_int 95%, Helene) and is now predeclared
   in profiles.py with NO fallback (ul_status records failure; gates fail
   closed). The run-1 empty-field gate.json produced under the switched
   estimator was discarded with its fixture (seed change, see #5).

5. **Empty-field fixture moved** (run-1 major: 4FGL J0957.6+5523 at 0.51°).
   New seed (354.0, -11.75), nearest DR4 source 4.375°. The observability
   anchor uses theta<=65° because the 2015 rocking profile never holds this
   field inside 40° for 1300 s contiguous; 65° is inside the usable FoV (the
   sigma_sys calibration sample contains detected bursts at theta>75°).
   GRB-channel model remains diffuse-only + target (validated stage2
   convention; nearest catalog source is 4.4° away here).

6. **Injection remains source-only gtobssim superposed on real background**
   (no diffuse simulation); sim rows now pass the analysis selection before
   merging and the gate reports n_injected_analyzed. Single fixed seed
   (20260731) — one Poisson realization, not an efficiency curve (that is
   M2b's injection-recovery machinery).

7. **sigma_sys covariates** now follow the calibration's definition
   (gtsrcprob P>0.90). Residual limit: gtsrcprob runs on the fitted model of
   the detection window; no per-photon energy-dispersion weighting. If
   srcprob fails the region is omitted (fail-closed), never proxied.

8. **Connector**: REST replay only (thin-connector scope). Fink/LSST
   exercised live; Fink/ZTF and ALeRCE coded but not exercised in this
   bundle; Lasair token-gated stub. LSST /sources rows carry no
   classification column -> channel from tag search or CLI override.
   Nullable-parse now searches keys AND rows for finite values; LSST
   midpointMjdTai handled as TAI end-to-end.

9. **gtmktime filter** remains the standard (DATA_QUAL>0)&&(LAT_CONFIG==1)
   for both channels (reference paper's exact filter unstated — UNVERIFIED
   in the notes file).

10. **code/ (M1a substrate) out of scope** — parked by the 2026-07-21 scope
    correction; M1a's own gate remains blocked separately.

11. **Engine still imports lat_sigma_sys from the sibling project** via
    sys.path (now hashed in MANIFEST); packaging deferred.

12. **Fixture concurrency**: heavy fixtures ran concurrently; wall-clock in
    logs reflects contention.

13. **Numeric-source-name fix (DIA prefix)** applies at the CLI entry; the
    engine library itself does not re-validate source names.

## Run-3 amendments

14. **Software-of-record deviation (disclosed per run-2 F2):** this machine
    runs fermitools 2.2.0 (build py39h5f0296b_0) + fermitools-data 0.18;
    the SN reference paper used Fermitools 2.4.0 + fermipy 1.4. The [20,40]
    single-component tolerance absorbs version-level differences; upgrading
    the env is deliberately out of scope for M1b (it would invalidate the
    validated stage2/σ_sys chain environment).

15. **profiles.py threading is broad but not total:** energy bounds
    (100 MeV–100 GeV), IRF name, and mktime filter remain module constants
    in prep.py in addition to their profile entries. They are identical by
    construction today and hashed via both files; full plumbing is
    engineering debt, not a correctness gap.

16. **GRB-channel diffuse treatment — CORRECTED (codex r3 F8).**
    The run-3 text claimed the frozen and free treatments agreed "to <1%".
    That number was never measured and is WRONG. Measured on the pinned
    090902B products (archived: audits/M1b_engine/diffuse_sensitivity_090902B.json,
    script engine/diffuse_sensitivity.py, TS with reoptimized null):

    | treatment | TS | vs frozen | fitted nuisances |
    |---|---:|---:|---|
    | Gal frozen, iso frozen (PROFILE_GRB_R3) | 3279.79 | — | fixed at 1.0 |
    | Gal frozen, iso free | 1905.90 | −41.9% | iso 1.522 ± 1.049 |
    | Gal free, iso free | 1906.12 | −41.9% | Gal 1.743 ± 0.487; iso 0.017 ± 0.401 |

    The effect is 42%, not <1%. The measurement nevertheless SUPPORTS freezing
    for a ~1300 s window, on identifiability grounds rather than the invalidity
    claim made in run 3: the free-diffuse fits are degenerate — the isotropic
    normalization carries a fractional error of 0.69 (Gal-frozen case) to 23
    (both-free case), i.e. it is unconstrained, and a free diffuse component
    absorbs a large share of a bright burst's counts once the null is properly
    reoptimized. Freezing removes an unidentifiable nuisance rather than
    hiding a real one.
    Robustness statement for the gate: EVERY treatment leaves 090902B far
    above the TS >= 1000 criterion (3280 / 1906 / 1906), so the §9 outcome does
    not depend on this choice.
    Residual limitation: the alternative codex suggested — anchoring the
    diffuse normalization from an off-window/long-window fit — is NOT
    implemented; it is the scientifically preferable long-term treatment and
    is deferred with this disclosure.
    Note also that these numbers differ from codex's run-3 measurements
    (it reported both-free TS 3129.94) because the engine now computes TS
    with `reoptimize=True` (its own r3 minor finding); with the approximate
    null the free-diffuse TS is overstated.

17. **Injection re-selection uses evclass/evtype INDEF** on the merged file:
    real rows already carry the original class cut; gtobssim events are
    generated by the P8R3_SOURCE_V3 IRF but carry no class bitmask, so a
    formal evclass=128 cut would spuriously drop every simulated event.

18. **EMPTYFIELD2 fixture data are unchanged from run 2** (codex verified the
    seed genuinely clear); the r3 rerun is a clean-directory rerun of the
    same pinned inputs under the hardened gates. The SN fixture DID change
    (SN2017egm_W2_v2, 5-s-complete window) and is freshly pinned.

19. **At-bound metric iteration (disclosed):** the first r3 SN gate FAILed on
    its own new at-bound check flagging 4FGL J1008.1+4706 (value 3.86 in
    [1e-4, 1e4]) — a false positive of the initial LINEAR-range-fraction
    tolerance (1e-3 of an 8-decade range = 10, flagging every faint-but-
    healthy normalization; it even flagged the SN target at 0.82). The metric
    was corrected to RELATIVE proximity to the bound value (tol 1e-2), which
    still catches the genuine run-2 pathology (iso at 0.0100000035 vs bound
    0.01, within 3.5e-7 relative) and clears parameters decades off their
    bounds. All three gates were rerun under the corrected metric; the
    pre-correction logs are preserved (regress_boundmetric_v1.log). This is a
    metric bug fix, not a tolerance widening: no gate threshold moved.

## Run-4 amendments

20. **Clean-rerun provenance (codex r3 F1).** Run-3 gates were produced by
    fit-only reruns over products built by an earlier code revision. For run 4
    the code was FROZEN first, then each gate was rerun into a fresh empty
    directory (`data/runs/*_r4`) by exactly the manifest command, with the
    complete combined log retained. Run-3 gate.json files are archived under
    `audits/M1b_engine/run3_artifacts/` for comparison.

21. **UL spectral hypothesis (codex r3 F7).** ULs are now computed after
    freezing the target index at `ul_reference_index = 2.0`; the injection
    simulates exactly that spectrum, so "3x UL" compares like with like. The
    run-3 UL (7.07e-7) came from a free-index fit and was NOT the matching
    hypothesis — the injected source was only 2.34x the Gamma=2 UL, i.e. the
    run-3 injection did not test the stated criterion. `gate.json` now records
    `ul_reference_index` and `sim_index`.

22. **Fit-quality validation scope (codex r3 F5).** The exemption is now
    narrow: ONLY the target normalization, ONLY at its lower bound, ONLY on
    the UL path (`target_norm_lower_exempt`). Added: covariance availability
    and a per-parameter finite/meaningful-error check (|err| <= 100|value|),
    which rejects the run-3 empty-field artifact's Gamma = -1.40 +/- 220.9.
    Injected-fit quality is serialized alongside the empty-field record.
    NOT implemented: residual-based goodness-of-fit diagnostics.

23. **UL diagnostics fail closed (codex r3 F6):** a missing `peak_fitstatus`
    is now a failure rather than a default success, and `ul_flux` /
    `flux_emin` / `flux_emax` must be finite.

24. **PFILES (codex r3 F2):** `run_search` no longer resets PFILES to the
    shared /tmp directory; the run-local path is threaded through likelihood,
    TS map, srcprob and injection.

25. **irf_index.fits (codex r3 F3):** hashed from the correct path
    (`.../lat/bcf/irf_index.fits`), mandatory — no `|| true` suppression.

26. **Injection re-selection now uses evclass=128, evtype=3** (codex r3 F9
    verified the simulated rows carry EVENT_CLASS=128 and EVENT_TYPE in
    {1,2}); the run-3 INDEF disclosure was wrong and has been removed.

27. **STILL OPEN, disclosed rather than fixed:** (a) `profiles.py` is not
    literally the sole configuration source — energy bounds, IRF name and
    filter remain module constants in prep.py that duplicate profile entries
    (identical by construction, both files hashed); the GRB/empty gates
    record the prep snapshot but not a profile release hash. (b) The
    `merged_raw.fits` intermediate still carries stale checksum cards (all
    ANALYZED files verify). (c) No residual goodness-of-fit test. (d) The
    off-window diffuse anchor of #16.

28. **Error-check scoping iteration (disclosed).** The first r4 empty-field
    run FAILed on the newly added finite-error check, which flagged the
    target normalization (value 1.63e-6, error 6.31e-3) as pathological.
    That was a FALSE POSITIVE: on the UL path the target normalization is
    legitimately consistent with zero, so a RELATIVE error criterion is
    meaningless there — the same modelling mistake as the earlier linear
    at-bound tolerance. The check is now scoped by parameter type:
      * normalization params -> relative criterion (|err| <= 100|value|),
        EXEMPT for the target on the UL path (same exemption as at_bound);
      * shape params (index etc.) -> ABSOLUTE criterion (|err| <= 10), which
        is what actually catches the Gamma = -1.40 +/- 220.9 artifact codex
        cited as the motivating case.
    Verified against all four cases (legitimate UL norm, non-exempt norm,
    pathological index, healthy index) before rerunning. No gate threshold
    moved. Because this edit changed engine code, the in-flight r4 runs were
    STOPPED and all three gates were rerun from scratch under the re-frozen
    code, so the clean-rerun provenance of #20 still holds; the first-attempt
    empty-field log is retained as evidence of the false positive.

exec
/bin/zsh -lc "sed -n '1,420p' audits/M1b_engine/run4/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M1b run4 — MANIFEST

Generated: 2026-08-01T04:03:23Z on Mac.lan

## Environment
```
python: Python 3.9.20
exact builds:
astropy                          6.0.1                 py39h5b4affa_0          conda-forge
astroquery                       0.4.7                 pyhd8ed1ab_0            conda-forge
fermitools                       2.2.0                 py39h5f0296b_0          fermi
fermitools-data                  0.18                  0                       fermi
numpy                            1.26.4                py39h28c39a1_0          conda-forge
scipy                            1.13.1                py39h038d4f4_0          conda-forge
fermitools installed
astropy 6.0.1
astroquery 0.4.7
numpy 1.26.4
scipy 1.13.1
conda env: /Users/salim/anaconda3/envs/threeML
```

## Audited sources + bundle docs (SHA256)
```
15f6818ff8fad87f0439629332ad64ccfd1cb0157f01bc75853a129126e677cb  engine/connector.py
65de12157f49a9d8541b4c798d248b31b353e2c733c59a1b18964dbc5900d14e  engine/diffuse_sensitivity.py
134de5750d6edc7b0ecb65bf66526e1b7ba0e68b66d9076d3755664b64336282  engine/fetch.py
c8ceea197c4f3bce4e2a396dddfd768dc6c02336260abd55e0281fe91d1ffe8f  engine/fgl_xml.py
83a18e57a85b10fe6589a319914698deb682982b5535caa7d213fefcb3d6e878  engine/prep.py
ceff7f89e1f2fd99d1b880d531bd08df7fdd2915963576b5058e51247b401be9  engine/profiles.py
db8ba31732d3ef428a65aa4844a439b4c5727a8420568f19355cb6c5da78196f  engine/regress_emptyfield.py
cf4dcc5a5431be4c8c333a068a0d987bb0b4ebe879ff883a37c1615c67913b74  engine/regress_grb090902b.py
af4f2043ff11f1201ed2fda3ee499a2889f30ea1860ff22933092cb864ae2dfe  engine/regress_sn2017egm.py
71bce85412607db2591bed11adbe0cef399895a67c2e3f0af6744e081ddaf822  engine/rubinlat_run.py
5e02b084801b24cb052bde88c02a721d9711ec24c00f7494d146d80fa61625b9  engine/rubinlat_search.py
8b5f729cf60960bd02e0f7dbb1f358bb7a3af90998fd4083f28684867727b320  engine/search_at2026wki.py
fa6f2791a80a93a7fc79fc374f074dc5c34947e37b28ec67ef9c1dbae24b31b8  audits/M1b_engine/run4/SPEC.md
0fc0bb73d5bf33a10e2cb6d4cdb4ccb3b531bdc4bc73d9e016ae4108caf69d09  audits/M1b_engine/run4/KNOWN_LIMITS.md
89315f5c07ef7511592e0f20145808ab16e37a30ba568fdd8a227e846f76e67e  audits/M1b_engine/run4/audit_prompt.txt
16915bdbf67558a1494fbed7a8bfe95296bb224a0c5d18a160c6a7924f49c6dc  audits/M1b_engine/run4/make_manifest.sh
```

## Helper/config dependencies (SHA256)
```
80536ed667532a93deba21396c8fced25f85d1bb9bf91a0f8a6f1addbe07e0b3  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py
63d9fcf88017d0e7f664f9b475dc52229eb9434f65f01586943cc5aa7f5b0576  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/__init__.py
2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/data/posterior.npz
e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit
fcc2ed9d3aea4babc55b99beaceed1c6066049f6c7a958f86368ceeb9a124996  notes/sn2017egm_regression_target.md
804bebb96808da9f54c74cb38646856e350f12ea1680fdda0fa048753077ac62  PROJECT_BRIEF.md
6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
```

## Diffuse / CALDB / IRF dependencies (SHA256)
```
2cef0173af218c6aa3d644b5a477eae00b0079d7a11d1a911f897e33fcc56285  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits
db12b756f33d84153e3a3084d9833dafa68f51dbd3c2685c60c5bc9b129fa095  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
808414ef6db1a8e6b7e361021499f55e3f39fb3cc2e3446530f83294de243e87  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits
d8b9df1ed9f1bdb61cabfaddc4824953b1de8ee29910b7802590e075e74ce3f0  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config
2fee015b371b33feda646cf858f71c4c2d6071d8517c704233775cfab75d2adf  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
73cd88da29ce9a0f899c4fc756e0970c16597a7edf8c7d8a54f69dbc4ad636e4  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
a2a4166c17af6a70e86775e86bc32bc1baba82b9c50eee266161d466822b774e  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
d7c0283ebff86a383606d6a446085a942463abc37f506d5545eca16bee787e68  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/caldb.indx
b3c56d08f6979a2124213f83a7f8f653f46cb8f9613ba0079deb215265cf8325  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/irf_index.fits
```

## Pinned fetch inputs (SHA256)
```
1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
8da1354b7ba91eadfb4905e162586518c003aa5f72c0174b8c737d6e23d8d41f  data/fetch/GRB090902B_fresh/ph_list.txt
d0f46809f8da7833c1448fb7685613c4089d08056b47e7fbc50efc4fd7b9a075  data/fetch/GRB090902B_fresh/fetch_manifest.json
c2f13c690c8ce52d9923ee96888ebffec624b5cc6850a24062f9f439479ef007  data/fetch/SN2017egm_W2_v2/ph_0000.fits
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/fetch/SN2017egm_W2_v2/ft2.fits
0e085548b9e11b8fb13192c992f8dbfb77f926d790f36f2072095f05107dc1b5  data/fetch/SN2017egm_W2_v2/ph_list.txt
ad3aa5a7ab195a4e0cc4ced0a87f06333623b33e0fb3cf6c3853f2ffed48d829  data/fetch/SN2017egm_W2_v2/fetch_manifest.json
5d9a51a6610291ef3f6b764a214ead3fb5ab470ec5baa5b6ef5bab52b7bc550f  data/fetch/EMPTYFIELD2_day/ph_0000.fits
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/fetch/EMPTYFIELD2_day/ft2.fits
c8e519788e1009802d4e230e395084dfaaec5a6d0078df5bbc3e0813adc20598  data/fetch/EMPTYFIELD2_day/ph_list.txt
68750fae4b47006d4f89edb7ab5c0c11a123da54aaf39097c79c2cf9ac878344  data/fetch/EMPTYFIELD2_day/fetch_manifest.json
```

## Chain products per gated run (SHA256, complete)
```
b9e9cb9e6b1ebc72e0c40e895252e9229e8d98d86ac212ed66e0db8f174e5258  data/runs/GRB090902B_r4/tsmap_nogrb.fits
71bbaae237687e8d93dc803c18e4afc92b07333256b51e43b486f5632b085420  data/runs/GRB090902B_r4/gtmktime.fits
5dc59a18daa78c8d534d394c2eb46a5dc1b3f21e916713d92b8d021377779559  data/runs/GRB090902B_r4/model_fitted.xml
71bbaae237687e8d93dc803c18e4afc92b07333256b51e43b486f5632b085420  data/runs/GRB090902B_r4/ft1.fits
bdaffd58e2c824e80ee484471a97955883a0f9210cc35d2a92f162853802b16a  data/runs/GRB090902B_r4/model_nogrb.xml
17d53453ace6d26bfd4fe67e9d801b63a724f166e1e1956731e8f52037822568  data/runs/GRB090902B_r4/rubinlat_report/report.json
4b85df5ebe3381ac76a996b4855bee6b30b79f99351553a1989fb093edfbf346  data/runs/GRB090902B_r4/gate.json
1eaf26fab40e57801e4949dd13742137e7ee4811022469cfb2aa59d12cea1637  data/runs/GRB090902B_r4/expmap.fits
16daccfc75c3b38e75b69cc5064ef844e1350100c528a346426b30216b21adc8  data/runs/GRB090902B_r4/model.xml
16692b2ce6621cad9a125c609975942c2b122be5fdfe14ff229018efd2d889bc  data/runs/GRB090902B_r4/diffrsp.fits
04f6e61f6f906babf4306f73cb07c71369c25356257cf1d5446c18138b3c1078  data/runs/GRB090902B_r4/selected.fits
2f173bcd97986bfc8c407e78ec973c839fe23b359e45a04e7f8d1cbc16f0a092  data/runs/GRB090902B_r4/ltcube.fits
d33b6d0ea5efe6852ad980e81fe3d38d32c14e16c26e2c82962a8baadd6e0f91  data/runs/GRB090902B_r4/prep_meta.json
04ed330549d0d92e72fae31add2f596a3871ca6c9857c0592225fa4d42a68819  data/runs/GRB090902B_r4/srcprob.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r4/ft2.fits
726717949d7973498e0b0b5b801b9f1901d7a15fbb0f4ac1edb1be84cb906a7b  data/runs/SN2017egm_W2_r4/ccube.fits
d3cba4e9bb81cfd67a15a9b4d372c3ca86146e19bf3268712e7b3ba2c0df275f  data/runs/SN2017egm_W2_r4/gtmktime.fits
79c05335dd57f8bdd65cdbf8a30ac184b49832f3e37bb6eb63d940fcd9474bab  data/runs/SN2017egm_W2_r4/model_fitted.xml
0e87c80ca851ecdffe66061d7f648a205877c288fb48463c3f5dd8f17d6644a6  data/runs/SN2017egm_W2_r4/rubinlat_report/report.json
7c5d3feab6055c61be84f0d563a7e7b0bfb926b19b1de7acaa0911bf609da086  data/runs/SN2017egm_W2_r4/gate.json
b6e7a29104da104001bab8a5132f0fae6b1978889d5d4d9b76a203488808c7ad  data/runs/SN2017egm_W2_r4/model.xml
6b109942a01ba9636e4df879b8f7d70a926f4004f1be90ec603e52aaddc5bf72  data/runs/SN2017egm_W2_r4/selected.fits
74d04de1d36d01e0a100ac05cae60b1fa4fc1c3ddf2b99fabafc0365d52f3565  data/runs/SN2017egm_W2_r4/ltcube.fits
4caa769967b00398187f346a4cc96173a5ed3d4ba22377242028990dd30b366b  data/runs/SN2017egm_W2_r4/prep_meta.json
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r4/ft2.fits
d2246854c282899cf5cd8c0e1b92262c700173529cc779ffe39b01b753d4a44e  data/runs/SN2017egm_W2_r4/bexpmap.fits
32992f7d4dbd120411226fb63d6a49580df7e87498a33d223bd9241e9df70308  data/runs/SN2017egm_W2_r4/srcmaps.fits
8b7222bdcccbb47f71b912696d4d73d8f80dfc0977aa012278028bbcaf3aa500  data/runs/SN2017egm_W2_r4_paper/ccube.fits
b0f2412f733e001f9a6189727f3051124edb50f4ffffc296e9edd08b1c8c6050  data/runs/SN2017egm_W2_r4_paper/gtmktime.fits
4885d20bf5bfc27a46784f5269b25fbbca43a97995ff43dc7a46f5337ef11ddc  data/runs/SN2017egm_W2_r4_paper/model_fitted.xml
50ad47bc185e51844d615f1e0c48447e04f8b85f94261beb2158bb68aaf30d61  data/runs/SN2017egm_W2_r4_paper/rubinlat_report/report.json
5317970b586b19691a3e8f84c1c9b0fae10af036ff91638f53fa7f0094a413f6  data/runs/SN2017egm_W2_r4_paper/model.xml
740a4708cf3ae03a63aafe400c44700022bf5158115d1f01f3b438b5178f99f2  data/runs/SN2017egm_W2_r4_paper/selected.fits
65fcea43aed19e4db50b51c248a62cc47106a128f71b4bcb0ebda19266c1706c  data/runs/SN2017egm_W2_r4_paper/ltcube.fits
2d7578986b1caa547f0b49f6360ef051309eafe6cf02c979318a44a405f432f0  data/runs/SN2017egm_W2_r4_paper/prep_meta.json
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r4_paper/ft2.fits
017c82acc952f4bbc12a3200040a0f68d686cbc004b5f5c842959b3884e69c06  data/runs/SN2017egm_W2_r4_paper/bexpmap.fits
fc5f8646df8ecbb31bdc4fe61574ab5af89c32b246e8bfa65b8f7518c737e1ad  data/runs/SN2017egm_W2_r4_paper/srcmaps.fits
bc830d860c292aedcaf53676b7bd386cb44e727cd975be8ab78cb641b0df8eca  data/runs/EMPTYFIELD2_r4/gtmktime.fits
6aa5386621f1134591cb4d09b731f3ee074f9ba78ad635a06367bd18d3f5b41b  data/runs/EMPTYFIELD2_r4/model_fitted.xml
bc830d860c292aedcaf53676b7bd386cb44e727cd975be8ab78cb641b0df8eca  data/runs/EMPTYFIELD2_r4/ft1.fits
bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r4/model_nogrb.xml
9f382ebe253044b20c0d99e5d7c42a2f5693dbd3e0e78f88c293f639989cdd3f  data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json
46f0727a31fd79b7e8ce0b1e33361ac4089409b4c8daca4a2953645a41806057  data/runs/EMPTYFIELD2_r4/gate.json
ab8d513f0b9203355b0ae98c59cf00b402145e6c3c756cff4a45eaa5fa4b3340  data/runs/EMPTYFIELD2_r4/expmap.fits
d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r4/model.xml
f724e5d4cca0995709b4d9510e1f40d4de4c425e879b2d33294e86af3326abca  data/runs/EMPTYFIELD2_r4/diffrsp.fits
2432a2f8be41d230f78b7ecdb6bf9ae22deba27da3619e695a30abc12ccba0db  data/runs/EMPTYFIELD2_r4/selected.fits
10c4676faf3cc01c52f68dc4b21acd1efb6b6434bc3aa0216a74989d81e353f4  data/runs/EMPTYFIELD2_r4/ltcube.fits
66afac52cb96a9fc669666af264974a33f386e7467d1d65f39bddfb80e12de7c  data/runs/EMPTYFIELD2_r4/prep_meta.json
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r4/ft2.fits
4ba8229ca3c11e6da4ba5867e8f12673baa62f0939a6e54667b744ff0c3e06a9  data/runs/EMPTYFIELD2_r4_inj/tsmap_nogrb.fits
9dc3c54f7d73f63f7c58f167bf99dbd2f911fa94b936c1637168df0bb461e3aa  data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits
6ae3c07827620087a71e7a0d572e3d3b81dde6beb29c958e04da01c061117917  data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits
5a09472bea6a8074c78eb76f7892cc4997d1bb8632eb3e6ada1f4ea049e01606  data/runs/EMPTYFIELD2_r4_inj/model_fitted.xml
9dc3c54f7d73f63f7c58f167bf99dbd2f911fa94b936c1637168df0bb461e3aa  data/runs/EMPTYFIELD2_r4_inj/ft1.fits
bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r4_inj/model_nogrb.xml
7f2c5f1f3efd37ac7605ee6ba305ea76fa4214e0aeedb67a09f44fc4a12833f2  data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json
b420a2b608f079f440f42357b4eabba667fa569219bfdd5e0396d89851aedbea  data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits
75d186cf3d8c7c6a2538eec69668823a3ae56b9f20664594893c7c1a71cc569d  data/runs/EMPTYFIELD2_r4_inj/expmap.fits
d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r4_inj/model.xml
f2946c33d572cb8d02f2d95b7d95d35dd6c8f3987a522756478d1e8c3a2039a8  data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits
957186e8438528509f887f9c046e97a7d351f238378847747196c4e75defd629  data/runs/EMPTYFIELD2_r4_inj/selected.fits
10c4676faf3cc01c52f68dc4b21acd1efb6b6434bc3aa0216a74989d81e353f4  data/runs/EMPTYFIELD2_r4_inj/ltcube.fits
66afac52cb96a9fc669666af264974a33f386e7467d1d65f39bddfb80e12de7c  data/runs/EMPTYFIELD2_r4_inj/prep_meta.json
a66fd6381a53b46cdf28c72a00f9795f99baaa1866fad98be3a8a5922bb562aa  data/runs/EMPTYFIELD2_r4_inj/srcprob.fits
e3aad5b82e7c4de57ba38f713fe92a0b31de85e364bee5ce66f674cef61f06a7  data/runs/EMPTYFIELD2_r4_inj/sim_model.xml
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r4_inj/ft2.fits
```

## Preserved logs incl. iteration history (SHA256)
```
a9271695e3d58d0d5fca0fcbfe781ccc0ee2128453c7358ffc681b16a683f87a  data/runs/GRB090902B_r4/regress.log
4217aac33ce81afd19833177a41a0253ef0b744ae9a9491a74f757f3fca0dae8  data/runs/SN2017egm_W2_r4/regress.log
bbd2cf81c44abff78064a8b2908bc06d5ce8df28c298992b5406b871d3d0c675  data/runs/EMPTYFIELD2_r4/regress.log
5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
af2132fc1f4c34c69b0b0643acf72cb6d322f1412de22a29ce5c5d4a4b4f0dd1  data/runs/SN2017egm_W2/regress_run2_ts19.9.log
f2d9897af8d5d111100119c893fefbfc155727170607fdc5912c5ca766d9d7f9  data/runs/SN2017egm_W2/gate_run2_ts19.9.json
8279dffda1b760436113126529e83b32b00c9c62f5a41f86dc398691a2f13f20  data/runs/SN2017egm_W2/regress.log
0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
b7ac1005b6c0601839799164d838265b13ea3d360d7424acdfa4c058a0e97594  data/runs/EMPTYFIELD/regress_run2_profileUL.log
3e0fe0d8c4cd8c90833b99a6dca1ab8b60f42bbf2ed3dbfaab93f2bded0b9b29  data/runs/EMPTYFIELD/regress.log
7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
7aed96e10db4d98196e1c9c4f0363cd599946339e524d35d30fc476b4d1b86c8  data/runs/GRB090902B_fresh/regress2.log
```

## Gate values (verbatim)
```json
--- data/runs/GRB090902B_r4/gate.json
{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2_r4/gate.json
{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
--- data/runs/EMPTYFIELD2_r4/gate.json
{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
```

## Empty-field seed selection (reproducible)
```
grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:
coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg
(script inline in session; catalog hash pinned above)
```

## RERUN.sh (the audit invocation itself, hashed)
\`\`\`
206d04429095debdc95a712506f1efff8539f9a077bddb126c55bf0073719fcc  audits/M1b_engine/run4/RERUN.sh
\`\`\`

## Rerun commands (cwd = repo root; each regenerates its gate.json)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python
rm -rf data/runs/GRB090902B_r4 && $PY -u engine/regress_grb090902b.py
rm -rf data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper && $PY -u engine/regress_sn2017egm.py
rm -rf data/runs/EMPTYFIELD2_r4 data/runs/EMPTYFIELD2_r4_inj && $PY -u engine/regress_emptyfield.py
(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)
```

codex
The run-4 packet claims clean reruns, unchanged thresholds, a fixed Γ=2 UL/injection hypothesis, and four remaining disclosures. I’m now building the exact prior-finding ledger before looking at implementation, so every claimed fix is tested against the original defect rather than its summary.
exec
/bin/zsh -lc "sed -n '1,420p' audits/M1b_engine/run1/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019fb932-a922-77b0-b477-dcecedb3447a
--------
user
READ-ONLY AUDIT of milestone M1b (archival engine) for the RubinLAT project.
Work from the repository root. Do NOT modify any files.

Read, in this order:
  1. audits/M1b_engine/run1/SPEC.md          (milestone definition + audit question)
  2. audits/M1b_engine/run1/KNOWN_LIMITS.md  (documented deviations — judge them)
  3. audits/M1b_engine/run1/MANIFEST.md      (hashes, rerun commands, artifact paths)
  4. The engine sources: engine/fetch.py, engine/prep.py, engine/rubinlat_search.py,
     engine/connector.py, engine/rubinlat_run.py, engine/regress_*.py
  5. The gate artifacts listed in MANIFEST.md (gate.json files, reports, logs)

Answer the SPEC's audit question. Specifically verify:
  (1) each gate.json is the genuine product of its stated rerun command on the
      pinned inputs (spot-check hashes from MANIFEST.md);
  (2) the gate implementations enforce the §9 criteria faithfully — no
      threshold softening beyond what KNOWN_LIMITS discloses; scrutinize
      KNOWN_LIMITS #2 (TS convention + configuration iteration) especially:
      is the 2-dof TS convention and the paper-recipe rebuild scientifically
      legitimate, or does it constitute gate-shopping?
  (3) the physics of each chain (GRB unbinned: gtselect/gtmktime/ltcube/
      diffrsp/expmap consistency, zmax vs roicut logic, IRF match; SN binned:
      ccube/bexpmap geometry, edisp consistency across expcube2/srcmaps/
      BinnedConfig, diffuse handling, frozen-Gal justification; TS-map
      refinement: null-model convention, Delta-TS radii; injection: gtobssim
      flux units m^-2 vs cm^-2, event superposition validity, seed handling);
  (4) the connector's tolerant schema parsing and the latency-floor logic in
      rubinlat_run.py.

Output format (markdown):
  ## VERDICT: PASS | FAIL
  ## Findings
  For each finding: [severity: critical/major/minor] [file:line] problem,
  evidence, and the minimal fix. A finding backed by a misreading of the code
  is worse than no finding — verify line numbers and quoted code before
  reporting. If a criterion is met, say so explicitly with the artifact that
  proves it.
  ## Criterion-by-criterion table
  §9 criterion | met? | evidence artifact

MANIFEST_SHA256=0ecbb979238ffa64f770ec39dd42f388852f5c42a8cab868ee00cd5c57abb4de
codex
I’ll perform this as a strict read-only audit and preserve the requested reading order. I’ll first authenticate the manifest, extract the exact gate criteria and rerun claims, then review code and artifacts with independent cross-checks for the GRB, SN/TS-map/injection, and connector/latency paths.
  → Read SPEC.md, KNOWN_LIMITS.md, and MANIFEST.md in the required order; verify manifest hash
  • Inspect all engine sources and map each §9 criterion to implementation
  • Inspect and authenticate gate artifacts, reports, and logs; reproduce or independently validate rerun results
  • Assess scientific legitimacy and gate-shopping risk, then produce line-verified findings and criterion table
exec
/bin/zsh -lc "sed -n '1,260p' audits/M1b_engine/run1/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M1b — archival engine: SPEC (audit run 1)

## Milestone definition (verbatim from PROJECT_BRIEF.md §9)

> - **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
>   Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
>   Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
>   `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
>   position within 0.1° of XRT; empty-field UL present with converged fit; injected
>   source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.

## Deliverable under audit

The `engine/` package (NOT the parked `code/` broker substrate — see
KNOWN_LIMITS #10):

- `engine/fetch.py` — LAT Data Server photon fetch for arbitrary
  (position, window): submit (astroquery LATDataQuery) + poll + multi-chunk
  download + `@ph_list` convention + cache manifest.
- `engine/prep.py` — data prep for both channels: `prep_grb` (unbinned,
  the validated stage2 chain generalized) and `prep_sn` (binned single-component
  translation of the A&A 709 A229 config: 0.1–100 GeV, 10°×10° ROI, 0.05° pix,
  24 log bins, 4FGL-DR4 to 15°, free norms <3°+diffuse).
- `engine/rubinlat_search.py` — seeded unbinned likelihood (GRB) + binned
  likelihood (SN) + TS-map position refinement with ΔTS contour radii (ported
  from validated `stage2_localize.fit_r90`) + triplet/multiplet scan +
  σ_sys region (GRB domain only) + JSON/md report.
- `engine/connector.py` — THIN broker clients (Fink/LSST primary — live
  Rubin stream; Fink/ZTF, ALeRCE, Lasair-stub) → `AlertTarget`.
- `engine/rubinlat_run.py` — end-to-end CLI: alert-or-position → fetch →
  prep → search → report, with the T+12 h public-data latency floor.
- Regression drivers (the machine-checked gates; each writes `gate.json`):
  `engine/regress_grb090902b.py`, `engine/regress_sn2017egm.py`,
  `engine/regress_emptyfield.py`.

## Exit-criterion mapping

| §9 criterion | Where checked | Artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], pinned window | `regress_sn2017egm.py` | `data/runs/SN2017egm_W2/gate.json` |
| 090902B TS ≥ 1000 | `regress_grb090902b.py` | `data/runs/GRB090902B_fresh/gate.json` |
| 090902B refined position ≤ 0.1° from XRT | same (TS-map refinement) | same |
| empty-field UL, converged fit | `regress_emptyfield.py` stage (a) | `data/runs/EMPTYFIELD/gate.json` |
| injected 3×UL recovered TS ≥ 25 | `regress_emptyfield.py` stage (b) | same |
| input hashes pinned | MANIFEST.md SHA256 of every fetched input + product | `MANIFEST.md` |

## Audit question

Does `engine/` meet the §9 M1b exit criteria on the pinned fixtures, with every
quoted number backed by an on-disk artifact listed in MANIFEST.md? Specifically:
(1) are the four gate.json files genuine machine-checked results of the stated
commands (rerun commands in MANIFEST.md), (2) are the gate implementations
faithful to the criteria (no threshold softening beyond the documented
KNOWN_LIMITS), (3) is the physics of each chain sound (selection, ltcube zmax
consistency, IRF choice, diffuse handling, injection methodology), and (4) are
the deviations in KNOWN_LIMITS.md acceptable for an M1b (archival engine)
milestone or must any be fixed before PASS?

exec
/bin/zsh -lc "sed -n '1,320p' audits/M1b_engine/run1/KNOWN_LIMITS.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M1b — KNOWN LIMITS (audit run 1)

Deviations and simplifications we already know about. Each is either accepted
for M1b scope (say why) or deferred (say to where).

1. **SN channel is a single-component binned pipeline**, not the paper's
   PSF-type summed likelihood (that upgrade is an M-later engineering item).
   Otherwise the final configuration replicates the reference W2 recipe
   (A&A 709 A229 Sect. 3.3 / Li et al. single-component): zmax=100 for the
   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
   BinnedConfig), Gal diffuse norm FROZEN at the paper's 20-month value 0.89,
   iso free, 4FGL J1015.0+4926 norm free, other field sources frozen.
   Gate widened to TS ∈ [20,40] per the documented single-component tolerance
   in `notes/sn2017egm_regression_target.md`; cross-study spread is large
   (33 paper / 23.8 Li / 10.1 Acharyya).

2. **Configuration iteration history (full disclosure).** Run 1: zmax=90,
   no edisp, Gal free, frozen-Γ 1-dof TS → 18.6 FAIL. Run 2: same products,
   TS convention corrected to 2-dof Γ-free (matching how the paper quotes
   TS=33: "two degrees of freedom") → 19.9 FAIL, Γ=2.33 (in the paper band
   2.17±0.23). Run 3: full rebuild on the paper-exact recipe above (each
   change moves TOWARD the documented reference configuration, none is a
   threshold change) → result in `gate.json`. Preserved logs:
   `regress_run2_ts19.9.log`, `gate_run2_ts19.9.json` (run-1 log was
   overwritten before preservation started; its gate value 18.6 is quoted
   here and in the session transcript).

3. **Γ gate bound**: PROJECT_BRIEF §9 says Γ ∈ [1.7,2.6]; the notes file's
   derived table says [1.7,2.7]. The stricter §9 bound is enforced.

4. **Injection methodology** (`regress_emptyfield.py`): gtobssim simulates
   ONLY the injected source (no diffuse simulation); its photons are
   superposed on the REAL empty-field events (real background), gtdiffrsp
   recomputed on the merged file, standard chain re-run. Sim-absent FT1
   columns are zero-filled (only TIME/RA/DEC/ENERGY & co. matter to the
   unbinned likelihood chain). Fluxes: gtobssim `flux` attribute is in
   m⁻² s⁻¹ (converted from the cm⁻² s⁻¹ UL by 1e4).

5. **σ_sys region is GRB-domain only** — by design (the calibration is for
   short-window GRB localizations; the paper-review scope finding). The SN
   channel never applies it.

6. **gtmktime filter for the SN chain** is the standard
   `(DATA_QUAL>0)&&(LAT_CONFIG==1)` — the reference paper does not state its
   filter (flagged UNVERIFIED in the notes file).

7. **Fetch caching is name-keyed, not content-addressed.** `fetch_manifest.json`
   marks completeness; the M1a mirror's content-addressing is parked with the
   rest of `code/`. Input pinning for THIS audit is via MANIFEST.md SHA256s of
   the actual downloaded FT1/FT2 files.

8. **Connector is REST replay only** (scope correction 2026-07-21: thin
   connector, never a broker). No Kafka. Exercised live against Fink/LSST
   (object 170587117705494629, 18 alerts); Fink/ZTF + ALeRCE paths coded but
   not exercised in this bundle; Lasair needs a user token (stub raises with
   instructions). LSST `/api/v1/sources` rows carry no classification column,
   so channel comes from the tag search or CLI override; the schema-evolving
   row parse is tolerant and records matched keys in `AlertTarget.meta`.

9. **Empty-field choice** (150°, 55°), 2015-06-01 epoch: high-latitude
   (Lockman region), no 4FGL source at the seed; arbitrary quiet epoch.
   The criterion asks for one empty field, not a battery.

10. **`code/` (M1a substrate) is OUT OF SCOPE for this audit** — parked by the
    2026-07-21 scope correction ("connector to the brokers, not a broker of
    ourselves"). M1a's own gate remains blocked-at-run-3 separately.

11. **Engine imports `lat_sigma_sys` and `add_4fgl` from the sibling
    LAT_Localization_Systematics project via sys.path/vendor copies** —
    acceptable on this machine; packaging is deferred.

12. **The heavy fixtures ran concurrently on one machine**; wall-clock in
    logs reflects contention, not tool cost.

13. **All-numeric likelihood source names break gtsrcmaps** (CFITSIO parses
    `file[123...]` as an HDU number). Found via the AT2026qhy live replay;
    fixed in `rubinlat_run.py` by prefixing numeric diaObjectIds with "DIA".

14. **Two live end-to-end replays on real Rubin-era targets** are included as
    evidence beyond the §9 fixtures: diaObject 170587117705494629
    (AT 2026qhy, LSST deep-drilling SN candidate) and AT 2026wki
    (ZTF26abkoycd, TNS AstroNote 2026-232 orphan-afterglow candidate,
    user-requested). Neither has a pass/fail gate; they demonstrate the
    connector → fetch → prep → search → report chain on current sky.

exec
/bin/zsh -lc "shasum -a 256 audits/M1b_engine/run1/MANIFEST.md && sed -n '1,420p' audits/M1b_engine/run1/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
0ecbb979238ffa64f770ec39dd42f388852f5c42a8cab868ee00cd5c57abb4de  audits/M1b_engine/run1/MANIFEST.md
# M1b run1 — MANIFEST

Generated: 2026-07-31T17:21:35Z on 6e-28-3b-95-e9-b7.wlan.lsu.edu

## Environment
```
python: Python 3.9.20
fermitools: installed (no __version__)
astropy: 6.0.1
astroquery: 0.4.7
numpy: 1.26.4
conda env: /Users/salim/anaconda3/envs/threeML
FERMI refdata: share/fermitools/refdata (gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt)
4FGL catalog: ../LAT_Localization_Systematics/data/gll_psc_v35.fit (DR4)
```

## Audited sources (SHA256)
```
aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
db564bbf6d417f965a64557b4ce85f03a4a944f183134d1e39fd00f918b68109  engine/fetch.py
e2a918399b466596504e10f1583c540f494e7dc1c9cdd1a5140797325fc0d5b2  engine/prep.py
8e364685c4473f1723b2469b000e581a0316bc458515edc85a8bc0cc9be5cde0  engine/regress_emptyfield.py
3c0d050bccfa118de40544081dfd446124149bd83afc930eeba710dd5cf691fa  engine/regress_grb090902b.py
8da14d4baedfb99c84f02702de883c6965675988ff9193c8b51d3e9f07029efa  engine/regress_sn2017egm.py
fb6b2dc8b4e54894b3c4914ec69b4df4ebefc9091fc30a4aea33100eddf0ac61  engine/rubinlat_run.py
0eed1a8535fa29042a553be46786ee04fc04c4be2fdca3949ccbd36f97afab67  engine/rubinlat_search.py
6de9c85c5311b0545a07fb3fdab204406da8bb08f0164783ade72c1ffec7f3d4  engine/search_at2026wki.py
f503d891ed8e6bb848807c6de2bf8b52d8493c1a359e186b38041ec3e487ce78  audits/M1b_engine/run1/SPEC.md
c1713445c5b5e0ae8592228568f0e2622369aabf1e49d8848844218129028132  audits/M1b_engine/run1/KNOWN_LIMITS.md
17a986e2cdf0b64e35c2bb0e834fd0bce1046a565465763dd1248976db0fd11d  audits/M1b_engine/run1/audit_prompt.txt
```

## Pinned fixture inputs (SHA256)
```
1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
680d340adf275a5267e5ece350c2690b3ee4131ed8fd7f0fe9c95faa7e025f0d  data/fetch/SN2017egm_W2/ph_0000.fits
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits
23737cf1fa761622679600d1f0b0ea066805de2767ac5c565d1e2aca13e9c235  data/fetch/EMPTYFIELD_day/ph_0000.fits
20ea78592b997feab646265b9051a39671d5a43a6e38ab83f3ab6165dc384c52  data/fetch/EMPTYFIELD_day/ft2.fits
e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  ../LAT_Localization_Systematics/data/gll_psc_v35.fit
```

## Gate artifacts (SHA256)
```
7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
092b9d9fbab74162718f5920b31913cbeb11a20808b18511c96392d3b08ca5de  data/runs/GRB090902B_fresh/rubinlat_report/report.json
6559d733d31d7637761ba21a2ee2f7c66ca291020c0c7270f6d9d822254be463  data/runs/SN2017egm_W2/rubinlat_report/report.json
ee6ecd5094cf40975c3d0c0e48522bd37d9846a952b3bbe8b572ddeac6e15be6  data/runs/AT2026wki/at2026wki_result.json
```

## Gate values (verbatim)
```json
--- data/runs/GRB090902B_fresh/gate.json
{"gate": "PASS", "ts": 3164.5346041746034, "ts_threshold": 1000.0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 1906.5570068359375, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2/gate.json
{"gate": "PASS", "ts": 30.129600440704962, "index": -2.538060310986079, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051]}
--- data/runs/EMPTYFIELD/gate.json
{"gate": "PASS", "ts_empty": -8.02650339437605e-06, "ul95": 7.80000486793269e-07, "ts_injected": 28.343239948321525, "n_injected": 10, "inj_flux_factor": 3.0}
```

## Rerun commands (each regenerates its gate.json from the pinned inputs)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python   # cwd = repo root
$PY -u engine/regress_grb090902b.py    # -> data/runs/GRB090902B_fresh/gate.json
$PY -u engine/regress_sn2017egm.py     # -> data/runs/SN2017egm_W2/gate.json
$PY -u engine/regress_emptyfield.py    # -> data/runs/EMPTYFIELD/gate.json
$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay
$PY -u engine/search_at2026wki.py      # user-requested target
NOTE: regress reruns reuse cached chain products in data/runs/<fixture>/;
for a from-scratch rerun delete the run dir first (fetch dirs are the pinned inputs).
```

## Run logs preserved in run dirs
```
data/runs/EMPTYFIELD/regress.log 3678
data/runs/EMPTYFIELD/regress_run2_profileUL.log 7173
data/runs/GRB090902B_fresh/regress2.log 1838
data/runs/SN2017egm_W2/regress.log 12681
data/runs/SN2017egm_W2/regress_run2_ts19.9.log 941
```

codex
The supplied manifest authenticates exactly (`0ecbb9…b4de`). It claims three current gate files, despite the SPEC’s wording “four gate.json files”; the likely fourth is the preserved SN run-2 gate, which I’ll trace explicitly rather than assume. The disclosed SN evolution is scientifically plausible only if the final configuration was fixed by an external recipe and the artifacts prove a full, internally consistent rebuild—this is now a central audit check.
exec
/bin/zsh -lc 'wc -l engine/fetch.py engine/prep.py engine/rubinlat_search.py engine/connector.py engine/rubinlat_run.py engine/regress_*.py && shasum -a 256 engine/fetch.py engine/prep.py engine/rubinlat_search.py engine/connector.py engine/rubinlat_run.py engine/regress_*.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     144 engine/fetch.py
     237 engine/prep.py
     465 engine/rubinlat_search.py
     235 engine/connector.py
     114 engine/rubinlat_run.py
     148 engine/regress_emptyfield.py
      61 engine/regress_grb090902b.py
      63 engine/regress_sn2017egm.py
    1467 total
db564bbf6d417f965a64557b4ce85f03a4a944f183134d1e39fd00f918b68109  engine/fetch.py
e2a918399b466596504e10f1583c540f494e7dc1c9cdd1a5140797325fc0d5b2  engine/prep.py
0eed1a8535fa29042a553be46786ee04fc04c4be2fdca3949ccbd36f97afab67  engine/rubinlat_search.py
aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
fb6b2dc8b4e54894b3c4914ec69b4df4ebefc9091fc30a4aea33100eddf0ac61  engine/rubinlat_run.py
8e364685c4473f1723b2469b000e581a0316bc458515edc85a8bc0cc9be5cde0  engine/regress_emptyfield.py
3c0d050bccfa118de40544081dfd446124149bd83afc930eeba710dd5cf691fa  engine/regress_grb090902b.py
8da14d4baedfb99c84f02702de883c6965675988ff9193c8b51d3e9f07029efa  engine/regress_sn2017egm.py

exec
/bin/zsh -lc 'nl -ba engine/fetch.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat fetch — LAT Data Server photon fetch for an arbitrary position.
     2	
     3	Layer 2 of the pipeline: (ra, dec, t_window) -> FT1 chunk(s) + FT2 on disk.
     4	Generalizes the validated stage2_submit_all.py / stage2_bulk_download.py pair
     5	from LAT_Localization_Systematics:
     6	  * submit  — astroquery.fermi LATDataQuery for any position/window/radius
     7	  * poll    — watch the SSC result page until wget links appear
     8	  * download— grab ALL PH chunks (long windows split server-side) + the SC file
     9	
    10	Products land in <dest>/: ph_0000.fits[, ph_0001.fits, ...], ft2.fits,
    11	ph_list.txt (an @-list for gtselect), and fetch_manifest.json. Downstream prep
    12	always feeds gtselect "@ph_list.txt", so single- vs multi-chunk is transparent.
    13	
    14	Public LAT data latency is ~8-12 h (mission design); a query for a window whose
    15	end is more recent than that will come back empty or truncated — the caller
    16	(orchestration layer) owns the T_alert + 12 h scheduling floor, not this module.
    17	"""
    18	from __future__ import annotations
    19	
    20	import json
    21	import re
    22	import time
    23	from dataclasses import dataclass, asdict
    24	from pathlib import Path
    25	
    26	import requests
    27	
    28	PH_RE = re.compile(
    29	    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_PH[0-9]+\.fits")
    30	SC_RE = re.compile(
    31	    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_SC[0-9]+\.fits")
    32	
    33	MET_EPOCH_MJD = 51910.0  # 2001-01-01 00:00:00 UTC (leap seconds ignored: <5 s,
    34	                         # negligible against the >=100 s windows used here)
    35	
    36	
    37	def mjd_to_met(mjd: float) -> float:
    38	    return (mjd - MET_EPOCH_MJD) * 86400.0
    39	
    40	
    41	def met_to_mjd(met: float) -> float:
    42	    return met / 86400.0 + MET_EPOCH_MJD
    43	
    44	
    45	@dataclass
    46	class FetchResult:
    47	    name: str
    48	    query_url: str
    49	    status: str            # "ok" | "cached" | error string
    50	    ph_files: list
    51	    ft2: str | None
    52	    n_ph_chunks: int
    53	    dest: str
    54	
    55	
    56	def submit(ra: float, dec: float, radius_deg: float,
    57	           met_start: float, met_stop: float,
    58	           emin_mev: float = 100.0, emax_mev: float = 1e5) -> str:
    59	    """Submit a LATDataQuery; return the result-page URL (processing is async
    60	    server-side — pair with poll_download)."""
    61	    from astropy.coordinates import SkyCoord
    62	    import astropy.units as u
    63	    from astroquery.fermi import FermiLAT
    64	    return FermiLAT.query_object_async(
    65	        SkyCoord(ra * u.deg, dec * u.deg, frame="fk5"),
    66	        searchradius=str(radius_deg),
    67	        obsdates=f"{met_start}, {met_stop}", timesys="MET",
    68	        energyrange_MeV=f"{emin_mev:.0f}, {emax_mev:.0f}",
    69	        LATdatatype="Photon", spacecraftdata=True)
    70	
    71	
    72	def poll_download(name: str, query_url: str, dest: Path,
    73	                  max_wait_min: float = 45.0, poll_s: float = 45.0) -> FetchResult:
    74	    """Poll the result page; once ready, download every PH chunk + the SC file."""
    75	    dest = Path(dest)
    76	    dest.mkdir(parents=True, exist_ok=True)
    77	    manifest = dest / "fetch_manifest.json"
    78	    if manifest.exists():
    79	        prior = json.loads(manifest.read_text())
    80	        if prior.get("status") == "ok":
    81	            return FetchResult(**{**prior, "status": "cached"})
    82	
    83	    t0 = time.time()
    84	    while True:
    85	        try:
    86	            html = requests.get(query_url, timeout=30).text
    87	        except Exception as e:
    88	            return FetchResult(name, query_url, f"poll_error: {e}", [], None, 0, str(dest))
    89	        if "wget" in html:
    90	            ph_urls = sorted(set(PH_RE.findall(html)))
    91	            sc_urls = sorted(set(SC_RE.findall(html)))
    92	            if not ph_urls or not sc_urls:
    93	                return FetchResult(name, query_url, "no_PH_SC_links", [], None, 0, str(dest))
    94	            ph_files = []
    95	            try:
    96	                for i, u_ in enumerate(ph_urls):
    97	                    p = dest / f"ph_{i:04d}.fits"
    98	                    p.write_bytes(requests.get(u_, timeout=1200).content)

exec
/bin/zsh -lc "rg -n '"'^## VERDICT|''^## Findings|''^### F|''^'"\\| §9 criterion' audits/M1b_engine/run1/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
100:| §9 criterion | Where checked | Artifact |
3709:| §9 criterion | Where checked | Artifact |
7080:## VERDICT: FAIL
7084:## Findings
7123:| §9 criterion | met? | evidence artifact |
7133:## VERDICT: FAIL
7137:## Findings
7176:| §9 criterion | met? | evidence artifact |

exec
/bin/zsh -lc "sed -n '7040,7205p' audits/M1b_engine/run1/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    55	    """Superpose simulated source events on the real event file, preserving the
    56	    real file's column set and GTIs."""
    57	    with fits.open(real_ft1) as hr, fits.open(sim_ft1) as hs:
    58	        re_, se = hr["EVENTS"], hs["EVENTS"]
    59	        sim_cols = {c.name for c in se.columns}
    60	        n_new = len(se.data)
    61	        merged = fits.BinTableHDU.from_columns(re_.columns,
    62	                                               nrows=len(re_.data) + n_new,
    63	                                               header=re_.header)
    64	        for c in re_.columns:
    65	            if c.name in sim_cols:
    66	                merged.data[c.name][len(re_.data):] = se.data[c.name]
    67	            # columns absent from the sim file keep from_columns' zero-fill
    68	        order = np.argsort(merged.data["TIME"])
    69	        merged.data = merged.data[order]
    70	        out_hdus = fits.HDUList([hr[0].copy(), merged, hr["GTI"].copy()])
    71	        out_hdus.writeto(out, overwrite=True)
    72	    return n_new
    73	
    74	
    75	def main():

exec
/bin/zsh -lc "stat -f '%Sm %z %N' -t '%Y-%m-%dT%H:%M:%S' code/vendor/lat_loc/add_4fgl.py data/runs/SN2017egm_W2/model.xml data/runs/SN2017egm_W2/srcmaps.fits data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json engine/prep.py engine/rubinlat_search.py" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2026-07-20T12:15:10 5711 code/vendor/lat_loc/add_4fgl.py
2026-07-31T12:08:56 78016 data/runs/SN2017egm_W2/model.xml
2026-07-31T12:14:31 496281600 data/runs/SN2017egm_W2/srcmaps.fits
2026-07-31T12:03:49 442 data/runs/GRB090902B_fresh/gate.json
2026-07-31T12:14:39 150 data/runs/SN2017egm_W2/gate.json
2026-07-31T12:21:08 158 data/runs/EMPTYFIELD/gate.json
2026-07-31T12:04:35 10654 engine/prep.py
2026-07-31T12:15:53 20380 engine/rubinlat_search.py

The audit is complete: all requested files were read in order, listed hashes were checked, likelihood values were independently reproduced read-only, and the scientific/configuration findings were line-verified.
  ✓ Read SPEC.md, KNOWN_LIMITS.md, and MANIFEST.md in the required order; verify manifest hash
  ✓ Inspect all engine sources and map each §9 criterion to implementation
  ✓ Inspect and authenticate gate artifacts, reports, and logs; reproduce or independently validate rerun results
  ✓ Assess scientific legitimacy and gate-shopping risk, then produce line-verified findings and criterion table
codex
## VERDICT: FAIL

The reported numbers are reproducible from the cached products, but M1b’s stronger requirements—faithful machine gates, sound fixtures, exact input pinning, and validation of the CLI profile—are not met.

## Findings

- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.

- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.

- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.

- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.

- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.

- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.

- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.

- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.

- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.

- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.

- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.

- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.

- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.

### Explicitly verified

- `MANIFEST.md` hashes to the supplied `0ecbb979…`; every hash actually listed in it matches.
- GRB TS=3164.5346 and XRT separation=0.003979° are genuine. Selection, `roicut=yes`, zmax=105 in selection/ltcube, GTIs, diffuse response, exposure map, SOURCE/FRONT+BACK IRF, null-model TS map, and ΔTS thresholds 4.61/2.30 are consistent. Evidence: [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json), [report.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/rubinlat_report/report.json), and [regress2.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/regress2.log).
- The final SN products are a genuine full rebuild: 200×200×24, 0.05° counts cube; 700×700 exposure map; zmax=100; `edisp_bins=-2` in `gtexpcube2`, `gtsrcmaps`, and active `BinnedConfig`; Galactic fixed at 0.89, isotropic and J1015 free. Evidence: [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log), [prep_meta.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/prep_meta.json), and [model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml).
- KNOWN_LIMITS #2 is not SN gate-shopping: the `[20,40]` tolerance and paper recipe predate the run, W2 explicitly uses two source degrees of freedom, and increasing the single-component zmax restored the paper’s key 6.87-GeV photon that zmax=90 excluded. The single zmax=100 remains a disclosed approximation, not “paper-exact.”
- Injection flux conversion is correct: \(3\times7.8000049\times10^{-7}\ {\rm cm^{-2}s^{-1}}\times10^4=0.0234000146\ {\rm m^{-2}s^{-1}}\). Real-background superposition, fixed seed `20260731`, GTI/FT2/ltcube reuse, and response recomputation are otherwise valid. Evidence: [sim_model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml) and [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log).
- The latency branches themselves correctly delay GRB execution until window-end+12 h and truncate SN data at now−12 h; the defect is the time-scale conversion.

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], MJD 57939–58051 | **No — numerical value yes, machine gate/profile no** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gate.json): TS 30.1296, Γ 2.5381; Γ gate fails open and model differs from CLI |
| GRB 090902B TS ≥ 1000 | **Yes** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json): TS 3164.5346 |
| GRB refined position ≤0.1° from XRT | **Yes** | Same gate plus [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits): 0.003979° |
| Empty-field UL present with converged fit | **No — UL and actual convergence verified, but not machine-checked; fixture is not empty** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/gate.json) contains UL but no convergence status |
| Injected source at 3×UL recovered with TS ≥25 | **No — raw value yes, acceptance invalid** | Same gate: TS 28.3432; outcome depends on undisclosed UL switch and unmodeled nearby source |
| Every fixture input hash pinned | **No** | [MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) omits diffuse, CALDB/IRF, helper/config, and cached-product hashes |
tokens used
300,655
## VERDICT: FAIL

The reported numbers are reproducible from the cached products, but M1b’s stronger requirements—faithful machine gates, sound fixtures, exact input pinning, and validation of the CLI profile—are not met.

## Findings

- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.

- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.

- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.

- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.

- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.

- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.

- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.

- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.

- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.

- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.

- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.

- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.

- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.

### Explicitly verified

- `MANIFEST.md` hashes to the supplied `0ecbb979…`; every hash actually listed in it matches.
- GRB TS=3164.5346 and XRT separation=0.003979° are genuine. Selection, `roicut=yes`, zmax=105 in selection/ltcube, GTIs, diffuse response, exposure map, SOURCE/FRONT+BACK IRF, null-model TS map, and ΔTS thresholds 4.61/2.30 are consistent. Evidence: [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json), [report.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/rubinlat_report/report.json), and [regress2.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/regress2.log).
- The final SN products are a genuine full rebuild: 200×200×24, 0.05° counts cube; 700×700 exposure map; zmax=100; `edisp_bins=-2` in `gtexpcube2`, `gtsrcmaps`, and active `BinnedConfig`; Galactic fixed at 0.89, isotropic and J1015 free. Evidence: [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log), [prep_meta.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/prep_meta.json), and [model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml).
- KNOWN_LIMITS #2 is not SN gate-shopping: the `[20,40]` tolerance and paper recipe predate the run, W2 explicitly uses two source degrees of freedom, and increasing the single-component zmax restored the paper’s key 6.87-GeV photon that zmax=90 excluded. The single zmax=100 remains a disclosed approximation, not “paper-exact.”
- Injection flux conversion is correct: \(3\times7.8000049\times10^{-7}\ {\rm cm^{-2}s^{-1}}\times10^4=0.0234000146\ {\rm m^{-2}s^{-1}}\). Real-background superposition, fixed seed `20260731`, GTI/FT2/ltcube reuse, and response recomputation are otherwise valid. Evidence: [sim_model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml) and [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log).
- The latency branches themselves correctly delay GRB execution until window-end+12 h and truncate SN data at now−12 h; the defect is the time-scale conversion.

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], MJD 57939–58051 | **No — numerical value yes, machine gate/profile no** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gate.json): TS 30.1296, Γ 2.5381; Γ gate fails open and model differs from CLI |
| GRB 090902B TS ≥ 1000 | **Yes** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json): TS 3164.5346 |
| GRB refined position ≤0.1° from XRT | **Yes** | Same gate plus [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits): 0.003979° |
| Empty-field UL present with converged fit | **No — UL and actual convergence verified, but not machine-checked; fixture is not empty** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/gate.json) contains UL but no convergence status |
| Injected source at 3×UL recovered with TS ≥25 | **No — raw value yes, acceptance invalid** | Same gate: TS 28.3432; outcome depends on undisclosed UL switch and unmodeled nearby source |
| Every fixture input hash pinned | **No** | [MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) omits diffuse, CALDB/IRF, helper/config, and cached-product hashes |

exec
/bin/zsh -lc "rg -n '"'^## VERDICT|''^## Findings|''^### Explicitly verified|''^## Criterion-by-criterion table'"' audits/M1b_engine/run2/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2566:## VERDICT: FAIL
2570:## Findings
2598:### Explicitly verified
2607:## Criterion-by-criterion table
2619:## VERDICT: FAIL
2623:## Findings
2651:### Explicitly verified
2660:## Criterion-by-criterion table
11252:## VERDICT: FAIL
11258:## Findings
11320:## Criterion-by-criterion table
11334:## VERDICT: FAIL
11340:## Findings
11402:## Criterion-by-criterion table

exec
/bin/zsh -lc "sed -n '11220,11430p' audits/M1b_engine/run2/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    22	  "r90_total_deg": null,
    23	  "verdict": "LAT DETECTION: TS=29 (>=25), flux=1.70e-08 ph/cm2/s. Report to team; candidate GeV counterpart.",
    24	  "refined": null
    25	}     1	{
     2	  "status": "ok",
     3	  "n_events": 42039,
     4	  "n_4fgl": 120,
     5	  "fgl_shape_counts": {
     6	    "PowerLaw": 75,
     7	    "LogParabola": 44,
     8	    "PLSuperExpCutoff4": 1
     9	  },
    10	  "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2",
    11	  "channel": "sn",
    12	  "npix": 200,
    13	  "binsz": 0.05,
    14	  "enumbins": 24,
    15	  "zmax": 100.0,
    16	  "edisp_bins": -2,
    17	  "gal_norm": null,
    18	  "free_radius": 3.0,
    19	  "free_sources": []
    20	}
codex
The scientific configuration review is complete. The SN changes are not gate-shopping: the two-degree-of-freedom fit is the published normalization-plus-index convention, the thresholds never moved, and the paper recipe is non-gating. The FAIL instead comes from fail-open quality checks and incomplete pinning.
Completed the read-only source, artifact, provenance, physics, and run-1-fix audit; preparing the final line-verified verdict.
  ✓ Read SPEC, KNOWN_LIMITS, and MANIFEST in order and verify the supplied manifest hash
  ✓ Inspect engine sources, new run-2 paths, and all 13 run-1 findings
  ✓ Authenticate gate artifacts, reports, logs, hashes, and rerun provenance
  ✓ Audit GRB, SN, TS-map, injection, connector, and latency physics/logic
  ✓ Produce the verdict, findings, fix audit, and §9 table
codex
## VERDICT: FAIL

The three `gate.json` files are numerically genuine: every hash listed in the manifest matches, logs and reports agree with the gates, and independent read-only likelihood reconstruction reproduced the quoted values. However, the PASS decisions are not valid under the project’s fail-closed fit-quality rule, and the reruns are not based on a fully pinned input/environment set.

The SN two-degree-of-freedom convention and paper-recipe crosscheck are scientifically legitimate and do not constitute gate-shopping. The failure comes from convergence enforcement, provenance, and incomplete implementation fixes—not softened thresholds.

## Findings

- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.

- [severity: major] [audits/M1b_engine/run2/MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) Provenance remains incomplete. The supplied manifest hash is correct and every listed hash matches, but the reruns directly consume unpinned `ph_list.txt` files; only the effective-area IRF is hashed, omitting the effective PSF, energy-dispersion file, `caldb.indx`, and `irf_index.fits`. The environment says only “fermitools installed” at line 8; the actual installation is Fermitools 2.2.0 build `py39h5f0296b_0` plus fermitools-data 0.18, versus the paper’s 2.4.0 software of record. Moreover, [rubinlat_search.py:39](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:39) reuses mutable shared `/tmp/rl_pfiles` state, copying defaults only when absent. `RERUN.sh` also exists but is not hashed. Minimal fix: pin every direct list/CALDB/IRF input and the exact package build, use a fresh run-local PFILES directory, hash the executable rerun script, and disclose the software-version deviation.

- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not actually the claimed single configuration source. The regression and CLI pass only selected profile fields, while energy bounds, class/type, IRF, filters, projection/binning, TS thresholds, TS-map geometry, UL method, and source-probability threshold remain duplicated as defaults or constants in `prep.py` and `rubinlat_search.py`. Current CLI and regression values happen to agree, so the archived SN number does represent the current CLI behavior, but the run-1 architectural fix is incomplete and drift-prone. Minimal fix: pass and validate one complete profile object through preparation, likelihood, refinement, and reporting, and record the full effective configuration in each gate.

- [severity: major] [engine/rubinlat_search.py:183](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:183) required SN energy dispersion can silently fail open. Any exception reading metadata, importing `BinnedConfig`, or constructing it is swallowed, after which the fit proceeds without `edisp_bins=-2`. The archived chain did correctly apply `-2` in `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig`, but the gate implementation would accept an undisclosed no-edisp fit. Minimal fix: require the profile’s edisp setting, verify matching metadata and active likelihood configuration, and fail on any mismatch or exception.

- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.

- [severity: major] [engine/connector.py:172](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:172) `fink_lsst_resolve` calls undefined `_pick`. A valid mocked non-numeric/TNS resolver response raises `NameError`; numeric diaObjectIds and ZTF routing work. Minimal fix: add a nullable ID-specific picker that preserves the original string/integer value—using `_pick_finite` would round 18-digit identifiers through `float`.

- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).

- [severity: minor] [engine/regress_sn2017egm.py:31](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:31) Astropy correctly converts MJD 57939–58051 to MET `520905605–530582405`, but the pinned FT1/FT2 stop at `530582400`. The final five seconds of the claimed window are absent. Minimal fix: refetch/re-pin data covering the corrected bounds and machine-check raw-input coverage.

- [severity: minor] [engine/rubinlat_search.py:199](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:199) SN `npred` is calculated before the free-index refit and not refreshed. The report records `59.6189`; the final accepted fit predicts `110.7047`. TS, Γ, and flux are unaffected. Minimal fix: recompute `npred` after the final fit.

- [severity: minor] [engine/rubinlat_search.py:347](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:347) off-axis angle uses the row whose `START` is nearest the trigger rather than the interval containing it. For GRB 090902B this yields `50.89695°` instead of `50.27491°`; the resulting σ-systematics change is only \(6.3\times10^{-5}\) degrees. Minimal fix: select `START <= MET < STOP`, with nearest-midpoint fallback only for gaps.

- [severity: minor] [engine/regress_emptyfield.py:72](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:72) the filtered injection merge enforces energy, ROI, and time but not zmax, event class/type, or real-GTI membership. All nine pinned simulated events happen to satisfy the omitted conditions, so the current TS and analyzed count are correct. The write at line 87 also preserves stale FITS checksum cards, making merged `gtmktime.fits`/`ft1.fits` fail checksum verification. Minimal fix: pass merged events through the complete `gtselect`/`gtmktime` selection—or explicitly apply every condition—and recalculate/verify FITS checksums.

- [severity: minor] [engine/search_at2026wki.py:33](/Users/salim/Desktop/Projects/RubinLAT/engine/search_at2026wki.py:33) the in-scope auxiliary search still derives MET from POSIX time, omitting accumulated leap seconds, and line 58 performs its triplet scan on pre-`gtmktime` `selected.fits`. Minimal fix: use `fetch.met_now()` and scan `gtmktime.fits`.

### Verified as correct

- Authentication: manifest SHA-256 is exactly `089853c894d307943868a0248b3aad2b0389a2e3966df0142d9ae242e4990eb2`; all listed source, input, product, gate, and log hashes match. Logs, reports, FITS metadata, and independent read-only likelihood evaluations reproduce GRB TS `3164.534604`, SN TS `29.1512416`/Γ `2.4883546`, empty UL `8.9099107e-7`, and injected TS `41.2742908`. No numerical fabrication was found.

- GRB physics: [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/regress.log) and the FITS products establish consistent SOURCE/FRONT+BACK selection, `P8R3_SOURCE_V3`, zmax 105 in selection/ltcube, standard `gtmktime` with `roicut=yes`, identical post-mktime `ft1.fits`, and matching diffrsp/expmap/FT2/GTIs. [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/tsmap_nogrb.fits) uses the target-free diffuse null; ΔTS 4.61/2.30 is correct for two positional degrees of freedom, and neither contour hits the map edge. The refined XRT separation is genuinely `0.003979°`.

- SN physics: [prep_meta.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/prep_meta.json) and [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/regress.log) confirm a 200×200, 0.05° STG ccube with 24 energy bins and a 700×700 exposure map, consistent centers/energies/GTIs, `edisp_bins=-2` throughout, and adequate model-source margins. The gated general profile correctly frees Galactic/isotropic normalizations and source norms within 3°. The paper crosscheck’s Galactic `0.89` freeze and free J1015 normalization follow the independently derived 20-month recipe and remain non-gating.

- Native DR4 shapes are correct: `fgl_xml.py` maps LogParabola normalization, α, β, and pivot with the proper scales; PLSuperExpCutoff4 uses normalization scale \(K\), `IndexS` scale `−1`, catalog `ExpfactorS`, `Index2`, and pivot consistently with Fermitools. The artifact contains 75 PowerLaw, 44 LogParabola, and one PLSuperExpCutoff4 source.

- KNOWN_LIMITS #2/#3 are not gate-shopping. The paper explicitly reports normalization-plus-index as two source degrees of freedom; any candidate capable of passing TS≥20 necessarily enters the free-index refit. The two-dof change alone still failed at TS 19.9, thresholds never changed, and the paper recipe’s Γ `2.679`—outside the strict gate—is transparently retained only as a crosscheck. Gating the general CLI profile is the correct reading of “both profiles as CLI.”

- Injection physics is sound for the pinned realization. `3 × UL × 10⁴ = 0.0267297321 m⁻² s⁻¹`, exactly matching [sim_model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/sim_model.xml). Superposing source-only simulation on real background is valid here; responses were recomputed, all nine simulated events pass the full physical selection, and seed `20260731` is present in both the log and FITS metadata. The new field is genuinely clear: nearest DR4 source is `4.37535°` away.

- Connector core parsing is correct: `_finite`, `_pick_finite`, and `_parse_rows` skip null/NaN/Inf values, search alternate keys and older rows, preserve matched-key provenance, and treat `midpointMjdTai` as TAI. The required anchor reproduces exactly: `2009-09-02T11:05:08.31 UTC → MET 273582310.31`.

- Latency-floor logic is correct: incomplete GRB windows exit 2 before fetching; mature GRBs use `[-300,+1000]`; SN windows truncate at `now−12h`, and less than one day of mature SN data exits 2.

### Run-1 finding disposition

| # | Run-1 finding | Run-2 status |
|---:|---|---|
| 1 | Incomplete provenance | **Not complete** — listed hashes are correct, but direct lists, effective CALDB/IRFs, build lock, PFILES, and rerun-script hash remain missing. |
| 2 | Γ gate fails open | **Fixed** — finite in-range Γ and final status zero are unconditional. |
| 3 | SN gate config differs from CLI | **Behaviorally fixed, architecturally partial** — current effective settings match; `profiles.py` is not truly the sole source. |
| 4 | PowerLaw-only catalog simplifier | **Fixed** — native LP/PLEC4 shapes and scales are correct. |
| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
| 6 | Mutable/undisclosed UL estimator | **Partial** — estimator and history are predeclared/disclosed; returned validity diagnostics still fail open. |
| 7 | Non-empty empty field | **Fixed** — new seed is 4.375° from the nearest DR4 source. |
| 8 | Nullable connector parsing | **Fixed** for row parsing. |
| 9 | TAI/UTC/leap seconds | **Partial** — library, connector, and CLI fixed; SN pin is five seconds short and `search_at2026wki.py` remains naive. |
| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
| 11 | `--broker fink` KeyError | **Partial** — alias routing fixed, but the new non-numeric resolver path calls undefined `_pick`. |
| 12 | Triplet used pre-mktime events | **Fixed for the gated GRB**, but still present in `search_at2026wki.py`. |
| 13 | Injection merge unfiltered | **Partial** — current energy/ROI/time count is corrected; complete analysis selection and checksums are not enforced. |

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], MJD 57939–58051, CLI profile | **No, strictly** — TS/Γ/current CLI configuration pass, but the pinned inputs end five seconds early and required edisp is not fail-closed | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/gate.json), [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/regress.log), [raw FT1](/Users/salim/Desktop/Projects/RubinLAT/data/fetch/SN2017egm_W2/ph_0000.fits) |
| GRB 090902B TS ≥1000 with converged fit | **No, strictly** — TS `3164.5346` is genuine, but the diffuse nuisance is boundary-stuck | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/gate.json), [model_fitted.xml:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26) |
| GRB refined position within 0.1° of XRT | **Yes, numerically** — `0.003979°`; contour construction is correct | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/gate.json), [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/tsmap_nogrb.fits) |
| Empty-field UL present with converged fit | **No** — UL is genuine and its internal UL fit succeeded, but the free isotropic nuisance violates the bound rule | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/gate.json), [model_fitted.xml:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26) |
| Source injected at 3×UL recovered with TS ≥25 | **No, strictly** — raw TS `41.2743` and flux conversion pass, but the injected fit has the same boundary violation | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/gate.json), [injection model:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26) |
| Every fixture input hash pinned | **No** | [MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) |

Read-only audit completed; no repository files were modified.
tokens used
462,622
## VERDICT: FAIL

The three `gate.json` files are numerically genuine: every hash listed in the manifest matches, logs and reports agree with the gates, and independent read-only likelihood reconstruction reproduced the quoted values. However, the PASS decisions are not valid under the project’s fail-closed fit-quality rule, and the reruns are not based on a fully pinned input/environment set.

The SN two-degree-of-freedom convention and paper-recipe crosscheck are scientifically legitimate and do not constitute gate-shopping. The failure comes from convergence enforcement, provenance, and incomplete implementation fixes—not softened thresholds.

## Findings

- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.

- [severity: major] [audits/M1b_engine/run2/MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) Provenance remains incomplete. The supplied manifest hash is correct and every listed hash matches, but the reruns directly consume unpinned `ph_list.txt` files; only the effective-area IRF is hashed, omitting the effective PSF, energy-dispersion file, `caldb.indx`, and `irf_index.fits`. The environment says only “fermitools installed” at line 8; the actual installation is Fermitools 2.2.0 build `py39h5f0296b_0` plus fermitools-data 0.18, versus the paper’s 2.4.0 software of record. Moreover, [rubinlat_search.py:39](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:39) reuses mutable shared `/tmp/rl_pfiles` state, copying defaults only when absent. `RERUN.sh` also exists but is not hashed. Minimal fix: pin every direct list/CALDB/IRF input and the exact package build, use a fresh run-local PFILES directory, hash the executable rerun script, and disclose the software-version deviation.

- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not actually the claimed single configuration source. The regression and CLI pass only selected profile fields, while energy bounds, class/type, IRF, filters, projection/binning, TS thresholds, TS-map geometry, UL method, and source-probability threshold remain duplicated as defaults or constants in `prep.py` and `rubinlat_search.py`. Current CLI and regression values happen to agree, so the archived SN number does represent the current CLI behavior, but the run-1 architectural fix is incomplete and drift-prone. Minimal fix: pass and validate one complete profile object through preparation, likelihood, refinement, and reporting, and record the full effective configuration in each gate.

- [severity: major] [engine/rubinlat_search.py:183](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:183) required SN energy dispersion can silently fail open. Any exception reading metadata, importing `BinnedConfig`, or constructing it is swallowed, after which the fit proceeds without `edisp_bins=-2`. The archived chain did correctly apply `-2` in `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig`, but the gate implementation would accept an undisclosed no-edisp fit. Minimal fix: require the profile’s edisp setting, verify matching metadata and active likelihood configuration, and fail on any mismatch or exception.

- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.

- [severity: major] [engine/connector.py:172](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:172) `fink_lsst_resolve` calls undefined `_pick`. A valid mocked non-numeric/TNS resolver response raises `NameError`; numeric diaObjectIds and ZTF routing work. Minimal fix: add a nullable ID-specific picker that preserves the original string/integer value—using `_pick_finite` would round 18-digit identifiers through `float`.

- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).

- [severity: minor] [engine/regress_sn2017egm.py:31](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:31) Astropy correctly converts MJD 57939–58051 to MET `520905605–530582405`, but the pinned FT1/FT2 stop at `530582400`. The final five seconds of the claimed window are absent. Minimal fix: refetch/re-pin data covering the corrected bounds and machine-check raw-input coverage.

- [severity: minor] [engine/rubinlat_search.py:199](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:199) SN `npred` is calculated before the free-index refit and not refreshed. The report records `59.6189`; the final accepted fit predicts `110.7047`. TS, Γ, and flux are unaffected. Minimal fix: recompute `npred` after the final fit.

- [severity: minor] [engine/rubinlat_search.py:347](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:347) off-axis angle uses the row whose `START` is nearest the trigger rather than the interval containing it. For GRB 090902B this yields `50.89695°` instead of `50.27491°`; the resulting σ-systematics change is only \(6.3\times10^{-5}\) degrees. Minimal fix: select `START <= MET < STOP`, with nearest-midpoint fallback only for gaps.

- [severity: minor] [engine/regress_emptyfield.py:72](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:72) the filtered injection merge enforces energy, ROI, and time but not zmax, event class/type, or real-GTI membership. All nine pinned simulated events happen to satisfy the omitted conditions, so the current TS and analyzed count are correct. The write at line 87 also preserves stale FITS checksum cards, making merged `gtmktime.fits`/`ft1.fits` fail checksum verification. Minimal fix: pass merged events through the complete `gtselect`/`gtmktime` selection—or explicitly apply every condition—and recalculate/verify FITS checksums.

- [severity: minor] [engine/search_at2026wki.py:33](/Users/salim/Desktop/Projects/RubinLAT/engine/search_at2026wki.py:33) the in-scope auxiliary search still derives MET from POSIX time, omitting accumulated leap seconds, and line 58 performs its triplet scan on pre-`gtmktime` `selected.fits`. Minimal fix: use `fetch.met_now()` and scan `gtmktime.fits`.

### Verified as correct

- Authentication: manifest SHA-256 is exactly `089853c894d307943868a0248b3aad2b0389a2e3966df0142d9ae242e4990eb2`; all listed source, input, product, gate, and log hashes match. Logs, reports, FITS metadata, and independent read-only likelihood evaluations reproduce GRB TS `3164.534604`, SN TS `29.1512416`/Γ `2.4883546`, empty UL `8.9099107e-7`, and injected TS `41.2742908`. No numerical fabrication was found.

- GRB physics: [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/regress.log) and the FITS products establish consistent SOURCE/FRONT+BACK selection, `P8R3_SOURCE_V3`, zmax 105 in selection/ltcube, standard `gtmktime` with `roicut=yes`, identical post-mktime `ft1.fits`, and matching diffrsp/expmap/FT2/GTIs. [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/tsmap_nogrb.fits) uses the target-free diffuse null; ΔTS 4.61/2.30 is correct for two positional degrees of freedom, and neither contour hits the map edge. The refined XRT separation is genuinely `0.003979°`.

- SN physics: [prep_meta.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/prep_meta.json) and [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/regress.log) confirm a 200×200, 0.05° STG ccube with 24 energy bins and a 700×700 exposure map, consistent centers/energies/GTIs, `edisp_bins=-2` throughout, and adequate model-source margins. The gated general profile correctly frees Galactic/isotropic normalizations and source norms within 3°. The paper crosscheck’s Galactic `0.89` freeze and free J1015 normalization follow the independently derived 20-month recipe and remain non-gating.

- Native DR4 shapes are correct: `fgl_xml.py` maps LogParabola normalization, α, β, and pivot with the proper scales; PLSuperExpCutoff4 uses normalization scale \(K\), `IndexS` scale `−1`, catalog `ExpfactorS`, `Index2`, and pivot consistently with Fermitools. The artifact contains 75 PowerLaw, 44 LogParabola, and one PLSuperExpCutoff4 source.

- KNOWN_LIMITS #2/#3 are not gate-shopping. The paper explicitly reports normalization-plus-index as two source degrees of freedom; any candidate capable of passing TS≥20 necessarily enters the free-index refit. The two-dof change alone still failed at TS 19.9, thresholds never changed, and the paper recipe’s Γ `2.679`—outside the strict gate—is transparently retained only as a crosscheck. Gating the general CLI profile is the correct reading of “both profiles as CLI.”

- Injection physics is sound for the pinned realization. `3 × UL × 10⁴ = 0.0267297321 m⁻² s⁻¹`, exactly matching [sim_model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/sim_model.xml). Superposing source-only simulation on real background is valid here; responses were recomputed, all nine simulated events pass the full physical selection, and seed `20260731` is present in both the log and FITS metadata. The new field is genuinely clear: nearest DR4 source is `4.37535°` away.

- Connector core parsing is correct: `_finite`, `_pick_finite`, and `_parse_rows` skip null/NaN/Inf values, search alternate keys and older rows, preserve matched-key provenance, and treat `midpointMjdTai` as TAI. The required anchor reproduces exactly: `2009-09-02T11:05:08.31 UTC → MET 273582310.31`.

- Latency-floor logic is correct: incomplete GRB windows exit 2 before fetching; mature GRBs use `[-300,+1000]`; SN windows truncate at `now−12h`, and less than one day of mature SN data exits 2.

### Run-1 finding disposition

| # | Run-1 finding | Run-2 status |
|---:|---|---|
| 1 | Incomplete provenance | **Not complete** — listed hashes are correct, but direct lists, effective CALDB/IRFs, build lock, PFILES, and rerun-script hash remain missing. |
| 2 | Γ gate fails open | **Fixed** — finite in-range Γ and final status zero are unconditional. |
| 3 | SN gate config differs from CLI | **Behaviorally fixed, architecturally partial** — current effective settings match; `profiles.py` is not truly the sole source. |
| 4 | PowerLaw-only catalog simplifier | **Fixed** — native LP/PLEC4 shapes and scales are correct. |
| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
| 6 | Mutable/undisclosed UL estimator | **Partial** — estimator and history are predeclared/disclosed; returned validity diagnostics still fail open. |
| 7 | Non-empty empty field | **Fixed** — new seed is 4.375° from the nearest DR4 source. |
| 8 | Nullable connector parsing | **Fixed** for row parsing. |
| 9 | TAI/UTC/leap seconds | **Partial** — library, connector, and CLI fixed; SN pin is five seconds short and `search_at2026wki.py` remains naive. |
| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
| 11 | `--broker fink` KeyError | **Partial** — alias routing fixed, but the new non-numeric resolver path calls undefined `_pick`. |
| 12 | Triplet used pre-mktime events | **Fixed for the gated GRB**, but still present in `search_at2026wki.py`. |
| 13 | Injection merge unfiltered | **Partial** — current energy/ROI/time count is corrected; complete analysis selection and checksums are not enforced. |

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], MJD 57939–58051, CLI profile | **No, strictly** — TS/Γ/current CLI configuration pass, but the pinned inputs end five seconds early and required edisp is not fail-closed | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/gate.json), [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r2/regress.log), [raw FT1](/Users/salim/Desktop/Projects/RubinLAT/data/fetch/SN2017egm_W2/ph_0000.fits) |
| GRB 090902B TS ≥1000 with converged fit | **No, strictly** — TS `3164.5346` is genuine, but the diffuse nuisance is boundary-stuck | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/gate.json), [model_fitted.xml:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26) |
| GRB refined position within 0.1° of XRT | **Yes, numerically** — `0.003979°`; contour construction is correct | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/gate.json), [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/tsmap_nogrb.fits) |
| Empty-field UL present with converged fit | **No** — UL is genuine and its internal UL fit succeeded, but the free isotropic nuisance violates the bound rule | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/gate.json), [model_fitted.xml:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26) |
| Source injected at 3×UL recovered with TS ≥25 | **No, strictly** — raw TS `41.2743` and flux conversion pass, but the injected fit has the same boundary violation | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/gate.json), [injection model:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26) |
| Every fixture input hash pinned | **No** | [MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) |

Read-only audit completed; no repository files were modified.

exec
/bin/zsh -lc "rg -n '"'^## VERDICT|''^## Findings|''^### Verified|''^## Criterion-by-criterion table|''^### Run-2'"' audits/M1b_engine/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
16682:## VERDICT: FAIL
16686:## Findings
16723:## Criterion-by-criterion table
16733:## VERDICT: FAIL
16739:## Findings
16765:### Verified as correct
16801:## Criterion-by-criterion table
18931:## VERDICT: FAIL
18935:## Findings
18959:### Verified without a finding
19012:## Criterion-by-criterion table
19026:## VERDICT: FAIL
19030:## Findings
19054:### Verified without a finding
19107:## Criterion-by-criterion table

exec
/bin/zsh -lc "sed -n '18990,19135p' audits/M1b_engine/run3/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
| 8 | Nullable connector parsing | **Fixed** |
| 9 | UTC/TAI/leap handling | **Fixed**, including new SN fixture and auxiliary path |
| 10 | σ-systematics proxy covariates | **Fixed logically**; current cache provenance is not clean |
| 11 | Fink alias failure | **Fixed**, including `_pick_id` resolver |
| 12 | Triplets used pre-mktime events | **Fixed** |
| 13 | Injection merge unfiltered | **Partial** — physical realization passes, but class/type are left INDEF |

| Run-2 finding | Run-3 disposition |
|---|---|
| Retcode-only/bound-stuck fit handling | **Partial, still major** |
| Provenance gaps | **Not fixed** |
| Profiles not sole source | **Not fixed** |
| SN edisp fail-open | **Fixed** |
| UL diagnostics discarded | **Partial; missing status still defaults to success** |
| Fink resolver undefined picker | **Fixed** |
| σ-systematics Γ frozen | **Fixed** |
| SN raw window 5 s short | **Fixed** |
| Npred before final refit | **Fixed** |
| θ from nearest START | **Fixed** |
| Injection selection/checksums | **Partial** — final checksums fixed; class/type and raw checksum remain |
| Auxiliary time/triplet path | **Fixed** |

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], exact window, CLI profile | **No, strictly; numerical/physics result passes** — TS `29.1512`, Γ `2.48835`, exact window, good covariance, but not profile-controlled or cleanly rerun | [SN gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/rubinlat_report/report.json:1) |
| GRB 090902B TS ≥1000 with converged fit | **No, strictly; numerical fit passes** — TS `3279.7853`, current covariance good, but diffuse policy/profile/provenance fail | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/rubinlat_report/report.json:1) |
| GRB refined position within 0.1° of XRT | **Yes** — `0.003979119°`; null and ΔTS contours are correct | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/gate.json:1), [TS map](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/tsmap_nogrb.fits) |
| Empty-field UL present with converged fit | **No** — UL number/diagnostics are genuine, but Γ is unconstrained and the generic fit/UL gate fails open | [empty gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/gate.json:1), [empty report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/rubinlat_report/report.json:1) |
| Source at 3×UL recovered with TS ≥25 | **No** — TS `40.1846` is real, but the Γ=2 injection is only `2.3426×` the matching fixed-Γ UL | [empty gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/gate.json:1), [simulation model](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3_inj/sim_model.xml:1) |
| Every fixture input hash pinned | **No** — every listed hash matches, but actual `irf_index.fits` and effective PFILES are absent; final clean commands were not run | [MANIFEST.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/MANIFEST.md:53), [make_manifest.sh](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/make_manifest.sh:54) |

Read-only audit completed; no repository files were modified.
tokens used
441,121
## VERDICT: FAIL

The three PASS numbers are genuine and independently reproducible; I found no fabricated result or softened §9 threshold. M1b nevertheless fails because the archived gates were not produced by the stated clean reruns, required execution state remains unpinned, configuration is not actually profile-controlled, fit/UL validation still fails open, and the injected “3×UL” source uses a different spectral hypothesis from the UL.

## Findings

- [severity: major] [audits/M1b_engine/run3/MANIFEST.md:197](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/MANIFEST.md:197) The gates are not products of the stated clean-directory commands. The final [GRB log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/regress.log:1), [SN log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/regress.log:1), and [empty log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/regress.log:1) reuse cached preparation products; an actual `rm -rf` rerun could not do that. Complete Fermitool calls occur only in the earlier `regress_boundmetric_v1.log` files. `rubinlat_search.py` was changed at 13:57:32, after those full runs began, and the final gates were generated at 13:57–13:59 by cached reruns. Independent likelihood reconstruction reproduces all numbers, so this is not fabrication, but criterion (1) is false. Minimal fix: after final code freeze, execute each exact manifest command once, retain its complete combined log, and regenerate the manifest.

- [severity: major] [engine/rubinlat_search.py:469](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:469) `run_search()` defeats the per-run PFILES fix. Each regression first selects `<run>/pfiles`, but line 469 calls `fermi_env()` without a directory, resetting PFILES to shared mutable temporary state from [lines 43–44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:43). Likelihood, `gtsrcprob`, `gttsmap`, and injection tools therefore consumed unpinned shared parameter files. Minimal fix: preserve the caller’s PFILES or require an explicit run-local PFILES path throughout prep, search, refinement, and injection; hash it.

- [severity: major] [audits/M1b_engine/run3/make_manifest.sh:54](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/make_manifest.sh:54) The promised `irf_index.fits` hash is missing because the script probes the wrong path, `.../lat/irf_index.fits`, and suppresses failure with `|| true`. The actual file is `.../lat/bcf/irf_index.fits`, SHA-256 `b3c56d08f6979a2124213f83a7f8f653f46cb8f9613ba0079deb215265cf8325`. Every hash actually listed in MANIFEST verifies, and the supplied manifest SHA is exactly `518f4485d1b1a4967aa43d5958d49eab687a0ce3649c35219894e45aed449c9f`, but not every direct dependency is pinned. Minimal fix: hash the correct mandatory path, fail manifest creation if absent, and include effective PFILES state.

- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not “THE single source of configuration truth.” The GRB and empty regressions do not import it; the CLI passes only GRB time/radius; the SN path passes only selected fields. Energy/class/type/filter/IRF, geometry, detection/refit thresholds, TS-map settings, UL method, source-probability threshold, and fit tolerance remain defaults or constants. In particular, `profiles.py:44` specifies `1e-3`, while [rubinlat_search.py:160](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:160) silently enforces at least `1e-2`. None of the gates contains the promised full preparation snapshot; the GRB and empty gates do not even identify the profile release. This exceeds KNOWN_LIMITS #15. Minimal fix: pass one validated immutable profile through prep/search/refinement/gating and serialize its complete effective values and release/hash.

- [severity: major] [engine/rubinlat_search.py:174](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:174) `_fit_with_status` does not implement the fail-closed rule completely. It exempts every target parameter on every fit, including target index and detected-source normalization; the brief exempts only target normalization at its lower bound on the UL path. It also never checks Minuit validity, covariance availability/status, finite meaningful errors, or model residuals. The empty artifact illustrates the gap: [model_fitted.xml:6](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/model_fitted.xml:6) reports Γ `−1.3985 ± 220.936`, yet the gate accepts it. Current GRB and SN fits themselves are good—retCode 0, covariance status 3, finite errors, no bounds—but the generic gate fails open, and [regress_emptyfield.py:184](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:184) omits injected fit quality from `gate.json`. Minimal fix: validate optimizer/covariance/finite-error/residual diagnostics; determine detection/UL status before applying a parameter-specific lower-bound exemption; serialize both empty and injected quality.

- [severity: major] [engine/rubinlat_search.py:129](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:129) UL diagnostics still fail open. `diag.get("peak_fitstatus", 0)` treats a missing diagnostic as success; a positive mocked UL with `{}` returns `ul_status="ok"`. The archived diagnostic itself is internally sound—positive finite UL, `peak_fitstatus=0`, CL 0.95, matching `ul_flux`, and correct energy limits—but the claimed fail-closed implementation is not real. Minimal fix: require `peak_fitstatus` to be present and exactly zero, and require finite, mutually consistent CL/flux/energy/integration fields.

- [severity: major] [engine/regress_emptyfield.py:140](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:140) The injected source is not 3× the UL for the same spectral hypothesis. The null fit inherits `target_index_free=True` from [prep.py:110](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:110); its Γ is unconstrained and the UL diagnostic says `all_frozen=false`. The simulation instead hardcodes Γ=2 at [regress_emptyfield.py:46](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:46). An independent in-memory refit with Γ fixed to 2 gives UL `9.05937e-7`, 28.1% above the archived `7.07424e-7`; consequently the simulated flux is only `2.3426×` the matching Γ=2 UL. TS `40.1846` is genuine, but it does not prove the specified 3×UL recovery. Minimal fix: freeze Γ to a preregistered value for the nondetection/UL, then simulate exactly three times that same-model UL and rerun.

- [severity: major] [audits/M1b_engine/run3/KNOWN_LIMITS.md:92](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/KNOWN_LIMITS.md:92) The frozen-both-diffuse justification is materially inaccurate. Same-product read-only fits give: both frozen TS `3279.7853`; both free TS `3129.9397` with Gal `1.743±0.487` and iso `0.0174±0.401`; Gal fixed/iso free TS `1905.9021`. Thus “same TS to <1%” is false—the matched-dof difference is 4.79%—and the data do have some leverage on Galactic normalization. The installed GtBurst convention fixes Galactic but leaves isotropic normalization free, not both frozen. The now-free target Γ also makes the both-free fit retCode 0/covariance-status 3 without a 1%-relative bound violation. This is not outcome gate-shopping—every reasonable treatment remains far above TS 1000—but freezing both at nominal is not adequately justified as the general GRB profile. Minimal fix: anchor diffuse normalization from an off-window/long-window fit or use a constrained/profiled nuisance treatment, archive the sensitivity comparison, correct KNOWN_LIMITS, and rerun.

- [severity: minor] [engine/regress_emptyfield.py:87](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:87) KNOWN_LIMITS #17’s reason for `evclass=evtype=INDEF` is false for the pinned simulation. All seven simulated rows carry `EVENT_CLASS=128`; `EVENT_TYPE` is 1 or 2, both selected by mask 3. A formal `128/3` selection would retain all seven, so the current TS is unaffected, but the claimed complete re-selection is not actually enforced. Minimal fix: use `evclass=128, evtype=3` and correct the disclosure.

- [severity: minor] [engine/rubinlat_search.py:251](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:251) SN TS uses `like.Ts(name)` with Fermitools’ default `reoptimize=False`, which only approximately renormalizes the target-free model rather than fully refitting the free Galactic/isotropic/J1008 nuisances. A fully reoptimized null gives TS `28.8748` rather than `29.1512`, still safely inside `[20,40]`. Minimal fix: use `reoptimize=True` and archive the null-fit status.

- [severity: minor] [engine/regress_emptyfield.py:81](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:81) `merged_raw.fits` inherits invalid CHECKSUM/DATASUM cards: verification fails for its primary, EVENTS, and GTI HDUs. The analyzed `selected.fits`, `gtmktime.fits`, `ft1.fits`, and `diffrsp.fits` all verify, so this does not affect TS. Minimal fix: remove stale cards or write fresh checksums before archiving the intermediate.

### Verified without a finding

- GRB chain physics is consistent. Raw/selected/post-mktime counts are 369/365/360; SOURCE 128, FRONT+BACK 3, 100–100000 MeV, 12° ROI, zmax 105°, `roicut=yes`, ltcube zmax 105°, GTIs, FT2, diffrsp, expmap, and `P8R3_SOURCE_V3` all match. Independent fitting reproduces TS `3279.7852821`.

- GRB refinement is correct. The target-free diffuse null, 50×50 map at 0.02°, ΔTS 2.30/4.61 contours, non-edge radii `R68=0.028284°` and `R90=0.040000°`, and XRT separation `0.003979119°` all reproduce from [the TS map](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/tsmap_nogrb.fits).

- `srcprob_covariates` uses fitted-model probabilities correctly: 316 photons have `P>0.90`, with \(E_{\max}=39.8816\) GeV. Together with fitted Γ `−1.89887` and the interval-containing FT2 angle `50.27491°`, it reproduces `sigma_sys=0.0368102°` and total `R90=0.0885436°`. Its existence-only cache is part of the clean-rerun provenance finding above.

- SN raw FT1 covers exactly MET `520905605–530582405`, corresponding to MJD 57939–58051, and FT2 brackets it. The 200×200×24, 0.05° STG ccube; 700×700 exposure map; matching centers/GTIs; SOURCE 128/type 3/zmax 100; and `edisp_bins=-2` across `gtexpcube2`, `gtsrcmaps`, and active `BinnedConfig` are consistent. Independent final fitting reproduces TS `29.1512416`, Γ `2.4883546`, and Npred `110.7046723`.

- Native DR4 shapes are correct: 75 PowerLaw, 44 LogParabola, and one PLSuperExpCutoff4. LogParabola norm/α/β/Eb and PLEC4 normalization, negative actual `IndexS` via scale −1, `ExpfactorS`, `Index2`, and pivot follow the official [FSSC model definitions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/source_models.html) and [XML conventions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/xml_model_defs.html).

- KNOWN_LIMITS #2/#3 do not constitute SN gate-shopping. The paper explicitly uses normalization plus index as two source degrees of freedom; the current fixed-index general-profile TS is already `26.7304`; thresholds never moved; and the separate paper rebuild is non-gating and returns Γ `2.6795`, outside the strict gate. The relative at-bound metric correction is scientifically legitimate, although its profile plumbing remains defective.

- Injection unit conversion is correct under the archived UL: \(3\times7.074242693\times10^{-7}\times10^4=0.021222728079\ {\rm m^{-2}\,s^{-1}}\), exactly matching `sim_model.xml`. FSSC documents the source flux in [m⁻² s⁻¹](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/other_sources.html). Source-only simulation superposed on real background is valid; all seven simulated rows survive physical cuts, responses are recomputed, final FITS checksums pass, and seed `20260731` is present.

- Connector parsing is correct: `_finite`, `_pick_finite`, and row fallback skip null/NaN/Inf values; `_pick_id` preserves 18-digit IDs; Fink alias routing works. Astropy conversion reproduces the required anchor exactly: `2009-09-02T11:05:08.31 UTC → MET 273582310.31`.

- Latency handling is correct: GRBs exit before fetch until window-end+12 h; mature GRBs use `[-300,+1000]`; SN data end at `now−12 h` and runs with under one mature day exit. The auxiliary search now uses leap-aware `met_now()` and post-`gtmktime` events.

### Prior-finding disposition

| Run-1 # | Finding | Run-3 disposition |
|---:|---|---|
| 1 | Incomplete provenance | **Not fixed** — clean reruns, IRF index, and effective PFILES remain unproven/unpinned |
| 2 | SN Γ gate fails open | **Fixed** — finite Γ and range are unconditional |
| 3 | SN gate differs from CLI | **Behaviorally fixed; architecture incomplete** |
| 4 | PowerLaw-only catalog | **Fixed** — native LP/PLEC4 shapes are correct |
| 5 | Convergence not enforced | **Partial** — retcode/bounds added, but covariance/residual checks and target exemption are wrong |
| 6 | Mutable/undisclosed UL | **Partial** — estimator fixed/disclosed; diagnostics and spectral hypothesis remain defective |
| 7 | Non-empty empty field | **Fixed** — nearest DR4 source is 4.37535° away |
| 8 | Nullable connector parsing | **Fixed** |
| 9 | UTC/TAI/leap handling | **Fixed**, including new SN fixture and auxiliary path |
| 10 | σ-systematics proxy covariates | **Fixed logically**; current cache provenance is not clean |
| 11 | Fink alias failure | **Fixed**, including `_pick_id` resolver |
| 12 | Triplets used pre-mktime events | **Fixed** |
| 13 | Injection merge unfiltered | **Partial** — physical realization passes, but class/type are left INDEF |

| Run-2 finding | Run-3 disposition |
|---|---|
| Retcode-only/bound-stuck fit handling | **Partial, still major** |
| Provenance gaps | **Not fixed** |
| Profiles not sole source | **Not fixed** |
| SN edisp fail-open | **Fixed** |
| UL diagnostics discarded | **Partial; missing status still defaults to success** |
| Fink resolver undefined picker | **Fixed** |
| σ-systematics Γ frozen | **Fixed** |
| SN raw window 5 s short | **Fixed** |
| Npred before final refit | **Fixed** |
| θ from nearest START | **Fixed** |
| Injection selection/checksums | **Partial** — final checksums fixed; class/type and raw checksum remain |
| Auxiliary time/triplet path | **Fixed** |

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], exact window, CLI profile | **No, strictly; numerical/physics result passes** — TS `29.1512`, Γ `2.48835`, exact window, good covariance, but not profile-controlled or cleanly rerun | [SN gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/rubinlat_report/report.json:1) |
| GRB 090902B TS ≥1000 with converged fit | **No, strictly; numerical fit passes** — TS `3279.7853`, current covariance good, but diffuse policy/profile/provenance fail | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/rubinlat_report/report.json:1) |
| GRB refined position within 0.1° of XRT | **Yes** — `0.003979119°`; null and ΔTS contours are correct | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/gate.json:1), [TS map](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/tsmap_nogrb.fits) |
| Empty-field UL present with converged fit | **No** — UL number/diagnostics are genuine, but Γ is unconstrained and the generic fit/UL gate fails open | [empty gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/gate.json:1), [empty report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/rubinlat_report/report.json:1) |
| Source at 3×UL recovered with TS ≥25 | **No** — TS `40.1846` is real, but the Γ=2 injection is only `2.3426×` the matching fixed-Γ UL | [empty gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/gate.json:1), [simulation model](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3_inj/sim_model.xml:1) |
| Every fixture input hash pinned | **No** — every listed hash matches, but actual `irf_index.fits` and effective PFILES are absent; final clean commands were not run | [MANIFEST.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/MANIFEST.md:53), [make_manifest.sh](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/make_manifest.sh:54) |

Read-only audit completed; no repository files were modified.

exec
/bin/zsh -lc 'nl -ba engine/fetch.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat fetch — LAT Data Server photon fetch for an arbitrary position.
     2	
     3	Layer 2 of the pipeline: (ra, dec, t_window) -> FT1 chunk(s) + FT2 on disk.
     4	Generalizes the validated stage2_submit_all.py / stage2_bulk_download.py pair
     5	from LAT_Localization_Systematics:
     6	  * submit  — astroquery.fermi LATDataQuery for any position/window/radius
     7	  * poll    — watch the SSC result page until wget links appear
     8	  * download— grab ALL PH chunks (long windows split server-side) + the SC file
     9	
    10	Products land in <dest>/: ph_0000.fits[, ph_0001.fits, ...], ft2.fits,
    11	ph_list.txt (an @-list for gtselect), and fetch_manifest.json. Downstream prep
    12	always feeds gtselect "@ph_list.txt", so single- vs multi-chunk is transparent.
    13	
    14	Public LAT data latency is ~8-12 h (mission design); a query for a window whose
    15	end is more recent than that will come back empty or truncated — the caller
    16	(orchestration layer) owns the T_alert + 12 h scheduling floor, not this module.
    17	"""
    18	from __future__ import annotations
    19	
    20	import json
    21	import re
    22	import time
    23	from dataclasses import dataclass, asdict
    24	from pathlib import Path
    25	
    26	import requests
    27	
    28	PH_RE = re.compile(
    29	    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_PH[0-9]+\.fits")
    30	SC_RE = re.compile(
    31	    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_SC[0-9]+\.fits")
    32	
    33	MET_EPOCH_MJD = 51910.0  # 2001-01-01 00:00:00 UTC
    34	
    35	# Fermi MET counts true elapsed SI seconds since the epoch (leap seconds
    36	# INCLUDED): anchor GRB 090902B trigger 2009-09-02T11:05:08.31 UTC =
    37	# MET 273582310.31, which exceeds the naive day-count by exactly the two
    38	# leap seconds inserted 2001-2009. astropy Time differences are SI seconds
    39	# (TAI-based), so (t - epoch).sec reproduces the anchor. LSST epochs
    40	# (midpointMjdTai) are TAI and must be converted with scale='tai'
    41	# (codex M1b run-1 finding: treating them as UTC shifts MET by ~37 s).
    42	
    43	
    44	def _met_epoch():
    45	    from astropy.time import Time
    46	    return Time("2001-01-01T00:00:00", scale="utc")
    47	
    48	
    49	def mjd_to_met(mjd: float, scale: str = "utc") -> float:
    50	    from astropy.time import Time
    51	    return float((Time(mjd, format="mjd", scale=scale) - _met_epoch()).sec)
    52	
    53	
    54	def met_to_mjd(met: float, scale: str = "utc") -> float:
    55	    from astropy.time import Time, TimeDelta
    56	    t = _met_epoch() + TimeDelta(met, format="sec")
    57	    return float(getattr(t, scale).mjd)
    58	
    59	
    60	def met_now() -> float:
    61	    from astropy.time import Time
    62	    return float((Time.now() - _met_epoch()).sec)
    63	
    64	
    65	@dataclass
    66	class FetchResult:
    67	    name: str
    68	    query_url: str
    69	    status: str            # "ok" | "cached" | error string
    70	    ph_files: list
    71	    ft2: str | None
    72	    n_ph_chunks: int
    73	    dest: str
    74	
    75	
    76	def submit(ra: float, dec: float, radius_deg: float,
    77	           met_start: float, met_stop: float,
    78	           emin_mev: float = 100.0, emax_mev: float = 1e5) -> str:
    79	    """Submit a LATDataQuery; return the result-page URL (processing is async
    80	    server-side — pair with poll_download)."""
    81	    from astropy.coordinates import SkyCoord
    82	    import astropy.units as u
    83	    from astroquery.fermi import FermiLAT
    84	    return FermiLAT.query_object_async(
    85	        SkyCoord(ra * u.deg, dec * u.deg, frame="fk5"),
    86	        searchradius=str(radius_deg),
    87	        obsdates=f"{met_start}, {met_stop}", timesys="MET",
    88	        energyrange_MeV=f"{emin_mev:.0f}, {emax_mev:.0f}",
    89	        LATdatatype="Photon", spacecraftdata=True)
    90	
    91	
    92	def poll_download(name: str, query_url: str, dest: Path,
    93	                  max_wait_min: float = 45.0, poll_s: float = 45.0) -> FetchResult:
    94	    """Poll the result page; once ready, download every PH chunk + the SC file."""
    95	    dest = Path(dest)
    96	    dest.mkdir(parents=True, exist_ok=True)
    97	    manifest = dest / "fetch_manifest.json"
    98	    if manifest.exists():
    99	        prior = json.loads(manifest.read_text())
   100	        if prior.get("status") == "ok":
   101	            return FetchResult(**{**prior, "status": "cached"})
   102	
   103	    t0 = time.time()
   104	    while True:
   105	        try:
   106	            html = requests.get(query_url, timeout=30).text
   107	        except Exception as e:
   108	            return FetchResult(name, query_url, f"poll_error: {e}", [], None, 0, str(dest))
   109	        if "wget" in html:
   110	            ph_urls = sorted(set(PH_RE.findall(html)))
   111	            sc_urls = sorted(set(SC_RE.findall(html)))
   112	            if not ph_urls or not sc_urls:
   113	                return FetchResult(name, query_url, "no_PH_SC_links", [], None, 0, str(dest))
   114	            ph_files = []
   115	            try:
   116	                for i, u_ in enumerate(ph_urls):
   117	                    p = dest / f"ph_{i:04d}.fits"
   118	                    p.write_bytes(requests.get(u_, timeout=1200).content)
   119	                    ph_files.append(str(p))
   120	                ft2 = dest / "ft2.fits"
   121	                ft2.write_bytes(requests.get(sc_urls[0], timeout=1200).content)
   122	            except Exception as e:
   123	                return FetchResult(name, query_url, f"download_error: {e}",
   124	                                   ph_files, None, len(ph_files), str(dest))
   125	            (dest / "ph_list.txt").write_text("\n".join(ph_files) + "\n")
   126	            res = FetchResult(name, query_url, "ok", ph_files, str(ft2),
   127	                              len(ph_files), str(dest))
   128	            manifest.write_text(json.dumps(asdict(res), indent=2))
   129	            return res
   130	        if (time.time() - t0) / 60.0 > max_wait_min:
   131	            return FetchResult(name, query_url, f"timeout_{max_wait_min:.0f}min",
   132	                               [], None, 0, str(dest))
   133	        time.sleep(poll_s)
   134	
   135	
   136	def fetch(name: str, ra: float, dec: float, radius_deg: float,
   137	          met_start: float, met_stop: float, dest: Path,
   138	          max_wait_min: float = 45.0) -> FetchResult:
   139	    """submit + poll + download, cache-aware (reuses a prior 'ok' manifest)."""
   140	    dest = Path(dest)
   141	    manifest = dest / "fetch_manifest.json"
   142	    if manifest.exists():
   143	        prior = json.loads(manifest.read_text())
   144	        if prior.get("status") == "ok":
   145	            return FetchResult(**{**prior, "status": "cached"})
   146	    url = submit(ra, dec, radius_deg, met_start, met_stop)
   147	    return poll_download(name, url, dest, max_wait_min=max_wait_min)
   148	
   149	
   150	if __name__ == "__main__":
   151	    import argparse
   152	    ap = argparse.ArgumentParser(description="Fetch LAT FT1/FT2 for a position+window.")
   153	    ap.add_argument("name"); ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
   154	    ap.add_argument("met_start", type=float); ap.add_argument("met_stop", type=float)
   155	    ap.add_argument("--radius", type=float, default=15.0)
   156	    ap.add_argument("--dest", default=None)
   157	    ap.add_argument("--url", default=None, help="poll an already-submitted query URL")
   158	    a = ap.parse_args()
   159	    dest = Path(a.dest or f"/Users/salim/Desktop/Projects/RubinLAT/data/fetch/{a.name}")
   160	    if a.url:
   161	        r = poll_download(a.name, a.url, dest)
   162	    else:
   163	        r = fetch(a.name, a.ra, a.dec, a.radius, a.met_start, a.met_stop, dest)
   164	    print(json.dumps(asdict(r), indent=2))

exec
/bin/zsh -lc 'nl -ba engine/prep.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat prep — fermitools data preparation for both science channels.
     2	
     3	Layer 3: fetched PH chunks + FT2  ->  analysis-ready products in a working dir.
     4	
     5	GRB channel (short window, unbinned) — the VALIDATED stage2 chain from
     6	LAT_Localization_Systematics/code/stage2_localize.py, generalized to @ph_list
     7	input:  gtselect -> gtmktime -> gtltcube -> model.xml -> gtdiffrsp -> gtexpmap.
     8	Products match what rubinlat_search.seeded_likelihood expects
     9	(diffrsp.fits / ft2.fits / expmap.fits / ltcube.fits / model.xml), plus
    10	ft1.fits (= the ROI-selected merge, for the triplet search).
    11	
    12	SN channel (long window, BINNED) — single-component translation of the
    13	A&A 709, A229 (2026) SN 2017egm configuration (see
    14	notes/sn2017egm_regression_target.md):  0.1-100 GeV, evclass=128 evtype=3,
    15	10x10 deg ROI, 0.05 deg pixels, 8 log bins/decade, 4FGL-DR4 sources to 15 deg
    16	(norms free < 3 deg), gll_iem_v07 + iso_P8R3_SOURCE_V3_v1.
    17	KNOWN single-component deviations from the paper (documented, gate widened to
    18	TS in [20, 40] accordingly): no PSF-type summed likelihood; one zmax=90 cut for
    19	the whole band (paper: 90 below / 105 above 1 GeV); no edisp unless BinnedConfig
    20	is available.
    21	"""
    22	from __future__ import annotations
    23	
    24	import json
    25	import shutil
    26	from pathlib import Path
    27	
    28	FERMI = Path("/Users/salim/anaconda3/envs/threeML/share/fermitools")
    29	GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
    30	ISO_SOURCE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
    31	FGL_CATALOG = Path("/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit")
    32	IRF = "P8R3_SOURCE_V3"   # SSC delivers SOURCE class; matching IRF
    33	
    34	
    35	def run_gt(tool, **params):
    36	    from GtApp import GtApp
    37	    a = GtApp(tool)
    38	    for k, v in params.items():
    39	        a[k] = v
    40	    a.run()
    41	
    42	
    43	def n_events(p: Path) -> int:
    44	    from astropy.io import fits
    45	    with fits.open(p) as h:
    46	        return len(h["EVENTS"].data)
    47	
    48	
    49	# --- shared XML blocks --------------------------------------------------------
    50	
    51	def _target_block(name, ra, dec, gamma=-2.0, free_index=False):
    52	    fi = "1" if free_index else "0"
    53	    return f"""  <source name="{name}" type="PointSource">
    54	    <spectrum type="PowerLaw">
    55	      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
    56	      <parameter free="{fi}" max="-1.0" min="-5.0" name="Index" scale="1.0" value="{gamma}"/>
    57	      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    58	    </spectrum>
    59	    <spatialModel type="SkyDirFunction">
    60	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra}"/>
    61	      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="{dec}"/>
    62	    </spatialModel>
    63	  </source>"""
    64	
    65	
    66	def _gal_block(norm: float | None = None):
    67	    """norm=None -> free normalization; a value -> frozen at that value
    68	    (the A&A 709 A229 W2 recipe freezes Gal at its 20-month value 0.89)."""
    69	    free = "1" if norm is None else "0"
    70	    val = 1.0 if norm is None else norm
    71	    return f"""  <source name="GalDiffuse" type="DiffuseSource">
    72	    <spectrum type="PowerLaw">
    73	      <parameter free="{free}" max="10" min="0.1" name="Prefactor" scale="1.0" value="{val}"/>
    74	      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
    75	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    76	    </spectrum>
    77	    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
    78	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    79	    </spatialModel>
    80	  </source>"""
    81	
    82	
    83	def _iso_block(norm: float | None = None):
    84	    """norm=None -> free; a value -> frozen (short GRB windows freeze at 1.0:
    85	    no leverage to fit, and a free iso norm bound-sticks — codex run-2)."""
    86	    free = "1" if norm is None else "0"
    87	    val = 1.0 if norm is None else norm
    88	    return f"""  <source name="IsoDiffuse" type="DiffuseSource">
    89	    <spectrum file="{ISO_SOURCE}" type="FileFunction">
    90	      <parameter free="{free}" max="100" min="0.01" name="Normalization" scale="1.0" value="{val}"/>
    91	    </spectrum>
    92	    <spatialModel type="ConstantValue">
    93	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    94	    </spatialModel>
    95	  </source>"""
    96	
    97	
    98	def _write_xml(path: Path, blocks, title):
    99	    body = "\n".join(blocks)
   100	    path.write_text(f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n')
   101	
   102	
   103	# --- GRB channel (unbinned, validated stage2 chain) ---------------------------
   104	
   105	def prep_grb(wd: Path, name: str, ra: float, dec: float, t0_met: float,
   106	             ph_list: Path, ft2: Path,
   107	             tstart_rel: float = -300.0, tstop_rel: float = 1000.0,
   108	             roi: float = 12.0,
   109	             gal_norm: float | None = 1.0, iso_norm: float | None = 1.0,
   110	             target_index_free: bool = True,
   111	             force: bool = False) -> dict:
   112	    """Diffuse norms default FROZEN at nominal (PROFILE_GRB_R3: a ~1300 s
   113	    window has no leverage to fit them; free norms bound-stick). Target
   114	    power-law index free by default (validated stage2 convention) so
   115	    detections report a fitted Gamma."""
   116	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   117	    if not (wd / "ft2.fits").exists():
   118	        shutil.copy(ft2, wd / "ft2.fits")
   119	
   120	    sel = wd / "selected.fits"
   121	    if force or not sel.exists():
   122	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   123	               ra=ra, dec=dec, rad=roi,
   124	               tmin=t0_met + tstart_rel, tmax=t0_met + tstop_rel,
   125	               emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
   126	
   127	    mkt = wd / "gtmktime.fits"
   128	    if force or not mkt.exists():
   129	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   130	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
   131	    if force or not (wd / "ft1.fits").exists():
   132	        # triplet input = the GTI-filtered file, so the multiplet scan sees
   133	        # exactly the events the likelihood analyzes (codex run-1 minor)
   134	        shutil.copy(mkt, wd / "ft1.fits")
   135	    n = n_events(mkt)
   136	    if n < 5:
   137	        return dict(status="FAIL_too_few_events", n_events=n)
   138	
   139	    ltc = wd / "ltcube.fits"
   140	    if force or not ltc.exists():
   141	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   142	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=105.0)
   143	
   144	    _write_xml(wd / "model.xml",
   145	               [_target_block(name, ra, dec, free_index=target_index_free),
   146	                _gal_block(gal_norm), _iso_block(iso_norm)],
   147	               f"{name} model")
   148	    _write_xml(wd / "model_nogrb.xml",
   149	               [_gal_block(gal_norm), _iso_block(iso_norm)],
   150	               f"{name} null model")
   151	
   152	    drsp = wd / "diffrsp.fits"
   153	    if force or not drsp.exists():
   154	        shutil.copy(mkt, drsp)
   155	        run_gt("gtdiffrsp", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   156	               srcmdl=str(wd / "model.xml"), irfs=IRF)
   157	
   158	    emp = wd / "expmap.fits"
   159	    if force or not emp.exists():
   160	        run_gt("gtexpmap", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   161	               expcube=str(ltc), outfile=str(emp),
   162	               irfs=IRF, srcrad=roi + 10, nlong=120, nlat=120, nenergies=20)
   163	
   164	    meta = dict(status="ok", n_events=n, wd=str(wd), channel="grb",
   165	                roi=roi, tstart_rel=tstart_rel, tstop_rel=tstop_rel,
   166	                zmax=105.0, evclass=128, evtype=3, irf=IRF,
   167	                gal_norm=gal_norm, iso_norm=iso_norm,
   168	                target_index_free=target_index_free)
   169	    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
   170	    return meta
   171	
   172	
   173	# --- SN channel (binned, long window) ----------------------------------------
   174	
   175	def prep_sn(wd: Path, name: str, ra: float, dec: float,
   176	            met_start: float, met_stop: float,
   177	            ph_list: Path, ft2: Path,
   178	            select_rad: float = 15.0, npix: int = 200, binsz: float = 0.05,
   179	            enumbins: int = 24, zmax: float = 100.0,
   180	            fgl_radius: float = 15.0, free_radius: float = 3.0,
   181	            gal_norm: float | None = None, free_sources: tuple = (),
   182	            edisp_bins: int = -2,
   183	            force: bool = False) -> dict:
   184	    """gal_norm: None -> Gal diffuse norm free; value -> frozen (paper W2: 0.89).
   185	    free_sources: 4FGL names whose norms are freed regardless of free_radius.
   186	    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
   187	    from fgl_xml import build_blocks
   188	
   189	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   190	    if not (wd / "ft2.fits").exists():
   191	        shutil.copy(ft2, wd / "ft2.fits")
   192	
   193	    sel = wd / "selected.fits"
   194	    if force or not sel.exists():
   195	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   196	               ra=ra, dec=dec, rad=select_rad,
   197	               tmin=met_start, tmax=met_stop,
   198	               emin=100.0, emax=1e5, zmax=zmax, evclass=128, evtype=3)
   199	    mkt = wd / "gtmktime.fits"
   200	    if force or not mkt.exists():
   201	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   202	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)",
   203	               roicut="no")
   204	    n = n_events(mkt)
   205	    if n < 50:
   206	        return dict(status="FAIL_too_few_events", n_events=n)
   207	
   208	    ltc = wd / "ltcube.fits"
   209	    if force or not ltc.exists():
   210	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   211	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=zmax)
   212	
   213	    ccube = wd / "ccube.fits"
   214	    if force or not ccube.exists():
   215	        run_gt("gtbin", algorithm="CCUBE", evfile=str(mkt),
   216	               scfile=str(wd / "ft2.fits"), outfile=str(ccube),
   217	               nxpix=npix, nypix=npix, binsz=binsz, coordsys="CEL",
   218	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   219	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   220	
   221	    bexp = wd / "bexpmap.fits"
   222	    if force or not bexp.exists():
   223	        # must cover every model source (fgl_radius) + PSF margin, else
   224	        # gtsrcmaps dies with "outside of the map boundaries": 35 deg wide
   225	        run_gt("gtexpcube2", infile=str(ltc), cmap="none", outfile=str(bexp),
   226	               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
   227	               nxpix=700, nypix=700, binsz=binsz, coordsys="CEL",
   228	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   229	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   230	
   231	    blocks = [_target_block(name, ra, dec, gamma=-2.0, free_index=False),
   232	              _gal_block(gal_norm), _iso_block()]
   233	    # native DR4 spectral shapes (LogParabola / PLSuperExpCutoff4) — the
   234	    # PowerLaw-only simplifier is a GRB-window approximation, not valid over
   235	    # a long SN integration (codex run-1 major)
   236	    fgl_blocks, shape_counts = build_blocks(
   237	        str(FGL_CATALOG), ra, dec, fgl_radius,
   238	        free_radius=free_radius, exclude_radius=0.1,
   239	        free_sources=tuple(free_sources), exact_shapes=True)
   240	    n4fgl = sum(shape_counts.values())
   241	    _write_xml(wd / "model.xml", blocks + fgl_blocks, f"{name} + 4FGL-DR4")
   242	
   243	    srcmaps = wd / "srcmaps.fits"
   244	    if force or not srcmaps.exists():
   245	        run_gt("gtsrcmaps", scfile=str(wd / "ft2.fits"), expcube=str(ltc),
   246	               cmap=str(ccube), srcmdl=str(wd / "model.xml"),
   247	               bexpmap=str(bexp), outfile=str(srcmaps), irfs=IRF,
   248	               edisp_bins=edisp_bins, ptsrc="yes")
   249	
   250	    meta = dict(status="ok", n_events=n, n_4fgl=n4fgl,
   251	                fgl_shape_counts=shape_counts, wd=str(wd), channel="sn",
   252	                npix=npix, binsz=binsz, enumbins=enumbins, zmax=zmax,
   253	                edisp_bins=edisp_bins, gal_norm=gal_norm,
   254	                free_radius=free_radius, free_sources=list(free_sources))
   255	    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
   256	    return meta

exec
/bin/zsh -lc "nl -ba engine/rubinlat_search.py | sed -n '1,260p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat-search — seeded Fermi-LAT search at a broker-supplied position.
     2	
     3	THE ENGINE (the project's value-add; NOT a broker). Given a sky position and a
     4	reference time, it runs the LAT "our job":
     5	    (1) seeded unbinned likelihood  -> TS, flux OR 95% upper limit, index
     6	    (2) seeded TS map               -> is there an excess, and where
     7	    (3) photon triplet/multiplet    -> few-photon GRB-like clustering (GRB channel)
     8	    (4) sigma_sys-aware region      -> corrected R90 via the validated calibration
     9	    (5) a per-alert report (JSON + markdown)
    10	
    11	Reuses the VALIDATED code from the sibling LAT_Localization_Systematics project
    12	(localize_validated / stage2 chain / lat_sigma_sys). Data prep (gtselect ...
    13	gtexpmap) is reused from stage2; this module wires the analysis + report.
    14	
    15	Env: the threeML conda env (fermitools). fermi_env() initializes FERMI_DIR/
    16	CALDB/PFILES so the module is runnable without a pre-activated shell.
    17	"""
    18	from __future__ import annotations
    19	
    20	import json
    21	import math
    22	import os
    23	import tempfile
    24	from dataclasses import dataclass, asdict
    25	from pathlib import Path
    26	
    27	import numpy as np
    28	from astropy.io import fits
    29	from astropy.coordinates import SkyCoord
    30	import astropy.units as u
    31	
    32	# --- environment -------------------------------------------------------------
    33	
    34	def fermi_env(conda_prefix: str = "/Users/salim/anaconda3/envs/threeML",
    35	              pfiles_dir: str | Path | None = None) -> dict:
    36	    """Set the fermitools env vars in-process (the activate script mis-set
    37	    FERMI_DIR to base anaconda; we point everything at the threeML env).
    38	    pfiles_dir: per-run PFILES directory for reproducibility — the shared
    39	    /tmp default carries mutable state between runs (codex M1b run-2);
    40	    gated regressions pass their run dir."""
    41	    fd = Path(conda_prefix) / "share" / "fermitools"
    42	    caldb = fd / "data" / "caldb"
    43	    pfiles = Path(pfiles_dir) if pfiles_dir else \
    44	        Path(tempfile.gettempdir()) / "rl_pfiles"
    45	    pfiles.mkdir(parents=True, exist_ok=True)
    46	    for par in (fd / "syspfiles").glob("*.par"):
    47	        dst = pfiles / par.name
    48	        if not dst.exists():
    49	            dst.write_bytes(par.read_bytes())
    50	    env = {
    51	        # gt tools are executables in the env's bin/ — GtApp shells out to them,
    52	        # so PATH must include it (stage2 always ran inside an activated env)
    53	        "PATH": f"{Path(conda_prefix) / 'bin'}:{os.environ.get('PATH', '')}",
    54	        "FERMI_DIR": str(fd), "INST_DIR": str(fd), "FERMI_INST_DIR": str(fd),
    55	        "EXTFILESSYS": str(fd / "refdata" / "fermi"),
    56	        "TIMING_DIR": str(fd / "refdata" / "fermi" / "jplephem"),
    57	        "CALDB": str(caldb),
    58	        "CALDBALIAS": str(caldb / "software" / "tools" / "alias_config.fits"),
    59	        "CALDBCONFIG": str(caldb / "software" / "tools" / "caldb.config"),
    60	        "CALDBROOT": str(caldb),
    61	        "PFILES": f"{pfiles};{fd / 'syspfiles'}",
    62	    }
    63	    os.environ.update(env)
    64	    return env
    65	
    66	
    67	# --- results dataclasses -----------------------------------------------------
    68	
    69	@dataclass
    70	class LikelihoodResult:
    71	    ts: float
    72	    detected: bool          # TS >= detection gate
    73	    index: float | None
    74	    index_err: float | None
    75	    flux: float | None      # ph/cm2/s, if detected
    76	    flux_err: float | None
    77	    upper_limit: float | None   # 95% CL ph/cm2/s, if not detected
    78	    npred: float
    79	    fit_status: int = -1        # optimizer return code (0 = converged)
    80	    ul_method: str | None = None
    81	    ul_status: str | None = None   # "ok" | "failed: ..." — no silent fallback
    82	    fit_quality: dict | None = None   # free params, bounds, nuisance_at_bound
    83	    ul_diagnostics: dict | None = None
    84	    ul_reference_index: float | None = None   # fixed Gamma the UL assumes
    85	
    86	
    87	@dataclass
    88	class TripletResult:
    89	    n_photons: int
    90	    best_multiplet: int
    91	    max_energy_mev: float
    92	    window_s: float
    93	    radius_deg: float
    94	    photons: list          # [(met, energy_mev, sep_deg), ...]
    95	
    96	
    97	@dataclass
    98	class SearchReport:
    99	    ra_deg: float
   100	    dec_deg: float
   101	    t0_met: float
   102	    channel: str
   103	    theta_off_deg: float | None
   104	    likelihood: dict
   105	    triplet: dict | None
   106	    sigma_sys_deg: float | None
   107	    r90_total_deg: float | None
   108	    verdict: str
   109	    refined: dict | None = None   # TS-map position refinement (GRB detections)
   110	
   111	
   112	DETECTION_TS = 25.0          # 5-sigma gate (the LTF/validated threshold)
   113	
   114	
   115	def _upper_limit_95(like, name: str) -> tuple[float | None, str, dict]:
   116	    """95% CL integral UL, 0.1-100 GeV, Bayesian (Helene) calc_int — the
   117	    single predeclared estimator (profiles.py ul_method). NO fallback.
   118	    Validity requires a finite positive UL AND peak_fitstatus == 0 from the
   119	    returned diagnostics (calc_int can return (-1, {}) without raising —
   120	    codex M1b run-2). Returns (ul, status, diagnostics)."""
   121	    try:
   122	        import IntegralUpperLimit
   123	        ul, results = IntegralUpperLimit.calc_int(like, name, cl=0.95,
   124	                                                  emin=100, emax=100000)
   125	        diag = {k: v for k, v in dict(results or {}).items()
   126	                if isinstance(v, (int, float, str, bool))}
   127	        ul = float(ul)
   128	        if not (math.isfinite(ul) and ul > 0):
   129	            return None, f"failed: non-physical UL {ul}", diag
   130	        if "peak_fitstatus" not in diag:
   131	            return None, "failed: diagnostics lack peak_fitstatus", diag
   132	        pfs = diag["peak_fitstatus"]
   133	        if pfs != 0:
   134	            return None, f"failed: peak_fitstatus={pfs}", diag
   135	        for k in ("ul_flux", "flux_emin", "flux_emax"):
   136	            v = diag.get(k)
   137	            if v is None or not math.isfinite(float(v)):
   138	                return None, f"failed: diagnostic {k}={v}", diag
   139	        return ul, "ok", diag
   140	    except Exception as e:
   141	        return None, f"failed: {e}", {}
   142	
   143	
   144	NORM_PARAMS = ("Prefactor", "norm", "Normalization")
   145	
   146	
   147	def _fit_with_status(like, bound_tol_frac: float = 1e-3,
   148	                     target: str | None = None,
   149	                     target_norm_lower_exempt: bool = False) -> tuple[int, dict]:
   150	    """NewMinuit fit capturing (return code, fit-quality record).
   151	
   152	    The quality record lists every free parameter with value/error/bounds, an
   153	    at_bound flag, and whether its error is finite/meaningful.
   154	    The gate rule (PROJECT_BRIEF fail-closed): no free parameter may sit at a
   155	    bound. The ONLY exemption is the TARGET NORMALIZATION at its LOWER bound
   156	    on the UL path (target-at-zero), enabled via target_norm_lower_exempt —
   157	    the target index and a detected target's normalization are NOT exempt
   158	    (codex r3 F5). Also records covariance availability and flags parameters
   159	    whose error is non-finite or absurd (|err| > 100*|value|), which the
   160	    empty-field Gamma = -1.40 +/- 220.9 case exposed."""
   161	    import pyLikelihood as pyLike
   162	    opt = pyLike.NewMinuit(like.logLike)
   163	    like.fit(verbosity=0, covar=True, optObject=opt)
   164	    rc = int(opt.getRetCode())
   165	
   166	    def near(a: float, b: float, tol: float) -> bool:
   167	        # RELATIVE proximity to the bound value itself. A linear fraction of
   168	        # the bound RANGE is meaningless for normalization parameters spanning
   169	        # many decades (a 1e-3 fraction of [1e-4, 1e4] is 10 — flagging every
   170	        # faint source as "at bound"; found in SN r3). Catches the genuine
   171	        # run-2 case (0.0100000035 vs bound 0.01) and clears values decades
   172	        # away from either bound.
   173	        return abs(a - b) <= tol * max(abs(a), abs(b), 1e-30)
   174	
   175	    tol = max(bound_tol_frac, 1e-2)
   176	    free_params, nuisance_at_bound, bad_errors = [], [], []
   177	    for src in like.sourceNames():
   178	        spec = like.model[src].funcs["Spectrum"]
   179	        for pname in spec.paramNames:
   180	            p = spec.getParam(pname)
   181	            if not p.isFree():
   182	                continue
   183	            lo, hi = p.getBounds()
   184	            v, e = float(p.value()), float(p.error())
   185	            at_lo = near(v, float(lo), tol)
   186	            at_hi = near(v, float(hi), tol)
   187	            at_bound = at_lo or at_hi
   188	            # Error sanity, scoped by parameter type. A RELATIVE criterion is
   189	            # meaningless for a normalization that is legitimately consistent
   190	            # with zero (the UL path: value ~1e-6, error ~6e-3 is correct, not
   191	            # pathological), so the UL-path target normalization is exempt —
   192	            # the same exemption the at-bound rule gets. Shape parameters use
   193	            # an ABSOLUTE criterion, which is what actually catches the
   194	            # Gamma = -1.40 +/- 220.9 case codex flagged.
   195	            norm_exempt = (target_norm_lower_exempt and src == target
   196	                           and pname in NORM_PARAMS)
   197	            if pname in NORM_PARAMS:
   198	                err_ok = math.isfinite(e) and (
   199	                    norm_exempt or abs(e) <= 100.0 * max(abs(v), 1e-30))
   200	            else:
   201	                err_ok = math.isfinite(e) and abs(e) <= 10.0
   202	            rec = dict(source=src, param=pname, value=v, error=e,
   203	                       min=float(lo), max=float(hi), at_bound=bool(at_bound),
   204	                       error_ok=bool(err_ok))
   205	            free_params.append(rec)
   206	            exempt = (target_norm_lower_exempt and src == target
   207	                      and pname in NORM_PARAMS and at_lo and not at_hi)
   208	            if at_bound and not exempt:
   209	                nuisance_at_bound.append(f"{src}:{pname}")
   210	            if not err_ok:
   211	                bad_errors.append(f"{src}:{pname}")
   212	    try:
   213	        cov = like.covariance
   214	        cov_ok = cov is not None and len(cov) > 0
   215	    except Exception:
   216	        cov_ok = False
   217	    quality = dict(ret_code=rc, free_params=free_params,
   218	                   nuisance_at_bound=nuisance_at_bound,
   219	                   bad_errors=bad_errors, covariance_available=bool(cov_ok),
   220	                   bound_tol_rel=tol)
   221	    return rc, quality
   222	
   223	
   224	# --- (1) seeded likelihood ---------------------------------------------------
   225	
   226	def seeded_likelihood(wd: Path, name: str, ra: float, dec: float,
   227	                      irf: str = "P8R3_SOURCE_V3",
   228	                      events: str = "diffrsp.fits",
   229	                      ul_reference_index: float = 2.0) -> LikelihoodResult:
   230	    """Unbinned likelihood at the seed. Detects (TS>=25) -> flux+index, else a
   231	    95% CL integral upper limit. Reuses the cached data-prep products in wd."""
   232	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
   233	    from UpperLimits import UpperLimits
   234	
   235	    obs = UnbinnedObs(str(wd / events), str(wd / "ft2.fits"),
   236	                      expMap=str(wd / "expmap.fits"), expCube=str(wd / "ltcube.fits"),
   237	                      irfs=irf)
   238	    like = UnbinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   239	    fit_status, quality = _fit_with_status(like, target=name)
   240	    ts = float(like.Ts(name))
   241	    npred = float(like.NpredValue(name))
   242	    detected = ts >= DETECTION_TS
   243	    idx = idx_err = flux = flux_err = ul = None
   244	    ul_method = ul_status = None
   245	    ul_diag = None
   246	    try:
   247	        idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   248	        idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   249	    except Exception:
   250	        pass
   251	    if detected:
   252	        flux = float(like.flux(name, energyFlux=False))
   253	        try:
   254	            flux_err = float(like.fluxError(name, energyFlux=False))
   255	        except Exception:
   256	            flux_err = None
   257	    else:
   258	        # UL under a FIXED reference spectrum (standard practice, and the
   259	        # hypothesis any injection test must match — codex r3 F7: a free-index
   260	        # UL is not comparable to a Gamma=2 injected source)

exec
/bin/zsh -lc "nl -ba engine/rubinlat_search.py | sed -n '260,560p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   260	        # UL is not comparable to a Gamma=2 injected source)
   261	        try:
   262	            ip = like.model[name].funcs["Spectrum"].getParam("Index")
   263	            ip.setValue(-abs(ul_reference_index))
   264	            ip.setFree(False)
   265	            fit_status, quality = _fit_with_status(
   266	                like, target=name, target_norm_lower_exempt=True)
   267	            ts = float(like.Ts(name))
   268	            idx, idx_err = -abs(ul_reference_index), 0.0
   269	        except Exception as e:
   270	            return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err,
   271	                                    None, npred, -3, "bayesian_calc_int_95",
   272	                                    f"failed: index freeze: {e}", quality, None)
   273	        ul, ul_status, ul_diag = _upper_limit_95(like, name)
   274	        ul_method = "bayesian_calc_int_95"
   275	    like.writeXml(str(wd / "model_fitted.xml"))   # for gtsrcprob covariates
   276	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul,
   277	                            npred, fit_status, ul_method, ul_status,
   278	                            quality, ul_diag, float(ul_reference_index))
   279	
   280	
   281	# --- (1b) binned likelihood (SN channel: long window, prep_sn products) ------
   282	
   283	def seeded_binned_likelihood(wd: Path, name: str,
   284	                             irf: str = "P8R3_SOURCE_V3",
   285	                             free_index_refit: bool = True) -> LikelihoodResult:
   286	    """Binned likelihood on prep_sn products (srcmaps/ltcube/bexpmap/model.xml).
   287	    Detection fit runs with the model's frozen Gamma=2 (the paper's
   288	    trial-minimizing convention); on detection, the index is freed and refit
   289	    to report a spectrum."""
   290	    from BinnedAnalysis import BinnedObs, BinnedAnalysis
   291	
   292	    obs = BinnedObs(srcMaps=str(wd / "srcmaps.fits"),
   293	                    expCube=str(wd / "ltcube.fits"),
   294	                    binnedExpMap=str(wd / "bexpmap.fits"), irfs=irf)
   295	    # energy dispersion FAILS CLOSED (codex M1b run-2): the prep metadata is
   296	    # required, and a nonzero edisp_bins there MUST be honored — any failure
   297	    # importing/constructing BinnedConfig raises instead of silently
   298	    # proceeding without edisp.
   299	    meta = json.loads((wd / "prep_meta.json").read_text())
   300	    eb = int(meta["edisp_bins"])
   301	    if eb:
   302	        from BinnedAnalysis import BinnedConfig
   303	        like = BinnedAnalysis(obs, str(wd / "model.xml"),
   304	                              optimizer="NewMinuit",
   305	                              config=BinnedConfig(edisp_bins=eb))
   306	    else:
   307	        like = BinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   308	    fit_status, quality = _fit_with_status(like, target=name)
   309	    ts = float(like.Ts(name, reoptimize=True))
   310	    idx = idx_err = flux = flux_err = ul = None
   311	    ul_method = ul_status = None
   312	    ul_diag = None
   313	    # The reference analyses (A&A 709 A229 Sect. 3.3) quote the 2-dof TS with
   314	    # the index FREE; refit whenever the frozen-Gamma fit shows a hint, so the
   315	    # reported TS follows the same convention. A refit failure is RECORDED
   316	    # (fit_status=-2), never swallowed — the Gamma gate must see it.
   317	    if ts >= 10.0 and free_index_refit:
   318	        try:
   319	            like.model[name].funcs["Spectrum"].getParam("Index").setFree(True)
   320	            fit_status, quality = _fit_with_status(like, target=name)
   321	            ts = float(like.Ts(name, reoptimize=True))
   322	            idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   323	            idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   324	        except Exception:
   325	            fit_status = -2
   326	    npred = float(like.NpredValue(name))   # after the FINAL accepted fit
   327	    detected = ts >= DETECTION_TS
   328	    if detected:
   329	        flux = float(like.flux(name, energyFlux=False))
   330	        try:
   331	            flux_err = float(like.fluxError(name, energyFlux=False))
   332	        except Exception:
   333	            flux_err = None
   334	    else:
   335	        ul, ul_status, ul_diag = _upper_limit_95(like, name)
   336	        ul_method = "bayesian_calc_int_95"
   337	    like.writeXml(str(wd / "model_fitted.xml"))
   338	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul,
   339	                            npred, fit_status, ul_method, ul_status,
   340	                            quality, ul_diag)
   341	
   342	
   343	# --- (2) TS-map position refinement (GRB detections) --------------------------
   344	# Ported from the VALIDATED stage2_localize.py (fit_r90 + gttsmap null-model
   345	# convention: the TS map is computed with the no-target model, per the LTF).
   346	
   347	def _fit_r90(tsmap_path: Path) -> dict:
   348	    from astropy.wcs import WCS
   349	    with fits.open(tsmap_path) as h:
   350	        ts = h[0].data.astype(float)
   351	        wcs = WCS(h[0].header)
   352	    iy, ix = np.unravel_index(np.argmax(ts), ts.shape)
   353	    ts_max = float(ts[iy, ix])
   354	    best_ra, best_dec = [float(x) for x in wcs.all_pix2world(ix, iy, 0)]
   355	    yy, xx = np.indices(ts.shape)
   356	    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
   357	    sep = SkyCoord(best_ra * u.deg, best_dec * u.deg).separation(
   358	        SkyCoord(ra_g * u.deg, dec_g * u.deg)).degree
   359	    r90 = float(sep[ts >= ts_max - 4.61].max()) if (ts >= ts_max - 4.61).any() else float("nan")
   360	    r68 = float(sep[ts >= ts_max - 2.30].max()) if (ts >= ts_max - 2.30).any() else float("nan")
   361	    hw = (ts.shape[0] / 2.0) * abs(wcs.wcs.cdelt[0])
   362	    return dict(best_ra=best_ra, best_dec=best_dec, ts_max=ts_max,
   363	                r90_stat_deg=r90, r68_stat_deg=r68,
   364	                map_half_width_deg=hw, r90_at_map_edge=bool(r90 > 0.9 * hw))
   365	
   366	
   367	def refine_position(wd: Path, ra: float, dec: float,
   368	                    half_deg: float = 0.5, binsz: float = 0.02,
   369	                    irf: str = "P8R3_SOURCE_V3") -> dict:
   370	    """Unbinned gttsmap around the seed with the null (no-target) model, then
   371	    argmax + Delta-TS contour radii. Requires prep_grb products in wd."""
   372	    from GtApp import GtApp
   373	    tsmap = wd / "tsmap_nogrb.fits"
   374	    if not tsmap.exists():
   375	        nside = int(round(2 * half_deg / binsz))
   376	        a = GtApp("gttsmap")
   377	        for k, v in dict(
   378	                scfile=str(wd / "ft2.fits"), evfile=str(wd / "diffrsp.fits"),
   379	                expcube=str(wd / "ltcube.fits"), expmap=str(wd / "expmap.fits"),
   380	                srcmdl=str(wd / "model_nogrb.xml"), outfile=str(tsmap),
   381	                irfs=irf, optimizer="MINUIT", ftol=1e-3, statistic="UNBINNED",
   382	                nxpix=nside, nypix=nside, binsz=binsz,
   383	                coordsys="CEL", xref=ra, yref=dec, proj="AIT").items():
   384	            a[k] = v
   385	        a.run()
   386	    fit = _fit_r90(tsmap)
   387	    fit["offset_from_seed_deg"] = float(
   388	        SkyCoord(fit["best_ra"] * u.deg, fit["best_dec"] * u.deg).separation(
   389	            SkyCoord(ra * u.deg, dec * u.deg)).deg)
   390	    return fit
   391	
   392	
   393	# --- auto-covariates ----------------------------------------------------------
   394	
   395	def find_observable_t0(ft2: Path, ra: float, dec: float,
   396	                       duration_s: float = 1300.0,
   397	                       max_theta_deg: float = 40.0) -> float | None:
   398	    """Scan an FT2 file for the first contiguous stretch of >= duration_s with
   399	    the target within max_theta_deg of boresight; return a MET such that
   400	    [t-300, t+1000] fits inside it. None if the target never enters the FoV.
   401	    (The LAT sees ~20% of the sky at a time — an arbitrary position+epoch has
   402	    no exposure more often than not; callers must check, not assume.)"""
   403	    with fits.open(ft2) as h:
   404	        sc = h["SC_DATA"].data
   405	    tgt = SkyCoord(ra * u.deg, dec * u.deg)
   406	    z = SkyCoord(sc["RA_SCZ"] * u.deg, sc["DEC_SCZ"] * u.deg)
   407	    ok = z.separation(tgt).deg <= max_theta_deg
   408	    start_i = None
   409	    for i, good in enumerate(ok):
   410	        if good and start_i is None:
   411	            start_i = i
   412	        elif not good and start_i is not None:
   413	            if sc["STOP"][i - 1] - sc["START"][start_i] >= duration_s:
   414	                return float(sc["START"][start_i]) + 300.0
   415	            start_i = None
   416	    if start_i is not None and sc["STOP"][-1] - sc["START"][start_i] >= duration_s:
   417	        return float(sc["START"][start_i]) + 300.0
   418	    return None
   419	
   420	
   421	def srcprob_covariates(wd: Path, name: str, min_prob: float = 0.90,
   422	                       irf: str = "P8R3_SOURCE_V3") -> dict | None:
   423	    """sigma_sys covariates the way the calibration defines them
   424	    (lat_sigma_sys/core.py): N_phot and E_max from photons with source-
   425	    association probability > min_prob, via gtsrcprob on the FITTED model.
   426	    Returns None on any failure — callers must then OMIT sigma_sys, never
   427	    substitute proxies (codex M1b run-1 finding)."""
   428	    try:
   429	        from GtApp import GtApp
   430	        out = wd / "srcprob.fits"
   431	        if not out.exists():
   432	            a = GtApp("gtsrcprob")
   433	            for k, v in dict(evfile=str(wd / "diffrsp.fits"),
   434	                             scfile=str(wd / "ft2.fits"),
   435	                             outfile=str(out),
   436	                             srcmdl=str(wd / "model_fitted.xml"),
   437	                             irfs=irf).items():
   438	                a[k] = v
   439	            a.run()
   440	        with fits.open(out) as h:
   441	            d = h["EVENTS"].data
   442	            if name not in d.columns.names:
   443	                return None
   444	            m = d[name] > min_prob
   445	            if not m.any():
   446	                return dict(n_phot=0, emax_gev=None, srcprob_min=min_prob)
   447	            return dict(n_phot=int(m.sum()),
   448	                        emax_gev=float(d["ENERGY"][m].max()) / 1000.0,
   449	                        srcprob_min=min_prob)
   450	    except Exception:
   451	        return None
   452	
   453	
   454	def theta_off_from_ft2(ft2: Path, ra: float, dec: float, met: float) -> float | None:
   455	    """Off-axis angle of (ra, dec) from the LAT boresight at the FT2 sample
   456	    nearest to `met` (good to the 30 s FT2 cadence — plenty for sigma_sys)."""
   457	    try:
   458	        with fits.open(ft2) as h:
   459	            sc = h["SC_DATA"].data
   460	        # the interval CONTAINING met, not the nearest START (codex run-2)
   461	        inside = (sc["START"] <= met) & (met < sc["STOP"])
   462	        if inside.any():
   463	            i = int(np.argmax(inside))
   464	        else:   # met falls in a gap: nearest interval midpoint
   465	            i = int(np.argmin(np.abs(0.5 * (sc["START"] + sc["STOP"]) - met)))
   466	        z = SkyCoord(sc["RA_SCZ"][i] * u.deg, sc["DEC_SCZ"][i] * u.deg)
   467	        return float(z.separation(SkyCoord(ra * u.deg, dec * u.deg)).deg)
   468	    except Exception:
   469	        return None
   470	
   471	
   472	# --- (3) photon triplet / multiplet search -----------------------------------
   473	
   474	def triplet_search(ft1: Path, ra: float, dec: float, t0_met: float,
   475	                   window_s: float = 3 * 86400.0, radius_deg: float = 1.0,
   476	                   emin_mev: float = 100.0) -> TripletResult:
   477	    """Few-photon clustering near the seed (GRB-like path). Counts photons in a
   478	    space-time box around (ra, dec, t0) and reports the largest temporal
   479	    multiplet. A calibrated FAR is future work (M2 of the science plan); this
   480	    reports the raw cluster for triage."""
   481	    seed = SkyCoord(ra * u.deg, dec * u.deg)
   482	    with fits.open(ft1) as h:
   483	        ev = h["EVENTS"].data
   484	        t, e = ev["TIME"], ev["ENERGY"]
   485	        c = SkyCoord(ev["RA"] * u.deg, ev["DEC"] * u.deg)
   486	    sep = c.separation(seed).deg
   487	    m = (sep <= radius_deg) & (e >= emin_mev) & \
   488	        (t >= t0_met - window_s) & (t <= t0_met + window_s)
   489	    tt, ee, ss = t[m], e[m], sep[m]
   490	    order = np.argsort(tt)
   491	    tt, ee, ss = tt[order], ee[order], ss[order]
   492	    # largest run of photons within any 100 s sub-window (temporal multiplet)
   493	    best = 0
   494	    for i in range(len(tt)):
   495	        j = np.searchsorted(tt, tt[i] + 100.0, side="right")
   496	        best = max(best, int(j - i))
   497	    return TripletResult(
   498	        n_photons=int(len(tt)), best_multiplet=best,
   499	        max_energy_mev=float(ee.max()) if len(ee) else 0.0,
   500	        window_s=window_s, radius_deg=radius_deg,
   501	        photons=[(float(a), float(b), float(cc)) for a, b, cc in zip(tt, ee, ss)][:50])
   502	
   503	
   504	# --- (4) sigma_sys-aware region ----------------------------------------------
   505	
   506	def sigma_sys_region(theta_off: float, n_phot: float, emax_gev: float,
   507	                     gamma: float, r90_stat: float | None):
   508	    """Corrected region via the validated calibration (GRB-domain only)."""
   509	    import sys
   510	    sys.path.insert(0, "/Users/salim/Desktop/Projects/LAT_Localization_Systematics")
   511	    import lat_sigma_sys as L
   512	    ss = L.sigma_sys(theta_off, n_phot, emax_gev, gamma)  # (median, p16, p84)
   513	    r90t = None
   514	    if r90_stat is not None:
   515	        r90t = L.r90_corrected(r90_stat, theta_off, n_phot, emax_gev, gamma)[0]  # median
   516	    return float(ss[0]), (float(r90t) if r90t is not None else None)
   517	
   518	
   519	# --- driver + report ---------------------------------------------------------
   520	
   521	def run_search(wd, ra, dec, t0_met, name="TARGET", channel="grb",
   522	               theta_off=None, emax_gev=None, r90_stat=None, gamma=-2.0):
   523	    """Orchestrate the seeded search on prepared data in `wd` and build a report.
   524	    `wd` must already contain the fermitools products (ft1/ft2/diffrsp/expmap/
   525	    ltcube/model.xml) — data prep is the stage2 chain, reused separately."""
   526	    wd = Path(wd)
   527	    fermi_env(pfiles_dir=wd / "pfiles")   # keep the run-local PFILES (codex r3 F2)
   528	
   529	    binned = channel == "sn" and (wd / "srcmaps.fits").exists()
   530	    if binned:
   531	        lk = seeded_binned_likelihood(wd, name)
   532	    else:
   533	        lk = seeded_likelihood(wd, name, ra, dec)
   534	    trip = None
   535	    if channel == "grb":
   536	        trip = triplet_search(wd / "ft1.fits", ra, dec, t0_met)
   537	
   538	    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
   539	    # calibration is for short-window GRB localizations; never applied to SN).
   540	    # N_phot/E_max come from gtsrcprob P>0.9 photons per the calibration's
   541	    # definition; if srcprob is unavailable, sigma_sys is OMITTED (no proxies).
   542	    srcprob = None
   543	    if channel == "grb":
   544	        if theta_off is None:
   545	            theta_off = theta_off_from_ft2(wd / "ft2.fits", ra, dec, t0_met)
   546	        if emax_gev is None and lk.detected:
   547	            srcprob = srcprob_covariates(wd, name)
   548	            if srcprob and srcprob.get("n_phot", 0) > 0:
   549	                emax_gev = srcprob["emax_gev"]
   550	
   551	    # TS-map refinement for GRB detections (needs prep_grb's null model)
   552	    refined = None
   553	    if (channel == "grb" and lk.detected
   554	            and (wd / "model_nogrb.xml").exists()):
   555	        try:
   556	            refined = refine_position(wd, ra, dec)
   557	            if r90_stat is None:
   558	                r90_stat = refined["r90_stat_deg"]
   559	        except Exception as e:
   560	            refined = dict(error=str(e))

exec
/bin/zsh -lc "nl -ba engine/rubinlat_search.py | sed -n '560,760p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   560	            refined = dict(error=str(e))
   561	
   562	    ss_deg = r90t = None
   563	    if (channel == "grb" and theta_off is not None and emax_gev is not None
   564	            and srcprob and srcprob.get("n_phot", 0) > 0):
   565	        ss_deg, r90t = sigma_sys_region(theta_off, float(srcprob["n_phot"]),
   566	                                        emax_gev, lk.index or gamma, r90_stat)
   567	
   568	    if lk.detected:
   569	        verdict = (f"LAT DETECTION: TS={lk.ts:.0f} (>=%.0f), flux={lk.flux:.2e} ph/cm2/s. "
   570	                   % DETECTION_TS) + "Report to team; candidate GeV counterpart."
   571	    else:
   572	        uls = f"{lk.upper_limit:.2e}" if lk.upper_limit else "n/a"
   573	        verdict = (f"No LAT detection (TS={lk.ts:.1f} < {DETECTION_TS:.0f}); "
   574	                   f"95% UL = {uls} ph/cm2/s.")
   575	        if trip and trip.best_multiplet >= 3:
   576	            verdict += (f" FLAG: {trip.best_multiplet}-photon multiplet within 100 s "
   577	                        f"({trip.max_energy_mev/1000:.1f} GeV max) — GRB-like, inspect.")
   578	
   579	    rep = SearchReport(
   580	        ra_deg=ra, dec_deg=dec, t0_met=t0_met, channel=channel,
   581	        theta_off_deg=theta_off,
   582	        likelihood=asdict(lk),
   583	        triplet=asdict(trip) if trip else None,
   584	        sigma_sys_deg=ss_deg, r90_total_deg=r90t, verdict=verdict,
   585	        refined=refined)
   586	    return rep
   587	
   588	
   589	def write_report(rep, out_dir):
   590	    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
   591	    (out / "report.json").write_text(json.dumps(asdict(rep), indent=2))
   592	    lk = rep.likelihood
   593	    md = [f"# LAT search report", "",
   594	          f"- Position: RA={rep.ra_deg:.4f}, Dec={rep.dec_deg:.4f}  (channel: {rep.channel})",
   595	          f"- Seeded likelihood: **TS = {lk['ts']:.1f}**, Npred = {lk['npred']:.1f}",
   596	          f"- Detected (TS>=25): **{lk['detected']}**"]
   597	    if lk["detected"]:
   598	        md.append(f"- Flux = {lk['flux']:.3e} ph/cm2/s, index = {lk['index']}")
   599	    else:
   600	        md.append(f"- 95% UL = {lk['upper_limit']}")
   601	    if rep.triplet:
   602	        t = rep.triplet
   603	        md.append(f"- Triplet: {t['n_photons']} photons in box, "
   604	                  f"largest multiplet = {t['best_multiplet']} within 100 s, "
   605	                  f"max E = {t['max_energy_mev']/1000:.1f} GeV")
   606	    if rep.refined and "best_ra" in rep.refined:
   607	        rf = rep.refined
   608	        md.append(f"- Refined position: RA={rf['best_ra']:.4f}, "
   609	                  f"Dec={rf['best_dec']:.4f} (TSmap max={rf['ts_max']:.0f}, "
   610	                  f"R90_stat={rf['r90_stat_deg']:.3f} deg, "
   611	                  f"offset from seed={rf['offset_from_seed_deg']*60:.1f}')")
   612	    if rep.sigma_sys_deg is not None:
   613	        md.append(f"- sigma_sys = {rep.sigma_sys_deg:.3f} deg"
   614	                  + (f", R90_total = {rep.r90_total_deg:.3f} deg" if rep.r90_total_deg else ""))
   615	    md += ["", f"**Verdict:** {rep.verdict}"]
   616	    (out / "report.md").write_text("\n".join(md))
   617	    return out / "report.md"
   618	
   619	
   620	if __name__ == "__main__":
   621	    import argparse
   622	    ap = argparse.ArgumentParser(description="Seeded Fermi-LAT search at a position.")
   623	    ap.add_argument("wd", help="working dir with prepared fermitools products")
   624	    ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
   625	    ap.add_argument("t0_met", type=float)
   626	    ap.add_argument("--name", default="TARGET")
   627	    ap.add_argument("--channel", choices=["grb", "sn"], default="grb")
   628	    ap.add_argument("--theta", type=float, default=None)
   629	    ap.add_argument("--emax-gev", type=float, default=None)
   630	    ap.add_argument("--r90-stat", type=float, default=None)
   631	    ap.add_argument("--out", default=None)
   632	    a = ap.parse_args()
   633	    rep = run_search(a.wd, a.ra, a.dec, a.t0_met, name=a.name, channel=a.channel,
   634	                     theta_off=a.theta, emax_gev=a.emax_gev, r90_stat=a.r90_stat)
   635	    p = write_report(rep, a.out or (Path(a.wd) / "rubinlat_report"))
   636	    print(p.read_text())

exec
/bin/zsh -lc 'nl -ba engine/connector.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat connector — THIN broker clients (Layer 1).
     2	
     3	Scope guard (user directive 2026-07-21): this is a CONNECTOR to existing
     4	brokers, never a broker of our own. No queues, no Kafka consumers, no identity
     5	model — each client turns an alert/object ID into an AlertTarget(ra, dec, t0,
     6	channel) via one or two REST calls. Live Kafka subscription (Fink/Lasair push)
     7	is a deliberate non-goal here; archival/replay REST lookup covers M1.
     8	
     9	Rubin context (verified in PROJECT_BRIEF §constraints): Rubin alert stream live
    10	2026-02-24; LSST survey since 2026-06-30; Fink began processing Rubin alerts
    11	2026-02-25 (fink-broker.org/news/2026-02-26-first-alerts). Fink serves LSST and
    12	ZTF from DIFFERENT bases (doc.lsst.fink-broker.org/data/ztf_to_lsst):
    13	
    14	  LSST:  https://api.lsst.fink-portal.org   numeric diaObjectId
    15	         /api/v1/sources  (per-alert rows: position + epoch)
    16	         /api/v1/objects  (summary stats)
    17	         /api/v1/resolver (name_or_id — resolves e.g. TNS names)
    18	  ZTF :  https://api.ztf.fink-portal.org    string "ZTF..." objectId
    19	         /api/v1/objects  (per-alert rows, i:/d:/v: prefixed fields)
    20	
    21	LSST per-row field names are schema-evolving (alert packet v11.x is nullable /
    22	partially populated by design — PROJECT_BRIEF [F7]); we therefore parse rows
    23	TOLERANTLY: first key matching ra/dec/epoch candidates wins, and the matched
    24	keys are recorded in AlertTarget.meta for auditability.
    25	
    26	Channel heuristic: classification/tags containing SN/supernova/SLSN -> "sn";
    27	GRB/orphan/afterglow/kilonova/fast -> "grb"; unknown -> "sn" (conservative
    28	long-window choice). Override with --channel at the CLI.
    29	"""
    30	from __future__ import annotations
    31	
    32	import os
    33	from dataclasses import dataclass, field
    34	
    35	import requests
    36	
    37	FINK_LSST = "https://api.lsst.fink-portal.org"
    38	FINK_ZTF = "https://api.ztf.fink-portal.org"
    39	ALERCE_BASE = "https://api.alerce.online/ztf/v1"
    40	LASAIR_BASE = "https://lasair-ztf.lsst.ac.uk/api"
    41	
    42	GRBLIKE = ("grb", "orphan", "afterglow", "kilonova", "fast", "kn ")
    43	SNLIKE = ("sn", "supernova", "slsn", "ia", "ibc", "ii")
    44	
    45	RA_KEYS = ("i:ra", "ra", "r:ra", "d:ra", "meanra", "ramean")
    46	DEC_KEYS = ("i:dec", "dec", "r:dec", "d:dec", "meandec", "decmean", "decl", "i:decl")
    47	MJD_KEYS = ("r:midpointmjdtai", "i:midpointmjdtai", "midpointmjdtai",
    48	            "i:mjd", "mjd", "firstmjd")
    49	JD_KEYS = ("i:jd", "jd")
    50	CLS_KEYS = ("v:classification", "classification", "v:tags", "tags", "f:tags",
    51	            "r:tags", "d:tag", "class_name")
    52	
    53	
    54	@dataclass
    55	class AlertTarget:
    56	    name: str
    57	    ra: float
    58	    dec: float
    59	    t0_mjd: float          # discovery / first-detection epoch
    60	    channel: str           # "grb" | "sn"
    61	    broker: str
    62	    classification: str
    63	    epoch_scale: str = "utc"   # "tai" for LSST midpointMjdTai epochs
    64	    meta: dict = field(default_factory=dict)
    65	
    66	    @property
    67	    def t0_met(self) -> float:
    68	        from fetch import mjd_to_met
    69	        return mjd_to_met(self.t0_mjd, scale=self.epoch_scale)
    70	
    71	
    72	def _channel_from_class(cls: str) -> str:
    73	    c = (cls or "").lower()
    74	    if any(k in c for k in GRBLIKE):
    75	        return "grb"
    76	    if any(k in c for k in SNLIKE):
    77	        return "sn"
    78	    return "sn"
    79	
    80	
    81	def _finite(v) -> float | None:
    82	    """float(v) if it is a real finite number, else None. LSST alert packets
    83	    are nullable-by-design (PROJECT_BRIEF [F7]) — every field access must
    84	    survive None/NaN/strings."""
    85	    if v is None:
    86	        return None
    87	    try:
    88	        f = float(v)
    89	    except (TypeError, ValueError):
    90	        return None
    91	    import math
    92	    return f if math.isfinite(f) else None
    93	
    94	
    95	def _pick_finite(row: dict, candidates) -> tuple[str, float] | tuple[None, None]:
    96	    """First candidate key (case-insensitive) whose value is a finite number
    97	    — a matching key with a null value does NOT stop the search."""
    98	    lower = {k.lower(): k for k in row}
    99	    for c in candidates:
   100	        if c in lower:
   101	            f = _finite(row[lower[c]])
   102	            if f is not None:
   103	                return lower[c], f
   104	    return None, None
   105	
   106	
   107	def _parse_rows(rows: list, name: str, broker: str) -> AlertTarget:
   108	    if not rows:
   109	        raise ValueError(f"{broker}: no alerts for {name}")
   110	    epochs = []   # (mjd, row, key, scale)
   111	    for r in rows:
   112	        km, vm = _pick_finite(r, MJD_KEYS)
   113	        if km is not None:
   114	            scale = "tai" if "tai" in km.lower() else "utc"
   115	            epochs.append((vm, r, km, scale))
   116	            continue
   117	        kj, vj = _pick_finite(r, JD_KEYS)
   118	        if kj is not None:
   119	            epochs.append((vj - 2400000.5, r, kj, "utc"))
   120	    if not epochs:
   121	        raise ValueError(
   122	            f"{broker}: no finite epoch in any row; keys seen: {sorted(rows[0])[:20]}")
   123	    epochs.sort(key=lambda t: t[0])
   124	    t0_mjd, _, epoch_key, epoch_scale = epochs[0]
   125	    # position: newest row with a finite (ra, dec) pair; walk back if nulled
   126	    kra = kdec = None
   127	    ra = dec = None
   128	    pos_row_offset = None
   129	    for i, (_, r, _, _) in enumerate(reversed(epochs)):
   130	        kra, ra = _pick_finite(r, RA_KEYS)
   131	        kdec, dec = _pick_finite(r, DEC_KEYS)
   132	        if kra is not None and kdec is not None:
   133	            pos_row_offset = i
   134	            break
   135	    if ra is None or dec is None:
   136	        raise ValueError(
   137	            f"{broker}: no row with finite ra/dec; keys seen: {sorted(rows[0])[:20]}")
   138	    newest = epochs[-1][1]
   139	    kcls = None
   140	    cls = ""
   141	    for _, r, _, _ in reversed(epochs):
   142	        lower = {k.lower(): k for k in r}
   143	        for c in CLS_KEYS:
   144	            if c in lower and r[lower[c]] not in (None, "", "nan"):
   145	                kcls, cls = lower[c], str(r[lower[c]])
   146	                break
   147	        if kcls:
   148	            break
   149	    return AlertTarget(
   150	        name=name, ra=ra, dec=dec, t0_mjd=t0_mjd,
   151	        channel=_channel_from_class(cls), broker=broker, classification=cls,
   152	        epoch_scale=epoch_scale,
   153	        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
   154	                                    classification=kcls),
   155	                  epoch_scale=epoch_scale,
   156	                  pos_rows_from_newest=pos_row_offset,
   157	                  n_alerts=len(rows)))
   158	
   159	
   160	# --- Fink / LSST (the Rubin path — primary) ----------------------------------
   161	
   162	def _pick_id(row: dict, candidates) -> tuple[str, object] | tuple[None, None]:
   163	    """First candidate key with a non-null value, returned VERBATIM — never
   164	    through float() (18-digit diaObjectIds lose precision as floats)."""
   165	    lower = {k.lower(): k for k in row}
   166	    for c in candidates:
   167	        if c in lower and row[lower[c]] not in (None, "", "nan"):
   168	            return lower[c], row[lower[c]]
   169	    return None, None
   170	
   171	
   172	def fink_lsst_resolve(name_or_id: str) -> int:
   173	    """Resolve a name (TNS etc.) to a numeric diaObjectId via Fink's resolver."""
   174	    r = requests.post(f"{FINK_LSST}/api/v1/resolver",
   175	                      json={"name_or_id": str(name_or_id),
   176	                            "output-format": "json"}, timeout=30)
   177	    r.raise_for_status()
   178	    hits = r.json()
   179	    if not hits:
   180	        raise ValueError(f"Fink/LSST resolver: nothing for {name_or_id!r}")
   181	    row = hits[0]
   182	    k, v = _pick_id(row, ("diaobjectid", "i:diaobjectid", "d:diaobjectid",
   183	                          "r:diaobjectid"))
   184	    if k is None:
   185	        raise ValueError(f"resolver row lacks diaObjectId; keys: {sorted(row)}")
   186	    return int(v)
   187	
   188	
   189	def from_fink_lsst(object_id: str | int) -> AlertTarget:
   190	    oid = object_id
   191	    if not str(oid).isdigit():
   192	        oid = fink_lsst_resolve(str(object_id))
   193	    r = requests.post(f"{FINK_LSST}/api/v1/sources",
   194	                      json={"diaObjectId": str(oid), "output-format": "json"},
   195	                      timeout=30)
   196	    r.raise_for_status()
   197	    t = _parse_rows(r.json(), str(object_id), "fink-lsst")
   198	    t.meta["diaObjectId"] = int(oid)
   199	    return t
   200	
   201	
   202	# --- Fink / ZTF (legacy replay) ----------------------------------------------
   203	
   204	def from_fink_ztf(object_id: str) -> AlertTarget:
   205	    r = requests.post(f"{FINK_ZTF}/api/v1/objects",
   206	                      json={"objectId": object_id, "output-format": "json"},
   207	                      timeout=30)
   208	    r.raise_for_status()
   209	    return _parse_rows(r.json(), object_id, "fink-ztf")
   210	
   211	
   212	# --- ALeRCE (ZTF; LSST rollout in progress) ----------------------------------
   213	
   214	def from_alerce(object_id: str) -> AlertTarget:
   215	    r = requests.get(f"{ALERCE_BASE}/objects/{object_id}", timeout=30)
   216	    r.raise_for_status()
   217	    o = r.json()
   218	    cls = ""
   219	    try:
   220	        pr = requests.get(f"{ALERCE_BASE}/objects/{object_id}/probabilities",
   221	                          timeout=30).json()
   222	        ranked = [p for p in pr if p.get("ranking") == 1]
   223	        if ranked:
   224	            cls = str(ranked[0].get("class_name", ""))
   225	    except Exception:
   226	        pass
   227	    return AlertTarget(
   228	        name=object_id, ra=float(o["meanra"]), dec=float(o["meandec"]),
   229	        t0_mjd=float(o["firstmjd"]),
   230	        channel=_channel_from_class(cls), broker="alerce", classification=cls)
   231	
   232	
   233	# --- Lasair (token-gated) ----------------------------------------------------
   234	
   235	def from_lasair(object_id: str) -> AlertTarget:
   236	    token = os.environ.get("LASAIR_TOKEN")
   237	    if not token:
   238	        raise RuntimeError(
   239	            "Lasair needs a token: register (free) at "
   240	            "https://lasair-ztf.lsst.ac.uk, then `export LASAIR_TOKEN=...`. "
   241	            "Fink needs no auth — use it for replay.")
   242	    r = requests.get(f"{LASAIR_BASE}/objects/",
   243	                     params={"objectIds": object_id, "format": "json"},
   244	                     headers={"Authorization": f"Token {token}"}, timeout=30)
   245	    r.raise_for_status()
   246	    o = r.json()[0]
   247	    cls = str(o.get("sherlock", {}).get("classification", ""))
   248	    return AlertTarget(
   249	        name=object_id,
   250	        ra=float(o["objectData"]["ramean"]),
   251	        dec=float(o["objectData"]["decmean"]),
   252	        t0_mjd=float(o["objectData"]["jdmin"]) - 2400000.5,
   253	        channel=_channel_from_class(cls), broker="lasair", classification=cls)
   254	
   255	
   256	def _fink_auto(object_id: str) -> AlertTarget:
   257	    """'fink' alias: LSST service for numeric/TNS IDs, ZTF service for ZTF IDs."""
   258	    if str(object_id).startswith("ZTF"):
   259	        return from_fink_ztf(object_id)
   260	    return from_fink_lsst(object_id)
   261	
   262	
   263	BROKERS = {"fink": _fink_auto, "fink-lsst": from_fink_lsst,
   264	           "fink-ztf": from_fink_ztf, "alerce": from_alerce,
   265	           "lasair": from_lasair}
   266	
   267	
   268	def resolve(object_id: str, broker: str | None = None) -> AlertTarget:
   269	    """Route by ID shape: numeric or TNS-like -> Rubin via Fink/LSST;
   270	    'ZTF...' -> legacy ZTF brokers."""
   271	    if broker:
   272	        return BROKERS[broker](object_id)
   273	    order = (["fink-ztf", "alerce"] if str(object_id).startswith("ZTF")
   274	             else ["fink-lsst"])
   275	    errs = []
   276	    for b in order:
   277	        try:
   278	            return BROKERS[b](object_id)
   279	        except Exception as e:
   280	            errs.append(f"{b}: {e}")
   281	    raise RuntimeError(f"broker lookup failed for {object_id!r} — " + " | ".join(errs))
   282	
   283	
   284	if __name__ == "__main__":
   285	    import argparse, json, dataclasses
   286	    ap = argparse.ArgumentParser(description="Resolve a broker object ID.")
   287	    ap.add_argument("object_id")
   288	    ap.add_argument("--broker", choices=sorted(BROKERS), default=None)
   289	    a = ap.parse_args()
   290	    t = resolve(a.object_id, a.broker)
   291	    print(json.dumps({**dataclasses.asdict(t), "t0_met": t.t0_met}, indent=2))

exec
/bin/zsh -lc 'nl -ba engine/rubinlat_run.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat-run — the end-to-end pipeline in one cron-able command.
     2	
     3	    broker alert (or raw position)  ->  fetch  ->  prep  ->  search  ->  report
     4	
     5	Usage:
     6	    rubinlat_run.py --alert ZTF24xxxxxxx [--broker fink] [--channel grb|sn]
     7	    rubinlat_run.py --name X --ra 154.773 --dec 46.453 --t0-mjd 57896 --channel sn
     8	
     9	Windows (per PROFILE_GRB-r1 / PROFILE_SN-r1):
    10	    grb:  T0 - 300 s  ->  T0 + 1000 s,   12 deg selection radius
    11	    sn :  T0         ->  min(T0 + 365 d, now - 12 h),   15 deg radius
    12	
    13	Latency floor: public LAT data lags ~8-12 h, so a window whose end is more
    14	recent than (now - 12 h) cannot be complete. grb windows entirely inside the
    15	latency gap -> exit 2 with the earliest viable run time (cron retries later).
    16	sn windows are truncated to now - 12 h and run with what exists.
    17	
    18	This is deliberately a single sequential command, not a daemon — scheduling
    19	belongs to cron/launchd (or a broker-side Kafka trigger later), not to us.
    20	"""
    21	from __future__ import annotations
    22	
    23	import argparse
    24	import json
    25	import sys
    26	from pathlib import Path
    27	
    28	ENGINE = Path(__file__).resolve().parent
    29	sys.path.insert(0, str(ENGINE))
    30	
    31	from fetch import fetch, mjd_to_met, met_now, met_to_mjd
    32	from prep import prep_grb, prep_sn
    33	from profiles import PROFILE_GRB_R3, PROFILE_SN_R3
    34	from rubinlat_search import fermi_env, run_search, write_report
    35	
    36	DATA = ENGINE.parent / "data"
    37	LATENCY_S = 12 * 3600.0
    38	
    39	
    40	def main():
    41	    ap = argparse.ArgumentParser(description="Broker alert -> LAT search -> report.")
    42	    ap.add_argument("--alert", help="broker object ID (diaObjectId, TNS, or ZTF)")
    43	    ap.add_argument("--broker", default=None,
    44	                    choices=["fink", "fink-lsst", "fink-ztf", "alerce", "lasair"])
    45	    ap.add_argument("--name", help="target name (with --ra/--dec)")
    46	    ap.add_argument("--ra", type=float); ap.add_argument("--dec", type=float)
    47	    ap.add_argument("--t0-mjd", type=float); ap.add_argument("--t0-met", type=float)
    48	    ap.add_argument("--channel", choices=["grb", "sn"], default=None)
    49	    ap.add_argument("--sn-days", type=float, default=None,
    50	                    help="SN monitoring window length in days "
    51	                         "(default: profile monitor_days)")
    52	    a = ap.parse_args()
    53	
    54	    if a.alert:
    55	        from connector import resolve
    56	        tgt = resolve(a.alert, a.broker)
    57	        name, ra, dec = tgt.name, tgt.ra, tgt.dec
    58	        if name.isdigit():
    59	            # all-numeric source names break gtsrcmaps: CFITSIO parses the
    60	            # extension "srcmaps.fits[<digits>]" as an HDU number
    61	            name = f"DIA{name}"
    62	        t0_met = tgt.t0_met
    63	        channel = a.channel or tgt.channel
    64	        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
    65	              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
    66	    else:
    67	        if a.ra is None or a.dec is None or not a.name:
    68	            ap.error("need --alert, or --name/--ra/--dec (+ --t0-mjd or --t0-met)")
    69	        name, ra, dec = a.name, a.ra, a.dec
    70	        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
    71	        channel = a.channel or "sn"
    72	
    73	    now = met_now()
    74	    prof = PROFILE_GRB_R3 if channel == "grb" else PROFILE_SN_R3
    75	    if channel == "grb":
    76	        met1 = t0_met + prof["tstart_rel_s"]
    77	        met2 = t0_met + prof["tstop_rel_s"]
    78	        radius = prof["select_radius_deg"]
    79	        if now - LATENCY_S < met2:
    80	            wait_h = (met2 + LATENCY_S - now) / 3600.0
    81	            print(f"[latency] LAT data for this window lands in ~{wait_h:.1f} h "
    82	                  f"(earliest run: MET {met2 + LATENCY_S:.0f}); retry then.")
    83	            sys.exit(2)
    84	    else:
    85	        met1 = t0_met
    86	        met2 = min(t0_met + (a.sn_days or prof["monitor_days"]) * 86400.0,
    87	                   now - LATENCY_S)
    88	        radius = prof["select_radius_deg"]
    89	        if met2 - met1 < 86400.0:
    90	            print("[latency] <1 d of LAT data available after T0; retry later.")
    91	            sys.exit(2)
    92	        print(f"[window] sn: MJD {met_to_mjd(met1):.1f} -> {met_to_mjd(met2):.1f} "
    93	              f"({(met2-met1)/86400.0:.0f} d)  [profile {prof['release']}]")
    94	
    95	    slug = f"{name}_{channel}_{int(met1)}_{int(met2)}"
    96	    fr = fetch(slug, ra, dec, radius, met1, met2, DATA / "fetch" / slug)
    97	    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} PH chunk(s)")
    98	    if fr.status not in ("ok", "cached"):
    99	        sys.exit(f"fetch failed: {fr.status}")
   100	
   101	    fermi_env()
   102	    wd = DATA / "runs" / slug
   103	    ph_list, ft2 = Path(fr.dest) / "ph_list.txt", Path(fr.ft2)
   104	    if channel == "grb":
   105	        prep = prep_grb(wd, name, ra, dec, t0_met, ph_list=ph_list, ft2=ft2,
   106	                        tstart_rel=prof["tstart_rel_s"],
   107	                        tstop_rel=prof["tstop_rel_s"], roi=radius)
   108	    else:
   109	        prep = prep_sn(wd, name, ra, dec, met1, met2, ph_list=ph_list, ft2=ft2,
   110	                       select_rad=radius, zmax=prof["zmax_deg"],
   111	                       edisp_bins=prof["edisp_bins"],
   112	                       gal_norm=prof["gal_norm"],
   113	                       free_radius=prof["free_radius_deg"],
   114	                       free_sources=prof["free_sources"])
   115	    print(f"[prep] {prep['status']} (n_events={prep.get('n_events')})")
   116	    if prep["status"] != "ok":
   117	        sys.exit(1)
   118	
   119	    rep = run_search(wd, ra, dec, t0_met, name=name, channel=channel)
   120	    p = write_report(rep, wd / "rubinlat_report")
   121	    print(f"[report] {p}")
   122	    print(p.read_text())
   123	
   124	
   125	if __name__ == "__main__":
   126	    main()

exec
/bin/zsh -lc 'for f in engine/regress_*.py; do echo "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
engine/regress_emptyfield.py
engine/regress_grb090902b.py
engine/regress_sn2017egm.py

exec
/bin/zsh -lc 'nl -ba engine/regress_emptyfield.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — empty field UL + injected-source recovery.
     2	
     3	PROJECT_BRIEF §9 M1b exit criteria covered here:
     4	  (a) "empty-field UL present with converged fit"
     5	  (b) "injected source at 3x UL recovered with TS >= 25"
     6	
     7	Field (run 2): (RA, Dec) = (354.0, -11.75) — b = -66.6 deg, nearest 4FGL-DR4
     8	source 4.375 deg away (grid-searched over the pinned catalog; codex run-1
     9	finding: the run-1 seed (150, 55) had the Signif_Avg=211 FSRQ
    10	4FGL J0957.6+5523 only 0.51 deg away, invalidating "empty"). GRB-channel
    11	window (-300 s, +1000 s), T0 anchored inside a real FoV passage.
    12	
    13	Injection method (documented for audit): gtobssim generates ONLY the injected
    14	point source (PowerLaw Gamma=2, integral 0.1-100 GeV flux = 3x the measured
    15	95% UL) against the real FT2 pointing; its photons are superposed on the REAL
    16	empty-field events (real background, no diffuse simulation), gtdiffrsp is
    17	recomputed on the merged file, and the standard seeded likelihood is re-run.
    18	"""
    19	import json
    20	import shutil
    21	import sys
    22	from pathlib import Path
    23	
    24	import numpy as np
    25	from astropy.io import fits
    26	
    27	ENGINE = Path(__file__).resolve().parent
    28	sys.path.insert(0, str(ENGINE))
    29	
    30	from fetch import fetch
    31	from prep import prep_grb, run_gt, GAL_TEMPLATE, ISO_SOURCE  # noqa: F401
    32	from rubinlat_search import (fermi_env, find_observable_t0, run_search,
    33	                             write_report)
    34	
    35	NAME = "EMPTYFIELD2"
    36	RA, DEC = 354.0, -11.75
    37	DAY_MET = 454809600.0           # 2015-06-01 00:00:00 UTC (quiet survey epoch)
    38	FETCH = ENGINE.parent / "data" / "fetch" / (NAME + "_day")
    39	WD = ENGINE.parent / "data" / "runs" / (NAME + "_r4")
    40	WD_INJ = ENGINE.parent / "data" / "runs" / (NAME + "_r4_inj")
    41	
    42	SIM_XML = """<source_library title="injection">
    43	  <source name="INJECTED" flux="{flux_m2}">
    44	    <spectrum escale="MeV">
    45	      <particle name="gamma">
    46	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
    47	      </particle>
    48	      <celestial_dir ra="{ra}" dec="{dec}"/>
    49	    </spectrum>
    50	  </source>
    51	</source_library>
    52	"""
    53	
    54	
    55	def merge_and_select(real_selected: Path, sim_ft1: Path, wd_inj: Path,
    56	                     ft2: Path, ra: float, dec: float, radius_deg: float,
    57	                     t0: float):
    58	    """Superpose ALL simulated rows on the real post-gtselect file, then run
    59	    the COMPLETE formal selection (gtselect energy/ROI/time/zmax + gtmktime
    60	    GTI filter) on the merged file — the same cuts as the real analysis, with
    61	    checksums regenerated by the tools (codex run-2: the manual filter
    62	    skipped zmax/class/GTI conditions and left stale checksum cards).
    63	    Uses the FULL formal cut evclass=128/evtype=3: codex verified the pinned
    64	    gtobssim rows do carry EVENT_CLASS=128 and EVENT_TYPE in {1,2} (both in
    65	    mask 3), so the earlier INDEF disclosure was wrong and unnecessary.
    66	    Returns the merged post-mktime path."""
    67	    from prep import run_gt
    68	    merged_raw = wd_inj / "merged_raw.fits"
    69	    with fits.open(real_selected) as hr, fits.open(sim_ft1) as hs:
    70	        re_, se = hr["EVENTS"], hs["EVENTS"]
    71	        sim_cols = {c.name for c in se.columns}
    72	        n_new = len(se.data)
    73	        merged = fits.BinTableHDU.from_columns(re_.columns,
    74	                                               nrows=len(re_.data) + n_new,
    75	                                               header=re_.header)
    76	        for c in re_.columns:
    77	            if c.name in sim_cols:
    78	                merged.data[c.name][len(re_.data):] = se.data[c.name]
    79	        order = np.argsort(merged.data["TIME"])
    80	        merged.data = merged.data[order]
    81	        fits.HDUList([hr[0].copy(), merged, hr["GTI"].copy()]).writeto(
    82	            merged_raw, overwrite=True)
    83	    sel = wd_inj / "selected.fits"
    84	    run_gt("gtselect", infile=str(merged_raw), outfile=str(sel),
    85	           ra=ra, dec=dec, rad=radius_deg,
    86	           tmin=t0 - 300.0, tmax=t0 + 1000.0,
    87	           emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
    88	    mkt = wd_inj / "gtmktime.fits"
    89	    run_gt("gtmktime", scfile=str(ft2), evfile=str(sel), outfile=str(mkt),
    90	           filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
    91	    return mkt
    92	
    93	
    94	def main():
    95	    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    96	
    97	    # ---- (a) empty-field UL --------------------------------------------------
    98	    # fetch a full day, then anchor T0 inside a real FoV passage (first run
    99	    # used an arbitrary instant and got 0 events — the field was simply not
   100	    # being observed; the LAT covers ~20% of the sky at a time)
   101	    fr = fetch(NAME + "_day", RA, DEC, 12.0, DAY_MET, DAY_MET + 86400.0, FETCH)
   102	    print(f"[fetch] {fr.status}", flush=True)
   103	    if fr.status not in ("ok", "cached"):
   104	        sys.exit(f"fetch failed: {fr.status}")
   105	    # theta<=65: the 2015 rocking profile gives this field only ~390 s
   106	    # contiguous inside 40 deg, but seven >=1300 s stretches inside 65 deg —
   107	    # still comfortably within the usable LAT FoV (the sigma_sys calibration
   108	    # sample itself contains detected bursts at theta>75 deg)
   109	    t0 = find_observable_t0(Path(fr.ft2), RA, DEC, duration_s=1300.0,
   110	                            max_theta_deg=65.0)
   111	    if t0 is None:
   112	        sys.exit("field never in FoV during the fetched day — widen the fetch")
   113	    print(f"[observability] T0 anchored at MET {t0:.0f} "
   114	          f"({(t0 - DAY_MET)/3600.0:.2f} h into the day)", flush=True)
   115	    prep = prep_grb(WD, NAME, RA, DEC, t0,
   116	                    ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
   117	    print(f"[prep] {json.dumps(prep)}", flush=True)
   118	    if prep["status"] != "ok":
   119	        sys.exit(1)
   120	    rep = run_search(WD, RA, DEC, t0, name=NAME, channel="grb")
   121	    write_report(rep, WD / "rubinlat_report")
   122	    lk = rep.likelihood
   123	    ts0, ul = lk["ts"], lk["upper_limit"]
   124	    print(f"[empty] TS={ts0:.2f}, UL95={ul}, fit_status={lk['fit_status']}, "
   125	          f"ul_status={lk['ul_status']}", flush=True)
   126	    # machine-checked: non-detection, converged fit with NO nuisance at a
   127	    # bound, UL from the predeclared estimator with valid diagnostics
   128	    fq = lk.get("fit_quality") or {}
   129	    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
   130	    bad_errs = fq.get("bad_errors", ["quality_missing"])
   131	    ok_empty = (not lk["detected"] and ul is not None
   132	                and lk["fit_status"] == 0 and bad_bounds == []
   133	                and bad_errs == [] and fq.get("covariance_available", False)
   134	                and lk["ul_status"] == "ok")
   135	
   136	    # ---- (b) inject at 3x UL -------------------------------------------------
   137	    ok_inj, ts_inj, n_inj, fst_inj, fq_inj = False, None, 0, None, {}
   138	    if ok_empty:
   139	        WD_INJ.mkdir(parents=True, exist_ok=True)
   140	        sim_xml = WD_INJ / "sim_model.xml"
   141	        # The UL is now computed with Gamma FIXED at ul_reference_index=2.0
   142	        # (rubinlat_search), which is exactly the simulated spectrum below —
   143	        # so "3x UL" compares like with like (codex r3 F7).
   144	        assert abs(lk["ul_reference_index"] - 2.0) < 1e-9, "UL/sim index mismatch"
   145	        # gtobssim flux unit is m^-2 s^-1 (ph): 3x UL [cm^-2 s^-1] * 1e4
   146	        sim_xml.write_text(SIM_XML.format(flux_m2=3.0 * ul * 1e4, ra=RA, dec=DEC))
   147	        (WD_INJ / "srclist.txt").write_text("INJECTED\n")
   148	        run_gt("gtobssim", infile=str(sim_xml), srclist=str(WD_INJ / "srclist.txt"),
   149	               scfile=str(WD / "ft2.fits"), evroot=str(WD_INJ / "sim"),
   150	               simtime=1300.0, tstart=t0 - 300.0, use_ac="no",
   151	               irfs="P8R3_SOURCE_V3", seed=20260731)
   152	        sim_ft1 = sorted(WD_INJ.glob("sim_events_*.fits"))[0]
   153	        for f in ("ft2.fits", "ltcube.fits", "model.xml", "model_nogrb.xml",
   154	                  "prep_meta.json"):
   155	            shutil.copy(WD / f, WD_INJ / f)
   156	        mkt = merge_and_select(WD / "selected.fits", sim_ft1, WD_INJ,
   157	                               WD_INJ / "ft2.fits", RA, DEC, 12.0, t0)
   158	        from prep import n_events
   159	        n_inj = n_events(mkt) - n_events(WD / "gtmktime.fits")
   160	        print(f"[inject] {n_inj} simulated events survive the full formal "
   161	              f"selection", flush=True)
   162	        shutil.copy(mkt, WD_INJ / "ft1.fits")
   163	        shutil.copy(mkt, WD_INJ / "diffrsp.fits")
   164	        run_gt("gtdiffrsp", evfile=str(WD_INJ / "diffrsp.fits"),
   165	               scfile=str(WD_INJ / "ft2.fits"),
   166	               srcmdl=str(WD_INJ / "model.xml"), irfs="P8R3_SOURCE_V3")
   167	        run_gt("gtexpmap", evfile=str(WD_INJ / "diffrsp.fits"),
   168	               scfile=str(WD_INJ / "ft2.fits"), expcube=str(WD_INJ / "ltcube.fits"),
   169	               outfile=str(WD_INJ / "expmap.fits"), irfs="P8R3_SOURCE_V3",
   170	               srcrad=22, nlong=120, nlat=120, nenergies=20)
   171	        rep_inj = run_search(WD_INJ, RA, DEC, t0, name=NAME, channel="grb")
   172	        write_report(rep_inj, WD_INJ / "rubinlat_report")
   173	        ts_inj = rep_inj.likelihood["ts"]
   174	        fst_inj = rep_inj.likelihood["fit_status"]
   175	        fq_inj = rep_inj.likelihood.get("fit_quality") or {}
   176	        ok_inj = (ts_inj >= 25.0 and fst_inj == 0
   177	                  and fq_inj.get("nuisance_at_bound", ["missing"]) == []
   178	                  and fq_inj.get("bad_errors", ["missing"]) == []
   179	                  and fq_inj.get("covariance_available", False))
   180	        print(f"[inject] TS={ts_inj:.2f}, fit_status={fst_inj}", flush=True)
   181	
   182	    gate = "PASS" if (ok_empty and ok_inj) else "FAIL"
   183	    print(f"\nREGRESSION GATE (empty UL + 3xUL recovery TS>=25): {gate}"
   184	          f"  [TS_empty={ts0:.2f}, UL={ul}, TS_inj={ts_inj}, n_inj={n_inj}]",
   185	          flush=True)
   186	    (WD / "gate.json").write_text(json.dumps(
   187	        dict(gate=gate, ts_empty=ts0, ul95=ul,
   188	             ul_method=lk["ul_method"], ul_status=lk["ul_status"],
   189	             fit_status_empty=lk["fit_status"],
   190	             ts_injected=ts_inj, n_injected_analyzed=n_inj,
   191	             fit_status_injected=fst_inj, inj_flux_factor=3.0,
   192	             fit_quality_empty=fq, fit_quality_injected=fq_inj,
   193	             ul_diagnostics=lk.get("ul_diagnostics"),
   194	             ul_reference_index=lk.get("ul_reference_index"),
   195	             sim_index=2.0,
   196	             seed=dict(ra=RA, dec=DEC, nearest_4fgl_deg=4.375))))
   197	    sys.exit(0 if gate == "PASS" else 1)
   198	
   199	
   200	if __name__ == "__main__":
   201	    main()

exec
/bin/zsh -lc 'nl -ba engine/regress_grb090902b.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — GRB 090902B, END-TO-END from a fresh SSC fetch.
     2	
     3	Unlike the 2026-07-21 demo (which reused cached stage2 products), this run
     4	consumes only what engine/fetch.py downloaded from the LAT Data Server, proving
     5	the full Layer-2+3+4 chain:  fetch -> prep_grb -> run_search.
     6	
     7	Gates (PROJECT_BRIEF §9 M1b):  TS >= 1000  AND  refined position within 0.1 deg
     8	of the Swift-XRT Enhanced position (264.93904, 27.32397; err 2").
     9	(Cached-products run 2026-07-21 gave TS = 3129.9.)
    10	"""
    11	import json
    12	import math
    13	import sys
    14	from pathlib import Path
    15	
    16	ENGINE = Path(__file__).resolve().parent
    17	sys.path.insert(0, str(ENGINE))
    18	
    19	from fetch import mjd_to_met  # noqa: F401  (module import also validates it)
    20	from prep import prep_grb
    21	from rubinlat_search import fermi_env, run_search, write_report
    22	
    23	RA, DEC = 264.95, 27.33
    24	T0_MET = 273582310.32
    25	XRT_RA, XRT_DEC = 264.93904, 27.32397    # Swift-XRT Enhanced (2" error)
    26	FETCH = ENGINE.parent / "data" / "fetch" / "GRB090902B_fresh"
    27	WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r4"   # clean rerun dir (audit run 3)
    28	
    29	
    30	def main():
    31	    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    32	    prep = prep_grb(WD, "GRB090902B", RA, DEC, T0_MET,
    33	                    ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits")
    34	    print("prep:", json.dumps(prep))
    35	    if prep["status"] != "ok":
    36	        sys.exit(f"PREP FAILED: {prep}")
    37	    rep = run_search(WD, RA, DEC, T0_MET, name="GRB090902B", channel="grb")
    38	    p = write_report(rep, WD / "rubinlat_report")
    39	    print(p.read_text())
    40	    ts = rep.likelihood["ts"]
    41	    d_xrt = None
    42	    if rep.refined and "best_ra" in rep.refined:
    43	        from astropy.coordinates import SkyCoord
    44	        import astropy.units as u
    45	        d_xrt = float(SkyCoord(rep.refined["best_ra"] * u.deg,
    46	                               rep.refined["best_dec"] * u.deg).separation(
    47	            SkyCoord(XRT_RA * u.deg, XRT_DEC * u.deg)).deg)
    48	    fst = rep.likelihood["fit_status"]
    49	    fq = rep.likelihood.get("fit_quality") or {}
    50	    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
    51	    bad_errs = fq.get("bad_errors", ["quality_missing"])
    52	    cov_ok = fq.get("covariance_available", False)
    53	    ok_ts = ts >= 1000.0
    54	    ok_pos = d_xrt is not None and d_xrt <= 0.1
    55	    ok_fit = (fst == 0 and bad_bounds == [] and bad_errs == [] and cov_ok)
    56	    gate = "PASS" if (ok_ts and ok_pos and ok_fit) else "FAIL"
    57	    print(f"\nREGRESSION GATE (TS>=1000 AND refined-XRT<=0.1deg AND "
    58	          f"fit_status==0 AND no nuisance at bound): {gate}  [TS={ts:.1f}, "
    59	          f"d_xrt={d_xrt if d_xrt is None else round(d_xrt, 4)} deg, "
    60	          f"fit_status={fst}]")
    61	    (WD / "gate.json").write_text(json.dumps(
    62	        dict(gate=gate, ts=ts, ts_threshold=1000.0, fit_status=fst,
    63	             d_refined_xrt_deg=d_xrt, pos_threshold_deg=0.1,
    64	             refined=rep.refined, fit_quality=fq,
    65	             sigma_sys_deg=rep.sigma_sys_deg, r90_total_deg=rep.r90_total_deg,
    66	             source="fresh_ssc_fetch")))
    67	    sys.exit(0 if gate == "PASS" else 1)
    68	
    69	
    70	if __name__ == "__main__":
    71	    main()

exec
/bin/zsh -lc 'nl -ba engine/regress_sn2017egm.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — SN 2017egm, --channel sn path (binned, long window).
     2	
     3	Window W2 = the A&A 709, A229 (2026) Bayesian block, MJD 57939-58051, seeded
     4	at the SN optical position. Spec + provenance: notes/sn2017egm_regression_target.md.
     5	
     6	Run 2 (post codex M1b run-1) gate design:
     7	  * The GATED run uses PROFILE_SN_R3 exactly as the end-to-end CLI does
     8	    (codex finding: run-1 gated a special configuration the CLI never runs).
     9	  * A second, informational run applies the disclosed paper-recipe override
    10	    (REGRESSION_OVERRIDES['SN2017egm_W2_paper_recipe']) as a cross-check
    11	    against the reference analysis.
    12	  * Gamma gate FAILS CLOSED: a passing TS requires a finite fitted index in
    13	    [1.7, 2.6] unconditionally, and optimizer status 0 (codex finding: the
    14	    run-1 gate defaulted ok_idx=True and never checked convergence).
    15	  * TS gate [20, 40] per the documented single-component tolerance; Gamma
    16	    bound per PROJECT_BRIEF §9 (2.6, stricter than the notes' 2.7).
    17	"""
    18	import json
    19	import sys
    20	from pathlib import Path
    21	
    22	ENGINE = Path(__file__).resolve().parent
    23	sys.path.insert(0, str(ENGINE))
    24	
    25	from fetch import mjd_to_met
    26	from prep import prep_sn
    27	from profiles import PROFILE_SN_R3, REGRESSION_OVERRIDES
    28	from rubinlat_search import fermi_env, run_search, write_report
    29	
    30	RA, DEC = 154.773, 46.453          # SN optical position (Table 1); MJDs are UTC
    31	MET1, MET2 = mjd_to_met(57939.0), mjd_to_met(58051.0)
    32	T0_MET = mjd_to_met(57896.0)
    33	FETCH = ENGINE.parent / "data" / "fetch" / "SN2017egm_W2_v2"  # 5-s-complete refetch
    34	WD = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r4"          # gated: CLI profile
    35	WD_PAPER = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r4_paper"  # informational
    36	
    37	
    38	def one_run(wd, overrides, label):
    39	    p = dict(PROFILE_SN_R3)
    40	    p.update(overrides)
    41	    prep = prep_sn(wd, "SN2017egm", RA, DEC, MET1, MET2,
    42	                   ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits",
    43	                   select_rad=p["select_radius_deg"], zmax=p["zmax_deg"],
    44	                   edisp_bins=p["edisp_bins"], gal_norm=p["gal_norm"],
    45	                   free_radius=p["free_radius_deg"],
    46	                   free_sources=p["free_sources"])
    47	    print(f"[{label}] prep: {json.dumps(prep)}", flush=True)
    48	    if prep["status"] != "ok":
    49	        sys.exit(f"[{label}] PREP FAILED: {prep}")
    50	    rep = run_search(wd, RA, DEC, T0_MET, name="SN2017egm", channel="sn")
    51	    write_report(rep, wd / "rubinlat_report")
    52	    lk = rep.likelihood
    53	    print(f"[{label}] TS={lk['ts']:.2f} index={lk['index']} "
    54	          f"fit_status={lk['fit_status']}", flush=True)
    55	    return lk
    56	
    57	
    58	def main():
    59	    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    60	    lk = one_run(WD, {}, "gate:CLI-profile")
    61	    lk_paper = one_run(WD_PAPER,
    62	                       REGRESSION_OVERRIDES["SN2017egm_W2_paper_recipe"],
    63	                       "info:paper-recipe")
    64	
    65	    ts, idx, fst = lk["ts"], lk["index"], lk["fit_status"]
    66	    fq = lk.get("fit_quality") or {}
    67	    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
    68	    bad_errs = fq.get("bad_errors", ["quality_missing"])
    69	    cov_ok = fq.get("covariance_available", False)
    70	    ok_ts = 20.0 <= ts <= 40.0
    71	    ok_idx = idx is not None and 1.7 <= -idx <= 2.6   # fail-closed: finite + in range
    72	    ok_fit = (fst == 0 and bad_bounds == [] and bad_errs == [] and cov_ok)
    73	    gate = "PASS" if (ok_ts and ok_idx and ok_fit) else "FAIL"
    74	    print(f"\nREGRESSION GATE (TS in [20,40] AND finite Gamma in [1.7,2.6] "
    75	          f"AND fit_status==0 AND no nuisance at bound): {gate}  "
    76	          f"[TS={ts:.1f}, index={idx}, fit_status={fst}, "
    77	          f"at_bound={bad_bounds}]", flush=True)
    78	    (WD / "gate.json").write_text(json.dumps(dict(
    79	        gate=gate, ts=ts, index=idx, fit_status=fst, fit_quality=fq,
    80	        ts_range=[20, 40], gamma_range=[1.7, 2.6],
    81	        window_mjd=[57939, 58051],
    82	        profile=PROFILE_SN_R3["release"], profile_overrides={},
    83	        paper_recipe_crosscheck=dict(
    84	            ts=lk_paper["ts"], index=lk_paper["index"],
    85	            fit_status=lk_paper["fit_status"],
    86	            overrides=REGRESSION_OVERRIDES["SN2017egm_W2_paper_recipe"]))))
    87	    sys.exit(0 if gate == "PASS" else 1)
    88	
    89	
    90	if __name__ == "__main__":
    91	    main()

codex
The primary implementation pass is complete. The thresholds themselves remain hard-coded at the original values; the next checks are the new shared-profile/native-catalog paths and the exact fit/UL/injection state transitions, where a superficially passing JSON could still be fail-open.
exec
/bin/zsh -lc 'nl -ba engine/profiles.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat analysis profiles — THE single source of configuration truth.
     2	
     3	Both the end-to-end CLI (rubinlat_run.py) and every regression driver consume
     4	these dicts; neither may restate analysis parameters inline (codex M1b run-1
     5	finding: the SN gate validated a configuration the CLI never ran).
     6	
     7	Versioning: bump the release tag when any value changes; the audit MANIFEST
     8	hashes this file, which pins every profile parameter.
     9	
    10	UL estimator (predeclared, immutable per release): Bayesian 95% CL via
    11	IntegralUpperLimit.calc_int (Helene 1983) — the convention of the SN reference
    12	paper (A&A 709 A229) and of notes/sn2017egm_regression_target.md. There is NO
    13	fallback estimator: if calc_int fails, the pipeline reports ul=None with
    14	ul_status="failed" and any gate requiring a UL fails closed.
    15	(Disclosure: run-1 used the profile-likelihood UpperLimits first, switched
    16	after the injection fixture exposed its under-coverage at the zero-count
    17	floor; see audits/M1b_engine/run2/KNOWN_LIMITS.md.)
    18	"""
    19	
    20	PROFILE_GRB_R3 = dict(
    21	    release="GRB-r3",
    22	    channel="grb",
    23	    # window & selection
    24	    tstart_rel_s=-300.0, tstop_rel_s=1000.0, select_radius_deg=12.0,
    25	    emin_mev=100.0, emax_mev=1e5, zmax_deg=105.0,
    26	    evclass=128, evtype=3, irf="P8R3_SOURCE_V3",
    27	    mktime_filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes",
    28	    # model: diffuse + target only (validated stage2 convention for short
    29	    # windows; field sources contribute negligibly in 1300 s).
    30	    # Diffuse norms FROZEN at nominal 1.0: a ~1300 s window has no leverage
    31	    # to fit them and leaving them free drives the isotropic norm into its
    32	    # lower bound (codex M1b run-2: bound-stuck nuisance in all three
    33	    # short-window fits). Freezing at nominal is the standard short-window
    34	    # convention (gtburst). Target power-law index FREE (as in the validated
    35	    # stage2 chain), so detections report a fitted Gamma for sigma_sys.
    36	    field_sources=False,
    37	    gal_norm=1.0, iso_norm=1.0,
    38	    target_index_free=True,
    39	    # detection / refinement
    40	    detection_ts=25.0,
    41	    tsmap_half_deg=0.5, tsmap_binsz_deg=0.02,
    42	    # fit quality: no free parameter may sit within this fraction of its
    43	    # bound range from a bound (target normalization exempt on the UL path)
    44	    bound_tol_frac=1e-3,
    45	    # UL estimator (see module docstring)
    46	    ul_method="bayesian_calc_int_95",
    47	    # sigma_sys covariates: from gtsrcprob photons with P > this threshold;
    48	    # if srcprob fails, sigma_sys is OMITTED (never proxy covariates)
    49	    srcprob_min=0.90,
    50	)
    51	
    52	PROFILE_SN_R3 = dict(
    53	    release="SN-r3",
    54	    channel="sn",
    55	    select_radius_deg=15.0, emin_mev=100.0, emax_mev=1e5, zmax_deg=100.0,
    56	    evclass=128, evtype=3, irf="P8R3_SOURCE_V3",
    57	    mktime_filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="no",
    58	    npix=200, binsz_deg=0.05, enumbins=24, proj="STG",
    59	    edisp_bins=-2,
    60	    fgl_radius_deg=15.0, fgl_exact_shapes=True, fgl_exclude_radius_deg=0.1,
    61	    # general profile: Gal + iso norms free, field-source norms free < 3 deg
    62	    gal_norm=None, free_radius_deg=3.0, free_sources=(),
    63	    detection_ts=25.0,
    64	    # 2-dof TS convention: index freed whenever frozen-Gamma fit gives TS>=10
    65	    free_index_refit_ts=10.0,
    66	    bound_tol_frac=1e-3,
    67	    ul_method="bayesian_calc_int_95",
    68	    monitor_days=365.0,
    69	)
    70	
    71	# Per-target overrides used by regression fixtures ONLY, each with a rationale.
    72	# A regression that applies one must gate with the override DISCLOSED in its
    73	# gate.json (field "profile_overrides").
    74	REGRESSION_OVERRIDES = {
    75	    # SN 2017egm W2: the reference paper's exact spectral-window recipe
    76	    # (A&A 709 A229 Sect. 3.3): Gal norm frozen at their 20-month value,
    77	    # iso free, only the ROI's brightest source free.
    78	    "SN2017egm_W2_paper_recipe": dict(
    79	        gal_norm=0.89, free_radius_deg=0.0,
    80	        free_sources=("4FGL J1015.0+4926",)),
    81	}

exec
/bin/zsh -lc 'nl -ba engine/fgl_xml.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""4FGL-DR4 -> model XML with NATIVE spectral shapes.
     2	
     3	Replaces the vendored add_4fgl.py PowerLaw-only simplifier for the SN (long
     4	window) channel: over a 112-day integration the curvature of bright field
     5	sources is not negligible (codex M1b run-1 finding: 44 of the SN2017egm field
     6	sources are LogParabola, including the free source 4FGL J1015.0+4926).
     7	
     8	Shapes written (per the DR4 SpectrumType column):
     9	  PowerLaw             -> PowerLaw       (PL_Flux_Density, PL_Index, Pivot)
    10	  LogParabola          -> LogParabola    (LP_Flux_Density, LP_Index, LP_beta)
    11	  PLSuperExpCutoff4    -> PLSuperExpCutoff4 (PLEC_Flux_Density, PLEC_IndexS,
    12	                                          PLEC_ExpfactorS, PLEC_Exp_Index)
    13	Field sources are frozen unless within free_radius or named in free_sources
    14	(only the normalization is ever freed — catalog shapes stay fixed).
    15	"""
    16	from __future__ import annotations
    17	
    18	import numpy as np
    19	from astropy.coordinates import SkyCoord
    20	from astropy.table import Table
    21	import astropy.units as u
    22	
    23	
    24	def _loc(name, ra, dec):
    25	    return f"""    <spatialModel type="SkyDirFunction">
    26	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra:.4f}"/>
    27	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="{dec:.4f}"/>
    28	    </spatialModel>
    29	  </source>"""
    30	
    31	
    32	def _pl(row, fn):
    33	    k, g, piv = float(row["PL_Flux_Density"]), float(row["PL_Index"]), float(row["Pivot_Energy"])
    34	    return f"""    <spectrum type="PowerLaw">
    35	      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{k:.6e}" value="1.0"/>
    36	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="{g:.4f}"/>
    37	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{piv:.4f}"/>
    38	    </spectrum>"""
    39	
    40	
    41	def _lp(row, fn):
    42	    k = float(row["LP_Flux_Density"]); a = float(row["LP_Index"])
    43	    b = float(row["LP_beta"]); piv = float(row["Pivot_Energy"])
    44	    return f"""    <spectrum type="LogParabola">
    45	      <parameter free="{fn}" max="1e4" min="1e-4" name="norm" scale="{k:.6e}" value="1.0"/>
    46	      <parameter free="0" max="6.0" min="0.0" name="alpha" scale="1.0" value="{a:.4f}"/>
    47	      <parameter free="0" max="2.0" min="-1.0" name="beta" scale="1.0" value="{b:.4f}"/>
    48	      <parameter free="0" max="1e6" min="1.0" name="Eb" scale="1.0" value="{piv:.4f}"/>
    49	    </spectrum>"""
    50	
    51	
    52	def _plec4(row, fn):
    53	    k = float(row["PLEC_Flux_Density"]); gs = float(row["PLEC_IndexS"])
    54	    ef = float(row["PLEC_ExpfactorS"]); b = float(row["PLEC_Exp_Index"])
    55	    piv = float(row["Pivot_Energy"])
    56	    return f"""    <spectrum type="PLSuperExpCutoff4">
    57	      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{k:.6e}" value="1.0"/>
    58	      <parameter free="0" max="10.0" min="-10.0" name="IndexS" scale="-1.0" value="{gs:.4f}"/>
    59	      <parameter free="0" max="10.0" min="-10.0" name="ExpfactorS" scale="1.0" value="{ef:.4f}"/>
    60	      <parameter free="0" max="5.0" min="0.0" name="Index2" scale="1.0" value="{b:.4f}"/>
    61	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{piv:.4f}"/>
    62	    </spectrum>"""
    63	
    64	
    65	def build_blocks(catalog_fits: str, ra: float, dec: float, roi_radius: float,
    66	                 free_radius: float = 0.0, exclude_radius: float = 0.0,
    67	                 free_sources: tuple = (), exact_shapes: bool = True):
    68	    """Return (list of <source> XML blocks, counts-by-shape dict)."""
    69	    t = Table.read(catalog_fits, hdu="LAT_Point_Source_Catalog")
    70	    center = SkyCoord(ra * u.deg, dec * u.deg)
    71	    coords = SkyCoord(np.array(t["RAJ2000"]), np.array(t["DEJ2000"]), unit="deg")
    72	    sep = center.separation(coords).deg
    73	    sel = t[sep <= roi_radius]
    74	    dists = sep[sep <= roi_radius]
    75	    blocks, counts = [], {"PowerLaw": 0, "LogParabola": 0, "PLSuperExpCutoff4": 0}
    76	    for row, d in zip(sel, dists):
    77	        if d < exclude_radius:
    78	            continue
    79	        name = str(row["Source_Name"]).strip()
    80	        fn = "1" if (d <= free_radius or name in free_sources) else "0"
    81	        stype = str(row["SpectrumType"]).strip() if exact_shapes else "PowerLaw"
    82	        if stype == "LogParabola" and np.isfinite(row["LP_Flux_Density"]):
    83	            spec, key = _lp(row, fn), "LogParabola"
    84	        elif stype.startswith("PLSuperExpCutoff") and np.isfinite(row["PLEC_Flux_Density"]):
    85	            spec, key = _plec4(row, fn), "PLSuperExpCutoff4"
    86	        else:
    87	            if not (np.isfinite(row["PL_Flux_Density"]) and row["PL_Flux_Density"] > 0):
    88	                continue
    89	            spec, key = _pl(row, fn), "PowerLaw"
    90	        counts[key] += 1
    91	        blocks.append(f'  <source name="{name}" type="PointSource">\n'
    92	                      + spec + "\n"
    93	                      + _loc(name, float(row["RAJ2000"]), float(row["DEJ2000"])))
    94	    return blocks, counts

exec
/bin/zsh -lc "find /Users/salim/anaconda3/envs/threeML/share/fermitools -type f \\( -iname '*xml*' -o -iname '*source*model*' \\) | sed -n '1,120p'; find /Users/salim/Desktop/Projects/LAT_Localization_Systematics/data -maxdepth 1 -type f | sed -n '1,120p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/fitsGen/xml_test_merit.root
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/fitsGen/EvtClassDefs_Test.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/Virgo_region_2.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/anticenter_model_4.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/anticenter_model_3.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/anticenter_model_2.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/Virgo_region.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/anticenter_model.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/RoiCuts.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/Crab_model.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood/anticenter_model_bpl.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTCORETkr1Dir_BDTG200D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTAcdCpfProb_BDT500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTCalTkrProb_v20r9p6_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTAllProb_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTTkrGamProb_BDT500D05.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTPSFTailTkr1Dir_BDTG200D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTCalGamProb_BDT500D05.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTPSFTailTkr1Dir_v20r9p6_BDTG200D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTCalTkrBkProb_v20r9p6_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTAllBkProb_v20r9p6_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTPSFCoreTkr1Dir_BDTG200D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTAcdProb_v20r9p6_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTCORETkrBestDir_BDT200D07NP.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTPSFCoreTkr1Dir_v20r9p6_BDTG200D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTBEP_myBDT.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTCalTkrAllProb_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CalOnlyBEP2Prob_bep2_mce7_BDTG.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTTkrTree1Prob_BDT200D09.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CTAllProb_v20r9p6_BDTG500D07.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/pass8Analysis/xml/Pass8_Analysis_Open.d/weights/WP8CalOnlyProb_BDTG.weights.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/observationSim/xml_files.dat
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/sane/ptsrcModel.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/sane/srcModel.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/sane/srcModel_galprop.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/sane/srcModel_egretdiffuse.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/sane/anticenter_sources.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/microQuasar/mq.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/flux/FluxSvcParams.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/flux/test_sources.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/flux/3EG.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/flux/source_library.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/Likelihood/A1_Sources.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/Likelihood/A1_Srcs_noFuncLib.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/Likelihood/A1_Functions.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/optimizers/BadModel.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/optimizers/FunctionModels.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/3EG_catalog.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/xmlFiles.dat
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/test_sources_v2.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/obsSim_source_library.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/3EG_to_xml.py
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/xmlFiles.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/time_source.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/test_sources.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/3EG_catalog_20-1e6MeV.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim/__pycache__/3EG_to_xml.cpython-39.pyc
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/simpleExternal.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/mySchemaIFile.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/test-error.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/test.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/test-dtd.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/test-bad.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/test-arith.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/simpleDoc.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/xmlBase/myIFile.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/optimizers/outref/outputModels.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v07.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v17.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/xmlBase/outref/myDoc.xml
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/heasarc_fermilgrb.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage1_summary.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior_zenith.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_aggregate.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_sigma_sys_update.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary_reproc.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/heasarc_fermilgrb.tdat
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary_enhanced.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_todo.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_input_validated.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary_zenith.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary_coretail.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary_validated.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_sigma_sys_curve.png
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior_coretail.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_sigma_sys_curve.pdf
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/heasarc_fermilgrb.tdat.gz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/xrt_positions.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_validation_plot.pdf
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage1_preliminary_sigma_sys.png
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage1_preliminary_sigma_sys.pdf
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary_validated_fixed.json
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior_validated.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/lat_xrt_crossmatched.csv
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_validation_plot.png
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/xrt_positions_raw.html
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_sigma_sys_curve_validated.png
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_sigma_sys_curve_validated.pdf
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior_enhanced.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_posterior_reproc.npz
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage3_summary.json

exec
/bin/zsh -lc "rg -n -C 6 'LogParabola|PLSuperExpCutoff4|ExpfactorS|IndexS' /Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/Likelihood 2>/dev/null | sed -n '1,260p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-218-     stop time = 1e4 (MET s)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-219-     template file name = $(GENERICSOURCESDATAPATH)/testTemplate.dat
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-220-     emin = 20 (MeV, this is the default)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-221-     emax = 2e5 (MeV, default)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-222-     lc # (in FITS file) = 0 (default)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-223-     z (redshift) = 0 (default)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:224:     useLogParabola = 0 (default)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-225--->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-226-          <SpectrumClass name="SpectralTransient"
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:227:          params="flux=1e-1, tstart=0., tstop=1e4, templateFile=$(GENERICSOURCESDATAPATH)/testTemplate.dat, emin=20, emax=2e5, lc=0, z=0, useLogParabola=0"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-228-          <celestial_dir ra="193.4" dec="-5.82"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-229-      </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-230-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-231-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-232-   <source name="fits_spectrum">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-233-      <spectrum escale="MeV">

exec
/bin/zsh -lc 'nl -ba engine/diffuse_sensitivity.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""Diffuse-treatment sensitivity for the GRB channel (codex M1b r3 F8).
     2	
     3	Run-3 KNOWN_LIMITS claimed the frozen-vs-free diffuse treatments agreed "to
     4	<1%" for GRB 090902B. That claim was never measured and is wrong. This script
     5	measures it, on the pinned r3 products, for the three candidate treatments,
     6	and archives the result as the justification artifact.
     7	"""
     8	import json
     9	import sys
    10	from pathlib import Path
    11	
    12	ENGINE = Path(__file__).resolve().parent
    13	sys.path.insert(0, str(ENGINE))
    14	from rubinlat_search import fermi_env, _fit_with_status   # noqa: E402
    15	
    16	WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r3"
    17	NAME = "GRB090902B"
    18	
    19	
    20	def run(gal_free: bool, iso_free: bool) -> dict:
    21	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
    22	    obs = UnbinnedObs(str(WD / "diffrsp.fits"), str(WD / "ft2.fits"),
    23	                      expMap=str(WD / "expmap.fits"),
    24	                      expCube=str(WD / "ltcube.fits"), irfs="P8R3_SOURCE_V3")
    25	    like = UnbinnedAnalysis(obs, str(WD / "model.xml"), optimizer="NewMinuit")
    26	    for src, free in (("GalDiffuse", gal_free), ("IsoDiffuse", iso_free)):
    27	        spec = like.model[src].funcs["Spectrum"]
    28	        pname = "Prefactor" if src == "GalDiffuse" else "Normalization"
    29	        spec.getParam(pname).setFree(bool(free))
    30	    rc, q = _fit_with_status(like, target=NAME)
    31	    out = dict(gal_free=gal_free, iso_free=iso_free,
    32	               ts=float(like.Ts(NAME, reoptimize=True)), ret_code=rc,
    33	               nuisance_at_bound=q["nuisance_at_bound"],
    34	               bad_errors=q["bad_errors"])
    35	    for src, pname in (("GalDiffuse", "Prefactor"), ("IsoDiffuse", "Normalization")):
    36	        p = like.model[src].funcs["Spectrum"].getParam(pname)
    37	        out[src] = dict(value=float(p.value()), error=float(p.error()))
    38	    return out
    39	
    40	
    41	if __name__ == "__main__":
    42	    fermi_env(pfiles_dir=WD / "pfiles_sens")
    43	    res = [run(False, False), run(False, True), run(True, True)]
    44	    base = res[0]["ts"]
    45	    for r in res:
    46	        r["ts_rel_diff_vs_both_frozen"] = (r["ts"] - base) / base
    47	        lbl = f"gal_free={r['gal_free']} iso_free={r['iso_free']}"
    48	        print(f"{lbl:34s} TS={r['ts']:10.4f}  "
    49	              f"({r['ts_rel_diff_vs_both_frozen']:+.2%})  rc={r['ret_code']}  "
    50	              f"at_bound={r['nuisance_at_bound']}")
    51	        print(f"    Gal={r['GalDiffuse']['value']:.4f}+/-{r['GalDiffuse']['error']:.4f}  "
    52	              f"Iso={r['IsoDiffuse']['value']:.4f}+/-{r['IsoDiffuse']['error']:.4f}")
    53	    (ENGINE.parent / "audits" / "M1b_engine" /
    54	     "diffuse_sensitivity_090902B.json").write_text(json.dumps(res, indent=2))
    55	    print("\narchived -> audits/M1b_engine/diffuse_sensitivity_090902B.json")

exec
/bin/zsh -lc 'nl -ba engine/search_at2026wki.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""AT 2026wki / ZTF26abkoycd — seeded LAT search (TNS AstroNote 2026-232).
     2	
     3	Fast red transient, strong orphan-afterglow candidate: discovery MJD 61250.242
     4	(2026-07-29 05:48:58 UT), RA 19:41:08.176 Dec +60:49:17.78 -> (295.2841,
     5	+60.8216), fade 1.1 mag/day (g), g-r=0.21, b=17.7 deg, no catalogued host.
     6	
     7	Orphan-afterglow logic: the burst epoch is UNKNOWN but precedes discovery, so a
     8	prompt +/-1000 s window at discovery would miss it. Strategy:
     9	  (1) fetch T0_disc - 2 d  ->  now - 12 h   (15 deg cone, 0.1-100 GeV)
    10	  (2) photon multiplet scan over the FULL span at the seed (prompt-GRB hunt)
    11	  (3) binned likelihood over the span -> TS + flux or 95% UL
    12	
    13	Note: the sigma_sys calibration is NOT applied — it is calibrated for
    14	short-window GRB localizations, and this is a days-long integration.
    15	"""
    16	import json
    17	import sys
    18	from dataclasses import asdict
    19	from pathlib import Path
    20	
    21	ENGINE = Path(__file__).resolve().parent
    22	sys.path.insert(0, str(ENGINE))
    23	
    24	from fetch import fetch, met_now, mjd_to_met, met_to_mjd
    25	from prep import prep_sn
    26	from rubinlat_search import (fermi_env, seeded_binned_likelihood,
    27	                             triplet_search, theta_off_from_ft2)
    28	
    29	NAME = "AT2026wki"
    30	RA, DEC = 295.28407, 60.82161          # 19:41:08.176 +60:49:17.78
    31	T0_DISC_MJD = 61250.242
    32	MET1 = mjd_to_met(T0_DISC_MJD - 2.0)   # 2 d pre-discovery: plausible burst epochs
    33	MET2 = met_now() - 12 * 3600.0         # public-data latency floor (leap-second-correct)
    34	FETCH = ENGINE.parent / "data" / "fetch" / NAME
    35	WD = ENGINE.parent / "data" / "runs" / NAME
    36	
    37	
    38	def main():
    39	    print(f"[window] MJD {met_to_mjd(MET1):.3f} -> {met_to_mjd(MET2):.3f} "
    40	          f"({(MET2-MET1)/86400.0:.2f} d)", flush=True)
    41	    fr = fetch(NAME, RA, DEC, 15.0, MET1, MET2, FETCH)
    42	    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} chunk(s)", flush=True)
    43	    if fr.status not in ("ok", "cached"):
    44	        sys.exit(f"fetch failed: {fr.status}")
    45	
    46	    fermi_env()
    47	    prep = prep_sn(WD, NAME, RA, DEC, MET1, MET2,
    48	                   ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
    49	    print(f"[prep] {json.dumps(prep)}", flush=True)
    50	    if prep["status"] != "ok":
    51	        sys.exit(1)
    52	
    53	    # (2) multiplet hunt across the whole fetched span, centered mid-window
    54	    mid = 0.5 * (MET1 + MET2)
    55	    trip = triplet_search(WD / "gtmktime.fits", RA, DEC, mid,
    56	                          window_s=0.5 * (MET2 - MET1), radius_deg=1.0)
    57	
    58	    # (3) days-long binned likelihood at the seed
    59	    lk = seeded_binned_likelihood(WD, NAME)
    60	
    61	    out = dict(
    62	        name=NAME, ra=RA, dec=DEC, t0_disc_mjd=T0_DISC_MJD,
    63	        window_mjd=[met_to_mjd(MET1), met_to_mjd(MET2)],
    64	        likelihood=asdict(lk), triplet=asdict(trip),
    65	        astronote="2026-232")
    66	    (WD / "at2026wki_result.json").write_text(json.dumps(out, indent=2))
    67	
    68	    print("\n=== AT 2026wki LAT search ===", flush=True)
    69	    print(f"TS = {lk.ts:.2f}  (detected: {lk.detected})")
    70	    if lk.detected:
    71	        print(f"flux = {lk.flux:.3e} ph/cm2/s, index = {lk.index}")
    72	    else:
    73	        print(f"95% UL = {lk.upper_limit if lk.upper_limit else 'n/a'} ph/cm2/s")
    74	    print(f"multiplet: {trip.n_photons} photons within 1 deg over the span; "
    75	          f"largest 100-s multiplet = {trip.best_multiplet}; "
    76	          f"max E = {trip.max_energy_mev/1000.0:.2f} GeV")
    77	    if trip.photons:
    78	        print("photons (MET, MeV, sep_deg):")
    79	        for t, e, s in trip.photons[:15]:
    80	            print(f"  {t:.1f}  {e:9.1f}  {s:.3f}   (MJD {met_to_mjd(t):.4f})")
    81	
    82	
    83	if __name__ == "__main__":
    84	    main()

exec
/bin/zsh -lc "shasum -a 256 audits/M1b_engine/run4/MANIFEST.md; awk 'length("'$1)==64 && $1 ~ /''^[0-9a-f]+$/ {print $1 "  " $2}'"' audits/M1b_engine/run4/MANIFEST.md | shasum -a 256 -c -" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 3661ms:
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/caldb.indx: OK
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/irf_index.fits: OK
data/fetch/GRB090902B_fresh/ph_0000.fits: OK
data/fetch/GRB090902B_fresh/ft2.fits: OK
data/fetch/GRB090902B_fresh/ph_list.txt: OK
data/fetch/GRB090902B_fresh/fetch_manifest.json: OK
data/fetch/SN2017egm_W2_v2/ph_0000.fits: OK
data/fetch/SN2017egm_W2_v2/ft2.fits: OK
data/fetch/SN2017egm_W2_v2/ph_list.txt: OK
data/fetch/SN2017egm_W2_v2/fetch_manifest.json: OK
data/fetch/EMPTYFIELD2_day/ph_0000.fits: OK
data/fetch/EMPTYFIELD2_day/ft2.fits: OK
data/fetch/EMPTYFIELD2_day/ph_list.txt: OK
data/fetch/EMPTYFIELD2_day/fetch_manifest.json: OK
data/runs/GRB090902B_r4/tsmap_nogrb.fits: OK
data/runs/GRB090902B_r4/gtmktime.fits: OK
data/runs/GRB090902B_r4/model_fitted.xml: OK
data/runs/GRB090902B_r4/ft1.fits: OK
data/runs/GRB090902B_r4/model_nogrb.xml: OK
data/runs/GRB090902B_r4/rubinlat_report/report.json: OK
data/runs/GRB090902B_r4/gate.json: OK
data/runs/GRB090902B_r4/expmap.fits: OK
data/runs/GRB090902B_r4/model.xml: OK
data/runs/GRB090902B_r4/diffrsp.fits: OK
data/runs/GRB090902B_r4/selected.fits: OK
data/runs/GRB090902B_r4/ltcube.fits: OK
data/runs/GRB090902B_r4/prep_meta.json: OK
data/runs/GRB090902B_r4/srcprob.fits: OK
data/runs/GRB090902B_r4/ft2.fits: OK
data/runs/SN2017egm_W2_r4/ccube.fits: OK
data/runs/SN2017egm_W2_r4/gtmktime.fits: OK
data/runs/SN2017egm_W2_r4/model_fitted.xml: OK
data/runs/SN2017egm_W2_r4/rubinlat_report/report.json: OK
data/runs/SN2017egm_W2_r4/gate.json: OK
data/runs/SN2017egm_W2_r4/model.xml: OK
data/runs/SN2017egm_W2_r4/selected.fits: OK
data/runs/SN2017egm_W2_r4/ltcube.fits: OK
data/runs/SN2017egm_W2_r4/prep_meta.json: OK
data/runs/SN2017egm_W2_r4/ft2.fits: OK
data/runs/SN2017egm_W2_r4/bexpmap.fits: OK
data/runs/SN2017egm_W2_r4/srcmaps.fits: OK
data/runs/SN2017egm_W2_r4_paper/ccube.fits: OK
data/runs/SN2017egm_W2_r4_paper/gtmktime.fits: OK
data/runs/SN2017egm_W2_r4_paper/model_fitted.xml: OK
data/runs/SN2017egm_W2_r4_paper/rubinlat_report/report.json: OK
data/runs/SN2017egm_W2_r4_paper/model.xml: OK
data/runs/SN2017egm_W2_r4_paper/selected.fits: OK
data/runs/SN2017egm_W2_r4_paper/ltcube.fits: OK
data/runs/SN2017egm_W2_r4_paper/prep_meta.json: OK
data/runs/SN2017egm_W2_r4_paper/ft2.fits: OK
data/runs/SN2017egm_W2_r4_paper/bexpmap.fits: OK
data/runs/SN2017egm_W2_r4_paper/srcmaps.fits: OK
data/runs/EMPTYFIELD2_r4/gtmktime.fits: OK
data/runs/EMPTYFIELD2_r4/model_fitted.xml: OK
data/runs/EMPTYFIELD2_r4/ft1.fits: OK
data/runs/EMPTYFIELD2_r4/model_nogrb.xml: OK
data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json: OK
data/runs/EMPTYFIELD2_r4/gate.json: OK
data/runs/EMPTYFIELD2_r4/expmap.fits: OK
data/runs/EMPTYFIELD2_r4/model.xml: OK
data/runs/EMPTYFIELD2_r4/diffrsp.fits: OK
data/runs/EMPTYFIELD2_r4/selected.fits: OK
data/runs/EMPTYFIELD2_r4/ltcube.fits: OK
data/runs/EMPTYFIELD2_r4/prep_meta.json: OK
data/runs/EMPTYFIELD2_r4/ft2.fits: OK
data/runs/EMPTYFIELD2_r4_inj/tsmap_nogrb.fits: OK
data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits: OK
data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits: OK
data/runs/EMPTYFIELD2_r4_inj/model_fitted.xml: OK
data/runs/EMPTYFIELD2_r4_inj/ft1.fits: OK
data/runs/EMPTYFIELD2_r4_inj/model_nogrb.xml: OK
data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json: OK
data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits: OK
data/runs/EMPTYFIELD2_r4_inj/expmap.fits: OK
data/runs/EMPTYFIELD2_r4_inj/model.xml: OK
data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits: OK
data/runs/EMPTYFIELD2_r4_inj/selected.fits: OK
data/runs/EMPTYFIELD2_r4_inj/ltcube.fits: OK
data/runs/EMPTYFIELD2_r4_inj/prep_meta.json: OK
data/runs/EMPTYFIELD2_r4_inj/srcprob.fits: OK
data/runs/EMPTYFIELD2_r4_inj/sim_model.xml: OK
data/runs/EMPTYFIELD2_r4_inj/ft2.fits: OK
data/runs/GRB090902B_r4/regress.log: OK
data/runs/SN2017egm_W2_r4/regress.log: OK
data/runs/EMPTYFIELD2_r4/regress.log: OK
data/runs/SN2017egm_W2/gate.json: OK
data/runs/SN2017egm_W2/regress_run2_ts19.9.log: OK
data/runs/SN2017egm_W2/gate_run2_ts19.9.json: OK
data/runs/SN2017egm_W2/regress.log: OK
data/runs/EMPTYFIELD/gate.json: OK
data/runs/EMPTYFIELD/regress_run2_profileUL.log: OK
data/runs/EMPTYFIELD/regress.log: OK
data/runs/GRB090902B_fresh/gate.json: OK
data/runs/GRB090902B_fresh/regress2.log: OK
audits/M1b_engine/run4/RERUN.sh: OK

exec
/bin/zsh -lc 'wc -l data/runs/GRB090902B_r4/regress.log data/runs/SN2017egm_W2_r4/regress.log data/runs/EMPTYFIELD2_r4/regress.log data/runs/GRB090902B_r4/rubinlat_report/report.json data/runs/SN2017egm_W2_r4/rubinlat_report/report.json data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
      55 data/runs/GRB090902B_r4/regress.log
     318 data/runs/SN2017egm_W2_r4/regress.log
      80 data/runs/EMPTYFIELD2_r4/regress.log
     322 data/runs/GRB090902B_r4/rubinlat_report/report.json
      85 data/runs/SN2017egm_W2_r4/rubinlat_report/report.json
      71 data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json
      97 data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json
    1028 total

exec
/bin/zsh -lc 'nl -ba data/runs/GRB090902B_r4/regress.log' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/GRB090902B_fresh/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/selected.fits ra=264.95 dec=27.33 rad=12.0 tmin=273582010.32 tmax=273583310.32 emin=100.0 emax=100000.0 zmin=0.0 zmax=105.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
     2	Done.
     3	real 0.18
     4	user 0.10
     5	sys 0.04
     6	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=yes evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
     7	real 0.14
     8	user 0.08
     9	sys 0.03
    10	time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=105.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    11	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits
    12	..........................................!
    13	real 0.49
    14	user 0.31
    15	sys 0.14
    16	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    17	adding source GalDiffuse
    18	adding source IsoDiffuse
    19	Working on...
    20	/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/diffrsp.fits....................!
    21	real 15.02
    22	user 13.19
    23	sys 0.62
    24	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    25	The exposure maps generated by this tool are meant
    26	to be used for *unbinned* likelihood analysis only.
    27	Do not use them for binned analyses.
    28	real 249.28
    29	user 232.00
    30	sys 10.08
    31	prep: {"status": "ok", "n_events": 360, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4", "channel": "grb", "roi": 12.0, "tstart_rel": -300.0, "tstop_rel": 1000.0, "zmax": 105.0, "evclass": 128, "evtype": 3, "irf": "P8R3_SOURCE_V3", "gal_norm": 1.0, "iso_norm": 1.0, "target_index_free": true}
    32	time -p gtsrcprob evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/srcprob.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/model_fitted.xml irfs="P8R3_SOURCE_V3" evtype="INDEF" srclist= chatter=2 clobber=yes debug=no gui=no mode="ql"
    33	real 5.44
    34	user 3.95
    35	sys 0.76
    36	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=264.95 yref=27.33 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
    37	....................!
    38	real 251.99
    39	user 240.09
    40	sys 9.02
    41	WARNING: FITSFixedWarning: 'datfix' made the change 'Set MJD-OBS to 55076.458430 from DATE-OBS.
    42	Set MJD-END to 55076.472252 from DATE-END'. [astropy.wcs.wcs]
    43	# LAT search report
    44	
    45	- Position: RA=264.9500, Dec=27.3300  (channel: grb)
    46	- Seeded likelihood: **TS = 3279.8**, Npred = 335.8
    47	- Detected (TS>=25): **True**
    48	- Flux = 6.175e-05 ph/cm2/s, index = -1.8988692643237854
    49	- Triplet: 149 photons in box, largest multiplet = 113 within 100 s, max E = 21.7 GeV
    50	- Refined position: RA=264.9387, Dec=27.3200 (TSmap max=3280, R90_stat=0.040 deg, offset from seed=0.8')
    51	- sigma_sys = 0.037 deg, R90_total = 0.089 deg
    52	
    53	**Verdict:** LAT DETECTION: TS=3280 (>=25), flux=6.17e-05 ph/cm2/s. Report to team; candidate GeV counterpart.
    54	
    55	REGRESSION GATE (TS>=1000 AND refined-XRT<=0.1deg AND fit_status==0 AND no nuisance at bound): PASS  [TS=3279.8, d_xrt=0.004 deg, fit_status=0]

exec
/bin/zsh -lc "nl -ba data/runs/SN2017egm_W2_r4/regress.log | sed -n '1,170p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/SN2017egm_W2_v2/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/selected.fits ra=154.773 dec=46.453 rad=15.0 tmin=520905605.0 tmax=530582405.0 emin=100.0 emax=100000.0 zmin=0.0 zmax=100.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
     2	Done.
     3	real 1.99
     4	user 1.72
     5	sys 0.12
     6	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=no evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
     7	real 0.56
     8	user 0.45
     9	sys 0.08
    10	time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=100.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    11	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ft2.fits
    12	.....................!
    13	real 312.12
    14	user 300.90
    15	sys 1.49
    16	time -p gtbin evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/gtmktime.fits scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ft2.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ccube.fits algorithm="CCUBE" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile=NONE tbinalg="LIN" tbinfile=NONE nxpix=200 nypix=200 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 rafield="RA" decfield="DEC" proj="STG" hpx_ordering_scheme="RING" hpx_order=3 hpx_ebin=yes hpx_region="" evtable="EVENTS" sctable="SC_DATA" efield="ENERGY" tfield="TIME" chatter=2 clobber=yes debug=no gui=no mode="ql"
    17	This is gtbin version HEAD
    18	real 0.50
    19	user 0.32
    20	sys 0.09
    21	time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
    22	Computing binned exposure map....................!
    23	Using evtype=3 (i.e., FRONT/BACK irfs)
    24	real 51.68
    25	user 50.33
    26	sys 0.44
    27	time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
    28	Generating SourceMap for 4FGL J0851.9+4845 25....................!
    29	Generating SourceMap for 4FGL J0901.4+4542 25....................!
    30	Generating SourceMap for 4FGL J0903.1+4652 25....................!
    31	Generating SourceMap for 4FGL J0903.5+4057 25....................!
    32	Generating SourceMap for 4FGL J0904.6+4238 25....................!
    33	Generating SourceMap for 4FGL J0904.6+5200 25....................!
    34	Generating SourceMap for 4FGL J0906.7+4950 25....................!
    35	Generating SourceMap for 4FGL J0910.0+4257 25....................!
    36	Generating SourceMap for 4FGL J0910.8+3859 25....................!
    37	Generating SourceMap for 4FGL J0912.2+4127 25....................!
    38	Generating SourceMap for 4FGL J0916.7+3856 25....................!
    39	Generating SourceMap for 4FGL J0916.7+5238 25....................!
    40	Generating SourceMap for 4FGL J0920.9+4441 25....................!
    41	Generating SourceMap for 4FGL J0922.6+4454 25....................!
    42	Generating SourceMap for 4FGL J0923.5+3852 25....................!
    43	Generating SourceMap for 4FGL J0923.5+4125 25....................!
    44	Generating SourceMap for 4FGL J0923.5+4210 25....................!
    45	Generating SourceMap for 4FGL J0926.4+5412 25....................!
    46	Generating SourceMap for 4FGL J0928.5+3916 25....................!
    47	Generating SourceMap for 4FGL J0928.5+4048 25....................!
    48	Generating SourceMap for 4FGL J0929.3+5014 25....................!
    49	Generating SourceMap for 4FGL J0929.6+4621 25....................!
    50	Generating SourceMap for 4FGL J0930.5+4951 25....................!
    51	Generating SourceMap for 4FGL J0930.5+5132 25....................!
    52	Generating SourceMap for 4FGL J0930.7+3502 25....................!
    53	Generating SourceMap for 4FGL J0932.1+3634 25....................!
    54	Generating SourceMap for 4FGL J0932.6+5306 25....................!
    55	Generating SourceMap for 4FGL J0934.3+3926 25....................!
    56	Generating SourceMap for 4FGL J0937.1+5008 25....................!
    57	Generating SourceMap for 4FGL J0938.8+5155 25....................!
    58	Generating SourceMap for 4FGL J0941.7+4125 25....................!
    59	Generating SourceMap for 4FGL J0943.6+4207 25....................!
    60	Generating SourceMap for 4FGL J0944.2+5557 25....................!
    61	Generating SourceMap for 4FGL J0944.6+5729 25....................!
    62	Generating SourceMap for 4FGL J0945.2+5200 25....................!
    63	Generating SourceMap for 4FGL J0945.5+4635 25....................!
    64	Generating SourceMap for 4FGL J0945.7+5759 25....................!
    65	Generating SourceMap for 4FGL J0946.0+4735 25....................!
    66	Generating SourceMap for 4FGL J0949.0+4038 25....................!
    67	Generating SourceMap for 4FGL J0949.7+5819 25....................!
    68	Generating SourceMap for 4FGL J0950.2+4553 25....................!
    69	Generating SourceMap for 4FGL J0952.1+3932 25....................!
    70	Generating SourceMap for 4FGL J0954.2+4913 25....................!
    71	Generating SourceMap for 4FGL J0955.1+3551 25....................!
    72	Generating SourceMap for 4FGL J0955.2+4725 25....................!
    73	Generating SourceMap for 4FGL J0956.0+3936 25....................!
    74	Generating SourceMap for 4FGL J0957.6+5523 25....................!
    75	Generating SourceMap for 4FGL J0957.8+3423 25....................!
    76	Generating SourceMap for 4FGL J0958.0+3222 25....................!
    77	Generating SourceMap for 4FGL J0958.0+4728 25....................!
    78	Generating SourceMap for 4FGL J0958.4+5042 25....................!
    79	Generating SourceMap for 4FGL J0959.1+5719 25....................!
    80	Generating SourceMap for 4FGL J0959.6+4606 25....................!
    81	Generating SourceMap for 4FGL J1007.0+3455 25....................!
    82	Generating SourceMap for 4FGL J1007.6+4253 25....................!
    83	Generating SourceMap for 4FGL J1008.1+4706 25....................!
    84	Generating SourceMap for 4FGL J1011.6+3600 25....................!
    85	Generating SourceMap for 4FGL J1012.7+4228 25....................!
    86	Generating SourceMap for 4FGL J1013.7+3444 25....................!
    87	Generating SourceMap for 4FGL J1014.3+4112 25....................!
    88	Generating SourceMap for 4FGL J1014.6+6126 25....................!
    89	Generating SourceMap for 4FGL J1014.7+3210 25....................!
    90	Generating SourceMap for 4FGL J1015.0+4926 25....................!
    91	Generating SourceMap for 4FGL J1015.6+5553 25....................!
    92	Generating SourceMap for 4FGL J1017.3+5204 25....................!
    93	Generating SourceMap for 4FGL J1017.4+5956 25....................!
    94	Generating SourceMap for 4FGL J1018.4+3540 25....................!
    95	Generating SourceMap for 4FGL J1018.8+5913 25....................!
    96	Generating SourceMap for 4FGL J1019.3+5625 25....................!
    97	Generating SourceMap for 4FGL J1021.3+3805 25....................!
    98	Generating SourceMap for 4FGL J1021.9+5123 25....................!
    99	Generating SourceMap for 4FGL J1023.1+3949 25....................!
   100	Generating SourceMap for 4FGL J1030.7+6118 25....................!
   101	Generating SourceMap for 4FGL J1031.3+5053 25....................!
   102	Generating SourceMap for 4FGL J1031.6+6019 25....................!
   103	Generating SourceMap for 4FGL J1032.0+5725 25....................!
   104	Generating SourceMap for 4FGL J1032.6+3737 25....................!
   105	Generating SourceMap for 4FGL J1033.1+4115 25....................!
   106	Generating SourceMap for 4FGL J1033.5+4221 25....................!
   107	Generating SourceMap for 4FGL J1033.7+3708 25....................!
   108	Generating SourceMap for 4FGL J1033.9+6050 25....................!
   109	Generating SourceMap for 4FGL J1035.3+5541 25....................!
   110	Generating SourceMap for 4FGL J1035.6+4409 25....................!
   111	Generating SourceMap for 4FGL J1036.2+5701 25....................!
   112	Drm_Cache::update Measured counts < 0 4FGL J1036.2+5701 23 -6.39849e-16 1.71411e-15
   113	0.664708 0.473753 0.271873 0.125494 0.0532235 0.0173208 0.00599421 0.00154788 0.000455563 9.91128e-05 2.58516e-05 5.29574e-06 1.12227e-06 1.90252e-07 4.17235e-08 8.3777e-09 1.70488e-09 3.1679e-10 5.7378e-11 9.4842e-12 1.31489e-12 1.6181e-13 1.78536e-14 1.71411e-15 
   114	Generating SourceMap for 4FGL J1037.7+5711 25....................!
   115	Generating SourceMap for 4FGL J1038.5+3926 25....................!
   116	Generating SourceMap for 4FGL J1039.2+3258 25....................!
   117	Generating SourceMap for 4FGL J1041.7+3902 25....................!
   118	Generating SourceMap for 4FGL J1043.0+5316 25....................!
   119	Generating SourceMap for 4FGL J1046.0+5448 25....................!
   120	Generating SourceMap for 4FGL J1049.7+5011 25....................!
   121	Generating SourceMap for 4FGL J1051.4+3942 25....................!
   122	Generating SourceMap for 4FGL J1051.6+3253 25....................!
   123	Generating SourceMap for 4FGL J1053.7+4930 25....................!
   124	Generating SourceMap for 4FGL J1054.2+3926 25....................!
   125	Generating SourceMap for 4FGL J1057.2+5510 25....................!
   126	Generating SourceMap for 4FGL J1058.0+4305 25....................!
   127	Generating SourceMap for 4FGL J1058.6+5627 25....................!
   128	Generating SourceMap for 4FGL J1100.3+4020 25....................!
   129	Generating SourceMap for 4FGL J1101.4+4108 25....................!
   130	Generating SourceMap for 4FGL J1101.5+3904 25....................!
   131	Generating SourceMap for 4FGL J1102.6+5251 25....................!
   132	Generating SourceMap for 4FGL J1104.4+3812 25....................!
   133	Generating SourceMap for 4FGL J1104.9+5748 25....................!
   134	Generating SourceMap for 4FGL J1105.8+3944 25....................!
   135	Generating SourceMap for 4FGL J1106.7+3623 25....................!
   136	Generating SourceMap for 4FGL J1109.6+3735 25....................!
   137	Generating SourceMap for 4FGL J1109.8+4406 25....................!
   138	Generating SourceMap for 4FGL J1111.0+3542 25....................!
   139	Generating SourceMap for 4FGL J1111.8+4858 25....................!
   140	Generating SourceMap for 4FGL J1113.9+5523 25....................!
   141	Generating SourceMap for 4FGL J1118.0+5356 25....................!
   142	Generating SourceMap for 4FGL J1120.8+4212 25....................!
   143	Generating SourceMap for 4FGL J1122.2+3926 25....................!
   144	Generating SourceMap for 4FGL J1124.9+4934 25....................!
   145	Generating SourceMap for 4FGL J1125.1+4811 25....................!
   146	Generating SourceMap for 4FGL J1127.4+5648 25....................!
   147	Generating SourceMap for 4FGL J1131.6+4657 25....................!
   148	Generating SourceMap for 4FGL J1133.1+5135 25....................!
   149	Generating SourceMap for 4FGL J1138.4+4857 25....................!
   150	Generating SourceMap for GalDiffuse 25....................!
   151	Generating SourceMap for IsoDiffuse 25....................!
   152	Generating SourceMap for SN2017egm 25....................!
   153	real 373.57
   154	user 362.39
   155	sys 8.77
   156	[gate:CLI-profile] prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "fgl_shape_counts": {"PowerLaw": 75, "LogParabola": 44, "PLSuperExpCutoff4": 1}, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": null, "free_radius": 3.0, "free_sources": []}
   157	Drm_Cache::update Measured counts < 0 4FGL J1036.2+5701 23 -6.39849e-16 1.71411e-15
   158	0.664708 0.473753 0.271873 0.125494 0.0532235 0.0173208 0.00599421 0.00154788 0.000455563 9.91128e-05 2.58516e-05 5.29574e-06 1.12227e-06 1.90252e-07 4.17235e-08 8.3777e-09 1.70488e-09 3.1679e-10 5.7378e-11 9.4842e-12 1.31489e-12 1.6181e-13 1.78536e-14 1.71411e-15 
   159	[gate:CLI-profile] TS=28.87 index=-2.4883545500597686 fit_status=0
   160	time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/SN2017egm_W2_v2/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/selected.fits ra=154.773 dec=46.453 rad=15.0 tmin=520905605.0 tmax=530582405.0 emin=100.0 emax=100000.0 zmin=0.0 zmax=100.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
   161	Done.
   162	real 1.41
   163	user 1.31
   164	sys 0.08
   165	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=no evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
   166	real 0.40
   167	user 0.32
   168	sys 0.06
   169	time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=100.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
   170	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits

exec
/bin/zsh -lc "nl -ba data/runs/SN2017egm_W2_r4/regress.log | sed -n '170,340p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   170	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits
   171	.....................!
   172	real 230.27
   173	user 228.75
   174	sys 0.61
   175	time -p gtbin evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/gtmktime.fits scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ccube.fits algorithm="CCUBE" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 denergy=0.0 ebinfile=NONE tbinalg="LIN" tstart=0.0 tstop=0.0 dtime=0.0 tbinfile=NONE snratio=0.0 lcemin=0.0 lcemax=0.0 nxpix=200 nypix=200 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 rafield="RA" decfield="DEC" proj="STG" hpx_ordering_scheme="RING" hpx_order=3 hpx_ebin=yes hpx_region="" evtable="EVENTS" sctable="SC_DATA" efield="ENERGY" tfield="TIME" chatter=2 clobber=yes debug=no gui=no mode="ql"
   176	This is gtbin version HEAD
   177	real 0.38
   178	user 0.26
   179	sys 0.06
   180	time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
   181	Computing binned exposure map....................!
   182	Using evtype=3 (i.e., FRONT/BACK irfs)
   183	real 39.59
   184	user 38.91
   185	sys 0.35
   186	time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
   187	Generating SourceMap for 4FGL J0851.9+4845 25....................!
   188	Generating SourceMap for 4FGL J0901.4+4542 25....................!
   189	Generating SourceMap for 4FGL J0903.1+4652 25....................!
   190	Generating SourceMap for 4FGL J0903.5+4057 25....................!
   191	Generating SourceMap for 4FGL J0904.6+4238 25....................!
   192	Generating SourceMap for 4FGL J0904.6+5200 25....................!
   193	Generating SourceMap for 4FGL J0906.7+4950 25....................!
   194	Generating SourceMap for 4FGL J0910.0+4257 25....................!
   195	Generating SourceMap for 4FGL J0910.8+3859 25....................!
   196	Generating SourceMap for 4FGL J0912.2+4127 25....................!
   197	Generating SourceMap for 4FGL J0916.7+3856 25....................!
   198	Generating SourceMap for 4FGL J0916.7+5238 25....................!
   199	Generating SourceMap for 4FGL J0920.9+4441 25....................!
   200	Generating SourceMap for 4FGL J0922.6+4454 25....................!
   201	Generating SourceMap for 4FGL J0923.5+3852 25....................!
   202	Generating SourceMap for 4FGL J0923.5+4125 25....................!
   203	Generating SourceMap for 4FGL J0923.5+4210 25....................!
   204	Generating SourceMap for 4FGL J0926.4+5412 25....................!
   205	Generating SourceMap for 4FGL J0928.5+3916 25....................!
   206	Generating SourceMap for 4FGL J0928.5+4048 25....................!
   207	Generating SourceMap for 4FGL J0929.3+5014 25....................!
   208	Generating SourceMap for 4FGL J0929.6+4621 25....................!
   209	Generating SourceMap for 4FGL J0930.5+4951 25....................!
   210	Generating SourceMap for 4FGL J0930.5+5132 25....................!
   211	Generating SourceMap for 4FGL J0930.7+3502 25....................!
   212	Generating SourceMap for 4FGL J0932.1+3634 25....................!
   213	Generating SourceMap for 4FGL J0932.6+5306 25....................!
   214	Generating SourceMap for 4FGL J0934.3+3926 25....................!
   215	Generating SourceMap for 4FGL J0937.1+5008 25....................!
   216	Generating SourceMap for 4FGL J0938.8+5155 25....................!
   217	Generating SourceMap for 4FGL J0941.7+4125 25....................!
   218	Generating SourceMap for 4FGL J0943.6+4207 25....................!
   219	Generating SourceMap for 4FGL J0944.2+5557 25....................!
   220	Generating SourceMap for 4FGL J0944.6+5729 25....................!
   221	Generating SourceMap for 4FGL J0945.2+5200 25....................!
   222	Generating SourceMap for 4FGL J0945.5+4635 25....................!
   223	Generating SourceMap for 4FGL J0945.7+5759 25....................!
   224	Generating SourceMap for 4FGL J0946.0+4735 25....................!
   225	Generating SourceMap for 4FGL J0949.0+4038 25....................!
   226	Generating SourceMap for 4FGL J0949.7+5819 25....................!
   227	Generating SourceMap for 4FGL J0950.2+4553 25....................!
   228	Generating SourceMap for 4FGL J0952.1+3932 25....................!
   229	Generating SourceMap for 4FGL J0954.2+4913 25....................!
   230	Generating SourceMap for 4FGL J0955.1+3551 25....................!
   231	Generating SourceMap for 4FGL J0955.2+4725 25....................!
   232	Generating SourceMap for 4FGL J0956.0+3936 25....................!
   233	Generating SourceMap for 4FGL J0957.6+5523 25....................!
   234	Generating SourceMap for 4FGL J0957.8+3423 25....................!
   235	Generating SourceMap for 4FGL J0958.0+3222 25....................!
   236	Generating SourceMap for 4FGL J0958.0+4728 25....................!
   237	Generating SourceMap for 4FGL J0958.4+5042 25....................!
   238	Generating SourceMap for 4FGL J0959.1+5719 25....................!
   239	Generating SourceMap for 4FGL J0959.6+4606 25....................!
   240	Generating SourceMap for 4FGL J1007.0+3455 25....................!
   241	Generating SourceMap for 4FGL J1007.6+4253 25....................!
   242	Generating SourceMap for 4FGL J1008.1+4706 25....................!
   243	Generating SourceMap for 4FGL J1011.6+3600 25....................!
   244	Generating SourceMap for 4FGL J1012.7+4228 25....................!
   245	Generating SourceMap for 4FGL J1013.7+3444 25....................!
   246	Generating SourceMap for 4FGL J1014.3+4112 25....................!
   247	Generating SourceMap for 4FGL J1014.6+6126 25....................!
   248	Generating SourceMap for 4FGL J1014.7+3210 25....................!
   249	Generating SourceMap for 4FGL J1015.0+4926 25....................!
   250	Generating SourceMap for 4FGL J1015.6+5553 25....................!
   251	Generating SourceMap for 4FGL J1017.3+5204 25....................!
   252	Generating SourceMap for 4FGL J1017.4+5956 25....................!
   253	Generating SourceMap for 4FGL J1018.4+3540 25....................!
   254	Generating SourceMap for 4FGL J1018.8+5913 25....................!
   255	Generating SourceMap for 4FGL J1019.3+5625 25....................!
   256	Generating SourceMap for 4FGL J1021.3+3805 25....................!
   257	Generating SourceMap for 4FGL J1021.9+5123 25....................!
   258	Generating SourceMap for 4FGL J1023.1+3949 25....................!
   259	Generating SourceMap for 4FGL J1030.7+6118 25....................!
   260	Generating SourceMap for 4FGL J1031.3+5053 25....................!
   261	Generating SourceMap for 4FGL J1031.6+6019 25....................!
   262	Generating SourceMap for 4FGL J1032.0+5725 25....................!
   263	Generating SourceMap for 4FGL J1032.6+3737 25....................!
   264	Generating SourceMap for 4FGL J1033.1+4115 25....................!
   265	Generating SourceMap for 4FGL J1033.5+4221 25....................!
   266	Generating SourceMap for 4FGL J1033.7+3708 25....................!
   267	Generating SourceMap for 4FGL J1033.9+6050 25....................!
   268	Generating SourceMap for 4FGL J1035.3+5541 25....................!
   269	Generating SourceMap for 4FGL J1035.6+4409 25....................!
   270	Generating SourceMap for 4FGL J1036.2+5701 25....................!
   271	Drm_Cache::update Measured counts < 0 4FGL J1036.2+5701 23 -6.39849e-16 1.71411e-15
   272	0.664708 0.473753 0.271873 0.125494 0.0532235 0.0173208 0.00599421 0.00154788 0.000455563 9.91128e-05 2.58516e-05 5.29574e-06 1.12227e-06 1.90252e-07 4.17235e-08 8.3777e-09 1.70488e-09 3.1679e-10 5.7378e-11 9.4842e-12 1.31489e-12 1.6181e-13 1.78536e-14 1.71411e-15 
   273	Generating SourceMap for 4FGL J1037.7+5711 25....................!
   274	Generating SourceMap for 4FGL J1038.5+3926 25....................!
   275	Generating SourceMap for 4FGL J1039.2+3258 25....................!
   276	Generating SourceMap for 4FGL J1041.7+3902 25....................!
   277	Generating SourceMap for 4FGL J1043.0+5316 25....................!
   278	Generating SourceMap for 4FGL J1046.0+5448 25....................!
   279	Generating SourceMap for 4FGL J1049.7+5011 25....................!
   280	Generating SourceMap for 4FGL J1051.4+3942 25....................!
   281	Generating SourceMap for 4FGL J1051.6+3253 25....................!
   282	Generating SourceMap for 4FGL J1053.7+4930 25....................!
   283	Generating SourceMap for 4FGL J1054.2+3926 25....................!
   284	Generating SourceMap for 4FGL J1057.2+5510 25....................!
   285	Generating SourceMap for 4FGL J1058.0+4305 25....................!
   286	Generating SourceMap for 4FGL J1058.6+5627 25....................!
   287	Generating SourceMap for 4FGL J1100.3+4020 25....................!
   288	Generating SourceMap for 4FGL J1101.4+4108 25....................!
   289	Generating SourceMap for 4FGL J1101.5+3904 25....................!
   290	Generating SourceMap for 4FGL J1102.6+5251 25....................!
   291	Generating SourceMap for 4FGL J1104.4+3812 25....................!
   292	Generating SourceMap for 4FGL J1104.9+5748 25....................!
   293	Generating SourceMap for 4FGL J1105.8+3944 25....................!
   294	Generating SourceMap for 4FGL J1106.7+3623 25....................!
   295	Generating SourceMap for 4FGL J1109.6+3735 25....................!
   296	Generating SourceMap for 4FGL J1109.8+4406 25....................!
   297	Generating SourceMap for 4FGL J1111.0+3542 25....................!
   298	Generating SourceMap for 4FGL J1111.8+4858 25....................!
   299	Generating SourceMap for 4FGL J1113.9+5523 25....................!
   300	Generating SourceMap for 4FGL J1118.0+5356 25....................!
   301	Generating SourceMap for 4FGL J1120.8+4212 25....................!
   302	Generating SourceMap for 4FGL J1122.2+3926 25....................!
   303	Generating SourceMap for 4FGL J1124.9+4934 25....................!
   304	Generating SourceMap for 4FGL J1125.1+4811 25....................!
   305	Generating SourceMap for 4FGL J1127.4+5648 25....................!
   306	Generating SourceMap for 4FGL J1131.6+4657 25....................!
   307	Generating SourceMap for 4FGL J1133.1+5135 25....................!
   308	Generating SourceMap for 4FGL J1138.4+4857 25....................!
   309	Generating SourceMap for GalDiffuse 25....................!
   310	Generating SourceMap for IsoDiffuse 25....................!
   311	Generating SourceMap for SN2017egm 25....................!
   312	real 299.11
   313	user 291.34
   314	sys 6.90
   315	[info:paper-recipe] prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "fgl_shape_counts": {"PowerLaw": 75, "LogParabola": 44, "PLSuperExpCutoff4": 1}, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": 0.89, "free_radius": 0.0, "free_sources": ["4FGL J1015.0+4926"]}
   316	[info:paper-recipe] TS=30.05 index=-2.6794649324526887 fit_status=0
   317	
   318	REGRESSION GATE (TS in [20,40] AND finite Gamma in [1.7,2.6] AND fit_status==0 AND no nuisance at bound): PASS  [TS=28.9, index=-2.4883545500597686, fit_status=0, at_bound=[]]

exec
/bin/zsh -lc 'nl -ba data/runs/EMPTYFIELD2_r4/regress.log' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	[fetch] cached
     2	[observability] T0 anchored at MET 454812827 (0.90 h into the day)
     3	time -p gtselect infile=@data/fetch/EMPTYFIELD2_day/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/selected.fits ra=354.0 dec=-11.75 rad=12.0 tmin=454812526.6 tmax=454813826.6 emin=100.0 emax=100000.0 zmin=0.0 zmax=105.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
     4	Done.
     5	real 0.21
     6	user 0.10
     7	sys 0.04
     8	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=yes evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
     9	real 0.14
    10	user 0.08
    11	sys 0.03
    12	time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=105.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    13	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ft2.fits
    14	.......................!
    15	real 0.52
    16	user 0.33
    17	sys 0.14
    18	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    19	adding source GalDiffuse
    20	adding source IsoDiffuse
    21	Working on...
    22	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/diffrsp.fits............!
    23	real 5.42
    24	user 4.53
    25	sys 0.57
    26	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    27	The exposure maps generated by this tool are meant
    28	to be used for *unbinned* likelihood analysis only.
    29	Do not use them for binned analyses.
    30	real 249.45
    31	user 231.65
    32	sys 10.09
    33	[prep] {"status": "ok", "n_events": 12, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4", "channel": "grb", "roi": 12.0, "tstart_rel": -300.0, "tstop_rel": 1000.0, "zmax": 105.0, "evclass": 128, "evtype": 3, "irf": "P8R3_SOURCE_V3", "gal_norm": 1.0, "iso_norm": 1.0, "target_index_free": true}
    34	[empty] TS=-0.00, UL95=9.059368740062083e-07, fit_status=0, ul_status=ok
    35	time -p gtobssim infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/sim_model.xml srclist=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/srclist.txt scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/ft2.fits sctable="SC_DATA" evroot="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/sim" evtable="EVENTS" simtime=1300.0 ltfrac=0.9 tstart=454812526.6 nevents=no maxtime=315500000.0 startdate="2001-01-01 00:00:00" offset=0 rockangle="INDEF" use_ac=no ra=0.0 dec=0.0 radius=20.0 emin=1.0 emax=1000000.0 edisp=yes irfs="P8R3_SOURCE_V3" evtype="none" area=1.0 maxrows=1000000 seed=20260731 chatter=2 clobber=yes debug=no gui=no mode="ql"
    36	added source "INJECTED"
    37	Generating events for a simulation time of 1300 seconds....
    38	Done.
    39	real 0.55
    40	user 0.41
    41	sys 0.07
    42	time -p gtselect infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/selected.fits ra=354.0 dec=-11.75 rad=12.0 tmin=454812526.6 tmax=454813826.6 emin=100.0 emax=100000.0 zmin=0.0 zmax=105.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
    43	Done.
    44	real 0.17
    45	user 0.10
    46	sys 0.04
    47	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=yes evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
    48	real 0.22
    49	user 0.08
    50	sys 0.03
    51	[inject] 11 simulated events survive the full formal selection
    52	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    53	adding source GalDiffuse
    54	adding source IsoDiffuse
    55	Working on...
    56	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits.......................!
    57	real 5.66
    58	user 4.51
    59	sys 0.75
    60	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    61	The exposure maps generated by this tool are meant
    62	to be used for *unbinned* likelihood analysis only.
    63	Do not use them for binned analyses.
    64	real 219.86
    65	user 207.68
    66	sys 9.34
    67	time -p gtsrcprob evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/srcprob.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/model_fitted.xml irfs="P8R3_SOURCE_V3" evtype="INDEF" srclist= chatter=2 clobber=yes debug=no gui=no mode="ql"
    68	real 4.18
    69	user 3.63
    70	sys 0.47
    71	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4_inj/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=354.0 yref=-11.75 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
    72	....................!
    73	real 158.64
    74	user 150.66
    75	sys 6.90
    76	WARNING: FITSFixedWarning: 'datfix' made the change 'Set MJD-OBS to 57174.033838 from DATE-OBS.
    77	Set MJD-END to 57174.048884 from DATE-END'. [astropy.wcs.wcs]
    78	[inject] TS=62.86, fit_status=0
    79	
    80	REGRESSION GATE (empty UL + 3xUL recovery TS>=25): PASS  [TS_empty=-0.00, UL=9.059368740062083e-07, TS_inj=62.86353236564844, n_inj=11]

exec
/bin/zsh -lc 'nl -ba data/runs/EMPTYFIELD2_r4_inj/sim_model.xml; nl -ba data/runs/EMPTYFIELD2_r4/gate.json; nl -ba data/runs/GRB090902B_r4/gate.json; nl -ba data/runs/SN2017egm_W2_r4/gate.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	<source_library title="injection">
     2	  <source name="INJECTED" flux="0.027178106220186248">
     3	    <spectrum escale="MeV">
     4	      <particle name="gamma">
     5	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
     6	      </particle>
     7	      <celestial_dir ra="354.0" dec="-11.75"/>
     8	    </spectrum>
     9	  </source>
    10	</source_library>
     1	{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}     1	{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}     1	{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
exec
/bin/zsh -lc "nl -ba data/runs/GRB090902B_r4/rubinlat_report/report.json | sed -n '1,180p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	{
     2	  "ra_deg": 264.95,
     3	  "dec_deg": 27.33,
     4	  "t0_met": 273582310.32,
     5	  "channel": "grb",
     6	  "theta_off_deg": 50.27490672207855,
     7	  "likelihood": {
     8	    "ts": 3279.785282101896,
     9	    "detected": true,
    10	    "index": -1.8988692643237854,
    11	    "index_err": 0.04614017992266977,
    12	    "flux": 6.174932268220571e-05,
    13	    "flux_err": 3.5534227232384954e-06,
    14	    "upper_limit": null,
    15	    "npred": 335.79713212175074,
    16	    "fit_status": 0,
    17	    "ul_method": null,
    18	    "ul_status": null,
    19	    "fit_quality": {
    20	      "ret_code": 0,
    21	      "free_params": [
    22	        {
    23	          "source": "GRB090902B",
    24	          "param": "Prefactor",
    25	          "value": 7007.993889029016,
    26	          "error": 477.4975553262191,
    27	          "min": 1e-06,
    28	          "max": 1000000.0,
    29	          "at_bound": false,
    30	          "error_ok": true
    31	        },
    32	        {
    33	          "source": "GRB090902B",
    34	          "param": "Index",
    35	          "value": -1.8988692643237854,
    36	          "error": 0.04614017992266977,
    37	          "min": -5.0,
    38	          "max": -1.0,
    39	          "at_bound": false,
    40	          "error_ok": true
    41	        }
    42	      ],
    43	      "nuisance_at_bound": [],
    44	      "bad_errors": [],
    45	      "covariance_available": true,
    46	      "bound_tol_rel": 0.01
    47	    },
    48	    "ul_diagnostics": null,
    49	    "ul_reference_index": 2.0
    50	  },
    51	  "triplet": {
    52	    "n_photons": 149,
    53	    "best_multiplet": 113,
    54	    "max_energy_mev": 21718.44140625,
    55	    "window_s": 259200.0,
    56	    "radius_deg": 1.0,
    57	    "photons": [
    58	      [
    59	        273582313.2153524,
    60	        1278.803466796875,
    61	        0.32094255089759827
    62	      ],
    63	      [
    64	        273582313.3616126,
    65	        286.37176513671875,
    66	        0.8266400098800659
    67	      ],
    68	      [
    69	        273582313.8146132,
    70	        353.3272705078125,
    71	        0.6612195372581482
    72	      ],
    73	      [
    74	        273582317.33140415,
    75	        1026.8638916015625,
    76	        0.1715918630361557
    77	      ],
    78	      [
    79	        273582317.33775467,
    80	        342.15570068359375,
    81	        0.23618362843990326
    82	      ],
    83	      [
    84	        273582318.3521112,
    85	        966.3163452148438,
    86	        0.5591217875480652
    87	      ],
    88	      [
    89	        273582318.3562176,
    90	        880.470947265625,
    91	        0.8813743591308594
    92	      ],
    93	      [
    94	        273582318.5237663,
    95	        106.012939453125,
    96	        0.9707226157188416
    97	      ],
    98	      [
    99	        273582318.7818954,
   100	        701.395751953125,
   101	        0.3789093792438507
   102	      ],
   103	      [
   104	        273582318.880275,
   105	        790.5316162109375,
   106	        0.8740515112876892
   107	      ],
   108	      [
   109	        273582319.1072018,
   110	        288.1552734375,
   111	        0.9660154581069946
   112	      ],
   113	      [
   114	        273582319.1952094,
   115	        1079.7239990234375,
   116	        0.5848900675773621
   117	      ],
   118	      [
   119	        273582319.1998986,
   120	        1777.7930908203125,
   121	        0.5520527362823486
   122	      ],
   123	      [
   124	        273582319.3370791,
   125	        355.4611511230469,
   126	        0.7635325789451599
   127	      ],
   128	      [
   129	        273582319.56915736,
   130	        3055.90478515625,
   131	        0.053729090839624405
   132	      ],
   133	      [
   134	        273582319.8438506,
   135	        975.8104248046875,
   136	        0.4425552785396576
   137	      ],
   138	      [
   139	        273582319.8622345,
   140	        1084.1136474609375,
   141	        0.7383555173873901
   142	      ],
   143	      [
   144	        273582320.02735406,
   145	        897.5556640625,
   146	        0.7189618349075317
   147	      ],
   148	      [
   149	        273582320.1368444,
   150	        545.39892578125,
   151	        0.5612885355949402
   152	      ],
   153	      [
   154	        273582320.16858286,
   155	        3101.113037109375,
   156	        0.26278337836265564
   157	      ],
   158	      [
   159	        273582320.31747115,
   160	        7720.28515625,
   161	        0.05102578550577164
   162	      ],
   163	      [
   164	        273582320.4005081,
   165	        543.0888061523438,
   166	        0.5352968573570251
   167	      ],
   168	      [
   169	        273582320.6427367,
   170	        317.8309326171875,
   171	        0.7175122499465942
   172	      ],
   173	      [
   174	        273582320.7932278,
   175	        1543.269775390625,
   176	        0.7485448718070984
   177	      ],
   178	      [
   179	        273582320.89717656,
   180	        896.5157470703125,

exec
/bin/zsh -lc "nl -ba data/runs/GRB090902B_r4/rubinlat_report/report.json | sed -n '180,360p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   180	        896.5157470703125,
   181	        0.5851766467094421
   182	      ],
   183	      [
   184	        273582320.9607731,
   185	        1282.3970947265625,
   186	        0.15905776619911194
   187	      ],
   188	      [
   189	        273582320.98975354,
   190	        2095.497802734375,
   191	        0.13371357321739197
   192	      ],
   193	      [
   194	        273582321.0703481,
   195	        528.3008422851562,
   196	        0.2399083375930786
   197	      ],
   198	      [
   199	        273582321.34102285,
   200	        229.95468139648438,
   201	        0.40366485714912415
   202	      ],
   203	      [
   204	        273582321.3432373,
   205	        2006.715576171875,
   206	        0.06683976948261261
   207	      ],
   208	      [
   209	        273582321.4294163,
   210	        369.461181640625,
   211	        0.3559865951538086
   212	      ],
   213	      [
   214	        273582321.7330983,
   215	        402.5362548828125,
   216	        0.7972429990768433
   217	      ],
   218	      [
   219	        273582321.9842668,
   220	        11887.04296875,
   221	        0.06751878559589386
   222	      ],
   223	      [
   224	        273582322.1531719,
   225	        1810.031982421875,
   226	        0.10119705647230148
   227	      ],
   228	      [
   229	        273582322.1853658,
   230	        375.80877685546875,
   231	        0.4844267964363098
   232	      ],
   233	      [
   234	        273582322.2396617,
   235	        234.28492736816406,
   236	        0.8802891373634338
   237	      ],
   238	      [
   239	        273582322.5629204,
   240	        295.6791076660156,
   241	        0.8290491104125977
   242	      ],
   243	      [
   244	        273582322.68961614,
   245	        213.4153289794922,
   246	        0.34362417459487915
   247	      ],
   248	      [
   249	        273582322.88172936,
   250	        730.9818725585938,
   251	        0.478350967168808
   252	      ],
   253	      [
   254	        273582323.86693305,
   255	        474.67132568359375,
   256	        0.17521680891513824
   257	      ],
   258	      [
   259	        273582324.1257009,
   260	        291.8758239746094,
   261	        0.7333925366401672
   262	      ],
   263	      [
   264	        273582324.12710744,
   265	        308.00927734375,
   266	        0.8091394901275635
   267	      ],
   268	      [
   269	        273582324.2720632,
   270	        1039.9288330078125,
   271	        0.1624119132757187
   272	      ],
   273	      [
   274	        273582324.47930557,
   275	        14219.3876953125,
   276	        0.09592509269714355
   277	      ],
   278	      [
   279	        273582324.81052613,
   280	        353.1322021484375,
   281	        0.32256731390953064
   282	      ],
   283	      [
   284	        273582324.8314042,
   285	        543.54833984375,
   286	        0.7938699126243591
   287	      ],
   288	      [
   289	        273582325.1772802,
   290	        274.4104309082031,
   291	        0.8043957948684692
   292	      ],
   293	      [
   294	        273582325.21782625,
   295	        1986.3018798828125,
   296	        0.14331687986850739
   297	      ],
   298	      [
   299	        273582325.7104253,
   300	        5187.251953125,
   301	        0.0716162845492363
   302	      ],
   303	      [
   304	        273582325.7736516,
   305	        278.0364074707031,
   306	        0.46815359592437744
   307	      ]
   308	    ]
   309	  },
   310	  "sigma_sys_deg": 0.036810219287872314,
   311	  "r90_total_deg": 0.08854360456745133,
   312	  "verdict": "LAT DETECTION: TS=3280 (>=25), flux=6.17e-05 ph/cm2/s. Report to team; candidate GeV counterpart.",
   313	  "refined": {
   314	    "best_ra": 264.93874453232763,
   315	    "best_dec": 27.31999954904288,
   316	    "ts_max": 3280.220947265625,
   317	    "r90_stat_deg": 0.040000000317318006,
   318	    "r68_stat_deg": 0.0282842713462052,
   319	    "map_half_width_deg": 0.5,
   320	    "r90_at_map_edge": false,
   321	    "offset_from_seed_deg": 0.014142135673094745
   322	  }
   323	}
exec
/bin/zsh -lc 'nl -ba data/runs/SN2017egm_W2_r4/rubinlat_report/report.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	{
     2	  "ra_deg": 154.773,
     3	  "dec_deg": 46.453,
     4	  "t0_met": 517190405.0,
     5	  "channel": "sn",
     6	  "theta_off_deg": null,
     7	  "likelihood": {
     8	    "ts": 28.874819394906808,
     9	    "detected": true,
    10	    "index": -2.4883545500597686,
    11	    "index_err": 0.33927187327271263,
    12	    "flux": 1.700737240720378e-08,
    13	    "flux_err": 8.716815969154344e-09,
    14	    "upper_limit": null,
    15	    "npred": 110.70467229577481,
    16	    "fit_status": 0,
    17	    "ul_method": null,
    18	    "ul_status": null,
    19	    "fit_quality": {
    20	      "ret_code": 0,
    21	      "free_params": [
    22	        {
    23	          "source": "4FGL J1008.1+4706",
    24	          "param": "Prefactor",
    25	          "value": 3.857827642634011,
    26	          "error": 3.3848017690119936,
    27	          "min": 0.0001,
    28	          "max": 10000.0,
    29	          "at_bound": false,
    30	          "error_ok": true
    31	        },
    32	        {
    33	          "source": "GalDiffuse",
    34	          "param": "Prefactor",
    35	          "value": 0.4078194244002814,
    36	          "error": 0.34088967469332054,
    37	          "min": 0.1,
    38	          "max": 10.0,
    39	          "at_bound": false,
    40	          "error_ok": true
    41	        },
    42	        {
    43	          "source": "IsoDiffuse",
    44	          "param": "Normalization",
    45	          "value": 1.553454421390497,
    46	          "error": 0.23102544516824394,
    47	          "min": 0.01,
    48	          "max": 100.0,
    49	          "at_bound": false,
    50	          "error_ok": true
    51	        },
    52	        {
    53	          "source": "SN2017egm",
    54	          "param": "Prefactor",
    55	          "value": 0.8212361733086324,
    56	          "error": 0.23130588664130655,
    57	          "min": 1e-06,
    58	          "max": 1000000.0,
    59	          "at_bound": false,
    60	          "error_ok": true
    61	        },
    62	        {
    63	          "source": "SN2017egm",
    64	          "param": "Index",
    65	          "value": -2.4883545500597686,
    66	          "error": 0.33927187327271263,
    67	          "min": -5.0,
    68	          "max": -1.0,
    69	          "at_bound": false,
    70	          "error_ok": true
    71	        }
    72	      ],
    73	      "nuisance_at_bound": [],
    74	      "bad_errors": [],
    75	      "covariance_available": true,
    76	      "bound_tol_rel": 0.01
    77	    },
    78	    "ul_diagnostics": null,
    79	    "ul_reference_index": null
    80	  },
    81	  "triplet": null,
    82	  "sigma_sys_deg": null,
    83	  "r90_total_deg": null,
    84	  "verdict": "LAT DETECTION: TS=29 (>=25), flux=1.70e-08 ph/cm2/s. Report to team; candidate GeV counterpart.",
    85	  "refined": null
    86	}
exec
/bin/zsh -lc 'nl -ba data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json; nl -ba data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	{
     2	  "ra_deg": 354.0,
     3	  "dec_deg": -11.75,
     4	  "t0_met": 454812826.6,
     5	  "channel": "grb",
     6	  "theta_off_deg": 36.7141087571267,
     7	  "likelihood": {
     8	    "ts": -1.0309520348528167e-07,
     9	    "detected": false,
    10	    "index": -2.0,
    11	    "index_err": 0.0,
    12	    "flux": null,
    13	    "flux_err": null,
    14	    "upper_limit": 9.059368740062083e-07,
    15	    "npred": 9.480933067696763e-06,
    16	    "fit_status": 0,
    17	    "ul_method": "bayesian_calc_int_95",
    18	    "ul_status": "ok",
    19	    "fit_quality": {
    20	      "ret_code": 0,
    21	      "free_params": [
    22	        {
    23	          "source": "EMPTYFIELD2",
    24	          "param": "Prefactor",
    25	          "value": 1.6295519661130654e-06,
    26	          "error": 0.0063090061603211355,
    27	          "min": 1e-06,
    28	          "max": 1000000.0,
    29	          "at_bound": false,
    30	          "error_ok": true
    31	        }
    32	      ],
    33	      "nuisance_at_bound": [],
    34	      "bad_errors": [],
    35	      "covariance_available": true,
    36	      "bound_tol_rel": 0.01
    37	    },
    38	    "ul_diagnostics": {
    39	      "all_frozen": true,
    40	      "ul_frac": 0.95,
    41	      "ul_flux": 9.059368740062083e-07,
    42	      "ul_value": 90.64759756570591,
    43	      "ul_trapz": 93.78427011050876,
    44	      "ul_spl": 90.64759756570591,
    45	      "peak_fitstatus": 0,
    46	      "peak_value": 1.6295519661130654e-06,
    47	      "peak_dvalue": 0.0063090061603211355,
    48	      "peak_loglike": -143.0288276883701,
    49	      "prof_ul_frac1": 0.95,
    50	      "prof_ul_dlogL1": -1.920729410347062,
    51	      "prof_ul_value1": 59.49763242130483,
    52	      "prof_ul_frac2": 0.8999999999999999,
    53	      "prof_ul_dlogL2": -1.3527717270477064,
    54	      "prof_ul_value2": 42.12829657929673,
    55	      "flux_emin": 100,
    56	      "flux_emax": 100000
    57	    },
    58	    "ul_reference_index": 2.0
    59	  },
    60	  "triplet": {
    61	    "n_photons": 0,
    62	    "best_multiplet": 0,
    63	    "max_energy_mev": 0.0,
    64	    "window_s": 259200.0,
    65	    "radius_deg": 1.0,
    66	    "photons": []
    67	  },
    68	  "sigma_sys_deg": null,
    69	  "r90_total_deg": null,
    70	  "verdict": "No LAT detection (TS=-0.0 < 25); 95% UL = 9.06e-07 ph/cm2/s.",
    71	  "refined": null
    72	}     1	{
     2	  "ra_deg": 354.0,
     3	  "dec_deg": -11.75,
     4	  "t0_met": 454812826.6,
     5	  "channel": "grb",
     6	  "theta_off_deg": 36.7141087571267,
     7	  "likelihood": {
     8	    "ts": 62.86353236564844,
     9	    "detected": true,
    10	    "index": -2.1442419780699153,
    11	    "index_err": 0.319287682568894,
    12	    "flux": 2.9880175229094295e-06,
    13	    "flux_err": 1.0235043160506617e-06,
    14	    "upper_limit": null,
    15	    "npred": 11.443482144610755,
    16	    "fit_status": 0,
    17	    "ul_method": null,
    18	    "ul_status": null,
    19	    "fit_quality": {
    20	      "ret_code": 0,
    21	      "free_params": [
    22	        {
    23	          "source": "EMPTYFIELD2",
    24	          "param": "Prefactor",
    25	          "value": 245.12911574581145,
    26	          "error": 113.16493581147733,
    27	          "min": 1e-06,
    28	          "max": 1000000.0,
    29	          "at_bound": false,
    30	          "error_ok": true
    31	        },
    32	        {
    33	          "source": "EMPTYFIELD2",
    34	          "param": "Index",
    35	          "value": -2.1442419780699153,
    36	          "error": 0.319287682568894,
    37	          "min": -5.0,
    38	          "max": -1.0,
    39	          "at_bound": false,
    40	          "error_ok": true
    41	        }
    42	      ],
    43	      "nuisance_at_bound": [],
    44	      "bad_errors": [],
    45	      "covariance_available": true,
    46	      "bound_tol_rel": 0.01
    47	    },
    48	    "ul_diagnostics": null,
    49	    "ul_reference_index": 2.0
    50	  },
    51	  "triplet": {
    52	    "n_photons": 5,
    53	    "best_multiplet": 2,
    54	    "max_energy_mev": 3745.443115234375,
    55	    "window_s": 259200.0,
    56	    "radius_deg": 1.0,
    57	    "photons": [
    58	      [
    59	        454813257.04539615,
    60	        1128.75341796875,
    61	        0.5199026465415955
    62	      ],
    63	      [
    64	        454813381.476099,
    65	        3745.443115234375,
    66	        0.03836311399936676
    67	      ],
    68	      [
    69	        454813395.3064416,
    70	        197.1935272216797,
    71	        0.9711940288543701
    72	      ],
    73	      [
    74	        454813671.8982762,
    75	        330.7824401855469,
    76	        0.280935138463974
    77	      ],
    78	      [
    79	        454813797.3460638,
    80	        741.3270874023438,
    81	        0.4174138009548187
    82	      ]
    83	    ]
    84	  },
    85	  "sigma_sys_deg": 0.11372485011816025,
    86	  "r90_total_deg": 0.3627126661028618,
    87	  "verdict": "LAT DETECTION: TS=63 (>=25), flux=2.99e-06 ph/cm2/s. Report to team; candidate GeV counterpart.",
    88	  "refined": {
    89	    "best_ra": 353.9897878205672,
    90	    "best_dec": -11.699999816979396,
    91	    "ts_max": 63.67722702026367,
    92	    "r90_stat_deg": 0.26832860323125246,
    93	    "r68_stat_deg": 0.1612452697710955,
    94	    "map_half_width_deg": 0.5,
    95	    "r90_at_map_edge": false,
    96	    "offset_from_seed_deg": 0.0509901969567456
    97	  }
    98	}
exec
/bin/zsh -lc "rg --files data/runs audits/M1b_engine | rg 'boundmetric|attempt|r4.*log|log.*r4|errorcheck|first' | sort" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
data/runs/EMPTYFIELD2_r3/regress_boundmetric_v1.log
data/runs/EMPTYFIELD2_r4/regress.log
data/runs/GRB090902B_r3/regress_boundmetric_v1.log
data/runs/GRB090902B_r4/regress.log
data/runs/SN2017egm_W2_r3/regress_boundmetric_v1.log
data/runs/SN2017egm_W2_r4/regress.log

exec
/bin/zsh -lc "find data/runs audits/M1b_engine -type f -iname '*.log' -print | sort" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
data/runs/AT2026wki/search.log
data/runs/EMPTYFIELD/regress.log
data/runs/EMPTYFIELD/regress_run2_profileUL.log
data/runs/EMPTYFIELD2/regress.log
data/runs/EMPTYFIELD2/regress_run1_theta40.log
data/runs/EMPTYFIELD2_r3/regress.log
data/runs/EMPTYFIELD2_r3/regress_boundmetric_v1.log
data/runs/EMPTYFIELD2_r4/regress.log
data/runs/GRB090902B_fresh/regress2.log
data/runs/GRB090902B_r2/regress.log
data/runs/GRB090902B_r3/regress.log
data/runs/GRB090902B_r3/regress_boundmetric_v1.log
data/runs/GRB090902B_r4/regress.log
data/runs/SN2017egm_W2/regress.log
data/runs/SN2017egm_W2/regress_run2_ts19.9.log
data/runs/SN2017egm_W2_r2/regress.log
data/runs/SN2017egm_W2_r3/regress.log
data/runs/SN2017egm_W2_r3/regress_boundmetric_v1.log
data/runs/SN2017egm_W2_r4/regress.log
data/runs/_replay_AT2026qhy/replay.log

exec
/bin/zsh -lc 'nl -ba audits/M1b_engine/run4/RERUN.sh; nl -ba audits/M1b_engine/run4/make_manifest.sh' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	#!/bin/zsh
     2	set -e
     3	cd /Users/salim/Desktop/Projects/RubinLAT
     4	RUN=audits/M1b_engine/run4
     5	MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
     6	codex exec --skip-git-repo-check --sandbox read-only \
     7	  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
     8	  < /dev/null > $RUN/codex_findings.md 2>&1
     1	#!/bin/zsh
     2	# MANIFEST for M1b run4 — full provenance (codex run-1 F1): sources, helper
     3	# modules, diffuse/CALDB/IRF dependencies, pinned fetch inputs, every cached
     4	# chain product, gate artifacts, preserved logs, environment identification.
     5	set -e
     6	cd /Users/salim/Desktop/Projects/RubinLAT
     7	RUN=audits/M1b_engine/run4
     8	PY=/Users/salim/anaconda3/envs/threeML/bin/python
     9	FERMI=/Users/salim/anaconda3/envs/threeML/share/fermitools
    10	LATLOC=/Users/salim/Desktop/Projects/LAT_Localization_Systematics
    11	
    12	{
    13	echo "# M1b run4 — MANIFEST"
    14	echo
    15	echo "Generated: $(date -u '+%Y-%m-%dT%H:%M:%SZ') on $(hostname)"
    16	echo
    17	echo "## Environment"
    18	echo '```'
    19	echo "python: $($PY --version 2>&1)"
    20	echo "exact builds:"
    21	/Users/salim/anaconda3/bin/conda list -p /Users/salim/anaconda3/envs/threeML 2>/dev/null | grep -E "^(fermitools|fermitools-data|astropy|astroquery|numpy|scipy) " || true
    22	/Users/salim/anaconda3/envs/threeML/bin/conda list -p /Users/salim/anaconda3/envs/threeML 2>/dev/null | grep -E "^(fermitools|astropy|astroquery|numpy|scipy) " || \
    23	  $PY -c "
    24	import importlib
    25	for m in ('fermitools','astropy','astroquery','numpy','scipy'):
    26	    try: print(m, getattr(importlib.import_module(m), '__version__', 'installed'))
    27	    except ImportError: print(m, 'MISSING')"
    28	echo "conda env: /Users/salim/anaconda3/envs/threeML"
    29	echo '```'
    30	echo
    31	echo "## Audited sources + bundle docs (SHA256)"
    32	echo '```'
    33	shasum -a 256 engine/*.py
    34	shasum -a 256 $RUN/SPEC.md $RUN/KNOWN_LIMITS.md $RUN/audit_prompt.txt $RUN/make_manifest.sh
    35	echo '```'
    36	echo
    37	echo "## Helper/config dependencies (SHA256)"
    38	echo '```'
    39	shasum -a 256 $LATLOC/lat_sigma_sys/core.py $LATLOC/lat_sigma_sys/__init__.py 2>/dev/null
    40	shasum -a 256 $LATLOC/lat_sigma_sys/data/posterior.npz 2>/dev/null
    41	shasum -a 256 $LATLOC/data/gll_psc_v35.fit
    42	shasum -a 256 notes/sn2017egm_regression_target.md PROJECT_BRIEF.md AUDIT_PROTOCOL.md
    43	echo '```'
    44	echo
    45	echo "## Diffuse / CALDB / IRF dependencies (SHA256)"
    46	echo '```'
    47	shasum -a 256 $FERMI/refdata/fermi/galdiffuse/gll_iem_v07.fits
    48	shasum -a 256 $FERMI/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
    49	shasum -a 256 $FERMI/data/caldb/software/tools/alias_config.fits $FERMI/data/caldb/software/tools/caldb.config 2>/dev/null
    50	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
    51	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
    52	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
    53	shasum -a 256 $FERMI/data/caldb/data/glast/lat/caldb.indx
    54	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/irf_index.fits
    55	echo '```'
    56	echo
    57	echo "## Pinned fetch inputs (SHA256)"
    58	echo '```'
    59	for d in GRB090902B_fresh SN2017egm_W2_v2 EMPTYFIELD2_day; do
    60	  shasum -a 256 data/fetch/$d/ph_*.fits data/fetch/$d/ft2.fits data/fetch/$d/ph_list.txt data/fetch/$d/fetch_manifest.json
    61	done
    62	echo '```'
    63	echo
    64	echo "## Chain products per gated run (SHA256, complete)"
    65	echo '```'
    66	for d in GRB090902B_r4 SN2017egm_W2_r4 SN2017egm_W2_r4_paper EMPTYFIELD2_r4 EMPTYFIELD2_r4_inj; do
    67	  [ -d data/runs/$d ] && find data/runs/$d -type f \( -name "*.fits" -o -name "*.xml" -o -name "*.json" \) -exec shasum -a 256 {} \;
    68	done
    69	echo '```'
    70	echo
    71	echo "## Preserved logs incl. iteration history (SHA256)"
    72	echo '```'
    73	find data/runs/GRB090902B_r4 data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper data/runs/EMPTYFIELD2_r4 -name "*.log" -exec shasum -a 256 {} \; 2>/dev/null
    74	# audit-run-1 era artifacts kept for the disclosed iteration history
    75	find data/runs/SN2017egm_W2 data/runs/EMPTYFIELD data/runs/GRB090902B_fresh -name "*.log" -o -name "gate*.json" 2>/dev/null | xargs shasum -a 256 2>/dev/null
    76	echo '```'
    77	echo
    78	echo "## Gate values (verbatim)"
    79	echo '```json'
    80	for f in data/runs/GRB090902B_r4/gate.json data/runs/SN2017egm_W2_r4/gate.json data/runs/EMPTYFIELD2_r4/gate.json; do
    81	  echo "--- $f"; cat $f; echo
    82	done
    83	echo '```'
    84	echo
    85	echo "## Empty-field seed selection (reproducible)"
    86	echo '```'
    87	echo "grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:"
    88	echo "coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg"
    89	echo "(script inline in session; catalog hash pinned above)"
    90	echo '```'
    91	echo
    92	echo "## RERUN.sh (the audit invocation itself, hashed)"
    93	echo '\`\`\`'
    94	shasum -a 256 $RUN/RERUN.sh
    95	echo '\`\`\`'
    96	echo
    97	echo "## Rerun commands (cwd = repo root; each regenerates its gate.json)"
    98	echo '```'
    99	echo "PY=/Users/salim/anaconda3/envs/threeML/bin/python"
   100	echo "rm -rf data/runs/GRB090902B_r4 && \$PY -u engine/regress_grb090902b.py"
   101	echo "rm -rf data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper && \$PY -u engine/regress_sn2017egm.py"
   102	echo "rm -rf data/runs/EMPTYFIELD2_r4 data/runs/EMPTYFIELD2_r4_inj && \$PY -u engine/regress_emptyfield.py"
   103	echo "(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)"
   104	echo '```'
   105	} > $RUN/MANIFEST.md
   106	echo "MANIFEST written: $RUN/MANIFEST.md ($(wc -l < $RUN/MANIFEST.md) lines)"

exec
/bin/zsh -lc "stat -f '%Sm | %SB | %z | %N' -t '%Y-%m-%dT%H:%M:%S%z' engine/*.py data/runs/GRB090902B_r4/regress.log data/runs/GRB090902B_r4/gate.json data/runs/SN2017egm_W2_r4/regress.log data/runs/SN2017egm_W2_r4/gate.json data/runs/EMPTYFIELD2_r4/regress.log data/runs/EMPTYFIELD2_r4/gate.json data/runs/EMPTYFIELD2_r4_inj/gate.json audits/M1b_engine/run4/MANIFEST.md 2>&1" in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
2026-07-31T13:41:35-0500 | 2026-07-31T13:41:35-0500 | 11266 | engine/connector.py
2026-07-31T22:33:32-0500 | 2026-07-31T22:33:32-0500 | 2652 | engine/diffuse_sensitivity.py
2026-07-31T12:51:57-0500 | 2026-07-31T12:51:57-0500 | 6947 | engine/fetch.py
2026-07-31T12:50:53-0500 | 2026-07-31T12:50:53-0500 | 4765 | engine/fgl_xml.py
2026-07-31T13:41:15-0500 | 2026-07-31T13:41:15-0500 | 11672 | engine/prep.py
2026-07-31T13:39:18-0500 | 2026-07-31T13:39:18-0500 | 3820 | engine/profiles.py
2026-07-31T22:34:33-0500 | 2026-07-31T12:59:04-0500 | 10093 | engine/regress_emptyfield.py
2026-07-31T22:34:33-0500 | 2026-07-31T12:55:48-0500 | 3069 | engine/regress_grb090902b.py
2026-07-31T22:34:33-0500 | 2026-07-31T13:39:21-0500 | 4221 | engine/regress_sn2017egm.py
2026-07-31T13:39:21-0500 | 2026-07-31T13:39:21-0500 | 5433 | engine/rubinlat_run.py
2026-07-31T22:40:22-0500 | 2026-07-31T13:57:32-0500 | 29589 | engine/rubinlat_search.py
2026-07-31T13:41:41-0500 | 2026-07-31T11:58:03-0500 | 3504 | engine/search_at2026wki.py
2026-07-31T22:49:24-0500 | 2026-07-31T22:40:33-0500 | 5505 | data/runs/GRB090902B_r4/regress.log
2026-07-31T22:49:24-0500 | 2026-07-31T22:49:24-0500 | 1019 | data/runs/GRB090902B_r4/gate.json
2026-07-31T23:02:42-0500 | 2026-07-31T22:40:33-0500 | 26287 | data/runs/SN2017egm_W2_r4/regress.log
2026-07-31T23:02:42-0500 | 2026-07-31T23:02:42-0500 | 1419 | data/runs/SN2017egm_W2_r4/gate.json
2026-07-31T22:51:35-0500 | 2026-07-31T22:40:33-0500 | 8401 | data/runs/EMPTYFIELD2_r4/regress.log
2026-07-31T22:51:35-0500 | 2026-07-31T22:51:35-0500 | 1779 | data/runs/EMPTYFIELD2_r4/gate.json
stat: data/runs/EMPTYFIELD2_r4_inj/gate.json: stat: No such file or directory
2026-07-31T23:03:29-0500 | 2026-07-31T23:03:23-0500 | 20066 | audits/M1b_engine/run4/MANIFEST.md

exec
/bin/zsh -lc 'for d in data/runs/GRB090902B_r4/pfiles data/runs/SN2017egm_W2_r4/pfiles data/runs/EMPTYFIELD2_r4/pfiles data/runs/EMPTYFIELD2_r4_inj/pfiles; do [ -d "$d" ] && stat -f '"'%SB %Sm %N' -t '%Y-%m-%dT%H:%M:%S%z' \""'$d" && find "$d" -type f | wc -l; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2026-07-31T22:40:34-0500 2026-07-31T22:45:12-0500 data/runs/GRB090902B_r4/pfiles
      60
2026-07-31T22:40:34-0500 2026-07-31T22:57:37-0500 data/runs/SN2017egm_W2_r4/pfiles
      60
2026-07-31T22:40:34-0500 2026-07-31T22:45:05-0500 data/runs/EMPTYFIELD2_r4/pfiles
      60
2026-07-31T22:48:45-0500 2026-07-31T22:48:56-0500 data/runs/EMPTYFIELD2_r4_inj/pfiles
      60

  ✓ Authenticate run-4 packet and reconstruct prior-finding ledger
  ✓ Audit engine and new fix paths line-by-line
  → Validate gate artifacts, physics metadata, and clean-rerun provenance
  • Resolve scientific legitimacy/open disclosures and issue verdict
exec
/bin/zsh -lc 'nl -ba audits/M1b_engine/diffuse_sensitivity_090902B.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	[
     2	  {
     3	    "gal_free": false,
     4	    "iso_free": false,
     5	    "ts": 3279.785282101896,
     6	    "ret_code": 0,
     7	    "nuisance_at_bound": [],
     8	    "bad_errors": [],
     9	    "GalDiffuse": {
    10	      "value": 1.0,
    11	      "error": 0.0
    12	    },
    13	    "IsoDiffuse": {
    14	      "value": 1.0,
    15	      "error": 0.0
    16	    },
    17	    "ts_rel_diff_vs_both_frozen": 0.0
    18	  },
    19	  {
    20	    "gal_free": false,
    21	    "iso_free": true,
    22	    "ts": 1905.9017460272853,
    23	    "ret_code": 0,
    24	    "nuisance_at_bound": [],
    25	    "bad_errors": [],
    26	    "GalDiffuse": {
    27	      "value": 1.0,
    28	      "error": 0.0
    29	    },
    30	    "IsoDiffuse": {
    31	      "value": 1.5221890634270643,
    32	      "error": 1.0486209263220956
    33	    },
    34	    "ts_rel_diff_vs_both_frozen": -0.4188943537163928
    35	  },
    36	  {
    37	    "gal_free": true,
    38	    "iso_free": true,
    39	    "ts": 1906.1169366474314,
    40	    "ret_code": 0,
    41	    "nuisance_at_bound": [],
    42	    "bad_errors": [],
    43	    "GalDiffuse": {
    44	      "value": 1.743142774538176,
    45	      "error": 0.487043734300992
    46	    },
    47	    "IsoDiffuse": {
    48	      "value": 0.017435498927395376,
    49	      "error": 0.4009571052616025
    50	    },
    51	    "ts_rel_diff_vs_both_frozen": -0.4188287425249162
    52	  }
    53	]
exec
/bin/zsh -lc "shasum -a 256 audits/M1b_engine/diffuse_sensitivity_090902B.json; stat -f '%Sm | %SB | %z | %N' -t '%Y-%m-%dT%H:%M:%S%z' audits/M1b_engine/diffuse_sensitivity_090902B.json data/runs/GRB090902B_r3/model.xml data/runs/GRB090902B_r3/diffrsp.fits" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
dc72181c1155a2d76846a2421b56d426b7a7c20fd9b17ce821b94ef5c7a43490  audits/M1b_engine/diffuse_sensitivity_090902B.json
2026-07-31T22:33:57-0500 | 2026-07-31T22:33:57-0500 | 1095 | audits/M1b_engine/diffuse_sensitivity_090902B.json
2026-07-31T13:57:36-0500 | 2026-07-31T13:43:20-0500 | 1725 | data/runs/GRB090902B_r3/model.xml
2026-07-31T13:43:25-0500 | 2026-07-31T13:43:20-0500 | 69120 | data/runs/GRB090902B_r3/diffrsp.fits

exec
/bin/zsh -lc "nl -ba PROJECT_BRIEF.md | sed -n '105,145p'; nl -ba PROJECT_BRIEF.md | sed -n '225,275p'; nl -ba notes/sn2017egm_regression_target.md | sed -n '1,260p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   105	            ORTHOGONAL FIELDS [N8,N11]:
   106	              lifecycle (per attempt): QUEUED → RUNNING → DONE
   107	              outcome  (per attempt): SUCCESS | NO_EXPOSURE | FAILED
   108	              revision status: ACTIVE | EXHAUSTED (dead-lettered after N failed
   109	                attempts — exhaustion lives at the revision level, distinct from
   110	                any single attempt's FAILED outcome) | SUPERSEDED
   111	              finality (per revision): PROVISIONAL | FINAL (watermark above)
   112	              A report presents the newest unsuperseded revision's (finality,
   113	              latest-attempt outcome, status), with a superseded-revision
   114	              pointer; INCOMPLETE events get an ingest-level notice instead.
   115	            SN channel: standing monitor re-fires windows as T_exp is revised  [F2]
   116	latsearch/  two named, separately validated ANALYSIS PROFILES [F3], each a versioned
   117	            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
   118	            versions, ROI, binning, optimizer, convergence criteria, UL method incl.
   119	            95% CL prescription, Sun/Moon proximity check, nuisance freedom):
   120	              PROFILE_GRB-r1: unbinned, short windows; hybrid localizer
   121	                (finding map → gtfindsrc behind the stability gate)
   122	              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
   123	                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
   124	                later release — r1's simplification is why the M1b TS gate is
   125	                widened  [N10]
   126	            Competing-hypothesis step: refit with nearby 4FGL source(s) freed; a seed
   127	            "detection" must beat the known-source hypothesis  [F3]
   128	            FAIL CLOSED, refined [F10,N3]: FAILED on non-convergence, bad model
   129	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
   130	            normalization resting at its non-negative lower boundary is the EXPECTED
   131	            null outcome and routes to the UL path, not FAILED.
   132	            Multiplet module: statistic PRE-REGISTERED in M2a (audited before code) [F5]
   133	report/     machine-readable JSON (schema-versioned) + HTML/PDF render; every report
   134	            carries: data horizon, input checksums, manifest version, the revision's
   135	            (finality, latest-attempt outcome, status) per §4 [N8,N11],
   136	            supersession pointer, trials context; INCOMPLETE raw messages render
   137	            as message-level ingest notices  [F11,F12]
   138	audit/      codex gate per AUDIT_PROTOCOL v3 (per-run immutable bundles w/
   139	            KNOWN_LIMITS, manifest-bound prompts, rerun scripts, raw outputs)  [F15]
   140	```
   141	
   142	## 5. Identity, time, and schemas [F9]
   143	
   144	- **Times:** Rubin gives MJD(TAI); LAT uses MET(TT)/UTC. `AlertEvent` stores the raw
   145	  TAI MJD *and* derived UTC/MET via one tested conversion module (leap-second aware);
   225	- **M2a — multiplet statistical design** (§7 doc). Exit: audit PASS on a design that
   226	  FREEZES [N6]: the named benchmark positive set (specific GRBs from the validated
   227	  66-burst table), the minimum injection-recovery efficiency with CI at stated
   228	  fluence levels, the held-out-null false-alert acceptance rule (exposure and upper
   229	  bound), and the diagnostic tolerances for the Xing quadruplet.
   230	- **M2b — multiplet implementation.** Exit: FAR curve with CIs from ≥10⁴ matched
   231	  resamples; injection-recovery efficiency meets the M2a-frozen minima; all M2a
   232	  benchmark positives detected; held-out nulls satisfy the M2a-frozen rule; Xing
   233	  quadruplet reproduced within the M2a-frozen diagnostic tolerances.
   234	- **M3 — reports.** Exit: JSON schema-validated; golden HTML/PDF diff tests; golden
   235	  fixtures render **every attempt outcome (SUCCESS/NO_EXPOSURE/FAILED) at both
   236	  finality values, an EXHAUSTED revision, a superseded-revision banner, and a
   237	  message-level INCOMPLETE ingest notice** [N8,N11]; trials ledger shown; one command
   238	  regenerates any report byte-identically from its manifest+hashes.
   239	- **M4 — live ingest (shadow)** [F13,N5]: acceptance thresholds FROZEN at M4 entry
   240	  (before the soak). Exit: ≥7-day soak with ≥100 admitted events (extend the soak
   241	  until the count is met); zero event loss vs broker replay cross-check; consumer
   242	  restart mid-stream loses nothing (offset test); duplicate-event rate < 1%;
   243	  episode logic exercised by **deterministic replay of a recorded re-brightening
   244	  fixture** (not a chance live one); all events persisted locally.
   245	- **M5 — end-to-end shadow** [F13,N1,N5]: SLO thresholds frozen at M5 entry. Exit:
   246	  14-day live soak with ≥20 completed jobs (extend until met) — job fires ≤ 30 min
   247	  after its run conditions become true; FINAL report ≤ 24 h after the finality
   248	  watermark (§4) is reached; kill/restart and 24-h-backlog drills pass;
   249	  **fake-clock accelerated tests exercise the 30–365 d SN scheduling ladder and
   250	  PROVISIONAL→FINAL supersession**, which the live soak cannot reach; a
   251	  queue-overload drill (2× depth cap) exercises the backpressure policy [F14];
   252	  monitoring dashboards + alerting live.
   253	- **M6 — ops handoff** [F13]: Exit: runbook; deployment target chosen and exercised;
   254	  security/retention policy; Eric/Ashley operate one alert end-to-end without us;
   255	  sign-off recorded.
   256	
   257	## 10. Audit-response map (run 1 → v2)
   258	
   259	Run 1: F1→§1,§4 scheduler states · F2→§3 (SN long-horizon monitoring) · F3→§3,§4
   260	profiles + competing-hypothesis, σ_sys restricted · F4→§6 two gates · F5→§7
   261	pre-registration · F6→§2,§7,§9-M2b (quadruplet demoted) · F7→§1,§5 nullable fields ·
   262	F8→§1 (config-discovered endpoints, ORPHAN semantics, local persistence) · F9→§5
   263	identity/time · F10→§4 manifests, fail-closed · F11→§1,§8 immutable snapshots+hashes ·
   264	F12→§9-M1b · F13→§9-M4/M5/M6 quantitative exits · F14→§9-M1a ordering · F15→
   265	AUDIT_PROTOCOL + bundle · F16→§8 env pinning.
   266	Run 2 (v3): F1→§4 dual FT1+FT2 horizons · N1→§4 finality watermark (T_settle=72 h),
   267	§9-M5 SLO anchored to it · N2→§4 logical job IDs + hash-keyed run revisions +
   268	supersession · N3→§4 refined fail-closed (target-at-zero ⇒ UL path) · F9/N4→§5
   269	receipt/source/policy provenance, deterministic episode rule, minimum eligibility +
   270	INCOMPLETE · F14→§9-M1a vertical slice, durable queue, observability · N5→§9-M4/M5
   271	frozen thresholds, minimum counts, deterministic replay + fake-clock tests · N6→§9-M2a
   272	frozen benchmarks/efficiency/null rules · F15/N7→AUDIT_PROTOCOL v3 per-run immutable
   273	bundles + MANIFEST · N8→§4 single state enum, §9-M3 five reportable states ·
   274	N9→AUDIT_PROTOCOL v3 background command · N10→§4 profile release identifiers (r1/r2).
   275	Run 3 (v4): N11→§4 four-identity model (extended to five at v6/v7) with orthogonal
     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
     2	
     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
     5	**A&A 709, A229 (2026)**, arXiv:2605.29909. Received 2025-12-12, accepted 2026-03-07.
     6	Extraction made from the arXiv HTML full text (LaTeXML rendering, generated 2026-05-28). Quotes are verbatim from that HTML; **section numbers are given instead of page numbers** (the HTML rendering carries no journal pagination).
     7	
     8	**Context/earlier-claim source:** Li, Liang, Liao, Lei & Fan, "Evidence for GeV emission of the superluminous supernova SN 2017egm", **Phys. Rev. Lett. 136, 111402 (2026)**, arXiv:2407.05968. (Referred to as "Li et al. (2026)" throughout the A&A paper.)
     9	
    10	**Rendering quirk to be aware of:** in the arXiv HTML, several in-text references read "Fig. 15" (e.g., "as is shown in Fig. 15"); these resolve to the figure whose caption is "Figure 3" (the 15-day light-curve / magnetar-model comparison figure). This is a LaTeXML cross-reference artifact, not a 15th figure.
    11	
    12	---
    13	
    14	## 1. Position and host galaxy
    15	
    16	Table 1 ("Sample of nearby (< 200 Mpc) SLSNe used in this study...", Sect. 2.1) lists for SN 2017egm:
    17	
    18	| Name | Type | RA (deg) | Dec (deg) | Discovery date | z | Distance | Peak Mag (r) | Peak date (MJD) | Fermi-LAT TS |
    19	|---|---|---|---|---|---|---|---|---|---|
    20	| SN 2017egm | I | **154.773** | **46.453** | 2017-05-23 | 0.0307 | 135 Mpc | −20.9 | 57926.4 | 25.7 |
    21	
    22	Host galaxy — verbatim (Sect. 1):
    23	
    24	> "The host galaxy of SN 2017egm (NGC 3191) is a massive, metal-rich spiral galaxy, in contrast with most Type I SLSNe, which are mostly found in metal-poor dwarf galaxies (Nicholl et al., 2017)."
    25	
    26	Discovery — verbatim (Sect. 1):
    27	
    28	> "SN 2017egm was first reported by the Gaia telescope as Gaia17biu on May 23, 2017. At a redshift of z=0.03 (135 Mpc ...), it was the closest type I SLSNe at the time of detection"
    29	
    30	The LAT analyses are run **at the SN optical position** (Table 1 note: "The TS of a putative γ-ray signal was evaluated with a Fermi-LAT analysis at the SN optical position"). The best-fit γ-ray localization (Sect. 3.3) is:
    31	
    32	> "The best localization is at RAJ2000=154.81°, DecJ2000=46.41° (∼0.05° from the optical position; see also Sect. 4) with a 95% error radius of 0.12°."
    33	
    34	(For comparison, Li et al. (2026) quote the SN optical position as RA=154.79°, Dec=46.40° and a γ-ray localization 95% error radius of 0.18° — from the Li et al. arXiv HTML, summarized retrieval; see Sect. 6 below.)
    35	
    36	## 2. Explosion / discovery epoch T0
    37	
    38	The paper anchors T0 to the **discovery date**, MJD 57896 = 2017-05-23. Verbatim (Appendix B):
    39	
    40	> "As in Sects. 3 and 5.2, T0 is set to the discovery time (57896 MJD)."
    41	
    42	Figure 3 caption states (verbatim):
    43	
    44	> "Hereafter the T0 value is taken at the discovery date 23 of March 2017."
    45	
    46	**Note:** "23 of March 2017" is an apparent typo **in the paper itself** (checked against the raw HTML); the discovery date given everywhere else (Table 1, Sect. 1, Appendix B) is 2017-05-23, and MJD 57896 = 2017-05-23. Use **T0 = MJD 57896 (2017-05-23)**.
    47	
    48	Optical r-band peak (Sect. 2.2, verbatim): "Using Gaussian process interpolation we obtained the r band peak epoch of SN 2017egm to be MJD 57926.4±1."
    49	
    50	The paper uses "post-explosion" and "post-discovery" loosely interchangeably; all quoted day offsets ("~50 days", "~120 days", "~130 days") are measured from T0 = MJD 57896. (With that T0, the Bayesian block spans days 43–155; the abstract rounds this to "between 50 and 160 days after explosion".)
    51	
    52	## 3. LAT analysis configuration (Sect. 2.3 unless noted)
    53	
    54	Energy range and event class — verbatim:
    55	
    56	> "we performed two different types of Fermi-LAT light curve analyses in the 100 MeV – 100 GeV energy range. A first one spanning the entire dataset available (16.5 years; 2008-08-05 to 2025-02-05) with a time bin of 6 months using Pass8 R3 SOURCE events (Atwood et al., 2013; Bruel et al., 2018)."
    57	
    58	> "Then a second light curve with finer 15-day time bins over 20 months around the SN (2 months before and 18 months after) is produced for the interesting candidates."
    59	
    60	Summed likelihood over PSF event types, with the zenith cuts — verbatim:
    61	
    62	> "We performed a summed likelihood with 4 components: three components (PSF1, PSF2, and PSF3) in the 100 MeV – 1 GeV energy range, with a zenith angle cut of <90° and a single component above 1 GeV with all event types and a broader maximum zenith angle cut of 105°."
    63	
    64	(Note: the preceding sentence says they "jointly fit events with different angular reconstruction quality (the so called PSF0 to PSF3 event types)"; PSF0 is dropped below 1 GeV per the quote above.)
    65	
    66	Binning, ROI, tools, energy dispersion — verbatim:
    67	
    68	> "We performed a binned analysis within a region of interest (ROI) of 10°×10° centered at the SLSN optical position with 8 energy bins per decade, and spatial bins of 0.05°. The data reduction was performed using the LAT Fermitools version 2.4.0 and fermipy (Wood et al., 2017) version 1.4."
    69	
    70	> "we used the science tools parameter edisp_bins = −2."
    71	
    72	Diffuse and catalog background model — verbatim:
    73	
    74	> "The Galactic diffuse emission was modeled by the standard file gll_iem_v07.fits (Acero et al., 2016) and the isotropic diffuse emission were described by the tabulated model in iso_P8R3_SOURCE_V3_v1.txt."
    75	
    76	> "our starting point is the latest release of the Fermi-LAT catalog (4FGL-DR4), which is based on 14 years of data (Abdollahi et al., 2022; Ballet et al., 2023). We added all sources up to a distance of 15° from the center of the ROI."
    77	
    78	Fitting procedure — verbatim:
    79	
    80	> "We then used the optimize function of fermipy ... Finally we performed another fit leaving only the normalization of the nearby sources (<3°) free to vary, together with the isotropic and diffuse components."
    81	
    82	Target source hypothesis — verbatim:
    83	
    84	> "we added a point source to the sky model at the optical SN position with a simple power-law spectrum E^−Γ with a fixed spectral index of Γ=2."
    85	
    86	Light-curve fitting — verbatim:
    87	
    88	> "we performed our light curve analysis with the lightcurve function of fermipy with 6-month and 15-day time bins where the Galactic diffuse background normalization is frozen to the best-fit value of the full time period. In order to accommodate variable sources in the ROI over time (other than our target), the normalization was set free for any source reaching TS>16 in any time bin."
    89	
    90	Upper limits: Bayesian (Helene 1983) via `IntegralUpperLimit.calc_int`; "upper limits at a 95% confidence level are reported for detections with TS<4 and flux points otherwise."
    91	
    92	### Time windows analyzed
    93	
    94	1. **Fixed discovery window (trial-minimizing detection window):** "a fixed time window (T_SN ⟹ T_SN + 12 months), and with a fixed spectral index of 2.0" (Sect. 3). With T0 = MJD 57896 this is **MJD 57896 → ~58261**.
    95	2. **Long-term light curve:** 6-month bins over 16 yr; figure spans Fermi launch to Aug 2024; dataset given as 2008-08-05 to 2025-02-05 (Sects. 2.3, 3.1).
    96	3. **Refined light curve:** 15-day bins, "starting 2 months before the SN explosion and extending to 18 months after" (Sect. 3.2), i.e., approx. MJD 57835 → 58443 (the paper's own block edges below imply the binning grid runs 57835 → 58482).
    97	4. **Bayesian-block detection window (the "50–160 d" window)** — verbatim (Sect. 3.2):
    98	
    99	> "A total of three blocks are found: two non-detections and a γ-ray signal well represented by a single block from 57939 MJD (2017-07-05) to 58051 MJD (2017-10-25) for a total duration of 112 days."
   100	
   101	5. **Spectral-analysis window** = the 112-day block, with (Sect. 3.3, verbatim): "the level of Galactic diffuse emission cannot be well constrained, and its normalization is fixed to the best-fit value derived from the 20-month analysis (norm=0.89). The isotropic diffuse emission and the normalization of the brightest source 4FGL J1015.0+4926 in the ROI was set free."
   102	
   103	## 4. Reported detection
   104	
   105	Abstract — verbatim:
   106	
   107	> "Among the sample, only SN 2017egm shows significant γ-ray emission, with likelihood test statistic (TS) values of 26-33 (i.e., >5σ) depending on the adopted time window. The signal arises between 50 and 160 days after explosion and is well described by a power-law spectrum with index Γ=2.17±0.23."
   108	
   109	Fixed one-year window (Sect. 3) — verbatim:
   110	
   111	> "only SN 2017egm shows a significant γ-ray emission within the first year with a TS of 25.7 corresponding to ∼5σ pretrial for one degree of freedom (the normalization) and 4.7σ post-trial considering that six SLSNe were tested. When the spectral index is let free (2 degrees of freedom) for SN 2017egm, the best fitted index is 2.1±0.2 for a TS of 28.1, which also corresponds to ∼5σ."
   112	
   113	15-day light curve (Sect. 3.2) — verbatim:
   114	
   115	> "no signal is detected within the first ∼50 days after the explosion. Then the γ-ray emission rises, reaching a peak significance of TS∼22 at T∼130 days post-explosion."
   116	
   117	(Also Sect. 3.2: the finer light curve "confirms the detection of a delayed γ-ray emission that peaks approximately 120 days after the SN explosion".)
   118	
   119	Bayesian-block window (Sect. 3.3) — verbatim:
   120	
   121	> "Assuming a power-law spectral model, the likelihood analysis results in a significance of TS=33 for SN 2017egm when the position is fixed at the SN optical position. With two degrees of freedom for the source (normalization and spectral index), this corresponds to a 5.4σ detection."
   122	
   123	Spectral parameters (Sect. 3.3) — verbatim:
   124	
   125	> "The SN best-fit spectral model parameters are Γ=2.17±0.23 and a normalization N0=(0.82±0.22)×10^−12 cm−2 s−1 MeV−1 for a reference energy of 1 GeV."
   126	
   127	> "We tested for spectral curvature with an exponential cutoff power-law model, which resulted in a marginal likelihood improvement of ΔlogL∼3."
   128	
   129	Robustness to single photon (Sect. 3.3) — verbatim:
   130	
   131	> "in the Bayesian block time interval, one photon of high energy (E= 6.8 GeV) has a high association probability (0.94) ... we performed a likelihood analysis where this single photon is removed. This resulted in a TS=25 (instead of 33) indicating that most of the significance does not depend on a single photon."
   132	
   133	Conclusions (Sect. 8, item 1) — verbatim:
   134	
   135	> "We found the likelihood TS to be TS=26 in a fixed one-year time window post-explosion or TS=33 in the Bayesian time block. Both TS are reported assuming a position fixed to the SN optical one. The optimal time window starts ∼50 days after the explosion and lasts for 112 days up to late October of the same year."
   136	
   137	### Associated photons (Appendix A, Table 2)
   138	
   139	Table 2 caption (verbatim): "Arrival time, energy, and distance from the nominal optical position of SN 2017egm for the list of events shown in Fig. 4 with an association probability larger than 50%. Time is provided in mission elapsed time (MET)." — **12 events** are listed over the 20-month window:
   140	
   141	| MET (s) | Prob. | Energy (GeV) | Dist. (deg) |
   142	|---|---|---|---|
   143	| 514977340.8 | 0.72 | 2.34 | 0.071 |
   144	| 525330848.1 | 0.57 | 0.76 | 0.053 |
   145	| 527775943.4 | 0.57 | 3.55 | 0.213 |
   146	| 527900219.8 | 0.71 | 1.74 | 0.142 |
   147	| 529193069.7 | 0.95 | 6.87 | 0.056 |
   148	| 529535373.0 | 0.58 | 1.56 | 0.045 |
   149	| 530258550.6 | 0.84 | 2.07 | 0.016 |
   150	| 533858313.2 | 0.91 | 6.41 | 0.054 |
   151	| 548673784.0 | 0.87 | 3.05 | 0.087 |
   152	| 559162934.5 | 0.67 | 2.03 | 0.151 |
   153	| 563875293.0 | 0.80 | 2.52 | 0.121 |
   154	| 566353118.7 | 0.66 | 1.89 | 0.180 |
   155	
   156	DERIVED (my MET→UTC conversion, not stated in the paper): 6 of the 12 events (MET ≈ 525.33e6 – 530.26e6) fall inside the Bayesian block MJD 57939–58051; the first event (MET 514977340.8 ≈ 2017-04-27) precedes T0 and lies in the "2 months before" part of the light-curve window. Treat these date assignments as approximate (leap-second-level accuracy only).
   157	
   158	### SED points (Appendix A, Table 3; Bayesian-block interval, Γ=2 fixed per bin)
   159	
   160	Caption (verbatim): "Fermi-LAT energy flux data points in the time interval defined by the Bayesian block algorithm (2017-07-05 to 2017-10-25) ... errors in parenthesis are statistical and at the 1σ level, while upper limits are provided at 2σ level."
   161	
   162	| E (GeV) [band] | E²dN/dE (10⁻¹² erg cm⁻² s⁻¹) | TS |
   163	|---|---|---|
   164	| 0.19 (0.10–0.37) | 1.07 (−0.99, +1.06) | 1.2 |
   165	| 0.72 (0.37–1.39) | 1.72 (−0.54, +0.63) | 18.2 |
   166	| 2.68 (1.39–5.18) | 1.27 (−0.58, +0.72) | 11.6 |
   167	| 10.00 (5.18–19.31) | 0.76 (−0.59, +0.98) | 5.5 |
   168	| 37.28 (19.31–71.97) | <3.8 | 0.0 |
   169	
   170	### Flux / luminosity
   171	
   172	- The paper quotes the power-law **normalization** (above) rather than an integrated photon/energy flux for its own analysis. **DERIVED (not in paper):** integrating N0=(0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹, Γ=2.17 over 0.1–100 GeV gives photon flux ≈ 1.0×10⁻⁸ ph cm⁻² s⁻¹ and energy flux ≈ 8×10⁻¹² erg cm⁻² s⁻¹, i.e., L_γ ≈ 1.7×10⁴³ erg s⁻¹ at 135 Mpc (~25% statistical uncertainty from N0 alone). Consistent with the paper's statement (Sect. 5.2, verbatim): "one can compare the energy radiated in optical and in γ-rays at ∼100 days post-SN explosion, which in our case yields Lγ/Lopt∼1 for simultaneous observations".
   173	- For context, Li et al. (2026) quote (their paper, 0.5–500 GeV): flux (1.9±0.6)×10⁻⁹ ph cm⁻² s⁻¹ and isotropic luminosity (9.0±2.4)×10⁴² erg s⁻¹. (Retrieved from the Li et al. arXiv HTML via summarization — treat exact wording as UNVERIFIED verbatim, numbers cross-checked against the A&A paper where overlapping.)
   174	
   175	## 5. Upper limits in other windows / targets
   176	
   177	- Other five SLSNe in the sample (SN 2018bsz, SN 2019ieh, SN 2020wnt, SN 2021adxl, SN 2022mma): one-year-window TS values in Table 1 are 0, 5.9, 0, 2.2, 0. Sect. 3.1 (verbatim): "besides SN 2017egm, no time bin with TS>4 is observed for other targets". For SN 2019ieh (Sect. 3): "we changed it to 1.5 (2.5), which resulted in a TS of 9.6 (4.3) for SN 2019ieh" and (Sect. 3.1) "the light curve with 6 month time bins confirms that there is no significant emission."
   178	- SN 2017egm non-detection blocks (Sect. 3.2, verbatim): "We computed upper limits for the blocks with non-detections. The first corresponds to a single bin prior to the γ-ray emission (from MJD 57835 to 57939), while the last block is divided in two bins (MJD 58051 to 58192 and MJD 58239 to 58482) as per the coverage limitations owing to recovery from the failure of one of the solar array rotator drives on Fermi." **Numeric UL values for these blocks are shown only in the figure (Fig. 3), not tabulated — UNVERIFIED numerically.**
   179	- Highest SED band UL: <3.8×10⁻¹² erg cm⁻² s⁻¹ (2σ, 19.31–71.97 GeV; Table 3).
   180	- Late-time constraint (Sect. 5.1, verbatim): "this is not possible for SN 2017egm, as the upper limits derived at later times are not sufficiently constraining."
   181	- All light-curve ULs are 95% CL, Bayesian (Helene 1983), reported when TS<4.
   182	
   183	## 6. Relation to the earlier Li et al. (2026) claim
   184	
   185	Overall: **agreement / confirmation**, with quantitative differences attributed to setup. Sect. 3.4 (verbatim):
   186	
   187	> "Our detailed study confirms the evidence found by Li et al. (2026). We note that there are some variations in the analysis setup such as energy range, time range, and spatial binning size that could explain some of the differences in TS that are observed. In particular their 1-year analysis (shown in their Fig. S2) starts on August 4, 2017, and yields a TS=23.8. As our Bayesian block analysis yields a starting date on July 5, 2017, we can assume that some signal is lost by starting in August. This difference and the fact that we carry out a joint likelihood with PSF event type (i.e., a more sensitive analysis) might explain the slight differences observed."
   188	
   189	> "Concerning the spectral parameters obtained in this study (Γ=2.17±0.23), they indicate a marginally harder spectrum compared to those reported by Li et al. (2026) of Γ=2.6±0.4. This difference may be attributed to the differing energy ranges employed; 0.5–500 GeV in the aforementioned study, whereas our analysis was conducted within the 0.1–100 GeV range. If we reproduce the same energy range of their analysis, we obtain similar results (Γ=2.6±0.3)."
   190	
   191	Localization (Sect. 3.3, verbatim): "This localization is compatible with the position reported in Li et al. (2026) with a slightly smaller 95% error compared to their study (0.18°)."
   192	
   193	Conclusions (Sect. 8, verbatim): "From the targets in our sample, only SN 2017egm is detected, confirming the report by Li et al. (2026)."
   194	
   195	On the earlier Acharyya et al. (2023) non-detection — Sect. 1 (verbatim): "in a 6 month time bin for SN 2017egm with Fermi-LAT data an interesting hint of a signal (test statistic TS of 10.1) is reported but not considered further"; and Sect. 3.4 (verbatim): "for faint sources, the coarse spatial bin size (0.1°) can significantly degrade the source significance".
   196	
   197	Counterpart caveat (Sect. 4, verbatim): "although the giga-electronvolt excess is spatially consistent with the position of several quasars, the existing multiwavelength monitoring does not strongly support any association other than SN 2017egm."
   198	
   199	Li et al. (2026) headline numbers for context (from their abstract, verbatim, and arXiv HTML): "a transient γ-ray source appearing about 2 months after this event and lasting a few months. Monte Carlo simulations show that the γ-ray signal has a global significance of at least 4σ". Their config: 0.5–500 GeV, P8R3_SOURCE_V3 (evclass=128, evtype=3), zmax=100°, 14°×14° ROI, TS≈29.6–30.1 in a window 2017-07-23 → 2017-11-23. (HTML-summarization retrieval; verbatim wording UNVERIFIED, but Γ, energy range, and 0.18° r95 independently corroborated by the A&A paper's Sects. 3.3–3.4.)
   200	
   201	---
   202	
   203	## M1 regression spec (RubinLAT pipeline)
   204	
   205	Translation of the A&A 709, A229 (2026) configuration into concrete pipeline-test parameters. Everything below is traceable to Sects. 2.3, 3, 3.2, 3.3 above unless marked DERIVED or UNVERIFIED.
   206	
   207	### Target / seed
   208	| Parameter | Value | Provenance |
   209	|---|---|---|
   210	| Seed position (SN optical) | RA=154.773°, Dec=46.453° (J2000) | Table 1 |
   211	| Cross-check localization | RA=154.81°, Dec=46.41°, r95=0.12° | Sect. 3.3 |
   212	| Host | NGC 3191, z=0.0307, d=135 Mpc | Table 1, Sect. 1 |
   213	| T0 | MJD 57896.0 = 2017-05-23 (discovery; paper's Fig. 3 caption "23 of March 2017" is a typo) | Appendix B, Table 1 |
   214	
   215	### Time windows
   216	| Window | MJD range | Purpose | Paper result |
   217	|---|---|---|---|
   218	| W1: fixed 1-yr | 57896 → 58261 (T0 + 12 months; end MJD DERIVED as T0+365 d, exact stop not stated) | detection test, Γ=2 fixed | TS=25.7 (Γ free: TS=28.1, Γ=2.1±0.2) |
   219	| W2: Bayesian block | 57939 → 58051 (112 d) | spectral window | TS=33 (5.4σ, 2 dof), Γ=2.17±0.23 |
   220	| W3: pre-block | 57835 → 57939 | UL bin | TS<4, 95% UL (numeric value UNVERIFIED) |
   221	| W4a/W4b: post-block | 58051 → 58192 and 58239 → 58482 | UL bins | TS<4, 95% ULs (numeric values UNVERIFIED) |
   222	| LC binning | 15-d bins over T0−2 months → T0+18 months | light curve | peak bin TS≈22 near T0+130 d |
   223	
   224	### Analysis configuration (replicate exactly for tightest tolerance)
   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
   226	- Events: **P8R3 SOURCE** (evclass=128). Summed likelihood, 4 components: PSF1/PSF2/PSF3 in 0.1–1 GeV with **zmax=90°**; all event types (evtype=3) in 1–100 GeV with **zmax=105°**.
   227	- Binned analysis; ROI **10°×10°**, pixel **0.05°**, centered on SN optical position.
   228	- Backgrounds: `gll_iem_v07.fits` + `iso_P8R3_SOURCE_V3_v1.txt`; **4FGL-DR4** sources to 15°; free normalizations for sources <3° + iso + Galactic diffuse in the baseline fit; for the W2 spectral fit freeze Galactic norm to 0.89 (their 20-month value) and free only iso + 4FGL J1015.0+4926.
   229	- Target model: point source at optical position, power law; Γ=2 fixed for detection/LC runs; Γ free for spectral run.
   230	- Software of record: Fermitools 2.4.0, fermipy 1.4 (fermipy `lightcurve`, `optimize`, `localize`; `gtsrcprob` for photon weights; ULs via `IntegralUpperLimit.calc_int`, 95% CL when TS<4).
   231	
   232	### Pass criteria (proposed; tolerances are DERIVED engineering choices, not from the paper)
   233	| Check | Expected | Tolerance / gate |
   234	|---|---|---|
   235	| TS in W2 (Γ free, optical position) | 33 | pass: TS in [26, 40] if PSF-type summed likelihood replicated; widen to [20, 40] for a single-component (no PSF split) pipeline — cross-study spread is documented: 23.8 (Li setup), 10.1 (Acharyya 0.1°-pixel setup) |
   236	| TS in W1 (Γ=2 fixed) | 25.7 | pass: TS in [20, 32] (same caveats) |
   237	| Photon index in W2 | 2.17 ± 0.23 | pass: within ±2σ combined, i.e. Γ in [1.7, 2.7] |
   238	| N0 @ 1 GeV in W2 | (0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹ | pass: within a factor 2 |
   239	| Photon flux 0.1–100 GeV, W2 (DERIVED) | ≈1.0e−8 ph cm⁻² s⁻¹ | sanity only, factor 2 |
   240	| Energy flux 0.1–100 GeV, W2 (DERIVED) | ≈8e−12 erg cm⁻² s⁻¹ (L_γ≈1.7e43 erg s⁻¹ @135 Mpc) | sanity only, factor 2 |
   241	| Single-photon leverage | removing the E=6.87 GeV photon (MET 529193069.7, P=0.95, 0.056° offset) drops TS 33→25 | qualitative: pipeline `gtsrcprob` should find this photon with P>0.9 |
   242	| Localization | fit within 0.12° (r95) of RA=154.81°, Dec=46.41°; consistent with optical position (ΔlogL≈0.5 only) | pass if optical position inside fitted r95 |
   243	| Null windows W3/W4 | TS<4 | pass: TS<9 (allows fluctuation); report 95% ULs |
   244	| SED shape | bin TS pattern ≈ {1.2, 18.2, 11.6, 5.5, 0.0} across the 5 Table-3 bands; signal dominated by 0.37–5.18 GeV | qualitative match |
   245	
   246	### Known systematics that move TS (document, don't fail on them)
   247	1. Spatial pixel size: 0.1° pixels can severely degrade faint-source TS (Sect. 3.4, citing Acero et al. 2022 Kepler SNR case). Use 0.05°.
   248	2. Window start: starting 2017-08-04 instead of 2017-07-05 loses signal (Li et al. TS=23.8 vs 33).
   249	3. Energy range: 0.5–500 GeV yields softer Γ=2.6±0.3 (paper reproduced Li et al. with their range).
   250	4. No PSF-type summed likelihood → less sensitive analysis, lower TS.
   251	5. Fermi solar-array anomaly: ~18 days of data lost in March–April 2018 (affects W4 coverage only, not W2).
   252	
   253	### UNVERIFIED / not stated in the paper
   254	- Exact stop MET/MJD of the W1 one-year window ("T_SN + 12 months" only).
   255	- Numeric UL values for W3/W4 blocks (figure-only).
   256	- gtmktime filter expression, DATA_QUAL/LAT_CONFIG cuts (not stated; assume standard `(DATA_QUAL>0)&&(LAT_CONFIG==1)`— UNVERIFIED assumption).
   257	- Whether the 15-day LC bins align exactly to MJD 57835 grid (inferred from block edges).
   258	- Li et al. verbatim internals (retrieved via summarization, not direct quotation).

exec
/bin/zsh -lc 'for f in data/fetch/GRB090902B_fresh/fetch_manifest.json data/fetch/SN2017egm_W2_v2/fetch_manifest.json data/fetch/EMPTYFIELD2_day/fetch_manifest.json data/fetch/GRB090902B_fresh/ph_list.txt data/fetch/SN2017egm_W2_v2/ph_list.txt data/fetch/EMPTYFIELD2_day/ph_list.txt; do echo "$f"; nl -ba "$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
data/fetch/GRB090902B_fresh/fetch_manifest.json
     1	{
     2	  "name": "GRB090902B_fresh",
     3	  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731124022F357373F21",
     4	  "status": "ok",
     5	  "ph_files": [
     6	    "data/fetch/GRB090902B_fresh/ph_0000.fits"
     7	  ],
     8	  "ft2": "data/fetch/GRB090902B_fresh/ft2.fits",
     9	  "n_ph_chunks": 1,
    10	  "dest": "data/fetch/GRB090902B_fresh"
    11	}data/fetch/SN2017egm_W2_v2/fetch_manifest.json
     1	{
     2	  "name": "SN2017egm_W2_v2",
     3	  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731143821F357373F58",
     4	  "status": "ok",
     5	  "ph_files": [
     6	    "data/fetch/SN2017egm_W2_v2/ph_0000.fits"
     7	  ],
     8	  "ft2": "data/fetch/SN2017egm_W2_v2/ft2.fits",
     9	  "n_ph_chunks": 1,
    10	  "dest": "data/fetch/SN2017egm_W2_v2"
    11	}data/fetch/EMPTYFIELD2_day/fetch_manifest.json
     1	{
     2	  "name": "EMPTYFIELD2_day",
     3	  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731134960F357373F28",
     4	  "status": "ok",
     5	  "ph_files": [
     6	    "data/fetch/EMPTYFIELD2_day/ph_0000.fits"
     7	  ],
     8	  "ft2": "data/fetch/EMPTYFIELD2_day/ft2.fits",
     9	  "n_ph_chunks": 1,
    10	  "dest": "data/fetch/EMPTYFIELD2_day"
    11	}data/fetch/GRB090902B_fresh/ph_list.txt
     1	data/fetch/GRB090902B_fresh/ph_0000.fits
data/fetch/SN2017egm_W2_v2/ph_list.txt
     1	data/fetch/SN2017egm_W2_v2/ph_0000.fits
data/fetch/EMPTYFIELD2_day/ph_list.txt
     1	data/fetch/EMPTYFIELD2_day/ph_0000.fits

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c '
from astropy.io import fits
paths=[\"data/fetch/GRB090902B_fresh/ph_0000.fits\",\"data/runs/GRB090902B_r4/selected.fits\",\"data/runs/GRB090902B_r4/gtmktime.fits\",\"data/runs/GRB090902B_r4/ltcube.fits\",\"data/runs/GRB090902B_r4/diffrsp.fits\",\"data/runs/GRB090902B_r4/expmap.fits\",\"data/runs/GRB090902B_r4/tsmap_nogrb.fits\",\"data/fetch/SN2017egm_W2_v2/ph_0000.fits\",\"data/runs/SN2017egm_W2_r4/selected.fits\",\"data/runs/SN2017egm_W2_r4/gtmktime.fits\",\"data/runs/SN2017egm_W2_r4/ltcube.fits\",\"data/runs/SN2017egm_W2_r4/ccube.fits\",\"data/runs/SN2017egm_W2_r4/bexpmap.fits\",\"data/runs/SN2017egm_W2_r4/srcmaps.fits\",\"data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits\",\"data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits\",\"data/runs/EMPTYFIELD2_r4_inj/selected.fits\",\"data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits\"]
keys=[\"TSTART\",\"TSTOP\",\"EMIN\",\"EMAX\",\"ZMAX\",\"RA_OBJ\",\"DEC_OBJ\",\"DSREF\",\"IRF_VERSION\",\"EVCLASS\",\"EVTYPE\",\"NDSKEYS\",\"DSTYP1\",\"DSVAL1\",\"DSTYP2\",\"DSVAL2\",\"DSTYP3\",\"DSVAL3\",\"DSTYP4\",\"DSVAL4\",\"DSTYP5\",\"DSVAL5\",\"DSTYP6\",\"DSVAL6\",\"ROICUT\",\"EDISP_BIN\",\"EDISP_BI\",\"EQUINOX\",\"CTYPE1\",\"CTYPE2\",\"CRVAL1\",\"CRVAL2\",\"CDELT1\",\"CDELT2\",\"NAXIS1\",\"NAXIS2\",\"NAXIS3\"]
for p in paths:
 print(\"\\\\n###\",p)
 try:
  with fits.open(p,checksum=True) as h:
   print(\"hdus\",[(x.name,getattr(x.data,\"shape\",None)) for x in h]); print(\"verify OK\")
   for x in h:
    if x.name in (\"EVENTS\",\"GTI\",\"EXPOSURE\",\"PRIMARY\",\"SKYMAP\",\"EBOUNDS\") or x is h[0]:
     vals=[f\"{k}={x.header[k]"'!r}" for k in keys if k in x.header]
     if vals: print(x.name,"; ".join(vals))
    if x.name=="EVENTS": print("events",len(x.data),"cols",len(x.columns),"time",float(x.data["TIME"].min()) if len(x.data) else None,float(x.data["TIME"].max()) if len(x.data) else None,"energy",float(x.data["ENERGY"].min()) if len(x.data) else None,float(x.data["ENERGY"].max()) if len(x.data) else None)
    if x.name=="GTI": print("gti",len(x.data),float(x.data["START"].min()),float(x.data["STOP"].max()),float((x.data["STOP"]-x.data["START"]).sum()))
 except Exception as e: print("ERROR",type(e).__name__,e)
'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 3465ms:
WARNING: Checksum verification failed for HDU ('PRIMARY', 1).
 [astropy.io.fits.hdu.base]
WARNING: Checksum verification failed for HDU ('EVENTS', 1).
 [astropy.io.fits.hdu.base]
WARNING: Datasum verification failed for HDU ('EVENTS', 1).
 [astropy.io.fits.hdu.base]
WARNING: Checksum verification failed for HDU ('GTI', 1).
 [astropy.io.fits.hdu.base]
\n### data/fetch/GRB090902B_fresh/ph_0000.fits
hdus [('PRIMARY', None), ('EVENTS', (369,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0
EVENTS TSTART=273582010.32; TSTOP=273583310.32; NDSKEYS=5; DSTYP1='TIME'; DSVAL1='TABLE'; DSTYP2='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL2='1:1'; DSTYP3='POS(RA,DEC)'; DSVAL3='circle(264.95000000,27.33000000,12.00000000)'; DSTYP4='TIME'; DSVAL4='273582010.320000:273583310.320000'; DSTYP5='ENERGY'; DSVAL5='100.000000:100000.000000'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=369
events 369 cols 23 time 273582012.65500516 273583309.34573334 energy 100.6006088256836 39881.58203125
GTI TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 273582010.32 273583310.32 1300.0
\n### data/runs/GRB090902B_r4/selected.fits
hdus [('PRIMARY', None), ('EVENTS', (365,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0
EVENTS TSTART=273582010.32; TSTOP=273583310.32; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(264.95,27.33,12)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:105'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=365
events 365 cols 23 time 273582012.65500516 273583268.0281203 energy 100.6006088256836 39881.58203125
GTI TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 273582010.32 273583310.32 1300.0
\n### data/runs/GRB090902B_r4/gtmktime.fits
hdus [('PRIMARY', None), ('EVENTS', (360,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0
EVENTS TSTART=273582010.32; TSTOP=273583310.32; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(264.95,27.33,12)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:105'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=360
events 360 cols 23 time 273582012.65500516 273583194.53209114 energy 100.6006088256836 39881.58203125
GTI TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 273582010.32 273583204.6 1194.2800000309944
\n### data/runs/GRB090902B_r4/ltcube.fits
hdus [('PRIMARY', None), ('EXPOSURE', (49152,)), ('WEIGHTED_EXPOSURE', (49152,)), ('CTHETABOUNDS', (40,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583204.6; EQUINOX=2000.0
EXPOSURE TSTART=273582010.32; TSTOP=273583204.6; NDSKEYS=1; DSTYP1='TIME'; DSVAL1='TABLE'; EQUINOX=2000.0; NAXIS1=168; NAXIS2=49152
GTI TSTART=273582010.32; TSTOP=273583204.6; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 273582010.32 273583204.6 1194.2800000309944
\n### data/runs/GRB090902B_r4/diffrsp.fits
hdus [('PRIMARY', None), ('EVENTS', (360,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0
EVENTS TSTART=273582010.32; TSTOP=273583310.32; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(264.95,27.33,12)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:105'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=360
events 360 cols 23 time 273582012.65500516 273583194.53209114 energy 100.6006088256836 39881.58203125
GTI TSTART=273582010.32; TSTOP=273583310.32; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 273582010.32 273583204.6 1194.2800000309944
\n### data/runs/GRB090902B_r4/expmap.fits
hdus [('PRIMARY', (20, 120, 120)), ('ENERGIES', (20,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583204.6; NDSKEYS=7; DSTYP1='POS(RA,DEC)'; DSVAL1='CIRCLE(264.95,27.33,12)'; DSTYP2='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL2='1:1'; DSTYP3='ENERGY'; DSVAL3='100:100000'; DSTYP4='ZENITH_ANGLE'; DSVAL4='0:105'; DSTYP5='TIME'; DSVAL5='TABLE'; DSTYP6='IRF_VERSION'; DSVAL6='P8R3_SOURCE_V3'; CTYPE1='RA---STG'; CTYPE2='DEC--STG'; CRVAL1=264.95; CRVAL2=27.33; CDELT1=0.369747899159664; CDELT2=0.369747899159664; NAXIS1=120; NAXIS2=120; NAXIS3=20
GTI NAXIS1=16; NAXIS2=1
gti 1 273582010.32 273583204.6 1194.2800000309944
\n### data/runs/GRB090902B_r4/tsmap_nogrb.fits
hdus [('PRIMARY', (50, 50))]
verify OK
PRIMARY TSTART=273582010.32; TSTOP=273583204.6; EQUINOX=2000.0; CTYPE1='RA---AIT'; CTYPE2='DEC--AIT'; CRVAL1=264.95; CRVAL2=27.33; CDELT1=-0.02; CDELT2=0.02; NAXIS1=50; NAXIS2=50
\n### data/fetch/SN2017egm_W2_v2/ph_0000.fits
hdus [('PRIMARY', None), ('EVENTS', (784214,)), ('GTI', (1707,))]
verify OK
PRIMARY TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0
EVENTS TSTART=520905605.0; TSTOP=530582405.0; NDSKEYS=5; DSTYP1='TIME'; DSVAL1='TABLE'; DSTYP2='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL2='1:1'; DSTYP3='POS(RA,DEC)'; DSVAL3='circle(154.77300000,46.45300000,15.00000000)'; DSTYP4='TIME'; DSVAL4='520905605.000000:530582405.000000'; DSTYP5='ENERGY'; DSVAL5='100.000000:100000.000000'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=784214
events 784214 cols 23 time 520905606.03105354 530579587.01770043 energy 100.00003814697266 99827.8984375
GTI TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1707
gti 1707 520905605.0 530582405.0 8165766.516712427
\n### data/runs/SN2017egm_W2_r4/selected.fits
hdus [('PRIMARY', None), ('EVENTS', (42089,)), ('GTI', (1707,))]
verify OK
PRIMARY TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0
EVENTS TSTART=520905605.0; TSTOP=530582405.0; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(154.773,46.453,15)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:100'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=42089
events 42089 cols 23 time 520905684.35016906 530579587.01770043 energy 100.00025177001953 95846.6953125
GTI TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1707
gti 1707 520905605.0 530582405.0 8165766.516712427
\n### data/runs/SN2017egm_W2_r4/gtmktime.fits
hdus [('PRIMARY', None), ('EVENTS', (42039,)), ('GTI', (1709,))]
verify OK
PRIMARY TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0
EVENTS TSTART=520905605.0; TSTOP=530582405.0; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(154.773,46.453,15)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:100'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=42039
events 42039 cols 23 time 520905684.35016906 530579587.01770043 energy 100.00025177001953 95846.6953125
GTI TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1709
gti 1709 520905605.0 530582405.0 8155021.233845353
\n### data/runs/SN2017egm_W2_r4/ltcube.fits
hdus [('PRIMARY', None), ('EXPOSURE', (49152,)), ('WEIGHTED_EXPOSURE', (49152,)), ('CTHETABOUNDS', (40,)), ('GTI', (1709,))]
verify OK
PRIMARY TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0
EXPOSURE TSTART=520905605.0; TSTOP=530582405.0; NDSKEYS=1; DSTYP1='TIME'; DSVAL1='TABLE'; EQUINOX=2000.0; NAXIS1=168; NAXIS2=49152
GTI TSTART=520905605.0; TSTOP=530582405.0; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1709
gti 1709 520905605.0 530582405.0 8155021.233845353
\n### data/runs/SN2017egm_W2_r4/ccube.fits
hdus [('PRIMARY', (24, 200, 200)), ('EBOUNDS', (24,)), ('GTI', (1709,))]
verify OK
PRIMARY NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(154.773,46.453,15)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:100'; EQUINOX=2000.0; CTYPE1='RA---STG'; CTYPE2='DEC--STG'; CRVAL1=154.773; CRVAL2=46.453; CDELT1=-0.05; CDELT2=0.05; NAXIS1=200; NAXIS2=200; NAXIS3=24
EBOUNDS NAXIS1=10; NAXIS2=24
GTI TSTART=520905605.0; TSTOP=530582405.0; NDSKEYS=6; NAXIS1=16; NAXIS2=1709
gti 1709 520905605.0 530582405.0 8155021.233845353
\n### data/runs/SN2017egm_W2_r4/bexpmap.fits
hdus [('PRIMARY', (25, 700, 700)), ('ENERGIES', (25,)), ('GTI', (1709,))]
verify OK
PRIMARY TSTART=520905605.0; TSTOP=530582405.0; NDSKEYS=4; DSTYP1='TIME'; DSVAL1='TABLE'; DSTYP2='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL2='1:1'; DSTYP3='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL3='1:1'; DSTYP4='IRF_VERSION'; DSVAL4='P8R3_SOURCE_V3'; EQUINOX=2000.0; CTYPE1='RA---STG'; CTYPE2='DEC--STG'; CRVAL1=154.773; CRVAL2=46.453; CDELT1=-0.05; CDELT2=0.05; NAXIS1=700; NAXIS2=700; NAXIS3=25
GTI NAXIS1=16; NAXIS2=1709
gti 1709 520905605.0 530582405.0 8155021.233845353
\n### data/runs/SN2017egm_W2_r4/srcmaps.fits
hdus [('PRIMARY', (24, 200, 200)), ('GTI', (1709,)), ('EBOUNDS', (24,)), ('4FGL J0851.9+4845', (25, 200, 200)), ('4FGL J0901.4+4542', (25, 200, 200)), ('4FGL J0903.1+4652', (25, 200, 200)), ('4FGL J0903.5+4057', (25, 200, 200)), ('4FGL J0904.6+4238', (25, 200, 200)), ('4FGL J0904.6+5200', (25, 200, 200)), ('4FGL J0906.7+4950', (25, 200, 200)), ('4FGL J0910.0+4257', (25, 200, 200)), ('4FGL J0910.8+3859', (25, 200, 200)), ('4FGL J0912.2+4127', (25, 200, 200)), ('4FGL J0916.7+3856', (25, 200, 200)), ('4FGL J0916.7+5238', (25, 200, 200)), ('4FGL J0920.9+4441', (25, 200, 200)), ('4FGL J0922.6+4454', (25, 200, 200)), ('4FGL J0923.5+3852', (25, 200, 200)), ('4FGL J0923.5+4125', (25, 200, 200)), ('4FGL J0923.5+4210', (25, 200, 200)), ('4FGL J0926.4+5412', (25, 200, 200)), ('4FGL J0928.5+3916', (25, 200, 200)), ('4FGL J0928.5+4048', (25, 200, 200)), ('4FGL J0929.3+5014', (25, 200, 200)), ('4FGL J0929.6+4621', (25, 200, 200)), ('4FGL J0930.5+4951', (25, 200, 200)), ('4FGL J0930.5+5132', (25, 200, 200)), ('4FGL J0930.7+3502', (25, 200, 200)), ('4FGL J0932.1+3634', (25, 200, 200)), ('4FGL J0932.6+5306', (25, 200, 200)), ('4FGL J0934.3+3926', (25, 200, 200)), ('4FGL J0937.1+5008', (25, 200, 200)), ('4FGL J0938.8+5155', (25, 200, 200)), ('4FGL J0941.7+4125', (25, 200, 200)), ('4FGL J0943.6+4207', (25, 200, 200)), ('4FGL J0944.2+5557', (25, 200, 200)), ('4FGL J0944.6+5729', (25, 200, 200)), ('4FGL J0945.2+5200', (25, 200, 200)), ('4FGL J0945.5+4635', (25, 200, 200)), ('4FGL J0945.7+5759', (25, 200, 200)), ('4FGL J0946.0+4735', (25, 200, 200)), ('4FGL J0949.0+4038', (25, 200, 200)), ('4FGL J0949.7+5819', (25, 200, 200)), ('4FGL J0950.2+4553', (25, 200, 200)), ('4FGL J0952.1+3932', (25, 200, 200)), ('4FGL J0954.2+4913', (25, 200, 200)), ('4FGL J0955.1+3551', (25, 200, 200)), ('4FGL J0955.2+4725', (25, 200, 200)), ('4FGL J0956.0+3936', (25, 200, 200)), ('4FGL J0957.6+5523', (25, 200, 200)), ('4FGL J0957.8+3423', (25, 200, 200)), ('4FGL J0958.0+3222', (25, 200, 200)), ('4FGL J0958.0+4728', (25, 200, 200)), ('4FGL J0958.4+5042', (25, 200, 200)), ('4FGL J0959.1+5719', (25, 200, 200)), ('4FGL J0959.6+4606', (25, 200, 200)), ('4FGL J1007.0+3455', (25, 200, 200)), ('4FGL J1007.6+4253', (25, 200, 200)), ('4FGL J1008.1+4706', (25, 200, 200)), ('4FGL J1011.6+3600', (25, 200, 200)), ('4FGL J1012.7+4228', (25, 200, 200)), ('4FGL J1013.7+3444', (25, 200, 200)), ('4FGL J1014.3+4112', (25, 200, 200)), ('4FGL J1014.6+6126', (25, 200, 200)), ('4FGL J1014.7+3210', (25, 200, 200)), ('4FGL J1015.0+4926', (25, 200, 200)), ('4FGL J1015.6+5553', (25, 200, 200)), ('4FGL J1017.3+5204', (25, 200, 200)), ('4FGL J1017.4+5956', (25, 200, 200)), ('4FGL J1018.4+3540', (25, 200, 200)), ('4FGL J1018.8+5913', (25, 200, 200)), ('4FGL J1019.3+5625', (25, 200, 200)), ('4FGL J1021.3+3805', (25, 200, 200)), ('4FGL J1021.9+5123', (25, 200, 200)), ('4FGL J1023.1+3949', (25, 200, 200)), ('4FGL J1030.7+6118', (25, 200, 200)), ('4FGL J1031.3+5053', (25, 200, 200)), ('4FGL J1031.6+6019', (25, 200, 200)), ('4FGL J1032.0+5725', (25, 200, 200)), ('4FGL J1032.6+3737', (25, 200, 200)), ('4FGL J1033.1+4115', (25, 200, 200)), ('4FGL J1033.5+4221', (25, 200, 200)), ('4FGL J1033.7+3708', (25, 200, 200)), ('4FGL J1033.9+6050', (25, 200, 200)), ('4FGL J1035.3+5541', (25, 200, 200)), ('4FGL J1035.6+4409', (25, 200, 200)), ('4FGL J1036.2+5701', (25, 200, 200)), ('4FGL J1037.7+5711', (25, 200, 200)), ('4FGL J1038.5+3926', (25, 200, 200)), ('4FGL J1039.2+3258', (25, 200, 200)), ('4FGL J1041.7+3902', (25, 200, 200)), ('4FGL J1043.0+5316', (25, 200, 200)), ('4FGL J1046.0+5448', (25, 200, 200)), ('4FGL J1049.7+5011', (25, 200, 200)), ('4FGL J1051.4+3942', (25, 200, 200)), ('4FGL J1051.6+3253', (25, 200, 200)), ('4FGL J1053.7+4930', (25, 200, 200)), ('4FGL J1054.2+3926', (25, 200, 200)), ('4FGL J1057.2+5510', (25, 200, 200)), ('4FGL J1058.0+4305', (25, 200, 200)), ('4FGL J1058.6+5627', (25, 200, 200)), ('4FGL J1100.3+4020', (25, 200, 200)), ('4FGL J1101.4+4108', (25, 200, 200)), ('4FGL J1101.5+3904', (25, 200, 200)), ('4FGL J1102.6+5251', (25, 200, 200)), ('4FGL J1104.4+3812', (25, 200, 200)), ('4FGL J1104.9+5748', (25, 200, 200)), ('4FGL J1105.8+3944', (25, 200, 200)), ('4FGL J1106.7+3623', (25, 200, 200)), ('4FGL J1109.6+3735', (25, 200, 200)), ('4FGL J1109.8+4406', (25, 200, 200)), ('4FGL J1111.0+3542', (25, 200, 200)), ('4FGL J1111.8+4858', (25, 200, 200)), ('4FGL J1113.9+5523', (25, 200, 200)), ('4FGL J1118.0+5356', (25, 200, 200)), ('4FGL J1120.8+4212', (25, 200, 200)), ('4FGL J1122.2+3926', (25, 200, 200)), ('4FGL J1124.9+4934', (25, 200, 200)), ('4FGL J1125.1+4811', (25, 200, 200)), ('4FGL J1127.4+5648', (25, 200, 200)), ('4FGL J1131.6+4657', (25, 200, 200)), ('4FGL J1133.1+5135', (25, 200, 200)), ('4FGL J1138.4+4857', (25, 200, 200)), ('GalDiffuse', (25, 200, 200)), ('IsoDiffuse', (25, 200, 200)), ('SN2017egm', (25, 200, 200))]
verify OK
PRIMARY NDSKEYS=7; DSTYP1='POS(RA,DEC)'; DSVAL1='CIRCLE(154.773,46.453,15)'; DSTYP2='TIME'; DSVAL2='TABLE'; DSTYP3='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL3='1:1'; DSTYP4='ENERGY'; DSVAL4='100:100000'; DSTYP5='ZENITH_ANGLE'; DSVAL5='0:100'; DSTYP6='IRF_VERSION'; DSVAL6='P8R3_SOURCE_V3'; EQUINOX=2000.0; CTYPE1='RA---STG'; CTYPE2='DEC--STG'; CRVAL1=154.773; CRVAL2=46.453; CDELT1=-0.05; CDELT2=0.05; NAXIS1=200; NAXIS2=200; NAXIS3=24
GTI TSTART=''; TSTOP=''; NAXIS1=16; NAXIS2=1709
gti 1709 520905605.0 530582405.0 8155021.233845353
EBOUNDS NAXIS1=10; NAXIS2=24
\n### data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits
hdus [('PRIMARY', None), ('EVENTS', (11,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0
EVENTS TSTART=454812526.6; TSTOP=454813826.6; NDSKEYS=3; DSTYP1='ENERGY'; DSVAL1='1:1000000'; DSTYP2='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL2='1:1'; DSTYP3='TIME'; DSVAL3='TABLE'; EQUINOX=2000.0; NAXIS1=106; NAXIS2=11
events 11 cols 25 time 454813213.5953837 454813797.3460638 energy 106.05786895751953 3745.443115234375
GTI TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 454812526.6 454813826.6 1300.0
\n### data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits
hdus [('PRIMARY', None), ('EVENTS', (23,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0
EVENTS TSTART=454812526.6; TSTOP=454813826.6; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(354,-11.75,12)'; DSTYP3='TIME'; DSVAL3='TABLE'; DSTYP4='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL4='1:1'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:105'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=23
events 23 cols 23 time 454812673.1331664 454813797.3460638 energy 106.05786895751953 3963.850341796875
GTI TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 454812526.6 454813826.6 1300.0
\n### data/runs/EMPTYFIELD2_r4_inj/selected.fits
hdus [('PRIMARY', None), ('EVENTS', (23,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0
EVENTS TSTART=454812526.6; TSTOP=454813826.6; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(354,-11.75,12)'; DSTYP3='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL3='1:1'; DSTYP4='TIME'; DSVAL4='TABLE'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:105'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=23
events 23 cols 23 time 454812673.1331664 454813797.3460638 energy 106.05786895751953 3963.850341796875
GTI TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 454812526.6 454813826.6 1300.0
\n### data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits
hdus [('PRIMARY', None), ('EVENTS', (23,)), ('GTI', (1,))]
verify OK
PRIMARY TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0
EVENTS TSTART=454812526.6; TSTOP=454813826.6; NDSKEYS=6; DSTYP1='BIT_MASK(EVENT_CLASS,128,P8R3)'; DSVAL1='1:1'; DSTYP2='POS(RA,DEC)'; DSVAL2='CIRCLE(354,-11.75,12)'; DSTYP3='BIT_MASK(EVENT_TYPE,3,P8R3)'; DSVAL3='1:1'; DSTYP4='TIME'; DSVAL4='TABLE'; DSTYP5='ENERGY'; DSVAL5='100:100000'; DSTYP6='ZENITH_ANGLE'; DSVAL6='0:105'; EQUINOX=2000.0; NAXIS1=98; NAXIS2=23
events 23 cols 23 time 454812673.1331664 454813797.3460638 energy 106.05786895751953 3963.850341796875
GTI TSTART=454812526.6; TSTOP=454813826.6; EQUINOX=2000.0; NAXIS1=16; NAXIS2=1
gti 1 454812526.6 454813826.6 1300.0

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c '
from astropy.io import fits
import numpy as np
from astropy.coordinates import SkyCoord
import astropy.units as u
for p in [\"data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits\",\"data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits\",\"data/runs/EMPTYFIELD2_r4_inj/selected.fits\",\"data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits\"]:
 with fits.open(p) as h:
  d=h[\"EVENTS\"].data; names=d.columns.names
  print(p)
  for k in [\"EVENT_CLASS\",\"EVENT_TYPE\",\"ZENITH_ANGLE\",\"THETA\",\"CONVERSION_TYPE\"]:
   if k in names: print(k, np.unique(d[k],return_counts=True))
  c=SkyCoord(d[\"RA\"]*u.deg,d[\"DEC\"]*u.deg); s=c.separation(SkyCoord(354*u.deg,-11.75*u.deg)).deg
  print(\"sep\",float(s.min()),float(s.max()),\"times\",float(d[\"TIME\"].min()),float(d[\"TIME\"].max()),\"energy\",float(d[\"ENERGY\"].min()),float(d[\"ENERGY\"].max()))
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 344ms:
data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits
EVENT_CLASS (array([False,  True]), array([341,  11]))
EVENT_TYPE (array([False,  True]), array([341,  11]))
ZENITH_ANGLE (array([12.826092, 15.774809, 20.025818, 22.904793, 23.411585, 24.323578,
       31.849594, 32.33174 , 40.696922, 45.107384, 48.54421 ], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]))
THETA (array([42.00352 , 42.9555  , 43.280308, 44.643143, 45.26775 , 46.1909  ,
       49.129128, 50.634197, 53.249493, 55.90426 , 57.459713], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]))
CONVERSION_TYPE (array([0, 1], dtype='>i2'), array([9, 2]))
sep 0.03836311399936676 4.800621509552002 times 454813213.5953837 454813797.3460638 energy 106.05786895751953 3745.443115234375
data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits
EVENT_CLASS (array([False,  True]), array([557, 179]))
EVENT_TYPE (array([False,  True]), array([689,  47]))
ZENITH_ANGLE (array([ 3.0753405,  9.573525 , 11.943718 , 12.7790165, 12.826092 ,
       12.906012 , 13.185467 , 15.774809 , 16.860212 , 17.03106  ,
       20.025818 , 21.709097 , 22.904793 , 23.411585 , 24.323578 ,
       27.417707 , 29.75938  , 31.849594 , 32.33174  , 36.18578  ,
       40.696922 , 45.107384 , 48.54421  ], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1]))
THETA (array([ 8.301266, 14.71093 , 20.097458, 22.131279, 23.47189 , 35.06993 ,
       35.51333 , 39.5621  , 42.00352 , 42.141483, 42.9555  , 43.280308,
       44.643143, 45.26775 , 45.58979 , 46.1909  , 49.129128, 50.634197,
       50.68966 , 53.249493, 55.90426 , 57.459713, 62.911022], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1]))
CONVERSION_TYPE (array([0, 1], dtype='>i2'), array([17,  6]))
sep 0.03836311399936676 11.518584251403809 times 454812673.1331664 454813797.3460638 energy 106.05786895751953 3963.850341796875
data/runs/EMPTYFIELD2_r4_inj/selected.fits
EVENT_CLASS (array([False,  True]), array([557, 179]))
EVENT_TYPE (array([False,  True]), array([689,  47]))
ZENITH_ANGLE (array([ 3.0753405,  9.573525 , 11.943718 , 12.7790165, 12.826092 ,
       12.906012 , 13.185467 , 15.774809 , 16.860212 , 17.03106  ,
       20.025818 , 21.709097 , 22.904793 , 23.411585 , 24.323578 ,
       27.417707 , 29.75938  , 31.849594 , 32.33174  , 36.18578  ,
       40.696922 , 45.107384 , 48.54421  ], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1]))
THETA (array([ 8.301266, 14.71093 , 20.097458, 22.131279, 23.47189 , 35.06993 ,
       35.51333 , 39.5621  , 42.00352 , 42.141483, 42.9555  , 43.280308,
       44.643143, 45.26775 , 45.58979 , 46.1909  , 49.129128, 50.634197,
       50.68966 , 53.249493, 55.90426 , 57.459713, 62.911022], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1]))
CONVERSION_TYPE (array([0, 1], dtype='>i2'), array([17,  6]))
sep 0.03836311399936676 11.518584251403809 times 454812673.1331664 454813797.3460638 energy 106.05786895751953 3963.850341796875
data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits
EVENT_CLASS (array([False,  True]), array([557, 179]))
EVENT_TYPE (array([False,  True]), array([689,  47]))
ZENITH_ANGLE (array([ 3.0753405,  9.573525 , 11.943718 , 12.7790165, 12.826092 ,
       12.906012 , 13.185467 , 15.774809 , 16.860212 , 17.03106  ,
       20.025818 , 21.709097 , 22.904793 , 23.411585 , 24.323578 ,
       27.417707 , 29.75938  , 31.849594 , 32.33174  , 36.18578  ,
       40.696922 , 45.107384 , 48.54421  ], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1]))
THETA (array([ 8.301266, 14.71093 , 20.097458, 22.131279, 23.47189 , 35.06993 ,
       35.51333 , 39.5621  , 42.00352 , 42.141483, 42.9555  , 43.280308,
       44.643143, 45.26775 , 45.58979 , 46.1909  , 49.129128, 50.634197,
       50.68966 , 53.249493, 55.90426 , 57.459713, 62.911022], dtype='>f4'), array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
       1]))
CONVERSION_TYPE (array([0, 1], dtype='>i2'), array([17,  6]))
sep 0.03836311399936676 11.518584251403809 times 454812673.1331664 454813797.3460638 energy 106.05786895751953 3963.850341796875

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c '
from astropy.io import fits
import numpy as np
for p in [\"data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits\",\"data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits\"]:
 with fits.open(p) as h:
  d=h[\"EVENTS\"].data
  print(p)
  for k in (\"EVENT_CLASS\",\"EVENT_TYPE\"):
   a=np.asarray(d[k]); print(k,\"shape\",a.shape,\"true_indices\",[np.where(r)[0].tolist() for r in a[:15]])
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 157ms:
data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits
EVENT_CLASS shape (11, 32) true_indices [[24], [24], [24], [24], [24], [24], [24], [24], [24], [24], [24]]
EVENT_TYPE shape (11, 32) true_indices [[31], [31], [30], [31], [31], [30], [31], [31], [31], [31], [31]]
data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits
EVENT_CLASS shape (23, 32) true_indices [[7, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [7, 15, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [7, 15, 16, 20, 23, 24, 25, 26, 27, 28, 29, 30, 31], [7, 15, 16, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [7, 15, 16, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [7, 15, 16, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [16, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [7, 15, 16, 20, 23, 24, 25, 26, 27, 28, 29, 30, 31], [24], [24], [24], [24], [24], [24], [7, 15, 16, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]]
EVENT_TYPE shape (23, 32) true_indices [[24, 27, 31], [23, 29, 30], [23, 27, 31], [22, 26, 31], [23, 28, 30], [25, 28, 31], [24, 27, 31], [22, 27, 31], [31], [31], [30], [31], [31], [30], [25, 27, 31]]

exec
/bin/zsh -lc "rg -n -C 5 '4FGL J1008.1\\+4706|4FGL J1015.0\\+4926|PLSuperExpCutoff4|SN2017egm|GalDiffuse|IsoDiffuse' data/runs/SN2017egm_W2_r4/model.xml | sed -n '1,260p'; rg -n -C 5 '4FGL J1015.0\\+4926|PLSuperExpCutoff4' data/runs/SN2017egm_W2_r4_paper/model.xml | sed -n '1,180p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
1-<?xml version="1.0" ?>
2:<source_library title="SN2017egm + 4FGL-DR4">
3:  <source name="SN2017egm" type="PointSource">
4-    <spectrum type="PowerLaw">
5-      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
6-      <parameter free="0" max="-1.0" min="-5.0" name="Index" scale="1.0" value="-2.0"/>
7-      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
8-    </spectrum>
9-    <spatialModel type="SkyDirFunction">
10-      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="154.773"/>
11-      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="46.453"/>
12-    </spatialModel>
13-  </source>
14:  <source name="GalDiffuse" type="DiffuseSource">
15-    <spectrum type="PowerLaw">
16-      <parameter free="1" max="10" min="0.1" name="Prefactor" scale="1.0" value="1.0"/>
17-      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
18-      <parameter free="0" name="Scale" scale="1.0" value="100"/>
19-    </spectrum>
20-    <spatialModel file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits" type="MapCubeFunction">
21-      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
22-    </spatialModel>
23-  </source>
24:  <source name="IsoDiffuse" type="DiffuseSource">
25-    <spectrum file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt" type="FileFunction">
26-      <parameter free="1" max="100" min="0.01" name="Normalization" scale="1.0" value="1.0"/>
27-    </spectrum>
28-    <spatialModel type="ConstantValue">
29-      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
--
650-    <spatialModel type="SkyDirFunction">
651-      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="151.9025"/>
652-      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="42.8889"/>
653-    </spatialModel>
654-  </source>
655:  <source name="4FGL J1008.1+4706" type="PointSource">
656-    <spectrum type="PowerLaw">
657-      <parameter free="1" max="1e4" min="1e-4" name="Prefactor" scale="5.105115e-16" value="1.0"/>
658-      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="1.5067"/>
659-      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="13246.0840"/>
660-    </spectrum>
--
731-    <spatialModel type="SkyDirFunction">
732-      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="153.6846"/>
733-      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="32.1733"/>
734-    </spatialModel>
735-  </source>
736:  <source name="4FGL J1015.0+4926" type="PointSource">
737-    <spectrum type="LogParabola">
738-      <parameter free="0" max="1e4" min="1e-4" name="norm" scale="6.176240e-12" value="1.0"/>
739-      <parameter free="0" max="6.0" min="0.0" name="alpha" scale="1.0" value="1.7615"/>
740-      <parameter free="0" max="2.0" min="-1.0" name="beta" scale="1.0" value="0.0440"/>
741-      <parameter free="0" max="1e6" min="1.0" name="Eb" scale="1.0" value="1051.6537"/>
--
1188-      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="165.6730"/>
1189-      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="52.8569"/>
1190-    </spatialModel>
1191-  </source>
1192-  <source name="4FGL J1104.4+3812" type="PointSource">
1193:    <spectrum type="PLSuperExpCutoff4">
1194-      <parameter free="0" max="1e4" min="1e-4" name="Prefactor" scale="1.583387e-11" value="1.0"/>
1195-      <parameter free="0" max="10.0" min="-10.0" name="IndexS" scale="-1.0" value="1.7446"/>
1196-      <parameter free="0" max="10.0" min="-10.0" name="ExpfactorS" scale="1.0" value="0.0101"/>
1197-      <parameter free="0" max="5.0" min="0.0" name="Index2" scale="1.0" value="0.6569"/>
1198-      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="1328.1703"/>
731-    <spatialModel type="SkyDirFunction">
732-      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="153.6846"/>
733-      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="32.1733"/>
734-    </spatialModel>
735-  </source>
736:  <source name="4FGL J1015.0+4926" type="PointSource">
737-    <spectrum type="LogParabola">
738-      <parameter free="1" max="1e4" min="1e-4" name="norm" scale="6.176240e-12" value="1.0"/>
739-      <parameter free="0" max="6.0" min="0.0" name="alpha" scale="1.0" value="1.7615"/>
740-      <parameter free="0" max="2.0" min="-1.0" name="beta" scale="1.0" value="0.0440"/>
741-      <parameter free="0" max="1e6" min="1.0" name="Eb" scale="1.0" value="1051.6537"/>
--
1188-      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="165.6730"/>
1189-      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="52.8569"/>
1190-    </spatialModel>
1191-  </source>
1192-  <source name="4FGL J1104.4+3812" type="PointSource">
1193:    <spectrum type="PLSuperExpCutoff4">
1194-      <parameter free="0" max="1e4" min="1e-4" name="Prefactor" scale="1.583387e-11" value="1.0"/>
1195-      <parameter free="0" max="10.0" min="-10.0" name="IndexS" scale="-1.0" value="1.7446"/>
1196-      <parameter free="0" max="10.0" min="-10.0" name="ExpfactorS" scale="1.0" value="0.0101"/>
1197-      <parameter free="0" max="5.0" min="0.0" name="Index2" scale="1.0" value="0.6569"/>
1198-      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="1328.1703"/>

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c '
import sys; sys.path.insert(0,\"engine\")
from fetch import mjd_to_met,met_to_mjd
from astropy.time import Time
print(\"anchor\",mjd_to_met(Time(\"2009-09-02T11:05:08.31\",scale=\"utc\").mjd,\"utc\"))
print(\"sn\",mjd_to_met(57939.0),mjd_to_met(58051.0),met_to_mjd(mjd_to_met(57939.0)),met_to_mjd(mjd_to_met(58051.0)))
print(\"empty_true_day\",mjd_to_met(Time(\"2015-06-01T00:00:00\",scale=\"utc\").mjd),\"hardcoded\",454809600.0,\"mjd_hard\",met_to_mjd(454809600.0))
print(\"GRB code delta\",273582310.32-mjd_to_met(Time(\"2009-09-02T11:05:08.31\",scale=\"utc\").mjd))
print(\"TAI example scale difference sec\",(Time(61200,format=\"mjd\",scale=\"tai\").utc.mjd-61200)*86400)
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 327ms:
anchor 273582310.31
sn 520905605.0 530582405.0 57939.0 58051.0
empty_true_day 454809603.0 hardcoded 454809600.0 mjd_hard 57173.99996527778
GRB code delta 0.009999990463256836
TAI example scale difference sec -36.99999984819442

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c '
import sys,math;sys.path.insert(0,\"engine\")
from connector import _parse_rows,_pick_finite,_pick_id,AlertTarget
rows=[{\"midpointMjdTai\":60001.0,\"ra\":None,\"dec\":float(\"nan\"),\"classification\":None},{\"midpointMjdTai\":None,\"mjd\":60000.5,\"ra\":11.0,\"dec\":-2.0,\"classification\":\"SN Ia\"},{\"midpointMjdTai\":60000.0,\"ra\":12.0,\"dec\":-3.0,\"classification\":\"\"}]
t=_parse_rows(rows,\"x\",\"mock\")
print(t)
print(t.meta)
print(\"id\",_pick_id({\"diaObjectId\":\"170587117705494629\"},(\"diaobjectid\",)))
try: _parse_rows([{\"mjd\":None,\"ra\":1,\"dec\":2}],\"x\",\"mock\")
except Exception as e: print(type(e).__name__,str(e))
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
AlertTarget(name='x', ra=11.0, dec=-2.0, t0_mjd=60000.0, channel='sn', broker='mock', classification='SN Ia', epoch_scale='tai', meta={'matched_keys': {'ra': 'ra', 'dec': 'dec', 'epoch': 'midpointMjdTai', 'classification': 'classification'}, 'epoch_scale': 'tai', 'pos_rows_from_newest': 1, 'n_alerts': 3})
{'matched_keys': {'ra': 'ra', 'dec': 'dec', 'epoch': 'midpointMjdTai', 'classification': 'classification'}, 'epoch_scale': 'tai', 'pos_rows_from_newest': 1, 'n_alerts': 3}
id ('diaObjectId', '170587117705494629')
ValueError mock: no finite epoch in any row; keys seen: ['dec', 'mjd', 'ra']

exec
/bin/zsh -lc "rg -n -C 4 'rerun|hash|manifest|read-only|immutable|gate|provenance' AUDIT_PROTOCOL.md | sed -n '1,300p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
1:# Audit protocol — Codex gate on every milestone (v3)
2-
3-v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
4-(per-run immutability; concrete background invocation).
5-
6-**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
7-
8:## Per-run immutable bundles [N7]
9-
10-Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
11-audit starts (fixes go into the working tree and the NEXT run's bundle — never back
12-into an audited run):
13-
14-1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
15-   PROJECT_BRIEF §9**, plus the audit question.
16-2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
17:3. The artifacts (or, for docs audited in place, their exact paths — pinned by hash).
18:4. `MANIFEST.md` — SHA256 of every audited file and every input/config; exact rerun
19:   commands for every claimed result; environment identification (conda-lock hash /
20-   container tag, fermitools + key package versions); paths to raw outputs backing
21-   every quoted number.
22-5. `codex_findings.md` — written into the run directory by the audit itself; bound to
23-   the bundle by quoting `MANIFEST.md`'s own SHA256 in the invocation prompt.
24-
25-## Running the audit [N9]
26-
27:The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
28-SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
29-Runs exceed 10 min; never use a foreground timeout:
30-
31-```bash
--
42-
43-## Loop
44-
45-Triage findings → fix critical/major, fix-or-document minor → re-run audit in a new
46:`run<K>/` bundle (every run directory kept, immutable) → on PASS, mark the milestone
47-✅ in PROJECT_BRIEF §9 with date + run count.  Each bundle ships an executable
48:`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
49-bundle and arbitrated by Vikas.
50-
51-## Division of labor
52-

exec
/bin/zsh -lc "rg -n 'GRB090902B_r3/(diffrsp|ft2|expmap|ltcube|model\\.xml)|diffuse_sensitivity' audits/M1b_engine/run3/MANIFEST.md audits/M1b_engine/run4/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M1b_engine/run4/MANIFEST.md:26:65de12157f49a9d8541b4c798d248b31b353e2c733c59a1b18964dbc5900d14e  engine/diffuse_sensitivity.py
audits/M1b_engine/run3/MANIFEST.md:90:bcb708f006ef798882aaf310a187f73704088cf491691ed6c71fcebfac99f065  data/runs/GRB090902B_r3/expmap.fits
audits/M1b_engine/run3/MANIFEST.md:91:16daccfc75c3b38e75b69cc5064ef844e1350100c528a346426b30216b21adc8  data/runs/GRB090902B_r3/model.xml
audits/M1b_engine/run3/MANIFEST.md:92:f35007a11a31f8ca20ed6c8839b80dfa3268c85af37afcc28e5737ef98da7fea  data/runs/GRB090902B_r3/diffrsp.fits
audits/M1b_engine/run3/MANIFEST.md:94:e08e6c9c94e413716e15d7204ae1b6001fffcb80c80e5fa59ac551dd1a70d88b  data/runs/GRB090902B_r3/ltcube.fits
audits/M1b_engine/run3/MANIFEST.md:97:cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r3/ft2.fits

exec
/bin/zsh -lc 'shasum -a 256 data/runs/GRB090902B_r3/expmap.fits data/runs/GRB090902B_r3/model.xml data/runs/GRB090902B_r3/diffrsp.fits data/runs/GRB090902B_r3/ltcube.fits data/runs/GRB090902B_r3/ft2.fits audits/M1b_engine/run3/MANIFEST.md' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
bcb708f006ef798882aaf310a187f73704088cf491691ed6c71fcebfac99f065  data/runs/GRB090902B_r3/expmap.fits
16daccfc75c3b38e75b69cc5064ef844e1350100c528a346426b30216b21adc8  data/runs/GRB090902B_r3/model.xml
f35007a11a31f8ca20ed6c8839b80dfa3268c85af37afcc28e5737ef98da7fea  data/runs/GRB090902B_r3/diffrsp.fits
e08e6c9c94e413716e15d7204ae1b6001fffcb80c80e5fa59ac551dd1a70d88b  data/runs/GRB090902B_r3/ltcube.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r3/ft2.fits
518f4485d1b1a4967aa43d5958d49eab687a0ce3649c35219894e45aed449c9f  audits/M1b_engine/run3/MANIFEST.md

exec
/bin/zsh -lc 'test -d data/runs/GRB090902B_r3/pfiles_sens && find data/runs/GRB090902B_r3/pfiles_sens -type f | wc -l || true' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
      60

codex
The artifact hashes and final rerun chronology check out so far: all three logs begin after the last engine edit and show every heavyweight preparation command, not cache reuse. I’m now cross-checking the model formulas and simulation units against the official Fermi definitions, and separately testing whether the disclosed residual/configuration gaps are acceptable under the project’s own fail-closed rules.
web search: 
web search: site:fermi.gsfc.nasa.gov/ssc/data/analysis/scitools PLSuperExpCutoff4 IndexS ExpfactorS XML model definition ...
web search: 
web search: https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/source_models.html
exec
/bin/zsh -lc "rg -a -n -C 4 'PLSuperExpCutoff4|ExpfactorS|IndexS|LogParabola' /Users/salim/anaconda3/envs/threeML/share/fermitools /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages 2>/dev/null | sed -n '1,320p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 723ms:
_Density="6.65693797283e-13" Unc_PowerLaw_Index="0.0649620049852" Unc_Spectral_Index="0.134730181486" Variability_Index="0.0" name="3FGL J0737.2-3233" type="PointSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml:946:    <spectrum normPar="norm" type="LogParabola">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-947-      <parameter error="0.06189648072" free="1" max="100000" min="1e-05" name="norm" scale="1e-11" value="0.6007534038"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-948-      <parameter error="0.1327948576" free="1" max="5" min="-5" name="alpha" scale="1" value="2.288178887"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-949-      <parameter error="1.341364126" free="1" max="10" min="-5" name="beta" scale="0.1" value="5.499698897"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-950-      <parameter free="0" max="100" min="0.01" name="Eb" scale="1000" value="0.7728444641"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1022-      <parameter free="0" max="90" min="-90" name="DEC" scale="1" value="66.4478"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1023-    </spatialModel>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1024-  </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1025-<source Energy_Flux100="7.76501834963e-06" Flux1000="9.09230260824e-10" Flux_Density="4.52672305457e-12" Npred="2267.46969302" Pivot_Energy="803.490729038" PowerLaw_Index="2.52326492886" Spectral_Index="-2.83628173597" TSCurve="37.2385634305" TS_value="86.3019871721" Unc_Energy_Flux100="1.18834778807e-06" Unc_Flux1000="2.22963760708e-10" Unc_Flux_Density="5.45587557907e-13" Unc_PowerLaw_Index="0.0730524236549" Unc_Spectral_Index="0.253672031118" Variability_Index="0.0" name="3FGL J2206.5+6451" type="PointSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml:1026:    <spectrum normPar="norm" type="LogParabola">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1027-      <parameter error="0.06204727158" free="1" max="100000" min="1e-05" name="norm" scale="1e-11" value="0.5131857182"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1028-      <parameter error="0.2370687272" free="1" max="5" min="-5" name="alpha" scale="1" value="2.775396891"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1029-      <parameter error="2.490317906" free="1" max="10" min="-5" name="beta" scale="0.1" value="6.807763084"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1030-      <parameter free="0" max="100" min="0.01" name="Eb" scale="1000" value="0.7683523594"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1034-      <parameter free="0" max="90" min="-90" name="DEC" scale="1" value="64.8565"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1035-    </spatialModel>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1036-  </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1037-<source Energy_Flux100="1.0513170817e-05" Flux1000="1.49593159983e-09" Flux_Density="1.10434975637e-11" Npred="2250.74039648" Pivot_Energy="579.073292821" PowerLaw_Index="2.49531579266" Spectral_Index="-2.2808413224" TSCurve="30.4150458353" TS_value="229.119946656" Unc_Energy_Flux100="9.44565246933e-07" Unc_Flux1000="1.59801170087e-10" Unc_Flux_Density="9.88365505472e-13" Unc_PowerLaw_Index="0.0574251338537" Unc_Spectral_Index="0.101891070512" Variability_Index="158.563" name="3FGL J1315.1-5329" type="PointSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml:1038:    <spectrum normPar="norm" type="LogParabola">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1039-      <parameter error="0.04313906985" free="1" max="100000" min="1e-05" name="norm" scale="1e-11" value="0.4751082112"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1040-      <parameter error="0.09507449368" free="1" max="5" min="-5" name="alpha" scale="1" value="2.507965072"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1041-      <parameter error="0.07899515176" free="1" max="1" min="-0.5" name="beta" scale="1" value="0.3223743723"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1042-      <parameter free="0" max="100" min="0.01" name="Eb" scale="1000" value="0.8236091812"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1091-      <parameter free="0" max="90" min="-90" name="DEC" scale="1" value="63.7738"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1092-    </spatialModel>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1093-  </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1094-<source Energy_Flux100="5.7908597632e-06" Flux1000="6.91848650212e-10" Flux_Density="6.11680612388e-12" Npred="1635.48306247" Pivot_Energy="678.66106343" PowerLaw_Index="2.64714591275" Spectral_Index="-2.60331201368" TSCurve="23.951693357" TS_value="67.0314218714" Unc_Energy_Flux100="1.07616625351e-06" Unc_Flux1000="1.64648454995e-10" Unc_Flux_Density="8.38911537449e-13" Unc_PowerLaw_Index="0.0966546216689" Unc_Spectral_Index="0.260001006456" Variability_Index="0.0" name="3FGL J2221.6+6507" type="PointSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml:1095:    <spectrum normPar="norm" type="LogParabola">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1096-      <parameter error="0.07035383328" free="1" max="100000" min="1e-05" name="norm" scale="1e-11" value="0.510056527"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1097-      <parameter error="0.2613557504" free="1" max="5" min="0" name="alpha" scale="1" value="2.723471665"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1098-      <parameter error="2.427912192" free="1" max="10" min="-10" name="beta" scale="0.1" value="8.807157814"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1099-      <parameter free="0" max="1000" min="0.01" name="Eb" scale="1000" value="0.7265729386"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1103-      <parameter free="0" max="90" min="-90" name="DEC" scale="1" value="65.1273"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1104-    </spatialModel>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1105-  </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1106-<source Energy_Flux100="7.3998231783e-06" Flux1000="1.10354883673e-09" Flux_Density="6.97350191748e-12" Npred="1916.11104931" Pivot_Energy="739.946571182" PowerLaw_Index="2.3918841681" Spectral_Index="-2.53174790865" TSCurve="45.8951148354" TS_value="83.1905841795" Unc_Energy_Flux100="1.04288640509e-06" Unc_Flux1000="1.97380520654e-10" Unc_Flux_Density="8.17021391451e-13" Unc_PowerLaw_Index="0.0829507450887" Unc_Spectral_Index="0.216713661232" Variability_Index="0.0" name="3FGL J2221.7+6318" type="PointSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml:1107:    <spectrum normPar="norm" type="LogParabola">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1108-      <parameter error="0.05001915534" free="1" max="100000" min="1e-05" name="norm" scale="1e-11" value="0.3996682909"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1109-      <parameter error="0.2161027182" free="1" max="5" min="0" name="alpha" scale="1" value="2.920997048"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1110-      <parameter error="0.8709155242" free="1" max="10" min="-10" name="beta" scale="0.1" value="9.532316886"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1111-      <parameter free="0" max="1000" min="0.01" name="Eb" scale="1000" value="0.9075524841"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1115-      <parameter free="0" max="90" min="-90" name="DEC" scale="1" value="63.303"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1116-    </spatialModel>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1117-  </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1118-<source Energy_Flux100="1.07167043712e-05" Flux1000="1.51668521189e-09" Flux_Density="1.1666994169e-11" Npred="3021.9645958" Pivot_Energy="574.932298679" PowerLaw_Index="2.52009649915" Spectral_Index="-2.27770154234" TSCurve="29.5790001764" TS_value="175.561777866" Unc_Energy_Flux100="1.07307642732e-06" Unc_Flux1000="1.74191501223e-10" Unc_Flux_Density="1.13993374029e-12" Unc_PowerLaw_Index="0.0579683565281" Unc_Spectral_Index="0.117964261599" Variability_Index="0.0" name="3FGL J2233.1+6542" type="PointSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml:1119:    <spectrum normPar="norm" type="LogParabola">
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1120-      <parameter error="0.08865527168" free="1" max="100000" min="1e-05" name="norm" scale="1e-11" value="0.9045481626"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1121-      <parameter error="0.1103314543" free="1" max="5" min="0" name="alpha" scale="1" value="2.352884766"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/pyBurstAnalysisGUI/gll_psc_v16.xml-1122-      <parameter error="0.865422235" free="1" max="10" min="-5" name="beta" scale="0.1" value="3.4198869"/>

exec
/bin/zsh -lc "find /Users/salim/anaconda3/envs/threeML -type f \\( -name '*.so' -o -name '*.dylib' \\) -print0 | xargs -0 rg -a -l 'PLSuperExpCutoff4' 2>/dev/null | sed -n '1,120p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 552ms:
/Users/salim/anaconda3/envs/threeML/lib/libLikelihood.dylib

exec
/bin/zsh -lc "strings /Users/salim/anaconda3/envs/threeML/lib/libLikelihood.dylib | rg -n -C 8 'PLSuperExpCutoff4|ExpfactorS|IndexS|LogParabola' | sed -n '1,260p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
90-N10Likelihood6HistNDE
91-N10Likelihood12LikeExposureE
92-@N10Likelihood11LogGaussianE
93-9Y>)
94-N10Likelihood7LogLikeE
95-N10Likelihood6SrcArgE
96-N10Likelihood9LogNormalE
97-?333333
98:?N10Likelihood11LogParabolaE
99-N10Likelihood7MapBaseE
100-N10Likelihood16MapCubeFunction2E
101-Q@N10Likelihood7MeanPsf3PsfE
102-N10Likelihood22MultipleBrokenPowerLawE
103-N10Likelihood5NpredE
104-MbP?#B
105-;N10Likelihood13OneSourceFuncE
106-N10Likelihood17PiecewisePowerLawE
--
271-Using default value of 
272- for parameter 
273-SkyDirFunction
274-RadialDisk
275-SpatialMap
276-RadialGaussian
277-BandFunction
278-GaussianError
279:LogParabola
280-LogGaussian
281-LogNormal
282-LogNormalLog
283-MapCubeFunction
284-RadialProfile
285-PowerLaw2
286-BrokenPowerLaw2
287-BrokenPowerLaw3
--
291-SmoothDoubleBrokenPowerLaw
292-FileFunction
293-ExpCutoff
294-ExpCutoffSEDPeak
295-BPLExpCutoff
296-PLSuperExpCutoff
297-PLSuperExpCutoff2
298-PLSuperExpCutoff3
299:PLSuperExpCutoff4
300-DMFitFunction
301-EblAtten::PowerLaw2
302-EblAtten::BrokenPowerLaw2
303:EblAtten::LogParabola
304-EblAtten::BandFunction
305-EblAtten::SmoothBrokenPowerLaw
306-EblAtten::FileFunction
307-EblAtten::ExpCutoff
308-EblAtten::BPLExpCutoff
309-EblAtten::PLSuperExpCutoff
310-EblAtten::PLSuperExpCutoff2
311-EblAtten::PLSuperExpCutoff3
312:EblAtten::PLSuperExpCutoff4
313-EblAtten::BrokenPowerLaw3
314-EblAtten::ExpCutoffSEDPeak
315-EnergyBand::PowerLaw2
316-EnergyBand::BrokenPowerLaw2
317:EnergyBand::LogParabola
318-EnergyBand::BandFunction
319-EnergyBand::SmoothBrokenPowerLaw
320-EnergyBand::FileFunction
321-EnergyBand::ExpCutoff
322-EnergyBand::BPLExpCutoff
323-EnergyBand::PLSuperExpCutoff
324-EnergyBand::PLSuperExpCutoff2
325-EnergyBand::PLSuperExpCutoff3
326:EnergyBand::PLSuperExpCutoff4
327-EnergyBand::BrokenPowerLaw3
328-EnergyBand::ExpCutoffSEDPeak
329-ScaleFactor::FileFunction
330-ScaleFactor::PowerLaw2
331-ScaleFactor::PLSuperExpCutoff
332-ScaleFactor::PLSuperExpCutoff2
333-ScaleFactor::PLSuperExpCutoff3
334:ScaleFactor::PLSuperExpCutoff4
335-ScaleFactor::BrokenPowerLaw2
336-ScaleFactor::BrokenPowerLaw3
337:ScaleFactor::LogParabola
338-ScaleFactor::BandFunction
339-ScaleFactor::SmoothBrokenPowerLaw
340-ScaleFactor::ExpCutoff
341-ScaleFactor::ExpCutoffSEDPeak
342-ScaleFactor::BPLExpCutoff
343-ScaleFactor::Gaussian
344-integral method not implemented for 
345-evfile
--
953-LOGLIKE_CATCH_NEG_PROB
954-negative probability density for this event.
955-Diffuse
956-SourceModel::createCountsMap needs to be 
957-reimplemented in this subclass.
958-Log10_Mean
959-Log10_Sigma
960-LogNormal::derivByParam
961:LogParabola::derivByParam
962-MapBase
963-readFitsFile
964-File not found: 
965-MapBase::readFitsFile: creating WcsMap2 object
966-deleteMap
967-MapBased::deleteMap: 
968-Unrecognized projection type for MapBase::getDiffRespLimits 
969-MapBase::getDiffRespLimits_healpix doesn't work for HEALPix projectionsUse WCS-based projection instead
--
1032-computeExposure
1033-Computing exposure at (
1034-energy dispersion handling disabled
1035-PowerLaw2::derivByParam: attempt to take derivative wrt a fixed parameter.
1036-Cutoff
1037-PowerLawSuperExpCutoff::derivByParam
1038-Expfactor
1039-PowerLawSuperExpCutoff2::derivByParam
1040:IndexS
1041-Expfactor2
1042-PowerLawSuperExpCutoff3::derivByParam
1043:ExpfactorS
1044-PowerLawSuperExpCutoff4::derivByParam
1045-ProjMap
1046-ProjMap: extrapolated beyond the maximum 
1047-energy for map cube file 
1048- times.
1049-ProjMap: Projection is not initialized
1050-ProjMap::skyDir 
1051-ProjMap: Requested energy index is out-of-range.

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb PFILES='data/runs/SN2017egm_W2_r4/pfiles;/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles' /Users/salim/anaconda3/envs/threeML/bin/python -c '
import pyLikelihood as p
print([x for x in dir(p) if \"Function\" in x or \"Factory\" in x or \"Source\" in x][:200])
print([x for x in dir(p) if \"Super\" in x or \"Parabola\" in x])
'" in /Users/salim/Desktop/Projects/RubinLAT
 exited 134 in 106ms:
libc++abi: terminating due to uncaught exception of type std::runtime_error: File not found: /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/caldb/software/tools/alias_config.fits

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb PFILES='data/runs/SN2017egm_W2_r4/pfiles;/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles' /Users/salim/anaconda3/envs/threeML/bin/python -c '
import pyLikelihood as p
print([x for x in dir(p) if \"Function\" in x or \"Factory\" in x or \"Source\" in x][:200])
print([x for x in dir(p) if \"Super\" in x or \"Parabola\" in x])
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
['AppHelpers_addFunctionPrototypes', 'CompositeSource', 'CompositeSource_cast', 'DMFitFunction', 'DiffuseSource', 'DiffuseSource_cast', 'FileFunction', 'FileFunction_cast', 'Function', 'FunctionFactory', 'FunctionTest', 'MapCubeFunction2', 'OneSourceFunc', 'OptimizerFactory', 'OptimizerFactory_instance', 'PointSource', 'PointSource_cast', 'PointSource_computeExposureWithHyperCube', 'ResponseFunctions', 'SkyDirFunction', 'Snapshot_Source', 'Snapshot_Source_compare_ancillary', 'Snapshot_Source_compare_norm', 'Snapshot_Source_compare_priors', 'Snapshot_Source_compare_spatial', 'Snapshot_Source_compare_spectral', 'Snapshot_Source_deep_copy_param_map', 'Snapshot_Source_delete_map', 'Snapshot_Source_extract_ancillary', 'Snapshot_Source_extract_norm', 'Snapshot_Source_extract_spatial', 'Snapshot_Source_extract_spectral', 'Snapshot_Source_parameter_status', 'Snapshot_Source_print_param', 'Snapshot_Source_print_param_map', 'Snapshot_Source_print_string_map', 'Source', 'SourceFactory', 'SourceFactory_funcFactory', 'SourceMap', 'SourceMapCache', 'SourceMap_fill_full_model', 'SourceMap_fill_sparse_model', 'SourceModel', 'Source_sourceTypeName', 'SpatialFunction', 'TestSourceModelCache', 'TestSourceModelCacheVector', 'addSourceCounts', 'constrainSourceNorms_current', 'constrainSourceNorms_valuesAndCovs', 'extractModelFromSource', 'freezeSourceParams', 'haveMapCubeFunction', 'makePointSourceMap', 'makePointSourceMap_healpix', 'makePointSourceMap_wcs']
['LogParabola', 'PowerLawSuperExpCutoff', 'PowerLawSuperExpCutoff2', 'PowerLawSuperExpCutoff3', 'PowerLawSuperExpCutoff4']

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb PFILES='data/runs/SN2017egm_W2_r4/pfiles;/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles' /Users/salim/anaconda3/envs/threeML/bin/python -c '
import pyLikelihood as p
for cls in (p.LogParabola,p.PowerLawSuperExpCutoff4):
 try: f=cls()
 except Exception as e: print(cls,e); continue
 print(type(f),dir(f)[:120])
 try: print(\"names\",f.getParamNames())
 except Exception as e: print(\"get names\",e)
 try: print(\"generic\",f.genericName())
 except Exception as e: print(\"generic\",e)
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
<class 'pyLikelihood.LogParabola'> ['__call__', '__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__swig_destroy__', '__weakref__', 'argType', 'clone', 'derivByParam', 'derivative', 'genericName', 'getDerivs', 'getFreeDerivs', 'getFreeParamNames', 'getFreeParamValues', 'getFreeParams', 'getName', 'getNumFreeParams', 'getNumParams', 'getParam', 'getParamNames', 'getParamValue', 'getParamValues', 'getParams', 'integral', 'nested_function', 'normPar', 'parameter', 'rescale', 'scalingFunction', 'setFreeParamValues', 'setFreeParamValues_', 'setName', 'setParam', 'setParamAlwaysFixed', 'setParamValues', 'setParamValues_', 'setParams', 'setScalingFunction', 'this', 'thisown']
get names getParamNames() missing 1 required positional argument: 'names'
generic LogParabola
<class 'pyLikelihood.PowerLawSuperExpCutoff4'> ['__call__', '__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__swig_destroy__', '__weakref__', 'argType', 'clone', 'derivByParam', 'derivative', 'genericName', 'getDerivs', 'getFreeDerivs', 'getFreeParamNames', 'getFreeParamValues', 'getFreeParams', 'getName', 'getNumFreeParams', 'getNumParams', 'getParam', 'getParamNames', 'getParamValue', 'getParamValues', 'getParams', 'integral', 'nested_function', 'normPar', 'parameter', 'rescale', 'scalingFunction', 'setFreeParamValues', 'setFreeParamValues_', 'setName', 'setParam', 'setParamAlwaysFixed', 'setParamValues', 'setParamValues_', 'setParams', 'setScalingFunction', 'this', 'thisown']
get names getParamNames() missing 1 required positional argument: 'names'
generic PLSuperExpCutoff4

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb PFILES='data/runs/SN2017egm_W2_r4/pfiles;/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles' /Users/salim/anaconda3/envs/threeML/bin/python -c '
import pyLikelihood as p
for cls in (p.LogParabola,p.PowerLawSuperExpCutoff4):
 f=cls(); names=p.StringVector(); f.getParamNames(names); print(f.genericName(),list(names),f.getNumParams())
 for n in names:
  q=f.getParam(n); print(n,\"value\",q.getValue(),\"scale\",q.getScale(),\"true\",q.getTrueValue(),\"bounds\",q.getBounds(),\"free\",q.isFree())
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
LogParabola ['norm', 'alpha', 'beta', 'Eb'] 4
norm value 1.0 scale 1.0 true 1.0 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
alpha value 1.0 scale 1.0 true 1.0 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
beta value 2.0 scale 1.0 true 2.0 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
Eb value 100.0 scale 1.0 true 100.0 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
PLSuperExpCutoff4 ['Prefactor', 'IndexS', 'Scale', 'ExpfactorS', 'Index2'] 5
Prefactor value 1.0 scale 1.0 true 1.0 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
IndexS value -1.5 scale 1.0 true -1.5 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
Scale value 1000.0 scale 1.0 true 1000.0 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free False
ExpfactorS value 0.4 scale 1.0 true 0.4 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True
Index2 value 0.5 scale 1.0 true 0.5 bounds (-3.4028234663852886e+38, 3.4028234663852886e+38) free True

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c '
from astropy.io import fits
p=\"/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit\"
with fits.open(p) as h:
 x=h[\"LAT_Point_Source_Catalog\"]
 for i,n in enumerate(x.columns.names,1):
  if n.startswith((\"LP_\",\"PLEC_\",\"PL_\",\"Pivot\")):
   print(i,n,x.columns[i-1].format,x.columns[i-1].unit,x.header.get(f\"TCOMM{i}\"),x.header.get(f\"TDISP{i}\"))
 for c in x.header.cards:
  if any(q in str(c).lower() for q in (\"superexp\",\"logparab\",\"expfactor\",\"indexs\")): print(c)
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 151ms:
16 Pivot_Energy E MeV None F10.2
22 PL_Flux_Density E ph cm-2 MeV-1 s-1 None E10.4
24 PL_Index E None None F8.4
26 LP_Flux_Density E ph cm-2 MeV-1 s-1 None E10.4
28 LP_Index E None None F8.4
30 LP_beta E None None F8.4
32 LP_SigCurv E None None F8.3
33 LP_EPeak E MeV None F10.2
35 PLEC_Flux_Density E ph cm-2 MeV-1 s-1 None E10.4
37 PLEC_IndexS E None None F8.4
39 PLEC_ExpfactorS E None None F8.5
41 PLEC_Exp_Index E None None F8.4
43 PLEC_SigCurv E None None F8.3
44 PLEC_EPeak E MeV None F10.2
TTYPE26 = 'LP_Flux_Density'    / Column name for LogParabola_Flux_Density       
TTYPE27 = 'Unc_LP_Flux_Density' / Column name for Unc_LogParabola_Flux_Density  
TTYPE28 = 'LP_Index'           / Column name for LogParabola_Index              
TTYPE29 = 'Unc_LP_Index'       / Column name for Unc_LogParabola_Index          
TTYPE30 = 'LP_beta '           /   Column name for LogParabola_beta             
TTYPE31 = 'Unc_LP_beta'        / Column name for Unc_LogParabola_beta           
TTYPE33 = 'LP_EPeak'           / Column name for LogParabola_EPeak              
TTYPE34 = 'Unc_LP_EPeak'       / Column name for Unc_LogParabola_EPeak          
TTYPE35 = 'PLEC_Flux_Density'  / Column name for PLSuperExpCutoff4_Flux_Density 
TTYPE36 = 'Unc_PLEC_Flux_Density' / Column name for Unc_PLSuperExpCutoff4_Flux_D
TTYPE37 = 'PLEC_IndexS'        / Column name for PLSuperExpCutoff4_IndexS       
TUCD37  = 'spect.index'        / UCD for PLEC_IndexS                            
TLMIN37 =              0.00000 / Minimum value for PLEC_IndexS                  
TLMAX37 =              5.00000 / Maximum value for PLEC_IndexS                  
TTYPE38 = 'Unc_PLEC_IndexS'    / Column name for Unc_PLSuperExpCutoff4_IndexS   
TUCD38  = 'spect.index;stat.error' / UCD for Unc_PLEC_IndexS                    
TLMIN38 =              0.00000 / Minimum value for Unc_PLEC_IndexS              
TLMAX38 =              5.00000 / Maximum value for Unc_PLEC_IndexS              
TTYPE39 = 'PLEC_ExpfactorS'    / Column name for PLSuperExpCutoff4_ExpfactorS   
TLMIN39 =             -1.00000 / Minimum value for PLEC_ExpfactorS              
TLMAX39 =              5.00000 / Maximum value for PLEC_ExpfactorS              
TTYPE40 = 'Unc_PLEC_ExpfactorS' / Column name for Unc_PLSuperExpCutoff4_Expfacto
TTYPE41 = 'PLEC_Exp_Index'     / Column name for PLSuperExpCutoff4_Exp_Index    
TTYPE42 = 'Unc_PLEC_Exp_Index' / Column name for Unc_PLSuperExpCutoff4_Exp_Index
TTYPE44 = 'PLEC_EPeak'         / Column name for PLSuperExpCutoff4_EPeak        
TTYPE45 = 'Unc_PLEC_EPeak'     / Column name for Unc_PLSuperExpCutoff4_EPeak    

exec
/bin/zsh -lc "find /Users/salim/Desktop/Projects/LAT_Localization_Systematics /Users/salim/Desktop/Projects/RubinLAT -type f \\( -iname '*4fgl*' -o -iname '*gll_psc*' -o -iname '*dr4*' \\) -print | sed -n '1,200p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/__pycache__/add_4fgl.cpython-39.pyc
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/code/add_4fgl.py
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit
/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/__pycache__/add_4fgl.cpython-39.pyc
/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py

exec
/bin/zsh -lc "rg -n -i -C 5 'm\\"'^.?2|m-2|square meter|flux.*unit|units.*flux|photons/m'"' /Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt /Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/observationSim /Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml | sed -n '1,300p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-9-</source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-10-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-11-<!-- MapCube source model -->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-12-   <source name="DC2_GALPROP_diffuse">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-13-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:14:<!-- Total photon flux from the map (#/m^2/s) = 18.58 from 10 MeV-655 GeV
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-15-     Fits file (plate-carree only) = GP_gamma.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-16--->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-17-         <SpectrumClass name="MapCube"
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-18-          params="18.58, $(EXTFILESSYS)/galdiffuse/GP_gamma.fits"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-19-         <use_spectrum frame="galaxy"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-21-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-22-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-23-<!-- MapSource version of the Galactic Diffuse model -->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-24-   <source name="Galactic_diffuse_0">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-25-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:26:<!-- Total photon flux from the map (#/m^2/s) = 17.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-27-     Photon spectral index = 2.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-28-     Fits file (plate-carree only) = $(EXTFILESSYS)/galdiffuse/EGRET_diffuse_gal.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-29-     Minimum photon energy (MeV) = 30.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-30-     Maximum photon energy (MeV) = 2e5
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-31--->
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-36-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-37-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-38-<!-- MapSource version of the Galactic Diffuse model -->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-39-   <source name="Galactic_diffuse">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-40-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:41:<!-- Total photon flux from the map (#/m^2/s) = 17.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-42-     Photon spectral index = 2.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-43-     Fits file (plate-carree only) = $(EXTFILESSYS)/galdiffuse/EGRET_diffuse_gal.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-44-     Minimum photon energy (MeV) = 30.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-45-     Maximum photon energy (MeV) = 2e5
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-46--->
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-51-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-52-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-53-<!-- Map with spectral variation -->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-54-   <source name="map_cube_source_0">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-55-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:56:<!-- Total photon flux from the map (#/m^2/s) = 1.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-57-     Fits file (plate-carree only) = test_image.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-58--->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-59-         <SpectrumClass name="MapCube"
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-60-          params="flux=1.,fitsFile=$(GENERICSOURCESDATAPATH)/test_image.fits"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-61-         <use_spectrum frame="galaxy"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-62-      </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-63-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-64-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-65-   <source name="map_cube_source">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-66-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:67:<!-- Total photon flux from the map (#/m^2/s) = 1.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-68-     Fits file (plate-carree only) = test_image.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-69--->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-70-         <SpectrumClass name="MapCube"
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-71-          params="1., $(GENERICSOURCESDATAPATH)/test_image.fits"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-72-         <use_spectrum frame="galaxy"/>
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-78-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-79-<!-- This is a top-hat function that is "on" with a power-law spectrum 
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-80-     and constant flux during a specified time interval.  Outside of 
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-81-     this interval, the flux is zero.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-82-     Here are the entries in the params string:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:83:     Photon flux during active interval (#/m^2/s) = 10.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-84-     Photon spectral index = 2.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-85-     start time (s) = 1e3
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-86-     stop time (s) = 1.1e3
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-87-     minimum energy of incident spectrum (MeV) = 30  (optional, defaults to 30)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-88-     maximum energy (MeV) 2e5 (defaults to 1e5)
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-99-     flux, to provide a light curve template during "on" phase over
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-100-     the specified time interval.  The time is stretched to match
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-101-     the length of the specified interval and the fluxes are rescaled
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-102-     to match the given mean flux.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-103-     The params string entries:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:104:     Mean photon flux during active interval (#/m^2/s) = 100.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-105-     Photon spectral index = 2.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-106-     start time (s) = 1e3
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-107-     stop time (s) = 1.1e3
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-108-     template file name = $(GENERICSOURCESDATAPATH)/CrabTemplate.dat
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-109-     minimum energy of incident spectrum (MeV) = 30 (defaults to 30)
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-133-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-134-   <source name="periodic_source">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-135-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-136-<!-- A periodic source with sinusoidal modulation. No barycenter decorrection.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-137-     The params string entries:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:138:     Mean photon flux (#/m^2/s) = 0.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-139-     photon spectral index = 2.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-140-     period (s) = 1e3
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-141-     modulation amplitude = 1 (default 0.5)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-142-     phase offset (on unit interval) = 0.75 (default 0)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-143-     minimum photon energy = 30 (default 30)
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-151-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-152-   <source name="Crab_Pulsar">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-153-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-154-<!-- A periodic source with a template light curve.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-155-     The params string entries:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:156:     Mean photon flux (#/m^2/s) = 0.154
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-157-     photon spectral index = 2.19
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-158-     period (s) = 0.0333
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-159-     pdot (s/s) = 4.24e-13
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-160-     time of zero epoch (s) = 0
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-161-     template light curve file = $(GENERICSOURCESDATAPATH)/CrabTemplate.dat"
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-178-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-179-   <source name="gaussian_source">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-180-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-181-<!-- An extended source with events distributed as a 2D Gaussian.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-182-        The params string entries:
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:183:        Source photon flux (#/m^2/s) = 0.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-184-        photon spectral index = 2.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-185-        RA of Gaussian peak (degrees) = 45.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-186-        Dec of Gaussian peak (degrees) = 30.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-187-        Semi-major axis 1 sigma (degrees) = 3.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-188-        Semi-minor axis 1 sigma (degrees) = 0.5
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-197-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-198-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-199-   <source name="Extragalactic_diffuse">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-200-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-201-<!-- Isotropic diffuse source.
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:202:     flux (#/m^2/s/sr) = 10.7
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-203-     photon index = 2.1
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-204-     minimum photon energy = 20 (default 30)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-205-     maximum photon energy = 2e5 (default 1e5)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-206--->
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-207-         <SpectrumClass name="Isotropic"
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-211-   </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-212-
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-213-   <source name="spectral_transient">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-214-      <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-215-<!-- 
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml:216:     mean flux = 0.1 (#/m^2/s) 
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-217-     start time = 0 (MET s)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-218-     stop time = 1e4 (MET s)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-219-     template file name = $(GENERICSOURCESDATAPATH)/testTemplate.dat
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-220-     emin = 20 (MeV, this is the default)
/Users/salim/anaconda3/envs/threeML/share/fermitools/xml/fermi/genericSources/source_library.xml-221-     emax = 2e5 (MeV, default)
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-244-    1) Power Law
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-245-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-246-    An example of how to generate a source model file to simulate 3C279
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-247-    (Ra=193.98, Dec=-5.82) with a power law spectrum with a photon spectral
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-248-    index of 1.96 and an integrated flux (from 20 MeV to 20 GeV) of
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:249:    3.48e-4 m^-2s^-1 is given below:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-250-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-251-    <source_library title="example_3C279">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-252-     <source name="_3C279" flux="3.48e-4">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-253-            <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-254-               <particle name="gamma">
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-295-    3C279_srcIds.txt (an ASCII file with the summary information). The
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-296-    minimum and maximum energy values for the simulation are the default
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-297-    values in this case. If you enter emin=30 in the command line as
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-298-    input, then the resulted events will have an energy larger that 30
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-299-    MeV. But the expected integrated flux between 20 MeV and 200000 MeV
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:300:    will be the one that is in the source model file: 3.48e-4 m^-2s^-1.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-301-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-302-    That last example could be also run in the command line as follows:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-303-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-304-    >gtobssim infile=src_sim.xml srclist=sources.dat \
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-305-     scfile=spacecraft_data_file.fits evroot=3C279 simtime=2592000 \
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-323-        </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-324-      </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-325-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-326-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-327-    The total integrated flux between 20 and 200000 MeV is, in this case,
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:328:    5e-4 m^-2s^-1. The photon spectral index is 1.80 between 20 MeV and
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-329-    1000 MeV (the break in the spectra) and 2.30 between 1000 MeV and
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-330-    200000 MeV.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-331-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-332-    This source model file could be obtained using directly model editor
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-333-    (see model editor tool).
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-382-            </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-383-         </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-384-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-385-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-386-    The parameters are:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:387:    - Total flux in units of m^-2 s^-1
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-388-    - Photon spectral index such that  dN/dE~E^-/Gamma
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-389-    - Source centroid J2000 right ascension in degrees.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-390-    - Source centroid J2000 declination in degrees.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-391-    - Semi-major axis of the 68% CL contour in degrees (default: 1).
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-392-    - Semi-minor axis of the 68% CL contour in degrees (default: 1).
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-448-            </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-449-         </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-450-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-451-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-452-    The parameters are:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:453:    - Average flux in units of  m^-2 s^-1.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-454-    - Photon spectral index such that  dN/dE ~E^-\Gamma
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-455-    - Source period in seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-456-    - Amplitude of the sinusoidal modulation (default: 0.5).
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-457-    - Phase offset specified on the unit interval (default: 0).
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-458-    - Minimum photon energy in MeV (default: 30)
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-514-        </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-515-      </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-516-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-517-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-518-    The parameters are:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:519:    - Average flux in units of  m^-2 s^-1.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-520-    - Photon spectral index such that  dN/dE~E-\gamma
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-521-    - Pulsar period in seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-522-    - Time derivative of the pulsar period in ss^-1
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-523-    - Reference epoch in MET seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-524-    - Filename of the ASCII light curve template. The file should consist of
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-581-            </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-582-         </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-583-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-584-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-585-    The parameters are:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:586:    - Flux while in the active state in units of  m^-2 s^-1,
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-587-    - Photon spectral index such that dN/dE~E^-Gamma
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-588-    - Start time of the active state in MET seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-589-    - Stop time of the active state in MET seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-590-    - Minimum photon energy in MeV (default = 30)
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-591-    - Maximum photon energy in MeV (default = 1e5)
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-642-            </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-643-         </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-644-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-645-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-646-    The parameters are:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:647:    - Mean flux during the active state in units of  m^-2s^-1
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-648-    - Start time of the active state in MET seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-649-    - Stop time of the active state in MET seconds.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-650-    - Filename of the light curve template. May be ASCII or FITS.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-651-    - Minimum photon energy in MeV (default: 20).
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-652-    - Maximum photon energy in MeV (default: 2e5).
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-698-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-699-    The recommended diffuse model is simulated using the following xml file:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-700-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-701-    <source name="GalacticDiffuse_v06">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-702-    <!-- This is v06 of the diffuse emission model that is recommended by the Diffuse Group.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:703:    Total photon flux from the map (#/m^2/s) = 6.508 over the whole
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-704-    energy range of the MapCube file  -->
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-705-       <spectrum escale="MeV">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-706-         <SpectrumClass name="MapCube" params="flux=6.508,fitsFile=$(FERMI_DIR)/refdata/fermi/galdiffuse/gll_iem_v06.fits"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-707-         <use_spectrum frame="galaxy"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-708-       </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-709-    </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-710-         <!-- This is the isotropic diffuse spectrum that is recommended by the
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-711-              the diffuse group for P6V3 FRONT + BACK; integrated
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:712:              flux below is 6.508 ph m^-2 s^-1 [Note units]
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-713-    	  When a flux of 0 is given integral is calculated automatically and used.
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-714-    				-->
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-715-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-716-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-717-    <source name="IsotropicDiffuse">
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-754-          <use_spectrum frame="galaxy"/>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-755-      </spectrum>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-756-     </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-757-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-758-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:759:    In the example above the total photon flux from the map is (#/m^2/s) =
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-760-    26.56; the Photon spectral index is 2.1; the minimum photon energy is 30
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-761-    MeV; and the maximum photon energy is 2x10^5 MeV.  The fits file
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-762-    EGRET_diffuse_gal.fits is the EGRET interstellar emission model (basically that
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-763-    of Hunter et al.  ApJ 481 pag 205 1997), which is available in the Science
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-764-    Tools distribution in "$(FERMI_DIR)/refdata/fermi/galdiffuse" directory.
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-808-       </source>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-809-    </source_library>
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-810-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-811-    The MapCube source has only 2 parameters in its specification: Total
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-812-    photon flux from the map, integrated over the energy range of the cube
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:813:    (#/m^2/s) and the Fits file of cube. Note that MapCube requires that
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-814-    the input FITS files contain a binary table extension called
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-815-    'ENERGIES' that defines the energy of each of the spatial planes in
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-816-    the cube. The units of the map are differential intensity (e.g.,
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:817:    photons cm^-2 s^-1 MeV^1 sr^-1), although the integral value is
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-818-    renormalized by whatever total photon flux is specified in the
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-819-    specification of the source. Note that GP_gamma.fits does not contain
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-820-    extragalactic diffuse emission. See next section for an example of how
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-821-    to simulate the extragalactic background. This file is available in
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-822-    the Fermitools distribution in "$(FERMI_DIR)/refdata/fermi/galdiffuse" directory.
--
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-852-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-853-    2b) Other Extragalactic Emission Model:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-854-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-855-    The source model file below implements the extragalactic diffuse
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-856-    inferred by EGRET (Sreekumar et al. ApJ 494 pag 523 1998). The flux
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:857:    has units of photons m^-2 s^-1 integrated between Emin and Emax. The
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-858-    photon spectral index is gamma, i.e., dN/dE = Const*E -gamma .
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-859-
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-860-    <source_library title="extragalactic_back">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-861-        <source name="Extragalactic_Diffuse" flux="0.545">
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt-862-          <spectrum escale="MeV">
--

web search: 
web search: Fermi Science Tools PLSuperExpCutoff4
web search: 
web search: 
web search: 
web search: site:fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog PLEC_IndexS PLEC_ExpfactorS ...
web search: 
web search: 
web search: 
web search: 
web search: 
web search: 'def CO4spec'
context compacted
codex
The archived numbers and the three final gate payloads are internally consistent so far. I’m now pressure-testing the “fail closed” paths themselves—especially UL diagnostics and covariance quality—because a passing fixture can still conceal a gate that accepts malformed results.
exec
/bin/zsh -lc "rg -n \"residual|goodness|covariance|covar|peak_fitstatus|ul_flux|all_frozen|ul_frac|flux_emin|flux_emax\" engine audits/M1b_engine/run4 --glob '*.py' --glob '*.md' --glob '*.json'
nl -ba engine/rubinlat_search.py | sed -n '105,225p'
rg -n \"def calc_int|peak_fitstatus|all_frozen|ul_frac|flux_emin|flux_emax|ul_flux\" audits/M1b_engine/run4 -g 'IntegralUpperLimit.py' -g '*.py'" in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
audits/M1b_engine/run4/SPEC.md:23:| F4 profiles.py not sole source | prep snapshot now serialized for both channels; residual duplication DISCLOSED not claimed fixed (#27a). |
audits/M1b_engine/run4/SPEC.md:24:| F5 fit-quality exemption too broad, no covariance | exemption narrowed to target normalization at lower bound on the UL path only; covariance availability + finite-error checks added; injected-fit quality serialized (#22). |
audits/M1b_engine/run4/SPEC.md:25:| F6 UL diagnostics default-to-success | missing `peak_fitstatus` now fails; flux/energy diagnostics must be finite (#23). |
engine/profiles.py:47:    # sigma_sys covariates: from gtsrcprob photons with P > this threshold;
engine/profiles.py:48:    # if srcprob fails, sigma_sys is OMITTED (never proxy covariates)
engine/regress_sn2017egm.py:69:    cov_ok = fq.get("covariance_available", False)
audits/M1b_engine/run4/codex_findings.md:60:_fit_with_status, srcprob_covariates, _pick_finite, the astropy time-scale
audits/M1b_engine/run4/codex_findings.md:79:narrowed at-bound exemption and the covariance/finite-error checks; (d) that
audits/M1b_engine/run4/codex_findings.md:112:| F4 profiles.py not sole source | prep snapshot now serialized for both channels; residual duplication DISCLOSED not claimed fixed (#27a). |
audits/M1b_engine/run4/codex_findings.md:113:| F5 fit-quality exemption too broad, no covariance | exemption narrowed to target normalization at lower bound on the UL path only; covariance availability + finite-error checks added; injected-fit quality serialized (#22). |
audits/M1b_engine/run4/codex_findings.md:114:| F6 UL diagnostics default-to-success | missing `peak_fitstatus` now fails; flux/energy diagnostics must be finite (#23). |
audits/M1b_engine/run4/codex_findings.md:181:7. **sigma_sys covariates** now follow the calibration's definition
audits/M1b_engine/run4/codex_findings.md:297:    the UL path (`target_norm_lower_exempt`). Added: covariance availability
audits/M1b_engine/run4/codex_findings.md:301:    NOT implemented: residual-based goodness-of-fit diagnostics.
audits/M1b_engine/run4/codex_findings.md:303:23. **UL diagnostics fail closed (codex r3 F6):** a missing `peak_fitstatus`
audits/M1b_engine/run4/codex_findings.md:304:    is now a failure rather than a default success, and `ul_flux` /
audits/M1b_engine/run4/codex_findings.md:305:    `flux_emin` / `flux_emax` must be finite.
audits/M1b_engine/run4/codex_findings.md:324:    ANALYZED files verify). (c) No residual goodness-of-fit test. (d) The
audits/M1b_engine/run4/codex_findings.md:522:{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}
audits/M1b_engine/run4/codex_findings.md:524:{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
audits/M1b_engine/run4/codex_findings.md:526:{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
audits/M1b_engine/run4/codex_findings.md:1045:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run4/codex_findings.md:1055:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run4/codex_findings.md:1098:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run4/codex_findings.md:1108:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run4/codex_findings.md:1197:- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.
audits/M1b_engine/run4/codex_findings.md:1205:- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.
audits/M1b_engine/run4/codex_findings.md:1209:- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).
audits/M1b_engine/run4/codex_findings.md:1247:| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
audits/M1b_engine/run4/codex_findings.md:1252:| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
audits/M1b_engine/run4/codex_findings.md:1279:- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.
audits/M1b_engine/run4/codex_findings.md:1287:- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.
audits/M1b_engine/run4/codex_findings.md:1291:- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).
audits/M1b_engine/run4/codex_findings.md:1329:| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
audits/M1b_engine/run4/codex_findings.md:1334:| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
audits/M1b_engine/run4/codex_findings.md:1376:| 10 | σ-systematics proxy covariates | **Fixed logically**; current cache provenance is not clean |
audits/M1b_engine/run4/codex_findings.md:1400:| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], exact window, CLI profile | **No, strictly; numerical/physics result passes** — TS `29.1512`, Γ `2.48835`, exact window, good covariance, but not profile-controlled or cleanly rerun | [SN gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/rubinlat_report/report.json:1) |
audits/M1b_engine/run4/codex_findings.md:1401:| GRB 090902B TS ≥1000 with converged fit | **No, strictly; numerical fit passes** — TS `3279.7853`, current covariance good, but diffuse policy/profile/provenance fail | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/rubinlat_report/report.json:1) |
audits/M1b_engine/run4/codex_findings.md:1424:- [severity: major] [engine/rubinlat_search.py:174](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:174) `_fit_with_status` does not implement the fail-closed rule completely. It exempts every target parameter on every fit, including target index and detected-source normalization; the brief exempts only target normalization at its lower bound on the UL path. It also never checks Minuit validity, covariance availability/status, finite meaningful errors, or model residuals. The empty artifact illustrates the gap: [model_fitted.xml:6](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/model_fitted.xml:6) reports Γ `−1.3985 ± 220.936`, yet the gate accepts it. Current GRB and SN fits themselves are good—retCode 0, covariance status 3, finite errors, no bounds—but the generic gate fails open, and [regress_emptyfield.py:184](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:184) omits injected fit quality from `gate.json`. Minimal fix: validate optimizer/covariance/finite-error/residual diagnostics; determine detection/UL status before applying a parameter-specific lower-bound exemption; serialize both empty and injected quality.
audits/M1b_engine/run4/codex_findings.md:1426:- [severity: major] [engine/rubinlat_search.py:129](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:129) UL diagnostics still fail open. `diag.get("peak_fitstatus", 0)` treats a missing diagnostic as success; a positive mocked UL with `{}` returns `ul_status="ok"`. The archived diagnostic itself is internally sound—positive finite UL, `peak_fitstatus=0`, CL 0.95, matching `ul_flux`, and correct energy limits—but the claimed fail-closed implementation is not real. Minimal fix: require `peak_fitstatus` to be present and exactly zero, and require finite, mutually consistent CL/flux/energy/integration fields.
audits/M1b_engine/run4/codex_findings.md:1428:- [severity: major] [engine/regress_emptyfield.py:140](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:140) The injected source is not 3× the UL for the same spectral hypothesis. The null fit inherits `target_index_free=True` from [prep.py:110](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:110); its Γ is unconstrained and the UL diagnostic says `all_frozen=false`. The simulation instead hardcodes Γ=2 at [regress_emptyfield.py:46](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:46). An independent in-memory refit with Γ fixed to 2 gives UL `9.05937e-7`, 28.1% above the archived `7.07424e-7`; consequently the simulated flux is only `2.3426×` the matching Γ=2 UL. TS `40.1846` is genuine, but it does not prove the specified 3×UL recovery. Minimal fix: freeze Γ to a preregistered value for the nondetection/UL, then simulate exactly three times that same-model UL and rerun.
audits/M1b_engine/run4/codex_findings.md:1430:- [severity: major] [audits/M1b_engine/run3/KNOWN_LIMITS.md:92](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/KNOWN_LIMITS.md:92) The frozen-both-diffuse justification is materially inaccurate. Same-product read-only fits give: both frozen TS `3279.7853`; both free TS `3129.9397` with Gal `1.743±0.487` and iso `0.0174±0.401`; Gal fixed/iso free TS `1905.9021`. Thus “same TS to <1%” is false—the matched-dof difference is 4.79%—and the data do have some leverage on Galactic normalization. The installed GtBurst convention fixes Galactic but leaves isotropic normalization free, not both frozen. The now-free target Γ also makes the both-free fit retCode 0/covariance-status 3 without a 1%-relative bound violation. This is not outcome gate-shopping—every reasonable treatment remains far above TS 1000—but freezing both at nominal is not adequately justified as the general GRB profile. Minimal fix: anchor diffuse normalization from an off-window/long-window fit or use a constrained/profiled nuisance treatment, archive the sensitivity comparison, correct KNOWN_LIMITS, and rerun.
audits/M1b_engine/run4/codex_findings.md:1444:- `srcprob_covariates` uses fitted-model probabilities correctly: 316 photons have `P>0.90`, with \(E_{\max}=39.8816\) GeV. Together with fitted Γ `−1.89887` and the interval-containing FT2 angle `50.27491°`, it reproduces `sigma_sys=0.0368102°` and total `R90=0.0885436°`. Its existence-only cache is part of the clean-rerun provenance finding above.
audits/M1b_engine/run4/codex_findings.md:1466:| 5 | Convergence not enforced | **Partial** — retcode/bounds added, but covariance/residual checks and target exemption are wrong |
audits/M1b_engine/run4/codex_findings.md:1471:| 10 | σ-systematics proxy covariates | **Fixed logically**; current cache provenance is not clean |
audits/M1b_engine/run4/codex_findings.md:1495:| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], exact window, CLI profile | **No, strictly; numerical/physics result passes** — TS `29.1512`, Γ `2.48835`, exact window, good covariance, but not profile-controlled or cleanly rerun | [SN gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/rubinlat_report/report.json:1) |
audits/M1b_engine/run4/codex_findings.md:1496:| GRB 090902B TS ≥1000 with converged fit | **No, strictly; numerical fit passes** — TS `3279.7853`, current covariance good, but diffuse policy/profile/provenance fail | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/gate.json:1), [report](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/rubinlat_report/report.json:1) |
audits/M1b_engine/run4/codex_findings.md:2052:   118	    Validity requires a finite positive UL AND peak_fitstatus == 0 from the
audits/M1b_engine/run4/codex_findings.md:2064:   130	        if "peak_fitstatus" not in diag:
audits/M1b_engine/run4/codex_findings.md:2065:   131	            return None, "failed: diagnostics lack peak_fitstatus", diag
audits/M1b_engine/run4/codex_findings.md:2066:   132	        pfs = diag["peak_fitstatus"]
audits/M1b_engine/run4/codex_findings.md:2068:   134	            return None, f"failed: peak_fitstatus={pfs}", diag
audits/M1b_engine/run4/codex_findings.md:2069:   135	        for k in ("ul_flux", "flux_emin", "flux_emax"):
audits/M1b_engine/run4/codex_findings.md:2092:   158	    (codex r3 F5). Also records covariance availability and flags parameters
audits/M1b_engine/run4/codex_findings.md:2097:   163	    like.fit(verbosity=0, covar=True, optObject=opt)
audits/M1b_engine/run4/codex_findings.md:2147:   213	        cov = like.covariance
audits/M1b_engine/run4/codex_findings.md:2153:   219	                   bad_errors=bad_errors, covariance_available=bool(cov_ok),
audits/M1b_engine/run4/codex_findings.md:2214:   275	    like.writeXml(str(wd / "model_fitted.xml"))   # for gtsrcprob covariates
audits/M1b_engine/run4/codex_findings.md:2332:   393	# --- auto-covariates ----------------------------------------------------------
audits/M1b_engine/run4/codex_findings.md:2360:   421	def srcprob_covariates(wd: Path, name: str, min_prob: float = 0.90,
audits/M1b_engine/run4/codex_findings.md:2362:   423	    """sigma_sys covariates the way the calibration defines them
audits/M1b_engine/run4/codex_findings.md:2477:   538	    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
audits/M1b_engine/run4/codex_findings.md:2486:   547	            srcprob = srcprob_covariates(wd, name)
audits/M1b_engine/run4/codex_findings.md:3149:   133	                and bad_errs == [] and fq.get("covariance_available", False)
audits/M1b_engine/run4/codex_findings.md:3195:   179	                  and fq_inj.get("covariance_available", False))
audits/M1b_engine/run4/codex_findings.md:3273:    52	    cov_ok = fq.get("covariance_available", False)
audits/M1b_engine/run4/codex_findings.md:3365:    69	    cov_ok = fq.get("covariance_available", False)
audits/M1b_engine/run4/codex_findings.md:3440:    47	    # sigma_sys covariates: from gtsrcprob photons with P > this threshold;
audits/M1b_engine/run4/codex_findings.md:3441:    48	    # if srcprob fails, sigma_sys is OMITTED (never proxy covariates)
audits/M1b_engine/run4/codex_findings.md:4452:     1	{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}     1	{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}     1	{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
audits/M1b_engine/run4/codex_findings.md:4500:    45	      "covariance_available": true,
audits/M1b_engine/run4/codex_findings.md:4861:    75	      "covariance_available": true,
audits/M1b_engine/run4/codex_findings.md:4910:    35	      "covariance_available": true,
audits/M1b_engine/run4/codex_findings.md:4914:    39	      "all_frozen": true,
audits/M1b_engine/run4/codex_findings.md:4915:    40	      "ul_frac": 0.95,
audits/M1b_engine/run4/codex_findings.md:4916:    41	      "ul_flux": 9.059368740062083e-07,
audits/M1b_engine/run4/codex_findings.md:4920:    45	      "peak_fitstatus": 0,
audits/M1b_engine/run4/codex_findings.md:4924:    49	      "prof_ul_frac1": 0.95,
audits/M1b_engine/run4/codex_findings.md:4927:    52	      "prof_ul_frac2": 0.8999999999999999,
audits/M1b_engine/run4/codex_findings.md:4930:    55	      "flux_emin": 100,
audits/M1b_engine/run4/codex_findings.md:4931:    56	      "flux_emax": 100000
audits/M1b_engine/run4/codex_findings.md:4991:    45	      "covariance_available": true,
audits/M1b_engine/run4/codex_findings.md:5328:   129	            residuals, or a NUISANCE/diffuse parameter stuck at a bound. The TARGET
audits/M1b_engine/run4/codex_findings.md:6152:The artifact hashes and final rerun chronology check out so far: all three logs begin after the last engine edit and show every heavyweight preparation command, not cache reuse. I’m now cross-checking the model formulas and simulation units against the official Fermi definitions, and separately testing whether the disclosed residual/configuration gaps are acceptable under the project’s own fail-closed rules.
audits/M1b_engine/run4/codex_findings.md:6796:The archived numbers and the three final gate payloads are internally consistent so far. I’m now pressure-testing the “fail closed” paths themselves—especially UL diagnostics and covariance quality—because a passing fixture can still conceal a gate that accepts malformed results.
engine/rubinlat_search.py:118:    Validity requires a finite positive UL AND peak_fitstatus == 0 from the
engine/rubinlat_search.py:130:        if "peak_fitstatus" not in diag:
engine/rubinlat_search.py:131:            return None, "failed: diagnostics lack peak_fitstatus", diag
engine/rubinlat_search.py:132:        pfs = diag["peak_fitstatus"]
engine/rubinlat_search.py:134:            return None, f"failed: peak_fitstatus={pfs}", diag
engine/rubinlat_search.py:135:        for k in ("ul_flux", "flux_emin", "flux_emax"):
engine/rubinlat_search.py:158:    (codex r3 F5). Also records covariance availability and flags parameters
engine/rubinlat_search.py:163:    like.fit(verbosity=0, covar=True, optObject=opt)
engine/rubinlat_search.py:213:        cov = like.covariance
engine/rubinlat_search.py:219:                   bad_errors=bad_errors, covariance_available=bool(cov_ok),
engine/rubinlat_search.py:275:    like.writeXml(str(wd / "model_fitted.xml"))   # for gtsrcprob covariates
engine/rubinlat_search.py:393:# --- auto-covariates ----------------------------------------------------------
engine/rubinlat_search.py:421:def srcprob_covariates(wd: Path, name: str, min_prob: float = 0.90,
engine/rubinlat_search.py:423:    """sigma_sys covariates the way the calibration defines them
engine/rubinlat_search.py:538:    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
engine/rubinlat_search.py:547:            srcprob = srcprob_covariates(wd, name)
audits/M1b_engine/run4/MANIFEST.md:174:{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}
audits/M1b_engine/run4/MANIFEST.md:176:{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
audits/M1b_engine/run4/MANIFEST.md:178:{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
audits/M1b_engine/run4/KNOWN_LIMITS.md:49:7. **sigma_sys covariates** now follow the calibration's definition
audits/M1b_engine/run4/KNOWN_LIMITS.md:165:    the UL path (`target_norm_lower_exempt`). Added: covariance availability
audits/M1b_engine/run4/KNOWN_LIMITS.md:169:    NOT implemented: residual-based goodness-of-fit diagnostics.
audits/M1b_engine/run4/KNOWN_LIMITS.md:171:23. **UL diagnostics fail closed (codex r3 F6):** a missing `peak_fitstatus`
audits/M1b_engine/run4/KNOWN_LIMITS.md:172:    is now a failure rather than a default success, and `ul_flux` /
audits/M1b_engine/run4/KNOWN_LIMITS.md:173:    `flux_emin` / `flux_emax` must be finite.
audits/M1b_engine/run4/KNOWN_LIMITS.md:192:    ANALYZED files verify). (c) No residual goodness-of-fit test. (d) The
engine/regress_grb090902b.py:52:    cov_ok = fq.get("covariance_available", False)
engine/regress_emptyfield.py:133:                and bad_errs == [] and fq.get("covariance_available", False)
engine/regress_emptyfield.py:179:                  and fq_inj.get("covariance_available", False))
   105	    triplet: dict | None
   106	    sigma_sys_deg: float | None
   107	    r90_total_deg: float | None
   108	    verdict: str
   109	    refined: dict | None = None   # TS-map position refinement (GRB detections)
   110	
   111	
   112	DETECTION_TS = 25.0          # 5-sigma gate (the LTF/validated threshold)
   113	
   114	
   115	def _upper_limit_95(like, name: str) -> tuple[float | None, str, dict]:
   116	    """95% CL integral UL, 0.1-100 GeV, Bayesian (Helene) calc_int — the
   117	    single predeclared estimator (profiles.py ul_method). NO fallback.
   118	    Validity requires a finite positive UL AND peak_fitstatus == 0 from the
   119	    returned diagnostics (calc_int can return (-1, {}) without raising —
   120	    codex M1b run-2). Returns (ul, status, diagnostics)."""
   121	    try:
   122	        import IntegralUpperLimit
   123	        ul, results = IntegralUpperLimit.calc_int(like, name, cl=0.95,
   124	                                                  emin=100, emax=100000)
   125	        diag = {k: v for k, v in dict(results or {}).items()
   126	                if isinstance(v, (int, float, str, bool))}
   127	        ul = float(ul)
   128	        if not (math.isfinite(ul) and ul > 0):
   129	            return None, f"failed: non-physical UL {ul}", diag
   130	        if "peak_fitstatus" not in diag:
   131	            return None, "failed: diagnostics lack peak_fitstatus", diag
   132	        pfs = diag["peak_fitstatus"]
   133	        if pfs != 0:
   134	            return None, f"failed: peak_fitstatus={pfs}", diag
   135	        for k in ("ul_flux", "flux_emin", "flux_emax"):
   136	            v = diag.get(k)
   137	            if v is None or not math.isfinite(float(v)):
   138	                return None, f"failed: diagnostic {k}={v}", diag
   139	        return ul, "ok", diag
   140	    except Exception as e:
   141	        return None, f"failed: {e}", {}
   142	
   143	
   144	NORM_PARAMS = ("Prefactor", "norm", "Normalization")
   145	
   146	
   147	def _fit_with_status(like, bound_tol_frac: float = 1e-3,
   148	                     target: str | None = None,
   149	                     target_norm_lower_exempt: bool = False) -> tuple[int, dict]:
   150	    """NewMinuit fit capturing (return code, fit-quality record).
   151	
   152	    The quality record lists every free parameter with value/error/bounds, an
   153	    at_bound flag, and whether its error is finite/meaningful.
   154	    The gate rule (PROJECT_BRIEF fail-closed): no free parameter may sit at a
   155	    bound. The ONLY exemption is the TARGET NORMALIZATION at its LOWER bound
   156	    on the UL path (target-at-zero), enabled via target_norm_lower_exempt —
   157	    the target index and a detected target's normalization are NOT exempt
   158	    (codex r3 F5). Also records covariance availability and flags parameters
   159	    whose error is non-finite or absurd (|err| > 100*|value|), which the
   160	    empty-field Gamma = -1.40 +/- 220.9 case exposed."""
   161	    import pyLikelihood as pyLike
   162	    opt = pyLike.NewMinuit(like.logLike)
   163	    like.fit(verbosity=0, covar=True, optObject=opt)
   164	    rc = int(opt.getRetCode())
   165	
   166	    def near(a: float, b: float, tol: float) -> bool:
   167	        # RELATIVE proximity to the bound value itself. A linear fraction of
   168	        # the bound RANGE is meaningless for normalization parameters spanning
   169	        # many decades (a 1e-3 fraction of [1e-4, 1e4] is 10 — flagging every
   170	        # faint source as "at bound"; found in SN r3). Catches the genuine
   171	        # run-2 case (0.0100000035 vs bound 0.01) and clears values decades
   172	        # away from either bound.
   173	        return abs(a - b) <= tol * max(abs(a), abs(b), 1e-30)
   174	
   175	    tol = max(bound_tol_frac, 1e-2)
   176	    free_params, nuisance_at_bound, bad_errors = [], [], []
   177	    for src in like.sourceNames():
   178	        spec = like.model[src].funcs["Spectrum"]
   179	        for pname in spec.paramNames:
   180	            p = spec.getParam(pname)
   181	            if not p.isFree():
   182	                continue
   183	            lo, hi = p.getBounds()
   184	            v, e = float(p.value()), float(p.error())
   185	            at_lo = near(v, float(lo), tol)
   186	            at_hi = near(v, float(hi), tol)
   187	            at_bound = at_lo or at_hi
   188	            # Error sanity, scoped by parameter type. A RELATIVE criterion is
   189	            # meaningless for a normalization that is legitimately consistent
   190	            # with zero (the UL path: value ~1e-6, error ~6e-3 is correct, not
   191	            # pathological), so the UL-path target normalization is exempt —
   192	            # the same exemption the at-bound rule gets. Shape parameters use
   193	            # an ABSOLUTE criterion, which is what actually catches the
   194	            # Gamma = -1.40 +/- 220.9 case codex flagged.
   195	            norm_exempt = (target_norm_lower_exempt and src == target
   196	                           and pname in NORM_PARAMS)
   197	            if pname in NORM_PARAMS:
   198	                err_ok = math.isfinite(e) and (
   199	                    norm_exempt or abs(e) <= 100.0 * max(abs(v), 1e-30))
   200	            else:
   201	                err_ok = math.isfinite(e) and abs(e) <= 10.0
   202	            rec = dict(source=src, param=pname, value=v, error=e,
   203	                       min=float(lo), max=float(hi), at_bound=bool(at_bound),
   204	                       error_ok=bool(err_ok))
   205	            free_params.append(rec)
   206	            exempt = (target_norm_lower_exempt and src == target
   207	                      and pname in NORM_PARAMS and at_lo and not at_hi)
   208	            if at_bound and not exempt:
   209	                nuisance_at_bound.append(f"{src}:{pname}")
   210	            if not err_ok:
   211	                bad_errors.append(f"{src}:{pname}")
   212	    try:
   213	        cov = like.covariance
   214	        cov_ok = cov is not None and len(cov) > 0
   215	    except Exception:
   216	        cov_ok = False
   217	    quality = dict(ret_code=rc, free_params=free_params,
   218	                   nuisance_at_bound=nuisance_at_bound,
   219	                   bad_errors=bad_errors, covariance_available=bool(cov_ok),
   220	                   bound_tol_rel=tol)
   221	    return rc, quality
   222	
   223	
   224	# --- (1) seeded likelihood ---------------------------------------------------
   225	

exec
/bin/zsh -lc "rg --files | rg 'AUDIT_PROTOCOL|IntegralUpperLimit|run4/.+\\.log"'$|run4/.+'"\\.json"'$'"' | sed -n '1,160p'
PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'import IntegralUpperLimit,inspect; print(inspect.getsourcefile(IntegralUpperLimit))'
nl -ba /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py | sed -n '540,625p;755,805p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
AUDIT_PROTOCOL.md
libc++abi: terminating due to uncaught exception of type std::runtime_error: File not found: /refdata/fermi/caldb/software/tools/alias_config.fits
   540	    _cache_nuisance(fitval, like, nuisance_cache)
   541	
   542	    # Test if all parameters are frozen (could be true if we froze
   543	    # them above or if they were frozen in the user's model
   544	    all_frozen = True
   545	    for i in range(len(like.model.params)):
   546	        if like.model[i].isFree():
   547	            all_frozen = False
   548	            break
   549	
   550	    ###########################################################################
   551	    #
   552	    # 2) Define the integration limits by finding the points at which the
   553	    #    log likelihood has fallen by a certain amount
   554	    #
   555	    ###########################################################################
   556	
   557	    if verbosity:
   558	        print ("Finding integration bounds (delta log Like=%g)"\
   559	              %(delta_log_like_limits))
   560	
   561	    [xlo, xhi, ylo, yhi, exact_root_evals, approx_root_evals] = \
   562	    _find_interval(like, par, srcName, all_frozen,
   563	                   maxval, fitval, limlo, limhi,
   564	                   delta_log_like_limits, verbosity, like.tol,
   565	                   False, 5, optvalue_cache, nuisance_cache)
   566	
   567	    if poi_values != None and len(poi_values)>0:
   568	        xlo = max(min(xlo, min(poi_values)/2.0), limlo)
   569	        xhi = min(max(xhi, max(poi_values)*2.0), limhi)
   570	
   571	    if verbosity:
   572	        print ("Integration bounds: %g to %g (%d full fcn evals and %d approx)"\
   573	              %(xlo,xhi,exact_root_evals,approx_root_evals))
   574	
   575	    profile_dlogL1 = -0.5*scipy.stats.chi2.isf(1-cl, 1)
   576	    profile_dlogL2 = -0.5*scipy.stats.chi2.isf(1-2*(cl-0.5), 1)
   577	
   578	    if yhi - delta_log_like_limits > profile_dlogL1:
   579	      print ("calc_int error: parameter max", xhi, "is not large enough")
   580	      print ("delta logLike =", yhi - delta_log_like_limits)
   581	      return -1, {}
   582	
   583	    ###########################################################################
   584	    #
   585	    # 3) Integrate the function using the QUADPACK adaptive integrator
   586	    #
   587	    ###########################################################################
   588	
   589	    #
   590	    # Do integration using QUADPACK routine from SciPy -- the "quad"
   591	    # routine uses adaptive quadrature, which *should* spend more time
   592	    # evaluating the function where it counts the most.
   593	    #
   594	    points = []
   595	    epsrel = (1.0-cl)*1e-3
   596	    if be_very_careful:
   597	        # In "be very careful" mode we explicitly tell "quad" that it
   598	        # should examine more carefully the point at x=fitval, which
   599	        # is the peak of the likelihood. We also use a tighter
   600	        # tolerance value, but that seems to have a secondary effect.
   601	        points = [ fitval ]
   602	        epsrel = (1.0-cl)*1e-8
   603	
   604	    if verbosity:
   605	        print ("Integrating probability distribution")
   606	
   607	    nfneval = -len(optvalue_cache)
   608	    f_of_x = dict()
   609	    quad_ival, quad_ierr = \
   610	          scipy.integrate.quad(_integrand, xlo, xhi,\
   611	                               args = (f_of_x, like, par, srcName, maxval,\
   612	                                       verbosity, all_frozen,
   613	                                       optvalue_cache, nuisance_cache),\
   614	                               points=points, epsrel=epsrel, epsabs=1)
   615	    nfneval += len(optvalue_cache)
   616	
   617	    if verbosity:
   618	        print ("Total integral: %g +/- %g (%d fcn evals)"\
   619	              %(quad_ival,quad_ierr,nfneval))
   620	
   621	    ###########################################################################
   622	    #
   623	    # 4) Calculate the upper limit by re-integrating the function using
   624	    #    the evaluations made by the adaptive integrator. Two schemes are
   625	    #    tried, splines to the function points and trapezoidal quadrature.
   755	        poi_probs.append(pval)
   756	        poi_dlogL_interp.append(dlogL)
   757	        poi_chi2_equiv.append(scipy.stats.chi2.isf(1-pval,1))
   758	
   759	    ###########################################################################
   760	    #        
   761	    # Calculate the integral flux at the upper limit parameter value
   762	    #
   763	    ###########################################################################
   764	    
   765	    # Set the parameter value that corresponds to the desired C.L.
   766	    par.setValue(xlim)
   767	
   768	    # Evaluate the flux corresponding to this upper limit.
   769	    ul_flux = like[srcName].flux(emin, emax)
   770	
   771	    saved_state.restore()
   772	
   773	    # Pack up all the results
   774	    results = dict(all_frozen       = all_frozen,
   775	                   ul_frac          = cl,
   776	                   ul_flux          = ul_flux,
   777	                   ul_value         = xlim,
   778	                   ul_trapz         = xlim_trapz,
   779	                   ul_spl           = xlim_spl,
   780	                   int_limits       = [xlo, xhi],
   781	                   profile_x        = x,
   782	                   profile_y        = y,
   783	                   peak_fitstatus   = fitstat,
   784	                   peak_value       = fitval,
   785	                   peak_dvalue      = fiterr,
   786	                   peak_loglike     = maxval,
   787	                   prof_ul_frac1    = cl,
   788	                   prof_ul_dlogL1   = profile_dlogL1,
   789	                   prof_ul_value1   = profile_flux1,
   790	                   prof_ul_frac2    = 2*(cl-0.5),
   791	                   prof_ul_dlogL2   = profile_dlogL2,
   792	                   prof_ul_value2   = profile_flux2,
   793	                   poi_values       = poi_values,
   794	                   poi_probs        = poi_probs,
   795	                   poi_dlogL_interp = poi_dlogL_interp,
   796	                   poi_chi2_equiv   = poi_chi2_equiv,
   797	                   flux_emin        = emin,
   798	                   flux_emax        = emax)
   799	
   800	    return ul_flux, results
   801	
   802	def calc_chi2(like, srcName, cl=0.95, verbosity=0,
   803	              skip_global_opt=False, freeze_all=False,
   804	              profile_optimizer = None, emin=100, emax=3e5, poi_values = []):
   805	    """Calculate an integral upper limit by the profile likelihood (chi2) method.

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python -c 'import sys,types; from engine import rubinlat_search as r; sys.modules[\"IntegralUpperLimit\"]=types.SimpleNamespace(calc_int=lambda *a,**k:(1.0,{\"peak_fitstatus\":0,\"ul_flux\":-7.0,\"flux_emin\":100000.0,\"flux_emax\":100.0,\"ul_frac\":0.1,\"all_frozen\":False,\"ul_value\":float(\"nan\")})); print(r._upper_limit_95(object(),\"X\"))'
nl -ba AUDIT_PROTOCOL.md | sed -n '1,45p'
nl -ba audits/M1b_engine/run4/make_manifest.sh | sed -n '1,110p'
nl -ba engine/rubinlat_run.py | sed -n '65,120p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 266ms:
(1.0, 'ok', {'peak_fitstatus': 0, 'ul_flux': -7.0, 'flux_emin': 100000.0, 'flux_emax': 100.0, 'ul_frac': 0.1, 'all_frozen': False, 'ul_value': nan})
     1	# Audit protocol — Codex gate on every milestone (v3)
     2	
     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
     4	(per-run immutability; concrete background invocation).
     5	
     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
     7	
     8	## Per-run immutable bundles [N7]
     9	
    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
    12	into an audited run):
    13	
    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
    15	   PROJECT_BRIEF §9**, plus the audit question.
    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
    17	3. The artifacts (or, for docs audited in place, their exact paths — pinned by hash).
    18	4. `MANIFEST.md` — SHA256 of every audited file and every input/config; exact rerun
    19	   commands for every claimed result; environment identification (conda-lock hash /
    20	   container tag, fermitools + key package versions); paths to raw outputs backing
    21	   every quoted number.
    22	5. `codex_findings.md` — written into the run directory by the audit itself; bound to
    23	   the bundle by quoting `MANIFEST.md`'s own SHA256 in the invocation prompt.
    24	
    25	## Running the audit [N9]
    26	
    27	The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
    28	SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
    29	Runs exceed 10 min; never use a foreground timeout:
    30	
    31	```bash
    32	cd ~/Desktop/Projects/RubinLAT
    33	RUN=audits/M<N>_<slug>/run<K>
    34	nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
    35	```
    36	(When driven from a Claude session, the harness's background-task mechanism replaces
    37	`nohup`/PID capture but must still execute `RERUN.sh` itself.)
    38	- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
    39	  (verified from run headers — the tier Vikas specified).
    40	- Other codex jobs from other projects may be running on this machine — never kill
    41	  codex processes broadly; address only the PID in `$RUN/codex.pid`.
    42	
    43	## Loop
    44	
    45	Triage findings → fix critical/major, fix-or-document minor → re-run audit in a new
     1	#!/bin/zsh
     2	# MANIFEST for M1b run4 — full provenance (codex run-1 F1): sources, helper
     3	# modules, diffuse/CALDB/IRF dependencies, pinned fetch inputs, every cached
     4	# chain product, gate artifacts, preserved logs, environment identification.
     5	set -e
     6	cd /Users/salim/Desktop/Projects/RubinLAT
     7	RUN=audits/M1b_engine/run4
     8	PY=/Users/salim/anaconda3/envs/threeML/bin/python
     9	FERMI=/Users/salim/anaconda3/envs/threeML/share/fermitools
    10	LATLOC=/Users/salim/Desktop/Projects/LAT_Localization_Systematics
    11	
    12	{
    13	echo "# M1b run4 — MANIFEST"
    14	echo
    15	echo "Generated: $(date -u '+%Y-%m-%dT%H:%M:%SZ') on $(hostname)"
    16	echo
    17	echo "## Environment"
    18	echo '```'
    19	echo "python: $($PY --version 2>&1)"
    20	echo "exact builds:"
    21	/Users/salim/anaconda3/bin/conda list -p /Users/salim/anaconda3/envs/threeML 2>/dev/null | grep -E "^(fermitools|fermitools-data|astropy|astroquery|numpy|scipy) " || true
    22	/Users/salim/anaconda3/envs/threeML/bin/conda list -p /Users/salim/anaconda3/envs/threeML 2>/dev/null | grep -E "^(fermitools|astropy|astroquery|numpy|scipy) " || \
    23	  $PY -c "
    24	import importlib
    25	for m in ('fermitools','astropy','astroquery','numpy','scipy'):
    26	    try: print(m, getattr(importlib.import_module(m), '__version__', 'installed'))
    27	    except ImportError: print(m, 'MISSING')"
    28	echo "conda env: /Users/salim/anaconda3/envs/threeML"
    29	echo '```'
    30	echo
    31	echo "## Audited sources + bundle docs (SHA256)"
    32	echo '```'
    33	shasum -a 256 engine/*.py
    34	shasum -a 256 $RUN/SPEC.md $RUN/KNOWN_LIMITS.md $RUN/audit_prompt.txt $RUN/make_manifest.sh
    35	echo '```'
    36	echo
    37	echo "## Helper/config dependencies (SHA256)"
    38	echo '```'
    39	shasum -a 256 $LATLOC/lat_sigma_sys/core.py $LATLOC/lat_sigma_sys/__init__.py 2>/dev/null
    40	shasum -a 256 $LATLOC/lat_sigma_sys/data/posterior.npz 2>/dev/null
    41	shasum -a 256 $LATLOC/data/gll_psc_v35.fit
    42	shasum -a 256 notes/sn2017egm_regression_target.md PROJECT_BRIEF.md AUDIT_PROTOCOL.md
    43	echo '```'
    44	echo
    45	echo "## Diffuse / CALDB / IRF dependencies (SHA256)"
    46	echo '```'
    47	shasum -a 256 $FERMI/refdata/fermi/galdiffuse/gll_iem_v07.fits
    48	shasum -a 256 $FERMI/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
    49	shasum -a 256 $FERMI/data/caldb/software/tools/alias_config.fits $FERMI/data/caldb/software/tools/caldb.config 2>/dev/null
    50	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
    51	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
    52	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
    53	shasum -a 256 $FERMI/data/caldb/data/glast/lat/caldb.indx
    54	shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/irf_index.fits
    55	echo '```'
    56	echo
    57	echo "## Pinned fetch inputs (SHA256)"
    58	echo '```'
    59	for d in GRB090902B_fresh SN2017egm_W2_v2 EMPTYFIELD2_day; do
    60	  shasum -a 256 data/fetch/$d/ph_*.fits data/fetch/$d/ft2.fits data/fetch/$d/ph_list.txt data/fetch/$d/fetch_manifest.json
    61	done
    62	echo '```'
    63	echo
    64	echo "## Chain products per gated run (SHA256, complete)"
    65	echo '```'
    66	for d in GRB090902B_r4 SN2017egm_W2_r4 SN2017egm_W2_r4_paper EMPTYFIELD2_r4 EMPTYFIELD2_r4_inj; do
    67	  [ -d data/runs/$d ] && find data/runs/$d -type f \( -name "*.fits" -o -name "*.xml" -o -name "*.json" \) -exec shasum -a 256 {} \;
    68	done
    69	echo '```'
    70	echo
    71	echo "## Preserved logs incl. iteration history (SHA256)"
    72	echo '```'
    73	find data/runs/GRB090902B_r4 data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper data/runs/EMPTYFIELD2_r4 -name "*.log" -exec shasum -a 256 {} \; 2>/dev/null
    74	# audit-run-1 era artifacts kept for the disclosed iteration history
    75	find data/runs/SN2017egm_W2 data/runs/EMPTYFIELD data/runs/GRB090902B_fresh -name "*.log" -o -name "gate*.json" 2>/dev/null | xargs shasum -a 256 2>/dev/null
    76	echo '```'
    77	echo
    78	echo "## Gate values (verbatim)"
    79	echo '```json'
    80	for f in data/runs/GRB090902B_r4/gate.json data/runs/SN2017egm_W2_r4/gate.json data/runs/EMPTYFIELD2_r4/gate.json; do
    81	  echo "--- $f"; cat $f; echo
    82	done
    83	echo '```'
    84	echo
    85	echo "## Empty-field seed selection (reproducible)"
    86	echo '```'
    87	echo "grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:"
    88	echo "coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg"
    89	echo "(script inline in session; catalog hash pinned above)"
    90	echo '```'
    91	echo
    92	echo "## RERUN.sh (the audit invocation itself, hashed)"
    93	echo '\`\`\`'
    94	shasum -a 256 $RUN/RERUN.sh
    95	echo '\`\`\`'
    96	echo
    97	echo "## Rerun commands (cwd = repo root; each regenerates its gate.json)"
    98	echo '```'
    99	echo "PY=/Users/salim/anaconda3/envs/threeML/bin/python"
   100	echo "rm -rf data/runs/GRB090902B_r4 && \$PY -u engine/regress_grb090902b.py"
   101	echo "rm -rf data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper && \$PY -u engine/regress_sn2017egm.py"
   102	echo "rm -rf data/runs/EMPTYFIELD2_r4 data/runs/EMPTYFIELD2_r4_inj && \$PY -u engine/regress_emptyfield.py"
   103	echo "(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)"
   104	echo '```'
   105	} > $RUN/MANIFEST.md
   106	echo "MANIFEST written: $RUN/MANIFEST.md ($(wc -l < $RUN/MANIFEST.md) lines)"
    65	              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
    66	    else:
    67	        if a.ra is None or a.dec is None or not a.name:
    68	            ap.error("need --alert, or --name/--ra/--dec (+ --t0-mjd or --t0-met)")
    69	        name, ra, dec = a.name, a.ra, a.dec
    70	        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
    71	        channel = a.channel or "sn"
    72	
    73	    now = met_now()
    74	    prof = PROFILE_GRB_R3 if channel == "grb" else PROFILE_SN_R3
    75	    if channel == "grb":
    76	        met1 = t0_met + prof["tstart_rel_s"]
    77	        met2 = t0_met + prof["tstop_rel_s"]
    78	        radius = prof["select_radius_deg"]
    79	        if now - LATENCY_S < met2:
    80	            wait_h = (met2 + LATENCY_S - now) / 3600.0
    81	            print(f"[latency] LAT data for this window lands in ~{wait_h:.1f} h "
    82	                  f"(earliest run: MET {met2 + LATENCY_S:.0f}); retry then.")
    83	            sys.exit(2)
    84	    else:
    85	        met1 = t0_met
    86	        met2 = min(t0_met + (a.sn_days or prof["monitor_days"]) * 86400.0,
    87	                   now - LATENCY_S)
    88	        radius = prof["select_radius_deg"]
    89	        if met2 - met1 < 86400.0:
    90	            print("[latency] <1 d of LAT data available after T0; retry later.")
    91	            sys.exit(2)
    92	        print(f"[window] sn: MJD {met_to_mjd(met1):.1f} -> {met_to_mjd(met2):.1f} "
    93	              f"({(met2-met1)/86400.0:.0f} d)  [profile {prof['release']}]")
    94	
    95	    slug = f"{name}_{channel}_{int(met1)}_{int(met2)}"
    96	    fr = fetch(slug, ra, dec, radius, met1, met2, DATA / "fetch" / slug)
    97	    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} PH chunk(s)")
    98	    if fr.status not in ("ok", "cached"):
    99	        sys.exit(f"fetch failed: {fr.status}")
   100	
   101	    fermi_env()
   102	    wd = DATA / "runs" / slug
   103	    ph_list, ft2 = Path(fr.dest) / "ph_list.txt", Path(fr.ft2)
   104	    if channel == "grb":
   105	        prep = prep_grb(wd, name, ra, dec, t0_met, ph_list=ph_list, ft2=ft2,
   106	                        tstart_rel=prof["tstart_rel_s"],
   107	                        tstop_rel=prof["tstop_rel_s"], roi=radius)
   108	    else:
   109	        prep = prep_sn(wd, name, ra, dec, met1, met2, ph_list=ph_list, ft2=ft2,
   110	                       select_rad=radius, zmax=prof["zmax_deg"],
   111	                       edisp_bins=prof["edisp_bins"],
   112	                       gal_norm=prof["gal_norm"],
   113	                       free_radius=prof["free_radius_deg"],
   114	                       free_sources=prof["free_sources"])
   115	    print(f"[prep] {prep['status']} (n_events={prep.get('n_events')})")
   116	    if prep["status"] != "ok":
   117	        sys.exit(1)
   118	
   119	    rep = run_search(wd, ra, dec, t0_met, name=name, channel=channel)
   120	    p = write_report(rep, wd / "rubinlat_report")

exec
/bin/zsh -lc "nl -ba engine/regress_emptyfield.py | sed -n '45,195p'
nl -ba engine/regress_grb090902b.py | sed -n '1,100p'
nl -ba engine/regress_sn2017egm.py | sed -n '1,105p'
nl -ba engine/prep.py | sed -n '95,265p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    45	      <particle name="gamma">
    46	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
    47	      </particle>
    48	      <celestial_dir ra="{ra}" dec="{dec}"/>
    49	    </spectrum>
    50	  </source>
    51	</source_library>
    52	"""
    53	
    54	
    55	def merge_and_select(real_selected: Path, sim_ft1: Path, wd_inj: Path,
    56	                     ft2: Path, ra: float, dec: float, radius_deg: float,
    57	                     t0: float):
    58	    """Superpose ALL simulated rows on the real post-gtselect file, then run
    59	    the COMPLETE formal selection (gtselect energy/ROI/time/zmax + gtmktime
    60	    GTI filter) on the merged file — the same cuts as the real analysis, with
    61	    checksums regenerated by the tools (codex run-2: the manual filter
    62	    skipped zmax/class/GTI conditions and left stale checksum cards).
    63	    Uses the FULL formal cut evclass=128/evtype=3: codex verified the pinned
    64	    gtobssim rows do carry EVENT_CLASS=128 and EVENT_TYPE in {1,2} (both in
    65	    mask 3), so the earlier INDEF disclosure was wrong and unnecessary.
    66	    Returns the merged post-mktime path."""
    67	    from prep import run_gt
    68	    merged_raw = wd_inj / "merged_raw.fits"
    69	    with fits.open(real_selected) as hr, fits.open(sim_ft1) as hs:
    70	        re_, se = hr["EVENTS"], hs["EVENTS"]
    71	        sim_cols = {c.name for c in se.columns}
    72	        n_new = len(se.data)
    73	        merged = fits.BinTableHDU.from_columns(re_.columns,
    74	                                               nrows=len(re_.data) + n_new,
    75	                                               header=re_.header)
    76	        for c in re_.columns:
    77	            if c.name in sim_cols:
    78	                merged.data[c.name][len(re_.data):] = se.data[c.name]
    79	        order = np.argsort(merged.data["TIME"])
    80	        merged.data = merged.data[order]
    81	        fits.HDUList([hr[0].copy(), merged, hr["GTI"].copy()]).writeto(
    82	            merged_raw, overwrite=True)
    83	    sel = wd_inj / "selected.fits"
    84	    run_gt("gtselect", infile=str(merged_raw), outfile=str(sel),
    85	           ra=ra, dec=dec, rad=radius_deg,
    86	           tmin=t0 - 300.0, tmax=t0 + 1000.0,
    87	           emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
    88	    mkt = wd_inj / "gtmktime.fits"
    89	    run_gt("gtmktime", scfile=str(ft2), evfile=str(sel), outfile=str(mkt),
    90	           filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
    91	    return mkt
    92	
    93	
    94	def main():
    95	    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    96	
    97	    # ---- (a) empty-field UL --------------------------------------------------
    98	    # fetch a full day, then anchor T0 inside a real FoV passage (first run
    99	    # used an arbitrary instant and got 0 events — the field was simply not
   100	    # being observed; the LAT covers ~20% of the sky at a time)
   101	    fr = fetch(NAME + "_day", RA, DEC, 12.0, DAY_MET, DAY_MET + 86400.0, FETCH)
   102	    print(f"[fetch] {fr.status}", flush=True)
   103	    if fr.status not in ("ok", "cached"):
   104	        sys.exit(f"fetch failed: {fr.status}")
   105	    # theta<=65: the 2015 rocking profile gives this field only ~390 s
   106	    # contiguous inside 40 deg, but seven >=1300 s stretches inside 65 deg —
   107	    # still comfortably within the usable LAT FoV (the sigma_sys calibration
   108	    # sample itself contains detected bursts at theta>75 deg)
   109	    t0 = find_observable_t0(Path(fr.ft2), RA, DEC, duration_s=1300.0,
   110	                            max_theta_deg=65.0)
   111	    if t0 is None:
   112	        sys.exit("field never in FoV during the fetched day — widen the fetch")
   113	    print(f"[observability] T0 anchored at MET {t0:.0f} "
   114	          f"({(t0 - DAY_MET)/3600.0:.2f} h into the day)", flush=True)
   115	    prep = prep_grb(WD, NAME, RA, DEC, t0,
   116	                    ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
   117	    print(f"[prep] {json.dumps(prep)}", flush=True)
   118	    if prep["status"] != "ok":
   119	        sys.exit(1)
   120	    rep = run_search(WD, RA, DEC, t0, name=NAME, channel="grb")
   121	    write_report(rep, WD / "rubinlat_report")
   122	    lk = rep.likelihood
   123	    ts0, ul = lk["ts"], lk["upper_limit"]
   124	    print(f"[empty] TS={ts0:.2f}, UL95={ul}, fit_status={lk['fit_status']}, "
   125	          f"ul_status={lk['ul_status']}", flush=True)
   126	    # machine-checked: non-detection, converged fit with NO nuisance at a
   127	    # bound, UL from the predeclared estimator with valid diagnostics
   128	    fq = lk.get("fit_quality") or {}
   129	    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
   130	    bad_errs = fq.get("bad_errors", ["quality_missing"])
   131	    ok_empty = (not lk["detected"] and ul is not None
   132	                and lk["fit_status"] == 0 and bad_bounds == []
   133	                and bad_errs == [] and fq.get("covariance_available", False)
   134	                and lk["ul_status"] == "ok")
   135	
   136	    # ---- (b) inject at 3x UL -------------------------------------------------
   137	    ok_inj, ts_inj, n_inj, fst_inj, fq_inj = False, None, 0, None, {}
   138	    if ok_empty:
   139	        WD_INJ.mkdir(parents=True, exist_ok=True)
   140	        sim_xml = WD_INJ / "sim_model.xml"
   141	        # The UL is now computed with Gamma FIXED at ul_reference_index=2.0
   142	        # (rubinlat_search), which is exactly the simulated spectrum below —
   143	        # so "3x UL" compares like with like (codex r3 F7).
   144	        assert abs(lk["ul_reference_index"] - 2.0) < 1e-9, "UL/sim index mismatch"
   145	        # gtobssim flux unit is m^-2 s^-1 (ph): 3x UL [cm^-2 s^-1] * 1e4
   146	        sim_xml.write_text(SIM_XML.format(flux_m2=3.0 * ul * 1e4, ra=RA, dec=DEC))
   147	        (WD_INJ / "srclist.txt").write_text("INJECTED\n")
   148	        run_gt("gtobssim", infile=str(sim_xml), srclist=str(WD_INJ / "srclist.txt"),
   149	               scfile=str(WD / "ft2.fits"), evroot=str(WD_INJ / "sim"),
   150	               simtime=1300.0, tstart=t0 - 300.0, use_ac="no",
   151	               irfs="P8R3_SOURCE_V3", seed=20260731)
   152	        sim_ft1 = sorted(WD_INJ.glob("sim_events_*.fits"))[0]
   153	        for f in ("ft2.fits", "ltcube.fits", "model.xml", "model_nogrb.xml",
   154	                  "prep_meta.json"):
   155	            shutil.copy(WD / f, WD_INJ / f)
   156	        mkt = merge_and_select(WD / "selected.fits", sim_ft1, WD_INJ,
   157	                               WD_INJ / "ft2.fits", RA, DEC, 12.0, t0)
   158	        from prep import n_events
   159	        n_inj = n_events(mkt) - n_events(WD / "gtmktime.fits")
   160	        print(f"[inject] {n_inj} simulated events survive the full formal "
   161	              f"selection", flush=True)
   162	        shutil.copy(mkt, WD_INJ / "ft1.fits")
   163	        shutil.copy(mkt, WD_INJ / "diffrsp.fits")
   164	        run_gt("gtdiffrsp", evfile=str(WD_INJ / "diffrsp.fits"),
   165	               scfile=str(WD_INJ / "ft2.fits"),
   166	               srcmdl=str(WD_INJ / "model.xml"), irfs="P8R3_SOURCE_V3")
   167	        run_gt("gtexpmap", evfile=str(WD_INJ / "diffrsp.fits"),
   168	               scfile=str(WD_INJ / "ft2.fits"), expcube=str(WD_INJ / "ltcube.fits"),
   169	               outfile=str(WD_INJ / "expmap.fits"), irfs="P8R3_SOURCE_V3",
   170	               srcrad=22, nlong=120, nlat=120, nenergies=20)
   171	        rep_inj = run_search(WD_INJ, RA, DEC, t0, name=NAME, channel="grb")
   172	        write_report(rep_inj, WD_INJ / "rubinlat_report")
   173	        ts_inj = rep_inj.likelihood["ts"]
   174	        fst_inj = rep_inj.likelihood["fit_status"]
   175	        fq_inj = rep_inj.likelihood.get("fit_quality") or {}
   176	        ok_inj = (ts_inj >= 25.0 and fst_inj == 0
   177	                  and fq_inj.get("nuisance_at_bound", ["missing"]) == []
   178	                  and fq_inj.get("bad_errors", ["missing"]) == []
   179	                  and fq_inj.get("covariance_available", False))
   180	        print(f"[inject] TS={ts_inj:.2f}, fit_status={fst_inj}", flush=True)
   181	
   182	    gate = "PASS" if (ok_empty and ok_inj) else "FAIL"
   183	    print(f"\nREGRESSION GATE (empty UL + 3xUL recovery TS>=25): {gate}"
   184	          f"  [TS_empty={ts0:.2f}, UL={ul}, TS_inj={ts_inj}, n_inj={n_inj}]",
   185	          flush=True)
   186	    (WD / "gate.json").write_text(json.dumps(
   187	        dict(gate=gate, ts_empty=ts0, ul95=ul,
   188	             ul_method=lk["ul_method"], ul_status=lk["ul_status"],
   189	             fit_status_empty=lk["fit_status"],
   190	             ts_injected=ts_inj, n_injected_analyzed=n_inj,
   191	             fit_status_injected=fst_inj, inj_flux_factor=3.0,
   192	             fit_quality_empty=fq, fit_quality_injected=fq_inj,
   193	             ul_diagnostics=lk.get("ul_diagnostics"),
   194	             ul_reference_index=lk.get("ul_reference_index"),
   195	             sim_index=2.0,
     1	"""M1b regression — GRB 090902B, END-TO-END from a fresh SSC fetch.
     2	
     3	Unlike the 2026-07-21 demo (which reused cached stage2 products), this run
     4	consumes only what engine/fetch.py downloaded from the LAT Data Server, proving
     5	the full Layer-2+3+4 chain:  fetch -> prep_grb -> run_search.
     6	
     7	Gates (PROJECT_BRIEF §9 M1b):  TS >= 1000  AND  refined position within 0.1 deg
     8	of the Swift-XRT Enhanced position (264.93904, 27.32397; err 2").
     9	(Cached-products run 2026-07-21 gave TS = 3129.9.)
    10	"""
    11	import json
    12	import math
    13	import sys
    14	from pathlib import Path
    15	
    16	ENGINE = Path(__file__).resolve().parent
    17	sys.path.insert(0, str(ENGINE))
    18	
    19	from fetch import mjd_to_met  # noqa: F401  (module import also validates it)
    20	from prep import prep_grb
    21	from rubinlat_search import fermi_env, run_search, write_report
    22	
    23	RA, DEC = 264.95, 27.33
    24	T0_MET = 273582310.32
    25	XRT_RA, XRT_DEC = 264.93904, 27.32397    # Swift-XRT Enhanced (2" error)
    26	FETCH = ENGINE.parent / "data" / "fetch" / "GRB090902B_fresh"
    27	WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r4"   # clean rerun dir (audit run 3)
    28	
    29	
    30	def main():
    31	    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    32	    prep = prep_grb(WD, "GRB090902B", RA, DEC, T0_MET,
    33	                    ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits")
    34	    print("prep:", json.dumps(prep))
    35	    if prep["status"] != "ok":
    36	        sys.exit(f"PREP FAILED: {prep}")
    37	    rep = run_search(WD, RA, DEC, T0_MET, name="GRB090902B", channel="grb")
    38	    p = write_report(rep, WD / "rubinlat_report")
    39	    print(p.read_text())
    40	    ts = rep.likelihood["ts"]
    41	    d_xrt = None
    42	    if rep.refined and "best_ra" in rep.refined:
    43	        from astropy.coordinates import SkyCoord
    44	        import astropy.units as u
    45	        d_xrt = float(SkyCoord(rep.refined["best_ra"] * u.deg,
    46	                               rep.refined["best_dec"] * u.deg).separation(
    47	            SkyCoord(XRT_RA * u.deg, XRT_DEC * u.deg)).deg)
    48	    fst = rep.likelihood["fit_status"]
    49	    fq = rep.likelihood.get("fit_quality") or {}
    50	    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
    51	    bad_errs = fq.get("bad_errors", ["quality_missing"])
    52	    cov_ok = fq.get("covariance_available", False)
    53	    ok_ts = ts >= 1000.0
    54	    ok_pos = d_xrt is not None and d_xrt <= 0.1
    55	    ok_fit = (fst == 0 and bad_bounds == [] and bad_errs == [] and cov_ok)
    56	    gate = "PASS" if (ok_ts and ok_pos and ok_fit) else "FAIL"
    57	    print(f"\nREGRESSION GATE (TS>=1000 AND refined-XRT<=0.1deg AND "
    58	          f"fit_status==0 AND no nuisance at bound): {gate}  [TS={ts:.1f}, "
    59	          f"d_xrt={d_xrt if d_xrt is None else round(d_xrt, 4)} deg, "
    60	          f"fit_status={fst}]")
    61	    (WD / "gate.json").write_text(json.dumps(
    62	        dict(gate=gate, ts=ts, ts_threshold=1000.0, fit_status=fst,
    63	             d_refined_xrt_deg=d_xrt, pos_threshold_deg=0.1,
    64	             refined=rep.refined, fit_quality=fq,
    65	             sigma_sys_deg=rep.sigma_sys_deg, r90_total_deg=rep.r90_total_deg,
    66	             source="fresh_ssc_fetch")))
    67	    sys.exit(0 if gate == "PASS" else 1)
    68	
    69	
    70	if __name__ == "__main__":
    71	    main()
     1	"""M1b regression — SN 2017egm, --channel sn path (binned, long window).
     2	
     3	Window W2 = the A&A 709, A229 (2026) Bayesian block, MJD 57939-58051, seeded
     4	at the SN optical position. Spec + provenance: notes/sn2017egm_regression_target.md.
     5	
     6	Run 2 (post codex M1b run-1) gate design:
     7	  * The GATED run uses PROFILE_SN_R3 exactly as the end-to-end CLI does
     8	    (codex finding: run-1 gated a special configuration the CLI never runs).
     9	  * A second, informational run applies the disclosed paper-recipe override
    10	    (REGRESSION_OVERRIDES['SN2017egm_W2_paper_recipe']) as a cross-check
    11	    against the reference analysis.
    12	  * Gamma gate FAILS CLOSED: a passing TS requires a finite fitted index in
    13	    [1.7, 2.6] unconditionally, and optimizer status 0 (codex finding: the
    14	    run-1 gate defaulted ok_idx=True and never checked convergence).
    15	  * TS gate [20, 40] per the documented single-component tolerance; Gamma
    16	    bound per PROJECT_BRIEF §9 (2.6, stricter than the notes' 2.7).
    17	"""
    18	import json
    19	import sys
    20	from pathlib import Path
    21	
    22	ENGINE = Path(__file__).resolve().parent
    23	sys.path.insert(0, str(ENGINE))
    24	
    25	from fetch import mjd_to_met
    26	from prep import prep_sn
    27	from profiles import PROFILE_SN_R3, REGRESSION_OVERRIDES
    28	from rubinlat_search import fermi_env, run_search, write_report
    29	
    30	RA, DEC = 154.773, 46.453          # SN optical position (Table 1); MJDs are UTC
    31	MET1, MET2 = mjd_to_met(57939.0), mjd_to_met(58051.0)
    32	T0_MET = mjd_to_met(57896.0)
    33	FETCH = ENGINE.parent / "data" / "fetch" / "SN2017egm_W2_v2"  # 5-s-complete refetch
    34	WD = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r4"          # gated: CLI profile
    35	WD_PAPER = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r4_paper"  # informational
    36	
    37	
    38	def one_run(wd, overrides, label):
    39	    p = dict(PROFILE_SN_R3)
    40	    p.update(overrides)
    41	    prep = prep_sn(wd, "SN2017egm", RA, DEC, MET1, MET2,
    42	                   ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits",
    43	                   select_rad=p["select_radius_deg"], zmax=p["zmax_deg"],
    44	                   edisp_bins=p["edisp_bins"], gal_norm=p["gal_norm"],
    45	                   free_radius=p["free_radius_deg"],
    46	                   free_sources=p["free_sources"])
    47	    print(f"[{label}] prep: {json.dumps(prep)}", flush=True)
    48	    if prep["status"] != "ok":
    49	        sys.exit(f"[{label}] PREP FAILED: {prep}")
    50	    rep = run_search(wd, RA, DEC, T0_MET, name="SN2017egm", channel="sn")
    51	    write_report(rep, wd / "rubinlat_report")
    52	    lk = rep.likelihood
    53	    print(f"[{label}] TS={lk['ts']:.2f} index={lk['index']} "
    54	          f"fit_status={lk['fit_status']}", flush=True)
    55	    return lk
    56	
    57	
    58	def main():
    59	    fermi_env(pfiles_dir=WD / "pfiles")   # per-run PFILES (codex run-2)
    60	    lk = one_run(WD, {}, "gate:CLI-profile")
    61	    lk_paper = one_run(WD_PAPER,
    62	                       REGRESSION_OVERRIDES["SN2017egm_W2_paper_recipe"],
    63	                       "info:paper-recipe")
    64	
    65	    ts, idx, fst = lk["ts"], lk["index"], lk["fit_status"]
    66	    fq = lk.get("fit_quality") or {}
    67	    bad_bounds = fq.get("nuisance_at_bound", ["quality_missing"])
    68	    bad_errs = fq.get("bad_errors", ["quality_missing"])
    69	    cov_ok = fq.get("covariance_available", False)
    70	    ok_ts = 20.0 <= ts <= 40.0
    71	    ok_idx = idx is not None and 1.7 <= -idx <= 2.6   # fail-closed: finite + in range
    72	    ok_fit = (fst == 0 and bad_bounds == [] and bad_errs == [] and cov_ok)
    73	    gate = "PASS" if (ok_ts and ok_idx and ok_fit) else "FAIL"
    74	    print(f"\nREGRESSION GATE (TS in [20,40] AND finite Gamma in [1.7,2.6] "
    75	          f"AND fit_status==0 AND no nuisance at bound): {gate}  "
    76	          f"[TS={ts:.1f}, index={idx}, fit_status={fst}, "
    77	          f"at_bound={bad_bounds}]", flush=True)
    78	    (WD / "gate.json").write_text(json.dumps(dict(
    79	        gate=gate, ts=ts, index=idx, fit_status=fst, fit_quality=fq,
    80	        ts_range=[20, 40], gamma_range=[1.7, 2.6],
    81	        window_mjd=[57939, 58051],
    82	        profile=PROFILE_SN_R3["release"], profile_overrides={},
    83	        paper_recipe_crosscheck=dict(
    84	            ts=lk_paper["ts"], index=lk_paper["index"],
    85	            fit_status=lk_paper["fit_status"],
    86	            overrides=REGRESSION_OVERRIDES["SN2017egm_W2_paper_recipe"]))))
    87	    sys.exit(0 if gate == "PASS" else 1)
    88	
    89	
    90	if __name__ == "__main__":
    91	    main()
    95	  </source>"""
    96	
    97	
    98	def _write_xml(path: Path, blocks, title):
    99	    body = "\n".join(blocks)
   100	    path.write_text(f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n')
   101	
   102	
   103	# --- GRB channel (unbinned, validated stage2 chain) ---------------------------
   104	
   105	def prep_grb(wd: Path, name: str, ra: float, dec: float, t0_met: float,
   106	             ph_list: Path, ft2: Path,
   107	             tstart_rel: float = -300.0, tstop_rel: float = 1000.0,
   108	             roi: float = 12.0,
   109	             gal_norm: float | None = 1.0, iso_norm: float | None = 1.0,
   110	             target_index_free: bool = True,
   111	             force: bool = False) -> dict:
   112	    """Diffuse norms default FROZEN at nominal (PROFILE_GRB_R3: a ~1300 s
   113	    window has no leverage to fit them; free norms bound-stick). Target
   114	    power-law index free by default (validated stage2 convention) so
   115	    detections report a fitted Gamma."""
   116	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   117	    if not (wd / "ft2.fits").exists():
   118	        shutil.copy(ft2, wd / "ft2.fits")
   119	
   120	    sel = wd / "selected.fits"
   121	    if force or not sel.exists():
   122	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   123	               ra=ra, dec=dec, rad=roi,
   124	               tmin=t0_met + tstart_rel, tmax=t0_met + tstop_rel,
   125	               emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
   126	
   127	    mkt = wd / "gtmktime.fits"
   128	    if force or not mkt.exists():
   129	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   130	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
   131	    if force or not (wd / "ft1.fits").exists():
   132	        # triplet input = the GTI-filtered file, so the multiplet scan sees
   133	        # exactly the events the likelihood analyzes (codex run-1 minor)
   134	        shutil.copy(mkt, wd / "ft1.fits")
   135	    n = n_events(mkt)
   136	    if n < 5:
   137	        return dict(status="FAIL_too_few_events", n_events=n)
   138	
   139	    ltc = wd / "ltcube.fits"
   140	    if force or not ltc.exists():
   141	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   142	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=105.0)
   143	
   144	    _write_xml(wd / "model.xml",
   145	               [_target_block(name, ra, dec, free_index=target_index_free),
   146	                _gal_block(gal_norm), _iso_block(iso_norm)],
   147	               f"{name} model")
   148	    _write_xml(wd / "model_nogrb.xml",
   149	               [_gal_block(gal_norm), _iso_block(iso_norm)],
   150	               f"{name} null model")
   151	
   152	    drsp = wd / "diffrsp.fits"
   153	    if force or not drsp.exists():
   154	        shutil.copy(mkt, drsp)
   155	        run_gt("gtdiffrsp", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   156	               srcmdl=str(wd / "model.xml"), irfs=IRF)
   157	
   158	    emp = wd / "expmap.fits"
   159	    if force or not emp.exists():
   160	        run_gt("gtexpmap", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   161	               expcube=str(ltc), outfile=str(emp),
   162	               irfs=IRF, srcrad=roi + 10, nlong=120, nlat=120, nenergies=20)
   163	
   164	    meta = dict(status="ok", n_events=n, wd=str(wd), channel="grb",
   165	                roi=roi, tstart_rel=tstart_rel, tstop_rel=tstop_rel,
   166	                zmax=105.0, evclass=128, evtype=3, irf=IRF,
   167	                gal_norm=gal_norm, iso_norm=iso_norm,
   168	                target_index_free=target_index_free)
   169	    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
   170	    return meta
   171	
   172	
   173	# --- SN channel (binned, long window) ----------------------------------------
   174	
   175	def prep_sn(wd: Path, name: str, ra: float, dec: float,
   176	            met_start: float, met_stop: float,
   177	            ph_list: Path, ft2: Path,
   178	            select_rad: float = 15.0, npix: int = 200, binsz: float = 0.05,
   179	            enumbins: int = 24, zmax: float = 100.0,
   180	            fgl_radius: float = 15.0, free_radius: float = 3.0,
   181	            gal_norm: float | None = None, free_sources: tuple = (),
   182	            edisp_bins: int = -2,
   183	            force: bool = False) -> dict:
   184	    """gal_norm: None -> Gal diffuse norm free; value -> frozen (paper W2: 0.89).
   185	    free_sources: 4FGL names whose norms are freed regardless of free_radius.
   186	    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
   187	    from fgl_xml import build_blocks
   188	
   189	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   190	    if not (wd / "ft2.fits").exists():
   191	        shutil.copy(ft2, wd / "ft2.fits")
   192	
   193	    sel = wd / "selected.fits"
   194	    if force or not sel.exists():
   195	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   196	               ra=ra, dec=dec, rad=select_rad,
   197	               tmin=met_start, tmax=met_stop,
   198	               emin=100.0, emax=1e5, zmax=zmax, evclass=128, evtype=3)
   199	    mkt = wd / "gtmktime.fits"
   200	    if force or not mkt.exists():
   201	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   202	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)",
   203	               roicut="no")
   204	    n = n_events(mkt)
   205	    if n < 50:
   206	        return dict(status="FAIL_too_few_events", n_events=n)
   207	
   208	    ltc = wd / "ltcube.fits"
   209	    if force or not ltc.exists():
   210	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   211	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=zmax)
   212	
   213	    ccube = wd / "ccube.fits"
   214	    if force or not ccube.exists():
   215	        run_gt("gtbin", algorithm="CCUBE", evfile=str(mkt),
   216	               scfile=str(wd / "ft2.fits"), outfile=str(ccube),
   217	               nxpix=npix, nypix=npix, binsz=binsz, coordsys="CEL",
   218	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   219	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   220	
   221	    bexp = wd / "bexpmap.fits"
   222	    if force or not bexp.exists():
   223	        # must cover every model source (fgl_radius) + PSF margin, else
   224	        # gtsrcmaps dies with "outside of the map boundaries": 35 deg wide
   225	        run_gt("gtexpcube2", infile=str(ltc), cmap="none", outfile=str(bexp),
   226	               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
   227	               nxpix=700, nypix=700, binsz=binsz, coordsys="CEL",
   228	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   229	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   230	
   231	    blocks = [_target_block(name, ra, dec, gamma=-2.0, free_index=False),
   232	              _gal_block(gal_norm), _iso_block()]
   233	    # native DR4 spectral shapes (LogParabola / PLSuperExpCutoff4) — the
   234	    # PowerLaw-only simplifier is a GRB-window approximation, not valid over
   235	    # a long SN integration (codex run-1 major)
   236	    fgl_blocks, shape_counts = build_blocks(
   237	        str(FGL_CATALOG), ra, dec, fgl_radius,
   238	        free_radius=free_radius, exclude_radius=0.1,
   239	        free_sources=tuple(free_sources), exact_shapes=True)
   240	    n4fgl = sum(shape_counts.values())
   241	    _write_xml(wd / "model.xml", blocks + fgl_blocks, f"{name} + 4FGL-DR4")
   242	
   243	    srcmaps = wd / "srcmaps.fits"
   244	    if force or not srcmaps.exists():
   245	        run_gt("gtsrcmaps", scfile=str(wd / "ft2.fits"), expcube=str(ltc),
   246	               cmap=str(ccube), srcmdl=str(wd / "model.xml"),
   247	               bexpmap=str(bexp), outfile=str(srcmaps), irfs=IRF,
   248	               edisp_bins=edisp_bins, ptsrc="yes")
   249	
   250	    meta = dict(status="ok", n_events=n, n_4fgl=n4fgl,
   251	                fgl_shape_counts=shape_counts, wd=str(wd), channel="sn",
   252	                npix=npix, binsz=binsz, enumbins=enumbins, zmax=zmax,
   253	                edisp_bins=edisp_bins, gal_norm=gal_norm,
   254	                free_radius=free_radius, free_sources=list(free_sources))
   255	    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
   256	    return meta

exec
/bin/zsh -lc "nl -ba engine/regress_emptyfield.py | sed -n '1,58p;180,215p'
nl -ba engine/profiles.py | sed -n '1,115p'
nl -ba engine/rubinlat_search.py | sed -n '225,395p;500,595p'
nl -ba engine/connector.py | sed -n '70,180p'
nl -ba engine/fetch.py | sed -n '35,75p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — empty field UL + injected-source recovery.
     2	
     3	PROJECT_BRIEF §9 M1b exit criteria covered here:
     4	  (a) "empty-field UL present with converged fit"
     5	  (b) "injected source at 3x UL recovered with TS >= 25"
     6	
     7	Field (run 2): (RA, Dec) = (354.0, -11.75) — b = -66.6 deg, nearest 4FGL-DR4
     8	source 4.375 deg away (grid-searched over the pinned catalog; codex run-1
     9	finding: the run-1 seed (150, 55) had the Signif_Avg=211 FSRQ
    10	4FGL J0957.6+5523 only 0.51 deg away, invalidating "empty"). GRB-channel
    11	window (-300 s, +1000 s), T0 anchored inside a real FoV passage.
    12	
    13	Injection method (documented for audit): gtobssim generates ONLY the injected
    14	point source (PowerLaw Gamma=2, integral 0.1-100 GeV flux = 3x the measured
    15	95% UL) against the real FT2 pointing; its photons are superposed on the REAL
    16	empty-field events (real background, no diffuse simulation), gtdiffrsp is
    17	recomputed on the merged file, and the standard seeded likelihood is re-run.
    18	"""
    19	import json
    20	import shutil
    21	import sys
    22	from pathlib import Path
    23	
    24	import numpy as np
    25	from astropy.io import fits
    26	
    27	ENGINE = Path(__file__).resolve().parent
    28	sys.path.insert(0, str(ENGINE))
    29	
    30	from fetch import fetch
    31	from prep import prep_grb, run_gt, GAL_TEMPLATE, ISO_SOURCE  # noqa: F401
    32	from rubinlat_search import (fermi_env, find_observable_t0, run_search,
    33	                             write_report)
    34	
    35	NAME = "EMPTYFIELD2"
    36	RA, DEC = 354.0, -11.75
    37	DAY_MET = 454809600.0           # 2015-06-01 00:00:00 UTC (quiet survey epoch)
    38	FETCH = ENGINE.parent / "data" / "fetch" / (NAME + "_day")
    39	WD = ENGINE.parent / "data" / "runs" / (NAME + "_r4")
    40	WD_INJ = ENGINE.parent / "data" / "runs" / (NAME + "_r4_inj")
    41	
    42	SIM_XML = """<source_library title="injection">
    43	  <source name="INJECTED" flux="{flux_m2}">
    44	    <spectrum escale="MeV">
    45	      <particle name="gamma">
    46	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
    47	      </particle>
    48	      <celestial_dir ra="{ra}" dec="{dec}"/>
    49	    </spectrum>
    50	  </source>
    51	</source_library>
    52	"""
    53	
    54	
    55	def merge_and_select(real_selected: Path, sim_ft1: Path, wd_inj: Path,
    56	                     ft2: Path, ra: float, dec: float, radius_deg: float,
    57	                     t0: float):
    58	    """Superpose ALL simulated rows on the real post-gtselect file, then run
   180	        print(f"[inject] TS={ts_inj:.2f}, fit_status={fst_inj}", flush=True)
   181	
   182	    gate = "PASS" if (ok_empty and ok_inj) else "FAIL"
   183	    print(f"\nREGRESSION GATE (empty UL + 3xUL recovery TS>=25): {gate}"
   184	          f"  [TS_empty={ts0:.2f}, UL={ul}, TS_inj={ts_inj}, n_inj={n_inj}]",
   185	          flush=True)
   186	    (WD / "gate.json").write_text(json.dumps(
   187	        dict(gate=gate, ts_empty=ts0, ul95=ul,
   188	             ul_method=lk["ul_method"], ul_status=lk["ul_status"],
   189	             fit_status_empty=lk["fit_status"],
   190	             ts_injected=ts_inj, n_injected_analyzed=n_inj,
   191	             fit_status_injected=fst_inj, inj_flux_factor=3.0,
   192	             fit_quality_empty=fq, fit_quality_injected=fq_inj,
   193	             ul_diagnostics=lk.get("ul_diagnostics"),
   194	             ul_reference_index=lk.get("ul_reference_index"),
   195	             sim_index=2.0,
   196	             seed=dict(ra=RA, dec=DEC, nearest_4fgl_deg=4.375))))
   197	    sys.exit(0 if gate == "PASS" else 1)
   198	
   199	
   200	if __name__ == "__main__":
   201	    main()
     1	"""rubinlat analysis profiles — THE single source of configuration truth.
     2	
     3	Both the end-to-end CLI (rubinlat_run.py) and every regression driver consume
     4	these dicts; neither may restate analysis parameters inline (codex M1b run-1
     5	finding: the SN gate validated a configuration the CLI never ran).
     6	
     7	Versioning: bump the release tag when any value changes; the audit MANIFEST
     8	hashes this file, which pins every profile parameter.
     9	
    10	UL estimator (predeclared, immutable per release): Bayesian 95% CL via
    11	IntegralUpperLimit.calc_int (Helene 1983) — the convention of the SN reference
    12	paper (A&A 709 A229) and of notes/sn2017egm_regression_target.md. There is NO
    13	fallback estimator: if calc_int fails, the pipeline reports ul=None with
    14	ul_status="failed" and any gate requiring a UL fails closed.
    15	(Disclosure: run-1 used the profile-likelihood UpperLimits first, switched
    16	after the injection fixture exposed its under-coverage at the zero-count
    17	floor; see audits/M1b_engine/run2/KNOWN_LIMITS.md.)
    18	"""
    19	
    20	PROFILE_GRB_R3 = dict(
    21	    release="GRB-r3",
    22	    channel="grb",
    23	    # window & selection
    24	    tstart_rel_s=-300.0, tstop_rel_s=1000.0, select_radius_deg=12.0,
    25	    emin_mev=100.0, emax_mev=1e5, zmax_deg=105.0,
    26	    evclass=128, evtype=3, irf="P8R3_SOURCE_V3",
    27	    mktime_filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes",
    28	    # model: diffuse + target only (validated stage2 convention for short
    29	    # windows; field sources contribute negligibly in 1300 s).
    30	    # Diffuse norms FROZEN at nominal 1.0: a ~1300 s window has no leverage
    31	    # to fit them and leaving them free drives the isotropic norm into its
    32	    # lower bound (codex M1b run-2: bound-stuck nuisance in all three
    33	    # short-window fits). Freezing at nominal is the standard short-window
    34	    # convention (gtburst). Target power-law index FREE (as in the validated
    35	    # stage2 chain), so detections report a fitted Gamma for sigma_sys.
    36	    field_sources=False,
    37	    gal_norm=1.0, iso_norm=1.0,
    38	    target_index_free=True,
    39	    # detection / refinement
    40	    detection_ts=25.0,
    41	    tsmap_half_deg=0.5, tsmap_binsz_deg=0.02,
    42	    # fit quality: no free parameter may sit within this fraction of its
    43	    # bound range from a bound (target normalization exempt on the UL path)
    44	    bound_tol_frac=1e-3,
    45	    # UL estimator (see module docstring)
    46	    ul_method="bayesian_calc_int_95",
    47	    # sigma_sys covariates: from gtsrcprob photons with P > this threshold;
    48	    # if srcprob fails, sigma_sys is OMITTED (never proxy covariates)
    49	    srcprob_min=0.90,
    50	)
    51	
    52	PROFILE_SN_R3 = dict(
    53	    release="SN-r3",
    54	    channel="sn",
    55	    select_radius_deg=15.0, emin_mev=100.0, emax_mev=1e5, zmax_deg=100.0,
    56	    evclass=128, evtype=3, irf="P8R3_SOURCE_V3",
    57	    mktime_filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="no",
    58	    npix=200, binsz_deg=0.05, enumbins=24, proj="STG",
    59	    edisp_bins=-2,
    60	    fgl_radius_deg=15.0, fgl_exact_shapes=True, fgl_exclude_radius_deg=0.1,
    61	    # general profile: Gal + iso norms free, field-source norms free < 3 deg
    62	    gal_norm=None, free_radius_deg=3.0, free_sources=(),
    63	    detection_ts=25.0,
    64	    # 2-dof TS convention: index freed whenever frozen-Gamma fit gives TS>=10
    65	    free_index_refit_ts=10.0,
    66	    bound_tol_frac=1e-3,
    67	    ul_method="bayesian_calc_int_95",
    68	    monitor_days=365.0,
    69	)
    70	
    71	# Per-target overrides used by regression fixtures ONLY, each with a rationale.
    72	# A regression that applies one must gate with the override DISCLOSED in its
    73	# gate.json (field "profile_overrides").
    74	REGRESSION_OVERRIDES = {
    75	    # SN 2017egm W2: the reference paper's exact spectral-window recipe
    76	    # (A&A 709 A229 Sect. 3.3): Gal norm frozen at their 20-month value,
    77	    # iso free, only the ROI's brightest source free.
    78	    "SN2017egm_W2_paper_recipe": dict(
    79	        gal_norm=0.89, free_radius_deg=0.0,
    80	        free_sources=("4FGL J1015.0+4926",)),
    81	}
   225	
   226	def seeded_likelihood(wd: Path, name: str, ra: float, dec: float,
   227	                      irf: str = "P8R3_SOURCE_V3",
   228	                      events: str = "diffrsp.fits",
   229	                      ul_reference_index: float = 2.0) -> LikelihoodResult:
   230	    """Unbinned likelihood at the seed. Detects (TS>=25) -> flux+index, else a
   231	    95% CL integral upper limit. Reuses the cached data-prep products in wd."""
   232	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
   233	    from UpperLimits import UpperLimits
   234	
   235	    obs = UnbinnedObs(str(wd / events), str(wd / "ft2.fits"),
   236	                      expMap=str(wd / "expmap.fits"), expCube=str(wd / "ltcube.fits"),
   237	                      irfs=irf)
   238	    like = UnbinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   239	    fit_status, quality = _fit_with_status(like, target=name)
   240	    ts = float(like.Ts(name))
   241	    npred = float(like.NpredValue(name))
   242	    detected = ts >= DETECTION_TS
   243	    idx = idx_err = flux = flux_err = ul = None
   244	    ul_method = ul_status = None
   245	    ul_diag = None
   246	    try:
   247	        idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   248	        idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   249	    except Exception:
   250	        pass
   251	    if detected:
   252	        flux = float(like.flux(name, energyFlux=False))
   253	        try:
   254	            flux_err = float(like.fluxError(name, energyFlux=False))
   255	        except Exception:
   256	            flux_err = None
   257	    else:
   258	        # UL under a FIXED reference spectrum (standard practice, and the
   259	        # hypothesis any injection test must match — codex r3 F7: a free-index
   260	        # UL is not comparable to a Gamma=2 injected source)
   261	        try:
   262	            ip = like.model[name].funcs["Spectrum"].getParam("Index")
   263	            ip.setValue(-abs(ul_reference_index))
   264	            ip.setFree(False)
   265	            fit_status, quality = _fit_with_status(
   266	                like, target=name, target_norm_lower_exempt=True)
   267	            ts = float(like.Ts(name))
   268	            idx, idx_err = -abs(ul_reference_index), 0.0
   269	        except Exception as e:
   270	            return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err,
   271	                                    None, npred, -3, "bayesian_calc_int_95",
   272	                                    f"failed: index freeze: {e}", quality, None)
   273	        ul, ul_status, ul_diag = _upper_limit_95(like, name)
   274	        ul_method = "bayesian_calc_int_95"
   275	    like.writeXml(str(wd / "model_fitted.xml"))   # for gtsrcprob covariates
   276	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul,
   277	                            npred, fit_status, ul_method, ul_status,
   278	                            quality, ul_diag, float(ul_reference_index))
   279	
   280	
   281	# --- (1b) binned likelihood (SN channel: long window, prep_sn products) ------
   282	
   283	def seeded_binned_likelihood(wd: Path, name: str,
   284	                             irf: str = "P8R3_SOURCE_V3",
   285	                             free_index_refit: bool = True) -> LikelihoodResult:
   286	    """Binned likelihood on prep_sn products (srcmaps/ltcube/bexpmap/model.xml).
   287	    Detection fit runs with the model's frozen Gamma=2 (the paper's
   288	    trial-minimizing convention); on detection, the index is freed and refit
   289	    to report a spectrum."""
   290	    from BinnedAnalysis import BinnedObs, BinnedAnalysis
   291	
   292	    obs = BinnedObs(srcMaps=str(wd / "srcmaps.fits"),
   293	                    expCube=str(wd / "ltcube.fits"),
   294	                    binnedExpMap=str(wd / "bexpmap.fits"), irfs=irf)
   295	    # energy dispersion FAILS CLOSED (codex M1b run-2): the prep metadata is
   296	    # required, and a nonzero edisp_bins there MUST be honored — any failure
   297	    # importing/constructing BinnedConfig raises instead of silently
   298	    # proceeding without edisp.
   299	    meta = json.loads((wd / "prep_meta.json").read_text())
   300	    eb = int(meta["edisp_bins"])
   301	    if eb:
   302	        from BinnedAnalysis import BinnedConfig
   303	        like = BinnedAnalysis(obs, str(wd / "model.xml"),
   304	                              optimizer="NewMinuit",
   305	                              config=BinnedConfig(edisp_bins=eb))
   306	    else:
   307	        like = BinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   308	    fit_status, quality = _fit_with_status(like, target=name)
   309	    ts = float(like.Ts(name, reoptimize=True))
   310	    idx = idx_err = flux = flux_err = ul = None
   311	    ul_method = ul_status = None
   312	    ul_diag = None
   313	    # The reference analyses (A&A 709 A229 Sect. 3.3) quote the 2-dof TS with
   314	    # the index FREE; refit whenever the frozen-Gamma fit shows a hint, so the
   315	    # reported TS follows the same convention. A refit failure is RECORDED
   316	    # (fit_status=-2), never swallowed — the Gamma gate must see it.
   317	    if ts >= 10.0 and free_index_refit:
   318	        try:
   319	            like.model[name].funcs["Spectrum"].getParam("Index").setFree(True)
   320	            fit_status, quality = _fit_with_status(like, target=name)
   321	            ts = float(like.Ts(name, reoptimize=True))
   322	            idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   323	            idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   324	        except Exception:
   325	            fit_status = -2
   326	    npred = float(like.NpredValue(name))   # after the FINAL accepted fit
   327	    detected = ts >= DETECTION_TS
   328	    if detected:
   329	        flux = float(like.flux(name, energyFlux=False))
   330	        try:
   331	            flux_err = float(like.fluxError(name, energyFlux=False))
   332	        except Exception:
   333	            flux_err = None
   334	    else:
   335	        ul, ul_status, ul_diag = _upper_limit_95(like, name)
   336	        ul_method = "bayesian_calc_int_95"
   337	    like.writeXml(str(wd / "model_fitted.xml"))
   338	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul,
   339	                            npred, fit_status, ul_method, ul_status,
   340	                            quality, ul_diag)
   341	
   342	
   343	# --- (2) TS-map position refinement (GRB detections) --------------------------
   344	# Ported from the VALIDATED stage2_localize.py (fit_r90 + gttsmap null-model
   345	# convention: the TS map is computed with the no-target model, per the LTF).
   346	
   347	def _fit_r90(tsmap_path: Path) -> dict:
   348	    from astropy.wcs import WCS
   349	    with fits.open(tsmap_path) as h:
   350	        ts = h[0].data.astype(float)
   351	        wcs = WCS(h[0].header)
   352	    iy, ix = np.unravel_index(np.argmax(ts), ts.shape)
   353	    ts_max = float(ts[iy, ix])
   354	    best_ra, best_dec = [float(x) for x in wcs.all_pix2world(ix, iy, 0)]
   355	    yy, xx = np.indices(ts.shape)
   356	    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
   357	    sep = SkyCoord(best_ra * u.deg, best_dec * u.deg).separation(
   358	        SkyCoord(ra_g * u.deg, dec_g * u.deg)).degree
   359	    r90 = float(sep[ts >= ts_max - 4.61].max()) if (ts >= ts_max - 4.61).any() else float("nan")
   360	    r68 = float(sep[ts >= ts_max - 2.30].max()) if (ts >= ts_max - 2.30).any() else float("nan")
   361	    hw = (ts.shape[0] / 2.0) * abs(wcs.wcs.cdelt[0])
   362	    return dict(best_ra=best_ra, best_dec=best_dec, ts_max=ts_max,
   363	                r90_stat_deg=r90, r68_stat_deg=r68,
   364	                map_half_width_deg=hw, r90_at_map_edge=bool(r90 > 0.9 * hw))
   365	
   366	
   367	def refine_position(wd: Path, ra: float, dec: float,
   368	                    half_deg: float = 0.5, binsz: float = 0.02,
   369	                    irf: str = "P8R3_SOURCE_V3") -> dict:
   370	    """Unbinned gttsmap around the seed with the null (no-target) model, then
   371	    argmax + Delta-TS contour radii. Requires prep_grb products in wd."""
   372	    from GtApp import GtApp
   373	    tsmap = wd / "tsmap_nogrb.fits"
   374	    if not tsmap.exists():
   375	        nside = int(round(2 * half_deg / binsz))
   376	        a = GtApp("gttsmap")
   377	        for k, v in dict(
   378	                scfile=str(wd / "ft2.fits"), evfile=str(wd / "diffrsp.fits"),
   379	                expcube=str(wd / "ltcube.fits"), expmap=str(wd / "expmap.fits"),
   380	                srcmdl=str(wd / "model_nogrb.xml"), outfile=str(tsmap),
   381	                irfs=irf, optimizer="MINUIT", ftol=1e-3, statistic="UNBINNED",
   382	                nxpix=nside, nypix=nside, binsz=binsz,
   383	                coordsys="CEL", xref=ra, yref=dec, proj="AIT").items():
   384	            a[k] = v
   385	        a.run()
   386	    fit = _fit_r90(tsmap)
   387	    fit["offset_from_seed_deg"] = float(
   388	        SkyCoord(fit["best_ra"] * u.deg, fit["best_dec"] * u.deg).separation(
   389	            SkyCoord(ra * u.deg, dec * u.deg)).deg)
   390	    return fit
   391	
   392	
   393	# --- auto-covariates ----------------------------------------------------------
   394	
   395	def find_observable_t0(ft2: Path, ra: float, dec: float,
   500	        window_s=window_s, radius_deg=radius_deg,
   501	        photons=[(float(a), float(b), float(cc)) for a, b, cc in zip(tt, ee, ss)][:50])
   502	
   503	
   504	# --- (4) sigma_sys-aware region ----------------------------------------------
   505	
   506	def sigma_sys_region(theta_off: float, n_phot: float, emax_gev: float,
   507	                     gamma: float, r90_stat: float | None):
   508	    """Corrected region via the validated calibration (GRB-domain only)."""
   509	    import sys
   510	    sys.path.insert(0, "/Users/salim/Desktop/Projects/LAT_Localization_Systematics")
   511	    import lat_sigma_sys as L
   512	    ss = L.sigma_sys(theta_off, n_phot, emax_gev, gamma)  # (median, p16, p84)
   513	    r90t = None
   514	    if r90_stat is not None:
   515	        r90t = L.r90_corrected(r90_stat, theta_off, n_phot, emax_gev, gamma)[0]  # median
   516	    return float(ss[0]), (float(r90t) if r90t is not None else None)
   517	
   518	
   519	# --- driver + report ---------------------------------------------------------
   520	
   521	def run_search(wd, ra, dec, t0_met, name="TARGET", channel="grb",
   522	               theta_off=None, emax_gev=None, r90_stat=None, gamma=-2.0):
   523	    """Orchestrate the seeded search on prepared data in `wd` and build a report.
   524	    `wd` must already contain the fermitools products (ft1/ft2/diffrsp/expmap/
   525	    ltcube/model.xml) — data prep is the stage2 chain, reused separately."""
   526	    wd = Path(wd)
   527	    fermi_env(pfiles_dir=wd / "pfiles")   # keep the run-local PFILES (codex r3 F2)
   528	
   529	    binned = channel == "sn" and (wd / "srcmaps.fits").exists()
   530	    if binned:
   531	        lk = seeded_binned_likelihood(wd, name)
   532	    else:
   533	        lk = seeded_likelihood(wd, name, ra, dec)
   534	    trip = None
   535	    if channel == "grb":
   536	        trip = triplet_search(wd / "ft1.fits", ra, dec, t0_met)
   537	
   538	    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
   539	    # calibration is for short-window GRB localizations; never applied to SN).
   540	    # N_phot/E_max come from gtsrcprob P>0.9 photons per the calibration's
   541	    # definition; if srcprob is unavailable, sigma_sys is OMITTED (no proxies).
   542	    srcprob = None
   543	    if channel == "grb":
   544	        if theta_off is None:
   545	            theta_off = theta_off_from_ft2(wd / "ft2.fits", ra, dec, t0_met)
   546	        if emax_gev is None and lk.detected:
   547	            srcprob = srcprob_covariates(wd, name)
   548	            if srcprob and srcprob.get("n_phot", 0) > 0:
   549	                emax_gev = srcprob["emax_gev"]
   550	
   551	    # TS-map refinement for GRB detections (needs prep_grb's null model)
   552	    refined = None
   553	    if (channel == "grb" and lk.detected
   554	            and (wd / "model_nogrb.xml").exists()):
   555	        try:
   556	            refined = refine_position(wd, ra, dec)
   557	            if r90_stat is None:
   558	                r90_stat = refined["r90_stat_deg"]
   559	        except Exception as e:
   560	            refined = dict(error=str(e))
   561	
   562	    ss_deg = r90t = None
   563	    if (channel == "grb" and theta_off is not None and emax_gev is not None
   564	            and srcprob and srcprob.get("n_phot", 0) > 0):
   565	        ss_deg, r90t = sigma_sys_region(theta_off, float(srcprob["n_phot"]),
   566	                                        emax_gev, lk.index or gamma, r90_stat)
   567	
   568	    if lk.detected:
   569	        verdict = (f"LAT DETECTION: TS={lk.ts:.0f} (>=%.0f), flux={lk.flux:.2e} ph/cm2/s. "
   570	                   % DETECTION_TS) + "Report to team; candidate GeV counterpart."
   571	    else:
   572	        uls = f"{lk.upper_limit:.2e}" if lk.upper_limit else "n/a"
   573	        verdict = (f"No LAT detection (TS={lk.ts:.1f} < {DETECTION_TS:.0f}); "
   574	                   f"95% UL = {uls} ph/cm2/s.")
   575	        if trip and trip.best_multiplet >= 3:
   576	            verdict += (f" FLAG: {trip.best_multiplet}-photon multiplet within 100 s "
   577	                        f"({trip.max_energy_mev/1000:.1f} GeV max) — GRB-like, inspect.")
   578	
   579	    rep = SearchReport(
   580	        ra_deg=ra, dec_deg=dec, t0_met=t0_met, channel=channel,
   581	        theta_off_deg=theta_off,
   582	        likelihood=asdict(lk),
   583	        triplet=asdict(trip) if trip else None,
   584	        sigma_sys_deg=ss_deg, r90_total_deg=r90t, verdict=verdict,
   585	        refined=refined)
   586	    return rep
   587	
   588	
   589	def write_report(rep, out_dir):
   590	    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
   591	    (out / "report.json").write_text(json.dumps(asdict(rep), indent=2))
   592	    lk = rep.likelihood
   593	    md = [f"# LAT search report", "",
   594	          f"- Position: RA={rep.ra_deg:.4f}, Dec={rep.dec_deg:.4f}  (channel: {rep.channel})",
   595	          f"- Seeded likelihood: **TS = {lk['ts']:.1f}**, Npred = {lk['npred']:.1f}",
    70	
    71	
    72	def _channel_from_class(cls: str) -> str:
    73	    c = (cls or "").lower()
    74	    if any(k in c for k in GRBLIKE):
    75	        return "grb"
    76	    if any(k in c for k in SNLIKE):
    77	        return "sn"
    78	    return "sn"
    79	
    80	
    81	def _finite(v) -> float | None:
    82	    """float(v) if it is a real finite number, else None. LSST alert packets
    83	    are nullable-by-design (PROJECT_BRIEF [F7]) — every field access must
    84	    survive None/NaN/strings."""
    85	    if v is None:
    86	        return None
    87	    try:
    88	        f = float(v)
    89	    except (TypeError, ValueError):
    90	        return None
    91	    import math
    92	    return f if math.isfinite(f) else None
    93	
    94	
    95	def _pick_finite(row: dict, candidates) -> tuple[str, float] | tuple[None, None]:
    96	    """First candidate key (case-insensitive) whose value is a finite number
    97	    — a matching key with a null value does NOT stop the search."""
    98	    lower = {k.lower(): k for k in row}
    99	    for c in candidates:
   100	        if c in lower:
   101	            f = _finite(row[lower[c]])
   102	            if f is not None:
   103	                return lower[c], f
   104	    return None, None
   105	
   106	
   107	def _parse_rows(rows: list, name: str, broker: str) -> AlertTarget:
   108	    if not rows:
   109	        raise ValueError(f"{broker}: no alerts for {name}")
   110	    epochs = []   # (mjd, row, key, scale)
   111	    for r in rows:
   112	        km, vm = _pick_finite(r, MJD_KEYS)
   113	        if km is not None:
   114	            scale = "tai" if "tai" in km.lower() else "utc"
   115	            epochs.append((vm, r, km, scale))
   116	            continue
   117	        kj, vj = _pick_finite(r, JD_KEYS)
   118	        if kj is not None:
   119	            epochs.append((vj - 2400000.5, r, kj, "utc"))
   120	    if not epochs:
   121	        raise ValueError(
   122	            f"{broker}: no finite epoch in any row; keys seen: {sorted(rows[0])[:20]}")
   123	    epochs.sort(key=lambda t: t[0])
   124	    t0_mjd, _, epoch_key, epoch_scale = epochs[0]
   125	    # position: newest row with a finite (ra, dec) pair; walk back if nulled
   126	    kra = kdec = None
   127	    ra = dec = None
   128	    pos_row_offset = None
   129	    for i, (_, r, _, _) in enumerate(reversed(epochs)):
   130	        kra, ra = _pick_finite(r, RA_KEYS)
   131	        kdec, dec = _pick_finite(r, DEC_KEYS)
   132	        if kra is not None and kdec is not None:
   133	            pos_row_offset = i
   134	            break
   135	    if ra is None or dec is None:
   136	        raise ValueError(
   137	            f"{broker}: no row with finite ra/dec; keys seen: {sorted(rows[0])[:20]}")
   138	    newest = epochs[-1][1]
   139	    kcls = None
   140	    cls = ""
   141	    for _, r, _, _ in reversed(epochs):
   142	        lower = {k.lower(): k for k in r}
   143	        for c in CLS_KEYS:
   144	            if c in lower and r[lower[c]] not in (None, "", "nan"):
   145	                kcls, cls = lower[c], str(r[lower[c]])
   146	                break
   147	        if kcls:
   148	            break
   149	    return AlertTarget(
   150	        name=name, ra=ra, dec=dec, t0_mjd=t0_mjd,
   151	        channel=_channel_from_class(cls), broker=broker, classification=cls,
   152	        epoch_scale=epoch_scale,
   153	        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
   154	                                    classification=kcls),
   155	                  epoch_scale=epoch_scale,
   156	                  pos_rows_from_newest=pos_row_offset,
   157	                  n_alerts=len(rows)))
   158	
   159	
   160	# --- Fink / LSST (the Rubin path — primary) ----------------------------------
   161	
   162	def _pick_id(row: dict, candidates) -> tuple[str, object] | tuple[None, None]:
   163	    """First candidate key with a non-null value, returned VERBATIM — never
   164	    through float() (18-digit diaObjectIds lose precision as floats)."""
   165	    lower = {k.lower(): k for k in row}
   166	    for c in candidates:
   167	        if c in lower and row[lower[c]] not in (None, "", "nan"):
   168	            return lower[c], row[lower[c]]
   169	    return None, None
   170	
   171	
   172	def fink_lsst_resolve(name_or_id: str) -> int:
   173	    """Resolve a name (TNS etc.) to a numeric diaObjectId via Fink's resolver."""
   174	    r = requests.post(f"{FINK_LSST}/api/v1/resolver",
   175	                      json={"name_or_id": str(name_or_id),
   176	                            "output-format": "json"}, timeout=30)
   177	    r.raise_for_status()
   178	    hits = r.json()
   179	    if not hits:
   180	        raise ValueError(f"Fink/LSST resolver: nothing for {name_or_id!r}")
    35	# Fermi MET counts true elapsed SI seconds since the epoch (leap seconds
    36	# INCLUDED): anchor GRB 090902B trigger 2009-09-02T11:05:08.31 UTC =
    37	# MET 273582310.31, which exceeds the naive day-count by exactly the two
    38	# leap seconds inserted 2001-2009. astropy Time differences are SI seconds
    39	# (TAI-based), so (t - epoch).sec reproduces the anchor. LSST epochs
    40	# (midpointMjdTai) are TAI and must be converted with scale='tai'
    41	# (codex M1b run-1 finding: treating them as UTC shifts MET by ~37 s).
    42	
    43	
    44	def _met_epoch():
    45	    from astropy.time import Time
    46	    return Time("2001-01-01T00:00:00", scale="utc")
    47	
    48	
    49	def mjd_to_met(mjd: float, scale: str = "utc") -> float:
    50	    from astropy.time import Time
    51	    return float((Time(mjd, format="mjd", scale=scale) - _met_epoch()).sec)
    52	
    53	
    54	def met_to_mjd(met: float, scale: str = "utc") -> float:
    55	    from astropy.time import Time, TimeDelta
    56	    t = _met_epoch() + TimeDelta(met, format="sec")
    57	    return float(getattr(t, scale).mjd)
    58	
    59	
    60	def met_now() -> float:
    61	    from astropy.time import Time
    62	    return float((Time.now() - _met_epoch()).sec)
    63	
    64	
    65	@dataclass
    66	class FetchResult:
    67	    name: str
    68	    query_url: str
    69	    status: str            # "ok" | "cached" | error string
    70	    ph_files: list
    71	    ft2: str | None
    72	    n_ph_chunks: int
    73	    dest: str
    74	
    75	

exec
/bin/zsh -lc "shasum -a 256 audits/M1b_engine/run4/MANIFEST.md
stat -f '%SB | %N' -t '%Y-%m-%dT%H:%M:%S%z' engine/rubinlat_search.py engine/regress_grb090902b.py engine/regress_sn2017egm.py engine/regress_emptyfield.py data/runs/GRB090902B_r4/regression.log data/runs/SN2017egm_W2_r4/regression.log data/runs/EMPTYFIELD2_r4/regression.log data/runs/GRB090902B_r4/gate.json data/runs/SN2017egm_W2_r4/gate.json data/runs/EMPTYFIELD2_r4/gate.json
PYTHONDONTWRITEBYTECODE=1 python -c 'import json,pathlib; fs=[pathlib.Path(\"data/runs/GRB090902B_r4/gate.json\"),pathlib.Path(\"data/runs/SN2017egm_W2_r4/gate.json\"),pathlib.Path(\"data/runs/EMPTYFIELD2_r4/gate.json\")]; g,s,e=map(lambda p:json.loads(p.read_text()),fs); print(\"GRB recomputed\",g[\"ts\"]>=1000 and g[\"d_refined_xrt_deg\"]<=.1 and g[\"fit_status\"]==0 and not g[\"fit_quality\"][\"nuisance_at_bound\"] and not g[\"fit_quality\"][\"bad_errors\"] and g[\"fit_quality\"][\"covariance_available\"]); print(\"SN recomputed\",20<=s[\"ts\"]<=40 and 1.7<=-s[\"index\"]<=2.6 and s[\"fit_status\"]==0 and not s[\"fit_quality\"][\"nuisance_at_bound\"] and not s[\"fit_quality\"][\"bad_errors\"] and s[\"fit_quality\"][\"covariance_available\"]); print(\"EMPTY/INJ recomputed\",e[\"ts_empty\"]<25 and e[\"ul95\"]>0 and e[\"ul_status\"]==\"ok\" and e[\"fit_status_empty\"]==0 and e[\"ts_injected\"]>=25 and e[\"fit_status_injected\"]==0); print(\"3x converted\",3*e[\"ul95\"]*1e4)'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
edc2526313c37b242ad6a19a57a4bf9e02cf13075d01866931636247daf18cf0  audits/M1b_engine/run4/MANIFEST.md
2026-07-31T13:57:32-0500 | engine/rubinlat_search.py
2026-07-31T12:55:48-0500 | engine/regress_grb090902b.py
2026-07-31T13:39:21-0500 | engine/regress_sn2017egm.py
2026-07-31T12:59:04-0500 | engine/regress_emptyfield.py
stat: data/runs/GRB090902B_r4/regression.log: stat: No such file or directory
stat: data/runs/SN2017egm_W2_r4/regression.log: stat: No such file or directory
stat: data/runs/EMPTYFIELD2_r4/regression.log: stat: No such file or directory
2026-07-31T22:49:24-0500 | data/runs/GRB090902B_r4/gate.json
2026-07-31T23:02:42-0500 | data/runs/SN2017egm_W2_r4/gate.json
2026-07-31T22:51:35-0500 | data/runs/EMPTYFIELD2_r4/gate.json
GRB recomputed True
SN recomputed True
EMPTY/INJ recomputed True
3x converted 0.027178106220186248

exec
/bin/zsh -lc "rg -n \"\\.log\" audits/M1b_engine/run4/MANIFEST.md | sed -n '1,80p'
find data/runs/GRB090902B_r4 data/runs/SN2017egm_W2_r4 data/runs/EMPTYFIELD2_r4 -type f -name '*.log' -print
find audits/M1b_engine/run4 -maxdepth 2 -type f -print | sort" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
157:a9271695e3d58d0d5fca0fcbfe781ccc0ee2128453c7358ffc681b16a683f87a  data/runs/GRB090902B_r4/regress.log
158:4217aac33ce81afd19833177a41a0253ef0b744ae9a9491a74f757f3fca0dae8  data/runs/SN2017egm_W2_r4/regress.log
159:bbd2cf81c44abff78064a8b2908bc06d5ce8df28c298992b5406b871d3d0c675  data/runs/EMPTYFIELD2_r4/regress.log
161:af2132fc1f4c34c69b0b0643acf72cb6d322f1412de22a29ce5c5d4a4b4f0dd1  data/runs/SN2017egm_W2/regress_run2_ts19.9.log
163:8279dffda1b760436113126529e83b32b00c9c62f5a41f86dc398691a2f13f20  data/runs/SN2017egm_W2/regress.log
165:b7ac1005b6c0601839799164d838265b13ea3d360d7424acdfa4c058a0e97594  data/runs/EMPTYFIELD/regress_run2_profileUL.log
166:3e0fe0d8c4cd8c90833b99a6dca1ab8b60f42bbf2ed3dbfaab93f2bded0b9b29  data/runs/EMPTYFIELD/regress.log
168:7aed96e10db4d98196e1c9c4f0363cd599946339e524d35d30fc476b4d1b86c8  data/runs/GRB090902B_fresh/regress2.log
data/runs/GRB090902B_r4/regress.log
data/runs/SN2017egm_W2_r4/regress.log
data/runs/EMPTYFIELD2_r4/regress.log
audits/M1b_engine/run4/KNOWN_LIMITS.md
audits/M1b_engine/run4/MANIFEST.md
audits/M1b_engine/run4/RERUN.sh
audits/M1b_engine/run4/SPEC.md
audits/M1b_engine/run4/audit_prompt.txt
audits/M1b_engine/run4/codex.pid
audits/M1b_engine/run4/codex_findings.md
audits/M1b_engine/run4/make_manifest.sh

exec
/bin/zsh -lc "stat -f '%SB | %N' -t '%Y-%m-%dT%H:%M:%S%z' data/runs/GRB090902B_r4/regress.log data/runs/SN2017egm_W2_r4/regress.log data/runs/EMPTYFIELD2_r4/regress.log data/runs/GRB090902B_r4/pfiles data/runs/SN2017egm_W2_r4/pfiles data/runs/EMPTYFIELD2_r4/pfiles
nl -ba audits/M1b_engine/run4/MANIFEST.md | sed -n '1,195p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2026-07-31T22:40:33-0500 | data/runs/GRB090902B_r4/regress.log
2026-07-31T22:40:33-0500 | data/runs/SN2017egm_W2_r4/regress.log
2026-07-31T22:40:33-0500 | data/runs/EMPTYFIELD2_r4/regress.log
2026-07-31T22:40:34-0500 | data/runs/GRB090902B_r4/pfiles
2026-07-31T22:40:34-0500 | data/runs/SN2017egm_W2_r4/pfiles
2026-07-31T22:40:34-0500 | data/runs/EMPTYFIELD2_r4/pfiles
     1	# M1b run4 — MANIFEST
     2	
     3	Generated: 2026-08-01T04:03:23Z on Mac.lan
     4	
     5	## Environment
     6	```
     7	python: Python 3.9.20
     8	exact builds:
     9	astropy                          6.0.1                 py39h5b4affa_0          conda-forge
    10	astroquery                       0.4.7                 pyhd8ed1ab_0            conda-forge
    11	fermitools                       2.2.0                 py39h5f0296b_0          fermi
    12	fermitools-data                  0.18                  0                       fermi
    13	numpy                            1.26.4                py39h28c39a1_0          conda-forge
    14	scipy                            1.13.1                py39h038d4f4_0          conda-forge
    15	fermitools installed
    16	astropy 6.0.1
    17	astroquery 0.4.7
    18	numpy 1.26.4
    19	scipy 1.13.1
    20	conda env: /Users/salim/anaconda3/envs/threeML
    21	```
    22	
    23	## Audited sources + bundle docs (SHA256)
    24	```
    25	15f6818ff8fad87f0439629332ad64ccfd1cb0157f01bc75853a129126e677cb  engine/connector.py
    26	65de12157f49a9d8541b4c798d248b31b353e2c733c59a1b18964dbc5900d14e  engine/diffuse_sensitivity.py
    27	134de5750d6edc7b0ecb65bf66526e1b7ba0e68b66d9076d3755664b64336282  engine/fetch.py
    28	c8ceea197c4f3bce4e2a396dddfd768dc6c02336260abd55e0281fe91d1ffe8f  engine/fgl_xml.py
    29	83a18e57a85b10fe6589a319914698deb682982b5535caa7d213fefcb3d6e878  engine/prep.py
    30	ceff7f89e1f2fd99d1b880d531bd08df7fdd2915963576b5058e51247b401be9  engine/profiles.py
    31	db8ba31732d3ef428a65aa4844a439b4c5727a8420568f19355cb6c5da78196f  engine/regress_emptyfield.py
    32	cf4dcc5a5431be4c8c333a068a0d987bb0b4ebe879ff883a37c1615c67913b74  engine/regress_grb090902b.py
    33	af4f2043ff11f1201ed2fda3ee499a2889f30ea1860ff22933092cb864ae2dfe  engine/regress_sn2017egm.py
    34	71bce85412607db2591bed11adbe0cef399895a67c2e3f0af6744e081ddaf822  engine/rubinlat_run.py
    35	5e02b084801b24cb052bde88c02a721d9711ec24c00f7494d146d80fa61625b9  engine/rubinlat_search.py
    36	8b5f729cf60960bd02e0f7dbb1f358bb7a3af90998fd4083f28684867727b320  engine/search_at2026wki.py
    37	fa6f2791a80a93a7fc79fc374f074dc5c34947e37b28ec67ef9c1dbae24b31b8  audits/M1b_engine/run4/SPEC.md
    38	0fc0bb73d5bf33a10e2cb6d4cdb4ccb3b531bdc4bc73d9e016ae4108caf69d09  audits/M1b_engine/run4/KNOWN_LIMITS.md
    39	89315f5c07ef7511592e0f20145808ab16e37a30ba568fdd8a227e846f76e67e  audits/M1b_engine/run4/audit_prompt.txt
    40	16915bdbf67558a1494fbed7a8bfe95296bb224a0c5d18a160c6a7924f49c6dc  audits/M1b_engine/run4/make_manifest.sh
    41	```
    42	
    43	## Helper/config dependencies (SHA256)
    44	```
    45	80536ed667532a93deba21396c8fced25f85d1bb9bf91a0f8a6f1addbe07e0b3  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py
    46	63d9fcf88017d0e7f664f9b475dc52229eb9434f65f01586943cc5aa7f5b0576  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/__init__.py
    47	2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/data/posterior.npz
    48	e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit
    49	fcc2ed9d3aea4babc55b99beaceed1c6066049f6c7a958f86368ceeb9a124996  notes/sn2017egm_regression_target.md
    50	804bebb96808da9f54c74cb38646856e350f12ea1680fdda0fa048753077ac62  PROJECT_BRIEF.md
    51	6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
    52	```
    53	
    54	## Diffuse / CALDB / IRF dependencies (SHA256)
    55	```
    56	2cef0173af218c6aa3d644b5a477eae00b0079d7a11d1a911f897e33fcc56285  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits
    57	db12b756f33d84153e3a3084d9833dafa68f51dbd3c2685c60c5bc9b129fa095  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
    58	808414ef6db1a8e6b7e361021499f55e3f39fb3cc2e3446530f83294de243e87  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits
    59	d8b9df1ed9f1bdb61cabfaddc4824953b1de8ee29910b7802590e075e74ce3f0  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config
    60	2fee015b371b33feda646cf858f71c4c2d6071d8517c704233775cfab75d2adf  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
    61	73cd88da29ce9a0f899c4fc756e0970c16597a7edf8c7d8a54f69dbc4ad636e4  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
    62	a2a4166c17af6a70e86775e86bc32bc1baba82b9c50eee266161d466822b774e  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
    63	d7c0283ebff86a383606d6a446085a942463abc37f506d5545eca16bee787e68  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/caldb.indx
    64	b3c56d08f6979a2124213f83a7f8f653f46cb8f9613ba0079deb215265cf8325  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/irf_index.fits
    65	```
    66	
    67	## Pinned fetch inputs (SHA256)
    68	```
    69	1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
    70	cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
    71	8da1354b7ba91eadfb4905e162586518c003aa5f72c0174b8c737d6e23d8d41f  data/fetch/GRB090902B_fresh/ph_list.txt
    72	d0f46809f8da7833c1448fb7685613c4089d08056b47e7fbc50efc4fd7b9a075  data/fetch/GRB090902B_fresh/fetch_manifest.json
    73	c2f13c690c8ce52d9923ee96888ebffec624b5cc6850a24062f9f439479ef007  data/fetch/SN2017egm_W2_v2/ph_0000.fits
    74	d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/fetch/SN2017egm_W2_v2/ft2.fits
    75	0e085548b9e11b8fb13192c992f8dbfb77f926d790f36f2072095f05107dc1b5  data/fetch/SN2017egm_W2_v2/ph_list.txt
    76	ad3aa5a7ab195a4e0cc4ced0a87f06333623b33e0fb3cf6c3853f2ffed48d829  data/fetch/SN2017egm_W2_v2/fetch_manifest.json
    77	5d9a51a6610291ef3f6b764a214ead3fb5ab470ec5baa5b6ef5bab52b7bc550f  data/fetch/EMPTYFIELD2_day/ph_0000.fits
    78	baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/fetch/EMPTYFIELD2_day/ft2.fits
    79	c8e519788e1009802d4e230e395084dfaaec5a6d0078df5bbc3e0813adc20598  data/fetch/EMPTYFIELD2_day/ph_list.txt
    80	68750fae4b47006d4f89edb7ab5c0c11a123da54aaf39097c79c2cf9ac878344  data/fetch/EMPTYFIELD2_day/fetch_manifest.json
    81	```
    82	
    83	## Chain products per gated run (SHA256, complete)
    84	```
    85	b9e9cb9e6b1ebc72e0c40e895252e9229e8d98d86ac212ed66e0db8f174e5258  data/runs/GRB090902B_r4/tsmap_nogrb.fits
    86	71bbaae237687e8d93dc803c18e4afc92b07333256b51e43b486f5632b085420  data/runs/GRB090902B_r4/gtmktime.fits
    87	5dc59a18daa78c8d534d394c2eb46a5dc1b3f21e916713d92b8d021377779559  data/runs/GRB090902B_r4/model_fitted.xml
    88	71bbaae237687e8d93dc803c18e4afc92b07333256b51e43b486f5632b085420  data/runs/GRB090902B_r4/ft1.fits
    89	bdaffd58e2c824e80ee484471a97955883a0f9210cc35d2a92f162853802b16a  data/runs/GRB090902B_r4/model_nogrb.xml
    90	17d53453ace6d26bfd4fe67e9d801b63a724f166e1e1956731e8f52037822568  data/runs/GRB090902B_r4/rubinlat_report/report.json
    91	4b85df5ebe3381ac76a996b4855bee6b30b79f99351553a1989fb093edfbf346  data/runs/GRB090902B_r4/gate.json
    92	1eaf26fab40e57801e4949dd13742137e7ee4811022469cfb2aa59d12cea1637  data/runs/GRB090902B_r4/expmap.fits
    93	16daccfc75c3b38e75b69cc5064ef844e1350100c528a346426b30216b21adc8  data/runs/GRB090902B_r4/model.xml
    94	16692b2ce6621cad9a125c609975942c2b122be5fdfe14ff229018efd2d889bc  data/runs/GRB090902B_r4/diffrsp.fits
    95	04f6e61f6f906babf4306f73cb07c71369c25356257cf1d5446c18138b3c1078  data/runs/GRB090902B_r4/selected.fits
    96	2f173bcd97986bfc8c407e78ec973c839fe23b359e45a04e7f8d1cbc16f0a092  data/runs/GRB090902B_r4/ltcube.fits
    97	d33b6d0ea5efe6852ad980e81fe3d38d32c14e16c26e2c82962a8baadd6e0f91  data/runs/GRB090902B_r4/prep_meta.json
    98	04ed330549d0d92e72fae31add2f596a3871ca6c9857c0592225fa4d42a68819  data/runs/GRB090902B_r4/srcprob.fits
    99	cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r4/ft2.fits
   100	726717949d7973498e0b0b5b801b9f1901d7a15fbb0f4ac1edb1be84cb906a7b  data/runs/SN2017egm_W2_r4/ccube.fits
   101	d3cba4e9bb81cfd67a15a9b4d372c3ca86146e19bf3268712e7b3ba2c0df275f  data/runs/SN2017egm_W2_r4/gtmktime.fits
   102	79c05335dd57f8bdd65cdbf8a30ac184b49832f3e37bb6eb63d940fcd9474bab  data/runs/SN2017egm_W2_r4/model_fitted.xml
   103	0e87c80ca851ecdffe66061d7f648a205877c288fb48463c3f5dd8f17d6644a6  data/runs/SN2017egm_W2_r4/rubinlat_report/report.json
   104	7c5d3feab6055c61be84f0d563a7e7b0bfb926b19b1de7acaa0911bf609da086  data/runs/SN2017egm_W2_r4/gate.json
   105	b6e7a29104da104001bab8a5132f0fae6b1978889d5d4d9b76a203488808c7ad  data/runs/SN2017egm_W2_r4/model.xml
   106	6b109942a01ba9636e4df879b8f7d70a926f4004f1be90ec603e52aaddc5bf72  data/runs/SN2017egm_W2_r4/selected.fits
   107	74d04de1d36d01e0a100ac05cae60b1fa4fc1c3ddf2b99fabafc0365d52f3565  data/runs/SN2017egm_W2_r4/ltcube.fits
   108	4caa769967b00398187f346a4cc96173a5ed3d4ba22377242028990dd30b366b  data/runs/SN2017egm_W2_r4/prep_meta.json
   109	d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r4/ft2.fits
   110	d2246854c282899cf5cd8c0e1b92262c700173529cc779ffe39b01b753d4a44e  data/runs/SN2017egm_W2_r4/bexpmap.fits
   111	32992f7d4dbd120411226fb63d6a49580df7e87498a33d223bd9241e9df70308  data/runs/SN2017egm_W2_r4/srcmaps.fits
   112	8b7222bdcccbb47f71b912696d4d73d8f80dfc0977aa012278028bbcaf3aa500  data/runs/SN2017egm_W2_r4_paper/ccube.fits
   113	b0f2412f733e001f9a6189727f3051124edb50f4ffffc296e9edd08b1c8c6050  data/runs/SN2017egm_W2_r4_paper/gtmktime.fits
   114	4885d20bf5bfc27a46784f5269b25fbbca43a97995ff43dc7a46f5337ef11ddc  data/runs/SN2017egm_W2_r4_paper/model_fitted.xml
   115	50ad47bc185e51844d615f1e0c48447e04f8b85f94261beb2158bb68aaf30d61  data/runs/SN2017egm_W2_r4_paper/rubinlat_report/report.json
   116	5317970b586b19691a3e8f84c1c9b0fae10af036ff91638f53fa7f0094a413f6  data/runs/SN2017egm_W2_r4_paper/model.xml
   117	740a4708cf3ae03a63aafe400c44700022bf5158115d1f01f3b438b5178f99f2  data/runs/SN2017egm_W2_r4_paper/selected.fits
   118	65fcea43aed19e4db50b51c248a62cc47106a128f71b4bcb0ebda19266c1706c  data/runs/SN2017egm_W2_r4_paper/ltcube.fits
   119	2d7578986b1caa547f0b49f6360ef051309eafe6cf02c979318a44a405f432f0  data/runs/SN2017egm_W2_r4_paper/prep_meta.json
   120	d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r4_paper/ft2.fits
   121	017c82acc952f4bbc12a3200040a0f68d686cbc004b5f5c842959b3884e69c06  data/runs/SN2017egm_W2_r4_paper/bexpmap.fits
   122	fc5f8646df8ecbb31bdc4fe61574ab5af89c32b246e8bfa65b8f7518c737e1ad  data/runs/SN2017egm_W2_r4_paper/srcmaps.fits
   123	bc830d860c292aedcaf53676b7bd386cb44e727cd975be8ab78cb641b0df8eca  data/runs/EMPTYFIELD2_r4/gtmktime.fits
   124	6aa5386621f1134591cb4d09b731f3ee074f9ba78ad635a06367bd18d3f5b41b  data/runs/EMPTYFIELD2_r4/model_fitted.xml
   125	bc830d860c292aedcaf53676b7bd386cb44e727cd975be8ab78cb641b0df8eca  data/runs/EMPTYFIELD2_r4/ft1.fits
   126	bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r4/model_nogrb.xml
   127	9f382ebe253044b20c0d99e5d7c42a2f5693dbd3e0e78f88c293f639989cdd3f  data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json
   128	46f0727a31fd79b7e8ce0b1e33361ac4089409b4c8daca4a2953645a41806057  data/runs/EMPTYFIELD2_r4/gate.json
   129	ab8d513f0b9203355b0ae98c59cf00b402145e6c3c756cff4a45eaa5fa4b3340  data/runs/EMPTYFIELD2_r4/expmap.fits
   130	d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r4/model.xml
   131	f724e5d4cca0995709b4d9510e1f40d4de4c425e879b2d33294e86af3326abca  data/runs/EMPTYFIELD2_r4/diffrsp.fits
   132	2432a2f8be41d230f78b7ecdb6bf9ae22deba27da3619e695a30abc12ccba0db  data/runs/EMPTYFIELD2_r4/selected.fits
   133	10c4676faf3cc01c52f68dc4b21acd1efb6b6434bc3aa0216a74989d81e353f4  data/runs/EMPTYFIELD2_r4/ltcube.fits
   134	66afac52cb96a9fc669666af264974a33f386e7467d1d65f39bddfb80e12de7c  data/runs/EMPTYFIELD2_r4/prep_meta.json
   135	baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r4/ft2.fits
   136	4ba8229ca3c11e6da4ba5867e8f12673baa62f0939a6e54667b744ff0c3e06a9  data/runs/EMPTYFIELD2_r4_inj/tsmap_nogrb.fits
   137	9dc3c54f7d73f63f7c58f167bf99dbd2f911fa94b936c1637168df0bb461e3aa  data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits
   138	6ae3c07827620087a71e7a0d572e3d3b81dde6beb29c958e04da01c061117917  data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits
   139	5a09472bea6a8074c78eb76f7892cc4997d1bb8632eb3e6ada1f4ea049e01606  data/runs/EMPTYFIELD2_r4_inj/model_fitted.xml
   140	9dc3c54f7d73f63f7c58f167bf99dbd2f911fa94b936c1637168df0bb461e3aa  data/runs/EMPTYFIELD2_r4_inj/ft1.fits
   141	bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r4_inj/model_nogrb.xml
   142	7f2c5f1f3efd37ac7605ee6ba305ea76fa4214e0aeedb67a09f44fc4a12833f2  data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json
   143	b420a2b608f079f440f42357b4eabba667fa569219bfdd5e0396d89851aedbea  data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits
   144	75d186cf3d8c7c6a2538eec69668823a3ae56b9f20664594893c7c1a71cc569d  data/runs/EMPTYFIELD2_r4_inj/expmap.fits
   145	d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r4_inj/model.xml
   146	f2946c33d572cb8d02f2d95b7d95d35dd6c8f3987a522756478d1e8c3a2039a8  data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits
   147	957186e8438528509f887f9c046e97a7d351f238378847747196c4e75defd629  data/runs/EMPTYFIELD2_r4_inj/selected.fits
   148	10c4676faf3cc01c52f68dc4b21acd1efb6b6434bc3aa0216a74989d81e353f4  data/runs/EMPTYFIELD2_r4_inj/ltcube.fits
   149	66afac52cb96a9fc669666af264974a33f386e7467d1d65f39bddfb80e12de7c  data/runs/EMPTYFIELD2_r4_inj/prep_meta.json
   150	a66fd6381a53b46cdf28c72a00f9795f99baaa1866fad98be3a8a5922bb562aa  data/runs/EMPTYFIELD2_r4_inj/srcprob.fits
   151	e3aad5b82e7c4de57ba38f713fe92a0b31de85e364bee5ce66f674cef61f06a7  data/runs/EMPTYFIELD2_r4_inj/sim_model.xml
   152	baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r4_inj/ft2.fits
   153	```
   154	
   155	## Preserved logs incl. iteration history (SHA256)
   156	```
   157	a9271695e3d58d0d5fca0fcbfe781ccc0ee2128453c7358ffc681b16a683f87a  data/runs/GRB090902B_r4/regress.log
   158	4217aac33ce81afd19833177a41a0253ef0b744ae9a9491a74f757f3fca0dae8  data/runs/SN2017egm_W2_r4/regress.log
   159	bbd2cf81c44abff78064a8b2908bc06d5ce8df28c298992b5406b871d3d0c675  data/runs/EMPTYFIELD2_r4/regress.log
   160	5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
   161	af2132fc1f4c34c69b0b0643acf72cb6d322f1412de22a29ce5c5d4a4b4f0dd1  data/runs/SN2017egm_W2/regress_run2_ts19.9.log
   162	f2d9897af8d5d111100119c893fefbfc155727170607fdc5912c5ca766d9d7f9  data/runs/SN2017egm_W2/gate_run2_ts19.9.json
   163	8279dffda1b760436113126529e83b32b00c9c62f5a41f86dc398691a2f13f20  data/runs/SN2017egm_W2/regress.log
   164	0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
   165	b7ac1005b6c0601839799164d838265b13ea3d360d7424acdfa4c058a0e97594  data/runs/EMPTYFIELD/regress_run2_profileUL.log
   166	3e0fe0d8c4cd8c90833b99a6dca1ab8b60f42bbf2ed3dbfaab93f2bded0b9b29  data/runs/EMPTYFIELD/regress.log
   167	7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
   168	7aed96e10db4d98196e1c9c4f0363cd599946339e524d35d30fc476b4d1b86c8  data/runs/GRB090902B_fresh/regress2.log
   169	```
   170	
   171	## Gate values (verbatim)
   172	```json
   173	--- data/runs/GRB090902B_r4/gate.json
   174	{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}
   175	--- data/runs/SN2017egm_W2_r4/gate.json
   176	{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
   177	--- data/runs/EMPTYFIELD2_r4/gate.json
   178	{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
   179	```
   180	
   181	## Empty-field seed selection (reproducible)
   182	```
   183	grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:
   184	coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg
   185	(script inline in session; catalog hash pinned above)
   186	```
   187	
   188	## RERUN.sh (the audit invocation itself, hashed)
   189	\`\`\`
   190	206d04429095debdc95a712506f1efff8539f9a077bddb126c55bf0073719fcc  audits/M1b_engine/run4/RERUN.sh
   191	\`\`\`
   192	
   193	## Rerun commands (cwd = repo root; each regenerates its gate.json)
   194	```
   195	PY=/Users/salim/anaconda3/envs/threeML/bin/python

codex
A substantive SN issue has surfaced in the independent chain review: the isotropic template may be receiving energy dispersion twice. I’m validating that against the emitted XML, Fermi’s template convention, and a matched in-memory refit before treating it as a finding, because it changes the fitted photon index and therefore the gate outcome.
exec
/bin/zsh -lc "nl -ba engine/prep.py | sed -n '50,100p'
nl -ba data/runs/SN2017egm_W2_r4/model.xml | sed -n '18,32p'
rg -n \"apply_edisp|IsoDiffuse|edisp\" data/runs/SN2017egm_W2_r4/model*.xml data/runs/SN2017egm_W2_r4/prep_meta.json data/runs/SN2017egm_W2_r4/regress.log | sed -n '1,90p'
find /Users/salim/anaconda3/envs/threeML/share/fermitools -type f \\( -iname '*edisp*' -o -iname '*background*' \\) | sed -n '1,100p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    50	
    51	def _target_block(name, ra, dec, gamma=-2.0, free_index=False):
    52	    fi = "1" if free_index else "0"
    53	    return f"""  <source name="{name}" type="PointSource">
    54	    <spectrum type="PowerLaw">
    55	      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
    56	      <parameter free="{fi}" max="-1.0" min="-5.0" name="Index" scale="1.0" value="{gamma}"/>
    57	      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    58	    </spectrum>
    59	    <spatialModel type="SkyDirFunction">
    60	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra}"/>
    61	      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="{dec}"/>
    62	    </spatialModel>
    63	  </source>"""
    64	
    65	
    66	def _gal_block(norm: float | None = None):
    67	    """norm=None -> free normalization; a value -> frozen at that value
    68	    (the A&A 709 A229 W2 recipe freezes Gal at its 20-month value 0.89)."""
    69	    free = "1" if norm is None else "0"
    70	    val = 1.0 if norm is None else norm
    71	    return f"""  <source name="GalDiffuse" type="DiffuseSource">
    72	    <spectrum type="PowerLaw">
    73	      <parameter free="{free}" max="10" min="0.1" name="Prefactor" scale="1.0" value="{val}"/>
    74	      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
    75	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    76	    </spectrum>
    77	    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
    78	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    79	    </spatialModel>
    80	  </source>"""
    81	
    82	
    83	def _iso_block(norm: float | None = None):
    84	    """norm=None -> free; a value -> frozen (short GRB windows freeze at 1.0:
    85	    no leverage to fit, and a free iso norm bound-sticks — codex run-2)."""
    86	    free = "1" if norm is None else "0"
    87	    val = 1.0 if norm is None else norm
    88	    return f"""  <source name="IsoDiffuse" type="DiffuseSource">
    89	    <spectrum file="{ISO_SOURCE}" type="FileFunction">
    90	      <parameter free="{free}" max="100" min="0.01" name="Normalization" scale="1.0" value="{val}"/>
    91	    </spectrum>
    92	    <spatialModel type="ConstantValue">
    93	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    94	    </spatialModel>
    95	  </source>"""
    96	
    97	
    98	def _write_xml(path: Path, blocks, title):
    99	    body = "\n".join(blocks)
   100	    path.write_text(f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n')
    18	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    19	    </spectrum>
    20	    <spatialModel file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits" type="MapCubeFunction">
    21	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    22	    </spatialModel>
    23	  </source>
    24	  <source name="IsoDiffuse" type="DiffuseSource">
    25	    <spectrum file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt" type="FileFunction">
    26	      <parameter free="1" max="100" min="0.01" name="Normalization" scale="1.0" value="1.0"/>
    27	    </spectrum>
    28	    <spatialModel type="ConstantValue">
    29	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    30	    </spatialModel>
    31	  </source>
    32	  <source name="4FGL J0851.9+4845" type="PointSource">
data/runs/SN2017egm_W2_r4/prep_meta.json:16:  "edisp_bins": -2,
data/runs/SN2017egm_W2_r4/regress.log:21:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
data/runs/SN2017egm_W2_r4/regress.log:27:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/SN2017egm_W2_r4/regress.log:151:Generating SourceMap for IsoDiffuse 25....................!
data/runs/SN2017egm_W2_r4/regress.log:156:[gate:CLI-profile] prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "fgl_shape_counts": {"PowerLaw": 75, "LogParabola": 44, "PLSuperExpCutoff4": 1}, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": null, "free_radius": 3.0, "free_sources": []}
data/runs/SN2017egm_W2_r4/regress.log:180:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
data/runs/SN2017egm_W2_r4/regress.log:186:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/SN2017egm_W2_r4/regress.log:310:Generating SourceMap for IsoDiffuse 25....................!
data/runs/SN2017egm_W2_r4/regress.log:315:[info:paper-recipe] prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "fgl_shape_counts": {"PowerLaw": 75, "LogParabola": 44, "PLSuperExpCutoff4": 1}, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4_paper", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": 0.89, "free_radius": 0.0, "free_sources": ["4FGL J1015.0+4926"]}
data/runs/SN2017egm_W2_r4/model_fitted.xml:1379:  <source name="IsoDiffuse" type="DiffuseSource">
data/runs/SN2017egm_W2_r4/model.xml:24:  <source name="IsoDiffuse" type="DiffuseSource">
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_SOURCE_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_V3_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_ULTRACLEANVETO_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_EDISP2_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT020E_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_CLEAN_V6_EDISP0_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT010E_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_V2_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_CLEAN_V6_EDISP1_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT010E_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_V2_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_V3_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_EDISP0_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_SOURCE_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_ULTRACLEANVETO_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT020E_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT010E_V6_EDISP0_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_V2_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_CLEAN_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_EDISP0_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_EDISP2_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_ULTRACLEANVETO_V6_EDISP1_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_SOURCE_V6_EDISP1_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT020E_V6_EDISP0_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_V2_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_ULTRACLEANVETO_V6_EDISP0_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_SOURCE_V6_EDISP0_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_V2_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_V3_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT020E_V6_EDISP1_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT010E_V6_EDISP1_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_V2_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_CLEAN_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_V2_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_EDISP0_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_EDISP2_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_EDISP1_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT015S_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020_V2_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEANVETO_V2_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_EDISP0_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_CLEAN_V2_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_V3_EDISP1_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_EDISP2_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_ULTRACLEAN_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_V3_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT020_V6_EDISP3_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT020E_V3_EDISP2_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCEVETO_V3_EDISP3_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_ULTRACLEAN_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_EDISP3_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT015S_EDISP2_V2.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R2_TRANSIENT010_V6_EDISP2_v06.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010_V3_EDISP0_v1.txt
/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_TRANSIENT010E_V3_EDISP2_v1.txt

web search: 
web search: site:fermi.gsfc.nasa.gov Pass 8 energy dispersion isotropic template apply_edisp false iso_P8R3_SOURCE_V3_v1 ...
exec
/bin/zsh -lc "nl -ba engine/rubinlat_search.py | sed -n '25,70p'
rg -n \"EDISP|edisp_val|apply_edisp|set_edisp\" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages /Users/salim/anaconda3/envs/threeML/share/fermitools --glob '*.py' --glob '*.xml' --glob '*.md' --glob '*.txt' | sed -n '1,140p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 489ms:
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtselect.txt:75:        EDISP0+EDISP1+EDISP2+EDISP3). be aware that different IRFs
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtselect.txt:164:         reconstruction quality (EDISP values). The default value is
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtexphpsun.txt:48:    reconstruction quality (EDISP values). The default value is
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtsuntemp.txt:134:     (PSF values), and energy reconstruction quality (EDISP values). The
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtobssim.txt:180:         (PSF values), and energy reconstruction quality (EDISP values). The
/Users/salim/anaconda3/envs/threeML/share/fermitools/help/gtdrm.txt:53:     reconstruction quality (EDISP values). The default value is INDEF, which
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/pygments/lexers/apdlexer.py:112:               "PILECALC", "PILEDISPSET", "PILEGEN", "PILELOAD",
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/pygments/lexers/apdlexer.py:202:               "FILEAUX2", "FILEAUX3", "FILEDISP", "FILL", "FILLDATA",
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/debugpy/_vendored/pydevd/pydevd_attach_to_process/winappdbg/win32/version.py:286:SM_SAMEDISPLAYFORMAT = 81
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4144:    def get_envars(integ_type, estimatorFtol, estimatorPeakTh, edisp_val, use_linear_quadrature, save_all_srcmaps, use_single_psf):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4145:        r"""get_envars(Likelihood::PsfIntegConfig::PSFIntegType & integ_type, double & estimatorFtol, double & estimatorPeakTh, int & edisp_val, bool & use_linear_quadrature, bool & save_all_srcmaps, bool & use_single_psf)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4146:        return _pyLikelihood.BinnedLikeConfig_get_envars(integ_type, estimatorFtol, estimatorPeakTh, edisp_val, use_linear_quadrature, save_all_srcmaps, use_single_psf)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4150:        __init__(BinnedLikeConfig self, bool computePointSources=True, bool applyPsfCorrections=True, bool performConvolution=True, bool resample=True, double resamp_factor=2, double minbinsz=0.1, Likelihood::PsfIntegConfig::PSFIntegType integ_type=adaptive, double psfEstimatorFtol=1e-3, double psfEstimatorPeakTh=1e-6, bool verbose=True, int edisp_val=0, bool use_single_fixed_map=True, bool use_linear_quadrature=False, bool save_all_srcmaps=False, bool use_single_psf=False, bool load_existing_srcmaps=True, bool delete_local_fixed=False) -> BinnedLikeConfig
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4166:    def set_edisp_val(self, val):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4167:        r"""set_edisp_val(BinnedLikeConfig self, int val)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4168:        return _pyLikelihood.BinnedLikeConfig_set_edisp_val(self, val)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4194:    def edisp_val(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4195:        r"""edisp_val(BinnedLikeConfig self) -> int"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4196:        return _pyLikelihood.BinnedLikeConfig_edisp_val(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4230:def BinnedLikeConfig_get_envars(integ_type, estimatorFtol, estimatorPeakTh, edisp_val, use_linear_quadrature, save_all_srcmaps, use_single_psf):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4231:    r"""BinnedLikeConfig_get_envars(Likelihood::PsfIntegConfig::PSFIntegType & integ_type, double & estimatorFtol, double & estimatorPeakTh, int & edisp_val, bool & use_linear_quadrature, bool & save_all_srcmaps, bool & use_single_psf)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4232:    return _pyLikelihood.BinnedLikeConfig_get_envars(integ_type, estimatorFtol, estimatorPeakTh, edisp_val, use_linear_quadrature, save_all_srcmaps, use_single_psf)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4515:    def edisp_val(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4516:        r"""edisp_val(Drm_Cache self) -> int"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4517:        return _pyLikelihood.Drm_Cache_edisp_val(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8978:    def edisp_val(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8979:        r"""edisp_val(SourceMap self) -> int"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8980:        return _pyLikelihood.SourceMap_edisp_val(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9046:    def counts_spectra(self, edisp_val, use_weighted):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9047:        r"""counts_spectra(SourceMap self, int edisp_val, bool use_weighted) -> DoubleVector"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9048:        return _pyLikelihood.SourceMap_counts_spectra(self, edisp_val, use_weighted)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9050:    def summed_counts(self, kmin, kmax, edisp_val=0, use_weighted=False):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9051:        r"""summed_counts(SourceMap self, size_t kmin, size_t kmax, int edisp_val=0, bool use_weighted=False) -> double"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9052:        return _pyLikelihood.SourceMap_summed_counts(self, kmin, kmax, edisp_val, use_weighted)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9941:    def set_edisp_flag(self, useEdisp):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9942:        r"""set_edisp_flag(Source self, bool useEdisp)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9943:        return _pyLikelihood.Source_set_edisp_flag(self, useEdisp)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:11029:    def set_edisp_val(self, edisp_val):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:11030:        r"""set_edisp_val(SourceMapCache self, int edisp_val)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:11031:        return _pyLikelihood.SourceMapCache_set_edisp_val(self, edisp_val)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:11126:    def edisp_val(self, src=None):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:11127:        r"""edisp_val(SourceMapCache self, Source src=None) -> int"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:11128:        return _pyLikelihood.SourceMapCache_edisp_val(self, src)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12076:    def set_edisp_flag(self, use_edisp):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12077:        r"""set_edisp_flag(BinnedLikelihood self, bool use_edisp)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12078:        return _pyLikelihood.BinnedLikelihood_set_edisp_flag(self, use_edisp)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12080:    def set_edisp_val(self, edisp_val):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12081:        r"""set_edisp_val(BinnedLikelihood self, int edisp_val)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12082:        return _pyLikelihood.BinnedLikelihood_set_edisp_val(self, edisp_val)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12291:    def edisp_val(self, *args):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12292:        r"""edisp_val(BinnedLikelihood self, std::string const & srcname="") -> int"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12293:        return _pyLikelihood.BinnedLikelihood_edisp_val(self, *args)

exec
/bin/zsh -lc "nl -ba audits/M1b_engine/run4/KNOWN_LIMITS.md | sed -n '105,205p'
nl -ba audits/M1b_engine/run4/SPEC.md | sed -n '1,60p'
nl -ba engine/rubinlat_search.py | sed -n '235,275p'
nl -ba /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py | sed -n '13585,13660p' 2>/dev/null || true
rg -n \"minuitIsValid|userIsValid|CovarianceStatus|covarianceStatus\" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py | sed -n '1,100p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   105	    for a ~1300 s window, on identifiability grounds rather than the invalidity
   106	    claim made in run 3: the free-diffuse fits are degenerate — the isotropic
   107	    normalization carries a fractional error of 0.69 (Gal-frozen case) to 23
   108	    (both-free case), i.e. it is unconstrained, and a free diffuse component
   109	    absorbs a large share of a bright burst's counts once the null is properly
   110	    reoptimized. Freezing removes an unidentifiable nuisance rather than
   111	    hiding a real one.
   112	    Robustness statement for the gate: EVERY treatment leaves 090902B far
   113	    above the TS >= 1000 criterion (3280 / 1906 / 1906), so the §9 outcome does
   114	    not depend on this choice.
   115	    Residual limitation: the alternative codex suggested — anchoring the
   116	    diffuse normalization from an off-window/long-window fit — is NOT
   117	    implemented; it is the scientifically preferable long-term treatment and
   118	    is deferred with this disclosure.
   119	    Note also that these numbers differ from codex's run-3 measurements
   120	    (it reported both-free TS 3129.94) because the engine now computes TS
   121	    with `reoptimize=True` (its own r3 minor finding); with the approximate
   122	    null the free-diffuse TS is overstated.
   123	
   124	17. **Injection re-selection uses evclass/evtype INDEF** on the merged file:
   125	    real rows already carry the original class cut; gtobssim events are
   126	    generated by the P8R3_SOURCE_V3 IRF but carry no class bitmask, so a
   127	    formal evclass=128 cut would spuriously drop every simulated event.
   128	
   129	18. **EMPTYFIELD2 fixture data are unchanged from run 2** (codex verified the
   130	    seed genuinely clear); the r3 rerun is a clean-directory rerun of the
   131	    same pinned inputs under the hardened gates. The SN fixture DID change
   132	    (SN2017egm_W2_v2, 5-s-complete window) and is freshly pinned.
   133	
   134	19. **At-bound metric iteration (disclosed):** the first r3 SN gate FAILed on
   135	    its own new at-bound check flagging 4FGL J1008.1+4706 (value 3.86 in
   136	    [1e-4, 1e4]) — a false positive of the initial LINEAR-range-fraction
   137	    tolerance (1e-3 of an 8-decade range = 10, flagging every faint-but-
   138	    healthy normalization; it even flagged the SN target at 0.82). The metric
   139	    was corrected to RELATIVE proximity to the bound value (tol 1e-2), which
   140	    still catches the genuine run-2 pathology (iso at 0.0100000035 vs bound
   141	    0.01, within 3.5e-7 relative) and clears parameters decades off their
   142	    bounds. All three gates were rerun under the corrected metric; the
   143	    pre-correction logs are preserved (regress_boundmetric_v1.log). This is a
   144	    metric bug fix, not a tolerance widening: no gate threshold moved.
   145	
   146	## Run-4 amendments
   147	
   148	20. **Clean-rerun provenance (codex r3 F1).** Run-3 gates were produced by
   149	    fit-only reruns over products built by an earlier code revision. For run 4
   150	    the code was FROZEN first, then each gate was rerun into a fresh empty
   151	    directory (`data/runs/*_r4`) by exactly the manifest command, with the
   152	    complete combined log retained. Run-3 gate.json files are archived under
   153	    `audits/M1b_engine/run3_artifacts/` for comparison.
   154	
   155	21. **UL spectral hypothesis (codex r3 F7).** ULs are now computed after
   156	    freezing the target index at `ul_reference_index = 2.0`; the injection
   157	    simulates exactly that spectrum, so "3x UL" compares like with like. The
   158	    run-3 UL (7.07e-7) came from a free-index fit and was NOT the matching
   159	    hypothesis — the injected source was only 2.34x the Gamma=2 UL, i.e. the
   160	    run-3 injection did not test the stated criterion. `gate.json` now records
   161	    `ul_reference_index` and `sim_index`.
   162	
   163	22. **Fit-quality validation scope (codex r3 F5).** The exemption is now
   164	    narrow: ONLY the target normalization, ONLY at its lower bound, ONLY on
   165	    the UL path (`target_norm_lower_exempt`). Added: covariance availability
   166	    and a per-parameter finite/meaningful-error check (|err| <= 100|value|),
   167	    which rejects the run-3 empty-field artifact's Gamma = -1.40 +/- 220.9.
   168	    Injected-fit quality is serialized alongside the empty-field record.
   169	    NOT implemented: residual-based goodness-of-fit diagnostics.
   170	
   171	23. **UL diagnostics fail closed (codex r3 F6):** a missing `peak_fitstatus`
   172	    is now a failure rather than a default success, and `ul_flux` /
   173	    `flux_emin` / `flux_emax` must be finite.
   174	
   175	24. **PFILES (codex r3 F2):** `run_search` no longer resets PFILES to the
   176	    shared /tmp directory; the run-local path is threaded through likelihood,
   177	    TS map, srcprob and injection.
   178	
   179	25. **irf_index.fits (codex r3 F3):** hashed from the correct path
   180	    (`.../lat/bcf/irf_index.fits`), mandatory — no `|| true` suppression.
   181	
   182	26. **Injection re-selection now uses evclass=128, evtype=3** (codex r3 F9
   183	    verified the simulated rows carry EVENT_CLASS=128 and EVENT_TYPE in
   184	    {1,2}); the run-3 INDEF disclosure was wrong and has been removed.
   185	
   186	27. **STILL OPEN, disclosed rather than fixed:** (a) `profiles.py` is not
   187	    literally the sole configuration source — energy bounds, IRF name and
   188	    filter remain module constants in prep.py that duplicate profile entries
   189	    (identical by construction, both files hashed); the GRB/empty gates
   190	    record the prep snapshot but not a profile release hash. (b) The
   191	    `merged_raw.fits` intermediate still carries stale checksum cards (all
   192	    ANALYZED files verify). (c) No residual goodness-of-fit test. (d) The
   193	    off-window diffuse anchor of #16.
   194	
   195	28. **Error-check scoping iteration (disclosed).** The first r4 empty-field
   196	    run FAILed on the newly added finite-error check, which flagged the
   197	    target normalization (value 1.63e-6, error 6.31e-3) as pathological.
   198	    That was a FALSE POSITIVE: on the UL path the target normalization is
   199	    legitimately consistent with zero, so a RELATIVE error criterion is
   200	    meaningless there — the same modelling mistake as the earlier linear
   201	    at-bound tolerance. The check is now scoped by parameter type:
   202	      * normalization params -> relative criterion (|err| <= 100|value|),
   203	        EXEMPT for the target on the UL path (same exemption as at_bound);
   204	      * shape params (index etc.) -> ABSOLUTE criterion (|err| <= 10), which
   205	        is what actually catches the Gamma = -1.40 +/- 220.9 artifact codex
     1	# M1b — archival engine: SPEC (audit run 4)
     2	
     3	## Milestone definition (verbatim from PROJECT_BRIEF.md §9)
     4	
     5	> - **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
     6	>   Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
     7	>   Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
     8	>   `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
     9	>   position within 0.1° of XRT; empty-field UL present with converged fit; injected
    10	>   source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.
    11	
    12	## What changed since run 3 (finding -> fix map)
    13	
    14	Run-3 verdict: FAIL, 8 major + 3 minor. Codex again confirmed every number
    15	genuine and no threshold softened; the failures were rigor, provenance and one
    16	real specification violation (the injection hypothesis).
    17	
    18	| run-3 finding | fix |
    19	|---|---|
    20	| F1 gates not from clean reruns | Code FROZEN, then each gate rerun into a fresh empty `*_r4` dir by exactly the manifest command, full log retained; r3 gates archived (KNOWN_LIMITS #20). |
    21	| F2 `run_search` reset PFILES to shared /tmp | run-local PFILES threaded through likelihood/TS-map/srcprob/injection (#24). |
    22	| F3 `irf_index.fits` wrong path + `|| true` | correct `.../lat/bcf/irf_index.fits`, mandatory (#25). |
    23	| F4 profiles.py not sole source | prep snapshot now serialized for both channels; residual duplication DISCLOSED not claimed fixed (#27a). |
    24	| F5 fit-quality exemption too broad, no covariance | exemption narrowed to target normalization at lower bound on the UL path only; covariance availability + finite-error checks added; injected-fit quality serialized (#22). |
    25	| F6 UL diagnostics default-to-success | missing `peak_fitstatus` now fails; flux/energy diagnostics must be finite (#23). |
    26	| F7 injection not 3x the matching UL | UL now computed with the index FROZEN at `ul_reference_index=2.0`, exactly the simulated spectrum; asserted in the driver; both indices recorded in gate.json (#21). |
    27	| F8 frozen-diffuse justification materially inaccurate | Claim measured and CORRECTED with an archived 3-treatment table (#16): the effect is 42%, not <1%; freezing is justified on identifiability (iso unconstrained: fractional error 0.69-23), and every treatment stays far above TS 1000. |
    28	| F9 INDEF class disclosure false | formal `evclass=128, evtype=3` re-selection; disclosure removed (#26). |
    29	| F10 SN TS without reoptimize | `Ts(..., reoptimize=True)` in both channels. |
    30	| F11 merged_raw stale checksums | DISCLOSED (#27b); all analyzed files verify. |
    31	
    32	## Audit question
    33	
    34	Do the run-4 fixes resolve each run-3 finding without introducing new defects?
    35	Specifically: is the corrected diffuse justification (#16, measured table)
    36	now accurate and is freezing defensible on identifiability grounds for a
    37	1300 s window; does the fixed-index UL make the 3xUL injection test valid;
    38	is the narrowed fit-quality exemption correct; and are the four explicitly
    39	open items (#27) acceptable to close M1b, or does any of them block?
   235	    obs = UnbinnedObs(str(wd / events), str(wd / "ft2.fits"),
   236	                      expMap=str(wd / "expmap.fits"), expCube=str(wd / "ltcube.fits"),
   237	                      irfs=irf)
   238	    like = UnbinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   239	    fit_status, quality = _fit_with_status(like, target=name)
   240	    ts = float(like.Ts(name))
   241	    npred = float(like.NpredValue(name))
   242	    detected = ts >= DETECTION_TS
   243	    idx = idx_err = flux = flux_err = ul = None
   244	    ul_method = ul_status = None
   245	    ul_diag = None
   246	    try:
   247	        idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   248	        idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   249	    except Exception:
   250	        pass
   251	    if detected:
   252	        flux = float(like.flux(name, energyFlux=False))
   253	        try:
   254	            flux_err = float(like.fluxError(name, energyFlux=False))
   255	        except Exception:
   256	            flux_err = None
   257	    else:
   258	        # UL under a FIXED reference spectrum (standard practice, and the
   259	        # hypothesis any injection test must match — codex r3 F7: a free-index
   260	        # UL is not comparable to a Gamma=2 injected source)
   261	        try:
   262	            ip = like.model[name].funcs["Spectrum"].getParam("Index")
   263	            ip.setValue(-abs(ul_reference_index))
   264	            ip.setFree(False)
   265	            fit_status, quality = _fit_with_status(
   266	                like, target=name, target_norm_lower_exempt=True)
   267	            ts = float(like.Ts(name))
   268	            idx, idx_err = -abs(ul_reference_index), 0.0
   269	        except Exception as e:
   270	            return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err,
   271	                                    None, npred, -3, "bayesian_calc_int_95",
   272	                                    f"failed: index freeze: {e}", quality, None)
   273	        ul, ul_status, ul_diag = _upper_limit_95(like, name)
   274	        ul_method = "bayesian_calc_int_95"
   275	    like.writeXml(str(wd / "model_fitted.xml"))   # for gtsrcprob covariates
3507:    def userCovarianceStatus(self):
3508:        r"""userCovarianceStatus(NewMinuit self) -> int"""
3509:        return _pyLikelihood.NewMinuit_userCovarianceStatus(self)
3511:    def userIsValid(self):
3512:        r"""userIsValid(NewMinuit self) -> bool"""
3513:        return _pyLikelihood.NewMinuit_userIsValid(self)
3543:    def minuitIsValid(self):
3544:        r"""minuitIsValid(NewMinuit self) -> bool"""
3545:        return _pyLikelihood.NewMinuit_minuitIsValid(self)

exec
/bin/zsh -lc "nl -ba engine/fgl_xml.py | sed -n '1,250p'
nl -ba engine/connector.py | sed -n '170,310p'
nl -ba engine/rubinlat_run.py | sed -n '1,130p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""4FGL-DR4 -> model XML with NATIVE spectral shapes.
     2	
     3	Replaces the vendored add_4fgl.py PowerLaw-only simplifier for the SN (long
     4	window) channel: over a 112-day integration the curvature of bright field
     5	sources is not negligible (codex M1b run-1 finding: 44 of the SN2017egm field
     6	sources are LogParabola, including the free source 4FGL J1015.0+4926).
     7	
     8	Shapes written (per the DR4 SpectrumType column):
     9	  PowerLaw             -> PowerLaw       (PL_Flux_Density, PL_Index, Pivot)
    10	  LogParabola          -> LogParabola    (LP_Flux_Density, LP_Index, LP_beta)
    11	  PLSuperExpCutoff4    -> PLSuperExpCutoff4 (PLEC_Flux_Density, PLEC_IndexS,
    12	                                          PLEC_ExpfactorS, PLEC_Exp_Index)
    13	Field sources are frozen unless within free_radius or named in free_sources
    14	(only the normalization is ever freed — catalog shapes stay fixed).
    15	"""
    16	from __future__ import annotations
    17	
    18	import numpy as np
    19	from astropy.coordinates import SkyCoord
    20	from astropy.table import Table
    21	import astropy.units as u
    22	
    23	
    24	def _loc(name, ra, dec):
    25	    return f"""    <spatialModel type="SkyDirFunction">
    26	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra:.4f}"/>
    27	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="{dec:.4f}"/>
    28	    </spatialModel>
    29	  </source>"""
    30	
    31	
    32	def _pl(row, fn):
    33	    k, g, piv = float(row["PL_Flux_Density"]), float(row["PL_Index"]), float(row["Pivot_Energy"])
    34	    return f"""    <spectrum type="PowerLaw">
    35	      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{k:.6e}" value="1.0"/>
    36	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="{g:.4f}"/>
    37	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{piv:.4f}"/>
    38	    </spectrum>"""
    39	
    40	
    41	def _lp(row, fn):
    42	    k = float(row["LP_Flux_Density"]); a = float(row["LP_Index"])
    43	    b = float(row["LP_beta"]); piv = float(row["Pivot_Energy"])
    44	    return f"""    <spectrum type="LogParabola">
    45	      <parameter free="{fn}" max="1e4" min="1e-4" name="norm" scale="{k:.6e}" value="1.0"/>
    46	      <parameter free="0" max="6.0" min="0.0" name="alpha" scale="1.0" value="{a:.4f}"/>
    47	      <parameter free="0" max="2.0" min="-1.0" name="beta" scale="1.0" value="{b:.4f}"/>
    48	      <parameter free="0" max="1e6" min="1.0" name="Eb" scale="1.0" value="{piv:.4f}"/>
    49	    </spectrum>"""
    50	
    51	
    52	def _plec4(row, fn):
    53	    k = float(row["PLEC_Flux_Density"]); gs = float(row["PLEC_IndexS"])
    54	    ef = float(row["PLEC_ExpfactorS"]); b = float(row["PLEC_Exp_Index"])
    55	    piv = float(row["Pivot_Energy"])
    56	    return f"""    <spectrum type="PLSuperExpCutoff4">
    57	      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{k:.6e}" value="1.0"/>
    58	      <parameter free="0" max="10.0" min="-10.0" name="IndexS" scale="-1.0" value="{gs:.4f}"/>
    59	      <parameter free="0" max="10.0" min="-10.0" name="ExpfactorS" scale="1.0" value="{ef:.4f}"/>
    60	      <parameter free="0" max="5.0" min="0.0" name="Index2" scale="1.0" value="{b:.4f}"/>
    61	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{piv:.4f}"/>
    62	    </spectrum>"""
    63	
    64	
    65	def build_blocks(catalog_fits: str, ra: float, dec: float, roi_radius: float,
    66	                 free_radius: float = 0.0, exclude_radius: float = 0.0,
    67	                 free_sources: tuple = (), exact_shapes: bool = True):
    68	    """Return (list of <source> XML blocks, counts-by-shape dict)."""
    69	    t = Table.read(catalog_fits, hdu="LAT_Point_Source_Catalog")
    70	    center = SkyCoord(ra * u.deg, dec * u.deg)
    71	    coords = SkyCoord(np.array(t["RAJ2000"]), np.array(t["DEJ2000"]), unit="deg")
    72	    sep = center.separation(coords).deg
    73	    sel = t[sep <= roi_radius]
    74	    dists = sep[sep <= roi_radius]
    75	    blocks, counts = [], {"PowerLaw": 0, "LogParabola": 0, "PLSuperExpCutoff4": 0}
    76	    for row, d in zip(sel, dists):
    77	        if d < exclude_radius:
    78	            continue
    79	        name = str(row["Source_Name"]).strip()
    80	        fn = "1" if (d <= free_radius or name in free_sources) else "0"
    81	        stype = str(row["SpectrumType"]).strip() if exact_shapes else "PowerLaw"
    82	        if stype == "LogParabola" and np.isfinite(row["LP_Flux_Density"]):
    83	            spec, key = _lp(row, fn), "LogParabola"
    84	        elif stype.startswith("PLSuperExpCutoff") and np.isfinite(row["PLEC_Flux_Density"]):
    85	            spec, key = _plec4(row, fn), "PLSuperExpCutoff4"
    86	        else:
    87	            if not (np.isfinite(row["PL_Flux_Density"]) and row["PL_Flux_Density"] > 0):
    88	                continue
    89	            spec, key = _pl(row, fn), "PowerLaw"
    90	        counts[key] += 1
    91	        blocks.append(f'  <source name="{name}" type="PointSource">\n'
    92	                      + spec + "\n"
    93	                      + _loc(name, float(row["RAJ2000"]), float(row["DEJ2000"])))
    94	    return blocks, counts
   170	
   171	
   172	def fink_lsst_resolve(name_or_id: str) -> int:
   173	    """Resolve a name (TNS etc.) to a numeric diaObjectId via Fink's resolver."""
   174	    r = requests.post(f"{FINK_LSST}/api/v1/resolver",
   175	                      json={"name_or_id": str(name_or_id),
   176	                            "output-format": "json"}, timeout=30)
   177	    r.raise_for_status()
   178	    hits = r.json()
   179	    if not hits:
   180	        raise ValueError(f"Fink/LSST resolver: nothing for {name_or_id!r}")
   181	    row = hits[0]
   182	    k, v = _pick_id(row, ("diaobjectid", "i:diaobjectid", "d:diaobjectid",
   183	                          "r:diaobjectid"))
   184	    if k is None:
   185	        raise ValueError(f"resolver row lacks diaObjectId; keys: {sorted(row)}")
   186	    return int(v)
   187	
   188	
   189	def from_fink_lsst(object_id: str | int) -> AlertTarget:
   190	    oid = object_id
   191	    if not str(oid).isdigit():
   192	        oid = fink_lsst_resolve(str(object_id))
   193	    r = requests.post(f"{FINK_LSST}/api/v1/sources",
   194	                      json={"diaObjectId": str(oid), "output-format": "json"},
   195	                      timeout=30)
   196	    r.raise_for_status()
   197	    t = _parse_rows(r.json(), str(object_id), "fink-lsst")
   198	    t.meta["diaObjectId"] = int(oid)
   199	    return t
   200	
   201	
   202	# --- Fink / ZTF (legacy replay) ----------------------------------------------
   203	
   204	def from_fink_ztf(object_id: str) -> AlertTarget:
   205	    r = requests.post(f"{FINK_ZTF}/api/v1/objects",
   206	                      json={"objectId": object_id, "output-format": "json"},
   207	                      timeout=30)
   208	    r.raise_for_status()
   209	    return _parse_rows(r.json(), object_id, "fink-ztf")
   210	
   211	
   212	# --- ALeRCE (ZTF; LSST rollout in progress) ----------------------------------
   213	
   214	def from_alerce(object_id: str) -> AlertTarget:
   215	    r = requests.get(f"{ALERCE_BASE}/objects/{object_id}", timeout=30)
   216	    r.raise_for_status()
   217	    o = r.json()
   218	    cls = ""
   219	    try:
   220	        pr = requests.get(f"{ALERCE_BASE}/objects/{object_id}/probabilities",
   221	                          timeout=30).json()
   222	        ranked = [p for p in pr if p.get("ranking") == 1]
   223	        if ranked:
   224	            cls = str(ranked[0].get("class_name", ""))
   225	    except Exception:
   226	        pass
   227	    return AlertTarget(
   228	        name=object_id, ra=float(o["meanra"]), dec=float(o["meandec"]),
   229	        t0_mjd=float(o["firstmjd"]),
   230	        channel=_channel_from_class(cls), broker="alerce", classification=cls)
   231	
   232	
   233	# --- Lasair (token-gated) ----------------------------------------------------
   234	
   235	def from_lasair(object_id: str) -> AlertTarget:
   236	    token = os.environ.get("LASAIR_TOKEN")
   237	    if not token:
   238	        raise RuntimeError(
   239	            "Lasair needs a token: register (free) at "
   240	            "https://lasair-ztf.lsst.ac.uk, then `export LASAIR_TOKEN=...`. "
   241	            "Fink needs no auth — use it for replay.")
   242	    r = requests.get(f"{LASAIR_BASE}/objects/",
   243	                     params={"objectIds": object_id, "format": "json"},
   244	                     headers={"Authorization": f"Token {token}"}, timeout=30)
   245	    r.raise_for_status()
   246	    o = r.json()[0]
   247	    cls = str(o.get("sherlock", {}).get("classification", ""))
   248	    return AlertTarget(
   249	        name=object_id,
   250	        ra=float(o["objectData"]["ramean"]),
   251	        dec=float(o["objectData"]["decmean"]),
   252	        t0_mjd=float(o["objectData"]["jdmin"]) - 2400000.5,
   253	        channel=_channel_from_class(cls), broker="lasair", classification=cls)
   254	
   255	
   256	def _fink_auto(object_id: str) -> AlertTarget:
   257	    """'fink' alias: LSST service for numeric/TNS IDs, ZTF service for ZTF IDs."""
   258	    if str(object_id).startswith("ZTF"):
   259	        return from_fink_ztf(object_id)
   260	    return from_fink_lsst(object_id)
   261	
   262	
   263	BROKERS = {"fink": _fink_auto, "fink-lsst": from_fink_lsst,
   264	           "fink-ztf": from_fink_ztf, "alerce": from_alerce,
   265	           "lasair": from_lasair}
   266	
   267	
   268	def resolve(object_id: str, broker: str | None = None) -> AlertTarget:
   269	    """Route by ID shape: numeric or TNS-like -> Rubin via Fink/LSST;
   270	    'ZTF...' -> legacy ZTF brokers."""
   271	    if broker:
   272	        return BROKERS[broker](object_id)
   273	    order = (["fink-ztf", "alerce"] if str(object_id).startswith("ZTF")
   274	             else ["fink-lsst"])
   275	    errs = []
   276	    for b in order:
   277	        try:
   278	            return BROKERS[b](object_id)
   279	        except Exception as e:
   280	            errs.append(f"{b}: {e}")
   281	    raise RuntimeError(f"broker lookup failed for {object_id!r} — " + " | ".join(errs))
   282	
   283	
   284	if __name__ == "__main__":
   285	    import argparse, json, dataclasses
   286	    ap = argparse.ArgumentParser(description="Resolve a broker object ID.")
   287	    ap.add_argument("object_id")
   288	    ap.add_argument("--broker", choices=sorted(BROKERS), default=None)
   289	    a = ap.parse_args()
   290	    t = resolve(a.object_id, a.broker)
   291	    print(json.dumps({**dataclasses.asdict(t), "t0_met": t.t0_met}, indent=2))
     1	"""rubinlat-run — the end-to-end pipeline in one cron-able command.
     2	
     3	    broker alert (or raw position)  ->  fetch  ->  prep  ->  search  ->  report
     4	
     5	Usage:
     6	    rubinlat_run.py --alert ZTF24xxxxxxx [--broker fink] [--channel grb|sn]
     7	    rubinlat_run.py --name X --ra 154.773 --dec 46.453 --t0-mjd 57896 --channel sn
     8	
     9	Windows (per PROFILE_GRB-r1 / PROFILE_SN-r1):
    10	    grb:  T0 - 300 s  ->  T0 + 1000 s,   12 deg selection radius
    11	    sn :  T0         ->  min(T0 + 365 d, now - 12 h),   15 deg radius
    12	
    13	Latency floor: public LAT data lags ~8-12 h, so a window whose end is more
    14	recent than (now - 12 h) cannot be complete. grb windows entirely inside the
    15	latency gap -> exit 2 with the earliest viable run time (cron retries later).
    16	sn windows are truncated to now - 12 h and run with what exists.
    17	
    18	This is deliberately a single sequential command, not a daemon — scheduling
    19	belongs to cron/launchd (or a broker-side Kafka trigger later), not to us.
    20	"""
    21	from __future__ import annotations
    22	
    23	import argparse
    24	import json
    25	import sys
    26	from pathlib import Path
    27	
    28	ENGINE = Path(__file__).resolve().parent
    29	sys.path.insert(0, str(ENGINE))
    30	
    31	from fetch import fetch, mjd_to_met, met_now, met_to_mjd
    32	from prep import prep_grb, prep_sn
    33	from profiles import PROFILE_GRB_R3, PROFILE_SN_R3
    34	from rubinlat_search import fermi_env, run_search, write_report
    35	
    36	DATA = ENGINE.parent / "data"
    37	LATENCY_S = 12 * 3600.0
    38	
    39	
    40	def main():
    41	    ap = argparse.ArgumentParser(description="Broker alert -> LAT search -> report.")
    42	    ap.add_argument("--alert", help="broker object ID (diaObjectId, TNS, or ZTF)")
    43	    ap.add_argument("--broker", default=None,
    44	                    choices=["fink", "fink-lsst", "fink-ztf", "alerce", "lasair"])
    45	    ap.add_argument("--name", help="target name (with --ra/--dec)")
    46	    ap.add_argument("--ra", type=float); ap.add_argument("--dec", type=float)
    47	    ap.add_argument("--t0-mjd", type=float); ap.add_argument("--t0-met", type=float)
    48	    ap.add_argument("--channel", choices=["grb", "sn"], default=None)
    49	    ap.add_argument("--sn-days", type=float, default=None,
    50	                    help="SN monitoring window length in days "
    51	                         "(default: profile monitor_days)")
    52	    a = ap.parse_args()
    53	
    54	    if a.alert:
    55	        from connector import resolve
    56	        tgt = resolve(a.alert, a.broker)
    57	        name, ra, dec = tgt.name, tgt.ra, tgt.dec
    58	        if name.isdigit():
    59	            # all-numeric source names break gtsrcmaps: CFITSIO parses the
    60	            # extension "srcmaps.fits[<digits>]" as an HDU number
    61	            name = f"DIA{name}"
    62	        t0_met = tgt.t0_met
    63	        channel = a.channel or tgt.channel
    64	        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
    65	              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
    66	    else:
    67	        if a.ra is None or a.dec is None or not a.name:
    68	            ap.error("need --alert, or --name/--ra/--dec (+ --t0-mjd or --t0-met)")
    69	        name, ra, dec = a.name, a.ra, a.dec
    70	        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
    71	        channel = a.channel or "sn"
    72	
    73	    now = met_now()
    74	    prof = PROFILE_GRB_R3 if channel == "grb" else PROFILE_SN_R3
    75	    if channel == "grb":
    76	        met1 = t0_met + prof["tstart_rel_s"]
    77	        met2 = t0_met + prof["tstop_rel_s"]
    78	        radius = prof["select_radius_deg"]
    79	        if now - LATENCY_S < met2:
    80	            wait_h = (met2 + LATENCY_S - now) / 3600.0
    81	            print(f"[latency] LAT data for this window lands in ~{wait_h:.1f} h "
    82	                  f"(earliest run: MET {met2 + LATENCY_S:.0f}); retry then.")
    83	            sys.exit(2)
    84	    else:
    85	        met1 = t0_met
    86	        met2 = min(t0_met + (a.sn_days or prof["monitor_days"]) * 86400.0,
    87	                   now - LATENCY_S)
    88	        radius = prof["select_radius_deg"]
    89	        if met2 - met1 < 86400.0:
    90	            print("[latency] <1 d of LAT data available after T0; retry later.")
    91	            sys.exit(2)
    92	        print(f"[window] sn: MJD {met_to_mjd(met1):.1f} -> {met_to_mjd(met2):.1f} "
    93	              f"({(met2-met1)/86400.0:.0f} d)  [profile {prof['release']}]")
    94	
    95	    slug = f"{name}_{channel}_{int(met1)}_{int(met2)}"
    96	    fr = fetch(slug, ra, dec, radius, met1, met2, DATA / "fetch" / slug)
    97	    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} PH chunk(s)")
    98	    if fr.status not in ("ok", "cached"):
    99	        sys.exit(f"fetch failed: {fr.status}")
   100	
   101	    fermi_env()
   102	    wd = DATA / "runs" / slug
   103	    ph_list, ft2 = Path(fr.dest) / "ph_list.txt", Path(fr.ft2)
   104	    if channel == "grb":
   105	        prep = prep_grb(wd, name, ra, dec, t0_met, ph_list=ph_list, ft2=ft2,
   106	                        tstart_rel=prof["tstart_rel_s"],
   107	                        tstop_rel=prof["tstop_rel_s"], roi=radius)
   108	    else:
   109	        prep = prep_sn(wd, name, ra, dec, met1, met2, ph_list=ph_list, ft2=ft2,
   110	                       select_rad=radius, zmax=prof["zmax_deg"],
   111	                       edisp_bins=prof["edisp_bins"],
   112	                       gal_norm=prof["gal_norm"],
   113	                       free_radius=prof["free_radius_deg"],
   114	                       free_sources=prof["free_sources"])
   115	    print(f"[prep] {prep['status']} (n_events={prep.get('n_events')})")
   116	    if prep["status"] != "ok":
   117	        sys.exit(1)
   118	
   119	    rep = run_search(wd, ra, dec, t0_met, name=name, channel=channel)
   120	    p = write_report(rep, wd / "rubinlat_report")
   121	    print(f"[report] {p}")
   122	    print(p.read_text())
   123	
   124	
   125	if __name__ == "__main__":
   126	    main()

2026-08-01T04:23:59.759889Z ERROR codex_core::tools::router: error=timeout_ms must be at least 10000
collab: Wait
exec
/bin/zsh -lc 'FERMI=/Users/salim/anaconda3/envs/threeML/share/fermitools; ENVROOT=/Users/salim/anaconda3/envs/threeML; env PATH="$ENVROOT/bin:$PATH" FERMI_DIR="$FERMI" INST_DIR="$FERMI" FERMI_INST_DIR="$FERMI" EXTFILESSYS="$FERMI/refdata/fermi" TIMING_DIR="$FERMI/refdata/fermi/jplephem" CALDB="$FERMI/data/caldb" CALDBALIAS="$FERMI/data/caldb/software/tools/alias_config.fits" CALDBCONFIG="$FERMI/data/caldb/software/tools/caldb.config" CALDBROOT="$FERMI/data/caldb" PFILES="$FERMI/syspfiles" OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 "$ENVROOT/bin/python" -c '"'
from pathlib import Path
import pyLikelihood as pyLike
from BinnedAnalysis import BinnedObs,BinnedAnalysis,BinnedConfig
wd=Path(\"data/runs/SN2017egm_W2_r4\")
name=\"SN2017egm\"
def one(disable):
 obs=BinnedObs(srcMaps=str(wd/\"srcmaps.fits\"),expCube=str(wd/\"ltcube.fits\"),binnedExpMap=str(wd/\"bexpmap.fits\"),irfs=\"P8R3_SOURCE_V3\")
 like=BinnedAnalysis(obs,str(wd/\"model.xml\"),optimizer=\"NewMinuit\",config=BinnedConfig(edisp_bins=-2))
 before=int(like.logLike.edisp_val(\"IsoDiffuse\"))
 if disable: like.logLike.source(\"IsoDiffuse\").set_edisp_flag(False)
 after=int(like.logLike.edisp_val(\"IsoDiffuse\"))
 opt=pyLike.NewMinuit(like.logLike); like.fit(verbosity=0,covar=True,optObject=opt)
 ts0=float(like.Ts(name,reoptimize=True))
 like.model[name].funcs[\"Spectrum\"].getParam(\"Index\").setFree(True)
 opt2=pyLike.NewMinuit(like.logLike); like.fit(verbosity=0,covar=True,optObject=opt2)
 ts=float(like.Ts(name,reoptimize=True)); idx=float(like.model[name].funcs[\"Spectrum\"].getParam(\"Index\").value()); err=float(like.model[name].funcs[\"Spectrum\"].getParam(\"Index\").error())
 print(dict(disable=disable,edisp_before=before,edisp_after=after,ret0=opt.getRetCode(),ret=opt2.getRetCode(),minuit_valid=opt2.minuitIsValid(),user_valid=opt2.userIsValid(),cov_status=opt2.userCovarianceStatus(),ts0=ts0,ts=ts,index=idx,index_error=err))
one(False)
one(True)
'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 11372ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
Drm_Cache::update Measured counts < 0 4FGL J1036.2+5701 23 -6.39849e-16 1.71411e-15
0.664708 0.473753 0.271873 0.125494 0.0532235 0.0173208 0.00599421 0.00154788 0.000455563 9.91128e-05 2.58516e-05 5.29574e-06 1.12227e-06 1.90252e-07 4.17235e-08 8.3777e-09 1.70488e-09 3.1679e-10 5.7378e-11 9.4842e-12 1.31489e-12 1.6181e-13 1.78536e-14 1.71411e-15 
{'disable': False, 'edisp_before': -2, 'edisp_after': -2, 'ret0': 156, 'ret': 0, 'minuit_valid': True, 'user_valid': True, 'cov_status': 3, 'ts0': 26.504810233331227, 'ts': 28.874819394906808, 'index': -2.4883545500597686, 'index_error': 0.33927187327271263}
{'disable': True, 'edisp_before': -2, 'edisp_after': 0, 'ret0': 0, 'ret': 0, 'minuit_valid': True, 'user_valid': True, 'cov_status': 3, 'ts0': 25.88883273123065, 'ts': 32.19157631111739, 'index': -2.9887986801549338, 'index_error': 0.38564737719127445}

exec
/bin/zsh -lc "nl -ba engine/diffuse_sensitivity.py | sed -n '1,230p'
nl -ba audits/M1b_engine/diffuse_sensitivity_090902B.json | sed -n '1,220p'
stat -f '%SB | %m | %N' -t '%Y-%m-%dT%H:%M:%S%z' audits/M1b_engine/diffuse_sensitivity_090902B.json engine/diffuse_sensitivity.py data/runs/GRB090902B_r3/diffrsp.fits data/runs/GRB090902B_r4/diffrsp.fits
shasum -a 256 audits/M1b_engine/diffuse_sensitivity_090902B.json data/runs/GRB090902B_r3/diffrsp.fits data/runs/GRB090902B_r4/diffrsp.fits" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""Diffuse-treatment sensitivity for the GRB channel (codex M1b r3 F8).
     2	
     3	Run-3 KNOWN_LIMITS claimed the frozen-vs-free diffuse treatments agreed "to
     4	<1%" for GRB 090902B. That claim was never measured and is wrong. This script
     5	measures it, on the pinned r3 products, for the three candidate treatments,
     6	and archives the result as the justification artifact.
     7	"""
     8	import json
     9	import sys
    10	from pathlib import Path
    11	
    12	ENGINE = Path(__file__).resolve().parent
    13	sys.path.insert(0, str(ENGINE))
    14	from rubinlat_search import fermi_env, _fit_with_status   # noqa: E402
    15	
    16	WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r3"
    17	NAME = "GRB090902B"
    18	
    19	
    20	def run(gal_free: bool, iso_free: bool) -> dict:
    21	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
    22	    obs = UnbinnedObs(str(WD / "diffrsp.fits"), str(WD / "ft2.fits"),
    23	                      expMap=str(WD / "expmap.fits"),
    24	                      expCube=str(WD / "ltcube.fits"), irfs="P8R3_SOURCE_V3")
    25	    like = UnbinnedAnalysis(obs, str(WD / "model.xml"), optimizer="NewMinuit")
    26	    for src, free in (("GalDiffuse", gal_free), ("IsoDiffuse", iso_free)):
    27	        spec = like.model[src].funcs["Spectrum"]
    28	        pname = "Prefactor" if src == "GalDiffuse" else "Normalization"
    29	        spec.getParam(pname).setFree(bool(free))
    30	    rc, q = _fit_with_status(like, target=NAME)
    31	    out = dict(gal_free=gal_free, iso_free=iso_free,
    32	               ts=float(like.Ts(NAME, reoptimize=True)), ret_code=rc,
    33	               nuisance_at_bound=q["nuisance_at_bound"],
    34	               bad_errors=q["bad_errors"])
    35	    for src, pname in (("GalDiffuse", "Prefactor"), ("IsoDiffuse", "Normalization")):
    36	        p = like.model[src].funcs["Spectrum"].getParam(pname)
    37	        out[src] = dict(value=float(p.value()), error=float(p.error()))
    38	    return out
    39	
    40	
    41	if __name__ == "__main__":
    42	    fermi_env(pfiles_dir=WD / "pfiles_sens")
    43	    res = [run(False, False), run(False, True), run(True, True)]
    44	    base = res[0]["ts"]
    45	    for r in res:
    46	        r["ts_rel_diff_vs_both_frozen"] = (r["ts"] - base) / base
    47	        lbl = f"gal_free={r['gal_free']} iso_free={r['iso_free']}"
    48	        print(f"{lbl:34s} TS={r['ts']:10.4f}  "
    49	              f"({r['ts_rel_diff_vs_both_frozen']:+.2%})  rc={r['ret_code']}  "
    50	              f"at_bound={r['nuisance_at_bound']}")
    51	        print(f"    Gal={r['GalDiffuse']['value']:.4f}+/-{r['GalDiffuse']['error']:.4f}  "
    52	              f"Iso={r['IsoDiffuse']['value']:.4f}+/-{r['IsoDiffuse']['error']:.4f}")
    53	    (ENGINE.parent / "audits" / "M1b_engine" /
    54	     "diffuse_sensitivity_090902B.json").write_text(json.dumps(res, indent=2))
    55	    print("\narchived -> audits/M1b_engine/diffuse_sensitivity_090902B.json")
     1	[
     2	  {
     3	    "gal_free": false,
     4	    "iso_free": false,
     5	    "ts": 3279.785282101896,
     6	    "ret_code": 0,
     7	    "nuisance_at_bound": [],
     8	    "bad_errors": [],
     9	    "GalDiffuse": {
    10	      "value": 1.0,
    11	      "error": 0.0
    12	    },
    13	    "IsoDiffuse": {
    14	      "value": 1.0,
    15	      "error": 0.0
    16	    },
    17	    "ts_rel_diff_vs_both_frozen": 0.0
    18	  },
    19	  {
    20	    "gal_free": false,
    21	    "iso_free": true,
    22	    "ts": 1905.9017460272853,
    23	    "ret_code": 0,
    24	    "nuisance_at_bound": [],
    25	    "bad_errors": [],
    26	    "GalDiffuse": {
    27	      "value": 1.0,
    28	      "error": 0.0
    29	    },
    30	    "IsoDiffuse": {
    31	      "value": 1.5221890634270643,
    32	      "error": 1.0486209263220956
    33	    },
    34	    "ts_rel_diff_vs_both_frozen": -0.4188943537163928
    35	  },
    36	  {
    37	    "gal_free": true,
    38	    "iso_free": true,
    39	    "ts": 1906.1169366474314,
    40	    "ret_code": 0,
    41	    "nuisance_at_bound": [],
    42	    "bad_errors": [],
    43	    "GalDiffuse": {
    44	      "value": 1.743142774538176,
    45	      "error": 0.487043734300992
    46	    },
    47	    "IsoDiffuse": {
    48	      "value": 0.017435498927395376,
    49	      "error": 0.4009571052616025
    50	    },
    51	    "ts_rel_diff_vs_both_frozen": -0.4188287425249162
    52	  }
    53	]2026-07-31T22:33:57-0500 | 1785555237 | audits/M1b_engine/diffuse_sensitivity_090902B.json
2026-07-31T22:33:32-0500 | 1785555212 | engine/diffuse_sensitivity.py
2026-07-31T13:43:20-0500 | 1785523405 | data/runs/GRB090902B_r3/diffrsp.fits
2026-07-31T22:40:35-0500 | 1785555650 | data/runs/GRB090902B_r4/diffrsp.fits
dc72181c1155a2d76846a2421b56d426b7a7c20fd9b17ce821b94ef5c7a43490  audits/M1b_engine/diffuse_sensitivity_090902B.json
f35007a11a31f8ca20ed6c8839b80dfa3268c85af37afcc28e5737ef98da7fea  data/runs/GRB090902B_r3/diffrsp.fits
16692b2ce6621cad9a125c609975942c2b122be5fdfe14ff229018efd2d889bc  data/runs/GRB090902B_r4/diffrsp.fits

exec
/bin/zsh -lc "stat -f 'mtime=%Sm birth=%SB | %N' -t '%Y-%m-%dT%H:%M:%S%z' engine/rubinlat_search.py engine/prep.py engine/regress_emptyfield.py data/runs/GRB090902B_r4/regress.log data/runs/GRB090902B_r4/gate.json audits/M1b_engine/diffuse_sensitivity_090902B.json audits/M1b_engine/run4/MANIFEST.md
rg -n \"f35007a11a31f8ca20ed6c8839b80dfa3268c85af37afcc28e5737ef98da7fea|dc72181c1155a2d76846a2421b56d426b7a7c20fd9b17ce821b94ef5c7a43490\" audits/M1b_engine/run3/MANIFEST.md audits/M1b_engine/run4/MANIFEST.md || true" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
mtime=2026-07-31T22:40:22-0500 birth=2026-07-31T13:57:32-0500 | engine/rubinlat_search.py
mtime=2026-07-31T13:41:15-0500 birth=2026-07-31T13:41:15-0500 | engine/prep.py
mtime=2026-07-31T22:34:33-0500 birth=2026-07-31T12:59:04-0500 | engine/regress_emptyfield.py
mtime=2026-07-31T22:49:24-0500 birth=2026-07-31T22:40:33-0500 | data/runs/GRB090902B_r4/regress.log
mtime=2026-07-31T22:49:24-0500 birth=2026-07-31T22:49:24-0500 | data/runs/GRB090902B_r4/gate.json
mtime=2026-07-31T22:33:57-0500 birth=2026-07-31T22:33:57-0500 | audits/M1b_engine/diffuse_sensitivity_090902B.json
mtime=2026-07-31T23:03:29-0500 birth=2026-07-31T23:03:23-0500 | audits/M1b_engine/run4/MANIFEST.md
audits/M1b_engine/run3/MANIFEST.md:92:f35007a11a31f8ca20ed6c8839b80dfa3268c85af37afcc28e5737ef98da7fea  data/runs/GRB090902B_r3/diffrsp.fits

collab: Wait
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python -c 'from astropy.time import Time; from engine.fetch import mjd_to_met,met_to_mjd; t=Time(\"2009-09-02T11:05:08.31\",scale=\"utc\"); print(\"anchor\",repr(mjd_to_met(t.mjd))); print(\"SN\",repr(mjd_to_met(57939.0)),repr(mjd_to_met(58051.0)),repr(met_to_mjd(mjd_to_met(57939.0))),repr(met_to_mjd(mjd_to_met(58051.0)))); tt=Time(60000,format=\"mjd\",scale=\"tai\"); print(\"TAI roundtrip\",repr(met_to_mjd(mjd_to_met(60000,scale=\"tai\"),scale=\"tai\")))'
PYTHONDONTWRITEBYTECODE=1 python -c 'from engine.connector import _parse_rows; import math; rows=[{\"midpointMjdTai\":60000.0,\"ra\":None,\"i:ra\":10.0,\"dec\":None,\"d:dec\":20.0,\"class\":None},{\"midpointMjdTai\":60001.0,\"ra\":float(\"nan\"),\"i:ra\":11.0,\"dec\":None,\"d:dec\":21.0,\"classification\":\"SN\"}]; x=_parse_rows(rows,\"X\",\"test\"); print(x); print(\"MET\",x.t0_met)'" in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 383ms:
anchor 273582310.31
SN 520905605.0 530582405.0 57939.0 58051.0
TAI roundtrip 60000.0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py", line 68, in t0_met
    from fetch import mjd_to_met
ModuleNotFoundError: No module named 'fetch'
AlertTarget(name='X', ra=11.0, dec=21.0, t0_mjd=60000.0, channel='sn', broker='test', classification='SN', epoch_scale='tai', meta={'matched_keys': {'ra': 'i:ra', 'dec': 'd:dec', 'epoch': 'midpointMjdTai', 'classification': 'classification'}, 'epoch_scale': 'tai', 'pos_rows_from_newest': 0, 'n_alerts': 2})

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python -c 'import sys;sys.path.insert(0,\"engine\");from connector import _parse_rows; rows=[{\"midpointMjdTai\":60000.0,\"ra\":None,\"i:ra\":10.0,\"dec\":None,\"d:dec\":20.0,\"class\":None},{\"midpointMjdTai\":60001.0,\"ra\":float(\"nan\"),\"i:ra\":11.0,\"dec\":None,\"d:dec\":21.0,\"classification\":\"SN\"}]; x=_parse_rows(rows,\"X\",\"test\"); print(x); print(\"MET\",x.t0_met)'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 310ms:
AlertTarget(name='X', ra=11.0, dec=21.0, t0_mjd=60000.0, channel='sn', broker='test', classification='SN', epoch_scale='tai', meta={'matched_keys': {'ra': 'i:ra', 'dec': 'd:dec', 'epoch': 'midpointMjdTai', 'classification': 'classification'}, 'epoch_scale': 'tai', 'pos_rows_from_newest': 0, 'n_alerts': 2})
MET 698975968.0

collab: Wait
Artifact authenticity and all chain checks are complete. One outcome-changing SN physics defect plus several fail-closed/provenance gaps determine the verdict; I am consolidating the prior-run fix ledger and §9 evidence table.
  ✓ Authenticate run-4 packet and reconstruct prior-run finding ledger
  ✓ Audit engine code, new fix paths, connector, and latency logic
  ✓ Validate hashes, logs, FITS products, rerun provenance, and chain physics
  → Synthesize verdict, findings, prior-fix status, and §9 table
exec
/bin/zsh -lc "rg -n '"'^[-*] '"\\[severity:|"'^## VERDICT|''^### Run-1|''^'"\\| [0-9]+ \\|' audits/M1b_engine/run1/codex_findings.md audits/M1b_engine/run2/codex_findings.md audits/M1b_engine/run3/codex_findings.md | sed -n '1,260p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
audits/M1b_engine/run1/codex_findings.md:7080:## VERDICT: FAIL
audits/M1b_engine/run1/codex_findings.md:7086:- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.
audits/M1b_engine/run1/codex_findings.md:7088:- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.
audits/M1b_engine/run1/codex_findings.md:7090:- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.
audits/M1b_engine/run1/codex_findings.md:7092:- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.
audits/M1b_engine/run1/codex_findings.md:7094:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run1/codex_findings.md:7096:- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.
audits/M1b_engine/run1/codex_findings.md:7098:- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.
audits/M1b_engine/run1/codex_findings.md:7100:- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.
audits/M1b_engine/run1/codex_findings.md:7102:- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.
audits/M1b_engine/run1/codex_findings.md:7104:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run1/codex_findings.md:7106:- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.
audits/M1b_engine/run1/codex_findings.md:7108:- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.
audits/M1b_engine/run1/codex_findings.md:7110:- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.
audits/M1b_engine/run1/codex_findings.md:7133:## VERDICT: FAIL
audits/M1b_engine/run1/codex_findings.md:7139:- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.
audits/M1b_engine/run1/codex_findings.md:7141:- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.
audits/M1b_engine/run1/codex_findings.md:7143:- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.
audits/M1b_engine/run1/codex_findings.md:7145:- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.
audits/M1b_engine/run1/codex_findings.md:7147:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run1/codex_findings.md:7149:- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.
audits/M1b_engine/run1/codex_findings.md:7151:- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.
audits/M1b_engine/run1/codex_findings.md:7153:- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.
audits/M1b_engine/run1/codex_findings.md:7155:- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.
audits/M1b_engine/run1/codex_findings.md:7157:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run1/codex_findings.md:7159:- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.
audits/M1b_engine/run1/codex_findings.md:7161:- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.
audits/M1b_engine/run1/codex_findings.md:7163:- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.
audits/M1b_engine/run3/codex_findings.md:16682:## VERDICT: FAIL
audits/M1b_engine/run3/codex_findings.md:16688:- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.
audits/M1b_engine/run3/codex_findings.md:16690:- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.
audits/M1b_engine/run3/codex_findings.md:16692:- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.
audits/M1b_engine/run3/codex_findings.md:16694:- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.
audits/M1b_engine/run3/codex_findings.md:16696:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run3/codex_findings.md:16698:- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.
audits/M1b_engine/run3/codex_findings.md:16700:- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.
audits/M1b_engine/run3/codex_findings.md:16702:- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.
audits/M1b_engine/run3/codex_findings.md:16704:- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.
audits/M1b_engine/run3/codex_findings.md:16706:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run3/codex_findings.md:16708:- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.
audits/M1b_engine/run3/codex_findings.md:16710:- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.
audits/M1b_engine/run3/codex_findings.md:16712:- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.
audits/M1b_engine/run3/codex_findings.md:16733:## VERDICT: FAIL
audits/M1b_engine/run3/codex_findings.md:16741:- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.
audits/M1b_engine/run3/codex_findings.md:16743:- [severity: major] [audits/M1b_engine/run2/MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) Provenance remains incomplete. The supplied manifest hash is correct and every listed hash matches, but the reruns directly consume unpinned `ph_list.txt` files; only the effective-area IRF is hashed, omitting the effective PSF, energy-dispersion file, `caldb.indx`, and `irf_index.fits`. The environment says only “fermitools installed” at line 8; the actual installation is Fermitools 2.2.0 build `py39h5f0296b_0` plus fermitools-data 0.18, versus the paper’s 2.4.0 software of record. Moreover, [rubinlat_search.py:39](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:39) reuses mutable shared `/tmp/rl_pfiles` state, copying defaults only when absent. `RERUN.sh` also exists but is not hashed. Minimal fix: pin every direct list/CALDB/IRF input and the exact package build, use a fresh run-local PFILES directory, hash the executable rerun script, and disclose the software-version deviation.
audits/M1b_engine/run3/codex_findings.md:16745:- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not actually the claimed single configuration source. The regression and CLI pass only selected profile fields, while energy bounds, class/type, IRF, filters, projection/binning, TS thresholds, TS-map geometry, UL method, and source-probability threshold remain duplicated as defaults or constants in `prep.py` and `rubinlat_search.py`. Current CLI and regression values happen to agree, so the archived SN number does represent the current CLI behavior, but the run-1 architectural fix is incomplete and drift-prone. Minimal fix: pass and validate one complete profile object through preparation, likelihood, refinement, and reporting, and record the full effective configuration in each gate.
audits/M1b_engine/run3/codex_findings.md:16747:- [severity: major] [engine/rubinlat_search.py:183](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:183) required SN energy dispersion can silently fail open. Any exception reading metadata, importing `BinnedConfig`, or constructing it is swallowed, after which the fit proceeds without `edisp_bins=-2`. The archived chain did correctly apply `-2` in `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig`, but the gate implementation would accept an undisclosed no-edisp fit. Minimal fix: require the profile’s edisp setting, verify matching metadata and active likelihood configuration, and fail on any mismatch or exception.
audits/M1b_engine/run3/codex_findings.md:16749:- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.
audits/M1b_engine/run3/codex_findings.md:16751:- [severity: major] [engine/connector.py:172](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:172) `fink_lsst_resolve` calls undefined `_pick`. A valid mocked non-numeric/TNS resolver response raises `NameError`; numeric diaObjectIds and ZTF routing work. Minimal fix: add a nullable ID-specific picker that preserves the original string/integer value—using `_pick_finite` would round 18-digit identifiers through `float`.
audits/M1b_engine/run3/codex_findings.md:16753:- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).
audits/M1b_engine/run3/codex_findings.md:16755:- [severity: minor] [engine/regress_sn2017egm.py:31](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:31) Astropy correctly converts MJD 57939–58051 to MET `520905605–530582405`, but the pinned FT1/FT2 stop at `530582400`. The final five seconds of the claimed window are absent. Minimal fix: refetch/re-pin data covering the corrected bounds and machine-check raw-input coverage.
audits/M1b_engine/run3/codex_findings.md:16757:- [severity: minor] [engine/rubinlat_search.py:199](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:199) SN `npred` is calculated before the free-index refit and not refreshed. The report records `59.6189`; the final accepted fit predicts `110.7047`. TS, Γ, and flux are unaffected. Minimal fix: recompute `npred` after the final fit.
audits/M1b_engine/run3/codex_findings.md:16759:- [severity: minor] [engine/rubinlat_search.py:347](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:347) off-axis angle uses the row whose `START` is nearest the trigger rather than the interval containing it. For GRB 090902B this yields `50.89695°` instead of `50.27491°`; the resulting σ-systematics change is only \(6.3\times10^{-5}\) degrees. Minimal fix: select `START <= MET < STOP`, with nearest-midpoint fallback only for gaps.
audits/M1b_engine/run3/codex_findings.md:16761:- [severity: minor] [engine/regress_emptyfield.py:72](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:72) the filtered injection merge enforces energy, ROI, and time but not zmax, event class/type, or real-GTI membership. All nine pinned simulated events happen to satisfy the omitted conditions, so the current TS and analyzed count are correct. The write at line 87 also preserves stale FITS checksum cards, making merged `gtmktime.fits`/`ft1.fits` fail checksum verification. Minimal fix: pass merged events through the complete `gtselect`/`gtmktime` selection—or explicitly apply every condition—and recalculate/verify FITS checksums.
audits/M1b_engine/run3/codex_findings.md:16763:- [severity: minor] [engine/search_at2026wki.py:33](/Users/salim/Desktop/Projects/RubinLAT/engine/search_at2026wki.py:33) the in-scope auxiliary search still derives MET from POSIX time, omitting accumulated leap seconds, and line 58 performs its triplet scan on pre-`gtmktime` `selected.fits`. Minimal fix: use `fetch.met_now()` and scan `gtmktime.fits`.
audits/M1b_engine/run3/codex_findings.md:16783:### Run-1 finding disposition
audits/M1b_engine/run3/codex_findings.md:16787:| 1 | Incomplete provenance | **Not complete** — listed hashes are correct, but direct lists, effective CALDB/IRFs, build lock, PFILES, and rerun-script hash remain missing. |
audits/M1b_engine/run3/codex_findings.md:16788:| 2 | Γ gate fails open | **Fixed** — finite in-range Γ and final status zero are unconditional. |
audits/M1b_engine/run3/codex_findings.md:16789:| 3 | SN gate config differs from CLI | **Behaviorally fixed, architecturally partial** — current effective settings match; `profiles.py` is not truly the sole source. |
audits/M1b_engine/run3/codex_findings.md:16790:| 4 | PowerLaw-only catalog simplifier | **Fixed** — native LP/PLEC4 shapes and scales are correct. |
audits/M1b_engine/run3/codex_findings.md:16791:| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
audits/M1b_engine/run3/codex_findings.md:16792:| 6 | Mutable/undisclosed UL estimator | **Partial** — estimator and history are predeclared/disclosed; returned validity diagnostics still fail open. |
audits/M1b_engine/run3/codex_findings.md:16793:| 7 | Non-empty empty field | **Fixed** — new seed is 4.375° from the nearest DR4 source. |
audits/M1b_engine/run3/codex_findings.md:16794:| 8 | Nullable connector parsing | **Fixed** for row parsing. |
audits/M1b_engine/run3/codex_findings.md:16795:| 9 | TAI/UTC/leap seconds | **Partial** — library, connector, and CLI fixed; SN pin is five seconds short and `search_at2026wki.py` remains naive. |
audits/M1b_engine/run3/codex_findings.md:16796:| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
audits/M1b_engine/run3/codex_findings.md:16797:| 11 | `--broker fink` KeyError | **Partial** — alias routing fixed, but the new non-numeric resolver path calls undefined `_pick`. |
audits/M1b_engine/run3/codex_findings.md:16798:| 12 | Triplet used pre-mktime events | **Fixed for the gated GRB**, but still present in `search_at2026wki.py`. |
audits/M1b_engine/run3/codex_findings.md:16799:| 13 | Injection merge unfiltered | **Partial** — current energy/ROI/time count is corrected; complete analysis selection and checksums are not enforced. |
audits/M1b_engine/run3/codex_findings.md:18931:## VERDICT: FAIL
audits/M1b_engine/run3/codex_findings.md:18937:- [severity: major] [audits/M1b_engine/run3/MANIFEST.md:197](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/MANIFEST.md:197) The gates are not products of the stated clean-directory commands. The final [GRB log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/regress.log:1), [SN log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/regress.log:1), and [empty log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/regress.log:1) reuse cached preparation products; an actual `rm -rf` rerun could not do that. Complete Fermitool calls occur only in the earlier `regress_boundmetric_v1.log` files. `rubinlat_search.py` was changed at 13:57:32, after those full runs began, and the final gates were generated at 13:57–13:59 by cached reruns. Independent likelihood reconstruction reproduces all numbers, so this is not fabrication, but criterion (1) is false. Minimal fix: after final code freeze, execute each exact manifest command once, retain its complete combined log, and regenerate the manifest.
audits/M1b_engine/run3/codex_findings.md:18939:- [severity: major] [engine/rubinlat_search.py:469](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:469) `run_search()` defeats the per-run PFILES fix. Each regression first selects `<run>/pfiles`, but line 469 calls `fermi_env()` without a directory, resetting PFILES to shared mutable temporary state from [lines 43–44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:43). Likelihood, `gtsrcprob`, `gttsmap`, and injection tools therefore consumed unpinned shared parameter files. Minimal fix: preserve the caller’s PFILES or require an explicit run-local PFILES path throughout prep, search, refinement, and injection; hash it.
audits/M1b_engine/run3/codex_findings.md:18941:- [severity: major] [audits/M1b_engine/run3/make_manifest.sh:54](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/make_manifest.sh:54) The promised `irf_index.fits` hash is missing because the script probes the wrong path, `.../lat/irf_index.fits`, and suppresses failure with `|| true`. The actual file is `.../lat/bcf/irf_index.fits`, SHA-256 `b3c56d08f6979a2124213f83a7f8f653f46cb8f9613ba0079deb215265cf8325`. Every hash actually listed in MANIFEST verifies, and the supplied manifest SHA is exactly `518f4485d1b1a4967aa43d5958d49eab687a0ce3649c35219894e45aed449c9f`, but not every direct dependency is pinned. Minimal fix: hash the correct mandatory path, fail manifest creation if absent, and include effective PFILES state.
audits/M1b_engine/run3/codex_findings.md:18943:- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not “THE single source of configuration truth.” The GRB and empty regressions do not import it; the CLI passes only GRB time/radius; the SN path passes only selected fields. Energy/class/type/filter/IRF, geometry, detection/refit thresholds, TS-map settings, UL method, source-probability threshold, and fit tolerance remain defaults or constants. In particular, `profiles.py:44` specifies `1e-3`, while [rubinlat_search.py:160](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:160) silently enforces at least `1e-2`. None of the gates contains the promised full preparation snapshot; the GRB and empty gates do not even identify the profile release. This exceeds KNOWN_LIMITS #15. Minimal fix: pass one validated immutable profile through prep/search/refinement/gating and serialize its complete effective values and release/hash.
audits/M1b_engine/run3/codex_findings.md:18945:- [severity: major] [engine/rubinlat_search.py:174](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:174) `_fit_with_status` does not implement the fail-closed rule completely. It exempts every target parameter on every fit, including target index and detected-source normalization; the brief exempts only target normalization at its lower bound on the UL path. It also never checks Minuit validity, covariance availability/status, finite meaningful errors, or model residuals. The empty artifact illustrates the gap: [model_fitted.xml:6](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/model_fitted.xml:6) reports Γ `−1.3985 ± 220.936`, yet the gate accepts it. Current GRB and SN fits themselves are good—retCode 0, covariance status 3, finite errors, no bounds—but the generic gate fails open, and [regress_emptyfield.py:184](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:184) omits injected fit quality from `gate.json`. Minimal fix: validate optimizer/covariance/finite-error/residual diagnostics; determine detection/UL status before applying a parameter-specific lower-bound exemption; serialize both empty and injected quality.
audits/M1b_engine/run3/codex_findings.md:18947:- [severity: major] [engine/rubinlat_search.py:129](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:129) UL diagnostics still fail open. `diag.get("peak_fitstatus", 0)` treats a missing diagnostic as success; a positive mocked UL with `{}` returns `ul_status="ok"`. The archived diagnostic itself is internally sound—positive finite UL, `peak_fitstatus=0`, CL 0.95, matching `ul_flux`, and correct energy limits—but the claimed fail-closed implementation is not real. Minimal fix: require `peak_fitstatus` to be present and exactly zero, and require finite, mutually consistent CL/flux/energy/integration fields.
audits/M1b_engine/run3/codex_findings.md:18949:- [severity: major] [engine/regress_emptyfield.py:140](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:140) The injected source is not 3× the UL for the same spectral hypothesis. The null fit inherits `target_index_free=True` from [prep.py:110](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:110); its Γ is unconstrained and the UL diagnostic says `all_frozen=false`. The simulation instead hardcodes Γ=2 at [regress_emptyfield.py:46](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:46). An independent in-memory refit with Γ fixed to 2 gives UL `9.05937e-7`, 28.1% above the archived `7.07424e-7`; consequently the simulated flux is only `2.3426×` the matching Γ=2 UL. TS `40.1846` is genuine, but it does not prove the specified 3×UL recovery. Minimal fix: freeze Γ to a preregistered value for the nondetection/UL, then simulate exactly three times that same-model UL and rerun.
audits/M1b_engine/run3/codex_findings.md:18951:- [severity: major] [audits/M1b_engine/run3/KNOWN_LIMITS.md:92](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/KNOWN_LIMITS.md:92) The frozen-both-diffuse justification is materially inaccurate. Same-product read-only fits give: both frozen TS `3279.7853`; both free TS `3129.9397` with Gal `1.743±0.487` and iso `0.0174±0.401`; Gal fixed/iso free TS `1905.9021`. Thus “same TS to <1%” is false—the matched-dof difference is 4.79%—and the data do have some leverage on Galactic normalization. The installed GtBurst convention fixes Galactic but leaves isotropic normalization free, not both frozen. The now-free target Γ also makes the both-free fit retCode 0/covariance-status 3 without a 1%-relative bound violation. This is not outcome gate-shopping—every reasonable treatment remains far above TS 1000—but freezing both at nominal is not adequately justified as the general GRB profile. Minimal fix: anchor diffuse normalization from an off-window/long-window fit or use a constrained/profiled nuisance treatment, archive the sensitivity comparison, correct KNOWN_LIMITS, and rerun.
audits/M1b_engine/run3/codex_findings.md:18953:- [severity: minor] [engine/regress_emptyfield.py:87](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:87) KNOWN_LIMITS #17’s reason for `evclass=evtype=INDEF` is false for the pinned simulation. All seven simulated rows carry `EVENT_CLASS=128`; `EVENT_TYPE` is 1 or 2, both selected by mask 3. A formal `128/3` selection would retain all seven, so the current TS is unaffected, but the claimed complete re-selection is not actually enforced. Minimal fix: use `evclass=128, evtype=3` and correct the disclosure.
audits/M1b_engine/run3/codex_findings.md:18955:- [severity: minor] [engine/rubinlat_search.py:251](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:251) SN TS uses `like.Ts(name)` with Fermitools’ default `reoptimize=False`, which only approximately renormalizes the target-free model rather than fully refitting the free Galactic/isotropic/J1008 nuisances. A fully reoptimized null gives TS `28.8748` rather than `29.1512`, still safely inside `[20,40]`. Minimal fix: use `reoptimize=True` and archive the null-fit status.
audits/M1b_engine/run3/codex_findings.md:18957:- [severity: minor] [engine/regress_emptyfield.py:81](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:81) `merged_raw.fits` inherits invalid CHECKSUM/DATASUM cards: verification fails for its primary, EVENTS, and GTI HDUs. The analyzed `selected.fits`, `gtmktime.fits`, `ft1.fits`, and `diffrsp.fits` all verify, so this does not affect TS. Minimal fix: remove stale cards or write fresh checksums before archiving the intermediate.
audits/M1b_engine/run3/codex_findings.md:18983:| 1 | Incomplete provenance | **Not fixed** — clean reruns, IRF index, and effective PFILES remain unproven/unpinned |
audits/M1b_engine/run3/codex_findings.md:18984:| 2 | SN Γ gate fails open | **Fixed** — finite Γ and range are unconditional |
audits/M1b_engine/run3/codex_findings.md:18985:| 3 | SN gate differs from CLI | **Behaviorally fixed; architecture incomplete** |
audits/M1b_engine/run3/codex_findings.md:18986:| 4 | PowerLaw-only catalog | **Fixed** — native LP/PLEC4 shapes are correct |
audits/M1b_engine/run3/codex_findings.md:18987:| 5 | Convergence not enforced | **Partial** — retcode/bounds added, but covariance/residual checks and target exemption are wrong |
audits/M1b_engine/run3/codex_findings.md:18988:| 6 | Mutable/undisclosed UL | **Partial** — estimator fixed/disclosed; diagnostics and spectral hypothesis remain defective |
audits/M1b_engine/run3/codex_findings.md:18989:| 7 | Non-empty empty field | **Fixed** — nearest DR4 source is 4.37535° away |
audits/M1b_engine/run3/codex_findings.md:18990:| 8 | Nullable connector parsing | **Fixed** |
audits/M1b_engine/run3/codex_findings.md:18991:| 9 | UTC/TAI/leap handling | **Fixed**, including new SN fixture and auxiliary path |
audits/M1b_engine/run3/codex_findings.md:18992:| 10 | σ-systematics proxy covariates | **Fixed logically**; current cache provenance is not clean |
audits/M1b_engine/run3/codex_findings.md:18993:| 11 | Fink alias failure | **Fixed**, including `_pick_id` resolver |
audits/M1b_engine/run3/codex_findings.md:18994:| 12 | Triplets used pre-mktime events | **Fixed** |
audits/M1b_engine/run3/codex_findings.md:18995:| 13 | Injection merge unfiltered | **Partial** — physical realization passes, but class/type are left INDEF |
audits/M1b_engine/run3/codex_findings.md:19026:## VERDICT: FAIL
audits/M1b_engine/run3/codex_findings.md:19032:- [severity: major] [audits/M1b_engine/run3/MANIFEST.md:197](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/MANIFEST.md:197) The gates are not products of the stated clean-directory commands. The final [GRB log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3/regress.log:1), [SN log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r3/regress.log:1), and [empty log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/regress.log:1) reuse cached preparation products; an actual `rm -rf` rerun could not do that. Complete Fermitool calls occur only in the earlier `regress_boundmetric_v1.log` files. `rubinlat_search.py` was changed at 13:57:32, after those full runs began, and the final gates were generated at 13:57–13:59 by cached reruns. Independent likelihood reconstruction reproduces all numbers, so this is not fabrication, but criterion (1) is false. Minimal fix: after final code freeze, execute each exact manifest command once, retain its complete combined log, and regenerate the manifest.
audits/M1b_engine/run3/codex_findings.md:19034:- [severity: major] [engine/rubinlat_search.py:469](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:469) `run_search()` defeats the per-run PFILES fix. Each regression first selects `<run>/pfiles`, but line 469 calls `fermi_env()` without a directory, resetting PFILES to shared mutable temporary state from [lines 43–44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:43). Likelihood, `gtsrcprob`, `gttsmap`, and injection tools therefore consumed unpinned shared parameter files. Minimal fix: preserve the caller’s PFILES or require an explicit run-local PFILES path throughout prep, search, refinement, and injection; hash it.
audits/M1b_engine/run3/codex_findings.md:19036:- [severity: major] [audits/M1b_engine/run3/make_manifest.sh:54](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/make_manifest.sh:54) The promised `irf_index.fits` hash is missing because the script probes the wrong path, `.../lat/irf_index.fits`, and suppresses failure with `|| true`. The actual file is `.../lat/bcf/irf_index.fits`, SHA-256 `b3c56d08f6979a2124213f83a7f8f653f46cb8f9613ba0079deb215265cf8325`. Every hash actually listed in MANIFEST verifies, and the supplied manifest SHA is exactly `518f4485d1b1a4967aa43d5958d49eab687a0ce3649c35219894e45aed449c9f`, but not every direct dependency is pinned. Minimal fix: hash the correct mandatory path, fail manifest creation if absent, and include effective PFILES state.
audits/M1b_engine/run3/codex_findings.md:19038:- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not “THE single source of configuration truth.” The GRB and empty regressions do not import it; the CLI passes only GRB time/radius; the SN path passes only selected fields. Energy/class/type/filter/IRF, geometry, detection/refit thresholds, TS-map settings, UL method, source-probability threshold, and fit tolerance remain defaults or constants. In particular, `profiles.py:44` specifies `1e-3`, while [rubinlat_search.py:160](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:160) silently enforces at least `1e-2`. None of the gates contains the promised full preparation snapshot; the GRB and empty gates do not even identify the profile release. This exceeds KNOWN_LIMITS #15. Minimal fix: pass one validated immutable profile through prep/search/refinement/gating and serialize its complete effective values and release/hash.
audits/M1b_engine/run3/codex_findings.md:19040:- [severity: major] [engine/rubinlat_search.py:174](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:174) `_fit_with_status` does not implement the fail-closed rule completely. It exempts every target parameter on every fit, including target index and detected-source normalization; the brief exempts only target normalization at its lower bound on the UL path. It also never checks Minuit validity, covariance availability/status, finite meaningful errors, or model residuals. The empty artifact illustrates the gap: [model_fitted.xml:6](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r3/model_fitted.xml:6) reports Γ `−1.3985 ± 220.936`, yet the gate accepts it. Current GRB and SN fits themselves are good—retCode 0, covariance status 3, finite errors, no bounds—but the generic gate fails open, and [regress_emptyfield.py:184](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:184) omits injected fit quality from `gate.json`. Minimal fix: validate optimizer/covariance/finite-error/residual diagnostics; determine detection/UL status before applying a parameter-specific lower-bound exemption; serialize both empty and injected quality.
audits/M1b_engine/run3/codex_findings.md:19042:- [severity: major] [engine/rubinlat_search.py:129](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:129) UL diagnostics still fail open. `diag.get("peak_fitstatus", 0)` treats a missing diagnostic as success; a positive mocked UL with `{}` returns `ul_status="ok"`. The archived diagnostic itself is internally sound—positive finite UL, `peak_fitstatus=0`, CL 0.95, matching `ul_flux`, and correct energy limits—but the claimed fail-closed implementation is not real. Minimal fix: require `peak_fitstatus` to be present and exactly zero, and require finite, mutually consistent CL/flux/energy/integration fields.
audits/M1b_engine/run3/codex_findings.md:19044:- [severity: major] [engine/regress_emptyfield.py:140](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:140) The injected source is not 3× the UL for the same spectral hypothesis. The null fit inherits `target_index_free=True` from [prep.py:110](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:110); its Γ is unconstrained and the UL diagnostic says `all_frozen=false`. The simulation instead hardcodes Γ=2 at [regress_emptyfield.py:46](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:46). An independent in-memory refit with Γ fixed to 2 gives UL `9.05937e-7`, 28.1% above the archived `7.07424e-7`; consequently the simulated flux is only `2.3426×` the matching Γ=2 UL. TS `40.1846` is genuine, but it does not prove the specified 3×UL recovery. Minimal fix: freeze Γ to a preregistered value for the nondetection/UL, then simulate exactly three times that same-model UL and rerun.
audits/M1b_engine/run3/codex_findings.md:19046:- [severity: major] [audits/M1b_engine/run3/KNOWN_LIMITS.md:92](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run3/KNOWN_LIMITS.md:92) The frozen-both-diffuse justification is materially inaccurate. Same-product read-only fits give: both frozen TS `3279.7853`; both free TS `3129.9397` with Gal `1.743±0.487` and iso `0.0174±0.401`; Gal fixed/iso free TS `1905.9021`. Thus “same TS to <1%” is false—the matched-dof difference is 4.79%—and the data do have some leverage on Galactic normalization. The installed GtBurst convention fixes Galactic but leaves isotropic normalization free, not both frozen. The now-free target Γ also makes the both-free fit retCode 0/covariance-status 3 without a 1%-relative bound violation. This is not outcome gate-shopping—every reasonable treatment remains far above TS 1000—but freezing both at nominal is not adequately justified as the general GRB profile. Minimal fix: anchor diffuse normalization from an off-window/long-window fit or use a constrained/profiled nuisance treatment, archive the sensitivity comparison, correct KNOWN_LIMITS, and rerun.
audits/M1b_engine/run3/codex_findings.md:19048:- [severity: minor] [engine/regress_emptyfield.py:87](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:87) KNOWN_LIMITS #17’s reason for `evclass=evtype=INDEF` is false for the pinned simulation. All seven simulated rows carry `EVENT_CLASS=128`; `EVENT_TYPE` is 1 or 2, both selected by mask 3. A formal `128/3` selection would retain all seven, so the current TS is unaffected, but the claimed complete re-selection is not actually enforced. Minimal fix: use `evclass=128, evtype=3` and correct the disclosure.
audits/M1b_engine/run3/codex_findings.md:19050:- [severity: minor] [engine/rubinlat_search.py:251](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:251) SN TS uses `like.Ts(name)` with Fermitools’ default `reoptimize=False`, which only approximately renormalizes the target-free model rather than fully refitting the free Galactic/isotropic/J1008 nuisances. A fully reoptimized null gives TS `28.8748` rather than `29.1512`, still safely inside `[20,40]`. Minimal fix: use `reoptimize=True` and archive the null-fit status.
audits/M1b_engine/run3/codex_findings.md:19052:- [severity: minor] [engine/regress_emptyfield.py:81](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:81) `merged_raw.fits` inherits invalid CHECKSUM/DATASUM cards: verification fails for its primary, EVENTS, and GTI HDUs. The analyzed `selected.fits`, `gtmktime.fits`, `ft1.fits`, and `diffrsp.fits` all verify, so this does not affect TS. Minimal fix: remove stale cards or write fresh checksums before archiving the intermediate.
audits/M1b_engine/run3/codex_findings.md:19078:| 1 | Incomplete provenance | **Not fixed** — clean reruns, IRF index, and effective PFILES remain unproven/unpinned |
audits/M1b_engine/run3/codex_findings.md:19079:| 2 | SN Γ gate fails open | **Fixed** — finite Γ and range are unconditional |
audits/M1b_engine/run3/codex_findings.md:19080:| 3 | SN gate differs from CLI | **Behaviorally fixed; architecture incomplete** |
audits/M1b_engine/run3/codex_findings.md:19081:| 4 | PowerLaw-only catalog | **Fixed** — native LP/PLEC4 shapes are correct |
audits/M1b_engine/run3/codex_findings.md:19082:| 5 | Convergence not enforced | **Partial** — retcode/bounds added, but covariance/residual checks and target exemption are wrong |
audits/M1b_engine/run3/codex_findings.md:19083:| 6 | Mutable/undisclosed UL | **Partial** — estimator fixed/disclosed; diagnostics and spectral hypothesis remain defective |
audits/M1b_engine/run3/codex_findings.md:19084:| 7 | Non-empty empty field | **Fixed** — nearest DR4 source is 4.37535° away |
audits/M1b_engine/run3/codex_findings.md:19085:| 8 | Nullable connector parsing | **Fixed** |
audits/M1b_engine/run3/codex_findings.md:19086:| 9 | UTC/TAI/leap handling | **Fixed**, including new SN fixture and auxiliary path |
audits/M1b_engine/run3/codex_findings.md:19087:| 10 | σ-systematics proxy covariates | **Fixed logically**; current cache provenance is not clean |
audits/M1b_engine/run3/codex_findings.md:19088:| 11 | Fink alias failure | **Fixed**, including `_pick_id` resolver |
audits/M1b_engine/run3/codex_findings.md:19089:| 12 | Triplets used pre-mktime events | **Fixed** |
audits/M1b_engine/run3/codex_findings.md:19090:| 13 | Injection merge unfiltered | **Partial** — physical realization passes, but class/type are left INDEF |
audits/M1b_engine/run2/codex_findings.md:2566:## VERDICT: FAIL
audits/M1b_engine/run2/codex_findings.md:2572:- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.
audits/M1b_engine/run2/codex_findings.md:2574:- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.
audits/M1b_engine/run2/codex_findings.md:2576:- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.
audits/M1b_engine/run2/codex_findings.md:2578:- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.
audits/M1b_engine/run2/codex_findings.md:2580:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run2/codex_findings.md:2582:- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.
audits/M1b_engine/run2/codex_findings.md:2584:- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.
audits/M1b_engine/run2/codex_findings.md:2586:- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.
audits/M1b_engine/run2/codex_findings.md:2588:- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.
audits/M1b_engine/run2/codex_findings.md:2590:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run2/codex_findings.md:2592:- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.
audits/M1b_engine/run2/codex_findings.md:2594:- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.
audits/M1b_engine/run2/codex_findings.md:2596:- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.
audits/M1b_engine/run2/codex_findings.md:2619:## VERDICT: FAIL
audits/M1b_engine/run2/codex_findings.md:2625:- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.
audits/M1b_engine/run2/codex_findings.md:2627:- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.
audits/M1b_engine/run2/codex_findings.md:2629:- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.
audits/M1b_engine/run2/codex_findings.md:2631:- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.
audits/M1b_engine/run2/codex_findings.md:2633:- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.
audits/M1b_engine/run2/codex_findings.md:2635:- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.
audits/M1b_engine/run2/codex_findings.md:2637:- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.
audits/M1b_engine/run2/codex_findings.md:2639:- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.
audits/M1b_engine/run2/codex_findings.md:2641:- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.
audits/M1b_engine/run2/codex_findings.md:2643:- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.
audits/M1b_engine/run2/codex_findings.md:2645:- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.
audits/M1b_engine/run2/codex_findings.md:2647:- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.
audits/M1b_engine/run2/codex_findings.md:2649:- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.
audits/M1b_engine/run2/codex_findings.md:11252:## VERDICT: FAIL
audits/M1b_engine/run2/codex_findings.md:11260:- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.
audits/M1b_engine/run2/codex_findings.md:11262:- [severity: major] [audits/M1b_engine/run2/MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) Provenance remains incomplete. The supplied manifest hash is correct and every listed hash matches, but the reruns directly consume unpinned `ph_list.txt` files; only the effective-area IRF is hashed, omitting the effective PSF, energy-dispersion file, `caldb.indx`, and `irf_index.fits`. The environment says only “fermitools installed” at line 8; the actual installation is Fermitools 2.2.0 build `py39h5f0296b_0` plus fermitools-data 0.18, versus the paper’s 2.4.0 software of record. Moreover, [rubinlat_search.py:39](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:39) reuses mutable shared `/tmp/rl_pfiles` state, copying defaults only when absent. `RERUN.sh` also exists but is not hashed. Minimal fix: pin every direct list/CALDB/IRF input and the exact package build, use a fresh run-local PFILES directory, hash the executable rerun script, and disclose the software-version deviation.
audits/M1b_engine/run2/codex_findings.md:11264:- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not actually the claimed single configuration source. The regression and CLI pass only selected profile fields, while energy bounds, class/type, IRF, filters, projection/binning, TS thresholds, TS-map geometry, UL method, and source-probability threshold remain duplicated as defaults or constants in `prep.py` and `rubinlat_search.py`. Current CLI and regression values happen to agree, so the archived SN number does represent the current CLI behavior, but the run-1 architectural fix is incomplete and drift-prone. Minimal fix: pass and validate one complete profile object through preparation, likelihood, refinement, and reporting, and record the full effective configuration in each gate.
audits/M1b_engine/run2/codex_findings.md:11266:- [severity: major] [engine/rubinlat_search.py:183](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:183) required SN energy dispersion can silently fail open. Any exception reading metadata, importing `BinnedConfig`, or constructing it is swallowed, after which the fit proceeds without `edisp_bins=-2`. The archived chain did correctly apply `-2` in `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig`, but the gate implementation would accept an undisclosed no-edisp fit. Minimal fix: require the profile’s edisp setting, verify matching metadata and active likelihood configuration, and fail on any mismatch or exception.
audits/M1b_engine/run2/codex_findings.md:11268:- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.
audits/M1b_engine/run2/codex_findings.md:11270:- [severity: major] [engine/connector.py:172](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:172) `fink_lsst_resolve` calls undefined `_pick`. A valid mocked non-numeric/TNS resolver response raises `NameError`; numeric diaObjectIds and ZTF routing work. Minimal fix: add a nullable ID-specific picker that preserves the original string/integer value—using `_pick_finite` would round 18-digit identifiers through `float`.
audits/M1b_engine/run2/codex_findings.md:11272:- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).
audits/M1b_engine/run2/codex_findings.md:11274:- [severity: minor] [engine/regress_sn2017egm.py:31](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:31) Astropy correctly converts MJD 57939–58051 to MET `520905605–530582405`, but the pinned FT1/FT2 stop at `530582400`. The final five seconds of the claimed window are absent. Minimal fix: refetch/re-pin data covering the corrected bounds and machine-check raw-input coverage.
audits/M1b_engine/run2/codex_findings.md:11276:- [severity: minor] [engine/rubinlat_search.py:199](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:199) SN `npred` is calculated before the free-index refit and not refreshed. The report records `59.6189`; the final accepted fit predicts `110.7047`. TS, Γ, and flux are unaffected. Minimal fix: recompute `npred` after the final fit.
audits/M1b_engine/run2/codex_findings.md:11278:- [severity: minor] [engine/rubinlat_search.py:347](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:347) off-axis angle uses the row whose `START` is nearest the trigger rather than the interval containing it. For GRB 090902B this yields `50.89695°` instead of `50.27491°`; the resulting σ-systematics change is only \(6.3\times10^{-5}\) degrees. Minimal fix: select `START <= MET < STOP`, with nearest-midpoint fallback only for gaps.
audits/M1b_engine/run2/codex_findings.md:11280:- [severity: minor] [engine/regress_emptyfield.py:72](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:72) the filtered injection merge enforces energy, ROI, and time but not zmax, event class/type, or real-GTI membership. All nine pinned simulated events happen to satisfy the omitted conditions, so the current TS and analyzed count are correct. The write at line 87 also preserves stale FITS checksum cards, making merged `gtmktime.fits`/`ft1.fits` fail checksum verification. Minimal fix: pass merged events through the complete `gtselect`/`gtmktime` selection—or explicitly apply every condition—and recalculate/verify FITS checksums.
audits/M1b_engine/run2/codex_findings.md:11282:- [severity: minor] [engine/search_at2026wki.py:33](/Users/salim/Desktop/Projects/RubinLAT/engine/search_at2026wki.py:33) the in-scope auxiliary search still derives MET from POSIX time, omitting accumulated leap seconds, and line 58 performs its triplet scan on pre-`gtmktime` `selected.fits`. Minimal fix: use `fetch.met_now()` and scan `gtmktime.fits`.
audits/M1b_engine/run2/codex_findings.md:11302:### Run-1 finding disposition
audits/M1b_engine/run2/codex_findings.md:11306:| 1 | Incomplete provenance | **Not complete** — listed hashes are correct, but direct lists, effective CALDB/IRFs, build lock, PFILES, and rerun-script hash remain missing. |
audits/M1b_engine/run2/codex_findings.md:11307:| 2 | Γ gate fails open | **Fixed** — finite in-range Γ and final status zero are unconditional. |
audits/M1b_engine/run2/codex_findings.md:11308:| 3 | SN gate config differs from CLI | **Behaviorally fixed, architecturally partial** — current effective settings match; `profiles.py` is not truly the sole source. |
audits/M1b_engine/run2/codex_findings.md:11309:| 4 | PowerLaw-only catalog simplifier | **Fixed** — native LP/PLEC4 shapes and scales are correct. |
audits/M1b_engine/run2/codex_findings.md:11310:| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
audits/M1b_engine/run2/codex_findings.md:11311:| 6 | Mutable/undisclosed UL estimator | **Partial** — estimator and history are predeclared/disclosed; returned validity diagnostics still fail open. |
audits/M1b_engine/run2/codex_findings.md:11312:| 7 | Non-empty empty field | **Fixed** — new seed is 4.375° from the nearest DR4 source. |
audits/M1b_engine/run2/codex_findings.md:11313:| 8 | Nullable connector parsing | **Fixed** for row parsing. |
audits/M1b_engine/run2/codex_findings.md:11314:| 9 | TAI/UTC/leap seconds | **Partial** — library, connector, and CLI fixed; SN pin is five seconds short and `search_at2026wki.py` remains naive. |
audits/M1b_engine/run2/codex_findings.md:11315:| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
audits/M1b_engine/run2/codex_findings.md:11316:| 11 | `--broker fink` KeyError | **Partial** — alias routing fixed, but the new non-numeric resolver path calls undefined `_pick`. |
audits/M1b_engine/run2/codex_findings.md:11317:| 12 | Triplet used pre-mktime events | **Fixed for the gated GRB**, but still present in `search_at2026wki.py`. |
audits/M1b_engine/run2/codex_findings.md:11318:| 13 | Injection merge unfiltered | **Partial** — current energy/ROI/time count is corrected; complete analysis selection and checksums are not enforced. |
audits/M1b_engine/run2/codex_findings.md:11334:## VERDICT: FAIL
audits/M1b_engine/run2/codex_findings.md:11342:- [severity: major] [engine/rubinlat_search.py:121](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:121) `_fit_with_status` treats NewMinuit return code zero as sufficient fit validity; it checks neither covariance quality, residuals, nor nuisance parameters at bounds. This conflicts with [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128). The free isotropic diffuse normalization is effectively pinned to its lower bound in all three relevant unbinned fits: GRB `0.0101306 ± 0.044989`, empty `0.010000035 ± 0.000374`, and injection `0.01001696 ± 0.008329`, each with minimum `0.01` ([GRB XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r2/model_fitted.xml:26), [empty XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2/model_fitted.xml:26), [injection XML:26](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_inj/model_fitted.xml:26)). The target-at-zero exemption does not apply to a diffuse nuisance. Minimal fix: predeclare a boundary tolerance, serialize covariance and every free parameter’s value/error/bounds, fail closed, choose a scientifically justified low-count diffuse treatment, and rerun.
audits/M1b_engine/run2/codex_findings.md:11344:- [severity: major] [audits/M1b_engine/run2/MANIFEST.md:46](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run2/MANIFEST.md:46) Provenance remains incomplete. The supplied manifest hash is correct and every listed hash matches, but the reruns directly consume unpinned `ph_list.txt` files; only the effective-area IRF is hashed, omitting the effective PSF, energy-dispersion file, `caldb.indx`, and `irf_index.fits`. The environment says only “fermitools installed” at line 8; the actual installation is Fermitools 2.2.0 build `py39h5f0296b_0` plus fermitools-data 0.18, versus the paper’s 2.4.0 software of record. Moreover, [rubinlat_search.py:39](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:39) reuses mutable shared `/tmp/rl_pfiles` state, copying defaults only when absent. `RERUN.sh` also exists but is not hashed. Minimal fix: pin every direct list/CALDB/IRF input and the exact package build, use a fresh run-local PFILES directory, hash the executable rerun script, and disclose the software-version deviation.
audits/M1b_engine/run2/codex_findings.md:11346:- [severity: major] [engine/profiles.py:1](/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py:1) `profiles.py` is not actually the claimed single configuration source. The regression and CLI pass only selected profile fields, while energy bounds, class/type, IRF, filters, projection/binning, TS thresholds, TS-map geometry, UL method, and source-probability threshold remain duplicated as defaults or constants in `prep.py` and `rubinlat_search.py`. Current CLI and regression values happen to agree, so the archived SN number does represent the current CLI behavior, but the run-1 architectural fix is incomplete and drift-prone. Minimal fix: pass and validate one complete profile object through preparation, likelihood, refinement, and reporting, and record the full effective configuration in each gate.
audits/M1b_engine/run2/codex_findings.md:11348:- [severity: major] [engine/rubinlat_search.py:183](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:183) required SN energy dispersion can silently fail open. Any exception reading metadata, importing `BinnedConfig`, or constructing it is swallowed, after which the fit proceeds without `edisp_bins=-2`. The archived chain did correctly apply `-2` in `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig`, but the gate implementation would accept an undisclosed no-edisp fit. Minimal fix: require the profile’s edisp setting, verify matching metadata and active likelihood configuration, and fail on any mismatch or exception.
audits/M1b_engine/run2/codex_findings.md:11350:- [severity: major] [engine/rubinlat_search.py:114](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:114) `ul_status="ok"` means only that `calc_int` returned without propagating an exception. The returned diagnostics are discarded even though the installed implementation can return `(-1,{})` ([IntegralUpperLimit.py:578](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:578)) and reports `peak_fitstatus` separately ([IntegralUpperLimit.py:783](/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/IntegralUpperLimit.py:783)). The current UL is finite, positive, and independently reproduced with `peak_fitstatus=0`, so its number is sound; the gate nevertheless fails open generally. Minimal fix: require a finite positive UL, zero peak-fit status, and valid integration diagnostics, and serialize those diagnostics.
audits/M1b_engine/run2/codex_findings.md:11352:- [severity: major] [engine/connector.py:172](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:172) `fink_lsst_resolve` calls undefined `_pick`. A valid mocked non-numeric/TNS resolver response raises `NameError`; numeric diaObjectIds and ZTF routing work. Minimal fix: add a nullable ID-specific picker that preserves the original string/integer value—using `_pick_finite` would round 18-digit identifiers through `float`.
audits/M1b_engine/run2/codex_findings.md:11354:- [severity: major] [engine/rubinlat_search.py:448](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:448) the σ-systematics fix is incomplete. `srcprob_covariates` now correctly derives \(N_{\rm phot}\) and \(E_{\max}\) from fitted-model photons with \(P>0.90\), but `lk.index` is still the target’s frozen `−2` because [prep.py:134](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:134) does not free the GRB index. The fitted XML confirms `index_err=0`. Minimal fix: obtain a converged LAT-window spectral index for detections or omit `sigma_sys` and total \(R_{90}\).
audits/M1b_engine/run2/codex_findings.md:11356:- [severity: minor] [engine/regress_sn2017egm.py:31](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:31) Astropy correctly converts MJD 57939–58051 to MET `520905605–530582405`, but the pinned FT1/FT2 stop at `530582400`. The final five seconds of the claimed window are absent. Minimal fix: refetch/re-pin data covering the corrected bounds and machine-check raw-input coverage.
audits/M1b_engine/run2/codex_findings.md:11358:- [severity: minor] [engine/rubinlat_search.py:199](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:199) SN `npred` is calculated before the free-index refit and not refreshed. The report records `59.6189`; the final accepted fit predicts `110.7047`. TS, Γ, and flux are unaffected. Minimal fix: recompute `npred` after the final fit.
audits/M1b_engine/run2/codex_findings.md:11360:- [severity: minor] [engine/rubinlat_search.py:347](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:347) off-axis angle uses the row whose `START` is nearest the trigger rather than the interval containing it. For GRB 090902B this yields `50.89695°` instead of `50.27491°`; the resulting σ-systematics change is only \(6.3\times10^{-5}\) degrees. Minimal fix: select `START <= MET < STOP`, with nearest-midpoint fallback only for gaps.
audits/M1b_engine/run2/codex_findings.md:11362:- [severity: minor] [engine/regress_emptyfield.py:72](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:72) the filtered injection merge enforces energy, ROI, and time but not zmax, event class/type, or real-GTI membership. All nine pinned simulated events happen to satisfy the omitted conditions, so the current TS and analyzed count are correct. The write at line 87 also preserves stale FITS checksum cards, making merged `gtmktime.fits`/`ft1.fits` fail checksum verification. Minimal fix: pass merged events through the complete `gtselect`/`gtmktime` selection—or explicitly apply every condition—and recalculate/verify FITS checksums.
audits/M1b_engine/run2/codex_findings.md:11364:- [severity: minor] [engine/search_at2026wki.py:33](/Users/salim/Desktop/Projects/RubinLAT/engine/search_at2026wki.py:33) the in-scope auxiliary search still derives MET from POSIX time, omitting accumulated leap seconds, and line 58 performs its triplet scan on pre-`gtmktime` `selected.fits`. Minimal fix: use `fetch.met_now()` and scan `gtmktime.fits`.
audits/M1b_engine/run2/codex_findings.md:11384:### Run-1 finding disposition
audits/M1b_engine/run2/codex_findings.md:11388:| 1 | Incomplete provenance | **Not complete** — listed hashes are correct, but direct lists, effective CALDB/IRFs, build lock, PFILES, and rerun-script hash remain missing. |
audits/M1b_engine/run2/codex_findings.md:11389:| 2 | Γ gate fails open | **Fixed** — finite in-range Γ and final status zero are unconditional. |
audits/M1b_engine/run2/codex_findings.md:11390:| 3 | SN gate config differs from CLI | **Behaviorally fixed, architecturally partial** — current effective settings match; `profiles.py` is not truly the sole source. |
audits/M1b_engine/run2/codex_findings.md:11391:| 4 | PowerLaw-only catalog simplifier | **Fixed** — native LP/PLEC4 shapes and scales are correct. |
audits/M1b_engine/run2/codex_findings.md:11392:| 5 | Convergence not enforced | **Not complete** — return code captured, but covariance/residual/bound checks are absent and current nuisance fits violate the bound rule. |
audits/M1b_engine/run2/codex_findings.md:11393:| 6 | Mutable/undisclosed UL estimator | **Partial** — estimator and history are predeclared/disclosed; returned validity diagnostics still fail open. |
audits/M1b_engine/run2/codex_findings.md:11394:| 7 | Non-empty empty field | **Fixed** — new seed is 4.375° from the nearest DR4 source. |
audits/M1b_engine/run2/codex_findings.md:11395:| 8 | Nullable connector parsing | **Fixed** for row parsing. |
audits/M1b_engine/run2/codex_findings.md:11396:| 9 | TAI/UTC/leap seconds | **Partial** — library, connector, and CLI fixed; SN pin is five seconds short and `search_at2026wki.py` remains naive. |
audits/M1b_engine/run2/codex_findings.md:11397:| 10 | σ-systematics proxy covariates | **Partial** — \(N_{\rm phot}\)/\(E_{\max}\) fixed; Γ remains frozen rather than fitted. |
audits/M1b_engine/run2/codex_findings.md:11398:| 11 | `--broker fink` KeyError | **Partial** — alias routing fixed, but the new non-numeric resolver path calls undefined `_pick`. |
audits/M1b_engine/run2/codex_findings.md:11399:| 12 | Triplet used pre-mktime events | **Fixed for the gated GRB**, but still present in `search_at2026wki.py`. |
audits/M1b_engine/run2/codex_findings.md:11400:| 13 | Injection merge unfiltered | **Partial** — current energy/ROI/time count is corrected; complete analysis selection and checksums are not enforced. |

collab: Wait
exec
/bin/zsh -lc "nl -ba engine/search_at2026wki.py | sed -n '1,110p'
rg -n \"npred =|theta_off_from_ft2|START <=|STOP|gtmktime\" engine/rubinlat_search.py engine/search_at2026wki.py | sed -n '1,160p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""AT 2026wki / ZTF26abkoycd — seeded LAT search (TNS AstroNote 2026-232).
     2	
     3	Fast red transient, strong orphan-afterglow candidate: discovery MJD 61250.242
     4	(2026-07-29 05:48:58 UT), RA 19:41:08.176 Dec +60:49:17.78 -> (295.2841,
     5	+60.8216), fade 1.1 mag/day (g), g-r=0.21, b=17.7 deg, no catalogued host.
     6	
     7	Orphan-afterglow logic: the burst epoch is UNKNOWN but precedes discovery, so a
     8	prompt +/-1000 s window at discovery would miss it. Strategy:
     9	  (1) fetch T0_disc - 2 d  ->  now - 12 h   (15 deg cone, 0.1-100 GeV)
    10	  (2) photon multiplet scan over the FULL span at the seed (prompt-GRB hunt)
    11	  (3) binned likelihood over the span -> TS + flux or 95% UL
    12	
    13	Note: the sigma_sys calibration is NOT applied — it is calibrated for
    14	short-window GRB localizations, and this is a days-long integration.
    15	"""
    16	import json
    17	import sys
    18	from dataclasses import asdict
    19	from pathlib import Path
    20	
    21	ENGINE = Path(__file__).resolve().parent
    22	sys.path.insert(0, str(ENGINE))
    23	
    24	from fetch import fetch, met_now, mjd_to_met, met_to_mjd
    25	from prep import prep_sn
    26	from rubinlat_search import (fermi_env, seeded_binned_likelihood,
    27	                             triplet_search, theta_off_from_ft2)
    28	
    29	NAME = "AT2026wki"
    30	RA, DEC = 295.28407, 60.82161          # 19:41:08.176 +60:49:17.78
    31	T0_DISC_MJD = 61250.242
    32	MET1 = mjd_to_met(T0_DISC_MJD - 2.0)   # 2 d pre-discovery: plausible burst epochs
    33	MET2 = met_now() - 12 * 3600.0         # public-data latency floor (leap-second-correct)
    34	FETCH = ENGINE.parent / "data" / "fetch" / NAME
    35	WD = ENGINE.parent / "data" / "runs" / NAME
    36	
    37	
    38	def main():
    39	    print(f"[window] MJD {met_to_mjd(MET1):.3f} -> {met_to_mjd(MET2):.3f} "
    40	          f"({(MET2-MET1)/86400.0:.2f} d)", flush=True)
    41	    fr = fetch(NAME, RA, DEC, 15.0, MET1, MET2, FETCH)
    42	    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} chunk(s)", flush=True)
    43	    if fr.status not in ("ok", "cached"):
    44	        sys.exit(f"fetch failed: {fr.status}")
    45	
    46	    fermi_env()
    47	    prep = prep_sn(WD, NAME, RA, DEC, MET1, MET2,
    48	                   ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
    49	    print(f"[prep] {json.dumps(prep)}", flush=True)
    50	    if prep["status"] != "ok":
    51	        sys.exit(1)
    52	
    53	    # (2) multiplet hunt across the whole fetched span, centered mid-window
    54	    mid = 0.5 * (MET1 + MET2)
    55	    trip = triplet_search(WD / "gtmktime.fits", RA, DEC, mid,
    56	                          window_s=0.5 * (MET2 - MET1), radius_deg=1.0)
    57	
    58	    # (3) days-long binned likelihood at the seed
    59	    lk = seeded_binned_likelihood(WD, NAME)
    60	
    61	    out = dict(
    62	        name=NAME, ra=RA, dec=DEC, t0_disc_mjd=T0_DISC_MJD,
    63	        window_mjd=[met_to_mjd(MET1), met_to_mjd(MET2)],
    64	        likelihood=asdict(lk), triplet=asdict(trip),
    65	        astronote="2026-232")
    66	    (WD / "at2026wki_result.json").write_text(json.dumps(out, indent=2))
    67	
    68	    print("\n=== AT 2026wki LAT search ===", flush=True)
    69	    print(f"TS = {lk.ts:.2f}  (detected: {lk.detected})")
    70	    if lk.detected:
    71	        print(f"flux = {lk.flux:.3e} ph/cm2/s, index = {lk.index}")
    72	    else:
    73	        print(f"95% UL = {lk.upper_limit if lk.upper_limit else 'n/a'} ph/cm2/s")
    74	    print(f"multiplet: {trip.n_photons} photons within 1 deg over the span; "
    75	          f"largest 100-s multiplet = {trip.best_multiplet}; "
    76	          f"max E = {trip.max_energy_mev/1000.0:.2f} GeV")
    77	    if trip.photons:
    78	        print("photons (MET, MeV, sep_deg):")
    79	        for t, e, s in trip.photons[:15]:
    80	            print(f"  {t:.1f}  {e:9.1f}  {s:.3f}   (MJD {met_to_mjd(t):.4f})")
    81	
    82	
    83	if __name__ == "__main__":
    84	    main()
engine/search_at2026wki.py:27:                             triplet_search, theta_off_from_ft2)
engine/search_at2026wki.py:55:    trip = triplet_search(WD / "gtmktime.fits", RA, DEC, mid,
engine/rubinlat_search.py:241:    npred = float(like.NpredValue(name))
engine/rubinlat_search.py:326:    npred = float(like.NpredValue(name))   # after the FINAL accepted fit
engine/rubinlat_search.py:413:            if sc["STOP"][i - 1] - sc["START"][start_i] >= duration_s:
engine/rubinlat_search.py:416:    if start_i is not None and sc["STOP"][-1] - sc["START"][start_i] >= duration_s:
engine/rubinlat_search.py:454:def theta_off_from_ft2(ft2: Path, ra: float, dec: float, met: float) -> float | None:
engine/rubinlat_search.py:461:        inside = (sc["START"] <= met) & (met < sc["STOP"])
engine/rubinlat_search.py:465:            i = int(np.argmin(np.abs(0.5 * (sc["START"] + sc["STOP"]) - met)))
engine/rubinlat_search.py:545:            theta_off = theta_off_from_ft2(wd / "ft2.fits", ra, dec, t0_met)

exec
/bin/zsh -lc "nl -ba audits/M1b_engine/run4/KNOWN_LIMITS.md | sed -n '193,220p'
find data/runs -type f \\( -name '*r4*log' -o -name '*error*log' -o -name '*finite*log' \\) -print | sort
find data/runs/EMPTYFIELD2_r4 -maxdepth 2 -type f -name '*.log' -print" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   193	    off-window diffuse anchor of #16.
   194	
   195	28. **Error-check scoping iteration (disclosed).** The first r4 empty-field
   196	    run FAILed on the newly added finite-error check, which flagged the
   197	    target normalization (value 1.63e-6, error 6.31e-3) as pathological.
   198	    That was a FALSE POSITIVE: on the UL path the target normalization is
   199	    legitimately consistent with zero, so a RELATIVE error criterion is
   200	    meaningless there — the same modelling mistake as the earlier linear
   201	    at-bound tolerance. The check is now scoped by parameter type:
   202	      * normalization params -> relative criterion (|err| <= 100|value|),
   203	        EXEMPT for the target on the UL path (same exemption as at_bound);
   204	      * shape params (index etc.) -> ABSOLUTE criterion (|err| <= 10), which
   205	        is what actually catches the Gamma = -1.40 +/- 220.9 artifact codex
   206	        cited as the motivating case.
   207	    Verified against all four cases (legitimate UL norm, non-exempt norm,
   208	    pathological index, healthy index) before rerunning. No gate threshold
   209	    moved. Because this edit changed engine code, the in-flight r4 runs were
   210	    STOPPED and all three gates were rerun from scratch under the re-frozen
   211	    code, so the clean-rerun provenance of #20 still holds; the first-attempt
   212	    empty-field log is retained as evidence of the false positive.
data/runs/EMPTYFIELD2_r4/regress.log

codex
The decisive result is now confirmed independently: the archived SN fit reproduces exactly under the current XML, but applying Fermi’s required per-source isotropic edisp setting shifts the fit to TS 32.19 and Γ 2.989, outside §9. I’m doing the final consistency pass now so the verdict distinguishes that real physics failure from the many fixes that are genuinely complete.
exec
/bin/zsh -lc 'git status --short
shasum -a 256 audits/M1b_engine/run4/MANIFEST.md engine/prep.py engine/rubinlat_search.py data/runs/SN2017egm_W2_r4/gate.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 1404ms:
2026-07-31 23:31:04.841 xcodebuild[51181:9236461]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-31 23:31:04.958 xcodebuild[51181:9236460] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-H0PXQ7Dj' (errno=Operation not permitted)
2026-07-31 23:31:05.320 xcodebuild[51184:9236469]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-31 23:31:05.435 xcodebuild[51184:9236468] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? code/
?? data/
?? engine/
?? env/
?? notes/
edc2526313c37b242ad6a19a57a4bf9e02cf13075d01866931636247daf18cf0  audits/M1b_engine/run4/MANIFEST.md
83a18e57a85b10fe6589a319914698deb682982b5535caa7d213fefcb3d6e878  engine/prep.py
5e02b084801b24cb052bde88c02a721d9711ec24c00f7494d146d80fa61625b9  engine/rubinlat_search.py
7c5d3feab6055c61be84f0d563a7e7b0bfb926b19b1de7acaa0911bf609da086  data/runs/SN2017egm_W2_r4/gate.json

Audit synthesis is complete. The archived run is authentic, but the corrected SN isotropic-edisp treatment fails the gamma criterion and the engine retains material fail-closed/config-pinning gaps.
  ✓ Authenticate run-4 packet and reconstruct prior-run finding ledger
  ✓ Audit engine code, new fix paths, connector, and latency logic
  ✓ Validate hashes, logs, FITS products, rerun provenance, and chain physics
  ✓ Synthesize verdict, findings, prior-fix status, and §9 table
codex
## VERDICT: FAIL

The run-4 artifacts are genuine clean-rerun products, and most prior fixes are real. However, the SN likelihood applies energy dispersion incorrectly to the isotropic template. Correcting that setting changes the fitted photon index to Γ = 2.989, outside §9’s `[1.7, 2.6]` range. Several generic fail-closed and configuration-pinning gaps also remain.

No files were modified.

## Findings

- [severity: major] [engine/prep.py:89](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:89) The SN model applies energy dispersion to the isotropic template, for which FSSC requires `apply_edisp="false"`. The emitted [model.xml:25](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/model.xml:25) lacks that attribute while `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig` all use `edisp_bins=-2`. FSSC explicitly requires disabling edisp for this isotropic component: [Pass 8 edisp guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Pass8_edisp_usage.html), [background-model XML](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/BackgroundModels.html). A read-only matched refit reproduced the archived TS `28.8748194`, Γ `2.4883546` exactly; changing only the isotropic edisp flag produced a valid status-3 fit with TS `32.1915763`, Γ `2.9887987`. TS passes, but Γ fails §9. Minimal fix: emit `apply_edisp="false"` in `_iso_block`, clean-rebuild the SN products, and regate.

- [severity: major] [engine/rubinlat_search.py:212](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:212) `_fit_with_status` is not fully fail-closed. It defines covariance validity as merely non-null/nonempty, does not require a finite matrix or NewMinuit’s `minuitIsValid`, `userIsValid`, and covariance status, and accepts zero or negative free-parameter errors. It also implements no residual goodness-of-fit test despite [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128) requiring failure on bad residuals. A mock covariance containing NaN passed as available. The archived fits themselves are healthy—valid Minuit state, covariance status 3, finite covariances and errors—but malformed future fits could pass. Minimal fix: enforce optimizer validity, covariance status/dimensions/finiteness, positive finite free-parameter errors, and a preregistered residual diagnostic.

- [severity: major] [engine/rubinlat_search.py:130](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:130) UL diagnostics still fail open partially. Presence of `peak_fitstatus` is now correctly required, but the validator accepts a positive returned UL with negative `ul_flux`, reversed energy limits, wrong confidence level, or non-finite integration diagnostics. A mock with `ul_flux=-7`, `flux_emin=100000`, `flux_emax=100`, `ul_frac=0.1`, and `ul_value=NaN` returned `"ok"`. The archived UL is sound: positive, `peak_fitstatus=0`, CL `0.95`, matching `ul_flux`, correct `100–100000 MeV` bounds, and finite integrations. Minimal fix: validate the requested CL and ordered bounds, positivity/equality of `ul_flux`, and finite mutually consistent integration fields; require the fixed-hypothesis state for the injection fixture.

- [severity: major] [engine/rubinlat_run.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:101) The run-local PFILES fix does not cover CLI preparation. `rubinlat_run.py` calls `fermi_env()` before constructing `wd`, so `gtselect` through `gtsrcmaps` use mutable `/tmp/rl_pfiles`; regressions instead start with run-local PFILES. Moreover, [make_manifest.sh:66](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/make_manifest.sh:66) excludes all `pfiles/*.par`, so neither source nor effective tool configuration is hashed as required by [AUDIT_PROTOCOL.md:18](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:18). Minimal fix: construct `wd` first, call `fermi_env(pfiles_dir=wd/"pfiles")` before preparation, and hash pristine/effective PFILES in the manifest.

- [severity: minor] [audits/M1b_engine/run4/KNOWN_LIMITS.md:104](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/KNOWN_LIMITS.md:104) The diffuse-sensitivity numbers are correct, but the identifiability explanation is incomplete. Independent run-4 fits reproduce TS `3279.7853 / 1905.9018 / 1906.1170`; the quoted alternative-fit isotropic fractional errors, `0.69` and `23`, are also correct. However, the reoptimized free-diffuse nulls have isotropic normalizations around `52–54`, and the both-free null drives Galactic normalization to its `0.1` lower bound. Thus nominal freezing is a plug-in background assumption supported by an obviously pathological same-window null, not something established solely by the alternative-fit errors. Every treatment remains far above TS 1000, so this is not gate-shopping. Minimal fix: archive both alternative and null parameters/statuses and describe the treatment as a nominal-background assumption pending an off-window anchor.

- [severity: minor] [engine/rubinlat_search.py:240](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:240) Contrary to [SPEC.md:29](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/SPEC.md:29), unbinned TS still omits `reoptimize=True` at both the detection and UL refits. It has no numerical effect here because all GRB/empty-field null nuisances are frozen. Minimal fix: use the declared convention explicitly.

- [severity: minor] [audits/M1b_engine/run4/KNOWN_LIMITS.md:124](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/KNOWN_LIMITS.md:124) #17 still claims the injection uses INDEF class/type and would lose simulated rows under `128/3`, contradicting #26, the code, log, and event bits. Line 212 also says the failed first-r4 empty-field log is retained, but only the final log is present. Minimal fix: mark #17 superseded and add or retract the claimed iteration log.

- [severity: minor] [engine/regress_grb090902b.py:24](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_grb090902b.py:24) The converter correctly maps the requested trigger to MET `273582310.31`, but the fixture hardcodes `.32`. The 10 ms difference is scientifically immaterial. Minimal fix: derive the fixture MET from the UTC trigger or use `.31`.

### Verified passes

- Authenticity passes. The manifest hash is exactly `edc2526313c37b242ad6a19a57a4bf9e02cf13075d01866931636247daf18cf0`; every listed hash matched. Final engine code froze before all three fresh logs began at `22:40:33`; full preparation commands appear in the [GRB log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/regress.log:1), [SN log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/regress.log:1), and [empty/injection log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/regress.log:1), with gates written afterward. Because the requested rerun commands delete and rewrite directories, I did not execute them under the read-only instruction; chronology, hashes, complete logs, independent fits, and recomputed gate predicates establish that the JSONs are their genuine products.

- GRB physics passes: SOURCE `128`, type `3`, `100–100000 MeV`, 12° ROI, zmax `105°`; `roicut=yes`; identical `1194.28 s` GTIs across post-mktime FT1, ltcube and diffrsp; consistent `P8R3_SOURCE_V3` through diffrsp, expmap, likelihood and TS map. TS is `3279.7853`.

- TS-map refinement passes: target-free null XML, `50×50` pixels at `0.02°`, ΔTS `2.30/4.61` radii, `R68=0.02828°`, `R90=0.04000°`, and XRT separation `0.003979°`, not map-edge limited. The [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/gate.json:1) proves the position criterion.

- The corrected diffuse table does not show gate-shopping. Even the least favorable treatment gives TS above `1905`, and a prior free-diffuse TS map has the same best pixel and contour radii.

- SN geometry otherwise passes: exact MET endpoints `520905605–530582405`, complete raw coverage, CCUBE `200×200×24` at `0.05°`, exposure map `700×700×25` with matching STG center, consistent IRF/type and edisp-bin geometry. The native DR4 shapes—75 PowerLaw, 44 LogParabola and one PLSuperExpCutoff4—use correct value/scale conventions under the [FSSC model definitions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/source_models.html) and [official make4FGLxml implementation](https://fermi.gsfc.nasa.gov/ssc/data/analysis/user/make4FGLxml.py).

- The TS/configuration iteration is scientifically legitimate, not threshold shopping. Thresholds never moved; Γ is freed only after a preregistered TS≥10 hint, producing the two-source-parameter alternative needed to measure Γ. The gated run uses the general profile with no override. The paper-recipe rebuild is informational and reports Γ `2.679`, which would itself fail §9.

- The fixed-index injection is genuine: UL Γ and simulated Γ are both `2`; `0.027178106220186248 m⁻² s⁻¹` equals exactly `3 × 9.059368740062083e-7 cm⁻² s⁻¹ × 10⁴`. FSSC documents the simulation-area units in its [observation simulation tutorial](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/obssim_tutorial.html). All 11 simulated photons pass the formal class/type, energy, ROI, time, zmax and GTI cuts; response products are recomputed; seed `20260731` is recorded. Source-only Poisson simulation superposed on real background is valid.

- The connector passes nullable-schema testing: `_pick_finite` skips null/NaN candidate keys, positions fall back across rows, `_pick_id` preserves 18-digit IDs, and Fink aliases resolve correctly. Astropy conversion reproduces the `273582310.31` anchor and TAI round-trips exactly.

- Latency-floor logic passes: GRB runs wait until window end plus 12 hours; SN windows truncate at `now−12 h` and reject less than one available day.

- The at-bound exemption itself is correctly narrowed at [rubinlat_search.py:206](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:206): only target normalization, lower bound, UL path. The broader target-normalization error exemption is disclosed in #28 and still requires a finite error.

### Prior-finding disposition

All 13 run-1 findings were checked:

| Run-1 finding | Run-4 status |
|---|---|
| 1. Incomplete provenance | **Partial** — core data/CALDB/IRFs/products/logs are pinned; effective PFILES remain unpinned. |
| 2. Γ gate fail-open | **Fixed** — finite in-range Γ is unconditional. |
| 3. SN gate differed from CLI | **Partial** — analysis values match, but CLI preparation uses shared PFILES. |
| 4. PowerLaw-only catalog | **Fixed** — native DR4 LP/PLEC4 conventions are correct. |
| 5. Convergence unenforced | **Partial** — status/bounds/errors added; optimizer/covariance validity and residual checks remain incomplete. |
| 6. Mutable/undisclosed UL | **Partial** — estimator and Γ=2 hypothesis are fixed; diagnostic validation remains incomplete. |
| 7. Non-empty empty field | **Fixed** — nearest DR4 source is `4.375°` away. |
| 8. Nullable connector | **Fixed**. |
| 9. UTC/TAI/leap handling | **Fixed** in engine/connector; only the 10 ms GRB fixture literal remains. |
| 10. σ-systematics proxies | **Fixed** — fitted Γ and 316 `P>0.90` photons, `Emax=39.8816 GeV`. |
| 11. Fink alias | **Fixed**, including precision-preserving `_pick_id`. |
| 12. Pre-mktime triplets | **Fixed** — post-mktime FT1 is used. |
| 13. Unfiltered injection | **Fixed** for analyzed events via formal gtselect/gtmktime. |

Run-2 fixes: fit quality **partial**; provenance **partial**; single profile source **partial/disclosed**; BinnedConfig edisp fail-open **fixed mechanically, but superseded by the new per-source isotropic defect**; UL diagnostics **partial**; Fink resolver, fitted Γ/srcprob, SN five-second coverage, final `Npred`, interval-containing θ, auxiliary time/triplets, and analyzed injection selection are **fixed**.

Run-3 fixes: F1 clean reruns **fixed**; F2 PFILES **partial because CLI prep remains shared**; F3 correct mandatory `irf_index` **fixed**; F4 sole profile source **disclosed, not fixed**; F5 narrowed at-bound exemption **fixed but covariance/residual validation partial**; F6 UL diagnostics **partial**; F7 matching Γ=2 UL/injection **fixed**; F8 diffuse table **numerically fixed, interpretation qualified above**; F9 formal `128/3` selection **fixed in code, stale disclosure remains**; F10 TS reoptimization **fixed only for binned/sensitivity paths**; F11 stale raw merge **acceptably disclosed because every analyzed FITS verifies**.

For KNOWN_LIMITS #27 specifically:

- #27(a), profile duplication, is acceptable narrowly for these frozen fixtures because effective snapshots and source hashes agree; it does not excuse the separate CLI/PFILES defect.
- #27(b), stale `merged_raw.fits` checksums, is acceptable; all analyzed descendants verify.
- #27(c), no residual goodness-of-fit gate, blocks M1b because the project brief explicitly requires it.
- #27(d), no off-window diffuse anchor, is acceptable for this exceptionally bright fixture with the three-treatment robustness result, but not as the final policy for marginal detections.

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| Both profiles as CLI on pinned fixtures | **No, strictly** | Analysis values match, but [rubinlat_run.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:101) uses shared preparation PFILES and effective `.par` files are unpinned. |
| SN 2017egm TS `[20,40]`, Γ `[1.7,2.6]`, MJD `57939–58051` | **No** | Archived [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/gate.json:1) says TS `28.8748`, Γ `2.48835`; required isotropic-edisp correction gives TS `32.1916`, Γ `2.98880`. |
| GRB 090902B TS ≥1000 with healthy fit | **Yes for realization** | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/gate.json:1): TS `3279.7853`; independent finite positive-definite covariance. |
| Refined GRB position within 0.1° of XRT | **Yes** | Same gate: `0.003979°`; TS-map `R90=0.0400°`, not edge-limited. |
| Empty-field UL present with converged fit | **Yes for realization; generic gate incomplete** | [Empty gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/gate.json:1): UL `9.05937e-7`, valid Minuit/status-3 covariance and sound diagnostics; validator gaps reported above. |
| Injected source at 3× matching UL recovered with TS≥25 | **Yes for realization** | Same gate: exact Γ=2 3× flux, 11 selected simulated photons, TS `62.8635`, valid status-3 fit. |
| Every fixture input/config hash pinned | **No, strictly** | All raw fixture, source, CALDB/IRF and listed product hashes match [MANIFEST.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/MANIFEST.md:67); effective PFILES and the diffuse-sensitivity JSON are omitted. |
| All outcomes faithfully machine-checked/fail-closed | **No** | Isotropic-edisp outcome error plus incomplete covariance/residual and UL validation. |
tokens used
474,992
## VERDICT: FAIL

The run-4 artifacts are genuine clean-rerun products, and most prior fixes are real. However, the SN likelihood applies energy dispersion incorrectly to the isotropic template. Correcting that setting changes the fitted photon index to Γ = 2.989, outside §9’s `[1.7, 2.6]` range. Several generic fail-closed and configuration-pinning gaps also remain.

No files were modified.

## Findings

- [severity: major] [engine/prep.py:89](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:89) The SN model applies energy dispersion to the isotropic template, for which FSSC requires `apply_edisp="false"`. The emitted [model.xml:25](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/model.xml:25) lacks that attribute while `gtexpcube2`, `gtsrcmaps`, and `BinnedConfig` all use `edisp_bins=-2`. FSSC explicitly requires disabling edisp for this isotropic component: [Pass 8 edisp guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Pass8_edisp_usage.html), [background-model XML](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/BackgroundModels.html). A read-only matched refit reproduced the archived TS `28.8748194`, Γ `2.4883546` exactly; changing only the isotropic edisp flag produced a valid status-3 fit with TS `32.1915763`, Γ `2.9887987`. TS passes, but Γ fails §9. Minimal fix: emit `apply_edisp="false"` in `_iso_block`, clean-rebuild the SN products, and regate.

- [severity: major] [engine/rubinlat_search.py:212](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:212) `_fit_with_status` is not fully fail-closed. It defines covariance validity as merely non-null/nonempty, does not require a finite matrix or NewMinuit’s `minuitIsValid`, `userIsValid`, and covariance status, and accepts zero or negative free-parameter errors. It also implements no residual goodness-of-fit test despite [PROJECT_BRIEF.md:128](/Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md:128) requiring failure on bad residuals. A mock covariance containing NaN passed as available. The archived fits themselves are healthy—valid Minuit state, covariance status 3, finite covariances and errors—but malformed future fits could pass. Minimal fix: enforce optimizer validity, covariance status/dimensions/finiteness, positive finite free-parameter errors, and a preregistered residual diagnostic.

- [severity: major] [engine/rubinlat_search.py:130](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:130) UL diagnostics still fail open partially. Presence of `peak_fitstatus` is now correctly required, but the validator accepts a positive returned UL with negative `ul_flux`, reversed energy limits, wrong confidence level, or non-finite integration diagnostics. A mock with `ul_flux=-7`, `flux_emin=100000`, `flux_emax=100`, `ul_frac=0.1`, and `ul_value=NaN` returned `"ok"`. The archived UL is sound: positive, `peak_fitstatus=0`, CL `0.95`, matching `ul_flux`, correct `100–100000 MeV` bounds, and finite integrations. Minimal fix: validate the requested CL and ordered bounds, positivity/equality of `ul_flux`, and finite mutually consistent integration fields; require the fixed-hypothesis state for the injection fixture.

- [severity: major] [engine/rubinlat_run.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:101) The run-local PFILES fix does not cover CLI preparation. `rubinlat_run.py` calls `fermi_env()` before constructing `wd`, so `gtselect` through `gtsrcmaps` use mutable `/tmp/rl_pfiles`; regressions instead start with run-local PFILES. Moreover, [make_manifest.sh:66](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/make_manifest.sh:66) excludes all `pfiles/*.par`, so neither source nor effective tool configuration is hashed as required by [AUDIT_PROTOCOL.md:18](/Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md:18). Minimal fix: construct `wd` first, call `fermi_env(pfiles_dir=wd/"pfiles")` before preparation, and hash pristine/effective PFILES in the manifest.

- [severity: minor] [audits/M1b_engine/run4/KNOWN_LIMITS.md:104](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/KNOWN_LIMITS.md:104) The diffuse-sensitivity numbers are correct, but the identifiability explanation is incomplete. Independent run-4 fits reproduce TS `3279.7853 / 1905.9018 / 1906.1170`; the quoted alternative-fit isotropic fractional errors, `0.69` and `23`, are also correct. However, the reoptimized free-diffuse nulls have isotropic normalizations around `52–54`, and the both-free null drives Galactic normalization to its `0.1` lower bound. Thus nominal freezing is a plug-in background assumption supported by an obviously pathological same-window null, not something established solely by the alternative-fit errors. Every treatment remains far above TS 1000, so this is not gate-shopping. Minimal fix: archive both alternative and null parameters/statuses and describe the treatment as a nominal-background assumption pending an off-window anchor.

- [severity: minor] [engine/rubinlat_search.py:240](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:240) Contrary to [SPEC.md:29](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/SPEC.md:29), unbinned TS still omits `reoptimize=True` at both the detection and UL refits. It has no numerical effect here because all GRB/empty-field null nuisances are frozen. Minimal fix: use the declared convention explicitly.

- [severity: minor] [audits/M1b_engine/run4/KNOWN_LIMITS.md:124](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/KNOWN_LIMITS.md:124) #17 still claims the injection uses INDEF class/type and would lose simulated rows under `128/3`, contradicting #26, the code, log, and event bits. Line 212 also says the failed first-r4 empty-field log is retained, but only the final log is present. Minimal fix: mark #17 superseded and add or retract the claimed iteration log.

- [severity: minor] [engine/regress_grb090902b.py:24](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_grb090902b.py:24) The converter correctly maps the requested trigger to MET `273582310.31`, but the fixture hardcodes `.32`. The 10 ms difference is scientifically immaterial. Minimal fix: derive the fixture MET from the UTC trigger or use `.31`.

### Verified passes

- Authenticity passes. The manifest hash is exactly `edc2526313c37b242ad6a19a57a4bf9e02cf13075d01866931636247daf18cf0`; every listed hash matched. Final engine code froze before all three fresh logs began at `22:40:33`; full preparation commands appear in the [GRB log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/regress.log:1), [SN log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/regress.log:1), and [empty/injection log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/regress.log:1), with gates written afterward. Because the requested rerun commands delete and rewrite directories, I did not execute them under the read-only instruction; chronology, hashes, complete logs, independent fits, and recomputed gate predicates establish that the JSONs are their genuine products.

- GRB physics passes: SOURCE `128`, type `3`, `100–100000 MeV`, 12° ROI, zmax `105°`; `roicut=yes`; identical `1194.28 s` GTIs across post-mktime FT1, ltcube and diffrsp; consistent `P8R3_SOURCE_V3` through diffrsp, expmap, likelihood and TS map. TS is `3279.7853`.

- TS-map refinement passes: target-free null XML, `50×50` pixels at `0.02°`, ΔTS `2.30/4.61` radii, `R68=0.02828°`, `R90=0.04000°`, and XRT separation `0.003979°`, not map-edge limited. The [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/gate.json:1) proves the position criterion.

- The corrected diffuse table does not show gate-shopping. Even the least favorable treatment gives TS above `1905`, and a prior free-diffuse TS map has the same best pixel and contour radii.

- SN geometry otherwise passes: exact MET endpoints `520905605–530582405`, complete raw coverage, CCUBE `200×200×24` at `0.05°`, exposure map `700×700×25` with matching STG center, consistent IRF/type and edisp-bin geometry. The native DR4 shapes—75 PowerLaw, 44 LogParabola and one PLSuperExpCutoff4—use correct value/scale conventions under the [FSSC model definitions](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/source_models.html) and [official make4FGLxml implementation](https://fermi.gsfc.nasa.gov/ssc/data/analysis/user/make4FGLxml.py).

- The TS/configuration iteration is scientifically legitimate, not threshold shopping. Thresholds never moved; Γ is freed only after a preregistered TS≥10 hint, producing the two-source-parameter alternative needed to measure Γ. The gated run uses the general profile with no override. The paper-recipe rebuild is informational and reports Γ `2.679`, which would itself fail §9.

- The fixed-index injection is genuine: UL Γ and simulated Γ are both `2`; `0.027178106220186248 m⁻² s⁻¹` equals exactly `3 × 9.059368740062083e-7 cm⁻² s⁻¹ × 10⁴`. FSSC documents the simulation-area units in its [observation simulation tutorial](https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/obssim_tutorial.html). All 11 simulated photons pass the formal class/type, energy, ROI, time, zmax and GTI cuts; response products are recomputed; seed `20260731` is recorded. Source-only Poisson simulation superposed on real background is valid.

- The connector passes nullable-schema testing: `_pick_finite` skips null/NaN candidate keys, positions fall back across rows, `_pick_id` preserves 18-digit IDs, and Fink aliases resolve correctly. Astropy conversion reproduces the `273582310.31` anchor and TAI round-trips exactly.

- Latency-floor logic passes: GRB runs wait until window end plus 12 hours; SN windows truncate at `now−12 h` and reject less than one available day.

- The at-bound exemption itself is correctly narrowed at [rubinlat_search.py:206](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:206): only target normalization, lower bound, UL path. The broader target-normalization error exemption is disclosed in #28 and still requires a finite error.

### Prior-finding disposition

All 13 run-1 findings were checked:

| Run-1 finding | Run-4 status |
|---|---|
| 1. Incomplete provenance | **Partial** — core data/CALDB/IRFs/products/logs are pinned; effective PFILES remain unpinned. |
| 2. Γ gate fail-open | **Fixed** — finite in-range Γ is unconditional. |
| 3. SN gate differed from CLI | **Partial** — analysis values match, but CLI preparation uses shared PFILES. |
| 4. PowerLaw-only catalog | **Fixed** — native DR4 LP/PLEC4 conventions are correct. |
| 5. Convergence unenforced | **Partial** — status/bounds/errors added; optimizer/covariance validity and residual checks remain incomplete. |
| 6. Mutable/undisclosed UL | **Partial** — estimator and Γ=2 hypothesis are fixed; diagnostic validation remains incomplete. |
| 7. Non-empty empty field | **Fixed** — nearest DR4 source is `4.375°` away. |
| 8. Nullable connector | **Fixed**. |
| 9. UTC/TAI/leap handling | **Fixed** in engine/connector; only the 10 ms GRB fixture literal remains. |
| 10. σ-systematics proxies | **Fixed** — fitted Γ and 316 `P>0.90` photons, `Emax=39.8816 GeV`. |
| 11. Fink alias | **Fixed**, including precision-preserving `_pick_id`. |
| 12. Pre-mktime triplets | **Fixed** — post-mktime FT1 is used. |
| 13. Unfiltered injection | **Fixed** for analyzed events via formal gtselect/gtmktime. |

Run-2 fixes: fit quality **partial**; provenance **partial**; single profile source **partial/disclosed**; BinnedConfig edisp fail-open **fixed mechanically, but superseded by the new per-source isotropic defect**; UL diagnostics **partial**; Fink resolver, fitted Γ/srcprob, SN five-second coverage, final `Npred`, interval-containing θ, auxiliary time/triplets, and analyzed injection selection are **fixed**.

Run-3 fixes: F1 clean reruns **fixed**; F2 PFILES **partial because CLI prep remains shared**; F3 correct mandatory `irf_index` **fixed**; F4 sole profile source **disclosed, not fixed**; F5 narrowed at-bound exemption **fixed but covariance/residual validation partial**; F6 UL diagnostics **partial**; F7 matching Γ=2 UL/injection **fixed**; F8 diffuse table **numerically fixed, interpretation qualified above**; F9 formal `128/3` selection **fixed in code, stale disclosure remains**; F10 TS reoptimization **fixed only for binned/sensitivity paths**; F11 stale raw merge **acceptably disclosed because every analyzed FITS verifies**.

For KNOWN_LIMITS #27 specifically:

- #27(a), profile duplication, is acceptable narrowly for these frozen fixtures because effective snapshots and source hashes agree; it does not excuse the separate CLI/PFILES defect.
- #27(b), stale `merged_raw.fits` checksums, is acceptable; all analyzed descendants verify.
- #27(c), no residual goodness-of-fit gate, blocks M1b because the project brief explicitly requires it.
- #27(d), no off-window diffuse anchor, is acceptable for this exceptionally bright fixture with the three-treatment robustness result, but not as the final policy for marginal detections.

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| Both profiles as CLI on pinned fixtures | **No, strictly** | Analysis values match, but [rubinlat_run.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:101) uses shared preparation PFILES and effective `.par` files are unpinned. |
| SN 2017egm TS `[20,40]`, Γ `[1.7,2.6]`, MJD `57939–58051` | **No** | Archived [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r4/gate.json:1) says TS `28.8748`, Γ `2.48835`; required isotropic-edisp correction gives TS `32.1916`, Γ `2.98880`. |
| GRB 090902B TS ≥1000 with healthy fit | **Yes for realization** | [GRB gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r4/gate.json:1): TS `3279.7853`; independent finite positive-definite covariance. |
| Refined GRB position within 0.1° of XRT | **Yes** | Same gate: `0.003979°`; TS-map `R90=0.0400°`, not edge-limited. |
| Empty-field UL present with converged fit | **Yes for realization; generic gate incomplete** | [Empty gate](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r4/gate.json:1): UL `9.05937e-7`, valid Minuit/status-3 covariance and sound diagnostics; validator gaps reported above. |
| Injected source at 3× matching UL recovered with TS≥25 | **Yes for realization** | Same gate: exact Γ=2 3× flux, 11 selected simulated photons, TS `62.8635`, valid status-3 fit. |
| Every fixture input/config hash pinned | **No, strictly** | All raw fixture, source, CALDB/IRF and listed product hashes match [MANIFEST.md](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run4/MANIFEST.md:67); effective PFILES and the diffuse-sensitivity JSON are omitted. |
| All outcomes faithfully machine-checked/fail-closed | **No** | Isotropic-edisp outcome error plus incomplete covariance/residual and UL validation. |
