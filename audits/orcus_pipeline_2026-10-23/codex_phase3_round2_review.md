REVIEW: 1 BLOCKER, 5 MAJOR, 3 MINOR; dispositions FIXED 28 / PARTIAL 4 / NOT_FIXED 0

| Finding | Named regression test | Round-1 sensitivity | Disposition and additional evidence |
|---|---|---|---|
| C01 | `test_C01_precise_detail_and_old_cache_clear_imprecise` | Fails | **FIXED.** WXT detail resolution and cached restart also clear imprecision. |
| C08 | `test_C08_FINAL_earlier_mark_does_not_build_deep` | API failure¹ | **FIXED.** Trigger at 20,000 s, restart, then earlier FINAL at 10,000 s builds IMAGE only. |
| C09, R7 | `test_C09_real_QC_diagnostics_get_reason_and_no_LC_marker`; `test_qc_fail_diagnostics_no_crossing_not_override` | Fail | **FIXED.** A raised optimizer exception also becomes `fit_failed`/`QC_FAIL`. |
| C10 | `test_C10_bracket_exceeds_horizon_hold` | Fails | **FIXED.** A 366-day SLSN bracket explicitly holds. |
| C11 | `test_C11_coincidence_fires_once_then_only_later_marks` | API failure¹ | **FIXED.** Removing the phase-2 coincidence retires its deep products. |
| C13, C29 | `test_daemon_claims_waiting_item_once_per_cycle` | Would fail by inspection; old unbounded loop not rerun | **PARTIAL.** Claim-once survives restart, but the wall-time cap does not bound an in-flight acquisition; finding 6. |
| C14, R4 | `test_event_holds_preserve_and_release_all_checkpoint_states` | **Passes**² | **FIXED.** Independent hold/restart/release preserves FINAL and unrelated execution holds. |
| C15 | `test_C15_dirty_change_between_claims_stops_before_next` | Fails | **PARTIAL.** Included-file changes stop claims; omitted dependencies escape identity checking; finding 2. |
| C16, C28, C34, R1 | `test_FINAL_gap_advancing_horizon` | Fail | **FIXED.** A different real SAA gap matures after restarting and advancing the horizon; no query before the latency gate. |
| C17 | `test_snapshots_content_only_and_fresh_receipt` | Fails | **FIXED.** Identical snapshots remain deduplicated across a new state instance. |
| C18 | `test_C18_policy_change_only_affected_events` | Fails | **FIXED.** Changing two unrelated policies preserves the anchor and FINAL state. |
| C19 | `test_C19_execution_set_excludes_tests_renderers_cli` | Fails with old stamp function | **PARTIAL.** Bounded P3 scheduling exists, but dependency coverage and recipe replanning remain incomplete; findings 2–3. |
| C20, R6 | `test_incidents_owner_namespaced_and_global_capacity` | Fail | **FIXED.** Older ownership metadata also remains separated; cross-owner updates are rejected. |
| C21 | `test_legacy_clock_hook_never_mutates_existing_row` | Fails across tested states | **FIXED.** A WXT conflict leaves an existing completed legacy row unchanged. |
| C22 | `test_C22_explicit_r5_requeue` | Fails | **FIXED.** Requeue after restart releases an execution hold without changing another FINAL checkpoint. |
| C23 | `test_C23_live_guard_samefile_case_variant` | Fails | **FIXED.** Symlink and `..` aliases are also rejected without `--live`. |
| C30, C36 | `test_data_wait_backoff_15min_to_6h` | Fail | **FIXED.** Backoff, latency gating and zero attempt increments verified across restart. |
| C33 | `test_C33_fits_fidelity_real_columns_and_values` | API failure; old corruption independently reproduced | **FIXED.** Three shuffled real FT2 chunks preserve columns and values; three photon files preserve the digest. |
| C35 | `test_C35_seam_and_overlay_removed` | Fails | **FIXED under the new design.** Merge/overlay machinery is absent; complete-acquisition reuse survives restart. |
| R2 | `test_window_PROC_VER_only_contributing_files` | Fails before its PROC_VER assertion³ | **FIXED.** Provenance is read from contributing original files; shuffled real chunks preserve the digest. |
| R3 | `test_R3_interrupted_update_rebuilds_stale_dependent_product` | API failure¹ | **FIXED.** Independently tested stale IMAGE, POSITION and SPECTRUM together: all rebuild, with zero SUMMARY refits. |
| R5 | `test_pointers_select_latest_applicable_matching_plan` | API failure¹ | **FIXED.** An anchor move also removes selectors for obsolete plans. |
| R8 | `test_R8_classifications_individual_deduplicated_conflicts` | Fails | **FIXED.** Repeated equivalent IIn classifications map to F5. |
| SAA | `test_SAA_exposure_rule_real_spanning_inside_and_missing_rows` | API failure; old false gap independently reproduced | **FIXED.** Genuine SAA downtime is distinguished from uncovered FT1 GTIs. |

