VERDICT: PARTIAL; tests 211 passed / 0 failed; products built for AT 2026nlu and SN 2017egm

# Phase 2 local products service

The local service, both cached demonstrations, final reports/site, measured costs,
and owned-file retention are complete. PARTIAL describes the remaining science
validation and unavailable evidence, not a running job: precision binned
localization is unresolved, several spectral fits fail QC, one Bayesian band UL
is unavailable, and live coincidences were deliberately not queried offline.

Step A was written before code: `PLAN_phase2.md`, 849 words. Work stayed inside
this worktree. No network, downloads, Orcus POST, modification of the queued
ledger rows, or commit to this checkout occurred. The external SN reference run
was read only. The pre-existing phase-1 changes remain uncommitted.

## Files

New phase-2 code:

- `engine/products.py`: event resolution, product orchestration, CLI adapters,
  immutable artifact refresh, and explicit window matching for spectral metadata.
- `engine/product_store.py`: schema checks, SHA256/provenance, revisions, maturity,
  strict JSON serialization, and owned-source-map retention.
- `engine/product_likelihood.py`: new fixed-Gamma estimators, optimizer/QC checks,
  free-index characterization, profile/Bayesian limits, and bounded retries.
- `engine/product_science.py`: cached-data images/maps, dropout repair, time-bin
  preparation, class-specific LC policies, SED bands, and GRB-only flash products.
- `engine/product_policy.py`: verdict and best-window policy, protected from autofix.
- `engine/product_validate.py`: independent fitted-XML and printed-number checks.
- `engine/product_render.py`: publication figures, immutable PDFs, local HTML,
  local Orcus payloads, and numeric formatting.
- `engine/product_config.py`, `engine/coincidences.py`,
  `engine/product.schema.json`, and `engine/tests/test_products.py`.

Audit receipts and reproducible helpers are in this directory: `PLAN_phase2.md`,
`phase2_baseline.json`, `phase2_costs.json`, `pytest_phase2.txt`,
`verify_phase2.py`, `verification_before_retention.json`,
`verification_final.json`, `retention_phase2.json`, `pdf_layout_checks.json`,
`collect_phase2_costs.py`, `refit_final_products.py`, `final_refit_costs.json`,
`probe_SN_profile_retry.py`, `profile_retry_probe/diagnostics.json`,
`phase2_execution_state.json`, the `demo_*.log` files, and rendered previews.
The scoped decision receipt is `RubinLAT_data/askpi/ASKPI_phase2.md`.

Generated records, PNG/PDF figures, CSV/JSON measurements, scientific files,
provenance and immutable revisions are under
`RubinLAT_data/products/{AT2026nlu,SN2017egm}/`. DATA links to existing files.
Both final nine-page report pairs are revision **r5**:

- `RubinLAT_data/products/AT2026nlu/REPORT/AT2026nlu_FermiLAT_search_report_r5.{pdf,json}`
- `RubinLAT_data/products/SN2017egm/REPORT/SN2017egm_FermiLAT_search_report_r5.{pdf,json}`

Each event also has local `orcus_annotation.json` and `orcus_comment.json`.
Earlier product and report revisions were preserved.

## Hooks into existing modules

- `rubinlat_search.py`: appended `product_likelihood_g2`; every pre-existing
  function/class is AST-identical to HEAD. Legacy likelihood functions were not edited.
- `pipeline_common.py`: `ConfigError`.
- `ledger.py`: `held_config`, configuration messages and explicit serialized requeue.
- `supervisor.py`: ENV/CONFIG classification/hold and optional post-run products.
- `pipeline_stages.py`: configuration preflight and post-run products. Channel and
  window planning are unchanged.
- `rubinlat_orcus.py`: `products`, `build`, `site`, `requeue`, product options and
  explicit classification for LC defaults. Product commands read SQLite without
  initializing or migrating the queue.
- `autofix.py`: explicit plumbing allow-list; unknown/science paths are protected.
  Allowed areas are ledger, supervisor, CLI, rendering and newly added tests.
  Existing tests cannot be weakened by the agent.
- `engine/tests/conftest.py` and `test_autofix.py`: offline/Fermitools prohibitions,
  protected-path cases and the disposable allowed-ledger test fixture.

`RUBINLAT_AUTOFIX_COMMAND` handling is unchanged. No live autofix agent ran.
All 309 ledger rows, including 298 queued rows, match the phase-2 baseline.
Protected science files match their baseline byte hashes; regression scripts,
profiles, prep, fetch, routing, results, and catalog-model code were not changed
by this phase. HEAD remains d13b110 on `orcus-pipeline`.

## Decisions and objections

The later brief explicitly permits dirty local work, so provenance records the
commit, dirty flag, diff/source hashes and environment evidence rather than
pretending this is a validated release. Product/report revisions depend on
content hashes. The self-contained site uses relative local links, inline CSS,
and each page's own generation time and revision. Report PDF metadata contains
both spaced and compact event names.

