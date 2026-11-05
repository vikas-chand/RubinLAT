# Brief: adversarial review of the phase-3 round-2 build (no edits to the worktree)

You are an independent reviewer. You did not write this code. Your job is to find what is still wrong.

## What to review
- Worktree: `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round-1 code, for diffs: `/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3r2verify/round1/`.
- What round 2 was told to do: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round2_fixes.md`.
  `BRIEF_phase3_followup.md` (v2), in the same directory, still applies where round 2 does not override it.
- What it says it did: `<worktree>/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` ("Round 2" section) and
  `phase3_round2_finding_dispositions.json` beside it.
- The findings it had to fix:
  - `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_build_verify.json` (37 CONFIRMED);
  - `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_build_review.md` (8 MAJOR);
  - the SAA finding in the round-2 brief.

## Rules
- Do not modify anything in the worktree. Write repro scripts and outputs only in your working directory
  (`-C`), and point `RUBINLAT_DATA` at a fresh subdirectory of it for every repro.
- Never read, open or write the live data root `<worktree>/RubinLAT_data/` except to read files in it. The live
  ledger `<worktree>/RubinLAT_data/state/ledger.sqlite3` must keep SHA256
  `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`. Copy it before opening it with sqlite.
- No network. No Fermitools (no gt* tool, no pyLikelihood). No commits.
- Never print or read `.env` files or tokens.
- Tests: `cd <worktree> && RUBINLAT_DATA=<fresh dir> RUBINLAT_AUTOFIX_COMMAND='["/usr/bin/true"]' /Users/salim/anaconda3/bin/python3 -m pytest engine/tests code/tests -q -p no:cacheprovider --basetemp=<fresh dir>`.
  Claude got 397 passed.
- Real FSSC FT2 behaviour: there are no rows during SAA passages (gaps of about 1150 s every orbit), and IN_SAA
  is never True. Absent rows inside the delivered coverage mean zero livetime, not missing data. Do not report
  that as a defect.

## Tasks
1. **Dispositions.** For each BLOCKER and MAJOR finding (Claude C-ids with severity BLOCKER/MAJOR, plus R1–R8
   and SAA):
   - Read the fix and its named regression test.
   - Say whether the test would fail on the round-1 code. Run it against a copy of round 1 if needed.
   - Try to break the fix: write a new repro that varies the original scenario (another order of events, a
     restart in between, a second photon file, a real FITS fixture, etc.).
   - Mark it FIXED, PARTIAL or NOT_FIXED, with evidence.
2. **New defects from round 2.** Look hardest at:
   - **Acquisitions:** the full-window queries, reuse on full coverage, the FINAL horizon `max(W_end + 72 h,
     now − LATENCY_S)`, multiple ph files, FT2 chunk joins, digests and PROC_VER.
   - **D17 retention:** it deletes files. Can it ever delete a file that is still referenced, a legacy
     `fetch/` file, or anything outside `r5_data/`? What happens on a crash mid-deletion?
   - **The daemon:** the cycle cap, claim-once, the 15 min–6 h backoff, the shared FSSC rate limiter (≥ 30 s,
     ≤ 60/h) across processes and across a restart, the code identity check and exit 75, the P3 reruns, and
     policy changes.
   - **Holds and pointers:** event holds, pointer selection, the retirement of deep products, `requeue --r5`
     and incident namespacing.
   - **The live guard:** what `schedule --dry-run --live`, `schedule --live` and `daemon --once --live` do to
     the live root. List every file each one can create or modify, and every network call each can make. This is
     the next step, and Claude needs it exactly.
   - **Visibility** (`r5_data.visibility`): it hard-codes a 65° off-axis and a 93° zenith cut. Do these match
     the recipe parameters (zmax, ROI radius) in every recipe? What happens if a recipe changes?
   - **The LONG recipe:** every LONG cumulative fit in the SN replay failed QC (nuisances at bounds). Read
     `r5_recipes.py` and the SN-r3 settings it uses, and say why. Is it the recipe (too many free nuisances for
     2–10 d) or a plumbing error (wrong ROI or model for the window)? Read the fit logs and model XML under
     `<worktree>/RubinLAT_data/test_tmp_phase3/round2_replay/r5_runs/` (read only).
3. **The replay receipts.** Check that `phase3_costs.json` and the artifact validation are internally
   consistent: the revisions, FINAL promotions without refits, the DATA_QUAL refit, and that each record's
   numbers come from that record's own run directory.

## Output
Write your report as your final message. First line:
`REVIEW: <n> BLOCKER, <n> MAJOR, <n> MINOR; dispositions FIXED <n> / PARTIAL <n> / NOT_FIXED <n>`.
Then:
- one table of the dispositions;
- each new defect with severity, file:line, the failure scenario and a repro command with its observed output;
- the exact live-root footprint of the three live commands;
- your verdict on the LONG recipe.

Report only what you reproduced or read in the code. Mark anything you could not verify as UNVERIFIED.
