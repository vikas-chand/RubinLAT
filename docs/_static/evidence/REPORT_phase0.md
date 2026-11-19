VERDICT: CLAIM CONFIRMED; gates SN=FAIL GRB=PASS EMPTY=PASS

# Phase 0: isotropic energy dispersion — 2026-10-23

## Primitive evidence

FSSC specifies “setting apply_edisp=false in the spectrum element”. [Authoritative guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Pass8_edisp_usage.html). The installed package is Fermitools 2.2.0, conda build `py39h5f0296b_0`, Python 3.9, in `/Users/salim/anaconda3/envs/threeML`.

The empirical test loads the **same cached `SN2017egm_W2_r5` srcmaps, livetime cube and exposure map**, with `BinnedConfig(edisp_bins=-2)`, into two sequential BinnedAnalysis objects. No fit is performed. The first reads the original `model.xml`; the second differs only by moving the isotropic flag from `<source>` to `<spectrum>` (XML serialization whitespace also changes). All parameters, including isotropic normalization 1, remain identical. The installed C++ library reports `getSource('IsoDiffuse').use_edisp()` = **True → False**. The C++ accessor is shipped at `/Users/salim/anaconda3/envs/threeML/include/fermitools/Likelihood/Source.h:105`: `bool use_edisp() const { return m_useEdisp; }`. Predicted counts below come from the C++ `modelCountsSpectrum`, declared in `Likelihood/BinnedLikelihood.h:561`.

**The `<spectrum>` element is read; the attribute on `<source>` fails to disable isotropic edisp.** This is an installed-library behavioral test, not an inference from Python wrapper text. No local C++ parser implementation was found; the empirical route establishes its behavior.

Reproducer: `verify_iso_edisp.py`; artifacts: `primitive.log`, `primitive_spectrum.xml`, `iso_counts_primitive.json`, `iso_counts_primitive.csv` (all beside this report).

| Energy [MeV] | `<source>` false (edisp ON) | `<spectrum>` false (edisp OFF) | Δ counts | Δ % |
|---|---:|---:|---:|---:|
| 100–133.352 | 442.209112 | 421.641622 | -20.5674901 | -4.651078 |
| 133.352–177.828 | 422.487696 | 426.107638 | +3.6199424 | +0.856816 |
| 177.828–237.137 | 363.237172 | 369.596348 | +6.35917618 | +1.750695 |
| 237.137–316.228 | 291.227592 | 301.30126 | +10.0736682 | +3.459036 |
| 316.228–421.697 | 226.024699 | 235.667751 | +9.64305219 | +4.266371 |
| 421.697–562.341 | 171.141117 | 178.985332 | +7.84421502 | +4.583478 |
| 562.341–749.894 | 124.665027 | 130.193095 | +5.52806875 | +4.434338 |
| 749.894–1000 | 88.8365433 | 92.9102067 | +4.07366338 | +4.585572 |
| 1000–1333.52 | 62.5337572 | 66.166058 | +3.63230084 | +5.808544 |
| 1333.52–1778.28 | 42.3096363 | 44.9454463 | +2.63581001 | +6.229810 |
| 1778.28–2371.37 | 28.7226876 | 30.3329478 | +1.6102602 | +5.606231 |
| 2371.37–3162.28 | 20.377835 | 21.4312122 | +1.05337724 | +5.169230 |
| 3162.28–4216.97 | 14.3874431 | 14.9691185 | +0.581675399 | +4.042938 |
| 4216.97–5623.41 | 10.3095966 | 10.6021898 | +0.292593226 | +2.838067 |
| 5623.41–7498.94 | 7.67511606 | 7.84424373 | +0.16912767 | +2.203585 |
| 7498.94–10000 | 5.6685847 | 5.77747126 | +0.10888656 | +1.920877 |
| 10000–13335.2 | 4.04244232 | 4.11725276 | +0.0748104365 | +1.850625 |
| 13335.2–17782.8 | 2.8168717 | 2.86680259 | +0.0499308899 | +1.772565 |
| 17782.8–23713.7 | 1.93127295 | 1.96902024 | +0.0377472934 | +1.954529 |
| 23713.7–31622.8 | 1.31481995 | 1.33952408 | +0.0247041251 | +1.878898 |
| 31622.8–42169.7 | 0.903512491 | 0.921698179 | +0.0181856884 | +2.012777 |
| 42169.7–56234.1 | 0.621066312 | 0.63592985 | +0.0148635379 | +2.393229 |
| 56234.1–74989.4 | 0.411226577 | 0.422785813 | +0.0115592362 | +2.810917 |
| 74989.4–100000 | 0.261532806 | 0.269172257 | +0.00763945081 | +2.921030 |
| **Total** | **2334.116359100** | **2371.014126919** | **+36.897767819** | **+1.580802** |

