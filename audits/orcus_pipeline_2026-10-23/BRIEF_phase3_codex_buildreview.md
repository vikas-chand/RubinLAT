# Codex read-only review of the phase-3 build

You are a fresh, adversarial reviewer. Another session built this code. Do NOT edit any file. Use no network and
no Fermitools. Never point RUBINLAT_DATA at /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data.

Review the phase-3 R5 build in /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline:
- engine/r5_*.py and engine/trigger_clock.py;
- the hooks in orcus.py, ledger.py, supervisor.py, products.py, product_store.py, rubinlat_orcus.py and autofix.py;
- the tests in engine/tests/test_r5.py.

Check it against the brief /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md and the spec
/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md.

**Already confirmed, do not re-report:** visibility() treats every inter-row FT2 gap as ft2_gap and waits on it
forever. FSSC FT2 omits SAA passages (about 1150 s every orbit), so that stalls nearly every window. The fix will
treat absent rows inside delivered coverage as zero livetime, and flag ft2_gap only where FT1 GTI time lacks FT2
coverage.

Find defects that would cause any of these:
- wrong science: bounds, recipe, exposure, ULs, finality, significance text;
- stalls or data loss: merges, FINAL overlay, digests;
- R5/legacy cross-talk;
- writes to the live root;
- lock deadlocks;
- an unsafe autofix scope;
- a wrong T0.

You may run pure functions and pytest with a scratch RUBINLAT_DATA under
/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3codexreview.

Output a list. Each item has:
- a severity: BLOCKER, MAJOR or MINOR;
- the problem, with a concrete failure scenario;
- evidence as file:line with a short quote, plus the repro command and output if you ran one;
- the exact fix.

No style nits. Say nothing about code that is right.
