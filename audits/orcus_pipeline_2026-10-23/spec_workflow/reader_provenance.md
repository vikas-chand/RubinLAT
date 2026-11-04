**RubinLAT provenance design: what exists, and what the Orcus→LAT pipeline needs (read-only review, 2026-10-23)**

I wrote no files. I ran no Fermitools, no LAT data queries and no codex. The only things I executed were reads of FITS headers and JSON files. Web pages were read in full through WebFetch, which returns them through a summarizing model; quotes from them are as that tool returned them. arXiv papers cited inside local documents were not read.

## 0. Audit state you start from
- **M0 passed** at run 8: `audits/M0_design/run8/codex_findings.md` (tail, "VERDICT: PASS"); `PROJECT_BRIEF.md:203-205`.
- **M1a never passed.**
  - Run 2 failed with 15 findings (`audits/M1a_contracts/run2/codex_findings.md:5472`).
  - Run 3 never ran because codex hit its usage limit (`run3/codex_findings.md:23`).
  - So the run-3 "fixed" claims in `run3/KNOWN_LIMITS.md:3-30` are unverified.
- **M1b failed at run 4** (`audits/M1b_engine/run4/codex_findings.md:10157`). The run-5 engine (commit e4c7135) was never codex-audited (`audits/split_2026-10-02/BRIEF.md:7`).
- **The code/data split passed** as "SAFE TO COMMIT" (`audits/split_2026-10-02/CODEX_REPORT.md:779`).
- **The scope correction parked `code/`**: "a connector to the brokers not a broker of ourselves" (memory `rubinlat_project.md:77`; `M1b run4/KNOWN_LIMITS.md:65`).

## (1) What to reuse from M0/M1a, and what to drop

**Reuse (concepts plus small pure functions):**
- **Identity levels 2–4.** LogicalJob = (object, channel, profile, window slot). The slot stays stable when the reference epoch is re-estimated. InputRevision is a SHA-256 over canonical JSON. Attempt is a UUID. Sources: `PROJECT_BRIEF.md:89-104`, `code/rubinlat/identity.py:57-113`.
  - The planned Orcus ledger key (orcus_id, channel, window_label) is exactly the logical job (`audits/orcus_pipeline_2026-10-23/BRIEF_phase1_orcus_supervisor.md:37-39`). It lacks the revision and attempt levels; add them.
- **The finality watermark.** A run is FINAL when both FT1 and FT2 horizons reach W_end + T_settle (72 h); before that it is PROVISIONAL (`PROJECT_BRIEF.md:71-77`).
  - The FSSC backs this: the specification permits 72 h, and in practice latency has been about 12 h. (Cicerone Operations page: https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Cicerone/Cicerone_Introduction/Operations.html)
- **Orthogonal status fields:** lifecycle, outcome, revision status, finality (`PROJECT_BRIEF.md:105-114`; `code/schemas/common.defs.json:73-77`).
- **Content-addressed mirror.**
  - Immutable blobs and an atomic temp-then-rename write (`code/rubinlat/mirror.py:93-96`).
  - Retained snapshot maps and a resolver that reads through the recorded snapshot, not the current pointer (`mirror.py:55-82`).
  - Horizon readers (`mirror.py:129-139`).
  - Use it as the store for LAT files and Orcus snapshots.
- **Content-bound versions.** `manifests.version_of()` returns `<release>/<N>+<content12>` (`code/rubinlat/manifests.py:44-54`). Apply the same idea to `engine/profiles.py`, whose release tags ("SN-r3") are hand-bumped strings (`profiles.py:20-22,52-54`).
- **Schemas.**
  - Result fail-closed rules (`code/schemas/result.schema.json:116-167`).
  - Report rule that a superseded revision must name its successor, plus the regeneration block (`report.schema.json:70-129`).