¹ These tests cannot exercise the intended assertion unchanged on round 1 because new APIs or `startup_stamp` are absent. I did not count those API failures as behavioral proof.

² The named hold test uses snapshot times earlier than its initial fixture snapshot. Round 1 therefore returns the old snapshot and never exercises the hold. With chronological timestamps, round 1 leaves both hold and release states `held_config`; the independent round-2 restart variation passes.

³ The round-1 comparison encounters conflicting duplicate photon identities before reaching the provenance assertion.

The suite produced **396 passes and one safeguard-blocked test**, `test_env_file_without_loading_other_secrets`, because the brief prohibits `.env` access. The copied round-1 comparison produced 49 failures and two passes, including the API limitations above. Evidence: [suite log](./pytest_round2_clean.log), [round-1 comparison](./round1_comparison.log), [primitive round-1 checks](./round1_semantics.out).

No network or Fermitools were used. The live ledger still hashes to:

```text
4dc64a0c9fe6f195f1b715b1c2bc56dc84fc1ee03242f171916e685a21d89562
```

All repro commands below run from the supplied working directory:

```sh
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD"
PY=/Users/salim/anaconda3/bin/python3
```

Each invocation of [repro.py](./repro.py) allocates a fresh scratch data root.

**1. BLOCKER — D17 deletion lacks ownership, open-work and product-completeness checks.**

At [r5_data.py:293](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:293), retention recognizes references by receipt pathname, considers FINAL sufficient even when a P3 rerun is pending, and checks only existing cumulative records. At line 315 it unlinks receipt-listed paths without confinement to the acquisition directory or `r5_data/`.

Three reproduced consequences:

```sh
"$PY" -B repro.py retention
```

```text
outside_no_products: deleted=1, legacy_exists=false, current_summary=null
open_P3_reference: deleted=1, input_exists=false,
                   open_state=waiting_data, rerun_pending=1
corrupt_bin_artifact: deleted=1
```

Thus a receipt referencing a legacy `fetch/` file can delete it; a pending FINAL/P3 reference does not protect its acquisition; missing products or a corrupted bin artifact do not prevent deletion. The legacy-path scenario uses an injected receipt entirely inside scratch, not a live file.

**2. MAJOR — The execution set omits code that determines maturity and record identity.**

[r5_identity.py:8](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_identity.py:8) omits `product_store.py`, although the runner imports its `maturity` and product construction uses its digest/cleaning functions. Dirty changes there neither require restart nor change `dep_set_sha`.

```sh
"$PY" -B repro.py identity
```

```text
module=product_store, identity_changed=false
```

The scratch edit replaces `maturity` with a function returning `FINAL`. Git metadata was held constant to isolate the dirty-file check. This is a scientific dependency omission, not a renderer exclusion.

**3. MAJOR — P3 reruns retain obsolete recipe parameters.**

[r5_state.py:130](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:130) returns the old anchor without reconsidering recipes when timing, position and classification are unchanged. [r5_daemon.py:314](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:314) queues code reruns without rebuilding their plans.

Simulating a recipe update that is intended to apply to existing work:

```sh
"$PY" -B repro.py recipe_rerun
```

