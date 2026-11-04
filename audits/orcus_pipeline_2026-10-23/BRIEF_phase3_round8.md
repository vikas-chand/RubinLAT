# Brief, phase 3 round 8: Sun cut for LONG (PI ruling), checked against the scheduled live state

Same worktree and rules as rounds 1–7:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 7 is complete ("Round 7" section of `REPORT_phase3.md`; snapshot `phase3_round7_worktree.tar.gz`, sha prefix
  `a2f45bc28d229f93`). Build on it.
- Scratch root, no network, no commits.
- One Fermitools process at a time, under the live `fermitools.lock`.
- Never point `RUBINLAT_DATA` at the live root for builds or tests. Write nothing under the live root.
- Do not modify evidence from earlier rounds. Put output under `round8_replay/`.

**New live baseline.** Claude ran `schedule --live` on the live root on 2026-10-26 with the PI's approval.
- The live ledger sha is now `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`, and it must stay that way.
- The record of that run, and a pre-run ledger backup, are in
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/live_schedule_2026-10-26/` and
  `live_backup_pre_schedule_2026-10-26/`.
- The live ledger now holds 48 active events and 1292 waiting checkpoints, whose plans carry `sun_cut_deg: null` for LONG.

## Required: PI ruling P3, Sun cut for LONG too, SHORT flag-only
Ruling (2026-10-26): "LONG too, SHORT flag-only". A LONG window (>2592000 s) loses only its near-Sun days. A SHORT window
(≤1e5 s) barely moves against the Sun, so it keeps the flag and gets no cut.

- **Policy:** the existing `sun_cut_deg` key (default 25) now applies to MEDIUM and LONG. Keep one key. SHORT records
  `sun_cut_deg: null`.
- **Code paths:** apply the cut through the same paths as round 6, for LONG as well as MEDIUM:
  - the gtmktime filter;
  - `visibility()` livetime accounting;
  - the `excluded_sun` outcome;
  - the page note;
  - FINAL recomputation;
  - plan settings, fingerprint and digest.
  
  Update every `== 'MEDIUM'` gate that the cut depends on.
- **Real-data control.** Rerun the round-6 LONG control (same target, start time and 3,000,000-s window) on a fresh
  scratch root.
  - Its native minimum Sun separation was 20.32°, so the cut now removes real near-Sun time without any FT2 edit.
  - Report:
    - the removed in-view livetime and fraction;
    - an independent recount over every FT2 row that uses a different separation primitive from production;
    - the photons removed, matched by (RUN_ID, EVENT_ID) and confirmed to lie in the cut rows;
    - the exposure change;
    - the fixed and free fits next to the round-6 values, including QC status, the two flagged 4FGL normalisations, and
      the Galactic and isotropic normalisations.
  - The control has 20.6% of its ROI outside the archive. Say whether the round-6 QC failure persists after the cut;
    that indicates whether the Sun or the missing ROI drove it.
- **Interplay with the scheduled live state.** Copy the live root (ledger plus state) to scratch and show what this
  round does to the 1292 already-scheduled checkpoints:
  - LONG windows pick up the cut when they are claimed;
  - checkpoints with no record are not turned into P3 reruns;
  - nothing else changes.

  Give counts by recipe.
- **Tests:** a regression test named P3 that fails on the round-7 snapshot and passes after the change. Cover:
  - LONG cut;
  - LONG `excluded_sun`;
  - SHORT uncut but flagged;
  - MEDIUM unchanged.

## Record only (no code change unless trivial)
- `state/trigger_clocks/` holds one full Orcus GCN-event response per notice set: 47 files, 101 MB after the first
  live poll. Files are never evicted. Estimate the growth rate from the live files, by notice-set changes per event,
  and note it in the open list.
- `logs/r5_poll.jsonl` is written only on poll failures. The copied-root footprints, run with networking blocked,
  showed it, but the live run did not create it. Note this in the footprint section.

## Report
- Append a "Round 8" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
  - the P3 status table (id, status, test, file:line);
  - the LONG control numbers;
  - the live-state interplay counts.
- In the open list:
  - mark "extend the Sun cut to SHORT/LONG?" decided (PI, 2026-10-26: LONG yes, SHORT flag-only);
  - keep `SUN_TEMPLATE`.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed; P3 done: yes|no; real fits K; live ledger sha unchanged: yes|no`.
- Regenerate the live footprint table on copies of the **current** live root, for `schedule --dry-run --live`,
  `schedule --live` and `daemon --once --live`.
