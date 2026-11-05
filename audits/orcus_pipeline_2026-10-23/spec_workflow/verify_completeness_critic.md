**Basis.** I read these files in full: `engine/{rubinlat_search,prep,profiles,connector,fetch,fgl_xml,rubinlat_run,paths,regress_sn2017egm}.py` (main tree; `prep.py` includes the uncommitted phase-0 diff), PLAN, B0 and B1. I read these in part:
- the phase-1 worktree `RubinLAT_data/worktrees/orcus-pipeline/engine/{autofix,supervisor,orcus,pipeline_stages,pipeline_config}.py`. This code is uncommitted and codex was still editing it when I read it.
- REPORT_phase0.md, TGT:80-135 and 165-240, PB:25-32 and 58-180, KL:40-48, 95-120 and 144-152, CMP:44-60, 84-92 and 128-140, and FXT:56-172.
- TXT/2403.07975 and TXT/2201.12366, at the lines cited (pdftotext full text available; I read only those lines).
- SkyPortal `main` on GitHub (`models/phot_stat.py`, `handlers/api/source.py`), through a WebFetch summary. This is not v1.4.0, so any claim about what Orcus supports is UNVERIFIED.

I ran no Fermitools, no data-server query and no codex, and read no .env file. Every number tagged (computed) I worked out in this session.

1. **The self-healing agent can change science and the change auto-merges.** | §4.9, §6.9, D14 |
   - The spec's protected list (`profiles.py`, gate thresholds, skill rulings, `.env`) is narrower than what phase 1 is building.
   - The build protects a fixed set of filenames (autofix.py:205-209) and allows every other `engine/*.py` (autofix.py:217-218). That leaves unprotected:
     - `orcus.classify_channel`, which picks grb (1300 s) or sn (365 d) (orcus.py:29-39);
     - `orcus.photometry_summary`, which sets t0 and t_ln (orcus.py:42-54);
     - `supervisor.failure_category`, which decides CODE vs INFRA (supervisor.py:17-23);
     - connector.py, results.py, and every NEW module (P1 deriver, C2–C4, P19, P20).
   - The phase-1 smoke check is `return True` (autofix.py:33-35; B1:72-73), and AUTO_APPROVE = True (pipeline_config.py:9).
   - The agent writes its own reproducer. A patch that catches the exception and returns `no_exposure` or `ul=None` therefore meets "fails on base, passes on patch" (autofix.py:286-291).
   - Any QC check written as an assert or raise is classified CODE and sent to the agent. Examples: free-parameter count (B-17), census closure, n_missing = 0.
   - The D2 canaries exercise only the likelihood. A patch to routing, t_ref, triplet, aperture, null or posttrial code cannot move a canary.
   - **Failure:** an incident in `photometry_summary` is "fixed" by ignoring forced photometry. t_fd shifts for every object, all windows move, the unit tests stay green, and the patch merges automatically.
   - **Fix:**
     - Protect by default: list the files the agent MAY touch (I/O, parsing), and treat new modules as protected.
     - QC failures raise a typed ScienceGateError, which is classified SCIENCE and never goes to an agent.
     - Reject any patch that adds or broadens an `except` clause or changes a status/outcome value.
     - Reject any patch that changes any canonical result JSON (QC flags, status, windows, plan_sha) on fixtures for every product (P1, C2–C4, P7, P19, P20, routing), not only the three likelihood canaries.
     - No AUTO_APPROVE until the cached-data hook exists.

2. **Every autofix merge strands all results, approvals and nulls.** | §6.7–6.9 |
   - `rubinlat_search.py` and `prep.py` are in every result's dependency set. One merge that touches them makes every result CODE_STALE.
   - CURRENT requires that the dependency set is "unaffected by any later commit", so no family-period can close.
   - RELEASE_APPROVED binds the dep_set shas and is "retired when any bound element changes", so every AUTO_ACCEPTED record retires with it.
   - Null libraries sharing that depset are invalidated too.
   - Rerun capacity (computed): the 14% lane is 12,096 s/day, which is 35.6–48.9 LONG windows/day. One month of T2 output (3,360–4,620 windows) takes about 94 days to rerun.
   - At the allowed 10 launches/day (B1:82), the pipeline never gets back to CURRENT.
   - **Fix:**
     - Make function-level exec_set_sha mandatory before autofix goes live.
     - Merge autofixes in scheduled releases rather than continuously.
     - Mid-period, only plumbing commits that are outside every science depset by construction may auto-merge.

