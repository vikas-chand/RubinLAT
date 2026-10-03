# RubinLAT code/data split verification — 2026-10-02

Baseline: `e4c7135`, the run-5 engine snapshot. This audit verifies the uncommitted path split against the existing run-5 artifacts; it does not retrospectively audit the scientific methodology of that commit.

Repository: `/Users/salim/Desktop/Projects/RubinLAT`. Evidence and scratch drivers: `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002`. New GRB run: `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/`.

No engine/code edits and no commit. All Python commands used `/Users/salim/anaconda3/envs/threeML/bin/python` with bytecode writes disabled. Default checks unset `RUBINLAT_DATA`, `RUBINLAT_CONDA_PREFIX`, and `RUBINLAT_FGL`. The GRB driver ran once from an absent output directory, with one fermitools executable at a time. The full SN regression was not run.

## Check results

|Check|PASS/FAIL|Evidence|
|---|---|---|
|1. Diff/default resource equivalence|PASS|Reviewed all 26 added / 18 removed tracked lines in 9 engine files, plus all of new engine/paths.py. Old data paths and new paths are the same filesystem objects via data -> RubinLAT_data. Fermi prefix is unchanged. Catalog/package are separate copies with identical bytes (details below).|
|1. Remaining absolute paths|PASS|Executable Python filesystem literal inventory: only code/vendor/lat_loc/localize_validated.py:26, /opt/anaconda/envs/fermi (pre-existing fallback). No remaining hard-coded absolute filesystem paths in engine/.|
|2. fermi_env equivalence|PASS|All 11 keys equal for literal new fermi_env(), old default, and old explicit threeML prefix, in independent subprocesses; fermi_env_bare.json. Also checked identical explicit run-local PFILES in fermi_env.json.|
|3. Vendored package bytes|PASS|7/7 files identical, no extras/missing files, excluding __pycache__. posterior.npz SHA256=2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5|
|3. Calibration function results|PASS|6 input cases; all 36 scalar outputs (sigma_sys and r90_corrected median/p16/p84) have equal float.hex() values. Includes GRB090902B run-5 covariates.|
|4. SN2017egm model-only check|PASS|RA=154.773, Dec=46.453; 120 4FGL sources; diff -u exits 0. Both XML SHA256=b58d3e8839d352006ecf577880df11469f242dc3fdf45616e1ce44bf646c7c3c.|
|5. Fresh GRB090902B rerun|PASS|Entire gate.json AND rubinlat_report/report.json AND report.md byte-identical to run-5. TS=3279.785282101896; d_refined_xrt_deg=0.003979119251521602; sigma_sys_deg=0.036810219287872314; r90_total_deg=0.08854360456745133.|
|5. Refined position / free parameters|PASS|best_ra=264.93874453232763; best_dec=27.31999954904288. Every refined/fit_quality field exact; complete gate below.|
|5. FITS scientific arrays|PASS|All data blocks in every HDU of all 9 FITS outputs are byte-identical. File-header differences are recorded and explained below; whole-file FITS byte identity is not claimed.|
|6. Environment overrides|PASS|Independent subprocesses print overridden DATA/FETCH/RUNS/FGL_CATALOG, CONDA_PREFIX/FERMI_DIR, and FGL_CATALOG; imported prep values agree. overrides.json.|
|7. Clone readiness inventory|PASS|Short list below; no fixes made. Version pins exist, but onboarding/data bootstrap/platform support have gaps.|
|Protected inputs and code|PASS|162 file hashes unchanged, 1339 pre-existing run entries unchanged in size/mtime/mode. Engine diff identical before/after; profiles.py identical to e4c7135.|

## Runtime

```json
{
  "executable": "/Users/salim/anaconda3/envs/threeML/bin/python",
  "prefix": "/Users/salim/anaconda3/envs/threeML",
  "python": "3.9.20 | packaged by conda-forge | (main, Sep 30 2024, 17:51:21) \n[Clang 17.0.6 ]",
  "numpy": "1.26.4",
  "astropy": "6.0.1",
  "overrides": {
    "RUBINLAT_DATA": null,
    "RUBINLAT_CONDA_PREFIX": null,
    "RUBINLAT_FGL": null
  },
  "conda": [
    {
      "name": "fermitools",
      "version": "2.2.0",
      "build": "py39h5f0296b_0",
      "subdir": "osx-64"
    },
    {
      "name": "fermitools-data",
      "version": "0.18",
      "build": "0",
      "subdir": "noarch"
    }
  ]
}
```

## 1. Every changed line and resolved resources

Path aliases used in the review: `R=/Users/salim/Desktop/Projects/RubinLAT`, `D=R/RubinLAT_data`, `P=/Users/salim/anaconda3/envs/threeML`, `L=/Users/salim/Desktop/Projects/LAT_Localization_Systematics`, `V=R/code/vendor/lat_loc`. These are notation only; the verification used absolute paths.

|Changed file / new lines|Old → new expression|Review|
|---|---|---|
|engine/diffuse_sensitivity.py:14,17|ENGINE.parent / data / runs / GRB090902B_r3 → RUNS / GRB090902B_r3|Added RUNS import supplies the same directory.|
|engine/fetch.py:159–160|/Users/salim/Desktop/Projects/RubinLAT/data/fetch/{a.name} → FETCH / a.name|Added FETCH import; for the target names in this repository, identical resolved destination. Explicit nonempty --dest still uses Path(a.dest).|
|engine/prep.py:28 (replaces old lines 28,31)|P/share/fermitools → FERMI_DIR as FERMI; L/data/gll_psc_v35.fit → FGL_CATALOG|Same Fermi directory and derived diffuse files. Catalog is a byte-identical separate file, not samefile().|
|engine/regress_emptyfield.py:29,39–41|R/data/fetch/(NAME+_day), R/data/runs/(NAME+_r5), R/data/runs/(NAME+_r5_inj) → FETCH/RUNS equivalents|Import only supplies roots; module-local FETCH assignment evaluates imported root before rebinding. All target directories identical.|
|engine/regress_grb090902b.py:18,28–29|R/data/fetch/GRB090902B_fresh; R/data/runs/GRB090902B_r5 → FETCH/RUNS equivalents|Same inputs and default WD; no regression/gate code changed. Scratch driver alone changes WD.|
|engine/regress_sn2017egm.py:24,34–36|R/data/fetch/SN2017egm_W2_v2; R/data/runs/SN2017egm_W2_r5{,_paper} → FETCH/RUNS equivalents|Same directories; no numerical or profile change.|
|engine/rubinlat_run.py:36|DATA = ENGINE.parent / data → from paths import DATA|Same data directory through compatibility symlink.|
|engine/rubinlat_search.py:34,41–43|fermi_env prefix default P → None, resolved through paths.CONDA_PREFIX; Path(conda_prefix)/share/fermitools → conda_prefix/share/fermitools|New import and Path conversion preserve default and explicit nonempty prefix. Public type annotation broadens; environment values are compared independently below.|
|engine/rubinlat_search.py:536–537|sys.path.insert(0, L) → import VENDOR; sys.path.insert(0,str(VENDOR))|Import roots are different directories by design. Resolved lat_sigma_sys packages have identical file inventory and bytes.|
|engine/search_at2026wki.py:23,35–36|R/data/fetch/NAME; R/data/runs/NAME → FETCH/RUNS equivalents|Same existing AT2026wki directories. No time-window expression changed.|
|engine/paths.py:all (new file)|Previously distributed literals → REPO, DATA, FETCH, RUNS, CONDA_PREFIX, FERMI_DIR, FGL_CATALOG, VENDOR|Module docstring/comments describe paths; os/sys/Path imports support environment/default evaluation. REPO derives from __file__; DATA defaults to D; prefix defaults to sys.prefix=P; catalog to D/catalogs; VENDOR=V. No analysis parameters, downloads, or filesystem writes. Full file included below.|

