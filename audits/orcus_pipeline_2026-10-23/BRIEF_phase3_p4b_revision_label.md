# Brief P4b: one consistent revision counter on product pages (V-P4-01, 2026-11-05)

W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline` (branch orcus-pipeline at ece4d0d,
round P4). Codex builds; a separate session verifies. All rules of P4 apply:
- scratch only, under `W/RubinLAT_data/test_tmp_phase3/p4b/`;
- no network, no git writes, no real Fermitools;
- never write to or lock the live root `W/RubinLAT_data/` (a live run may be active);
- the nine protected files unchanged; up to 10 processes.

**Finding V-P4-01 (minor, P4 verification):** event-page revision labels are not one consistent counter. Example:
AT2026nlu/index.html has header r4 and footer r5. See
`W/RubinLAT_data/test_tmp_phase3/xrtpages_p4_verify/` (`VERIFY_P4.md`, `findings.json`) and quote its evidence before
fixing.

## Do
1. Define the page revision in one place and use it in the header, footer, index and bundle manifest.
   - Product pages: the product record's rN.
   - Event pages: a site revision that increments whenever any of the event's products changes.
   - Say which, and why, in the report.
2. Where the header cannot know the data horizon, it currently reads "not recorded for this product". Keep that
   honest wording, but fill it whenever the record has the horizon.
3. Add tests named after V-P4-01. They must fail on the P4 snapshot (`phase3_xrtpages_p4_worktree.tar.gz` in the
   audit folder) and pass after.
4. Run the full suite with `RUBINLAT_FGL` unset once and set three times, using the same free-disk adjustment.
5. Re-render the P4 site into `p4b/site/` from stored records only, and show that no number changes.
6. Append "Round P4b" to `REPORT_phase3.md` (status, tests, file:line). Add top line 6:
   `ROUND P4b: BUILT|PARTIAL; tests …; V-P4-01 fixed: yes|no`.
7. Write the snapshot to `W/phase3_p4b_worktree.tar.gz` with a receipt.
