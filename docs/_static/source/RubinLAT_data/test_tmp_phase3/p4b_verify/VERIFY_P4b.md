VERDICT: CONFIRMED_WITH_FINDINGS

Independent verification completed 2026-11-05 UTC. **V-P4-01 is fixed.** The event-site counter behaves monotonically, product revisions agree across the available representations, and all **15,663 checked numeric occurrences per site** are unchanged from P4. Two inherited presentation gaps remain. The official suite ran once under the strict limits: **585 passed, 240 skipped, 0 failed, 0 errors**; this does not independently establish the builder's 825-pass claim.

## Findings

**V-P4b-01 — minor: available R5 horizons are not displayed.** The stored record [`80000_cum/SUMMARY/r3/record.json`](fresh/data/grb_replay/r5_products/73405e619ed2692feb0b2d11/80000_cum/SUMMARY/r3/record.json) contains `"ft1_horizon": 813727667.0866956` and the same FT2 horizon. Its T0 is `813352628.162212`, so the common horizon is T0+375038.9244835377 s. Yet [the summary page](fresh/data/grb_replay/r5_products/73405e619ed2692feb0b2d11/summary.html) says “Last updated after the LAT data horizon reached T0+80000 s (checkpoint 80000 s), revision r3 (product record)”. Neither recorded horizon value occurs anywhere in its HTML text.

This occurs on **13 R5 pages per site**, including the two immutable map pages. Checkpoint wording is an honest lower bound; it is not the recorded horizon. `engine/product_render.py:327` only reads coverage when `t_k` is absent, and line 328 does not consult R5 `evidence`. This predates P4b, whose report explicitly preserves R5 checkpoint wording, but the verification requirement “the data horizon appears whenever the record has it” is broader. Display the common recorded horizon alongside the checkpoint. Exact page observations are in [independent_audit.json](independent_audit.json) and [findings.json](findings.json).

**V-P4b-02 — minor: a retained check fixture has no catalogue entry.** `AT2026nlu_check/index.html`, `data.html`, `summary.html`, and `image.html` all agree with their manifests at r1, but no catalogue link points to them. This holds in the P4 reference, P4b supplied site, and fresh P4b site. The fixture has `orcus_id: null` and `source_name: ZTF26aayhboi`; the main event has `orcus_id: ZTF26aayhboi`. The shared identity key at `engine/product_render.py:558` and descriptor-preservation condition at line 560 retain the main event's entry.

This is an inherited fixture/index coverage gap, not a mismatched label on an existing link. Give the retained fixture its own catalogue identity, or explicitly exclude it from the all-pages index claim. Five catalogue identities cover six rendered event directories. All **64 existing visible revision labels** across the main and year indexes agree, per site.

## Independent checks

The verifier uses **lxml/libxml2 HTML trees and XPath**, direct JSON fields, archive byte comparisons, numeric field paths, and raw SQLite dumps. It imports neither the builder's validators nor the previous verifier's HTML parser. Rendering invokes the extracted frozen renderer. Stored-data rendering blocks scientific execution, product publication/promotion, pointer reconciliation, and schema installation. No official fixture or runner is used by the independent counter probe.

| Check, per site | Supplied P4b | Fresh P4b |
|---|---:|---:|
| Event directories / bundle pairs | 6 | 6 |
| Event/product page header-footer-manifest checks | 54 | 54 |
| Immutable map header-footer-record checks | 2 | 2 |
| Main/year index revision-label checks | 64 | 64 |
| Record identities matched to raw record hashes | 68 | 68 |
| Embedded metadata byte matches in both archive formats | 12 | 12 |
| Historical map record bytes matched in ZIP | 2 | 2 |
| Legacy headers displaying stored coverage | 27 | 27 |
| Scientific numeric occurrences compared with P4 | 15,663 | 15,663 |
| Numeric differences / unmatched diagnostic payloads | 0 / 0 | 0 / 0 |

All **56 event/product/map pages** have internally consistent revisions. Available product pages use their selected raw record revision; event/data and assembled follow-up light-curve pages use the event-site counter. Missing products retain an unavailable revision. Historical maps use their own immutable record revision. Six event-site revision files remain byte-identical on a second fresh render. Seven separate horizon fixtures cover both FT horizons in either order, MET stop, each single horizon, a null horizon, and honest missing metadata.

## V-P4-01 negative control

The prior evidence was read before testing: `xrtpages_p4_verify/VERIFY_P4.md` states “header `r4`, footer `Revision: 5`”. Our parser confirms those values on P4's AT2026nlu event, data, and light-curve pages. Supplied and fresh P4b event/data pages instead agree at r5; the legacy LIGHTCURVE page agrees on its own r4 record.

