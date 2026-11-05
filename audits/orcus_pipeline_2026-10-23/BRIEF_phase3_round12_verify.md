# Brief, phase 3 round 12 verification (independent session)

You are verifying round 12. A different codex session built it; you did not. Try to refute its claims.

- **Worktree (W):** `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Round-12 brief:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_round12.md`.
- **Report:** the "Round 12" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`, from line 1678.
- **Evidence:** `W/RubinLAT_data/test_tmp_phase3/round12_replay/`, including `COMMIT_PLAN.md`.
- **Round-11 snapshot:** `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round11_worktree.tar.gz`,
  sha prefix `d2bac0b71647541d`. Extract it to scratch.
- **Round-12 snapshot:** `phase3_round12_worktree.tar.gz` beside it, sha prefix `5f155de92cf7fbe0`.

## Rules
- **Read-only:** source, tests, report, round-12 and earlier evidence, the git index and refs, the live root.
- **Write only** under `W/RubinLAT_data/test_tmp_phase3/round12_verify/`.
- No network. Do not run the probe against the real FSSC; Claude ran it once outside the sandbox at
  2026-10-27T15:56:40Z and got exit 10, `TLS certificate hostname/IP mismatch`.
- No commits, no staging, no `git add` of any kind (even `--dry-run` touches `index.lock`). The suite's disposable
  toy-repository commits in temp directories are fine.
- The live ledger sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- No Fermitools runs are needed. Do not take `fermitools.lock`.
- **Concurrency:** a separate codex session (an EBL study) is running in the same worktree. It writes only under
  `W/RubinLAT_data/test_tmp_phase3/ebl_study/` and takes `fermitools.lock` at times. Leave both alone, and exclude that
  directory from your preservation checks; report it if it writes anywhere else.
- **Different primitives.** Do not import or run round-12 scripts (`race_proof.py`, `probe_runtime_check.py`,
  `check_preservation.py`, `run_tests.sh`) to compute anything. Read them, then check with a different primitive.
  For example: your own certificates made with the `openssl` CLI rather than the Python `cryptography` package, and
  Python audit hooks (`sys.addaudithook`) or a socket/open wrapper to observe what the probe touches. This follows the
  FALSE CORROBORATION note in `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`.

## V1: R11V-1
- Confirm that the test fix removes the lost-result race with your own interleaving, and that each child's exit code
  and the single database attempt are asserted.
- Confirm that no scheduler or store code changed.
- Run the fixed test at least 200 times yourself.

## V2: FSSC probe
- Review `engine/fssc_probe.py`, the CLI hook in `engine/rubinlat_orcus.py` and the `query_endpoint` change in
  `engine/r5_data.py`.
- Against your own local stubs, check each exit code: reachable, wrong-subject certificate, DNS failure, timeout,
  HTTP 503, redirect, missing CA. Confirm:
  - exactly one GET per call, no POST, no body read, no redirect followed;
  - no access to the data root, the ledger, the rate ledger or the live root (observe it; do not just read the code);
  - certificate verification is never weakened, and plain HTTP and other hosts are refused;
  - the SIGALRM deadline restores any previous timer and handler.
- Confirm that the daemon's submission path uses the same endpoint as before round 12. Its behaviour must be unchanged
  apart from where the URL is read.
- **Code identity.** The report says the shared-helper change alters the code identity for later authorized runs.
  On your own fresh copy of the live root, check whether that causes any of the 1292 checkpoints to rerun, be
  invalidated or change plan, beyond picking up settings on claim as established in rounds 10–11. Give counts by
  recipe.

## V3: commit plan
- Check the classification of all 314 paths (90 commit, 215 exclude, 9 ask PI) against `git status` and the ignore rules.
  Look for anything that must not be committed in the commit set (data, FITS, evidence, credentials, machine-specific
  paths, large files) and for source or tests missing from it.
- **Protected files.** Identify the "two pre-existing protected-file deltas". For each, give:
  - what changed;
  - when it entered, by comparing the round snapshots in the audit folder;
  - whether any earlier round's report disclosed it.
- Run your own secret scan with your own patterns over the proposed commit set. Report file:line and pattern class
  only, never a value.
- Check that the proposed command sequence is safe and matches the plan: no force, no wildcard adds that would pull in
  excluded paths, the branch created from the right base, and the `.gitignore` patch correct.

## V4: tests
- Run `engine/tests code/tests` in a clean shell with `RUBINLAT_FGL` unset once, then set three times.
- Run the new probe tests against the round-11 copy; they should fail there.

## V5: report audit
- Trace every number in the Round 12 section to an artifact.
- Flag overstatement, in particular "Done" for the commit plan and the description of what exit 0 proves.

## Output
Write to `W/RubinLAT_data/test_tmp_phase3/round12_verify/`:
- **`VERIFY_round12.md`**, at most about two pages:
  - first line: `VERIFY: CONFIRMED|CONFIRMED_WITH_FINDINGS|REFUTED; findings N (blocking B); live ledger sha unchanged: yes|no`;
  - a findings table with columns id, severity, claim, evidence, file:line.
- **`findings.json`**.
- **`scripts/`**.
- **Outputs**, each referenced from `VERIFY_round12.md`.
- **`WORK_STATE.txt`**, kept current.
