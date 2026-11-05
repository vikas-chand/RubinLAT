# Brief, phase 3 round 5: fixes from the round-3 review

Same worktree and rules as rounds 1–4:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- Round 4 is complete ("Round 4" section of `REPORT_phase3.md`; snapshot `phase3_round4_worktree.tar.gz`, sha
  prefix `2f68129a90b2dc35`). Build on it.
- Scratch root, no network, no commits.
- One Fermitools process at a time, under the live `fermitools.lock`.
- The live ledger sha must stay `4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562`.
- The round-4 provenance rule applies: finish code changes before the C5 fits, and run every fit under the final
  source.
- Do not modify round-3 or round-4 evidence. Put replay output under `round5_replay/`.

## Inputs
- **The review (35 findings, each with a verified repro):**
  `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round3_verify.json`.
  - Each finding has a summary, scenario, repro path and command, suggested fix and a verifier verdict.
  - It was run on the round-3 snapshot (`phase3_round3_worktree.tar.gz`, sha prefix `8dc7197481a78ef2`).
- **Repro files:** `phase3_round3_review_repros.tar.gz` in the same directory.
  - Extract it into scratch. Repros import `engine` from `PYTHONPATH`.
  - Re-point them at the round-4 worktree to confirm each defect still exists before you fix it.
- **Claude's adjudication** is in the JSON's `claude_adjudication` block. Claude re-read the code for three majors
  and promoted two minors.

## Required: major fixes
Each fix needs a regression test built from the review repro. The test must fail on the round-3 snapshot and pass
after the fix.

| # | Finding id | What must hold after the fix |
|---|---|---|
| F1 | `daemon-1` | A running daemon re-reads the saved policy file and `RUBINLAT_R5_POLICIES` every cycle. A change made while it runs is never reverted. CLI-explicit values stay separate from the merged view. |
| F2 | `state-offgrid-extension-reverted-next-poll` | After a horizon extension, an unchanged payload creates no new anchor revision. The old off-grid endpoint and the earlier bin edges stay fixed on every later poll. |
| F3 | `state-coincidence-trigger-moves-later` | `coincidence_trigger_tk` never moves later while an earlier recorded match identity still matches. Fire-once is keyed on the GCN event, not on its localization version. |
| F4 | `state-coinc-deep-withdrawn-at-final` | The current first-trigger checkpoint keeps its cumulative fit and deep products through FINAL, P3 and `delivery_changed` reruns, even when its bin is unexposed. |
| F5 | `state-render-failure-reclassifies-final` | Records and pointers store data-root-relative paths. A render failure is logged and never changes checkpoint state or aborts reconcile. Relocating the data root keeps every page renderable. |
| F6 | `acquisition-dead-pending-forever-starves-final` | A pending FSSC query has an age bound and fails on a 4xx or failed-query page, and is then resubmitted as a counted attempt. One item cannot spend a whole cycle budget polling. A deferred `query_pending` cannot starve FINAL or rerun claims. |
| F7 | `acquisition-final-uses-older-delivery-than-provisional` | FINAL never uses a delivery older than the provisional one. If none qualifies, it submits a fresh refetch. |
| F8 | `deletion-1` (promoted) | A partly cleaned run is never reused. Re-prepare whenever `run_manifest.json` exists or any recipe input is missing. Binned vs unbinned comes from `prep_meta.json`, not from whether `ccube.fits` exists. Cleanup deletes the sentinel first. |
| F9 | `daemon-3` (promoted) | The science identity covers the 4FGL catalog file, the diffuse templates, the IRF/CALDB version and the Fermitools version. A change takes the same bounded P3 path as a science-code change, and each record shows the values used. |

## Required: the C3 correction did not test the data path
Claude found that the planted C3 FT2 correction (row at MET 813356664.6, DATA_QUAL 1→0) is 83.9° off-axis. It
changes no photon count and no in-view livetime, so C3 never showed that a FINAL refit uses corrected FT2 rows.

**C5 replay** (scratch root, mock FSSC, real fits):
- Plant the correction on a GRB FT2 row inside the 5000-s bin that is in view. The source must be under 65°
  off-axis and the ROI-zenith cut must pass, e.g. the row near T0+4650 s at 58.8°. Report the row's MET, θ,
  zenith and LIVETIME.
- Run the FINAL refits it queues.
- Show these changes, with before/after values:
  - the bin and cumulative in-view livetime drops by that row's prorated livetime;
  - the exposure changes;
  - every carry follows the revised record.
- Report the fit count and wall times.