3. **The P19 null library has no compute budget, yet every reported p depends on it.** | §2.1 "Reported p", §3.6, §4.4 |
   - The L-fermi allocation already sums to 100% (5 + 1 + 55 + 25 + 14). B2 needs Fermitools (§4.1), so batch work gets 0 s at the design load.
   - One 1000-window cell costs 2.9–3.9 lane-days at 247.5–339.6 s per window (computed).
   - The library is stratified by release × window length × sky stratum × exposure bin. §3.1 has 26 distinct window lengths (my count), and the max-over-ladder libraries multiply this by K.
   - DETECTION on an EXTRAPOLATED p needs library N ≥ 1000 (§3.6).
   - **Failure:** every p_local is EXTRAPOLATED with no measured R, so DETECTION is unreachable.
   - **Fix:**
     - Give the null library a lane share.
     - Reuse P10 off-position profiles across windows.
     - Collapse the strata.
     - Build the libraries before go-live, and write the go-live order into the spec.

4. **The LONG profile has no passing reproduction, and §7 row 10 is stale.** | §7 row 10, M2 |
   - Phase 0 is finished. REPORT_phase0.md:1 says "SN=FAIL": TS 32.19, Γ 2.99 ± 0.39 (REPORT_phase0.md:253).
   - That fails the engine gate Γ ∈ [1.7, 2.6] (regress_sn2017egm.py:72) and also the spec's [1.7, 2.7] (TGT:235-238). The two bounds also disagree with each other.
   - The engine has never run W1, the only F4 decision window (365 d). The driver runs W2 only (regress_sn2017egm.py:32).
   - Under M2, F4–F9 and the LONG side of F10 cannot go live, and the spec has no branch for this case.
   - **Fix:**
     - Choose one Γ gate and record it.
     - Add a W1 run at Γ = 2 fixed as the F4 decision row.
     - Make the PSF-type summed likelihood a blocking decision.
     - Specify a "reproduction failed" route: the family stays cheap-tier or stack-only, and the question goes to ask-pi.

5. **The PI's first stream gets no full-tier analysis.** | §1, §4.2, D5, D6, P22 |
   - PLAN:16-17 starts with the Superphot ZTF group (group 13; B1:18-19).
   - Superphot+ is a photometric ML classifier with five classes (TXT/2403.07975:25-37). Every one of its labels is therefore ML-only, and the spec routes ML-only labels to Z0 (§4.2).
   - F4 and F5 need a "spectroscopic" label and a spectroscopic redshift_origin. Neither is a field Orcus returns: a classification row has only classification, probability, ml, author_name and created_at (B1:20-21), and redshift_origin is often null.
   - The NGSF and SNID-SAGE classifications are not used anywhere.
   - **Failure:** phases 1–3 produce 152 Z0 rows, and F4, F5 and P22 stay empty.
   - **Fix:**
     - Define "spectroscopic" in operational terms: ml = false plus an allow-listed author, or an NGSF/SNID-SAGE row, or a spectrum on file. SkyPortal `main` has `hasSpectrumAfter` (UNVERIFIED on v1.4.0).
     - Give Superphot+ SLSN-I a stack-only route flagged for contamination (12.8% contamination, TDEs included; TXT/2403.07975:1455-1458).
     - Tell the PI before phase 1 runs.