The independent probe writes synthetic stored JSON records, invokes each frozen renderer, and parses the resulting HTML. It does not execute measurement stages. Its first three light-curve SVG hashes are distinct on both versions.

| Stored-record transition | P4 event header/footer | P4b event header/footer |
|---|---|---|
| Checkpoint 1000, r1 | 1 / 1 | 1 / 1 |
| Revise checkpoint 1000 to r2 | 2 / 2 | 2 / 2 |
| Add checkpoint 2000, r1 | **1 / 2** | **3 / 3** |
| Revise older checkpoint | 1 / 3 | 4 / 4 |
| Add another product | 1 / 3 | 5 / 5 |
| Revise that product | 1 / 3 | 6 / 6 |
| Withdraw that product | 1 / 3 | 7 / 7 |
| Reverse record order; then unchanged render | 1 / 3 | 7 / 7 |
| Withdraw all records | unavailable | 8 / 8 |

P4b EVENT, DATA, and assembled LIGHTCURVE pages follow this same sequence; the SUMMARY product page correctly remains tied to its latest-checkpoint r1 record. Separate probes exercise changes and withdrawal of **all eight product types**, each advancing the event counter 1→2→3→4. See [p4_probe.json](p4_probe.json), [p4b_probe.json](p4b_probe.json), captured HTML under `probes/`, and [extra_probes.json](extra_probes.json).

## Numbers, source scope, and retained inputs

The numeric comparison covers **66 complete diagnostic numeric payloads plus 2,280 scalar table cells**, totaling **15,663 occurrences**, **4,792 distinct values**, and **27 pages**, per site. Each complete diagnostic payload also matches the numbers in a stored raw record. Traces retain page, payload/row/column, and field paths. Revision labels, render timestamps, hashes, and newly exposed horizon text are presentation metadata, not scientific-number changes.

Full P4→P4b archive hashing finds exactly four changed paths: `engine/product_render.py`, `engine/r5_render.py`, the added `engine/tests/test_p4b_revision.py`, and `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md`. No other source/configuration/test file changes. Inspection of the renderer diffs finds revision selection/state, horizon display, catalogue/bundle metadata, and presentation locking changes. `flux_point()` has identical ASTs. All **127 P4b Python files** still match the worktree and extracted snapshot after verification.

Fresh rendering preserves **644 + 149 + 21 = 814** retained/state files and all three full SQLite dump hashes. Inputs come only from the P4 verifier's frozen `fresh/data/`; its pre-live ledger hash is `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. The current live root was neither opened as a database nor locked. Details: [fresh_identity.json](fresh_identity.json), `baseline/fresh_*.json`, and [baseline/snapshots.json](baseline/snapshots.json).

## Official suite and limits

Exactly one invocation selected all **825** official tests from `engine/tests` and `code/tests`: **585 passed, 240 skipped, 0 failed, 0 errors**, exit 0, pytest **37.19 s** (JUnit **37.146 s**). All **nine V-P4-01 regression cases passed**. `RUBINLAT_FGL` and `RUBINLAT_TEST_PYTHON` were unset at invocation; the suite's ordinary offline catalogue fixture remains intact. Plugin autoload/cache were disabled. The environment shim adds exactly **107,374,182,400 bytes (100 GiB)** to reported total/free disk space; per-test mocks retain precedence.

The brief's strict constraints conflict with several existing tests. A suite-only exception question received no answer, so no exception was assumed. The external collection plugin skipped **216 disposable-Git fixture cases**, **23 loopback-HTTPS cases**, and **one six-child-process case**. The eight-worker test is among the Git-fixture skips. No test source or assertion was edited. This is a coverage limitation, not 240 product failures; the builder's complete 825-pass run remains unverified here. Exact skips: [suite_skips.json](suite_skips.json). Command/environment: [invocation.json](suites/official/invocation.json). Results: [JUnit](suites/official/junit.xml), [log](suites/official/tests.log).

All writes and locks are confined to this verification root. Archive extraction rejected absolute/traversal paths and links. No network, Git write, real Fermitools, or live-root lock was used. Worktree Git use was read-only with `GIT_OPTIONAL_LOCKS=0`; execution-time source Git metadata was intercepted. Workloads fit the six-process cap; BLAS threads were limited to one. Browser layout and external reachability were not tested.

Snapshot SHA256s:
- P4: `dcd3bbd64dcb0f5f24b17972fda05eba97b0d233f641ceba2fe493c6f1e5056d`
- P4b: `b75f2b73bbc84df94d5a46963835005ef6f988f1da7003a3078d4293053f62a7`

Reproduction scripts and per-run logs/arguments are under `scripts/` and `suites/`. Retained bytes are recorded in [verification_receipt.json](verification_receipt.json), below the 2,000,000,000-byte limit.
