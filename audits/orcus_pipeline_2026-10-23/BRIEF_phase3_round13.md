# Brief, phase 3 round 13: fixes from the round-12 verification

Same worktree and rules as rounds 1–12:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 12 is complete ("Round 12" section of `REPORT_phase3.md`; snapshot `phase3_round12_worktree.tar.gz`, sha prefix
  `5f155de92cf7fbe0`). Build on it.
- Inputs: `W/RubinLAT_data/test_tmp_phase3/round12_verify/` (`VERIFY_round12.md`, `findings.json`, `probe_results.json`,
  `negative_candidate_results.json`, `candidate_tests/`, `machine_paths.json`, `scripts/`). Findings R12V-1 to R12V-3.
  Confirm each defect before fixing it.
- Scratch root, no network. No commits, no staging, no `git add` of any kind (even `--dry-run`). The suite's disposable
  toy-repository commits are fine.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- Do not change the nine protected science files, earlier evidence or earlier report text. Output goes under
  `round13_replay/`. No fits and no Fermitools runs.
- **Concurrency:** a separate codex session (an EBL study) is running in the same worktree. It writes only under
  `W/RubinLAT_data/test_tmp_phase3/ebl_study/` and takes `fermitools.lock` at times. Leave both alone.
- **Watcher:** Claude runs `fssc-probe` every 30 minutes from outside your sandbox. Keep the CLI command line and the exit
  codes unchanged.

## Required fixes
Each fix needs a regression test or check named after its id that fails on the round-12 snapshot and passes after.

| # | What must hold after the fix |
|---|---|
| R12V-1 | The probe reads no response body in any case, redirects included. Requests consumes a redirect body while it builds `Response.next`, even with `allow_redirects=False`, so avoid that path: for example, send the prepared request through the session's adapter directly. The TLS, CA-bundle, proxy and environment settings stay exactly the daemon's. A 302 or 301 returns 13 promptly, even when the redirect body stalls. Every other behaviour the round-12 verification confirmed still holds, including exactly one GET, the SIGALRM restoration and no state access. Test it against a local server that sends redirect headers and then never sends the body. |
| R12V-2 | The commit plan is self-consistent: a fresh tree built from HEAD plus exactly the proposed commit set, plus only the external prerequisites the plan lists, passes `engine/tests code/tests` (unset and set). Resolve the plist that `engine/tests/test_r5.py:391` and `engine/tests/test_r5_round6.py:52` need. Either put it (or a portable template) in the commit set, or list it as a prerequisite. Give your reason. Do not weaken or skip those tests. Prove the result by rebuilding that tree in scratch and running the suite there. |
| R12V-3 | The plan's ask-PI section lists all 18 absolute-path locations from `machine_paths.json` (two executable defaults, three test locations, thirteen in documentation), with a recommendation for each. List the private memory and credential-file defaults (`engine/askpi.py:7`, `engine/pipeline_config.py:7`) explicitly. No code change is needed unless you judge one necessary; if you make one, say why. |

## Tests
- All existing tests pass. Run `engine/tests code/tests` with `RUBINLAT_FGL` unset once and set three times.
- Rerun the 200-repetition R11V-1 loop once.

## Report
- Append a "Round 13" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
  - a table of R12V-1 to R12V-3 (id, status, test, file:line);
  - corrections to the Round 12 claims the verification refuted ("response body not read"; "Done" for the plan).
- Update `round12_replay/COMMIT_PLAN.md` only by writing a new `round13_replay/COMMIT_PLAN.md` that supersedes it, and
  say so in both the report and the new file.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set, worst of 3); round-13 items done D of 3; live ledger sha unchanged: yes|no`.