The general API edge cases are outside the tested default contract: an absolute a.name in fetch now follows pathlib join semantics, and an explicit empty conda_prefix now falls back to CONDA_PREFIX. Normal target names and the specified defaults are equivalent. No claim is made about unsupported/path-like source names or empty prefixes.

The following table is generated from actual Path.resolve(), exists(), and samefile() checks. The catalog and vendored package do **not** resolve to the same physical file/directory; their content equivalence is the relevant check for this intentional copy.

|Use|Old absolute path|New absolute path|Evidence|
|---|---|---|---|
|rubinlat_run DATA; fetch FETCH root; paths.py DATA/FETCH/RUNS|`/Users/salim/Desktop/Projects/RubinLAT/data`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data`|
|root fetch|`/Users/salim/Desktop/Projects/RubinLAT/data/fetch`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch`|
|root runs|`/Users/salim/Desktop/Projects/RubinLAT/data/runs`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs`|
|diffuse_sensitivity.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r3`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_r3`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_r3`|
|regress_emptyfield.py|`/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD2_day`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/EMPTYFIELD2_day`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/EMPTYFIELD2_day`|
|regress_emptyfield.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r5`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/EMPTYFIELD2_r5`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/EMPTYFIELD2_r5`|
|regress_emptyfield.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD2_r5_inj`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/EMPTYFIELD2_r5_inj`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/EMPTYFIELD2_r5_inj`|
|regress_grb090902b.py|`/Users/salim/Desktop/Projects/RubinLAT/data/fetch/GRB090902B_fresh`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh`|
|regress_grb090902b.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_r5`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_r5`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_r5`|
|regress_sn2017egm.py|`/Users/salim/Desktop/Projects/RubinLAT/data/fetch/SN2017egm_W2_v2`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/SN2017egm_W2_v2`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/SN2017egm_W2_v2`|
|regress_sn2017egm.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r5`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r5`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r5`|
|regress_sn2017egm.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2_r5_paper`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r5_paper`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r5_paper`|
|search_at2026wki.py|`/Users/salim/Desktop/Projects/RubinLAT/data/fetch/AT2026wki`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/AT2026wki`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/AT2026wki`|
|search_at2026wki.py|`/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/AT2026wki`|samefile=True; both resolve to `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/AT2026wki`|
|fermi_env CONDA_PREFIX|`/Users/salim/anaconda3/envs/threeML`|`/Users/salim/anaconda3/envs/threeML`|samefile=True; both resolve to `/Users/salim/anaconda3/envs/threeML`|
|prep FERMI and fermi_env fd|`/Users/salim/anaconda3/envs/threeML/share/fermitools`|`/Users/salim/anaconda3/envs/threeML/share/fermitools`|samefile=True; both resolve to `/Users/salim/anaconda3/envs/threeML/share/fermitools`|
|prep FGL_CATALOG|`/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit`|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit`|Separate existing copies; matching SHA256 `e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6`|
|sigma_sys_region import root|`/Users/salim/Desktop/Projects/LAT_Localization_Systematics`|`/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc`|Separate existing directories; relevant package inventory/bytes match below|
|sigma_sys_region package|`/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys`|`/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/lat_sigma_sys`|Separate existing directories; relevant package inventory/bytes match below|

All added imports are covered by the corresponding root row; assigning module-local FETCH from imported FETCH does not change paths. Unchanged child paths (diffuse templates, CALDB, syspfiles, refdata) follow the same Fermi root.

Remaining executable hard-coded absolute filesystem path: `code/vendor/lat_loc/localize_validated.py:26` → `/opt/anaconda/envs/fermi`. It is a fallback beneath `FERMI_DIR` / ordinary `CONDA_PREFIX`, unchanged by this split and not used by this GRB driver. `engine/` has none. The AST scan excluded comments/docstrings. Leading-slash API endpoints in connector.py and slash separators in identity/manifests/tests are not filesystem paths. Non-Python engine/code files were also searched; fermitools-relative refdata/caldb paths were excluded as requested.

## 2. fermi_env key-by-key comparison

Three fresh subprocesses started with the same inherited environment: the new function with no arguments; the old function extracted verbatim from e4c7135 with its default prefix; and that old function with explicit conda_prefix="/Users/salim/anaconda3/envs/threeML". For these literal no-argument calls, TMPDIR was set to the allowed scratch directory `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/bare_env_tmp` so default rl_pfiles writes stayed inside the authorized area. No RUBINLAT_* override was set. This does not change prefix selection. An additional comparison used the same explicit scratch pfiles_dir for all three functions. Separate processes avoid PATH being prepended twice by sequential calls.

|Key|New = old default = old explicit|Equal|
|---|---|---|
|CALDB|`/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb`|True|
|CALDBALIAS|`/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits`|True|
|CALDBCONFIG|`/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config`|True|
|CALDBROOT|`/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb`|True|
|EXTFILESSYS|`/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi`|True|
|FERMI_DIR|`/Users/salim/anaconda3/envs/threeML/share/fermitools`|True|
|FERMI_INST_DIR|`/Users/salim/anaconda3/envs/threeML/share/fermitools`|True|
|INST_DIR|`/Users/salim/anaconda3/envs/threeML/share/fermitools`|True|
|PATH|`/Users/salim/anaconda3/envs/threeML/bin:/opt/homebrew/lib/node_modules/@openai/codex/node_modules/@openai/codex-darwin-arm64/vendor/aarch64-apple-darwin/codex-path:/Users/salim/.local/bin:/Users/salim/.local/bin:/Users/salim/.local/bin:/opt/homebrew/bin:/opt/homebrew/sbin:/usr/local/bin:/System/Cryptexes/App/usr/bin:/usr/bin:/bin:/usr/sbin:/sbin:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/local/bin:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/bin:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/appleinternal/bin:/pkg/env/global/bin:/opt/X11/bin:/Library/Apple/usr/bin:/Users/salim/.codex/tmp/arg0/codex-arg0kLjcbS:/opt/homebrew/lib/node_modules/@openai/codex/node_modules/@openai/codex-darwin-arm64/vendor/aarch64-apple-darwin/codex-path:/Users/salim/.local/bin:/Users/salim/anaconda3/bin:/Users/salim/anaconda3/condabin`|True|
|PFILES|`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/bare_env_tmp/rl_pfiles;/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles`|True|
|TIMING_DIR|`/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem`|True|

## 3. Vendored lat_sigma_sys

Compared complete relative-file inventories and SHA256 values below, excluding __pycache__. Both imports report version 0.2.0; original and vendored copies were loaded in separate processes at these actual locations: 
```json
{
  "original": "/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/__init__.py",
  "vendored": "/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/lat_sigma_sys/__init__.py"
}
```

|Relative file|Bytes (each)|SHA256 (both)|
|---|---|---|
|README.md|747|`e71f35333dce1304f40e6d843669e2cbfaaba8ae4087980ca7c8cb6ef9129ee6`|
|__init__.py|782|`63d9fcf88017d0e7f664f9b475dc52229eb9434f65f01586943cc5aa7f5b0576`|
|cli.py|1668|`1ae8ccb0208e20771ccefd5a838c6b3da782f997147b3239a240702b6e5153a7`|
|core.py|3127|`80536ed667532a93deba21396c8fced25f85d1bb9bf91a0f8a6f1addbe07e0b3`|
|data/__init__.py|1|`01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`|
|data/posterior.npz|1613390|`2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5`|
|data/posterior_enhanced_v0.1.npz|1644801|`16dc650d62984d38ae83b40fae07c66ecc2fe93f56c11b0306e6aefa2ef6dc01`|

Input ordering is (theta_off_deg, N_phot, Emax_GeV, gamma), followed by r90_stat_deg. Run-5 theta/index/r90 come from its report.json; N_phot=316 and Emax=39.88158203125 GeV are recovered read-only from run-5 srcprob.fits using exactly P>0.90 (they are not the triplet photon count/energy). Each result tuple is (median, p16, p84). Decimal values below are full round-trip precision; float.hex() comparisons are saved in sigma_outputs.json.

|Case / inputs / R90_stat|sigma_sys (both copies)|r90_corrected (both copies)|Exact|
|---|---|---|---|
|GRB090902B_run5 / [50.27490672207855, 316, 39.88158203125, -1.8988692643237854] / 0.040000000317318006|[0.036810219287872314, 0.02724793739616871, 0.04990668326616287]|[0.08854360456745133, 0.07084567068804683, 0.11432406416929292]|True|
|reference / [45, 10, 1, -2] / 0.1|[0.056055475026369095, 0.0513620562851429, 0.06613482058048249]|[0.15643030631105767, 0.14882445721040996, 0.1736149766096961]|True|
|sparse_soft / [65, 3, 0.2, -2.8] / 0.5|[0.10931041836738586, 0.06299759447574615, 0.1864436185359955]|[0.5522916875559835, 0.5179541723800613, 0.6403759421577219]|True|
|on_axis_bright / [0, 1000, 100, -1.5] / 0.02|[0.02411588281393051, 0.011468292213976383, 0.051225545406341555]|[0.05548202909943332, 0.03171245706012337, 0.11173283657982756]|True|
|off_axis / [85, 10, 0.5, -2.5] / 1.0|[0.06304877251386642, 0.03897218406200409, 0.10230296105146408]|[1.009111605197534, 1.0034911438772232, 1.0238150377346253]|True|
|hard / [30, 100, 10, -1.8] / 0.05|[0.03829576261341572, 0.027869919314980507, 0.052594138830900194]|[0.09619658732572813, 0.07795501845970373, 0.12344456771006843]|True|

## 4. SN catalog/model-building check

Executed only the actual AST statements at engine/prep.py:230–240, from blocks initialization through _write_xml, using prep_sn defaults and the same PROFILE_SN_R3 gal_norm/free_radius/free_sources consumed by regress_sn2017egm.one_run. RA=154.773, Dec=46.453 were extracted from that regression source. No prep tool, fit, or full SN regression ran. One fresh subprocess imported default FGL_CATALOG; the other set RUBINLAT_FGL to the original catalog.

```json
{
  "new": {
    "catalog": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit",
    "catalog_sha256": "e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6",
    "xml": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/sn_new/model.xml",
    "xml_sha256": "b58d3e8839d352006ecf577880df11469f242dc3fdf45616e1ce44bf646c7c3c",
    "ra": 154.773,
    "dec": 46.453,
    "n4fgl": 120,
    "shape_counts": {
      "PowerLaw": 75,
      "LogParabola": 44,
      "PLSuperExpCutoff4": 1
    },
    "source_lines": [
      230,
      240
    ]
  },
  "old": {
    "catalog": "/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit",
    "catalog_sha256": "e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6",
    "xml": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/sn_old/model.xml",
    "xml_sha256": "b58d3e8839d352006ecf577880df11469f242dc3fdf45616e1ce44bf646c7c3c",
    "ra": 154.773,
    "dec": 46.453,
    "n4fgl": 120,
    "shape_counts": {
      "PowerLaw": 75,
      "LogParabola": 44,
      "PLSuperExpCutoff4": 1
    },
    "source_lines": [
      230,
      240
    ]
  },
  "diff_exit_code": 0
}
```

The XML contains 120 catalog sources (75 PowerLaw, 44 LogParabola, 1 PLSuperExpCutoff4), plus the target and two diffuse sources. diff -u produced no output and returned 0. Both catalog SHA256 values equal the brief’s expected value.

## 5. Fresh GRB run and exact results

The scratch driver below imports the unchanged regression, overrides only WD, and calls its original main(). Thus prep_grb -> run_search -> write_report -> gate uses the same source, input FETCH directory, options, covariate extraction, TS-map refinement, and quality criteria. Existing products were not copied as analysis intermediates. The original FETCH ph_list.txt is consumed unchanged; its relative entry data/fetch/GRB090902B_fresh/ph_0000.fits resolves from the repository working directory through the existing compatibility symlink.

```python
"""Original regression entry point with only its working directory changed."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'engine'))
import regress_grb090902b as regression
from paths import RUNS

regression.WD = RUNS / 'GRB090902B_splitcheck'
assert not regression.WD.exists(), 'Refuse to reuse an existing run directory'
print('splitcheck WD:', regression.WD, flush=True)
regression.main()
```

Complete gate.json below is identical in bytes to run-5, not merely within a tolerance. This includes every refined field, both free-parameter values/errors/bounds, convergence, and covariance flags.

```json
{
  "gate": "PASS",
  "ts": 3279.785282101896,
  "ts_threshold": 1000.0,
  "fit_status": 0,
  "d_refined_xrt_deg": 0.003979119251521602,
  "pos_threshold_deg": 0.1,
  "refined": {
    "best_ra": 264.93874453232763,
    "best_dec": 27.31999954904288,
    "ts_max": 3280.220947265625,
    "r90_stat_deg": 0.040000000317318006,
    "r68_stat_deg": 0.0282842713462052,
    "map_half_width_deg": 0.5,
    "r90_at_map_edge": false,
    "offset_from_seed_deg": 0.014142135673094745
  },
  "fit_quality": {
    "ret_code": 0,
    "free_params": [
      {
        "source": "GRB090902B",
        "param": "Prefactor",
        "value": 7007.993889029016,
        "error": 477.4975553262191,
        "min": 1e-06,
        "max": 1000000.0,
        "at_bound": false,
        "error_ok": true
      },
      {
        "source": "GRB090902B",
        "param": "Index",
        "value": -1.8988692643237854,
        "error": 0.04614017992266977,
        "min": -5.0,
        "max": -1.0,
        "at_bound": false,
        "error_ok": true
      }
    ],
    "nuisance_at_bound": [],
    "bad_errors": [],
    "covariance_available": true,
    "bound_tol_rel": 0.01
  },
  "sigma_sys_deg": 0.036810219287872314,
  "r90_total_deg": 0.08854360456745133,
  "source": "fresh_ssc_fetch"
}
```

|Artifact relative to each run directory|Old SHA256|New SHA256|Byte equal|
|---|---|---|---|
|gate.json|4b85df5ebe3381ac76a996b4855bee6b30b79f99351553a1989fb093edfbf346|4b85df5ebe3381ac76a996b4855bee6b30b79f99351553a1989fb093edfbf346|True|
|rubinlat_report/report.json|50c8a1cdfeaa38a95c107deba99ddc7e22c19b6ac109fab4ddef90fd579e2cac|50c8a1cdfeaa38a95c107deba99ddc7e22c19b6ac109fab4ddef90fd579e2cac|True|
|rubinlat_report/report.md|219389ea62ec6d3596effa2b3b825d418f46d4b4a9dc0b9d89073b1ebc5989b2|219389ea62ec6d3596effa2b3b825d418f46d4b4a9dc0b9d89073b1ebc5989b2|True|
|model.xml|4f96c6223796650a40f93b44cac610f43f70146e54425e677e6d9d2563298ae8|4f96c6223796650a40f93b44cac610f43f70146e54425e677e6d9d2563298ae8|True|
|model_nogrb.xml|79390f759010e121666d4d965324306953d78951c5727e339a47a3f0540419ff|79390f759010e121666d4d965324306953d78951c5727e339a47a3f0540419ff|True|
|model_fitted.xml|5dc59a18daa78c8d534d394c2eb46a5dc1b3f21e916713d92b8d021377779559|5dc59a18daa78c8d534d394c2eb46a5dc1b3f21e916713d92b8d021377779559|True|
|prep_meta.json|3b20c2cb7d9a5f49233bf2093e8fbbaa66a3e78dbaeaeb71aa85e07cdc677e09|e13552ce192de54c129063c7ff2493e65c813cabc3e0bba69b94929a441e0a47|False|
|diffrsp.fits|318e0200f8a74a0d204013ad36fd43f9e956550a6ee0309be75555a765460be4|eb7a92f563d59e5165cd82ded14e32b605d5577e625dae3fc3896641e6237000|False|
|expmap.fits|700f8de2554d6946ff7d09912c1c7b418a84582eedec02a9cdb947fc5a52f72c|66f492204802e600767573c7814903832a933ab45596d16c2c90f30efa9de852|False|
|ft1.fits|0a647e890f1d65c2b70897005a6aec7441155a8d075502aef701242d3fd9f8b4|20c528b83a52c23591d2ff8d4aec85c731b8c6a9f94d325fe3044ae83fd04b19|False|
|ft2.fits|cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445|cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445|True|
|gtmktime.fits|0a647e890f1d65c2b70897005a6aec7441155a8d075502aef701242d3fd9f8b4|20c528b83a52c23591d2ff8d4aec85c731b8c6a9f94d325fe3044ae83fd04b19|False|
|ltcube.fits|d5070c74e16093f207fbe53ab69ea12de33173e66274b9910d9827158cd451a1|b1d2cb6bcf0c4dcfdcc75542b2b43f0279cb2443716bff993375f88a24ce2753|False|
|selected.fits|d317b5d2a5487eaad9d2dd34b1e484c8684be13f2d60bbb98f651e62ee6087fa|00a3ddf6044817917e64ac1d34d1aac6563f86eb71ac6033e74effaea5579f29|False|
|srcprob.fits|7a99ad506ec42fb46c2de747eebc3600a1bdbad670e1122718c6233e94f3ea14|6ad473b4416e854a13dfdd3c03c897d3e5ef347ec5c6ca6af4270c1d7b73c43c|False|
|tsmap_nogrb.fits|e1a53f950c56793f5da8c6929ab960e28163ba2cdc06598ae95bc72c42b0edee|17701dfd47eb0702d99f59a532c5a9bb89207fe22b8fe9b88b5625b4b096fd43|False|

Every FITS HDU data block is byte-identical. Exact card diffs and per-HDU data hashes are in output_comparison.json. Every differing header card was classified: DATE is the file creation time; CHECKSUM changes with the header; DATASUM values are identical and only their update-time comments differ; HISTORY differs only by the old run path replaced with the new one, including line wrapping. There are no other header differences. prep_meta.json differs only in wd. These are provenance changes, not numerical result changes.

|FITS file|HDUs|Every data block byte equal|Differing header keys|
|---|---|---|---|
|diffrsp.fits|3|True|CHECKSUM, DATASUM, DATE, HISTORY|
|expmap.fits|3|True|CHECKSUM, DATASUM, DATE|
|ft1.fits|3|True|CHECKSUM, DATASUM, DATE, HISTORY|
|ft2.fits|2|True|None|
|gtmktime.fits|3|True|CHECKSUM, DATASUM, DATE, HISTORY|
|ltcube.fits|5|True|CHECKSUM, DATASUM, DATE|
|selected.fits|3|True|CHECKSUM, DATASUM, DATE|
|srcprob.fits|3|True|CHECKSUM, DATASUM, DATE, HISTORY|
|tsmap_nogrb.fits|1|True|CHECKSUM, DATASUM, DATE|

Relevant immutable input hashes (identical before and after):

|Input|SHA256|
|---|---|
|/Users/salim/Desktop/Projects/RubinLAT/engine/profiles.py|ceff7f89e1f2fd99d1b880d531bd08df7fdd2915963576b5058e51247b401be9|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh/fetch_manifest.json|d0f46809f8da7833c1448fb7685613c4089d08056b47e7fbc50efc4fd7b9a075|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh/ft2.fits|cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh/ph_0000.fits|1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh/ph_list.txt|8da1354b7ba91eadfb4905e162586518c003aa5f72c0174b8c737d6e23d8d41f|

The run emitted only the same astropy WCS FITSFixedWarning seen in run-5 (datfix derives MJD-OBS/MJD-END from DATE-OBS/DATE-END). No network/IERS/leap-second failure was observed, and no download setting or fallback was changed.

## 6. Environment overrides

Each variable was set alone in a fresh threeML subprocess that printed Path.resolve() for the roots and prep module’s imported constants. The deliberately distinct scratch targets need not exist for this import/print-only test. No science analysis ran against them.

```json
{
  "RUBINLAT_DATA": {
    "value": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data",
    "resolved": {
      "DATA": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data",
      "FETCH": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data/fetch",
      "RUNS": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data/runs",
      "CONDA_PREFIX": "/Users/salim/anaconda3/envs/threeML",
      "FERMI_DIR": "/Users/salim/anaconda3/envs/threeML/share/fermitools",
      "FGL_CATALOG": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data/catalogs/gll_psc_v35.fit",
      "VENDOR": "/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc",
      "prep_FERMI": "/Users/salim/anaconda3/envs/threeML/share/fermitools",
      "prep_FGL_CATALOG": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data/catalogs/gll_psc_v35.fit"
    }
  },
  "RUBINLAT_CONDA_PREFIX": {
    "value": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_conda",
    "resolved": {
      "DATA": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data",
      "FETCH": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch",
      "RUNS": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs",
      "CONDA_PREFIX": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_conda",
      "FERMI_DIR": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_conda/share/fermitools",
      "FGL_CATALOG": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit",
      "VENDOR": "/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc",
      "prep_FERMI": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_conda/share/fermitools",
      "prep_FGL_CATALOG": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit"
    }
  },
  "RUBINLAT_FGL": {
    "value": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_catalog.fit",
    "resolved": {
      "DATA": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data",
      "FETCH": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch",
      "RUNS": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs",
      "CONDA_PREFIX": "/Users/salim/anaconda3/envs/threeML",
      "FERMI_DIR": "/Users/salim/anaconda3/envs/threeML/share/fermitools",
      "FGL_CATALOG": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_catalog.fit",
      "VENDOR": "/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc",
      "prep_FERMI": "/Users/salim/anaconda3/envs/threeML/share/fermitools",
      "prep_FGL_CATALOG": "/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_catalog.fit"
    }
  }
}
```

## 7. What a stranger cloning the repository still needs

- There is no top-level README or concise install/run/data-root bootstrap guide. The regression scripts require the correct interpreter and invocation context; this audit used the repository as CWD.

- Version pins **do exist** in env/threeML.conda-explicit.lock and env/pip-requirements.txt. The conda lock is osx-64, so it is not a portable Linux/native-arm environment recipe. The Dockerfile uses a Linux base with that macOS lock and copies code/ but not engine/; it is not a demonstrated container route for this engine. No container build was attempted.

- Ignored data are absent from a clone: fetch FT1/FT2, catalog, run-5 comparison artifacts, and the untracked data compatibility symlink. The catalog must be supplied at the default location or via RUBINLAT_FGL. Existing ph_list files can contain repo-relative data/... references, so changing RUBINLAT_DATA alone does not rewrite those lists.

- The independent vendored localize_validated.py retains a /opt/anaconda/envs/fermi fallback and its own FGL_CATALOG variable/default at code/vendor/data/gll_psc_v35.fit. That file is absent here; this vendored entry point is not centralized through engine/paths.py.

- Legacy demo products engine/demo_090902B/report.json and report.md remain tracked. They do not affect the tested engine, but a literal code-only-tree policy still needs to account for them.

## Commands and reproducibility

All command blocks use CWD `/Users/salim/Desktop/Projects/RubinLAT`. Scratch files were written using apply_patch. The commands below ran sequentially for all fermitools work; read-only inspection was occasionally batched. Audit scripts and their hashes follow, along with exact child commands and actual fermitools command lines.

```sh
# CWD for all commands: /Users/salim/Desktop/Projects/RubinLAT
# Scratch files were created/edited with apply_patch, not by changing engine/code.
mkdir RubinLAT_data/runs/splitcheck_audit_20261002
env -u RUBINLAT_DATA -u RUBINLAT_CONDA_PREFIX -u RUBINLAT_FGL PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -B RubinLAT_data/runs/splitcheck_audit_20261002/checks.py > RubinLAT_data/runs/splitcheck_audit_20261002/checks.log 2>&1
env -u RUBINLAT_DATA -u RUBINLAT_CONDA_PREFIX -u RUBINLAT_FGL PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -B -u RubinLAT_data/runs/splitcheck_audit_20261002/rerun_grb.py > RubinLAT_data/runs/splitcheck_audit_20261002/grb_rerun.log 2>&1
env -u RUBINLAT_DATA -u RUBINLAT_CONDA_PREFIX -u RUBINLAT_FGL PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -B RubinLAT_data/runs/splitcheck_audit_20261002/finalize.py > RubinLAT_data/runs/splitcheck_audit_20261002/finalize.log 2>&1
env -u RUBINLAT_DATA -u RUBINLAT_CONDA_PREFIX -u RUBINLAT_FGL PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -B RubinLAT_data/runs/splitcheck_audit_20261002/review_details.py > RubinLAT_data/runs/splitcheck_audit_20261002/review_details.log 2>&1
env -u RUBINLAT_DATA -u RUBINLAT_CONDA_PREFIX -u RUBINLAT_FGL PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -B RubinLAT_data/runs/splitcheck_audit_20261002/write_report.py
# Regenerated after report formatting/review; no science checks repeated.
env -u RUBINLAT_DATA -u RUBINLAT_CONDA_PREFIX -u RUBINLAT_FGL PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -B RubinLAT_data/runs/splitcheck_audit_20261002/write_report.py
```

Independent subprocess commands logged by the verification scripts (inherit the parent environment with RUBINLAT_* unset, except the explicitly shown override):

```sh
env /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py env new
env /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py env old_default
env /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py env old_explicit
env /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py sigma original
env /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py sigma vendored
env /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py xml /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/sn_new
env RUBINLAT_FGL=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py xml /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/sn_old
env PYTHONPATH=/Users/salim/Desktop/Projects/RubinLAT/engine RUBINLAT_DATA=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_data /Users/salim/anaconda3/envs/threeML/bin/python -B -c 'import json, paths, prep; print(json.dumps({k:str(getattr(paths,k).resolve()) for k in ['"'"'DATA'"'"','"'"'FETCH'"'"','"'"'RUNS'"'"','"'"'CONDA_PREFIX'"'"','"'"'FERMI_DIR'"'"','"'"'FGL_CATALOG'"'"','"'"'VENDOR'"'"']} | {'"'"'prep_FERMI'"'"':str(prep.FERMI.resolve()), '"'"'prep_FGL_CATALOG'"'"':str(prep.FGL_CATALOG.resolve())}))'
env PYTHONPATH=/Users/salim/Desktop/Projects/RubinLAT/engine RUBINLAT_CONDA_PREFIX=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_conda /Users/salim/anaconda3/envs/threeML/bin/python -B -c 'import json, paths, prep; print(json.dumps({k:str(getattr(paths,k).resolve()) for k in ['"'"'DATA'"'"','"'"'FETCH'"'"','"'"'RUNS'"'"','"'"'CONDA_PREFIX'"'"','"'"'FERMI_DIR'"'"','"'"'FGL_CATALOG'"'"','"'"'VENDOR'"'"']} | {'"'"'prep_FERMI'"'"':str(prep.FERMI.resolve()), '"'"'prep_FGL_CATALOG'"'"':str(prep.FGL_CATALOG.resolve())}))'
env PYTHONPATH=/Users/salim/Desktop/Projects/RubinLAT/engine RUBINLAT_FGL=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/override_catalog.fit /Users/salim/anaconda3/envs/threeML/bin/python -B -c 'import json, paths, prep; print(json.dumps({k:str(getattr(paths,k).resolve()) for k in ['"'"'DATA'"'"','"'"'FETCH'"'"','"'"'RUNS'"'"','"'"'CONDA_PREFIX'"'"','"'"'FERMI_DIR'"'"','"'"'FGL_CATALOG'"'"','"'"'VENDOR'"'"']} | {'"'"'prep_FERMI'"'"':str(prep.FERMI.resolve()), '"'"'prep_FGL_CATALOG'"'"':str(prep.FGL_CATALOG.resolve())}))'
env TMPDIR=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/bare_env_tmp /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py env bare_new
env TMPDIR=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/bare_env_tmp /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py env bare_old_default
env TMPDIR=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/bare_env_tmp /Users/salim/anaconda3/envs/threeML/bin/python -B /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py env bare_old_explicit
```

Additional subprocess commands executed within the scripts:

```sh
git show e4c7135:engine/rubinlat_search.py
git diff -- engine
diff -u /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/sn_old/model.xml /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/sn_new/model.xml
git show e4c7135:engine/profiles.py
```

Actual fermitools commands emitted by GtApp, in order (no parallel tool executions):

```sh
time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/fetch/GRB090902B_fresh/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/selected.fits ra=264.95 dec=27.33 rad=12.0 tmin=273582010.31 tmax=273583310.31 emin=100.0 emax=100000.0 zmin=0.0 zmax=105.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=yes evfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=105.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
time -p gtsrcprob evfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/srcprob.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/model_fitted.xml irfs="P8R3_SOURCE_V3" evtype="INDEF" srclist= chatter=2 clobber=yes debug=no gui=no mode="ql"
time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/GRB090902B_splitcheck/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=264.95 yref=27.33 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
```

Read-only discovery/review commands, including unsuccessful probes, are retained below. ps was denied by the sandbox; no escalation was requested. The named regression reports are under rubinlat_report/report.json (an initial probe for rubinlat_report.json did not exist). An unmatched top-level requirements* shell glob was followed by inspection of the actual tracked env/ files.

```sh
pwd && rg --files -g 'AGENTS.md' -g '!RubinLAT_data/**' -g '!data/**' -g '!*__pycache__*' /Users/salim/Desktop/Projects 2>/dev/null | head -80
git status --short && git diff --stat && git diff -- engine && git log --oneline -3
for p in /AGENTS.md /Users/AGENTS.md /Users/salim/AGENTS.md /Users/salim/Desktop/AGENTS.md /Users/salim/Desktop/Projects/AGENTS.md; do if [ -f "$p" ]; then cat "$p"; fi; done
rg --files --hidden -g 'AGENTS.md' -g '!RubinLAT_data/**' -g '!data/**' -g '!.git/**' .
cat engine/paths.py
cat engine/regress_grb090902b.py
cat engine/regress_sn2017egm.py
cat engine/prep.py
sed -n '1,120p' engine/rubinlat_search.py
sed -n '510,565p' engine/rubinlat_search.py
ls -la audits/split_2026-10-02
cat .gitignore
rg --files code engine -g '!__pycache__/**'
ls -ld data RubinLAT_data RubinLAT_data/runs
cat RubinLAT_data/runs/GRB090902B_r5/gate.json
rg -n 'theta_off|n_phot|emax|gamma|r90_stat|best_ra|best_dec|free' RubinLAT_data/runs/GRB090902B_r5/*.json
ps -axo pid,etime,command | rg 'gtselect|gtmktime|gtltcube|gtexp|gtbin|gtsrcmaps|gtlike|gtfindsrc|rubinlat|regress_'
sed -n '560,710p' engine/rubinlat_search.py
cat code/vendor/lat_loc/lat_sigma_sys/core.py
cat code/vendor/lat_loc/lat_sigma_sys/__init__.py
cat engine/profiles.py
cat RubinLAT_data/runs/GRB090902B_r5/rubinlat_report.json
cat RubinLAT_data/fetch/GRB090902B_fresh/ph_list.txt
rg -n --hidden '/Users/|/home/|/opt/|/tmp/|/usr/|/var/|/Volumes/|/private/|[A-Za-z]:\\\\' engine code -g '!*.npz' -g '!*.pyc'
rg --files --hidden -g '!RubinLAT_data/**' -g '!data/**' -g '!.git/**' -g '!audits/**' -g '!**/__pycache__/**' -g '!notes/**' -g '!docs/**' -g '!specs/**' . | head -100
ls -lh RubinLAT_data/runs/GRB090902B_r5
cat code/vendor/PROVENANCE.md
rg -n 'fermitools|astropy|numpy|install|conda|version' pyproject.toml setup.cfg setup.py requirements* environment* README* 2>/dev/null
sed -n '1,100p' code/vendor/lat_loc/localize_validated.py
cat env/DEV_ENV.txt env/Dockerfile env/pip-requirements.txt
head -35 env/threeML.conda-explicit.lock
cat RubinLAT_data/runs/GRB090902B_r5/rubinlat_report/report.json
sed -n '375,455p' engine/rubinlat_search.py
cat RubinLAT_data/runs/GRB090902B_r5/regress.log
ls -ld RubinLAT_data/runs/GRB090902B_splitcheck RubinLAT_data/runs/splitcheck_audit_20261002 2>/dev/null
sed -n '450,495p' engine/rubinlat_search.py
rg -n 'fermitools-|astropy-|numpy-|python-' env/threeML.conda-explicit.lock
rg -n 'subprocess|Popen|multiprocessing|parallel' engine/rubinlat_search.py engine/prep.py
sed -n '25,36p' engine/search_at2026wki.py
ls -ld /Users/salim/anaconda3/envs/threeML/bin/python
rg --files --hidden engine code -g '!*.py' -g '!*.pyc' -g '!*.npz' -g '!**/__pycache__/**'
tail -45 RubinLAT_data/runs/splitcheck_audit_20261002/checks.log
cat RubinLAT_data/runs/splitcheck_audit_20261002/child_stderr.log 2>/dev/null
cat RubinLAT_data/runs/splitcheck_audit_20261002/runtime.json RubinLAT_data/runs/splitcheck_audit_20261002/paths.json RubinLAT_data/runs/splitcheck_audit_20261002/fermi_env.json
cat RubinLAT_data/runs/splitcheck_audit_20261002/sn_xml.json
cat RubinLAT_data/runs/splitcheck_audit_20261002/overrides.json
cat RubinLAT_data/runs/splitcheck_audit_20261002/vendor_hashes.json
cat RubinLAT_data/runs/splitcheck_audit_20261002/sigma_inputs.json
cat RubinLAT_data/runs/splitcheck_audit_20261002/absolute_literals.json
head -30 RubinLAT_data/runs/splitcheck_audit_20261002/grb_rerun.log
git diff --numstat
rg -n ' / |path|prefix' code/rubinlat/identity.py code/rubinlat/manifests.py code/tests/test_manifests.py
sed -n '150,170p' engine/fetch.py
tail -12 RubinLAT_data/runs/splitcheck_audit_20261002/grb_rerun.log
git ls-files 'README*' 'env/*' '*requirements*' '*pyproject*' '*setup*' 'engine/demo*' '.gitignore'
git ls-files RubinLAT_data data
sed -n '1,95p' engine/fetch.py
sed -n '60,77p' code/rubinlat/identity.py
sed -n '30,40p' code/rubinlat/manifests.py
sed -n '10,18p' code/tests/test_manifests.py
tail -8 RubinLAT_data/runs/splitcheck_audit_20261002/grb_rerun.log
tail -20 RubinLAT_data/runs/splitcheck_audit_20261002/grb_rerun.log
ls -l RubinLAT_data/runs/GRB090902B_splitcheck/tsmap_nogrb.fits
tail -18 RubinLAT_data/runs/splitcheck_audit_20261002/grb_rerun.log
cat RubinLAT_data/runs/GRB090902B_splitcheck/gate.json
cat RubinLAT_data/runs/splitcheck_audit_20261002/finalize.log
cat RubinLAT_data/runs/splitcheck_audit_20261002/preservation.json
rg -n '^.*[+-](DATE|CHECKSUM|DATASUM|FILENAME|HISTORY|CREATOR|[A-Z])' RubinLAT_data/runs/splitcheck_audit_20261002/output_comparison.json
nl -ba engine/paths.py
nl -ba engine/rubinlat_search.py | sed -n '31,48p;530,541p'
nl -ba engine/regress_sn2017egm.py | sed -n '19,40p'
cat RubinLAT_data/runs/splitcheck_audit_20261002/fermi_env_bare.json
sed -n '1,116p' audits/split_2026-10-02/CODEX_REPORT.md
sed -n '265,330p' audits/split_2026-10-02/CODEX_REPORT.md
rg -n '^##|SAFE TO COMMIT|FAIL|False|None|Traceback' audits/split_2026-10-02/CODEX_REPORT.md
wc -l audits/split_2026-10-02/CODEX_REPORT.md
git status --short
git diff --check
tail -4 audits/split_2026-10-02/CODEX_REPORT.md
git diff --check
```

|Scratch script|SHA256|
|---|---|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/checks.py|3da6be7602b0cd89416a08752d6269c947326f34ebc829d16554d663693cc424|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/rerun_grb.py|9fedddcc20381840832a397ffbdfea3aacd8e163eb2b14f019e23226fbb86559|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/finalize.py|f627fabfc03d048ee93d9dfa14b522890f58b6e19dd57860837d742902e3559a|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/review_details.py|fc4cf04f09cf9a466f42ea64e39863fabc285661af3ab8631eec6f8c62e6555f|
|/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/splitcheck_audit_20261002/write_report.py|ce07965eb751585963d8db13d2a698891c03384739dc3c4d7b9366130dfe0d19|

## Edits and preservation

Codex engine/code edits: **none**; there is no repair diff. Only new scratch drivers/evidence, the new GRB output directory, and this report were written. The scratch helper was adjusted before use to permit the catalog-override subprocess, and later extended to test literal no-argument fermi_env calls; these adjustments never changed engine code or analysis options.

```json
{
  "equal": true,
  "differences": [],
  "hashes_compared": 162,
  "stat_entries_compared": 1339
}
```

The original uncommitted split diff below was captured before testing and compared byte-for-byte afterward. profiles.py was checked against both its pre-test hash and e4c7135. Pre-existing runs were checked by path/size/mtime/mode; the GRB run-5 contents, relevant fetched inputs, all engine/code files, and the original calibration package were additionally hashed. This is the input diff under review, **not** an edit made by this audit:

```diff
diff --git a/engine/diffuse_sensitivity.py b/engine/diffuse_sensitivity.py
index 73fc81d..62b2be4 100644
--- a/engine/diffuse_sensitivity.py
+++ b/engine/diffuse_sensitivity.py
@@ -11,9 +11,10 @@ from pathlib import Path
 
 ENGINE = Path(__file__).resolve().parent
 sys.path.insert(0, str(ENGINE))
+from paths import RUNS
 from rubinlat_search import fermi_env, _fit_with_status   # noqa: E402
 
-WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r3"
+WD = RUNS / "GRB090902B_r3"
 NAME = "GRB090902B"
 
 
diff --git a/engine/fetch.py b/engine/fetch.py
index 39627e3..efa9eef 100644
--- a/engine/fetch.py
+++ b/engine/fetch.py
@@ -156,7 +156,8 @@ if __name__ == "__main__":
     ap.add_argument("--dest", default=None)
     ap.add_argument("--url", default=None, help="poll an already-submitted query URL")
     a = ap.parse_args()
-    dest = Path(a.dest or f"/Users/salim/Desktop/Projects/RubinLAT/data/fetch/{a.name}")
+    from paths import FETCH
+    dest = Path(a.dest) if a.dest else FETCH / a.name
     if a.url:
         r = poll_download(a.name, a.url, dest)
     else:
diff --git a/engine/prep.py b/engine/prep.py
index b580318..3e1639d 100644
--- a/engine/prep.py
+++ b/engine/prep.py
@@ -25,10 +25,9 @@ import json
 import shutil
 from pathlib import Path
 
-FERMI = Path("/Users/salim/anaconda3/envs/threeML/share/fermitools")
+from paths import FERMI_DIR as FERMI, FGL_CATALOG
 GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
 ISO_SOURCE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
-FGL_CATALOG = Path("/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit")
 IRF = "P8R3_SOURCE_V3"   # SSC delivers SOURCE class; matching IRF
 
 
diff --git a/engine/regress_emptyfield.py b/engine/regress_emptyfield.py
index c0b214a..849c484 100644
--- a/engine/regress_emptyfield.py
+++ b/engine/regress_emptyfield.py
@@ -26,6 +26,7 @@ from astropy.io import fits
 
 ENGINE = Path(__file__).resolve().parent
 sys.path.insert(0, str(ENGINE))
+from paths import FETCH, RUNS
 
 from fetch import fetch
 from prep import prep_grb, run_gt, GAL_TEMPLATE, ISO_SOURCE  # noqa: F401
@@ -35,9 +36,9 @@ from rubinlat_search import (fermi_env, find_observable_t0, run_search,
 NAME = "EMPTYFIELD2"
 RA, DEC = 354.0, -11.75
 DAY_MET = 454809600.0           # 2015-06-01 00:00:00 UTC (quiet survey epoch)
-FETCH = ENGINE.parent / "data" / "fetch" / (NAME + "_day")
-WD = ENGINE.parent / "data" / "runs" / (NAME + "_r5")
-WD_INJ = ENGINE.parent / "data" / "runs" / (NAME + "_r5_inj")
+FETCH = FETCH / (NAME + "_day")
+WD = RUNS / (NAME + "_r5")
+WD_INJ = RUNS / (NAME + "_r5_inj")
 
 SIM_XML = """<source_library title="injection">
   <source name="INJECTED" flux="{flux_m2}">
