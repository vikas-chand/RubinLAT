# Brief, phase 3 round 2: fix the verified defects, simplify data assembly, and run a real-fit replay

You work in the same worktree as round 1:
/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline. Everything in
`BRIEF_phase3_followup.md` (v2) still holds unless this brief overrides it, including:
- the scratch-root rule, the `--live` guard and the unchanged live ledger sha;
- no network and no commit;
- protected science;
- the autofix rules.

## Why there is a round 2
Your round-1 build passed its 320 tests. It was then verified against **real** cached FSSC files:
- **Claude:** five area verifiers, each finding re-derived by an independent skeptic. 37 were CONFIRMED: 10
  BLOCKER, 13 MAJOR and 14 MINOR. They are in
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_build_verify.json`; each
  `verdicts[]` entry has its fix, and the matching `findings[]` entry has the repro. The repro scripts and outputs
  are under
  `/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3verify/`.
- **Codex:** a fresh reviewer found 8 MAJOR defects, with repros. They are in
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_build_review.md`.
- **Claude, the SAA finding (BLOCKER):** FSSC FT2 has no rows during SAA passages. The gaps are about 1150 s every
  orbit and IN_SAA is never True; 1705 such gaps occur in the 200-day SN field. `r5_data.visibility` treats every
  inter-row gap as `ft2_gap`, and the runner waits on it forever, so every window longer than about one orbit
  stalls. Your own replay showed it in 4 bins.

Most of these escaped because the tests use synthetic FITS made of 'D' columns with GTIs that end exactly at the
query stop. Real FSSC files have bit columns and logical columns, and their GTIs are clipped at tmax with SAA gaps.

**Fix every CONFIRMED finding and every codex finding.** If a fix below conflicts with a reviewer's fix, this
brief wins. Where the design change in §1 makes a finding moot, say so in the report and do not build its fix.

## 1. Design change (Claude, DESIGN; it overrides v2 §B4 "Increments" and the FINAL overlay)
The requirement "never re-download covered data" caused the merge, overlay, seam and PROC_VER defects. Drop it.
- **One acquisition = one fresh FSSC query for a checkpoint's full window.**
  - PROVISIONAL: [T0 − pad, T0 + t_k + margin].
  - FINAL: [T0 − pad, max(W_end + 72 h, now_met − LATENCY_S)]. This lets the delivered horizons pass a GTI or SAA
    gap at W_end + 72 h.
  - The window is analysed from that acquisition alone.
- **Files are kept byte-for-byte as the FSSC delivered them.** Do not rewrite FT1 or FT2 in a union. Pass several
  photon files through an @list.
  - If the FSSC returns more than one spacecraft file, join them with one FITS-preserving function. It must keep
    each column's ColDefs, TFORM and TUNIT, the bit columns (32X) and the logical columns (L). Test it by
    round-tripping a real file.
  - Remove `merge_acquisitions`, `overlay_final`, the seam check and their callers. Update the tests.
- **Reuse.** A later checkpoint may reuse an existing acquisition only when that acquisition's delivered horizons
  already cover the window: same query parameters, query start ≤ the window start, horizons ≥ the window end. No
  partial reuse and no stitching. When the backlog is late, one acquisition can serve several checkpoints.
- **Digest and PROC_VER** come from the acquisition rows inside the window and the files contributing them, never
  from bundle-wide headers.
- **Retention (D17, as the phase-2 srcmaps retention):**
  - Once a checkpoint is FINAL and its products are hashed, delete its acquisition files, unless the acquisition
    is the event's latest or another open checkpoint still references it.
  - Record the sha256, bytes, exact query parameters and query URL in `retention_manifest.json`.
  - Configurable; on by default.

## 2. Exposure rule (it replaces the v2 B3 "Missing FT2 rows" bullet)
- **Inside the delivered FT2 coverage** (below the FT2 horizon), a time with no FT2 row is time the LAT was not
  taking data: the SAA, or other downtime. Its livetime is zero. This is what gtltcube assumes.
