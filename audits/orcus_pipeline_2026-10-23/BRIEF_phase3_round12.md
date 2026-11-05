# Brief, phase 3 round 12: choose among three next steps, then do the ones that need no PI approval

Same worktree and rules as rounds 1–11:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 11 is complete and independently verified ("Round 11" section of `REPORT_phase3.md`; snapshot
  `phase3_round11_worktree.tar.gz`, sha prefix `d2bac0b71647541d`). Build on it.
- Verification inputs: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_round11_verify/`
  (`VERIFY_round11.md`, `findings.json`, `race_results.json`, `race_check.log`, `scripts/`). Finding R11V-1.
- Scratch root, no network. No commits to the project repository; the suite's disposable toy-repository commits are fine.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- Do not change the nine protected science files, earlier evidence or earlier report text. Output goes under
  `round12_replay/`. No fits and no Fermitools runs are needed.

## Background
- Rounds 6–11 are built and verified. None of it is committed (the worktree branch `orcus-pipeline` is at `d13b110`).
- The FSSC is still unreachable from this machine: TLS fails because the certificate subject does not match
  `fermi.gsfc.nasa.gov`. `daemon --once --live` waits for the FSSC and for the PI's explicit go-ahead.
- The PI was offered three next steps and asked you to choose:
  1. fix the R11V-1 test race;
  2. commit rounds 6–11 to a branch;
  3. an FSSC watcher that reports when the FSSC is back and never starts anything.

## Part A: recommendation
For each of the three, say do now / later / not at all, with a short reason. Then carry out Parts B–D as below.
Parts B and C need no PI approval; skip one only if you recommend against it, and say why.

## Part B: R11V-1 (test race)
- Confirm the defect first: `code/tests/test_store_scheduler.py:221, :223, :244` update one shared result file from two
  processes without synchronisation, so one result can be lost.
- Fix the test, not the scheduler: a `multiprocessing` Queue or one result file per child, and assert each child's exit
  code. Change scheduler or store code only if you find a real defect there; confirm it and report it separately.
- Evidence: a forced interleaving (as in the verifier's `race_results.json`) loses a result with the old test and cannot
  with the new one; plus the test run at least 200 times in a loop with zero failures.

## Part C: FSSC reachability probe
- A read-only check that answers one question: would the daemon's FSSC client work right now?
  - Use the same endpoint(s), TLS settings and CA bundle as the daemon's FSSC client. Find that client and reuse its
    configuration rather than copying URLs.
  - GET only, one request per call, bounded timeout. No query submission, no download.
  - Never disable certificate verification, never fall back to plain HTTP or another host. The AWS mirror stays out
    (PI ruling 2026-10-26: not now).
  - Never start the daemon or any fetch; never open the ledger; write nothing under the live root.
- Output: one JSON line (time, endpoint, outcome, detail) and distinct exit codes: reachable, TLS/certificate mismatch,
  DNS failure, timeout, HTTP error, other.
- Put it beside the existing CLI in the style of the code there (for example a read-only subcommand), with tests that use a
  local stub server only: a certificate with the wrong subject gives the TLS-mismatch code, a valid one gives reachable,
  and a timeout and an HTTP 503 give their codes.
- You have no network. Give the exact command that Claude should run from outside your sandbox, and what each exit code
  means.

## Part D: commit plan only (no commits)
- Inventory `git status` and `git diff --stat` for the worktree. Propose a branch name, the commit grouping (one commit
  per round or per subsystem, your choice with a reason), and draft commit messages.
- Classify every changed or untracked path: commit, exclude (generated, cache, data, evidence under `RubinLAT_data`, large
  files) or ask the PI. Check `.gitignore` covers what must never be committed.
- Scan the proposed commits for secrets (tokens, `.env` content, keys) by pattern, and report only file:line and the
  pattern class, never the value.
- You may run read-only git commands and `git add --dry-run`. Do not stage, commit, stash or change the index or refs.
- Write the plan to `round12_replay/COMMIT_PLAN.md`, including the exact command sequence the PI would approve.

## Tests
- All existing tests pass. Run `engine/tests code/tests` together with `RUBINLAT_FGL` unset and set. Run the set suite
  three times, since R11V-1 appeared only there.
- New tests are named after R11V-1 and the probe.

## Report
- Append a "Round 12" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
  - the Part A recommendations;
  - a status table (id, status, test, file:line) for R11V-1 and the probe;
  - the probe's command and exit-code table;
  - a pointer to `COMMIT_PLAN.md` and a one-paragraph summary of it.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set, worst of 3); round-12 items done D of 3; live ledger sha unchanged: yes|no`.
