# Validation

## Tests at the P4b baseline

The P4b builder reported **825 passed, 0 failed, 0 errors, 0 skipped**, dated **2026-11-05 UTC**, in each of four sequential full runs. The independent verifier ran the 825-test selection under stricter restrictions: **585 passed, 240 skipped, 0 failed, 0 errors**. Its skips cover disposable Git fixtures, loopback HTTPS cases and a high-process test. These are different evidence scopes.

D1 does not rerun the full engine suite on the memory-tight machine. It builds Sphinx with warnings as errors, executes the stored-data notebook, checks gallery files and links, and runs the narrow data-free CI selection. Exact D1 results are in the {download}`build report <_static/BUILD_REPORT.md>`. See {download}`testing instructions <_static/TESTING.md>`.

## Scientific regression targets

| Target | Corrected phase-0 evidence | Interpretation |
|---|---|---|
| GRB 090902B | PASS; TS=3279.7852821019; flux=6.1749322682×10⁻⁵ ph cm⁻² s⁻¹ | Legacy short-window regression; not a calibration of all SHORT durations. |
| SN 2017egm | FAIL; TS=32.1915763111; Γ=2.9887986802 | The fixed reference Γ gate [1.7,2.6] fails after the isotropic energy-dispersion correction. |
| Empty field | PASS; UL95=9.0593687401×10⁻⁷ ph cm⁻² s⁻¹ | Legacy Bayesian UL and injection check; not the R5 zero-count estimator. |

The older r3 SN gate passed. The phase-0 corrected result supersedes that numerical conclusion. The {download}`phase-0 report <_static/evidence/REPORT_phase0.md>` records the discrepancy; [recipe limits](guides/recipes.md) explain its current scope.

## Stored-product checks

The independent P4b verification found consistent revisions on 56 event/product/map pages and no changes to 15,663 checked scientific numeric occurrences per site. It confirmed V-P4-01 fixed. It retained V-P4b-01 (available R5 horizon omitted from headers) and V-P4b-02 (scratch fixture missing from the index).

The P3 real check supplies one eligible flux-bin map and one quiet cumulative map. SN 2017egm's older map retains its seed mismatch. MEDIUM/LONG reference validation, trial calibration and an adopted localization systematic remain incomplete. A passing software suite does not close these scientific limits.