## Minimal code diff

The XML-writer scan covered `engine/`, `code/`, Python/shell writers and XML templates. Only `engine/prep.py::_iso_block` had the misplaced attribute. `engine/fgl_xml.py` emits catalog-source spectra and has no `apply_edisp`; the vendored unbinned model writer has no misplaced flag. Only the flag placement and the three regression drivers' output constants changed. Profiles, thresholds and the Γ interval [1.7, 2.6] are unchanged.

```diff
diff --git a/engine/prep.py b/engine/prep.py
index 3e1639d..58b899e 100644
--- a/engine/prep.py
+++ b/engine/prep.py
@@ -84,8 +84,8 @@ def _iso_block(norm: float | None = None):
     no leverage to fit, and a free iso norm bound-sticks — codex run-2)."""
     free = "1" if norm is None else "0"
     val = 1.0 if norm is None else norm
-    return f"""  <source name="IsoDiffuse" type="DiffuseSource" apply_edisp="false">
-    <spectrum file="{ISO_SOURCE}" type="FileFunction">
+    return f"""  <source name="IsoDiffuse" type="DiffuseSource">
+    <spectrum file="{ISO_SOURCE}" type="FileFunction" apply_edisp="false">
       <parameter free="{free}" max="100" min="0.01" name="Normalization" scale="1.0" value="{val}"/>
     </spectrum>
     <spatialModel type="ConstantValue">
diff --git a/engine/regress_emptyfield.py b/engine/regress_emptyfield.py
index 849c484..02a8951 100644
--- a/engine/regress_emptyfield.py
+++ b/engine/regress_emptyfield.py
@@ -37,8 +37,8 @@ NAME = "EMPTYFIELD2"
 RA, DEC = 354.0, -11.75
 DAY_MET = 454809600.0           # 2015-06-01 00:00:00 UTC (quiet survey epoch)
 FETCH = FETCH / (NAME + "_day")
-WD = RUNS / (NAME + "_r5")
-WD_INJ = RUNS / (NAME + "_r5_inj")
+WD = RUNS / (NAME + "_r6_isoedisp")
+WD_INJ = RUNS / (NAME + "_r6_isoedisp_inj")
 
 SIM_XML = """<source_library title="injection">
   <source name="INJECTED" flux="{flux_m2}">
diff --git a/engine/regress_grb090902b.py b/engine/regress_grb090902b.py
index fa368a8..7ad2376 100644
--- a/engine/regress_grb090902b.py
+++ b/engine/regress_grb090902b.py
@@ -26,7 +26,7 @@ RA, DEC = 264.95, 27.33
 T0_MET = mjd_to_met(Time("2009-09-02T11:05:08.31", scale="utc").mjd)
 XRT_RA, XRT_DEC = 264.93904, 27.32397    # Swift-XRT Enhanced (2" error)
 FETCH = FETCH / "GRB090902B_fresh"
-WD = RUNS / "GRB090902B_r5"   # clean rerun dir (audit run 3)
+WD = RUNS / "GRB090902B_r6_isoedisp"   # clean rerun dir (isotropic edisp fix)
 
 
 def main():
diff --git a/engine/regress_sn2017egm.py b/engine/regress_sn2017egm.py
index 21739d7..24a3b4a 100644
--- a/engine/regress_sn2017egm.py
+++ b/engine/regress_sn2017egm.py
@@ -32,8 +32,8 @@ RA, DEC = 154.773, 46.453          # SN optical position (Table 1); MJDs are UTC
 MET1, MET2 = mjd_to_met(57939.0), mjd_to_met(58051.0)
 T0_MET = mjd_to_met(57896.0)
 FETCH = FETCH / "SN2017egm_W2_v2"  # 5-s-complete refetch
-WD = RUNS / "SN2017egm_W2_r5"          # gated: CLI profile
-WD_PAPER = RUNS / "SN2017egm_W2_r5_paper"  # informational
+WD = RUNS / "SN2017egm_W2_r6_isoedisp"          # gated: CLI profile
+WD_PAPER = RUNS / "SN2017egm_W2_r6_isoedisp_paper"  # informational
 
 
 def one_run(wd, overrides, label):
```

