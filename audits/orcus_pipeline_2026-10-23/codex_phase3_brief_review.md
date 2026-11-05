1. **BLOCKER — B1–B3: checkpoint labels do not create checkpoint execution plans.**

   The existing runner would execute legacy channel windows. Supplying a custom plan alone is insufficient: GRB preparation ignores its interval.

   Evidence: [supervisor.py:103](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/supervisor.py:103): `item['plan'] or plan_window(target)`; [pipeline_stages.py:74](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/pipeline_stages.py:74): `tstart_rel=prof['tstart_rel_s'], tstop_rel=prof['tstop_rel_s']`; [profiles.py:24](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/profiles.py:24): `tstart_rel_s=-300.0, tstop_rel_s=1000.0`.

   **Replace B2’s first bullet with:**
   > Each checkpoint has one R5 ledger item and explicit cumulative and per-bin subplans, with exact MET bounds, role, family, preparation profile and plan fingerprint. Add an R5-specific planning and execution path; do not route these items through legacy `plan_window`, channel-fixed GRB preparation, `run_search` or `append_result`. Preparation must consume the subplan’s exact bounds. Select SHORT/LONG by interval duration under §2.2, through additive adapters that preserve legacy profiles and functions. Readiness is recomputed from current evidence, not frozen inside the immutable plan. Test actual preparation arguments for both roles and across the SHORT/LONG boundary.

2. **BLOCKER — B4 and Rules: the proposed daemon would claim the protected legacy rows.**

   Calling the existing supervisor is unrestricted. It would process the 298 queued legacy items, including streams B6 excludes from R5, before newly appended checkpoints.

   Evidence: [supervisor.py:174](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/supervisor.py:174): `self.ledger.recover_running()` followed by unrestricted readiness and claiming; [ledger.py:116](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/ledger.py:116): `WHERE state='queued' ORDER BY id LIMIT 1`; [brief:199](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md:199): “Do not modify or re-plan the 309 existing ledger rows.”

   **Replace B4’s three cycle steps with:**
   > Poll into an event-snapshot registry, reconcile R5 schedules, then run an explicitly R5-scoped supervisor under `supervisor.lock`. Scope readiness updates, recovery and claims to R5-owned items; preserve legacy rows and legacy `run` behavior. Claim eligible R5 work atomically by due time, then the specified GRB priority, then a stable tie-breaker. Polling for R5 must not implicitly enqueue legacy channel jobs. `schedule --dry-run` uses read-only database access without initialization or migration. Demonstrate the cycle on an isolated ledger and assert that every original row remains unchanged.

3. **BLOCKER — B1 due logic and B2 maturity/ENDED: elapsed time and FT2 TSTOP cannot establish FINAL.**

   The brief omits the FT1 horizon and fresh Orcus snapshot requirements. Conversely, reusing phase-2 coverage would prevent FINAL indefinitely because its FT1 horizon is the clipped analysis endpoint. ENDED could also cancel the last checkpoint’s required finalization.

   Evidence: [spec:440](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md:440): “Both horizons are ≥ W_end + 72 h” and “the P0 snapshot post-dates” that point; [product_science.py:48](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/product_science.py:48): `ft1_horizon=stop`; [product_store.py:99](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/product_store.py:99): `required=stop+72*3600`.

   **Replace the due, maturity and ENDED bullets with:**
   > The 12-hour estimate determines when to check availability. PROVISIONAL requires measured FT1 and FT2 availability through the window end. FINAL requires both availability horizons through end+72 h, a successful FT2 re-fetch after that instant, and an Orcus snapshot obtained after it. Persist these receipts separately from clipped analysis-file bounds and pass them into product maturity. Missing evidence remains pending. Register durable finalization work even after the initial fit is done; unchanged canonical scientific inputs permit promotion without refitting, while changed inputs require a new fit revision. Stop adding checkpoints at t_stop, but retain outstanding finalization work and mark ENDED only after it is resolved.