diff --git a/engine/regress_grb090902b.py b/engine/regress_grb090902b.py
index f139b52..fa368a8 100644
--- a/engine/regress_grb090902b.py
+++ b/engine/regress_grb090902b.py
@@ -15,6 +15,7 @@ from pathlib import Path
 
 ENGINE = Path(__file__).resolve().parent
 sys.path.insert(0, str(ENGINE))
+from paths import FETCH, RUNS
 
 from astropy.time import Time
 from fetch import mjd_to_met
@@ -24,8 +25,8 @@ from rubinlat_search import fermi_env, run_search, write_report
 RA, DEC = 264.95, 27.33
 T0_MET = mjd_to_met(Time("2009-09-02T11:05:08.31", scale="utc").mjd)
 XRT_RA, XRT_DEC = 264.93904, 27.32397    # Swift-XRT Enhanced (2" error)
-FETCH = ENGINE.parent / "data" / "fetch" / "GRB090902B_fresh"
-WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r5"   # clean rerun dir (audit run 3)
+FETCH = FETCH / "GRB090902B_fresh"
+WD = RUNS / "GRB090902B_r5"   # clean rerun dir (audit run 3)
 
 
 def main():
diff --git a/engine/regress_sn2017egm.py b/engine/regress_sn2017egm.py
index f09a995..21739d7 100644
--- a/engine/regress_sn2017egm.py
+++ b/engine/regress_sn2017egm.py
@@ -21,6 +21,7 @@ from pathlib import Path
 
 ENGINE = Path(__file__).resolve().parent
 sys.path.insert(0, str(ENGINE))
