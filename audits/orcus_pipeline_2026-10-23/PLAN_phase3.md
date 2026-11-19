# Phase 3 design memo — 2026-10-25

Written before code. Governing source: external `BRIEF_phase3_followup.md` v2;
its overrides win over the four supplied reviews. Work is confined to this
worktree. All executions use fresh scratch roots, no network or credentials.
The live ledger is read only to copy/hash it as explicitly required by Step C;
the live Fermitools lock is the only live file opened for writing.

## Modules and boundaries

New protected modules: `r5_policy` (ladder, classes, bracket, recipes, cadence,
costs); `trigger_clock` (pure trigger extraction); `r5_state` (additive schema,
anchors, reconciliation, claims); `r5_data` (fetch/merge, horizons, canonical
digests, visibility); `r5_recipes` (floor-free preparation and measurements);
`r5_products` (immutable records, monotone current pointers, history/site);
`r5_runner` (stages and failure boundaries); `r5_daemon` (poll registry, detail
resolution, loop, CLI adapters). No R5 policy enters allow-listed plumbing.
Thin hooks: Ledger R5 insertion, CLI dispatch/read-only status, raw SSL failure
classification, product maturity evidence, explicit R5 resolution, protected
integration guards. `orcus.gcn_target` gets only the approved timing/safe-input
change; localization, routing, circle threshold and profiles remain unchanged.

Verified source quotes: `pipeline_stages.py:74` passes
`tstart_rel=prof['tstart_rel_s'], tstop_rel=prof['tstop_rel_s']`; `fetch.py:118`
writes `requests.get(u_, timeout=1200).content`. R5 bypasses these paths.
Spec:199 defines t_ln as “the latest null-mag row before t_fd with limiting_mag
≥ mag(t_fd), in the same filter as t_fd.” We implement that rule independently
of `photometry_summary`; T0 remains first detection.

## Tables, plans and state

Separate `r5_snapshots`, `r5_events`, `r5_anchors`, `r5_items` and immutable plan
history tables share SQLite with legacy `items` without changing its rows.
`schedule` alone installs the R5 schema under supervisor.lock. Dry-run and
status use mode=ro without Ledger construction. Snapshots retain raw inputs,
SHA256 and acquisition MET. Trigger detail resolutions are durable and keyed
by notice identity, reconsidering newly arrived notices without repeated fetches.

An anchor freezes fractional T0 MET/source/precision, coordinates, class/spec
line, bracket evidence, t_stop, ladder, merge map and snapshot digest. T0,
bracket or material position changes revise every checkpoint; class changes
append or retain surplus rows as not_applicable and reopen ENDED events.
Each checkpoint has explicit cumulative/bin plans and fingerprints; each
window/product has its own logical id and immutable revisions. Readiness is
evidence, not plan content. Items begin waiting_data atomically with the
latency estimate converted from MET to wall-clock retry_at. Claim priority is
GCN PROVISIONAL, optical PROVISIONAL, then FINAL; stable due-time/id ties.
No-data returns do not count attempts. FINAL work survives t_stop. ENDED means
all checkpoints are FINAL, no_exposure, merged or not_applicable.

## Daemon, locks and data

Each cycle polls snapshots, resolves pending eligible trigger details outside
the list loop, reconciles schedules, then runs at most one item per runner
call, checking a signal flag between items. Poll failures are per-event;
list transport errors become heartbeat last_error. SIGINT/SIGTERM only set a
flag; SIGKILL leftovers recover under supervisor.lock. Locks are never nested
on the same path. The runner owns the Fermitools lock and passes lock_held=True.
Replay takes the live lock at top level. Durations use monotonic time; retries
use wall time. Code changes return restart_required and exit 75 after writing
the heartbeat. The plist is a file only, with explicit scratch root, threeML
Python, JSON `/usr/bin/true` autofix, ExitTimeOut and nonzero KeepAlive.

Immutable acquisition directories contain every PH/SC chunk and receipts.
Queries disable astroquery cache and check status/host before accepting bytes;
transport/missing-result-URL failures are INFRA with existing 60 s–6 h backoff.
Ordinary extension starts at min(delivered FT1 GTI STOP, FT2 STOP)−60 s;
geometry/energy stay fixed, using the largest recipe radius. Versioned unions
deduplicate photon ids, union GTIs, and require unique, consistent, contiguous
FT2 rows. A corrected full-window acquisition replaces covered rows for FINAL
comparison, preserving all previous bytes. Coverage gaps are distinct from
zero in-view livetime; visibility uses quality/configuration, theta and SHORT
zenith cuts with prorated row edges.