4. **BLOCKER — B2 data reuse: appending into the existing fetch destination would return stale data or overwrite prior inputs.**

   The downloader is neither incremental nor append-safe. The unconditional prohibition on re-downloading also conflicts with FINAL reconfirmation.

   Evidence: [fetch.py:144](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fetch.py:144): an `"ok"` manifest immediately returns `"cached"`; [fetch.py:117](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fetch.py:117): filenames restart at `ph_{i:04d}.fits`; [fetch.py:121](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fetch.py:121): `ft2.write_bytes(...)`; [fetch.py:125](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fetch.py:125): `ph_list.txt` is rewritten.

   **Replace the data-reuse bullet with:**
   > Add an R5 fetch adapter with immutable destinations for each query interval and acquisition revision. Ordinary extension downloads only missing coverage; FINAL reconfirmation explicitly permits fresh acquisition of previously covered intervals and bypasses old “ok” manifests. Assemble versioned photon lists and FT2 unions without modifying inputs referenced by earlier results. Handle all spacecraft chunks, overlapping intervals, duplicate photons, GTIs and boundary ownership explicitly. Cache identity includes exact query parameters, geometry and acquisition revision, not integer-rounded endpoints. Keep raw SHA256 provenance and a separate canonical scientific digest covering events, GTIs, spacecraft data and processing metadata. Test overlaps, retries, row reordering, corrected FT2 data and preservation of prior revisions.

5. **MAJOR — B4 infrastructure failures: a requests-only SSL test misses the actual classifier gap; HTTP error bodies can become cached FITS files.**

   Read-only probes returned `CODE` for raw `ssl.SSLCertVerificationError` and `ssl.SSLError`. The configured retry cap is also six hours.

   Evidence: [supervisor.py:22](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/supervisor.py:22): the INFRA tuple omits `ssl.SSLError`; [fetch.py:118](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/fetch.py:118): `requests.get(...).content` is written without checking HTTP status; [pipeline_config.py:14](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/pipeline_config.py:14): `RETRY_MAX_SECONDS = 21600`.

   **Replace B4’s outage bullet with:**
   > Handle raw `ssl.SSLError`, including `SSLCertVerificationError`, and wrapped requests/urllib transport failures as INFRA at the fetch boundary. The new fetch adapter must check HTTP status before accepting content and must not cache an HTTP error page as successful FITS data. Use an explicit 3600-second retry cap. Test raw and wrapped hostname mismatches, DNS failure, timeout and HTTP 503 during submission, polling and download; assert failed_infra and zero incident/agent launches. Preserve configuration-error classification; do not classify every OSError as infrastructure or disable certificate verification.

6. **MAJOR — B2, B4 and B5: scheduling only new events misses §4.7 revisions and late trigger information.**

   Repeated `Ledger.add` calls do not refresh queued or completed targets. Frozen plans therefore retain outdated photometry, coordinates or fallback T0, including when the asynchronous notice fetch later supplies the approved precise time.

   Evidence: [ledger.py:75](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/ledger.py:75): payload updates occur only in `('new', 'waiting_data')`; [spec:457](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md:457): changed detections require “a new revision of every window, same logical jobs”; [brief:139](/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md:139): detail retrieval happens “outside the poll’s hot path.”

   **Replace B4’s scheduling requirement with:**
   > Reconcile new and previously scheduled events against fresh, hashed input snapshots. Implement §4.7 changes through R5 revisions, preserving frozen prior inputs and the 309 legacy rows. A revised T0 or bracket must update affected R5 plans and merge records under the same logical jobs. Initial trigger-detail retrieval must complete or leave an explicit pending state before precise plans are frozen; transport failure is not evidence that no trigger time exists. Later trigger notices must be reconsidered. Timing conflicts produce a durable non-autofix hold, not an unresolved-source lookup or a daemon-wide exception. Test updates after queued, PROVISIONAL and FINAL states.

