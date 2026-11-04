# Brief: adversarial review of the phase-3 round-3 build (R5 lifecycle, deletion and disk)

You are reviewing, not building. Find defects in the round-3 code that matter before the R5 daemon runs live, and
prove each one with a runnable reproduction.

## What to review
- **Code (read-only copy):** `/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3r3verify/r3snap`
  (`engine/`, `engine/tests/`, `code/`, `ops/`). It is an exact copy of the round-3 worktree (tarball sha prefix
  `8dc7197481a78ef2`).
- **What round 3 claims:** the "Round 3" section of `r3snap/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- **What round 3 was asked to do:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round3_fixes.md`.
- **Round-2 review findings it claims to fix:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round2_verify.json`
  and `codex_phase3_round2_review.md` in the same directory.

## Already verified by Claude (do not repeat)
- 482 tests pass in `engine/tests code/tests`.
- Photon counts and in-view livetime of all 64 C3 fits match an independent NumPy re-derivation from the archive
  copies.
- The six files changed after the C3 fits (r5_autofix, r5_data, r5_policy, r5_runner, r5_safety, r5_state) touch
  pending queries, the disk guard and state migration, not fit inputs.
- The planted C3 FT2 correction (row at MET 813356664.6, DATA_QUAL 1→0) is 83.9° off-axis. It changes no counts
  or in-view livetime, so C3 shows the revision mechanism but not that a refit consumes corrected FT2 rows.

## Where to look, highest risk first
1. **Deletion** (`engine/r5_safety.py`, `retain_acquisitions`, run cleanup, orphans).
   - Can any path delete outside the data root, or outside its acquisition or run directory? Try symlinks,
     `..`, absolute paths in receipts or manifests, and a manifest edited between check and unlink.
   - Can it delete raw files or run products that a non-FINAL checkpoint, a pending rerun, a held item or a
     later deep product still needs?
   - Does an interrupted deletion always resume safely?
2. **Disk guard.** Does `disk_low` stall safely and resume? Is any write path missing the check: acquisition,
   preparation, products, logs?
3. **FSSC pending queries and the host-wide rate limit.**
   - Can a pending query be lost and resubmitted, or two items submit the same query?
   - Is the quota file safe when two processes use it at once?
   - Can a cycle exceed its wall-time budget?
4. **Re-planning and `delivery_changed`.**
   - What does the per-window digest cover?
   - Can a real change inside a window be missed?
   - Can a change outside it trigger refits?
   - Do carried values stay consistent after a revision?
5. **Daemon, policy and identity.**
   - Policy merge and validation.
   - Exit codes 75 and 78 under the generated launchd plist (`ops/org.rubinlat.daemon.plist`).
   - The restart import closure, including function-local imports.
   - Held-row release in the legacy hook.
   - Autofix holds.
6. **Live footprint.** Is `schedule --dry-run --live` truly write-free? Do `schedule --live` and
   `daemon --once --live` make anything other than Orcus GETs?

## Rules
- Write only inside your working directory (`-C`). Never write to the snapshot, the worktree
  `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`, or any live data root.
- Run repros with `PYTHONPATH=<snapshot>` and set `RUBINLAT_DATA` to a directory inside your working directory.
- No network. No Fermitools and no likelihood fits: another job holds the Fermitools lock. Pure Python with
  synthetic FITS made by astropy is fine.
- Never read or print `.env` contents or tokens. No commits.

## Output
Write `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round3_review.md`.
- **First line:** `VERDICT: <n> findings (<b> blocker, <m> major, <k> minor); live-safe: yes|no`.
- **One section per finding:**
  - severity: blocker (unsafe to run live), major (wrong state or results), minor;
  - file and line;
  - failure scenario;
  - the exact repro command and its output, with the repro file kept in your working directory;
  - a suggested fix.
- **Areas with no finding:** one line each on what you tried.
- No unmeasured claims: every number in the review comes from a command you ran.
