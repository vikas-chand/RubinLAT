# Brief: independent verification of round P4b, one consistent revision counter (2026-11-05)

You are verifying RubinLAT round P4b; another codex session built it. Try to refute its claims with different
primitives.
- **Worktree:** W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`. Read-only git use only.
- **Read:**
  - `BRIEF_phase3_p4b_revision_label.md` (audit folder `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/`);
  - the "Round P4b" section of `W/audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`;
  - the P4 verification's V-P4-01 evidence in `W/RubinLAT_data/test_tmp_phase3/xrtpages_p4_verify/`.
- **Snapshots:** `phase3_xrtpages_p4_worktree.tar.gz` (P4) and `phase3_p4b_worktree.tar.gz` (P4b). Extract them only
  under your scratch root.

## Check
1. With your own HTML parser:
   - every product page's header, footer, index entry and bundle manifest show the same revision for the same
     product;
   - event pages use the site revision consistently, and it increments when any product of the event changes;
   - the data horizon appears whenever the record has it.
   Use the P4b re-rendered site and a fresh render of your own from stored records.
2. Reproduce V-P4-01 on the P4 snapshot and show it is gone on P4b.
3. No number changes against P4 (sample at least 100 numbers). Diff P4 → P4b for anything outside rendering.
4. Run the official suite once with `RUBINLAT_FGL` unset and the same free-disk adjustment. Report the counts.

## Limits
- Write only under `W/RubinLAT_data/test_tmp_phase3/p4b_verify/`, at most 2 GB.
- No network, no Fermitools, no git writes.
- **Never write to or lock the live root `W/RubinLAT_data/`:** a live daemon runs there.
- Up to 6 processes; the machine is memory-tight.

## Output
`p4b_verify/VERIFY_P4b.md` (first line `VERDICT: CONFIRMED | CONFIRMED_WITH_FINDINGS | REFUTED`) and `findings.json`.