+from paths import FETCH, RUNS
 
 from fetch import mjd_to_met
 from prep import prep_sn
@@ -30,9 +31,9 @@ from rubinlat_search import fermi_env, run_search, write_report
 RA, DEC = 154.773, 46.453          # SN optical position (Table 1); MJDs are UTC
 MET1, MET2 = mjd_to_met(57939.0), mjd_to_met(58051.0)
 T0_MET = mjd_to_met(57896.0)
-FETCH = ENGINE.parent / "data" / "fetch" / "SN2017egm_W2_v2"  # 5-s-complete refetch
-WD = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r5"          # gated: CLI profile
-WD_PAPER = ENGINE.parent / "data" / "runs" / "SN2017egm_W2_r5_paper"  # informational
+FETCH = FETCH / "SN2017egm_W2_v2"  # 5-s-complete refetch
+WD = RUNS / "SN2017egm_W2_r5"          # gated: CLI profile
+WD_PAPER = RUNS / "SN2017egm_W2_r5_paper"  # informational
 
 
 def one_run(wd, overrides, label):
diff --git a/engine/rubinlat_run.py b/engine/rubinlat_run.py
index 1819414..b2d8a0c 100644
--- a/engine/rubinlat_run.py
+++ b/engine/rubinlat_run.py
@@ -33,7 +33,7 @@ from prep import prep_grb, prep_sn
 from profiles import PROFILE_GRB_R3, PROFILE_SN_R3
 from rubinlat_search import fermi_env, run_search, write_report
 