6. **C4 escalations break the ESC union bound.** | §3.1 Gap, §3.3 ESC, §4.5, P5, P8 |
   - The union bound holds only when every window that can escalate is counted in N.
   - C4 picks the best of 38,392 sub-windows in a 2-d bracket (34,559 + 3,455 + 344 + 33 + 1, computed), but it is counted as "1 calibrated scan". ESC then charges the data-selected sub-window as one test.
   - The bracket length has no cap, so a TNS object whose last non-detection is weeks old gets weeks of 10-s windows.
   - The 10-s windows are shorter than the FT2 cadence the mirror holds (cadence UNKNOWN).
   - The sub-day exposure recipe contradicts itself: T1 is "numpy only" (§4.1), but P5 computes these exposures with gtltcube inside the lock.
   - **Fix:**
     - Set p_ESC = p_like × N_subwindows, or calibrate the scan on off-time brackets.
     - Cap the bracket; a longer bracket becomes NO_BRACKET.
     - Write a numpy FT2 × Aeff exposure calculator, validated against gtexpcube2.

7. **Relabelling is an unpriced way around ESC.** | §3.4 "Class changes", §4.7, PLAN:92-93 |
   - A label change creates new family jobs and marks the old ones not-applicable. Orcus labels can be edited by people.
   - Once results are posted to Orcus, or the PI has seen a FLAG, someone can relabel a Z0 object as SLSN-I. It then gets a K = 1 test with no ESC penalty.
   - Marking the old jobs not-applicable after their results are seen also removes tests from the BH set.
   - **Fix:**
     - Freeze the admitting classification (P0 sha plus created_at) before the first LAT product for that object exists.
     - A label created after that point routes through ESC accounting.
     - Not-applicable jobs stay in the denominator.

8. **There is no physical-object identity, so transients are duplicated and re-brightenings are missed.** | §6.3, P1, P21 |
   - The spec says `object_id = orcus:<id>` "never changes". With 8 brokers, one transient can carry a ZTF id, an LSST id and a TNS name; ZTF26aaujcck is also AT 2026kyv. Whether Orcus keeps a separate record per name is UNKNOWN.
   - **Failure:** P21 sums the same photons twice, which inflates TS_stack, and the trials are double-counted.
   - The PB episode rule has been dropped (PB:150-151: a new episode after more than G days below threshold). P1 takes t_fd as the earliest detection ever, so an old host-AGN detection can anchor every window years too early.
   - **Fix:**
     - Deduplicate by position and time before planning.
     - Restore the episode rule.
     - Stacks require unique physical ids and handle overlapping ROIs.

9. **The GCN families have no trigger source.** | F1, F2, C0, P2 |
   - Orcus's GCN events are GBM, EP-WXT, IceCube/AMON and SNEWS, with no Swift (task context). F1 assumes Swift.
   - The ≤ 1° cut (orcus.py:33) leaves essentially EP-WXT.
   - C0 names no GRB catalog. Ho et al. searched the GBM burst catalog, the GBM subthreshold list, the Swift archive and the GCN archive (TXT/2201.12366:446-455). They also computed a chance-coincidence probability (TXT/2201.12366:306-314); the spec does not.
   - F2 has no exclusion for stellar flares or retracted triggers; the FXT sample removed both (FXT:97, 113).
   - **Fix:**
     - Ingest named GRB catalogs as hashed snapshots.
     - P2 computes P_chance for every match.
     - F2 excludes Galactic, stellar and retracted triggers.
     - Recompute the GCN load for EP-WXT only.

10. **The P9 fix list misses three engine behaviours.** | §2.1, P9 |
    - (i) The SHORT path fits with Γ free first (prep.py:109; profiles.py:38). It computes TS without reoptimizing (rubinlat_search.py:265-266) and refits at Γ = 2 only when TS < 25 (rubinlat_search.py:283-294). TS_g2 is therefore never computed for SHORT detections.
    - (ii) `like.flux` and `fluxError` use the default band (0.1–300 GeV per CMP:51) at rubinlat_search.py:278, 280, 355 and 357. The UL uses 0.1–100 GeV (rubinlat_search.py:125-126). At Γ = 2, the energy flux over the wider band is 1.159× higher (computed).
    - (iii) `minuit_ok` is True on both branches and never used (rubinlat_search.py:238-242). `getQuality() >= 0` is the only optimizer-quality condition, so the "covariance present" gate is weaker than the spec assumes.
    - **Fix:**
      - Fit at Γ = 2 first on every path, and store TS_g2 and TS_free separately.
      - Pass emin = 100 and emax = 1e5 to every flux call.
      - Gate on an explicit fit-quality status.