## Required: round-4 follow-ups (Claude's round-4 verification)
Evidence: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/claude_phase3_round4_verify.json`
and the scripts and outputs in `claude_phase3_round4_verify/` beside it.

**R4-1: the MEDIUM free-index refit has never run on real data.** No C4 fit reached TS_g2 ≥ 10 (maximum 1.11).
The refit in `engine/r5_recipes.py` calls the kernel again with `out=wd`, so `fit_g2` rewrites `model_g2.xml`
(`engine/product_likelihood.py:156`) after the Γ=2 pass.
- Change the R5 adapter so the refit cannot replace the Γ=2 `model_g2.xml` that the record hashes. The protected
  kernel stays unchanged.
- Exercise it with real fits on a scratch root. Put a synthetic target within 0.1° of a 4FGL source near the centre
  of the SN_field archive, so the 0.1° exclude radius removes that catalog entry. The archive holds photons only
  within 15° of RA 186.609, Dec 8.394. 4FGL J1223.5+0818 is about 0.7° from the centre. Measure it, and choose a
  source and a MEDIUM window where TS_g2 ≥ 10.
- Report TS_g2, TS_free, the index and its error, the sha256 of `model_g2.xml` before and after the refit,
  `model_free.xml`, the record fields and the page display. Also give the fraction of the ROI that falls outside
  the archive circle.

**R4-2: the frozen background omits solar emission. Record and flag only, with no science change.** This needs a
PI ruling first. Claude measured four 864000-s or shorter windows in the SN_field:

| Sun–target distance | Predicted / observed counts | 2ΔlnL when Gal and Iso are freed |
|---|---:|---:|
| ≥154° | 1.03 | 0.6 |
| ≥105° | 1.07 | 2.9 |
| 14.5–22.5° | 0.93 | 5.4 |
| 10.3–12.0° | 0.74 | 33.9 |

Do not change any recipe, cut or model. For every fitted window:
- Record the minimum Sun–target separation and the livetime-weighted mean Sun–target separation over the window's
  good time. Compute both from the FT2 `RA_SUN`/`DEC_SUN` columns. If astropy is used for the Sun or Moon anywhere,
  the nearby body goes first: `get_sun(t).separation(src)`. The reverse order is wrong (bug catalogue B-39,
  `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`).
- Put the values on the event page.
- When the minimum is below the policy value `sun_flag_deg` (default 25), show: "Sun within N° of the target
  during this window; the background model omits solar emission."
- Recompute both values at FINAL.
- Test with three hand-checked FT2 epochs.

## Required: every other finding gets a disposition
For each of the remaining 26 findings, either:
- fix it with a regression test, or
- reject it in one line with evidence: a command and its output, or a file:line showing it cannot happen.

Fix at least these, because they cost little and affect live operation:
- **Disk errors:**
  - `disk-1`: ENOSPC becomes `disk_low`, not CODE;
  - `disk-3`: `DiskLow` raised inside measurement becomes `waiting_data`/`disk_low`;
  - `disk-5` and `daemon-6`: every environment config error (min-free-GB, autofix argv, credentials, interval)
    is validated at startup and exits 78 with a `configuration_error` heartbeat;
  - `daemon-8`: reject NaN and infinite intervals.
- **Cleanup and re-preparation:**
  - `disk-2`: a startup and periodic cleanup sweep;
  - `disk-4` and `deletion-3`: one re-preparation per window per claim, with records naming the run directory
    actually used.
- **Pending queries:**
  - `acquisition-hard-kill-loses-pending`: recover `pending.json` from disk;
  - `acquisition-sibling-checkpoints-duplicate-submits`: pending is shared per event and geometry;
  - `acquisition-abandoned-pending-dirs-never-reclaimed`.
- **Symlinks** (`deletion-2`, `deletion-4`): a symlinked `r5_data` or `r5_runs` is either supported end to end
  through one resolved root, or refused at startup as a configuration error. It must not leave a silent
  per-claim failure.
- **Orcus cache** (`daemon-7`): no cache writes when the TTL is 0.

## Tests
- All existing tests pass. Run `engine/tests` and `code/tests` together.
- Every new regression test is named after its finding id.

## Report
- Append a "Round 5" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`.
- Include a disposition table of all 35 findings plus the C3 correction item, R4-1 and R4-2. Columns: id, status
  (fixed/rejected), test name or rejection evidence, file:line.
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed; review items fixed F / rejected R of 38; C5 fits K; live ledger sha unchanged: yes|no`.
- Regenerate the live footprint table for the three live commands on copied roots, as in round 3.