## r5 versus r6

Values/errors are read from each archived report's `likelihood.fit_quality.free_params`; XML supplies normalization scales and fixed parameters. N0 is the target differential normalization at 1000 MeV. Diffuse norms are dimensionless; catalog norms are factors multiplying J1008.1+4706's `5.105115e-16` and J1015.0+4926's `6.17624e-12` ph cm⁻² s⁻¹ MeV⁻¹ at their respective catalog pivots. Every free nuisance is included. A null UL for a detection means the unchanged driver did not calculate one.

### SN CLI profile

| Metric | r5 | r6_isoedisp |
|---|---:|---:|
| TS | 28.8748194 | 32.1915763 |
| Γ ± error | 2.48835455 ± 0.339271873 | 2.98879868 ± 0.385647377 |
| Target N0 ± error [ph cm⁻² s⁻¹ MeV⁻¹ at 1 GeV] | 8.21236173e-13 ± 2.31305887e-13 | 6.50328471e-13 ± 2.98200125e-13 |
| Galactic norm | 0.407819424 ± 0.340889675 | 0.883490672 ± 0.414823546 |
| Isotropic norm | 1.55345442 ± 0.231025445 | 1.19102235 ± 0.276759958 |
| J1008.1+4706 norm / catalog value | 3.85782764 ± 3.38480177 | 3.69099036 ± 3.29031084 |
| J1015.0+4926 norm / catalog value | 1 (fixed) | 1 (fixed) |
| Fit status | 0 | 0 |
| Nuisances at bound / bad errors | [] / [] | [] / [] |
| Covariance available | True | True |
| 95% UL [ph cm⁻² s⁻¹, 0.1–100 GeV] | n/a | n/a |
| UL status | n/a (detection) | n/a (detection) |
| Target predicted counts | 110.704672 | 187.631796 |
| Gate verdict | PASS | FAIL |

### SN paper-recipe crosscheck (informational)

| Metric | r5 | r6_isoedisp |
|---|---:|---:|
| TS | 30.0467594 | 33.0691771 |
| Γ ± error | 2.67946493 ± 0.328152634 | 2.98833674 ± 0.351628611 |
| Target N0 ± error [ph cm⁻² s⁻¹ MeV⁻¹ at 1 GeV] | 7.91210256e-13 ± 2.50107021e-13 | 6.56431267e-13 ± 2.87979057e-13 |
| Galactic norm | 0.89 (fixed) | 0.89 (fixed) |
| Isotropic norm | 1.25134442 ± 0.0379681772 | 1.20903906 ± 0.0374437512 |
| J1008.1+4706 norm / catalog value | 1 (fixed) | 1 (fixed) |
| J1015.0+4926 norm / catalog value | 0.763408338 ± 0.0668731006 | 0.7616544 ± 0.0668606898 |
| Fit status | 0 | 0 |
| Nuisances at bound / bad errors | [] / [] | [] / [] |
| Covariance available | True | True |
| 95% UL [ph cm⁻² s⁻¹, 0.1–100 GeV] | n/a | n/a |
| UL status | n/a (detection) | n/a (detection) |
| Target predicted counts | 140.278922 | 189.248434 |
| Gate verdict | not separately gated (informational) | not separately gated (informational) |

### GRB 090902B