11. **LONG exposure is misaligned with the windows, and the disk plan is infeasible.** | §2.2, P4, §4.8, D16 |
    - Summed daily cubes cover whole UTC days, but windows start at t_fd. A 1-d F6 LONG rung that starts at midday spans two cubes, so its exposure is up to about 2× too large and its flux and UL are biased low.
    - Storage of the daily cubes:
      - A measured ltcube at binsz 1 is 16.5 MB (runs/SN2017egm_W2_r5/ltcube.fits: NSIDE 64, 49,152 pixels × 40 cosθ bins, two tables).
      - At binsz 0.25, assuming pixel count scales as binsz⁻², a daily cube is about 265 MB, or about 97 GB/yr (computed).
      - §4.8 leaves these cubes out: its 1.57 MB/day equals nside-64 × 8 bands × 4 B, which is the exposure maps only (computed).
    - Usable disk is 157 GiB − 50 GiB = 114.9 GB, against 151.2–182.2 GB for the pruned store, 2-yr raw mirror, FT2 and P4 (computed).
    - The pruned store also drops EVENT_CLASS, which the D4 TRANSIENT020E variant needs.
    - **Fix:**
      - Compute partial-day edge cubes for each window.
      - Name the storage volume and size the store before go-live.
      - Keep EVENT_CLASS.

12. **Orcus updates are missed.** | P0, §4.7 |
    - `savedAfter` (orcus.py:142) returns only newly saved sources. New photometry, reclassifications and redshift changes on existing sources wait up to 7 d for the weekly resync, and that resync takes at least 1.9 h.
    - SkyPortal `main` has `createdOrModifiedAfter` and `includeDetectionStats` (handlers/api/source.py). Support in v1.4.0 is UNVERIFIED, and Orcus rejects unknown parameters (B1:26).
    - **Fix:**
      - Test `createdOrModifiedAfter` against Orcus.
      - Stamp the snapshot age in P1.
      - Refuse FINAL when the snapshot is stale.

13. **The capacity numbers are optimistic.** | §4.3–4.4 |
    - **GCN:** F1's 6 windows plus mirrored controls are 12 windows, or 1,181 s/day against an 864 s budget (computed). The spec's 688 s/day leaves the controls out.
    - **SHORT windows:** the 119.76 s cost was measured on a 1300-s window (LOG-GRB). The cost of a 1e5-s window is UNKNOWN.
    - **Fits:** fit time is excluded, but P10 alone needs 240 re-optimized fits per window (80 × 3 Γ, computed), plus P11, the Bayesian UL and 2 controls per object.
    - **365-d windows:** the cost is UNKNOWN.
    - **Latency:** the phase-1 lock is held across prep, search and report (supervisor.py:124-125), so a P0 GCN job waits behind the longest running job.
    - **Fix:**
      - Measure fit and profile time on the canaries, then recompute capacity.
      - Release the lock between tools.

14. **Release changes and stacks create uncounted trials.** | §3.4, §4.7, P19, P21 |
    - "A new release creates new trials", but the spec does not say whether open-period objects are rerun. Any 4FGL, diffuse, IRF or Fermitools release (D19) then either doubles the tests in the period or mixes releases within it.
    - A PROC_VER change re-revises the results but does not invalidate the null library: the library keys have no PROC_VER (§4.7 says "P20 re-derived only").
    - A stack recomputed as members accrue is still counted once, so the repeated looks are not counted.
    - Claims wait for the quarter to close, which delays time-critical classes (novae, nearby CCSNe) by up to 3 months.
    - **Fix:**
      - Change releases only at period boundaries.
      - Add PROC_VER, catalog and diffuse versions to the library keys.
      - Pre-register stack evaluation epochs and count them.

