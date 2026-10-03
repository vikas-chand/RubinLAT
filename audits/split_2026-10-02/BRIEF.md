# Codex brief: verify the RubinLAT code/data split (paths only, no result may change)

PI, 2026-10-02: chose a "full NITRATES-style split now" (code in git, run products outside it, data root via env var).
Claude orchestrates; you do the work. Repo root: /Users/salim/Desktop/Projects/RubinLAT

## State you start from
- `git log`: one commit, e4c7135 = the engine exactly as it produced the run-5 gates (2026-07-31). Not codex-audited.
- Uncommitted working tree = the split:
  - NEW `engine/paths.py`: DATA (env RUBINLAT_DATA, default <repo>/RubinLAT_data), FETCH, RUNS,
    CONDA_PREFIX (env RUBINLAT_CONDA_PREFIX, default sys.prefix), FERMI_DIR, FGL_CATALOG (env RUBINLAT_FGL),
    VENDOR (code/vendor/lat_loc).
  - 9 engine files rewired to import from paths (see `git diff`): five hard-coded /Users/salim paths removed;
    `ENGINE.parent / "data" / {runs,fetch}` -> RUNS/FETCH; fermi_env default prefix; lat_sigma_sys now imported
    from the vendored copy instead of /Users/salim/Desktop/Projects/LAT_Localization_Systematics.
  - Filesystem: `data/` renamed to `RubinLAT_data/` (git-ignored); compat symlink `data -> RubinLAT_data` (git-ignored,
    keeps absolute paths quoted in old audit files resolving); 4FGL copied to RubinLAT_data/catalogs/gll_psc_v35.fit
    (sha256 e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6, identical to the source file).
- Interpreter for everything: /Users/salim/anaconda3/envs/threeML/bin/python (fermitools 2.2.0).

## Claim under test
The split changes paths only. Every result must be bit-identical to run-5.

## Do
1. **Diff review.** For every changed line, show the old path and the new path resolve to the same file/dir
   (with defaults, no env vars set). List any remaining hard-coded absolute paths in engine/ and code/
   (ignore comments/docstrings and fermitools-internal paths such as `fd / "data" / "caldb"`).
2. **fermi_env equivalence.** Under the threeML interpreter, the env dict from `fermi_env()` (new default) must equal
   the one the old default `conda_prefix="/Users/salim/anaconda3/envs/threeML"` produced. Compare key by key.
3. **Vendored lat_sigma_sys.** Confirm byte-identical to /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys
   (ignore __pycache__). Then import each copy in a separate process and compare `sigma_sys()` and `r90_corrected()`
   outputs on at least 5 inputs, including the 090902B covariates from the run-5 report. Must be identical.
4. **4FGL path.** prep.py uses FGL_CATALOG at about line 237 (SN/binned model building). Run only that model-building
   step for SN 2017egm (position in engine/regress_sn2017egm.py) twice into scratch dirs: once with the new
   FGL_CATALOG, once with the old LAT_Localization_Systematics path (e.g. RUBINLAT_FGL=<old path>). Diff the XML.
   Do NOT run the full SN regression.
5. **End-to-end GRB rerun.** Rerun GRB 090902B with the post-split code into a NEW directory
   RubinLAT_data/runs/GRB090902B_splitcheck/: same inputs and steps as engine/regress_grb090902b.py
   (FETCH dir GRB090902B_fresh; prep_grb -> run_search -> gate), only WD changed. Use a scratch driver; do not edit the
   regress script. Compare with RubinLAT_data/runs/GRB090902B_r5/gate.json at full precision:
   ts=3279.785282101896, d_refined_xrt_deg=0.003979119251521602, sigma_sys_deg=0.036810219287872314,
   r90_total_deg=0.08854360456745133, refined best_ra/best_dec, fit_quality free params. Expect exact equality;
   if anything differs, find out why before reporting.
6. **Env overrides.** Show RUBINLAT_DATA, RUBINLAT_CONDA_PREFIX and RUBINLAT_FGL each take effect (print the resolved
   paths in a subprocess with the variable set).
7. **Missing pieces.** Say what a stranger cloning this repo would still trip on (e.g. no README, no env setup,
   pinned versions), as a short list. Do not fix these.

## Rules
- Do not commit. Do not touch any existing run dir (`*_r5*`, `*_r3*`, etc.), `audits/` (except your report), or the
  LAT_Localization_Systematics project.
- You may fix a defect in engine/paths.py or in the 26 rewired lines if a check above fails. Every edit must appear in
  the report as a diff with the reason. Do not change any analysis parameter or profiles.py.
- Write only under RubinLAT_data/runs/GRB090902B_splitcheck/, other new scratch dirs under RubinLAT_data/runs/splitcheck_*,
  and the report.
- Other codex jobs run on this machine: run one fermitools process at a time.
- If a step needs the network (e.g. an astropy leap-second/IERS download) and fails, report it; don't work around it.

## Report
Write audits/split_2026-10-02/CODEX_REPORT.md:
- A table: check | PASS/FAIL | evidence (numbers to full precision, file paths, sha256 where relevant).
- The exact commands you ran.
- Any edits (diffs and reasons).
- The step-7 list.
- Verdict: SAFE TO COMMIT or NOT, in one line.