| Metric | r5 | r6_isoedisp |
|---|---:|---:|
| TS | 3279.78528 | 3279.78528 |
| Γ ± error | 1.89886926 ± 0.0461401799 | 1.89886926 ± 0.0461401799 |
| Target N0 ± error [ph cm⁻² s⁻¹ MeV⁻¹ at 1 GeV] | 7.00799389e-09 ± 4.77497555e-10 | 7.00799389e-09 ± 4.77497555e-10 |
| Galactic norm | 1 (fixed) | 1 (fixed) |
| Isotropic norm | 1 (fixed) | 1 (fixed) |
| J1008.1+4706 norm / catalog value | absent from model | absent from model |
| J1015.0+4926 norm / catalog value | absent from model | absent from model |
| Fit status | 0 | 0 |
| Nuisances at bound / bad errors | [] / [] | [] / [] |
| Covariance available | True | True |
| 95% UL [ph cm⁻² s⁻¹, 0.1–100 GeV] | n/a | n/a |
| UL status | n/a (detection) | n/a (detection) |
| Target predicted counts | 335.797132 | 335.797132 |
| Gate verdict | PASS | PASS |

### Empty field

| Metric | r5 | r6_isoedisp |
|---|---:|---:|
| TS | -1.03095203e-07 | -1.03095203e-07 |
| Γ ± error | 2 ± 0 (fixed) | 2 ± 0 (fixed) |
| Target N0 ± error [ph cm⁻² s⁻¹ MeV⁻¹ at 1 GeV] | 1.62955197e-18 ± 6.30900616e-15 | 1.62955197e-18 ± 6.30900616e-15 |
| Galactic norm | 1 (fixed) | 1 (fixed) |
| Isotropic norm | 1 (fixed) | 1 (fixed) |
| J1008.1+4706 norm / catalog value | absent from model | absent from model |
| J1015.0+4926 norm / catalog value | absent from model | absent from model |
| Fit status | 0 | 0 |
| Nuisances at bound / bad errors | [] / [] | [] / [] |
| Covariance available | True | True |
| 95% UL [ph cm⁻² s⁻¹, 0.1–100 GeV] | 9.05936874e-07 | 9.05936874e-07 |
| UL status | ok | ok |
| Target predicted counts | 9.48093307e-06 | 9.48093307e-06 |
| Gate verdict | PASS | PASS |

### Empty field + injection

| Metric | r5 | r6_isoedisp |
|---|---:|---:|
| TS | 62.8635324 | 62.8635324 |
| Γ ± error | 2.14424198 ± 0.319287683 | 2.14424198 ± 0.319287683 |
| Target N0 ± error [ph cm⁻² s⁻¹ MeV⁻¹ at 1 GeV] | 2.45129116e-10 ± 1.13164936e-10 | 2.45129116e-10 ± 1.13164936e-10 |
| Galactic norm | 1 (fixed) | 1 (fixed) |
| Isotropic norm | 1 (fixed) | 1 (fixed) |
| J1008.1+4706 norm / catalog value | absent from model | absent from model |
| J1015.0+4926 norm / catalog value | absent from model | absent from model |
| Fit status | 0 | 0 |
| Nuisances at bound / bad errors | [] / [] | [] / [] |
| Covariance available | True | True |
| 95% UL [ph cm⁻² s⁻¹, 0.1–100 GeV] | n/a | n/a |
| UL status | n/a (detection) | n/a (detection) |
| Target predicted counts | 11.4434821 | 11.4434821 |
| Gate verdict | included in EMPTY gate | included in EMPTY gate |

- r5: GRB refined–XRT separation = 0.00397911925 deg (threshold ≤0.1 deg); injected events analyzed = 11; injection TS = 62.8635324 (threshold ≥25).
- r6: GRB refined–XRT separation = 0.00397911925 deg (threshold ≤0.1 deg); injected events analyzed = 11; injection TS = 62.8635324 (threshold ≥25).

## Fitted isotropic predicted counts

Reloaded each run's own `model_fitted.xml` and its own products without refitting. These differences include the fitted normalization response; the primitive table above isolates the flag at identical parameters. XML writes fitted values to about 10 significant digits.

| SN model | r5 counts | r6 counts | Δ counts | Δ % |
|---|---:|---:|---:|---:|
| CLI | 3625.943377172 | 2823.930814955 | -802.012562217 | -22.118728 |
| Paper recipe | 2920.783488593 | 2866.648684144 | -54.134804449 | -1.853434 |

Per-energy-bin fitted counts are in `iso_counts_fitted.csv` and `iso_counts_fitted_paper.csv`.

## New run directories