All Fermitools calls were serialized through the existing `fermitools.lock`.
Mutable models and source maps were copied into owned workspaces. The on-demand
builder uses cached coverage; missing coverage does not trigger a download.
A target can move within the supported interior of an existing binned ROI,
with its source maps regenerated locally.

The primary fit fixes Gamma=2, retains signed TS_raw, and clips TS_g2 at zero.
Free-index TS and Gamma are separate characterization when TS_g2 >= 9. QC uses
optimizer validity/covariance flags and the existing parameter-error gates with
P9's bound tolerance. The original normalization upper bound is retained.
Optimizer failures can be retried without changing bounds, freedoms or gates;
a converged fit that fails science QC is not retried merely to make a gate pass.

Profile limits retain all 80 flux points and all failed attempts. A failed tail
beyond a converged confidence crossing cannot invalidate that crossing. Failed
points needed for a crossing receive bounded nuisance-start retries (factors
0.5 and 2); original values/statuses remain recorded. This recovered SN's
10--31.6 GeV profile UL95, **9.31e-11 ph cm^-2 s^-1**, using 11 refitted points.
Its Bayesian peak fit still returned 156, so its Bayesian UL remains unavailable.
The threshold Delta logL=1.355, grid, Gamma, freedoms, bounds and QC gates were
not relaxed. Multi-window SED metadata now selects its own window's summary.

The demonstration explicitly uses `--lc-bins n:3` for both events, covering each
entire cached span. Explicit SLSN classes support the P15 TS>16 neighbor-normalization
census; CCSN defaults include 1/3/7 d, nova daily, and GRB probability-count merging.
Unclassified SN uses the disclosed fallback and parent nuisance freedoms.
These class-specific branches are mock-tested; the unclassified three-bin demos
do not validate every class policy. SN triplets are not run. GRB flash uses a
configurable 100 s cap, without a calibrated significance claim.

COINCIDENCES is GET-only and mock-tested. Queries include localizationDateobs,
localizationName, localizationCumprob=0.9 and both source-save date filters.
The optical dateobs bracket is distinct from the broader source-save interval.
Response pages are persisted and hashed. Offline/no-bracket records are pending,
not successful empty searches. No POST implementation was added.

## Demonstration results and scientific limits

| Event | TS_g2 | TS_free | Gamma from free fit | Broadband QC |
|---|---:|---:|---:|---|
| AT 2026nlu | 3.51 | unavailable | fixed 2 | PASS |
| SN 2017egm | 25.89 | 32.19 | 3.00 +/- 0.381 | PASS |

All three final SN LC bins pass QC. AT LC bin 2 has TS_g2=12.28 but fails the
nuisance-error gates and is plotted as a diagnostic. Three SN SED bands and five
AT SED bands fail fit QC; their raw fits/limits remain available with explicit
flags. Every final profile UL has a converged crossing. Of 20 Bayesian limits
attempted across the summaries, LCs and SEDs, 19 have accepted diagnostics.

| Map | Peak TS | Pixels refitted | Remaining near-zero flags | Map minus direct seed TS |
|---|---:|---:|---:|---:|
| SN 2017egm | 31.2 | 499 | 0 | -1.25 |
| AT 2026nlu | 14.2 | 643 | 183 | -0.0243 |

Both seed differences exceed the requested 1e-3 consistency tolerance. The
figures explicitly flag this. AT says **no localization**. Every directly tested
pixel had at least one status-0 start; AT's surviving flags include 174 clipped
zeros and are retained, not erased. Raw maps, repaired maps, masks and multistart
diagnostics are published.

The installed gtfindsrc has no binned/edisp interface matching these runs.
Therefore the binned products retain explicitly named sampled contour extents,
not invented gtfindsrc R68/R90 errors. No systematic-radius proxy is substituted.
The separate unbinned branch supports gtfindsrc. A validated binned precision
localizer remains an open method requirement.

Both packages remain PROVISIONAL and NOT_VALIDATED. The original catalog-file
identity and the required FT2 re-fetch/newer-snapshot maturity receipts are
unavailable. Historical observation dates alone do not establish FINAL. The
cached model's catalog declaration is labelled unverified; no catalog SHA was
invented. These products do not constitute a trial-calibrated detection claim.

## Measured costs and D52

`phase2_costs.json` contains all 35 measured product costs, phase labels and log
paths. Times below are seconds for the initial full preparation pass. AT's
FLASH/COINCIDENCES/DATA had already been built in the initial cheap pass.

| Product | SN 2017egm (s) | AT 2026nlu (s) |
|---|---:|---:|
| SUMMARY | 133.411 | 100.498 |
| IMAGE | 1.114 | 1.244 |
| POSITION | 5728.538 | 7802.584 |
| LIGHTCURVE, fresh 3-bin preparation | 1252.384 | 1157.517 |
| SPECTRUM, first attempt | 492.515, failed | 560.809 |
| FLASH, not applicable | 0.136 | 0.132 |
| COINCIDENCES, offline pending record | 0.137 | 0.141 |
| DATA | 0.255 | 0.316 |
| REPORT/SITE/PAYLOADS | 2.132 | 2.228 |