- **`ft2_gap`** applies only when FT1 GTI time inside the window has no FT2 row covering it. That is a real
  delivery inconsistency, and it is the GRB 261010A audit's `ft2_covers_all_gtis` check.
- A window wholly inside an SAA gap is `no_exposure`. A window that spans an SAA gap is measured on its remaining
  rows.

**Tests**, on the real GRB 261010A FT2:
- a window spanning a real SAA gap gives `ok` with the right prorated livetime, which you check by hand in numpy;
- a window inside the gap gives `no_exposure`;
- removing FT2 rows under an FT1 GTI gives `ft2_gap`.

## 3. FSSC politeness and the daemon loop (these override any 60-s retry)
- **Data waits back off exponentially from 15 min, capped at 6 h.** They are never `RETRY_BASE_SECONDS`.
  - The first FINAL attempt is at W_end + 72 h + LATENCY_S.
  - A query whose horizons came back short is not repeated until its backoff expires.
- **A process-wide FSSC rate limiter**, kept in a state file under a lock: at least 30 s between submits and at
  most 60 queries per hour. It applies to both R5 and legacy. Test it.
- **Each daemon cycle claims each item at most once.** A waiting outcome does not count as processed. Poll,
  reconcile and the heartbeat run every interval whatever the backlog. Cap a cycle's wall time (default 30 min)
  and test it.
- **Code identity.** The daemon records the identity of its execution set (git HEAD plus the dirty-diff hash of
  those files) at start. Before each claim it compares that with the identity on disk. If they differ, it writes
  the heartbeat and exits with the restart code. Records are stamped with the code that actually ran.
- **The execution set, per spec §6.9,** is an explicit list of the modules R5 science imports. Tests, docs,
  renderers and the CLI are not in it.
  - A change to the execution set schedules P3 reruns of the affected work, as §6.9 says. It must not reset every
    FINAL checkpoint or reopen every ENDED event in one step.
  - A change to a policy setting re-revisions only the events whose own scheduling outcome changes.

## 4. Named fixes, so none is lost (all are also in the review files)
- **FITS fidelity:** no code path may write FT1 or FT2 with changed column formats. Test this on real files.
- **Holds** are event-level. Never overwrite checkpoint states. Releasing a hold restores the checkpoints from
  their preserved finality, outcome and phase.
- **Incidents** are namespaced by owner, R5 or legacy. Neither lifecycle may merge, hold or resolve the other's
  incidents. R5 ENV/CONFIG holds get a recovery command (`requeue --r5 <id>`).
- **QC FAIL** maps to `fit_failed`. The raw estimates are kept as diagnostics, with no marker, UL or LC point
  plotted. QC status and reason are shown in the history and HTML, and NO_CROSSING never overwrites QC_FAIL.
- **A bracket longer than t_stop** is an explicit hold, `bracket_exceeds_horizon`. It never silently ENDs an
  event.
- **The coincidence trigger:** wire it to the phase-2 coincidence product so it can fire. If it cannot, say why
  and remove it from the trigger, listing it under Objections.
- **Deep products** run at decade marks only after the flagging checkpoint, never at earlier marks during a
  FINAL pass. A changed-input refit that removes the flag retires the deep products it superseded.
- **Classifications:** map each structured classification entry on its own and de-duplicate equivalent labels.
  Genuinely conflicting families become an explicit conflict hold.
- **Pointers:** after the schedule changes, select the latest applicable checkpoint whose record matches its
  current plan.
- **T0:**
  - A precise time from the detail endpoint clears `t0_imprecise`.
  - The on-demand `build` with an exact `--t0 met:` value does not get the imprecise-T0 limitation.
  - The legacy poll's T0-conflict hook acts only on rows it newly inserts. It never changes an existing legacy
    row in any state.
  - Per-event exceptions in `gcn_target` are logged, not swallowed silently.
- **The `--live` guard** compares paths with `os.path.samefile` or the inode/device pair, after `realpath`. It must
  survive case-variant paths on APFS. Test it.