-DATA = ENGINE.parent / "data"
+from paths import DATA
 LATENCY_S = 12 * 3600.0
 
 
diff --git a/engine/rubinlat_search.py b/engine/rubinlat_search.py
index 5bd8067..f844b87 100644
--- a/engine/rubinlat_search.py
+++ b/engine/rubinlat_search.py
@@ -31,14 +31,16 @@ import astropy.units as u
 
 # --- environment -------------------------------------------------------------
 
-def fermi_env(conda_prefix: str = "/Users/salim/anaconda3/envs/threeML",
+def fermi_env(conda_prefix: str | Path | None = None,
               pfiles_dir: str | Path | None = None) -> dict:
     """Set the fermitools env vars in-process (the activate script mis-set
     FERMI_DIR to base anaconda; we point everything at the threeML env).
     pfiles_dir: per-run PFILES directory for reproducibility — the shared
     /tmp default carries mutable state between runs (codex M1b run-2);
     gated regressions pass their run dir."""
-    fd = Path(conda_prefix) / "share" / "fermitools"
+    from paths import CONDA_PREFIX
+    conda_prefix = Path(conda_prefix) if conda_prefix else CONDA_PREFIX
+    fd = conda_prefix / "share" / "fermitools"
     caldb = fd / "data" / "caldb"
     pfiles = Path(pfiles_dir) if pfiles_dir else \
         Path(tempfile.gettempdir()) / "rl_pfiles"
@@ -531,7 +533,8 @@ def sigma_sys_region(theta_off: float, n_phot: float, emax_gev: float,
                      gamma: float, r90_stat: float | None):
     """Corrected region via the validated calibration (GRB-domain only)."""
     import sys
-    sys.path.insert(0, "/Users/salim/Desktop/Projects/LAT_Localization_Systematics")
+    from paths import VENDOR
+    sys.path.insert(0, str(VENDOR))
     import lat_sigma_sys as L
     ss = L.sigma_sys(theta_off, n_phot, emax_gev, gamma)  # (median, p16, p84)
     r90t = None
diff --git a/engine/search_at2026wki.py b/engine/search_at2026wki.py
index 5271752..e953272 100644
--- a/engine/search_at2026wki.py
+++ b/engine/search_at2026wki.py
@@ -20,6 +20,7 @@ from pathlib import Path
 
 ENGINE = Path(__file__).resolve().parent
 sys.path.insert(0, str(ENGINE))
+from paths import FETCH, RUNS
 
 from fetch import fetch, met_now, mjd_to_met, met_to_mjd
 from prep import prep_sn
@@ -31,8 +32,8 @@ RA, DEC = 295.28407, 60.82161          # 19:41:08.176 +60:49:17.78
 T0_DISC_MJD = 61250.242
 MET1 = mjd_to_met(T0_DISC_MJD - 2.0)   # 2 d pre-discovery: plausible burst epochs
 MET2 = met_now() - 12 * 3600.0         # public-data latency floor (leap-second-correct)
-FETCH = ENGINE.parent / "data" / "fetch" / NAME
-WD = ENGINE.parent / "data" / "runs" / NAME
+FETCH = FETCH / NAME
+WD = RUNS / NAME
 
 
 def main():
```

New untracked engine/paths.py, also unchanged during verification:

```python
"""rubinlat filesystem locations — the ONE place the engine learns where things live.

Code and run products are split (NITRATES-style): the git repo holds code only;
FT1/FT2 fetches, run directories and catalogs live under the data root, which
is never version-controlled. Override any location with an environment variable:

  RUBINLAT_DATA          data root               default: <repo>/RubinLAT_data
  RUBINLAT_CONDA_PREFIX  env holding fermitools  default: the running interpreter's prefix
  RUBINLAT_FGL           4FGL catalog (FITS)     default: $RUBINLAT_DATA/catalogs/gll_psc_v35.fit

Analysis parameters do NOT belong here — they live in profiles.py, whose hash
the audit MANIFEST pins. Moving data changes a path, never a result.
"""
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

DATA = Path(os.environ.get("RUBINLAT_DATA", REPO / "RubinLAT_data")).expanduser()
FETCH = DATA / "fetch"
RUNS = DATA / "runs"

# The engine must run under the fermitools interpreter (it imports GtApp and
# pyLikelihood), so that interpreter's prefix is the right default env.
CONDA_PREFIX = Path(os.environ.get("RUBINLAT_CONDA_PREFIX", sys.prefix)).expanduser()
FERMI_DIR = CONDA_PREFIX / "share" / "fermitools"

FGL_CATALOG = Path(os.environ.get(
    "RUBINLAT_FGL", DATA / "catalogs" / "gll_psc_v35.fit")).expanduser()

# Vendored copy of the validated localization calibration (lat_sigma_sys),
# byte-identical to the LAT_Localization_Systematics source at the split.
VENDOR = REPO / "code" / "vendor" / "lat_loc"
```

Verdict: SAFE TO COMMIT