The corrected cached refits cost 1179.196 s for SN and 948.937 s for AT.
They reused hashed LC preparation after checking exact time bounds: LC refits
cost 359.710 and 277.902 s, respectively. The successful final spectra cost
707.228 s (SN, including profile recovery) and 570.639 s (AT).
The additional SN summary/spectrum recovery pass cost 843.792 s total; its
separate bounded diagnostic cost 11.259 s. Refit/diagnostic overhead is recorded
separately and is not presented as fresh preparation cost.

The maps alone cost **95.48 and 130.04 minutes**. Cached spans are **112.0 and
173.6 days**. Recommendation for D52: retain the brief's cheap automatic products
and flagged/on-demand deep products. These long-window, three-bin measurements
do not establish every default cadence's cost or a permanent daily-volume budget.
The implemented flags remain TS_g2 >= 9, a triplet hit, or a coincidence.

## Verification and retention

The complete offline suite passed: **211 passed, 0 failed**; one PyPDF2
deprecation warning. Tests prohibit Fermitools imports and network requests.
Coverage includes schemas/provenance, revisions, local links, payload shape,
retention ownership/tampering, coincidence date filters/pagination, ENV/CONFIG
holds/requeue, allow-list protection, QC failures, UL holes/tails/retries,
class defaults, prepared-bin bounds, and multi-window spectral metadata.
Python 3.9 compilation and `git diff --check` passed.

The independent final audit reports **zero errors**: 120 output-file hashes,
20 analytic fitted-XML checks, 20 profile confidence-crossing checks, 19 accepted
Bayesian diagnostic checks, 75 extant input hashes, seven deleted-input receipts,
and all 19 HTML pages. The analytic checker uses direct PowerLaw integration and
accounts for the installed 100-point flux and 1,000-point error quadrature.
PDF hashes, aliases/metadata, current product manifests and printed precision
were checked. Both final nine-page PDFs were rendered and visually inspected;
no text falls outside a page. See `verification_final.json` and
`pdf_layout_checks.json`.

After output verification, retention deleted exactly **20 owned srcmaps.fits**,
recording **8,604,581,760 bytes** and a hash plus locked regeneration command for
each in its `retention_manifest.json`. The 1,746 other inventoried files retained
their paths, sizes and modification times. The external SN source map retained
its exact hash and bytes. Post-retention verification passed. No other file was
deleted. See `retention_phase2.json`. Retention is on by default; `--keep-srcmaps`
or `RUBINLAT_RETAIN_SRCMAPS=1` disables it.

## Local site and live handoff

Site:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/site/index.html`

Run these from this worktree with Claude's existing credential environment.
They were not run live here. The two coincidence targets are AT 2026nlu and
AT 2026kyv; the historical SN demo has no supplied Orcus identity/optical bracket.

```sh
export RUBINLAT_DATA="$PWD/RubinLAT_data"
export RUBINLAT_TEST_PYTHON=/Users/salim/anaconda3/bin/python3
# Preserve Claude's existing RUBINLAT_AUTOFIX_COMMAND setting.
/Users/salim/anaconda3/envs/threeML/bin/python -m engine.rubinlat_orcus products ZTF26aayhboi --products coinc --live-coincidences --keep-srcmaps
/Users/salim/anaconda3/envs/threeML/bin/python -m engine.rubinlat_orcus products ZTF26aaujcck --products coinc --live-coincidences --keep-srcmaps
/Users/salim/anaconda3/envs/threeML/bin/python -m engine.rubinlat_orcus build --name AT2026nlu_check --ra 351.2539581 --dec 14.9817976 --t0 met:799502436.0003147 --run-dir "$RUBINLAT_DATA/runs/225e816c90a073bd_sn_799502436_814502729/d13b1107b583_attempt1" --products summary,image --keep-srcmaps
```

The builder regenerates an owned working source-map copy when retention has
removed the cached one. These commands produce local products only.

## Open questions, after ASK_PI

`RubinLAT_data/askpi/ASKPI_phase2.md` records the source searches and dispositions.
No external message was sent and no PI decision is invented.

- D42: 100 s is the phase-specific configurable default; a permanent flash cap
  still requires the later science decision.
- D52: measured costs support keeping the provisional flagged/on-demand policy;
  the permanent arrival-rate/budget ruling remains open.
- Localization: both seed mismatches and same-estimator binned precision radii
  remain unresolved. A validated binned positional profile is needed.
- The original catalog identity and FINAL maturity receipts must be supplied as
  evidence. A current catalog hash cannot prove a historical model's origin.
- Persistent nuisance-fit QC failures and the one rejected Bayesian UL remain
  visible. Changing the nuisance model or relaxing a gate is outside this phase.
