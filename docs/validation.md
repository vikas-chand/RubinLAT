# Validation and known limits

RubinLAT has software tests, stored-product checks and scientific reference comparisons. These answer different questions. Passing software tests establishes neither a counterpart detection nor the validity of every analysis recipe.

## Scientific reference comparisons

The corrected reference results are shown below. Values are rounded for readability; the linked result records retain full precision.

| Target | Result | Interpretation |
|---|---|---|
| GRB 090902B | **PASS**; TS≈3279.79; photon flux≈6.1749×10⁻⁵ ph cm⁻² s⁻¹. | A short-window reference check, not a calibration of all SHORT durations. |
| SN 2017egm | **FAIL**; TS≈32.19; Γ≈2.99. | The required Γ interval **[1.7,2.6]** fails after correcting isotropic energy dispersion. |
| Empty field | **PASS**; 95% upper limit≈9.0594×10⁻⁷ ph cm⁻² s⁻¹. | A Bayesian upper-limit and injection check; it does not validate the checkpoint analysis's zero-count estimator. |

Result records: {download}`GRB 090902B <_static/evidence/GRB090902B_r6_isoedisp/rubinlat_report/report.json>`, {download}`SN 2017egm <_static/evidence/SN2017egm_W2_r6_isoedisp/rubinlat_report/report.json>` and {download}`empty field <_static/evidence/EMPTYFIELD2_r6_isoedisp/rubinlat_report/report.json>`.

An earlier SN result passed before the isotropic energy-dispersion correction. The corrected failure supersedes that conclusion; the reference interval has not been relaxed. The {download}`energy-dispersion comparison <_static/evidence/REPORT_phase0.md>` explains the discrepancy.

MEDIUM has no reference reproduction with its fixed nuisance parameters. LONG's reference reproduction failed. Both retain **`NOT_VALIDATED`** labels. A stored product marked `built` describes product construction, not reference validation. See [Analysis recipes and validation limits](guides/recipes.md).

## Software test results

The recorded full-suite results from **5 November 2026 UTC** are:

| Test scope | Passed | Skipped | Failed | Errors |
|---|---:|---:|---:|---:|
| Complete selection, in each of four sequential runs | 825 | 0 | 0 | 0 |
| Same 825-test selection under stricter execution restrictions | 585 | 240 | 0 | 0 |

The restricted run skipped disposable Git fixtures, loopback HTTPS cases and a high-process test. Its 585 passing tests do not establish that the skipped cases passed. The {download}`testing instructions <_static/TESTING.md>` describe how to run the tests; the {download}`recorded suite counts <_static/source/RubinLAT_data/test_tmp_phase3/p4b/suite_summary.json>` retain the complete-run results.

The recorded documentation build used warnings-as-errors, checked local files and links, executed the stored-data notebook and ran a narrow data-free test selection. It did not rerun the complete engine suite. See the retained {download}`build report <_static/BUILD_REPORT.md>` for its scope. A build made from the public source checkout cannot reproduce checks that require the omitted gallery data.

## Product consistency and remaining limits

Two presentation limitations remain: page headers omit the full available checkpoint-data horizon, and an exported demonstration is missing from the index. [Provenance and revisions](guides/provenance.md) explains how to read the corresponding records.

The real-data position examples cover **one eligible flux-bin map** and **one quiet cumulative map**. The older SN 2017egm position map retains its seed mismatch. These examples do not establish broader map calibration.

**Trials calibration and localization systematics remain unresolved.** Fit quality, TS values and contour levels must be interpreted within those limits. See [Quality flags](guides/quality.md) and [Position](products/position.md) before using a result scientifically.