- `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r6_isoedisp`
- `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r6_isoedisp_paper`
- `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_r6_isoedisp`
- `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/EMPTYFIELD2_r6_isoedisp`
- `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/EMPTYFIELD2_r6_isoedisp_inj`

## Execution and preservation

Base HEAD: `d13b1107b58371e7c3f6183cebbd9e677caf8501`. Started with all five r6 directories absent. Rebuilt every preparation product from the existing cached SSC fetches, then ran SN CLI → SN paper recipe → GRB → empty field/injection, serially. The primitive count test completed before the first regression; fitted-count extraction ran only after all regressions. No concurrent Fermitools analysis was launched by this job. Regression exit codes were SN=1, GRB=0, EMPTY=0; the SN exit records the scientific gate failure (`execution_status.json`).

```bash
cd /Users/salim/Desktop/Projects/RubinLAT
source /Users/salim/anaconda3/etc/profile.d/conda.sh
conda activate /Users/salim/anaconda3/envs/threeML
# Primitive test before the engine patch:
python -u audits/orcus_pipeline_2026-10-23/verify_iso_edisp.py
# After applying phase0.patch, on absent r6 output directories:
python -u engine/regress_sn2017egm.py  # expected exit 1 if SN gate fails
python -u engine/regress_grb090902b.py
python -u engine/regress_emptyfield.py
python -u audits/orcus_pipeline_2026-10-23/verify_iso_edisp.py --fitted
python audits/orcus_pipeline_2026-10-23/summarize_phase0.py
```

Logs: `regress_sn2017egm_r6_isoedisp.log`, `regress_grb090902b_r6_isoedisp.log`, `regress_emptyfield_r6_isoedisp.log`, `fitted_counts.log`. Engine hashes were recorded before the clean runs in `engine_sha256.json`; r5 and protected-file hashes are in `baseline_sha256.json`. The final hash checks are recorded in `preservation_check.json`: all 440 baseline files (including r5, `.gitignore` and `profiles.py`) are unchanged, with no r5 files added or missing; all 13 engine-file hashes match the pre-run snapshot. The free/frozen isotropic XML checks and `git diff --check` also passed. No commit, process kill, or `.env` access was performed. `.gitignore` was not edited by this job.

## Interpretation and surprises

The historical no-op conclusion in `audits/M1b_engine/run4/KNOWN_LIMITS.md:214–242` and `audits/M1b_engine/edisp_attribute_investigation.json` is refuted for this installed version. A source-element toggle cannot establish whether the spectrum-element control works. The archived records are retained unchanged; this report supersedes that conclusion. `AUDIT_PROTOCOL.md` itself contains no `apply_edisp`/no-op claim.

The SN CLI gate fails **only the Γ condition**: TS remains inside [20,40], the optimizer returns 0, covariance is available, and there are no nuisance-bound or error-quality flags. Γ moves from 2.488354550 ± 0.339271873 to 2.988798680 ± 0.385647377; TS moves from 28.874819395 to 32.191576311. This reproduces the earlier codex r4 numerical finding (`audits/M1b_engine/run4/codex_findings.md:10074`). The Galactic norm shifts from 0.407819424 to 0.883490672, and the isotropic norm from 1.553454421 to 1.191022349. The correction therefore does not restore the SN Γ gate; its disposition remains with the PI.

The GRB, empty-field and injected-field **entire report JSON objects are identical to r5**, including fit diagnostics, UL and localization results (`preservation_check.json`). These unbinned gates remain PASS. The paper-recipe SN run is informational: it reports Γ = 2.988336739 ± 0.351628611 and TS = 33.069177118, with status 0; it has no independent gate.

Every HDU data array in the freshly rebuilt SN CLI `gtmktime.fits`, `ltcube.fits`, `ccube.fits`, `bexpmap.fits` and `srcmaps.fits` is exactly equal to r5 (`sn_product_array_comparison.json`). Source-map equality does **not** imply equality of dispersed model counts: the flag is honored during likelihood count evaluation. The generated model's only attribute differences are the flag removal and insertion (`model_attribute_diff.json`).

Both r5 and r6 logs contain the same `Drm_Cache::update Measured counts < 0` warning for fixed source J1036.2+5701 in energy bin 23, at approximately −6.4e−16 counts. It predates this change and is recorded here without modifying the model.