```text
policy_recipe_zmax=90
queued_plan_zmax=105
rerun_pending=1
state=waiting_data
```

The queued rerun will prepare with the old frozen settings. Applying an approved recipe correction requires explicit plan revision; changing the code stamp alone does not accomplish it.

**4. MAJOR — A corrected delivery does not invalidate other affected checkpoints.**

The comparison at [r5_runner.py:139](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:139) covers only the claimed item. The former invalidation scan was removed without a replacement that schedules affected windows.

The applicable brief still says: “A digest change in an earlier increment revises every checkpoint whose window contains it.” [Source]( /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md:266)

```sh
"$PY" -B repro.py stale_corrections
```

```text
earlier_digest_obsolete=true
earlier_revision=1
original_revision=1
earlier_state=done
rerun_pending=0
```

This runs both checkpoints through `runner.one()`: the later FINAL delivery changes an FT2 row inside the earlier FINAL window, but the earlier record remains selected and unscheduled. The replay’s manually forced, cold-cache DATA_QUAL refit does not test this propagation.

**5. MAJOR — Deep-product retirement misses a surviving later trigger.**

At [r5_runner.py:172](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:172), event-wide retirement runs only when **no** trigger remains. Otherwise only the current checkpoint is reconsidered.

```sh
"$PY" -B repro.py deep_retirement
```

```text
first_trigger=200000
stale_100000_POSITION_current=true
```

An earlier 20,000-second trigger disappears while a 200,000-second trigger survives. POSITION at 100,000 seconds remains current, although it now precedes the first surviving trigger. Removing all triggers works; moving the first trigger later does not fully retire the intervening products.

**6. MAJOR — The cycle cap bounds admission, not cycle wall time or heartbeat intervals.**

[r5_daemon.py:243](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_daemon.py:243) checks the deadline between synchronous runner calls. Acquisition polling permits 2,700 seconds, before considering individual download timeouts.

```sh
"$PY" -B repro.py cycle
```

```text
configured_cap=1800
interval=600
elapsed=2700
heartbeat_times=[0,2700,2700]
exit=0
```

The mocked acquisition advances the injected clock without real waiting. A normal permitted acquisition can therefore exceed the advertised cap and suppress polling/heartbeat updates throughout. Claim-once itself is fixed: a separate two-start probe claimed 27 distinct items per cycle, processed zero waits, and left all attempt counters zero.

**7. MINOR — Dry-run can create SQLite sidecar files.**

[r5_state.py:17](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:17) uses `mode=ro`; SQLite can nevertheless create WAL bookkeeping files.

```sh
"$PY" -B repro.py live_readonly
```

```text
legacy_rows=309
created_while_open=[
  "data/state/ledger.sqlite3-shm",
  "data/state/ledger.sqlite3-wal"
]
ledger_sha_unchanged=true
```

Both files remained after closing the copied-ledger connection. Dry-run is read-only for database contents, but its filesystem footprint is not necessarily empty.

**8. MINOR — Visibility does not follow changed recipe cuts.**

[r5_data.py:235](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:235) selects solely by recipe name and fixed angles.

```sh
"$PY" -B repro.py visibility
```

```text
changed_recipe_zmax90:
  expected_roi_zenith_limit=78
  visibility.status=ok
  visibility.livetime=1000
```

For the **current** SHORT recipe, 93° correctly equals 105°−12°. LONG uses `roicut=no`, so applying that SHORT source-zenith cut to LONG would be wrong. The 65° census cut is explicitly required by [brief B3]( /Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md:184); I am not reporting its existence as a defect.

The defect is parameter drift: a changed `zmax`, radius or ROI-cut setting is ignored by visibility even though preparation reads those settings.

**9. MINOR — Retention cannot finish adapter cleanup after one crash boundary.**

[r5_data.py:297](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:297) skips acquisitions whose raw files are already gone.

```sh
"$PY" -B repro.py retention_crash
```

```text
restart_mid_unlink: manifest=true, resumed=1, after=[false,false]
restart_after_raw_unlink: resumed=0, adapter_remains=true
```

