# Phase 2 design memo

2026-10-24. Scope: this worktree only; no network, downloads, commits, queued-item
changes, or writes to the reference SN run. This memo precedes code changes.

## Modules and execution

Add `product_store.py` for records, input/output hashes, provenance, revision
storage, and retention; `product_science.py` for cached-data adapters, images,
maps, light curves and SEDs; `products.py` for event resolution and orchestration;
`product_render.py` for figures, PDF reports and file-compatible HTML;
`coincidences.py` for GET-only, injectable Orcus queries. Add a new Gamma=2
likelihood entry point without altering existing likelihood functions. Preserve
profiles, channel windows, regression gates and the legacy search results.

Existing-module hooks: CLI dispatch, supervisor post-run products, ledger
held_config/requeue, explicit configuration errors/preflight, and autofix's path
allow-list. All Fermitools work, including preparation of time/energy slices,
uses the existing state/fermitools.lock, one process at a time. Product runs use
private writable working directories and cached inputs. Reference data are read
only. An execution log records individual product wall times.

## Product record and storage

`products/<event>/<PRODUCT>/` contains a schema-versioned JSON record, PNG/PDF,
data links/files and `<PRODUCT>.prov.json`. Stable scientific content has a
SHA256 and immutable revision directory; current records point to that revision.
Fields: event identity/aliases/Orcus id, product type, revision, UTC, lifecycle,
method, parameters, window and energy band, rows/numbers, QC, files and hashes,
limitations, scientific fingerprint. Unavailable and inapplicable products have
explicit reasons, never fabricated measurements or implied zero coincidences.

Provenance includes input/output role, path, SHA256 and bytes; full UTC; object,
physical, episode, logical and attempt identities; plan/fingerprint; git commit,
dirty flag and diff hash including untracked source files; source/dependency
hashes; environment lock, tool/build, IRF/CALDB, catalog and diffuse hashes;
parameters, execution times/status and validation state. Missing evidence is
declared. FINAL requires the actual §4.6 evidence, not an old observing date.
TS_raw is retained; TS_g2 is clipped at zero and separate from TS_free.

Reports are `<Event>_FermiLAT_search_report_rN.{pdf,json}`. A manifest of product
content hashes determines revision changes. Generation-time changes alone do
not bump a revision. Old report bytes are never replaced. PDF metadata includes
spaced and compact TNS aliases. Annotation data are flat scalar keys under
origin=fermilat; comments contain the derived verdict and report filename.
There is no POST implementation.

## Site and CLI

Self-contained inline CSS, relative local links and no JavaScript dependency.
Index rows show identity, Orcus link, class, t_ref, max TS_g2/window, flux/UL,
and all requested product/report links. Event pages show verdict and thumbnails;
product pages show figure, values, downloadable files, method and provenance.
Every page has its own generation UTC and content revision. Missing cells state
`not built` and a runnable command. Regeneration is stable except its time line.

CLI adds `products ID --products summary,image,tsmap,lc,sed,flash,coinc,data`,
`build --name --ra --dec --t0 [--tstart --tstop] --products ...`, `site`, and
`requeue ITEM`. Energy arguments are MeV. LC options accept fixed seconds, log
or N bins, with disclosed class defaults from P15. Cached-run selection is
explicit for on-demand work; absent coverage produces a clear held/config or
unavailable result without downloading. Automatic products are summary, image,
coincidences, data, payloads, report/site; costly products are added for the
brief's flags. Retention deletes only owned srcmaps.fits after verified hashes,
with its bytes/hash/exact regeneration command preserved; configurable off.

## Verification

Run all repository pytest tests offline; prohibit HTTP and Fermitools in tests.
Use synthetic FITS, likelihood doubles and mocked Orcus responses for schemas,
provenance, band/TS/UL separation, dropout detection, LC edges, report revisions,
HTML structure/local links, flat payloads, retention ownership/regeneration,
date-required coincidence pagination, allow-list protection, ENV/CONFIG routing
and explicit requeue. Mutation tests change data/parameters to force revisions.
Then independently run cached AT 2026nlu and SN 2017egm products under threeML,
serialized by the lock, inspect rendered figures/PDF and record measured costs.
Do not turn unavailable live coincidences into successful empty query results.

## Objections

1. §6.1 refuses dirty trees, whereas this brief expects uncommitted phase 1.
   Follow the later brief: permit local products with complete dirty/diff/source
   stamps and NOT_VALIDATED status. No claim of release approval.
2. `_fit_r90` returns map-contour extents, not gtfindsrc uncertainties (P13).
   Reuse it for map diagnostics, label those radii explicitly, and obtain actual
   localization errors separately when possible; otherwise report unavailable.
   Below TS 25, show the map and say no localization. Repairs use the corrected
   index floor −3.5 in the supplied dropout memory, not its superseded starts.
3. Full SN maps and per-bin preparation may be expensive. Measure actual costs;
   do not substitute scaled whole-window fluxes. D52 stays provisional until
   measurements support a ruling. Preserve incomplete/failing computations.
4. No-network execution cannot establish Orcus coincidences. Build/test mocked
   HTTP and record live queries as pending. Historical data alone cannot prove
   FINAL maturity. Missing catalog/calibration identity is reported explicitly.
5. The SN reference run is outside the writable root: no deletion, symlink-write
   or fitted-XML overwrite there. Local product preparation may reuse immutable
   files by reference, but mutable Fermitools outputs stay under this data root.
6. P15 has class-specific defaults but current routing is only grb/sn. Use known
   classification where available; disclose the fallback for unclassified SN.
   Retain the existing fitted-model nuisance policy; any TS>16 neighbor-freeing
   extension must remain a separate product calculation, never alter profiles.

Unresolved scope/science questions will be searched and classified with
`skills/ASK_PI.md` before the final report. Proceed under these conservative
interpretations without waiting for answers, as instructed.