7. **MAJOR — B1, B6 and “Read first”: optical clocks and D54 offsets are not fully specified by the referenced R3 document.**

   R3 contains unresolved clock policies and anchor ambiguities. Existing source ingestion supplies first detection, not the physical clocks described there. A class-duration table alone cannot resolve this.

   Evidence: [orcus.py:164](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/orcus.py:164): T0 is `summary['first_det_mjd']`; [R3:37](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_timescales_R3_2026-10-24.md:37): without suitable constraints, “the earlier age is unbounded”; [R3:124](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_timescales_R3_2026-10-24.md:124): “130-day block anchor is not specified.”

   **Replace B1’s `t_stop_for` and bracket bullets with:**
   > Each schedule records its family, clock definition, T0 source, finite uncertainty interval or explicit unknown bracket, and the transformation from §3 window coordinates to scheduler T0. Do not infer an explosion time from first detection or replace a missing bracket with zero. Unresolved clocks or anchors receive an explicit timing hold; continue other supported cases. The D54 table uses window endpoints, including the nova endpoint at peak+35 d and the LFBOT endpoint at +808 d. Document unresolved IIn/TDE anchor transformations instead of inventing them. D55 tests cover exact equality, a bracket spanning multiple rungs, an unknown bracket and a bracket reaching beyond t_stop.

8. **MAJOR — B3: existing automatic products violate checkpoint-specific D56 cadence and rebuild old light-curve bins.**

   One high-TS historical window can trigger maps and spectra at every later checkpoint. The existing LIGHTCURVE path fits every bin again.

   Evidence: [products.py:197](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/products.py:197): escalation uses `max(...)` over all SUMMARY rows; [products.py:203](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/products.py:203): it recursively adds `POSITION`, `LIGHTCURVE`, `SPECTRUM`; [product_science.py:308](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/product_science.py:308): fitting loops over every pair of bin edges.

   **Replace B3’s light-curve and TS-map/SED bullets with:**
   > R5 selects products explicitly and bypasses `build_event(automatic=True)` escalation. Evaluate D56 using the identified current-checkpoint result and cadence, never the maximum TS of earlier checkpoints. Append only the new per-bin fit; retain earlier bins unless their inputs require revision. Store explicit checkpoint edges rather than invoking phase-2 default LC binning. Test that an earlier flagged checkpoint does not trigger deep products at an ordinary later checkpoint, and that advancing one rung does not refit unchanged earlier bins.

9. **MAJOR — B3 history: reusing aggregate SUMMARY records loses per-window maturity and provenance.**

   Existing SUMMARY revisions copy old numerical rows into a record carrying the latest window’s inputs and finality. A history table built from that record can mislabel older results.

   Evidence: [products.py:133](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/products.py:133): previous rows are retained alongside the new row; [products.py:190](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/products.py:190): the aggregate is published with one `inputs` set and one `finality`; [product_policy.py:12](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/product_policy.py:12): the selected row inherits `records['SUMMARY']['finality']`.

   **Replace B3’s history bullet with:**
   > Store immutable result records separately for each checkpoint, cumulative/per-bin role and revision. Each record carries its own interval, plan, input digests, maturity evidence, coverage status, QC and generation time. The event history and aggregate products reference those records; they must not assign the newest window’s provenance or finality to older rows. Keep coverage status separate from maturity. A promotion without refitting creates a provenance/status revision referencing the existing fit. Test mixed PROVISIONAL/FINAL history and ensure a corrected lower-TS revision supersedes its predecessor rather than preserving the larger value.

10. **MAJOR — Rules and module layout: the autofix boundary is unspecified for the new science decisions.**

    Ledger, supervisor, CLI and renderer are whole-file autofix allowances. Putting R5 timing, admission, finality or fit-selection policy there exposes it to automatic repair. The `/usr/bin/true` setting is an operational override, not a protection rule.

    Evidence: [autofix.py:205](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/autofix.py:205): `allowed_plumbing` includes those four modules; [autofix.py:35](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/autofix.py:35): the cached-data smoke hook is `return True`; [spec:698](/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md:698): “Every other file, and every new module, is protected.”

    **Add this exact Rules paragraph:**
    > Preserve protect-by-default autofix behavior. New R5 policy, clock extraction, stream/class mapping, maturity, data assembly and science adapters remain protected; do not expand the plumbing allow-list to admit them. Keep policy out of allow-listed plumbing modules and protect R5 integration code in existing callers from automatic changes that alter scientific behavior. Any such candidate must be held for review. The approved direct T0 edit grants no autofix permission for `orcus.py`. Add rejection tests for the new protected modules and R5 integration changes. Preserve `RUBINLAT_AUTOFIX_COMMAND` handling unchanged.