A crash between raw-file deletions recovers correctly using the manifest. A crash after deleting all raw files but before removing the adapter permanently skips that adapter, potentially retaining the joined FT2.

**Live-root footprint**

Let `D=<worktree>/RubinLAT_data`. These are code-derived possible paths, not a claim that every invocation creates every file. Atomic JSON/text writes additionally create temporary `.writing-*` files beside their destinations.

`schedule --dry-run --live`:

- Reads `D/state/ledger.sqlite3` and, if present, `D/state/r5_policies.json`.
- Can create or modify `D/state/ledger.sqlite3-wal` and `ledger.sqlite3-shm`, as reproduced above.
- Performs no DDL, scheduling, credential loading or network calls.

`schedule --live`:

- Opens/creates `D/state/supervisor.lock`; initializes/migrates `D/state/ledger.sqlite3` and its SQLite sidecars.
- Writes R5 snapshots, events, anchors, plans and items; can queue P3 reruns. It does not enqueue legacy jobs.
- Creates `D/state/r5_policies.json` if absent.
- Can write `D/cache/orcus/<request-hash>.json` and `D/state/trigger_clocks/<notice-hash>.json`.
- On polling errors, appends `D/logs/r5_poll.jsonl` and opens `D/logs/r5_poll.lock`.
- Schedule changes can open `D/state/r5_products.lock` and create, replace or remove `D/r5_products/<event-hash>/current/{SUMMARY,IMAGE,POSITION,SPECTRUM}.json`.
- It does not run FSSC acquisition or Fermitools.
- Initialization occurs **before** credential loading; a credential failure can therefore leave schema changes.

Its network calls are GETs to `https://orcusgate.org`:

- `/api/sources?group_ids=13&numPerPage=100&pageNumber=…`
- `/api/sources/<encoded-id>`
- `/api/sources/<encoded-id>/photometry`
- `/api/gcn_event?numPerPage=100&pageNumber=…`
- `/api/gcn_event/<encoded-dateobs>` for eligible unresolved clocks without a cached resolution.

Pagination repeats list calls; retry policy permits up to three attempts per request. Source/detail and photometry cache files are still written with `cache_ttl=0`.

`daemon --once --live`:

- Includes the scheduling footprint above and `D/state/daemon_heartbeat.json`.
- Opens `D/state/autofix.lock`, `D/state/fermitools.lock`, `D/state/r5_products.lock`, and logging locks; appends `D/logs/pipeline_events.jsonl`.
- Writes `D/state/fssc_rate.json` and `fssc_rate.lock`, unless `RUBINLAT_FSSC_RATE_STATE` redirects them.
- Creates acquisitions beneath `D/r5_data/<geometry-hash>/acq_<timestamp>_<id>/`: `ph_*.fits`, `sc_*.fits`, `receipt.json`, `adapter/ph_list.txt`, optional `adapter/joined_ft2.fits`, and `retention_manifest.json`; updates the geometry directory’s `latest.json`.
- D17 deletes acquisition raw files and adapters. **Because finding 1 exists, its deletion footprint cannot currently be bounded to `r5_data/`: receipt-listed external paths can also be unlinked.**
- Creates `D/r5_runs/<item-id>/<uuid>/{bin,cum}/` preparation outputs: `ft2.fits`, `selected.fits`, `gtmktime.fits`, `ltcube.fits`, `model.xml`, `prep_meta.json`, `model_g2.xml`; SHORT additionally uses `model_nogrb.xml`, `diffrsp.fits`, `expmap.fits`; LONG uses `ccube.fits`, `bexpmap.fits`, `srcmaps.fits`.
- Creates run-local `bin_pfiles/*.par` and `cum_pfiles/*.par`.
- IMAGE staging writes `counts.fits`, `psf_1gev.fits`, `image.png`, `image.pdf`.
- POSITION staging can write `model_null.xml`, `model_pixel.xml`, `tsmap_raw.fits`, `tsmap.fits`, `dropout_mask.fits`, `dropout_refits.json`, `localization_model.xml`, `gtfindsrc.txt`, `position.png/pdf`; its SHORT path also modifies the cumulative run’s `model_nogrb.xml` and creates `tsmap_nogrb.fits`.
- SPECTRUM staging creates `band_*/fit.json`, `model_g2.xml`, optional `error.txt`, plus `partial_spectrum.json` and `spectrum.png/pdf`.
- Publishes `D/r5_products/<event-hash>/<tk>_<role>/<product>/rN/record.json` and artifact copies, updates `current.json` and event selectors, and can write `retired.json` and `<tk>_carry.json`. Rendering writes `history.json`, `lightcurve.csv`, optional `lightcurve.png/pdf`, and `index.html`.
- CODE failures can additionally create `D/incidents/<id>/`, `D/logs/autofix_ledger.jsonl` and its lock, and `D/askpi/ASKPI_<id>.md`. Autofix lifecycle paths include `D/autofix/worktrees/`, `D/autofix/verification/`, `state/agent.lock`, launch/completion receipts and agent/test logs. The configured `/usr/bin/true` does not itself perform network work; an arbitrary replacement command has an unbounded footprint. Dirty-worktree checks currently prevent new autofix launch/merge.

