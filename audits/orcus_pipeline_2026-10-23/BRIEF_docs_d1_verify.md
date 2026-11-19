# Brief: independent verification of the RubinLAT documentation (D1, 2026-11-05)

You are checking documentation that another codex session wrote. Every statement must be true of the code and the
stored records.
- **Worktree:** W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline` (branch
  orcus-pipeline at 2026263, plus the uncommitted docs). Read-only git use only.
- **Read:** `BRIEF_docs_d1.md` with its four addenda (audit folder
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/`), and `W/docs/BUILD_REPORT.md`.
- **Scope:** `W/README.md`, `LICENSE`, `CHANGELOG.md`, `TESTING.md`, `W/docs/**`, `.github/workflows/*`,
  `.readthedocs.yaml` and `assets/`.

## Check
1. **Commands and settings.** Every command, CLI option, default, environment variable, file path and config
   constant that the docs mention must exist with that meaning in the code. Check against the parsers and modules
   yourself; do not trust the generated reference.
2. **Science statements.** Every statement about methods, thresholds, recipes, QC flags, UL method, TS-map
   estimator, scheduling (P3 rule) and revisions must match the code and the PI rulings in
   `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`. List each mismatch with
   file:line on both sides.
3. **Numbers and figures.** Sample at least 60 numbers and 30 figures. Each must trace to the named stored source;
   recompute the figure sha256s against `figures_manifest.json`. Check that provenance labels (replay, test or
   scratch, live) are correct, and that no replay is presented as live.
4. **Not-yet-built items.** Round 14, V-P4b-01, V-P4b-02, the trigger and PS maps, and validation gaps (MEDIUM and
   LONG are NOT_VALIDATED; no trial calibration) must be stated honestly wherever relevant.
5. **Build.** Run `/Users/salim/anaconda3/bin/python3 -m sphinx -W --keep-going -b html docs <your scratch>/html` and
   check every link resolves. Re-execute nothing that needs Fermitools.
6. **Workflow.** The GitHub workflow must not need secrets, data or Fermitools, or must be disabled with a stated
   reason.

## Limits
- Write only under `W/RubinLAT_data/test_tmp_phase3/docs_d1_verify/`.
- No network, no git writes, no Fermitools, never the live root `W/RubinLAT_data/` (a live daemon runs there).
- At most 4 processes.

## Output
`docs_d1_verify/VERIFY_D1.md` (first line `VERDICT: CONFIRMED | CONFIRMED_WITH_FINDINGS | REFUTED`), with findings
ranked by severity, and `findings.json`.