- **Audit-bundle pattern** (`AUDIT_PROTOCOL.md:8-23`). The M1b run-4 MANIFEST shows the right inventory: conda builds, CALDB/IRF/diffuse hashes, fetch inputs, chain products (`audits/M1b_engine/run4/MANIFEST.md:5-100`).
- **Clean-rerun rules.** Freeze the code, then rerun into empty directories. A code edit voids in-flight runs. Sources: `M1b run4/KNOWN_LIMITS.md:148-153` (#20) and `:209-212` (#28); memory `rubinlat_audit_lessons.md:58-63`.
- **The GRB261010A report JSON as prototype.** It already carries revision, supersedes/superseded_by, a data_horizon with query id and FT2 gaps, input_sha256, engine commit, profile and trials (`LATfollowups_search/GRB261010A/report/GRB261010A_FermiLAT_search_report_r1.json`).
  - Gap: its event-local driver scripts (`lat/*.py`) are not hashed. The JSON only says "event-local lat/*.py (engine not modified)".

**Drop:**
- **The broker substrate.**
  - Level-0 RawMessage with Kafka partition/offset keys, promotion, INCOMPLETE/DEAD_LETTERED, and episode hysteresis (`PROJECT_BRIEF.md:78-91,150-164`; `store.py:122-245`; `identity.py:116-167`).
  - The fenced queue with depth cap (`store.py:335-447`).
  - The Avro gate and Rubin packet fixtures.
  - Orcus is now the system of record for alerts. A single-host file lock replaces the queue (`BRIEF_phase1:48-49`).
- **Keep from level 0 only three ideas:** receipt time, source identity, and a payload hash. Do not keep `store.enrich_resolve`, which overwrites the payload in place (`store.py:165-168`).
- **`code/manifests/PROFILE_*-r1.yaml`.** They contradict the engine actually run:

  | Setting | YAML (`PROFILE_SN-r1.yaml`) | Engine (`profiles.py`) |
  |---|---|---|
  | zmax | 90 (`:17`) | 100 (`:55`) |
  | UL method | profile (`:39`) | Bayesian calc_int (`:67`) |
  | 4FGL field radius | 20° (`:34`) | 15° (`:60`) |

  Two configuration sources is the FXT B-22 failure ("text from one tree, tables from another", `FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md:715-750`). Keep one source.
- **The M1a episode constants.** They were never reconciled with the brief: `identity.py:127` uses 60 d for SN, while `PROJECT_BRIEF.md:152` defaults to 30 d.

## (2) Recommended provenance record, per product
**Shape.** Each product gets a sidecar `<product>.prov.json`. A matching line goes to an append-only events log, using the Two_Breaks envelope:
- `event_id`, `utc`, `primitive`, `phase`, actor;
- inputs/outputs as {path, sha256};
- verdict;
- a provenance stamp: model_id, harness, session, git_head, tree_dirty.

Sources: `Two_Breaks/dev/action_event.py:68-102`, `dev/provenance_stamp.py:38-49`. **The supervisor fills every field at stage end. The agent never fills them.**

**Product types:**
- **A. Orcus snapshot.**
  - `orcus_obj_id`, `tns_name`.
  - `fetched_utc`, `api_base`, endpoints used.
  - The canonical JSON of the consumed fields (ra, dec, redshift, redshift_origin, classifications[] with probability/ml/author/created_at, photometry rows) and its `snapshot_sha256`.
  - The endpoints and fields are listed at `BRIEF_phase1:16-23`. Orcus `t0` is null so far (`:20-21`), so T0 must be derived by our code.
- **B. Trigger facts** (derived from A).
  - `t_first_det_mjd`, `t_last_nondet_mjd`, seed RA/Dec, channel, the admitting classification row, and its time scale.
  - `deriver_version` (content hash of the derivation function), `snapshot_sha256`, `facts_sha256`.
- **C. LAT data snapshot.**
  - Query parameters (RA, Dec, radius, MET window, energy range), `query_id`/URL, `fetch_utc`.
  - Per file: path, sha256, bytes.
  - Per file: a **content digest** of the EVENTS and GTI data blocks, plus header facts `PROC_VER`, `PASS_VER`, `CREATOR`, `DATE`.
  - Horizons: FT1 last event, FT2 last STOP.
  - FT2-vs-FT1-GTI gap check, following `GRB261010A/lat/data_audit.json` and B-51 (`BUG_CATALOGUE.md:1784+`).
  - I read the cached GRB 090902B files:
    - FT1: `PROC_VER=305`, `PASS_VER=P8R3`, `CREATOR=photonDatabase v7.0.3`, `DATE=2026-07-31T12:40:24`, `FILENAME=L260731124022F357373F21_PH00.fits`.
    - FT2: `PROC_VER=310`, `CREATOR=spacecraftDatabase v7.0.3`.
  - Today `fetch_manifest.json` records only name, query_url, status, file paths, chunk count and dest (`engine/fetch.py:126-128`): no hashes, no parameters, no horizon.
- **D. Intermediates** (ltcube, expmap, srcmaps, model.xml).
  - Tool, full parameter set, input hashes, `fermitools` version/build, output hash plus data-block digest.
  - A shared intermediate is keyed by these values.
- **E. Result** (one per window per analysis: likelihood, TS map, triplet).
  - **Identity:** `logical_id`, `revision_fingerprint`, `attempt_id`.
  - **Window:** label, resolved MET start/stop, and `t_ref` {value, kind, source field, scale}.
  - **Effective coverage**, i.e. what the analysis actually read. Today the GRB triplet declares ±3 d (`rubinlat_search.py:500-501`) but runs on an `ft1.fits` cut to T0−300..+1000 s (`prep.py:121-124`, `rubinlat_search.py:563`).
  - **Inputs:** data snapshot id from C; catalog, diffuse and iso files by sha256; CALDB files by sha256 (the inventory at `M1b run4/MANIFEST.md:54-65`).
  - **Config:** profile release plus the content sha of the resolved dict, overrides, `ul_method`, TS dof, and the detection threshold with its σ computed. The code says "5-sigma gate" (`rubinlat_search.py:114`); at 2 dof that is 4.63σ (`lat_compare_report.md:47,157`).
  - **Code:** git commit; `tree_dirty`, where dirty means refuse; driver-script sha; and a **dependency set**: sha of every engine module on the import path, discovered by walking imports transitively as `Two_Breaks/dev/dep_shas.py:1-40` does.
  - **Environment:** conda explicit-lock sha, fermitools and fermitools-data versions/builds, python, numpy, astropy/erfa, platform.
  - **Execution:** PFILES directory and the sha of its `.par` files (the run-4 audit found effective `.par` unpinned, `codex_findings.md:10209`), optimizer and ftol, RNG seeds, start/end UTC, host, log path and sha, exit status.
  - **Outputs:** path, sha256, bytes.
  - **State:** outcome, finality, revision status, supersedes/superseded_by.
- **F. Report** (JSON/MD/PDF).
  - The result ids it renders, the template/renderer sha, a regeneration command, and a discoverable name (`event_FermiLAT_type_rN`, memory `discoverable-filenames.md:11-13`).
- **G. Approval.** The `APPROVALS.json` stamp: status, by, utc, opener, and products[] with {path, sha256, bytes, manifest_version, step}.
  - Example: `GRB260924A/sweep106/APPROVALS.json`, step "0a".
  - Under auto-approve, `by` is the policy id and its version, not a person.
- **H. Incident/autofix.** Signature, bundle hashes, base commit, patch commit, test id, bug-catalogue entry id, plus the list of affected product ids (see §6).

## (3) Identity and versioning for updating Orcus alerts and incomplete windows
**Layers:**
- **Object** = Orcus obj id. It never changes.
- **Snapshot** = A. A new hash is recorded on every poll in which a consumed field changed.
- **Trigger facts** = B. A change in B is what triggers re-planning.
- **Logical job** = (obj, channel, profile release, window label).
- **Revision** = SHA-256 over {seed position used, t_ref value, resolved window, data snapshot id, profile content sha, catalog/diffuse/CALDB shas, **code dependency-set sha**, env lock sha}.
  - The M1a fingerprint has no code or env fields (`identity.py:73-78`). Add them, so that an autofix produces a new revision automatically (§6).

**Update rules:**
- **New earlier detection or new last non-detection:** t_ref moves, so every window of that object gets a new revision. The logical jobs stay the same (`PROJECT_BRIEF.md:92-95`).
- **Position change:** new revision. The materiality threshold is UNKNOWN; it is the PI's to set.
- **Classification label change:** this changes the channel or class windows, so new logical jobs are created. The old class's jobs are marked not-applicable and kept.
- **Probability-only change:** no rerun; it is recorded in the snapshot.
- **Redshift change:** no change to LAT inputs, so it creates a report revision only. Record the conflict instead of resolving it silently; for example ZTF26aaujcck has FLEET II-SLSN at p = 0.575 with z = 0.03.
- **Trials.** A revision caused by data completeness is the same hypothesis, not a new trial. The reported value is the FINAL revision of the frozen window, never the maximum over revisions (Eric: "penalty trials are enormous").

**Incomplete windows:**
- **Today the window end depends on the wall clock.** The SN window ends at min(T0+365 d, now − 12 h) (`engine/rubinlat_run.py:85-87`), and the run slug embeds that end (`:95`).
  - Real consequence: the same object was fetched twice on 2026-07-31 into `RubinLAT_data/fetch/170587117705494629_sn_804161276_807166430` and `DIA170587117705494629_sn_804161276_807167094`. The ends differ by 664 s (computed), and nothing links the two.
- **Fix:**
  - The window is defined only by the trigger facts.
  - A truncated run is a PROVISIONAL revision with a coverage fraction.
  - The scheduler waits for measured horizons, not wall-clock time (`PROJECT_BRIEF.md:71-73`).
  - FINAL needs horizons ≥ W_end + 72 h **and an FT2 re-fetched after that point**, because DATA_QUAL is set after the fact and new spacecraft files "supersede the original files" (https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/bti.html).
  - 2026 precedent: after the March 2026 S3DF migration, quality flags were not propagated into spacecraft files. The FSSC announced the fix on Jun 5, 2026 (https://fermi.gsfc.nasa.gov/ssc/news/2026/).
- **The fetch cache must be keyed by query parameters plus horizon.** Today any prior "ok" manifest in the destination directory returns "cached", whatever the parameters, and late data are never fetched (`fetch.py:97-101,141-145`).
- **Data identity is two-level.**
  - The file sha binds the product, but every query mints new `DATE`/`FILENAME` header cards (FT1 header above).
  - A 2022 server re-ingest changed "file ordering, some FITS header values, and the checksums" (https://fermi.gsfc.nasa.gov/ssc/data/analysis/DataServer_caveats.html).
  - So the "same data?" question is answered by the data-block content digest.

## (4) Immutability rules
1. **Write-once run directories:** `runs/<obj>/<logical>/<rev12>/<attempt_uuid>/`, created with `exist_ok=False` (pattern at `Two_Breaks/dev/determinism_probe.py:23`). Never use hand-edited tag constants; the r5→r6 tags today are edited constants (`git diff engine/regress_*.py`; `BRIEF_phase0_iso_edisp.md:27-29`). Human labels (r1, r2) map to revisions in a registry.
2. **No skip-if-exists outside content-addressed caches.** Today `prep.py` reuses any existing intermediate (`:116-158,189-243`). That produced "fit-only reruns over products built by an earlier code revision" (`M1b run4/KNOWN_LIMITS.md:148-150`).
   - A shared ltcube must be keyed by (FT2 digest, GTI digest, zmax, binning, tool version).
   - GRB prep uses `roicut="yes"` (`prep.py:128-129`), so its GTI and ltcube depend on position. Only SN (`roicut="no"`, `profiles.py:57`) can share an ltcube across positions; this qualifies the "share the expensive products" idea at `notes/HANDOFF_2026-10-03.md:38-39`.
3. **Raw inputs** (Orcus snapshots, FT1/FT2, catalogs) go only into the content-addressed store (`mirror.py:1-14`). Nothing is mutated in place.
4. **Append-only logs**: pipeline_events, autofix_ledger and results.csv, each written with a single O_APPEND write (`action_event.py:93-102`).
   - A correction is a new row with `supersedes`; the "current" view is derived.
   - Add `revision_fingerprint`, `finality`, `data_snapshot_id` and `profile_sha` to the planned columns (`BRIEF_phase1:84-87`).
5. **Approvals are never deleted.** They are retired by stamping `superseded_by` (`Two_Breaks/dev/approval_currency.py:12-13`; NR-68 at `dev/ai_guides/AgentArchitecture.md:143`). Repairs keep `original_before` (NR-79, `:154`).
6. **Products carry their own provenance.** Today `GRB090902B_r5/gate.json` has no commit and no input hashes; its keys are listed in the run directory. FXT B-22 says to "stamp the tree into every derived artifact".
7. **Finality changes are logged events**, not silent in-place updates (counter-example: `store.py:320-324`).
8. **Posting to Orcus (later): keep our own store as the system of record.** I read SkyPortal's `main` branch, not v1.4.0:
   - Results are joblib files on disk (`skyportal/models/analysis.py` `save_data`).
   - `calc_hash` is `joblib.hash(self.filename)`, which hashes the path, not the content.
   - `AnalysisService.version` is per service, and `WebhookMixin` has no per-result version.
   - So embed the full E record inside each posted result payload.

## (5) Rerun-determinism checks, and known sources of nondeterminism
**Checks:**
- **D1, same-tree rerun into a fresh directory.**
  - Compare canonical JSON byte for byte, compare FITS **data blocks** per HDU, and compare headers excluding `DATE`, `CHECKSUM`, `DATASUM` comments and `HISTORY` paths.
  - The split audit did exactly this. It got byte-identical gate.json, report.json and report.md, with TS = 3279.785282101896 (`CODEX_REPORT.md:19-21,296`).
- **D2, golden canaries** (GRB 090902B, SN 2017egm, empty field), compared at full precision with float.hex (`CODEX_REPORT.md:17`). Run D2 after every autofix merge, as plan §6 requires (`notes/orcus_LAT_pipeline_plan_2026-10-23.md:59`). Phase 1 defers it to phase 2 (`BRIEF_phase1:72-73`).
- **D3, mutation-test the checker**: perturb one input and confirm the check fails (B-40, `BUG_CATALOGUE.md:1282-1320`).
- **D4, cross-platform: UNKNOWN.** The lock is osx-64 only, and the Dockerfile does not copy `engine/` (`CODEX_REPORT.md:377`).
- **D5, TS maps:** run the smoothness rule and multi-start refits (memory `gttsmap-silent-dropouts.md:26-35`).

**Known sources of nondeterminism:**
1. **Volatile FITS header cards**: DATE, CHECKSUM, DATASUM comments, HISTORY (`CODEX_REPORT.md:296`).
2. **Server files change per query and per re-ingest** (FT1 header above; DataServer_caveats).
3. **Mutable upstream data.**
   - The current-week weekly file is "regenerated by the FSSC after every data delivery", and reprocessing changes filenames. That page is archived and was last updated 2019 (https://fermi.gsfc.nasa.gov/ssc/data/analysis/scitools/LAT_weekly_allsky.html).
   - DATA_QUAL is set retroactively (bti.html).
   - FT2 flags can miss an outage that FT1 GTIs record (B-51).
4. **The wall clock** in window definitions (`rubinlat_run.py:85-87`; `fetch.py:60-62`).
5. **PFILES state.**
   - The shared `/tmp` default carries state between runs (`rubinlat_search.py:36-51`).
   - Syspfiles are copied only if absent (`:48-51`).
   - Concurrent jobs write `.par` files into one directory (B-20, `BUG_CATALOGUE.md:635-674`).
6. **Stale intermediates reused** (`prep.py`, rule 2 in §4).
7. **Shared filenames under concurrency**, e.g. the model.xml race (B-20).
8. **Optimizer choice and starting point.**
   - gttsmap uses MINUIT with ftol 1e-3 (`rubinlat_search.py:407`); the likelihood uses NewMinuit (`:181,264`).
   - MINUIT and NEWMINUIT disagree at 34 TS-map pixels, and fits fall into a norm = 0 local minimum (`gttsmap-silent-dropouts.md:21-25`).
   - `model_fitted.xml` is written back for downstream steps (`:301,363`).
9. **RNG:** the gtobssim injection seed is 20260731 (`M1b run4/KNOWN_LIMITS.md:43-47`). Record every seed.
10. **Software version** changes behaviour.
    - fermitools is 2.2.0 here; the reference paper used 2.4.0 (`KNOWN_LIMITS.md:79-84`).
    - The `apply_edisp` placement is under test now (`audits/orcus_pipeline_2026-10-23/model_attribute_diff.json`).
    - Fermitools 2.5.3 shipped on Jul 31, 2026 with a source-map bug fix (FSSC news 2026).
11. **Catalog revisions.** 4FGL-DR4 went through v32→v35 between Jul 2023 and Jul 2024 (https://fermi.gsfc.nasa.gov/ssc/data/access/lat/14yr_catalog/). "DR4" alone does not identify the file; hash it.
12. **Leap-second/IERS tables:** none were downloaded in the split rerun (`CODEX_REPORT.md:320`). Record the astropy/erfa versions. Whether any code path fetches IERS data is UNVERIFIED.
13. **Floating-point summation order** when FT1 row order changes: a hypothesis, not measured.

## (6) How an autofix commit changes the provenance of earlier and later results
- **Every result binds to:** commit + clean tree + dependency-set shas + driver sha (§2-E). Products bind by hash and generators by commit (`Two_Breaks/dev/action_event.py:18-19`; NR-29 at `AgentArchitecture.md:104`).
- **For autofix commit C, which changes file set F, check each existing result R:**
  - **F ∩ deps(R) empty:** R stays current. The currency reader records "unaffected by C".
  - **F ∩ deps(R) not empty:** R becomes CODE-STALE. Because code is in the fingerprint, the rerun is a new revision R′. Compare R′ with R under D1:
    - **Equal:** R is reconfirmed under C, and its approval stays.
    - **Different:** R is superseded, its approval is retired (NR-68: product bytes changed), and R′ needs a new approval.
  - Re-check all successful results that ran through the patched function, not just the crashed alerts. A bug that crashes on one input can silently mislead on another. The agent's "earlier runs through the same code" list (`BRIEF_phase1:64-65`) should come from the dependency sets, not from prose.
- **Crashed attempts** stay as FAILED attempts with the incident id. The parked items rerun from scratch as new attempts or revisions (plan §6).
- **In-flight attempts:** to avoid voiding them (`KNOWN_LIMITS.md:209-212`), run every attempt from an immutable checkout of its commit (a worktree), so a merge cannot change code under a running job.
- **Path-based protection is not enough.** `profiles.py` is protected (`BRIEF_phase1:70-71`), but `prep.py` changes science too: the `apply_edisp` move is in `prep.py:87`. Hold any patch that changes a D2 golden number, whatever path it touches.
- **Auto-approve** stamps `by: "auto-approve policy v<N>"` with NR-68 semantics.
- **Lesson and incident ids** are allocated once from the shared ledger (NR-65, `AgentArchitecture.md:140`). The incident records the commit of the bug-catalogue file it added to.