FINAL requires both delivered horizons through end+72 h, a full-window FT2
re-fetch submitted after that instant, a different query URL and a newer Orcus
snapshot. Evidence goes through the product-store hook. Window digests include
sorted FT1 rows, clipped GTIs, overlapping relevant FT2 columns, PROC_VER,
anchor science inputs and code dependency hash. Unchanged inputs promote by
reference; changed inputs refit only affected windows in fresh directories.

## Products and tests

Every exposed checkpoint fits cumulative and per-bin Gamma=2 measurements and
builds the cumulative IMAGE. The LC references stored bins. Zero counts use
2.9957/E_int, with exact piecewise power-law exposure quadrature; positive
counts have no preparation floor. Zero-livetime bins carry the preceding
cumulative record forward without a revision. Explicit deep products obey
current-checkpoint QC and D56; no automatic phase-2 orchestration or FLASH.
R5 records never enter legacy SUMMARY.numbers.rows or significance verdicts.
History separates finality/outcome, displays validation and K exposed windows,
and current pointers never regress when an earlier window becomes FINAL.

Offline pytest covers oracle ladders, bracket edges, fixture clocks, mixed
ledger isolation, anchor/class revisions, plan arguments, count 0/1/3, limb
exclusion, gaps, duplicate/conflicting increments, immutable inputs, digest
mutations, FINAL receipts, promotion pointers, cadence, outages, locks/signals,
restart, plist and autofix rejection. All 211 existing tests must pass. New
runner tests use toy_repo and explicit stub autofix. Cached replay advances
synthetic horizons across a decade with a no_exposure bin; if raw cached
selection cannot support SHORT, report PARTIAL and distinguish plumbing costs.

## Objections and DESIGN choices

* D53 R3 class windows are deferred: R3:17 says “r2 remains the operational
  baseline until injection validation.” No R3 clock estimator is implemented.
* IIn uses t_fd per v2; spec:233's t_peak−30 d is unresolved. TDE's 130-day
  anchor remains PENDING D50, conservatively held. LFBOT 808 d and nova
  peak+35 d are listed but unschedulable without required clocks/labels.
* DESIGN: decade marks are exactly 1e4, 1e5, 864000, 1e7, 1e8 s; no 1e6 mark,
  overriding the oracle's optional cadence interpretation, not its ladders.
* DESIGN: ±1 s cross-check and 0.5 s fallback precision; transport failures
  remain pending rather than proving fallback. Swift BAT ISOTime is the trigger;
  XRT/UVOT times are excluded. Fermi ISOTime/embedded IVORN and WXT JSON
  `trigger_time` are verified in fixtures; AMON uses event time/IVORN.
  No supplied fixture contains SVOM content. Only recognized content fields
  can be parsed; the SVOM field mapping needs an offline receipt before live
  validation. This limitation must stay visible in the report.
* DESIGN: default holds for unmapped stream/class and NO_BRACKET; alternatives
  are the configurable 10 d floor and 365 d generic ladder, with cost estimates.
  CHIME trigger_time versus trigger_time_inf_freq remains an ASK_PI question.
* DESIGN: duration chooses GRB-r3 SHORT or SN-r3 LONG; SHORT >1300 s and all
  LONG windows are NOT_VALIDATED. No missing SHORT field sources are added.
* R5 overrides D9's FINAL-only rule for long windows, as v2 explicitly directs.
  FINAL full-window reconfirmation is the sole permitted covered-data re-fetch.
  No P19 library exists: measurements and compute triggers make no claim.

## Round 2 implementation plan (2026-10-25)

The round-2 brief supersedes incremental unions and overlays. Each checkpoint
uses one immutable full-window acquisition; photon files pass through an @list.
Only multiple spacecraft files are joined, preserving ColDefs and decoded field
values. Digests and processing versions are scoped to contributing window rows.
SAA/downtime contributes zero livetime; only missing FT2 beneath an FT1 GTI is
a delivery inconsistency. Data waits back off from 900 s to 21600 s.

Event holds preserve item state. Per-cycle bounded claims, startup execution
identity, P3 code reruns, owner-scoped incidents and plan-aware product selectors
replace the defective transitions. QC failures retain diagnostics only.
Protected policy contains hook verification, execution identity and FSSC rate
limiting; legacy hooks delegate without importing policy into plumbing.

Tests use copied real GRB FITS fixtures and no Fermitools/network. The separate
C2 harness copies both supplied archives into a fresh test_tmp_phase3 root and
serializes real tool runs under the live fermitools.lock. Per-fit receipts record
commands, counts, livetime, TS/flux/UL, durations and immutable product links.
FINAL's three-day evidence exceeds the one-day GRB archive; any mocked archive
extension must be explicitly disclosed and cannot be called real delivered data.
