# Brief: independent verification of round P4, product pages in the UKSSDC Swift-XRT layout (2026-11-05)

You are verifying RubinLAT round P4. Another codex session built it; you did not. Try to refute its claims with
primitives different from the builder's.

- **Worktree:** W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`. Read-only git use only.
- **Read first** (in `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/`):
  - `BRIEF_phase3_xrtpages_p4.md`, including its "Also in this round" V-P3-01 section;
  - the "Round P4 (XRT-style pages)" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- **Snapshots:** `phase3_tsmaps_p3_worktree.tar.gz` (P3) and `phase3_xrtpages_p4_worktree.tar.gz` (P4, sha256
  dcd3bbd6…). Extract them only under your scratch root.
- **Generated site:** `W/RubinLAT_data/test_tmp_phase3/xrtpages_p4/site/`.

## Important context
- **The live ledger has legitimately changed.** The PI approved the first live run on 2026-11-04. It ran from a
  separate frozen checkout (`worktrees/live-p3`) against the live root `W/RubinLAT_data/` and was stopped cleanly at
  23:43Z. The pre-run ledger sha d6e62531… is backed up in `live_run_2026-11-04/ledger_before_live_run.sqlite3`.
  Do not treat the changed live ledger as a P4 defect. Do use the backup to check X10 (rendering only, no science
  change) on your own scratch copy.
- **Never write to or lock anything under the live root.** The PI may restart the daemon at any time.
- **Browser screenshots were blocked in the builder's sandbox.** Check rendering instead by parsing the HTML with
  your own code: structure, links, anchors, notices and numbers.

## Check
1. **X1–X10 against the XRT layout**, as tabulated in the build brief. Use your own HTML parser (e.g. html.parser or
   lxml) on the generated site and on a fresh render you make yourself from stored records (SN 2017egm, AT 2026nlu,
   AT 2026kyv, the GRB 261010A replay, and the P3 real check).
   - Every link resolves.
   - Every anchor that "About these products" points to exists.
   - Index order is newest-first, and the year links filter correctly.
   - Data-quality notices list the right excluded or not-in-view bins.
   - Bundle contents and sha256 match the individual files.
2. **Numbers.** Every number shown on a page appears in a stored record (sample at least 100 across pages and
   events). No page shows a number that is not in a record.
3. **X10.** Show identity on a scratch copy of the pre-live ledger backup: re-rendering changes no measurement,
   record digest or plan.
4. **V-P3-01.** Reproduce the original empty-plot failure on the P3 snapshot with the verifier scenario from
   `tsmaps_p3_verify/`, and show it is fixed on P4.
5. **Official suite.** Run it once with `RUBINLAT_FGL` unset and the same free-disk adjustment. Report the counts.

## Limits
- Write only under `W/RubinLAT_data/test_tmp_phase3/xrtpages_p4_verify/`, at most 3 GB.
- No network, no real Fermitools, no git writes, never the live root.
- Up to 10 processes. Toy git repositories in the suite's temporary directories are allowed.

## Output
`xrtpages_p4_verify/VERIFY_P4.md`, with first line `VERDICT: CONFIRMED | CONFIRMED_WITH_FINDINGS | REFUTED`, then
findings (id, severity, claim, evidence, file:line), what you could not test and why, and test counts. Also write
`findings.json`.
