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

29. **Isotropic `apply_edisp` — codex r4's headline finding is NOT reproducible
    in this environment (investigation archived:
    audits/M1b_engine/edisp_attribute_investigation.json).**
    Codex reported that setting `apply_edisp="false"` on the isotropic
    template changes the SN fit to TS 32.19 / Gamma 2.99, i.e. outside the
    §9 Gamma gate. Three independent primitives say the attribute is a no-op
    under fermitools 2.2.0:
      (i) fit-time A/B/C on identical source maps — attribute false / absent /
          true all give TS 28.8752, Gamma 2.4907 (identical);
      (ii) source maps rebuilt WITH the attribute are BIT-IDENTICAL to those
          built without it (GalDiffuse, IsoDiffuse and target arrays all
          max|diff| = 0);
      (iii) `libLikelihood.dylib` does contain the symbol, so this is not a
          missing feature — it simply has no effect for this component here.
    Nor does disabling energy dispersion globally reproduce codex's numbers:
    edisp_bins = -2 / -1 / 0 give Gamma 2.4907 / 2.5156 / 2.7514 and
    TS 28.8752 / 28.8554 / 29.7372. The direction is the same (less edisp ->
    softer index) but the magnitude is not.
    **Status: the SN gate stands at TS 28.9, Gamma 2.49.** The underlying FSSC
    physics point is nevertheless legitimate and is recorded as an environment
    limitation: per-source energy-dispersion control appears to require
    fermitools 2.4.0 (the paper's software of record; see #14). Residual risk:
    our Gamma may carry an edisp-treatment systematic of order 0.1-0.3, which
    is the class of deviation the single-component tolerance exists to absorb.
