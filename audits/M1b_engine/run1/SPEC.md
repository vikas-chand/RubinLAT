# M1b — archival engine: SPEC (audit run 1)

## Milestone definition (verbatim from PROJECT_BRIEF.md §9)

> - **M1b — archival engine** [F12]: both profiles as CLI on pinned fixtures.
>   Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
>   Γ ∈ [1.7,2.6] on the pinned MJD 57939–58051 window (spec:
>   `notes/sn2017egm_regression_target.md`); GRB 090902B/PROFILE_GRB TS ≥ 1000, refined
>   position within 0.1° of XRT; empty-field UL present with converged fit; injected
>   source at 3× UL recovered with TS ≥ 25; every fixture's input hashes pinned.

## Deliverable under audit

The `engine/` package (NOT the parked `code/` broker substrate — see
KNOWN_LIMITS #10):

- `engine/fetch.py` — LAT Data Server photon fetch for arbitrary
  (position, window): submit (astroquery LATDataQuery) + poll + multi-chunk
  download + `@ph_list` convention + cache manifest.
- `engine/prep.py` — data prep for both channels: `prep_grb` (unbinned,
  the validated stage2 chain generalized) and `prep_sn` (binned single-component
  translation of the A&A 709 A229 config: 0.1–100 GeV, 10°×10° ROI, 0.05° pix,
  24 log bins, 4FGL-DR4 to 15°, free norms <3°+diffuse).
- `engine/rubinlat_search.py` — seeded unbinned likelihood (GRB) + binned
  likelihood (SN) + TS-map position refinement with ΔTS contour radii (ported
  from validated `stage2_localize.fit_r90`) + triplet/multiplet scan +
  σ_sys region (GRB domain only) + JSON/md report.
- `engine/connector.py` — THIN broker clients (Fink/LSST primary — live
  Rubin stream; Fink/ZTF, ALeRCE, Lasair-stub) → `AlertTarget`.
- `engine/rubinlat_run.py` — end-to-end CLI: alert-or-position → fetch →
  prep → search → report, with the T+12 h public-data latency floor.
- Regression drivers (the machine-checked gates; each writes `gate.json`):
  `engine/regress_grb090902b.py`, `engine/regress_sn2017egm.py`,
  `engine/regress_emptyfield.py`.

## Exit-criterion mapping

| §9 criterion | Where checked | Artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], pinned window | `regress_sn2017egm.py` | `data/runs/SN2017egm_W2/gate.json` |
| 090902B TS ≥ 1000 | `regress_grb090902b.py` | `data/runs/GRB090902B_fresh/gate.json` |
| 090902B refined position ≤ 0.1° from XRT | same (TS-map refinement) | same |
| empty-field UL, converged fit | `regress_emptyfield.py` stage (a) | `data/runs/EMPTYFIELD/gate.json` |
| injected 3×UL recovered TS ≥ 25 | `regress_emptyfield.py` stage (b) | same |
| input hashes pinned | MANIFEST.md SHA256 of every fetched input + product | `MANIFEST.md` |

## Audit question

Does `engine/` meet the §9 M1b exit criteria on the pinned fixtures, with every
quoted number backed by an on-disk artifact listed in MANIFEST.md? Specifically:
(1) are the four gate.json files genuine machine-checked results of the stated
commands (rerun commands in MANIFEST.md), (2) are the gate implementations
faithful to the criteria (no threshold softening beyond the documented
KNOWN_LIMITS), (3) is the physics of each chain sound (selection, ltcube zmax
consistency, IRF choice, diffuse handling, injection methodology), and (4) are
the deviations in KNOWN_LIMITS.md acceptable for an M1b (archival engine)
milestone or must any be fixed before PASS?