Beyond the Orcus GETs, acquisition can make:

- POST `https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/LATDataQuery.cgi`;
- repeated GETs to the returned FSSC result URL;
- GETs for every discovered photon and spacecraft FITS URL under `/FTP/fermi/data/lat/queries/`.

There are no Orcus POSTs or automatic coincidence queries on this path; coincidences are consumed from existing local products. Missing/invalid `RUBINLAT_AUTOFIX_COMMAND` makes daemon refuse before initialization. Undeclared internal Fermitools scratch-file behavior is **UNVERIFIED**, because executing those tools was forbidden.

The shared rate-state probe passed across two processes and a restart: minimum spacing **30 s**, and submit 61 occurred **3,600 s** after submit 1.

**Replay receipts**

Independent readback found no numerical/run-directory mismatch:

- 73 preparations: **65 SHORT, 8 LONG**; **33 GRB, 40 SN-field**.
- Checked **137 product records**, **79 measured SUMMARY revisions**, **156 artifact hashes**, and all **75 current SUMMARY records** against their plans and execution identity.
- FINAL promotions at 1,000, 5,000 and 20,000 s preserve their fit directories and numbers; revisions are respectively **3→4, 3→4, 1→2**, with zero refits.
- The 1,000-second DATA_QUAL correction changes exactly one in-window FT2 DATA_QUAL value in each role, uses new run directories and bumps **4→5**.
- Cost means reproduce **117.040648 s SHORT**, **334.985303 s LONG**, **2.307388 s IMAGE**.
- Archive hashes and both retention manifests agree with their receipts.

The disclosed extension proves mocked FINAL lifecycle behavior, **not native GRB coverage beyond one day**. Its forced corrected-delivery invocation also does not establish automatic invalidation of other checkpoints. Evidence: [replay readback](./replay.out), [validation cross-check](./receipts2.out).

**LONG recipe verdict**

The evidence supports a **recipe/QC limitation**, with no observed wrong-window, wrong-position or wrong-model plumbing.

All eight LONG cumulative runs use the intended bounds, target and counts-cube center **(186.609°, 8.394°)**, and a **24×200×200** cube matching SN-r3. Their XML frees the target normalization plus **seven nuisance normalizations**: Galactic diffuse, isotropic diffuse and five nearby catalog sources. This follows [profiles.py:62](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/profiles.py:62) and the LONG adapter.

All optimizer return codes are zero, but QC fails: six windows have nuisance-bound failures; the 600,000- and 700,000-second windows fail solely on parameter errors. The selected counts range from 633 to 2,270. Weakly constrained nuisance fits over these durations are consistent with those diagnostics. Proving that fewer free nuisances would resolve them remains **UNVERIFIED without a controlled refit**.

The current code correctly preserves these estimates as diagnostics and suppresses their measurement markers. I would not proceed with the write-enabled live commands until the deletion blocker and major lifecycle defects are addressed.