- **Snapshots** are stored only when their content hash changes. One fetch per source and photometry per cycle.
- `status` on a data root with no ledger returns `{}`. The heartbeat's `last_error` is per cycle.
- **Autofix:** the whole-file protection of ledger.py and rubinlat_orcus.py removes legitimate plumbing autofix.
  - Instead, protect R5 *behaviour*: keep R5 policy in protected modules, keep the hooks in plumbing files thin,
    and reject any autofix diff that touches lines in the R5 hook regions or imports.
  - Allow-listed files that R5 imports (supervisor.py, product_render.py) must not be able to change R5 science.
    Hold any such diff.
  - Add tests.

## 5. Step C2: a real-fit replay (Fermitools, one process at a time, the live fermitools.lock, scratch root)
Build a **mock FSSC** that serves queries from a local archive copied into the scratch root. It must behave like
the real FSSC:
- photons in the time range;
- GTIs clipped at tmax;
- FT2 rows overlapping the range, with the SAA rows absent;
- an archive horizon that advances with the harness clock;
- every FITS column format preserved.

Then run:
- **(a) GRB 261010A**, a real GRB with a public-data non-detection.
  - Copy `/Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/lat/fetch/{ph_0000.fits,ft2.fits}`.
  - T0 = 813352628.162212, at RA 248.748, Dec 26.582. The data cover T0 − 1000 s to T0 + 86400 s.
  - Run R5 checkpoints 1e3 to 8e4 s: 17 checkpoints, all SHORT, with **real Fermitools fits**.
  - Produce the event page, the R5 light curve and the images.
  - Show the SAA bins as `no_exposure` and the exposed bins as measurements.
- **(b) The 200-day SN field.**
  - Copy `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/fetch/2f7f0812261c1232_sn_797139160_814503373/{ph_0000.fits,ft2.fits}`.
    Read only, and copy it before use.
  - Make a synthetic optical event at RA 186.609, Dec 8.394, with T0 inside the span and T0 + 10 d before its
    end. Class CCSN, with a bracket below 1e3 s, so no checkpoint merges.
  - Run all 27 checkpoints to 864000 s with real fits. This includes the LONG cumulative windows above 1e5 s.
- **(c) FINAL.** Advance the clock past W_end + 72 h for at least three checkpoints of (a).
  - Re-serve identical data: the checkpoint is promoted without a refit.
  - Serve a modified FT2 (one row's DATA_QUAL changed, inside the window): it is refit and the revision bumps.
  - Put one W_end + 72 h inside an SAA gap, and show that FINAL still matures.
- **Records.** Write the real per-fit wall times, SHORT and LONG, to `phase3_costs.json`. Recompute the backlog
  estimate from these measured costs.
- **Show the fits are real.** For each checkpoint, show the gtselect/gtmktime arguments, the photon count, the
  livetime, TS_g2 and the flux or UL, and confirm they come from real tool runs.
- **Sanity check against the GRB 261010A report.** Compare with
  `/Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/report/GRB261010A_FermiLAT_search_report_r1.json`
  where the windows coincide. Report it; do not tune anything to match.

## 6. Tests
- Add a regression test for each CONFIRMED and codex finding, named after it.
- Real-file fixtures: copy the GRB 261010A `ph_0000.fits` (89 kB) and `ft2.fits` (429 kB) into
  `engine/tests/fixtures/phase3/real/`. They are public LAT data. Use them in the FITS-fidelity, exposure, SAA,
  GTI-clipping and FINAL tests.
- All existing tests must still pass, or be updated where the §1 design change removes the code they tested.
  List each updated or removed test and why.
- No test calls Fermitools or the network. Step C2 is a harness, not a test.

## Report
Append a "Round 2" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`, and replace its first line
with:

`VERDICT: BUILT|PARTIAL; tests N passed / M failed; real replay GRB261010A K fits, SN-field L fits; live ledger sha unchanged: yes|no`.

The section contains:
- a table of every finding with its status (fixed, moot under §1, or not fixed and why) and its test name;
- the design change;
- the real replay results: per-checkpoint tables and links to the pages;
- the measured costs and the new backlog estimate;
- the remaining ASK_PI items.
