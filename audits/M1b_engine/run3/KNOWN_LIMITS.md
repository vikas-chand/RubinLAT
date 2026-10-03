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

16. **GRB-channel diffuse treatment (run-3 change):** Gal and iso norms
    frozen at nominal 1.0 (PROFILE_GRB_R3). Rationale: a ~1300 s window has
    no statistical leverage on diffuse norms; leaving them free drove the
    iso norm into its 0.01 lower bound (run-2 finding). This DIFFERS from
    the validated stage2 σ_sys chain (which fit them free); the 090902B
    regression re-passing under frozen norms (same TS to <1%) is the
    consistency evidence. Freezing at nominal is the gtburst short-window
    convention.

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