15. **Some products have no recipe, and several duplicate Orcus services.** | P1, P2, F5/F6/F9 t_ref, D5, P17 |
    - **Missing recipes:**
      - There is no recipe for t_peak (F5, F9) or for the explosion estimate (F6).
      - The phase-1 peak is the brightest magnitude in any filter (orcus.py:49).
      - M_peak has no K-correction, extinction or filter rule, but it decides D5.
      - The phase-1 t_ln ignores depth and filter (orcus.py:46-50), against the spec's P1 rule.
      - The P17 verdict "rule" is not stated.
    - **Duplicated services:**
      - SkyPortal `main` already computes first detection (with and without forced photometry), last non-detection, peak per filter and deepest limit (models/phot_stat.py).
      - It also filters sources by GCN localization (`localizationDateobs`, `localizationCumprob`).
      - Fiesta fits light curves.
    - **Fix:**
      - Consume these as snapshot-hashed inputs, with our own derivation kept as a cross-check that flags disagreement.
      - Write the missing rules.

16. **It is unclear what the provenance binds to (worktree vs main).** | §6.1, §6.4 item 8 |
    - The phase-0 r6 gates ran on a dirty main tree: `prep.py` and `regress_*.py` were modified and uncommitted (git status). REPORT_phase0.md:231 cites only d13b110, so these results cannot be bound under tree_dirty = false.
    - The supervisor runs from the live repo HEAD (supervisor.py:117, 161-163), not from an immutable worktree.
    - Every autofix is held while main is dirty (autofix.py:117-119), and main is dirty now.
    - The data root defaults to `<checkout>/RubinLAT_data` (paths.py:20; pipeline_config.py:25-26). A per-commit worktree therefore has no 4FGL file (paths.py:29-30). That crash becomes a CODE incident and goes to the agent.
    - **Fix:**
      - Commit phase 0 and rerun the gates from the clean commit.
      - Pin RUBINLAT_DATA and RUBINLAT_FGL in the run envelope.
      - Run attempts from a `git worktree` checked out at the commit.
      - Make a missing catalog a typed config error, not CODE.

17. **The phase-1 code under construction already violates the spec.** | §3.2, §3.4 |
    - The SN plan is frozen the first time it is "ready" (supervisor.py:96-100), and ready means at least 1 d of data (pipeline_stages.py:26-28). A new object's "365-d" window is frozen at about T0 + 1 d.
    - The default route is still 'sn' (orcus.py:39).
    - These rows go into the append-only results.csv (B1:85-87), and under §3.4 they become trials of record.
    - **Fix:**
      - Tag phase-1 rows as non-science, not trials.
      - Resolve windows from P1, never from the wall clock.
      - Make Z0 the default.

18. **Some delivered classes have no route, and some routes duplicate LAT services.** | §1 Z0/X, F9 |
    - AGN and blazar flares go to Z0. 4FGL associations should be routed to the existing LAT light-curve services (LCR/FAVA; not read this session, UNVERIFIED) instead of rerun.
    - Superphot+ excluded novae and CVs from training (TXT/2403.07975:143-150), so F9 has no label source.
    - Solar-system objects, variable stars and bogus detections inflate the cheap tier and the ESC N.
    - Kilonova and microlensing labels have no route.
    - **Fix:**
      - Write an explicit map from each broker's taxonomy to family / Z0 / EXCLUDE.
      - Send 4FGL-associated positions to an LCR lookup and flag them.

19. **Minor inconsistencies.** |
    - D28 calls weekly-file regeneration UNKNOWN, but PB:31-32 asserts the files are mutable and regenerated after each delivery.
    - The LONG "15° cone" ROI is really a 15° event selection with a 10°×10° CCUBE (prep.py:194-218).
    - **Fix:** reconcile both statements in the spec.