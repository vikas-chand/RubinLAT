# Codex pre-launch review of the phase-3 brief (read only)

You are an adversarial reviewer. Do NOT build anything, edit no file and use no network.

Review /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md. Another
codex session will build from it in the worktree
/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline.

Check it against:
- the spec /Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md (R5, the
  2026-10-25 rulings block at the end, §3, §4.6, §4.7, D9, D52–D56);
- the worktree code under engine/ (ledger.py, supervisor.py, orcus.py, fetch.py, pipeline_stages.py,
  pipeline_config.py, products.py, autofix.py).

The PI's decisions are final:
- R5 follow-up first;
- D52–D56 at the spec defaults;
- the T0-from-trigger-notice fix is approved;
- the localization ranking and the ±1 s match are not approved;
- data come from the FSSC only.

Find what would make the builder:
- build the wrong thing;
- break science conventions, the 309 live ledger rows, or safety (secrets, network, autofix reaching
  protected files);
- or fail. This includes design conflicts with the actual code, such as plan_window, failure_category for an SSL
  hostname mismatch, how fetch writes ph_list/ft2, and the autofix allow-list.

Output a list. Each item has:
- a severity: BLOCKER, MAJOR or MINOR;
- the brief section;
- the problem;
- evidence as file:line with a short quote;
- the exact replacement text for the brief.

No padding. Say nothing about points that are right.
