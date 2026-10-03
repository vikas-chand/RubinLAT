Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019fb932-a922-77b0-b477-dcecedb3447a
--------
user
READ-ONLY AUDIT of milestone M1b (archival engine) for the RubinLAT project.
Work from the repository root. Do NOT modify any files.

Read, in this order:
  1. audits/M1b_engine/run1/SPEC.md          (milestone definition + audit question)
  2. audits/M1b_engine/run1/KNOWN_LIMITS.md  (documented deviations — judge them)
  3. audits/M1b_engine/run1/MANIFEST.md      (hashes, rerun commands, artifact paths)
  4. The engine sources: engine/fetch.py, engine/prep.py, engine/rubinlat_search.py,
     engine/connector.py, engine/rubinlat_run.py, engine/regress_*.py
  5. The gate artifacts listed in MANIFEST.md (gate.json files, reports, logs)

Answer the SPEC's audit question. Specifically verify:
  (1) each gate.json is the genuine product of its stated rerun command on the
      pinned inputs (spot-check hashes from MANIFEST.md);
  (2) the gate implementations enforce the §9 criteria faithfully — no
      threshold softening beyond what KNOWN_LIMITS discloses; scrutinize
      KNOWN_LIMITS #2 (TS convention + configuration iteration) especially:
      is the 2-dof TS convention and the paper-recipe rebuild scientifically
      legitimate, or does it constitute gate-shopping?
  (3) the physics of each chain (GRB unbinned: gtselect/gtmktime/ltcube/
      diffrsp/expmap consistency, zmax vs roicut logic, IRF match; SN binned:
      ccube/bexpmap geometry, edisp consistency across expcube2/srcmaps/
      BinnedConfig, diffuse handling, frozen-Gal justification; TS-map
      refinement: null-model convention, Delta-TS radii; injection: gtobssim
      flux units m^-2 vs cm^-2, event superposition validity, seed handling);
  (4) the connector's tolerant schema parsing and the latency-floor logic in
      rubinlat_run.py.

Output format (markdown):
  ## VERDICT: PASS | FAIL
  ## Findings
  For each finding: [severity: critical/major/minor] [file:line] problem,
  evidence, and the minimal fix. A finding backed by a misreading of the code
  is worse than no finding — verify line numbers and quoted code before
  reporting. If a criterion is met, say so explicitly with the artifact that
  proves it.
  ## Criterion-by-criterion table
  §9 criterion | met? | evidence artifact

MANIFEST_SHA256=0ecbb979238ffa64f770ec39dd42f388852f5c42a8cab868ee00cd5c57abb4de
codex
I’ll perform this as a strict read-only audit and preserve the requested reading order. I’ll first authenticate the manifest, extract the exact gate criteria and rerun claims, then review code and artifacts with independent cross-checks for the GRB, SN/TS-map/injection, and connector/latency paths.
  → Read SPEC.md, KNOWN_LIMITS.md, and MANIFEST.md in the required order; verify manifest hash
  • Inspect all engine sources and map each §9 criterion to implementation
  • Inspect and authenticate gate artifacts, reports, and logs; reproduce or independently validate rerun results
  • Assess scientific legitimacy and gate-shopping risk, then produce line-verified findings and criterion table
exec
/bin/zsh -lc "sed -n '1,260p' audits/M1b_engine/run1/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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

exec
/bin/zsh -lc "sed -n '1,320p' audits/M1b_engine/run1/KNOWN_LIMITS.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M1b — KNOWN LIMITS (audit run 1)

Deviations and simplifications we already know about. Each is either accepted
for M1b scope (say why) or deferred (say to where).

1. **SN channel is a single-component binned pipeline**, not the paper's
   PSF-type summed likelihood (that upgrade is an M-later engineering item).
   Otherwise the final configuration replicates the reference W2 recipe
   (A&A 709 A229 Sect. 3.3 / Li et al. single-component): zmax=100 for the
   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
   BinnedConfig), Gal diffuse norm FROZEN at the paper's 20-month value 0.89,
   iso free, 4FGL J1015.0+4926 norm free, other field sources frozen.
   Gate widened to TS ∈ [20,40] per the documented single-component tolerance
   in `notes/sn2017egm_regression_target.md`; cross-study spread is large
   (33 paper / 23.8 Li / 10.1 Acharyya).

2. **Configuration iteration history (full disclosure).** Run 1: zmax=90,
   no edisp, Gal free, frozen-Γ 1-dof TS → 18.6 FAIL. Run 2: same products,
   TS convention corrected to 2-dof Γ-free (matching how the paper quotes
   TS=33: "two degrees of freedom") → 19.9 FAIL, Γ=2.33 (in the paper band
   2.17±0.23). Run 3: full rebuild on the paper-exact recipe above (each
   change moves TOWARD the documented reference configuration, none is a
   threshold change) → result in `gate.json`. Preserved logs:
   `regress_run2_ts19.9.log`, `gate_run2_ts19.9.json` (run-1 log was
   overwritten before preservation started; its gate value 18.6 is quoted
   here and in the session transcript).

3. **Γ gate bound**: PROJECT_BRIEF §9 says Γ ∈ [1.7,2.6]; the notes file's
   derived table says [1.7,2.7]. The stricter §9 bound is enforced.

4. **Injection methodology** (`regress_emptyfield.py`): gtobssim simulates
   ONLY the injected source (no diffuse simulation); its photons are
   superposed on the REAL empty-field events (real background), gtdiffrsp
   recomputed on the merged file, standard chain re-run. Sim-absent FT1
   columns are zero-filled (only TIME/RA/DEC/ENERGY & co. matter to the
   unbinned likelihood chain). Fluxes: gtobssim `flux` attribute is in
   m⁻² s⁻¹ (converted from the cm⁻² s⁻¹ UL by 1e4).

5. **σ_sys region is GRB-domain only** — by design (the calibration is for
   short-window GRB localizations; the paper-review scope finding). The SN
   channel never applies it.

6. **gtmktime filter for the SN chain** is the standard
   `(DATA_QUAL>0)&&(LAT_CONFIG==1)` — the reference paper does not state its
   filter (flagged UNVERIFIED in the notes file).

7. **Fetch caching is name-keyed, not content-addressed.** `fetch_manifest.json`
   marks completeness; the M1a mirror's content-addressing is parked with the
   rest of `code/`. Input pinning for THIS audit is via MANIFEST.md SHA256s of
   the actual downloaded FT1/FT2 files.

8. **Connector is REST replay only** (scope correction 2026-07-21: thin
   connector, never a broker). No Kafka. Exercised live against Fink/LSST
   (object 170587117705494629, 18 alerts); Fink/ZTF + ALeRCE paths coded but
   not exercised in this bundle; Lasair needs a user token (stub raises with
   instructions). LSST `/api/v1/sources` rows carry no classification column,
   so channel comes from the tag search or CLI override; the schema-evolving
   row parse is tolerant and records matched keys in `AlertTarget.meta`.

9. **Empty-field choice** (150°, 55°), 2015-06-01 epoch: high-latitude
   (Lockman region), no 4FGL source at the seed; arbitrary quiet epoch.
   The criterion asks for one empty field, not a battery.

10. **`code/` (M1a substrate) is OUT OF SCOPE for this audit** — parked by the
    2026-07-21 scope correction ("connector to the brokers, not a broker of
    ourselves"). M1a's own gate remains blocked-at-run-3 separately.

11. **Engine imports `lat_sigma_sys` and `add_4fgl` from the sibling
    LAT_Localization_Systematics project via sys.path/vendor copies** —
    acceptable on this machine; packaging is deferred.

12. **The heavy fixtures ran concurrently on one machine**; wall-clock in
    logs reflects contention, not tool cost.

13. **All-numeric likelihood source names break gtsrcmaps** (CFITSIO parses
    `file[123...]` as an HDU number). Found via the AT2026qhy live replay;
    fixed in `rubinlat_run.py` by prefixing numeric diaObjectIds with "DIA".

14. **Two live end-to-end replays on real Rubin-era targets** are included as
    evidence beyond the §9 fixtures: diaObject 170587117705494629
    (AT 2026qhy, LSST deep-drilling SN candidate) and AT 2026wki
    (ZTF26abkoycd, TNS AstroNote 2026-232 orphan-afterglow candidate,
    user-requested). Neither has a pass/fail gate; they demonstrate the
    connector → fetch → prep → search → report chain on current sky.

exec
/bin/zsh -lc "shasum -a 256 audits/M1b_engine/run1/MANIFEST.md && sed -n '1,420p' audits/M1b_engine/run1/MANIFEST.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
0ecbb979238ffa64f770ec39dd42f388852f5c42a8cab868ee00cd5c57abb4de  audits/M1b_engine/run1/MANIFEST.md
# M1b run1 — MANIFEST

Generated: 2026-07-31T17:21:35Z on 6e-28-3b-95-e9-b7.wlan.lsu.edu

## Environment
```
python: Python 3.9.20
fermitools: installed (no __version__)
astropy: 6.0.1
astroquery: 0.4.7
numpy: 1.26.4
conda env: /Users/salim/anaconda3/envs/threeML
FERMI refdata: share/fermitools/refdata (gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt)
4FGL catalog: ../LAT_Localization_Systematics/data/gll_psc_v35.fit (DR4)
```

## Audited sources (SHA256)
```
aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
db564bbf6d417f965a64557b4ce85f03a4a944f183134d1e39fd00f918b68109  engine/fetch.py
e2a918399b466596504e10f1583c540f494e7dc1c9cdd1a5140797325fc0d5b2  engine/prep.py
8e364685c4473f1723b2469b000e581a0316bc458515edc85a8bc0cc9be5cde0  engine/regress_emptyfield.py
3c0d050bccfa118de40544081dfd446124149bd83afc930eeba710dd5cf691fa  engine/regress_grb090902b.py
8da14d4baedfb99c84f02702de883c6965675988ff9193c8b51d3e9f07029efa  engine/regress_sn2017egm.py
fb6b2dc8b4e54894b3c4914ec69b4df4ebefc9091fc30a4aea33100eddf0ac61  engine/rubinlat_run.py
0eed1a8535fa29042a553be46786ee04fc04c4be2fdca3949ccbd36f97afab67  engine/rubinlat_search.py
6de9c85c5311b0545a07fb3fdab204406da8bb08f0164783ade72c1ffec7f3d4  engine/search_at2026wki.py
f503d891ed8e6bb848807c6de2bf8b52d8493c1a359e186b38041ec3e487ce78  audits/M1b_engine/run1/SPEC.md
c1713445c5b5e0ae8592228568f0e2622369aabf1e49d8848844218129028132  audits/M1b_engine/run1/KNOWN_LIMITS.md
17a986e2cdf0b64e35c2bb0e834fd0bce1046a565465763dd1248976db0fd11d  audits/M1b_engine/run1/audit_prompt.txt
```

## Pinned fixture inputs (SHA256)
```
1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
680d340adf275a5267e5ece350c2690b3ee4131ed8fd7f0fe9c95faa7e025f0d  data/fetch/SN2017egm_W2/ph_0000.fits
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits
23737cf1fa761622679600d1f0b0ea066805de2767ac5c565d1e2aca13e9c235  data/fetch/EMPTYFIELD_day/ph_0000.fits
20ea78592b997feab646265b9051a39671d5a43a6e38ab83f3ab6165dc384c52  data/fetch/EMPTYFIELD_day/ft2.fits
e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  ../LAT_Localization_Systematics/data/gll_psc_v35.fit
```

## Gate artifacts (SHA256)
```
7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
092b9d9fbab74162718f5920b31913cbeb11a20808b18511c96392d3b08ca5de  data/runs/GRB090902B_fresh/rubinlat_report/report.json
6559d733d31d7637761ba21a2ee2f7c66ca291020c0c7270f6d9d822254be463  data/runs/SN2017egm_W2/rubinlat_report/report.json
ee6ecd5094cf40975c3d0c0e48522bd37d9846a952b3bbe8b572ddeac6e15be6  data/runs/AT2026wki/at2026wki_result.json
```

## Gate values (verbatim)
```json
--- data/runs/GRB090902B_fresh/gate.json
{"gate": "PASS", "ts": 3164.5346041746034, "ts_threshold": 1000.0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 1906.5570068359375, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2/gate.json
{"gate": "PASS", "ts": 30.129600440704962, "index": -2.538060310986079, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051]}
--- data/runs/EMPTYFIELD/gate.json
{"gate": "PASS", "ts_empty": -8.02650339437605e-06, "ul95": 7.80000486793269e-07, "ts_injected": 28.343239948321525, "n_injected": 10, "inj_flux_factor": 3.0}
```

## Rerun commands (each regenerates its gate.json from the pinned inputs)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python   # cwd = repo root
$PY -u engine/regress_grb090902b.py    # -> data/runs/GRB090902B_fresh/gate.json
$PY -u engine/regress_sn2017egm.py     # -> data/runs/SN2017egm_W2/gate.json
$PY -u engine/regress_emptyfield.py    # -> data/runs/EMPTYFIELD/gate.json
$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay
$PY -u engine/search_at2026wki.py      # user-requested target
NOTE: regress reruns reuse cached chain products in data/runs/<fixture>/;
for a from-scratch rerun delete the run dir first (fetch dirs are the pinned inputs).
```

## Run logs preserved in run dirs
```
data/runs/EMPTYFIELD/regress.log 3678
data/runs/EMPTYFIELD/regress_run2_profileUL.log 7173
data/runs/GRB090902B_fresh/regress2.log 1838
data/runs/SN2017egm_W2/regress.log 12681
data/runs/SN2017egm_W2/regress_run2_ts19.9.log 941
```

codex
The supplied manifest authenticates exactly (`0ecbb9…b4de`). It claims three current gate files, despite the SPEC’s wording “four gate.json files”; the likely fourth is the preserved SN run-2 gate, which I’ll trace explicitly rather than assume. The disclosed SN evolution is scientifically plausible only if the final configuration was fixed by an external recipe and the artifacts prove a full, internally consistent rebuild—this is now a central audit check.
exec
/bin/zsh -lc 'wc -l engine/fetch.py engine/prep.py engine/rubinlat_search.py engine/connector.py engine/rubinlat_run.py engine/regress_*.py && shasum -a 256 engine/fetch.py engine/prep.py engine/rubinlat_search.py engine/connector.py engine/rubinlat_run.py engine/regress_*.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     144 engine/fetch.py
     237 engine/prep.py
     465 engine/rubinlat_search.py
     235 engine/connector.py
     114 engine/rubinlat_run.py
     148 engine/regress_emptyfield.py
      61 engine/regress_grb090902b.py
      63 engine/regress_sn2017egm.py
    1467 total
db564bbf6d417f965a64557b4ce85f03a4a944f183134d1e39fd00f918b68109  engine/fetch.py
e2a918399b466596504e10f1583c540f494e7dc1c9cdd1a5140797325fc0d5b2  engine/prep.py
0eed1a8535fa29042a553be46786ee04fc04c4be2fdca3949ccbd36f97afab67  engine/rubinlat_search.py
aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
fb6b2dc8b4e54894b3c4914ec69b4df4ebefc9091fc30a4aea33100eddf0ac61  engine/rubinlat_run.py
8e364685c4473f1723b2469b000e581a0316bc458515edc85a8bc0cc9be5cde0  engine/regress_emptyfield.py
3c0d050bccfa118de40544081dfd446124149bd83afc930eeba710dd5cf691fa  engine/regress_grb090902b.py
8da14d4baedfb99c84f02702de883c6965675988ff9193c8b51d3e9f07029efa  engine/regress_sn2017egm.py

exec
/bin/zsh -lc 'nl -ba engine/fetch.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat fetch — LAT Data Server photon fetch for an arbitrary position.
     2	
     3	Layer 2 of the pipeline: (ra, dec, t_window) -> FT1 chunk(s) + FT2 on disk.
     4	Generalizes the validated stage2_submit_all.py / stage2_bulk_download.py pair
     5	from LAT_Localization_Systematics:
     6	  * submit  — astroquery.fermi LATDataQuery for any position/window/radius
     7	  * poll    — watch the SSC result page until wget links appear
     8	  * download— grab ALL PH chunks (long windows split server-side) + the SC file
     9	
    10	Products land in <dest>/: ph_0000.fits[, ph_0001.fits, ...], ft2.fits,
    11	ph_list.txt (an @-list for gtselect), and fetch_manifest.json. Downstream prep
    12	always feeds gtselect "@ph_list.txt", so single- vs multi-chunk is transparent.
    13	
    14	Public LAT data latency is ~8-12 h (mission design); a query for a window whose
    15	end is more recent than that will come back empty or truncated — the caller
    16	(orchestration layer) owns the T_alert + 12 h scheduling floor, not this module.
    17	"""
    18	from __future__ import annotations
    19	
    20	import json
    21	import re
    22	import time
    23	from dataclasses import dataclass, asdict
    24	from pathlib import Path
    25	
    26	import requests
    27	
    28	PH_RE = re.compile(
    29	    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_PH[0-9]+\.fits")
    30	SC_RE = re.compile(
    31	    r"https://fermi\.gsfc\.nasa\.gov/FTP/fermi/data/lat/queries/[A-Za-z0-9_]*_SC[0-9]+\.fits")
    32	
    33	MET_EPOCH_MJD = 51910.0  # 2001-01-01 00:00:00 UTC (leap seconds ignored: <5 s,
    34	                         # negligible against the >=100 s windows used here)
    35	
    36	
    37	def mjd_to_met(mjd: float) -> float:
    38	    return (mjd - MET_EPOCH_MJD) * 86400.0
    39	
    40	
    41	def met_to_mjd(met: float) -> float:
    42	    return met / 86400.0 + MET_EPOCH_MJD
    43	
    44	
    45	@dataclass
    46	class FetchResult:
    47	    name: str
    48	    query_url: str
    49	    status: str            # "ok" | "cached" | error string
    50	    ph_files: list
    51	    ft2: str | None
    52	    n_ph_chunks: int
    53	    dest: str
    54	
    55	
    56	def submit(ra: float, dec: float, radius_deg: float,
    57	           met_start: float, met_stop: float,
    58	           emin_mev: float = 100.0, emax_mev: float = 1e5) -> str:
    59	    """Submit a LATDataQuery; return the result-page URL (processing is async
    60	    server-side — pair with poll_download)."""
    61	    from astropy.coordinates import SkyCoord
    62	    import astropy.units as u
    63	    from astroquery.fermi import FermiLAT
    64	    return FermiLAT.query_object_async(
    65	        SkyCoord(ra * u.deg, dec * u.deg, frame="fk5"),
    66	        searchradius=str(radius_deg),
    67	        obsdates=f"{met_start}, {met_stop}", timesys="MET",
    68	        energyrange_MeV=f"{emin_mev:.0f}, {emax_mev:.0f}",
    69	        LATdatatype="Photon", spacecraftdata=True)
    70	
    71	
    72	def poll_download(name: str, query_url: str, dest: Path,
    73	                  max_wait_min: float = 45.0, poll_s: float = 45.0) -> FetchResult:
    74	    """Poll the result page; once ready, download every PH chunk + the SC file."""
    75	    dest = Path(dest)
    76	    dest.mkdir(parents=True, exist_ok=True)
    77	    manifest = dest / "fetch_manifest.json"
    78	    if manifest.exists():
    79	        prior = json.loads(manifest.read_text())
    80	        if prior.get("status") == "ok":
    81	            return FetchResult(**{**prior, "status": "cached"})
    82	
    83	    t0 = time.time()
    84	    while True:
    85	        try:
    86	            html = requests.get(query_url, timeout=30).text
    87	        except Exception as e:
    88	            return FetchResult(name, query_url, f"poll_error: {e}", [], None, 0, str(dest))
    89	        if "wget" in html:
    90	            ph_urls = sorted(set(PH_RE.findall(html)))
    91	            sc_urls = sorted(set(SC_RE.findall(html)))
    92	            if not ph_urls or not sc_urls:
    93	                return FetchResult(name, query_url, "no_PH_SC_links", [], None, 0, str(dest))
    94	            ph_files = []
    95	            try:
    96	                for i, u_ in enumerate(ph_urls):
    97	                    p = dest / f"ph_{i:04d}.fits"
    98	                    p.write_bytes(requests.get(u_, timeout=1200).content)
    99	                    ph_files.append(str(p))
   100	                ft2 = dest / "ft2.fits"
   101	                ft2.write_bytes(requests.get(sc_urls[0], timeout=1200).content)
   102	            except Exception as e:
   103	                return FetchResult(name, query_url, f"download_error: {e}",
   104	                                   ph_files, None, len(ph_files), str(dest))
   105	            (dest / "ph_list.txt").write_text("\n".join(ph_files) + "\n")
   106	            res = FetchResult(name, query_url, "ok", ph_files, str(ft2),
   107	                              len(ph_files), str(dest))
   108	            manifest.write_text(json.dumps(asdict(res), indent=2))
   109	            return res
   110	        if (time.time() - t0) / 60.0 > max_wait_min:
   111	            return FetchResult(name, query_url, f"timeout_{max_wait_min:.0f}min",
   112	                               [], None, 0, str(dest))
   113	        time.sleep(poll_s)
   114	
   115	
   116	def fetch(name: str, ra: float, dec: float, radius_deg: float,
   117	          met_start: float, met_stop: float, dest: Path,
   118	          max_wait_min: float = 45.0) -> FetchResult:
   119	    """submit + poll + download, cache-aware (reuses a prior 'ok' manifest)."""
   120	    dest = Path(dest)
   121	    manifest = dest / "fetch_manifest.json"
   122	    if manifest.exists():
   123	        prior = json.loads(manifest.read_text())
   124	        if prior.get("status") == "ok":
   125	            return FetchResult(**{**prior, "status": "cached"})
   126	    url = submit(ra, dec, radius_deg, met_start, met_stop)
   127	    return poll_download(name, url, dest, max_wait_min=max_wait_min)
   128	
   129	
   130	if __name__ == "__main__":
   131	    import argparse
   132	    ap = argparse.ArgumentParser(description="Fetch LAT FT1/FT2 for a position+window.")
   133	    ap.add_argument("name"); ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
   134	    ap.add_argument("met_start", type=float); ap.add_argument("met_stop", type=float)
   135	    ap.add_argument("--radius", type=float, default=15.0)
   136	    ap.add_argument("--dest", default=None)
   137	    ap.add_argument("--url", default=None, help="poll an already-submitted query URL")
   138	    a = ap.parse_args()
   139	    dest = Path(a.dest or f"/Users/salim/Desktop/Projects/RubinLAT/data/fetch/{a.name}")
   140	    if a.url:
   141	        r = poll_download(a.name, a.url, dest)
   142	    else:
   143	        r = fetch(a.name, a.ra, a.dec, a.radius, a.met_start, a.met_stop, dest)
   144	    print(json.dumps(asdict(r), indent=2))

exec
/bin/zsh -lc 'nl -ba engine/prep.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat prep — fermitools data preparation for both science channels.
     2	
     3	Layer 3: fetched PH chunks + FT2  ->  analysis-ready products in a working dir.
     4	
     5	GRB channel (short window, unbinned) — the VALIDATED stage2 chain from
     6	LAT_Localization_Systematics/code/stage2_localize.py, generalized to @ph_list
     7	input:  gtselect -> gtmktime -> gtltcube -> model.xml -> gtdiffrsp -> gtexpmap.
     8	Products match what rubinlat_search.seeded_likelihood expects
     9	(diffrsp.fits / ft2.fits / expmap.fits / ltcube.fits / model.xml), plus
    10	ft1.fits (= the ROI-selected merge, for the triplet search).
    11	
    12	SN channel (long window, BINNED) — single-component translation of the
    13	A&A 709, A229 (2026) SN 2017egm configuration (see
    14	notes/sn2017egm_regression_target.md):  0.1-100 GeV, evclass=128 evtype=3,
    15	10x10 deg ROI, 0.05 deg pixels, 8 log bins/decade, 4FGL-DR4 sources to 15 deg
    16	(norms free < 3 deg), gll_iem_v07 + iso_P8R3_SOURCE_V3_v1.
    17	KNOWN single-component deviations from the paper (documented, gate widened to
    18	TS in [20, 40] accordingly): no PSF-type summed likelihood; one zmax=90 cut for
    19	the whole band (paper: 90 below / 105 above 1 GeV); no edisp unless BinnedConfig
    20	is available.
    21	"""
    22	from __future__ import annotations
    23	
    24	import json
    25	import shutil
    26	from pathlib import Path
    27	
    28	FERMI = Path("/Users/salim/anaconda3/envs/threeML/share/fermitools")
    29	GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
    30	ISO_SOURCE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
    31	FGL_CATALOG = Path("/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit")
    32	IRF = "P8R3_SOURCE_V3"   # SSC delivers SOURCE class; matching IRF
    33	
    34	
    35	def run_gt(tool, **params):
    36	    from GtApp import GtApp
    37	    a = GtApp(tool)
    38	    for k, v in params.items():
    39	        a[k] = v
    40	    a.run()
    41	
    42	
    43	def n_events(p: Path) -> int:
    44	    from astropy.io import fits
    45	    with fits.open(p) as h:
    46	        return len(h["EVENTS"].data)
    47	
    48	
    49	# --- shared XML blocks --------------------------------------------------------
    50	
    51	def _target_block(name, ra, dec, gamma=-2.0, free_index=False):
    52	    fi = "1" if free_index else "0"
    53	    return f"""  <source name="{name}" type="PointSource">
    54	    <spectrum type="PowerLaw">
    55	      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
    56	      <parameter free="{fi}" max="-1.0" min="-5.0" name="Index" scale="1.0" value="{gamma}"/>
    57	      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    58	    </spectrum>
    59	    <spatialModel type="SkyDirFunction">
    60	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra}"/>
    61	      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="{dec}"/>
    62	    </spatialModel>
    63	  </source>"""
    64	
    65	
    66	def _gal_block(norm: float | None = None):
    67	    """norm=None -> free normalization; a value -> frozen at that value
    68	    (the A&A 709 A229 W2 recipe freezes Gal at its 20-month value 0.89)."""
    69	    free = "1" if norm is None else "0"
    70	    val = 1.0 if norm is None else norm
    71	    return f"""  <source name="GalDiffuse" type="DiffuseSource">
    72	    <spectrum type="PowerLaw">
    73	      <parameter free="{free}" max="10" min="0.1" name="Prefactor" scale="1.0" value="{val}"/>
    74	      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
    75	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    76	    </spectrum>
    77	    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
    78	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    79	    </spatialModel>
    80	  </source>"""
    81	
    82	
    83	def _iso_block():
    84	    return f"""  <source name="IsoDiffuse" type="DiffuseSource">
    85	    <spectrum file="{ISO_SOURCE}" type="FileFunction">
    86	      <parameter free="1" max="100" min="0.01" name="Normalization" scale="1.0" value="1.0"/>
    87	    </spectrum>
    88	    <spatialModel type="ConstantValue">
    89	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    90	    </spatialModel>
    91	  </source>"""
    92	
    93	
    94	def _write_xml(path: Path, blocks, title):
    95	    body = "\n".join(blocks)
    96	    path.write_text(f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n')
    97	
    98	
    99	# --- GRB channel (unbinned, validated stage2 chain) ---------------------------
   100	
   101	def prep_grb(wd: Path, name: str, ra: float, dec: float, t0_met: float,
   102	             ph_list: Path, ft2: Path,
   103	             tstart_rel: float = -300.0, tstop_rel: float = 1000.0,
   104	             roi: float = 12.0, force: bool = False) -> dict:
   105	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   106	    if not (wd / "ft2.fits").exists():
   107	        shutil.copy(ft2, wd / "ft2.fits")
   108	
   109	    sel = wd / "selected.fits"
   110	    if force or not sel.exists():
   111	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   112	               ra=ra, dec=dec, rad=roi,
   113	               tmin=t0_met + tstart_rel, tmax=t0_met + tstop_rel,
   114	               emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
   115	    if not (wd / "ft1.fits").exists():
   116	        shutil.copy(sel, wd / "ft1.fits")   # merged ROI selection, for triplet
   117	
   118	    mkt = wd / "gtmktime.fits"
   119	    if force or not mkt.exists():
   120	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   121	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
   122	    n = n_events(mkt)
   123	    if n < 5:
   124	        return dict(status="FAIL_too_few_events", n_events=n)
   125	
   126	    ltc = wd / "ltcube.fits"
   127	    if force or not ltc.exists():
   128	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   129	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=105.0)
   130	
   131	    _write_xml(wd / "model.xml",
   132	               [_target_block(name, ra, dec), _gal_block(), _iso_block()],
   133	               f"{name} model")
   134	    _write_xml(wd / "model_nogrb.xml", [_gal_block(), _iso_block()],
   135	               f"{name} null model")
   136	
   137	    drsp = wd / "diffrsp.fits"
   138	    if force or not drsp.exists():
   139	        shutil.copy(mkt, drsp)
   140	        run_gt("gtdiffrsp", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   141	               srcmdl=str(wd / "model.xml"), irfs=IRF)
   142	
   143	    emp = wd / "expmap.fits"
   144	    if force or not emp.exists():
   145	        run_gt("gtexpmap", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   146	               expcube=str(ltc), outfile=str(emp),
   147	               irfs=IRF, srcrad=roi + 10, nlong=120, nlat=120, nenergies=20)
   148	
   149	    return dict(status="ok", n_events=n, wd=str(wd), channel="grb")
   150	
   151	
   152	# --- SN channel (binned, long window) ----------------------------------------
   153	
   154	def prep_sn(wd: Path, name: str, ra: float, dec: float,
   155	            met_start: float, met_stop: float,
   156	            ph_list: Path, ft2: Path,
   157	            select_rad: float = 15.0, npix: int = 200, binsz: float = 0.05,
   158	            enumbins: int = 24, zmax: float = 100.0,
   159	            fgl_radius: float = 15.0, free_radius: float = 3.0,
   160	            gal_norm: float | None = None, free_sources: tuple = (),
   161	            edisp_bins: int = -2,
   162	            force: bool = False) -> dict:
   163	    """gal_norm: None -> Gal diffuse norm free; value -> frozen (paper W2: 0.89).
   164	    free_sources: 4FGL names whose norms are freed regardless of free_radius.
   165	    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
   166	    import sys
   167	    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code" / "vendor" / "lat_loc"))
   168	    from add_4fgl import build_4fgl_blocks
   169	
   170	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   171	    if not (wd / "ft2.fits").exists():
   172	        shutil.copy(ft2, wd / "ft2.fits")
   173	
   174	    sel = wd / "selected.fits"
   175	    if force or not sel.exists():
   176	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   177	               ra=ra, dec=dec, rad=select_rad,
   178	               tmin=met_start, tmax=met_stop,
   179	               emin=100.0, emax=1e5, zmax=zmax, evclass=128, evtype=3)
   180	    mkt = wd / "gtmktime.fits"
   181	    if force or not mkt.exists():
   182	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   183	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)",
   184	               roicut="no")
   185	    n = n_events(mkt)
   186	    if n < 50:
   187	        return dict(status="FAIL_too_few_events", n_events=n)
   188	
   189	    ltc = wd / "ltcube.fits"
   190	    if force or not ltc.exists():
   191	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   192	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=zmax)
   193	
   194	    ccube = wd / "ccube.fits"
   195	    if force or not ccube.exists():
   196	        run_gt("gtbin", algorithm="CCUBE", evfile=str(mkt),
   197	               scfile=str(wd / "ft2.fits"), outfile=str(ccube),
   198	               nxpix=npix, nypix=npix, binsz=binsz, coordsys="CEL",
   199	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   200	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   201	
   202	    bexp = wd / "bexpmap.fits"
   203	    if force or not bexp.exists():
   204	        # must cover every model source (fgl_radius) + PSF margin, else
   205	        # gtsrcmaps dies with "outside of the map boundaries": 35 deg wide
   206	        run_gt("gtexpcube2", infile=str(ltc), cmap="none", outfile=str(bexp),
   207	               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
   208	               nxpix=700, nypix=700, binsz=binsz, coordsys="CEL",
   209	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   210	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   211	
   212	    blocks = [_target_block(name, ra, dec, gamma=-2.0, free_index=False),
   213	              _gal_block(gal_norm), _iso_block()]
   214	    fgl_blocks, n4fgl = build_4fgl_blocks(str(FGL_CATALOG), ra, dec, fgl_radius,
   215	                                          free_radius=free_radius,
   216	                                          exclude_radius=0.1)
   217	    if free_sources:   # free the norms of specifically named 4FGL sources
   218	        fgl_blocks = [
   219	            (b.replace('free="0" max="1e4" min="1e-4" name="Prefactor"',
   220	                       'free="1" max="1e4" min="1e-4" name="Prefactor"')
   221	             if any(fs in b.split("\n", 1)[0] for fs in free_sources) else b)
   222	            for b in fgl_blocks]
   223	    _write_xml(wd / "model.xml", blocks + fgl_blocks, f"{name} + 4FGL-DR4")
   224	
   225	    srcmaps = wd / "srcmaps.fits"
   226	    if force or not srcmaps.exists():
   227	        run_gt("gtsrcmaps", scfile=str(wd / "ft2.fits"), expcube=str(ltc),
   228	               cmap=str(ccube), srcmdl=str(wd / "model.xml"),
   229	               bexpmap=str(bexp), outfile=str(srcmaps), irfs=IRF,
   230	               edisp_bins=edisp_bins, ptsrc="yes")
   231	
   232	    meta = dict(status="ok", n_events=n, n_4fgl=n4fgl, wd=str(wd), channel="sn",
   233	                npix=npix, binsz=binsz, enumbins=enumbins, zmax=zmax,
   234	                edisp_bins=edisp_bins, gal_norm=gal_norm,
   235	                free_sources=list(free_sources))
   236	    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
   237	    return meta

exec
/bin/zsh -lc "nl -ba engine/rubinlat_search.py | sed -n '1,260p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat-search — seeded Fermi-LAT search at a broker-supplied position.
     2	
     3	THE ENGINE (the project's value-add; NOT a broker). Given a sky position and a
     4	reference time, it runs the LAT "our job":
     5	    (1) seeded unbinned likelihood  -> TS, flux OR 95% upper limit, index
     6	    (2) seeded TS map               -> is there an excess, and where
     7	    (3) photon triplet/multiplet    -> few-photon GRB-like clustering (GRB channel)
     8	    (4) sigma_sys-aware region      -> corrected R90 via the validated calibration
     9	    (5) a per-alert report (JSON + markdown)
    10	
    11	Reuses the VALIDATED code from the sibling LAT_Localization_Systematics project
    12	(localize_validated / stage2 chain / lat_sigma_sys). Data prep (gtselect ...
    13	gtexpmap) is reused from stage2; this module wires the analysis + report.
    14	
    15	Env: the threeML conda env (fermitools). fermi_env() initializes FERMI_DIR/
    16	CALDB/PFILES so the module is runnable without a pre-activated shell.
    17	"""
    18	from __future__ import annotations
    19	
    20	import json
    21	import math
    22	import os
    23	import tempfile
    24	from dataclasses import dataclass, asdict
    25	from pathlib import Path
    26	
    27	import numpy as np
    28	from astropy.io import fits
    29	from astropy.coordinates import SkyCoord
    30	import astropy.units as u
    31	
    32	# --- environment -------------------------------------------------------------
    33	
    34	def fermi_env(conda_prefix: str = "/Users/salim/anaconda3/envs/threeML") -> dict:
    35	    """Set the fermitools env vars in-process (the activate script mis-set
    36	    FERMI_DIR to base anaconda; we point everything at the threeML env)."""
    37	    fd = Path(conda_prefix) / "share" / "fermitools"
    38	    caldb = fd / "data" / "caldb"
    39	    pfiles = Path(tempfile.gettempdir()) / "rl_pfiles"
    40	    pfiles.mkdir(exist_ok=True)
    41	    for par in (fd / "syspfiles").glob("*.par"):
    42	        dst = pfiles / par.name
    43	        if not dst.exists():
    44	            dst.write_bytes(par.read_bytes())
    45	    env = {
    46	        # gt tools are executables in the env's bin/ — GtApp shells out to them,
    47	        # so PATH must include it (stage2 always ran inside an activated env)
    48	        "PATH": f"{Path(conda_prefix) / 'bin'}:{os.environ.get('PATH', '')}",
    49	        "FERMI_DIR": str(fd), "INST_DIR": str(fd), "FERMI_INST_DIR": str(fd),
    50	        "EXTFILESSYS": str(fd / "refdata" / "fermi"),
    51	        "TIMING_DIR": str(fd / "refdata" / "fermi" / "jplephem"),
    52	        "CALDB": str(caldb),
    53	        "CALDBALIAS": str(caldb / "software" / "tools" / "alias_config.fits"),
    54	        "CALDBCONFIG": str(caldb / "software" / "tools" / "caldb.config"),
    55	        "CALDBROOT": str(caldb),
    56	        "PFILES": f"{pfiles};{fd / 'syspfiles'}",
    57	    }
    58	    os.environ.update(env)
    59	    return env
    60	
    61	
    62	# --- results dataclasses -----------------------------------------------------
    63	
    64	@dataclass
    65	class LikelihoodResult:
    66	    ts: float
    67	    detected: bool          # TS >= detection gate
    68	    index: float | None
    69	    index_err: float | None
    70	    flux: float | None      # ph/cm2/s, if detected
    71	    flux_err: float | None
    72	    upper_limit: float | None   # 95% CL ph/cm2/s, if not detected
    73	    npred: float
    74	
    75	
    76	@dataclass
    77	class TripletResult:
    78	    n_photons: int
    79	    best_multiplet: int
    80	    max_energy_mev: float
    81	    window_s: float
    82	    radius_deg: float
    83	    photons: list          # [(met, energy_mev, sep_deg), ...]
    84	
    85	
    86	@dataclass
    87	class SearchReport:
    88	    ra_deg: float
    89	    dec_deg: float
    90	    t0_met: float
    91	    channel: str
    92	    theta_off_deg: float | None
    93	    likelihood: dict
    94	    triplet: dict | None
    95	    sigma_sys_deg: float | None
    96	    r90_total_deg: float | None
    97	    verdict: str
    98	    refined: dict | None = None   # TS-map position refinement (GRB detections)
    99	
   100	
   101	DETECTION_TS = 25.0          # 5-sigma gate (the LTF/validated threshold)
   102	
   103	
   104	def _upper_limit_95(like, name: str) -> float | None:
   105	    """95% CL integral UL, 0.1-100 GeV. Bayesian (Helene) calc_int is the
   106	    documented convention (notes/sn2017egm_regression_target.md: 'ULs via
   107	    IntegralUpperLimit.calc_int, 95% CL') and behaves correctly at the
   108	    zero-count floor where the profile method under-covers; fall back to the
   109	    profile UpperLimits only if calc_int fails."""
   110	    try:
   111	        import IntegralUpperLimit
   112	        ul, _ = IntegralUpperLimit.calc_int(like, name, cl=0.95,
   113	                                            emin=100, emax=100000)
   114	        return float(ul)
   115	    except Exception:
   116	        try:
   117	            from UpperLimits import UpperLimits
   118	            return float(UpperLimits(like)[name].compute(emin=100, emax=100000)[0])
   119	        except Exception:
   120	            return None
   121	
   122	
   123	# --- (1) seeded likelihood ---------------------------------------------------
   124	
   125	def seeded_likelihood(wd: Path, name: str, ra: float, dec: float,
   126	                      irf: str = "P8R3_SOURCE_V3",
   127	                      events: str = "diffrsp.fits") -> LikelihoodResult:
   128	    """Unbinned likelihood at the seed. Detects (TS>=25) -> flux+index, else a
   129	    95% CL integral upper limit. Reuses the cached data-prep products in wd."""
   130	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
   131	    from UpperLimits import UpperLimits
   132	
   133	    obs = UnbinnedObs(str(wd / events), str(wd / "ft2.fits"),
   134	                      expMap=str(wd / "expmap.fits"), expCube=str(wd / "ltcube.fits"),
   135	                      irfs=irf)
   136	    like = UnbinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   137	    like.fit(verbosity=0)
   138	    ts = float(like.Ts(name))
   139	    npred = float(like.NpredValue(name))
   140	    detected = ts >= DETECTION_TS
   141	    idx = idx_err = flux = flux_err = ul = None
   142	    try:
   143	        idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   144	        idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   145	    except Exception:
   146	        pass
   147	    if detected:
   148	        flux = float(like.flux(name, energyFlux=False))
   149	        try:
   150	            flux_err = float(like.fluxError(name, energyFlux=False))
   151	        except Exception:
   152	            flux_err = None
   153	    else:
   154	        ul = _upper_limit_95(like, name)
   155	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul, npred)
   156	
   157	
   158	# --- (1b) binned likelihood (SN channel: long window, prep_sn products) ------
   159	
   160	def seeded_binned_likelihood(wd: Path, name: str,
   161	                             irf: str = "P8R3_SOURCE_V3",
   162	                             free_index_refit: bool = True) -> LikelihoodResult:
   163	    """Binned likelihood on prep_sn products (srcmaps/ltcube/bexpmap/model.xml).
   164	    Detection fit runs with the model's frozen Gamma=2 (the paper's
   165	    trial-minimizing convention); on detection, the index is freed and refit
   166	    to report a spectrum."""
   167	    from BinnedAnalysis import BinnedObs, BinnedAnalysis
   168	
   169	    obs = BinnedObs(srcMaps=str(wd / "srcmaps.fits"),
   170	                    expCube=str(wd / "ltcube.fits"),
   171	                    binnedExpMap=str(wd / "bexpmap.fits"), irfs=irf)
   172	    # honor the prep's energy-dispersion setting (paper: edisp_bins=-2)
   173	    config = None
   174	    try:
   175	        import json as _json
   176	        eb = _json.loads((wd / "prep_meta.json").read_text()).get("edisp_bins", 0)
   177	        if eb:
   178	            from BinnedAnalysis import BinnedConfig
   179	            config = BinnedConfig(edisp_bins=int(eb))
   180	    except Exception:
   181	        config = None
   182	    if config is not None:
   183	        like = BinnedAnalysis(obs, str(wd / "model.xml"),
   184	                              optimizer="NewMinuit", config=config)
   185	    else:
   186	        like = BinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   187	    like.fit(verbosity=0)
   188	    ts = float(like.Ts(name))
   189	    npred = float(like.NpredValue(name))
   190	    idx = idx_err = flux = flux_err = ul = None
   191	    # The reference analyses (A&A 709 A229 Sect. 3.3) quote the 2-dof TS with
   192	    # the index FREE; refit whenever the frozen-Gamma fit shows a hint, so the
   193	    # reported TS follows the same convention.
   194	    if ts >= 10.0 and free_index_refit:
   195	        try:
   196	            like.model[name].funcs["Spectrum"].getParam("Index").setFree(True)
   197	            like.fit(verbosity=0)
   198	            ts = float(like.Ts(name))
   199	            idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   200	            idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   201	        except Exception:
   202	            pass
   203	    detected = ts >= DETECTION_TS
   204	    if detected:
   205	        flux = float(like.flux(name, energyFlux=False))
   206	        try:
   207	            flux_err = float(like.fluxError(name, energyFlux=False))
   208	        except Exception:
   209	            flux_err = None
   210	    else:
   211	        ul = _upper_limit_95(like, name)
   212	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul, npred)
   213	
   214	
   215	# --- (2) TS-map position refinement (GRB detections) --------------------------
   216	# Ported from the VALIDATED stage2_localize.py (fit_r90 + gttsmap null-model
   217	# convention: the TS map is computed with the no-target model, per the LTF).
   218	
   219	def _fit_r90(tsmap_path: Path) -> dict:
   220	    from astropy.wcs import WCS
   221	    with fits.open(tsmap_path) as h:
   222	        ts = h[0].data.astype(float)
   223	        wcs = WCS(h[0].header)
   224	    iy, ix = np.unravel_index(np.argmax(ts), ts.shape)
   225	    ts_max = float(ts[iy, ix])
   226	    best_ra, best_dec = [float(x) for x in wcs.all_pix2world(ix, iy, 0)]
   227	    yy, xx = np.indices(ts.shape)
   228	    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
   229	    sep = SkyCoord(best_ra * u.deg, best_dec * u.deg).separation(
   230	        SkyCoord(ra_g * u.deg, dec_g * u.deg)).degree
   231	    r90 = float(sep[ts >= ts_max - 4.61].max()) if (ts >= ts_max - 4.61).any() else float("nan")
   232	    r68 = float(sep[ts >= ts_max - 2.30].max()) if (ts >= ts_max - 2.30).any() else float("nan")
   233	    hw = (ts.shape[0] / 2.0) * abs(wcs.wcs.cdelt[0])
   234	    return dict(best_ra=best_ra, best_dec=best_dec, ts_max=ts_max,
   235	                r90_stat_deg=r90, r68_stat_deg=r68,
   236	                map_half_width_deg=hw, r90_at_map_edge=bool(r90 > 0.9 * hw))
   237	
   238	
   239	def refine_position(wd: Path, ra: float, dec: float,
   240	                    half_deg: float = 0.5, binsz: float = 0.02,
   241	                    irf: str = "P8R3_SOURCE_V3") -> dict:
   242	    """Unbinned gttsmap around the seed with the null (no-target) model, then
   243	    argmax + Delta-TS contour radii. Requires prep_grb products in wd."""
   244	    from GtApp import GtApp
   245	    tsmap = wd / "tsmap_nogrb.fits"
   246	    if not tsmap.exists():
   247	        nside = int(round(2 * half_deg / binsz))
   248	        a = GtApp("gttsmap")
   249	        for k, v in dict(
   250	                scfile=str(wd / "ft2.fits"), evfile=str(wd / "diffrsp.fits"),
   251	                expcube=str(wd / "ltcube.fits"), expmap=str(wd / "expmap.fits"),
   252	                srcmdl=str(wd / "model_nogrb.xml"), outfile=str(tsmap),
   253	                irfs=irf, optimizer="MINUIT", ftol=1e-3, statistic="UNBINNED",
   254	                nxpix=nside, nypix=nside, binsz=binsz,
   255	                coordsys="CEL", xref=ra, yref=dec, proj="AIT").items():
   256	            a[k] = v
   257	        a.run()
   258	    fit = _fit_r90(tsmap)
   259	    fit["offset_from_seed_deg"] = float(
   260	        SkyCoord(fit["best_ra"] * u.deg, fit["best_dec"] * u.deg).separation(

exec
/bin/zsh -lc "nl -ba engine/rubinlat_search.py | sed -n '261,520p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   261	            SkyCoord(ra * u.deg, dec * u.deg)).deg)
   262	    return fit
   263	
   264	
   265	# --- auto-covariates ----------------------------------------------------------
   266	
   267	def find_observable_t0(ft2: Path, ra: float, dec: float,
   268	                       duration_s: float = 1300.0,
   269	                       max_theta_deg: float = 40.0) -> float | None:
   270	    """Scan an FT2 file for the first contiguous stretch of >= duration_s with
   271	    the target within max_theta_deg of boresight; return a MET such that
   272	    [t-300, t+1000] fits inside it. None if the target never enters the FoV.
   273	    (The LAT sees ~20% of the sky at a time — an arbitrary position+epoch has
   274	    no exposure more often than not; callers must check, not assume.)"""
   275	    with fits.open(ft2) as h:
   276	        sc = h["SC_DATA"].data
   277	    tgt = SkyCoord(ra * u.deg, dec * u.deg)
   278	    z = SkyCoord(sc["RA_SCZ"] * u.deg, sc["DEC_SCZ"] * u.deg)
   279	    ok = z.separation(tgt).deg <= max_theta_deg
   280	    start_i = None
   281	    for i, good in enumerate(ok):
   282	        if good and start_i is None:
   283	            start_i = i
   284	        elif not good and start_i is not None:
   285	            if sc["STOP"][i - 1] - sc["START"][start_i] >= duration_s:
   286	                return float(sc["START"][start_i]) + 300.0
   287	            start_i = None
   288	    if start_i is not None and sc["STOP"][-1] - sc["START"][start_i] >= duration_s:
   289	        return float(sc["START"][start_i]) + 300.0
   290	    return None
   291	
   292	
   293	def theta_off_from_ft2(ft2: Path, ra: float, dec: float, met: float) -> float | None:
   294	    """Off-axis angle of (ra, dec) from the LAT boresight at the FT2 sample
   295	    nearest to `met` (good to the 30 s FT2 cadence — plenty for sigma_sys)."""
   296	    try:
   297	        with fits.open(ft2) as h:
   298	            sc = h["SC_DATA"].data
   299	        i = int(np.argmin(np.abs(sc["START"] - met)))
   300	        z = SkyCoord(sc["RA_SCZ"][i] * u.deg, sc["DEC_SCZ"][i] * u.deg)
   301	        return float(z.separation(SkyCoord(ra * u.deg, dec * u.deg)).deg)
   302	    except Exception:
   303	        return None
   304	
   305	
   306	# --- (3) photon triplet / multiplet search -----------------------------------
   307	
   308	def triplet_search(ft1: Path, ra: float, dec: float, t0_met: float,
   309	                   window_s: float = 3 * 86400.0, radius_deg: float = 1.0,
   310	                   emin_mev: float = 100.0) -> TripletResult:
   311	    """Few-photon clustering near the seed (GRB-like path). Counts photons in a
   312	    space-time box around (ra, dec, t0) and reports the largest temporal
   313	    multiplet. A calibrated FAR is future work (M2 of the science plan); this
   314	    reports the raw cluster for triage."""
   315	    seed = SkyCoord(ra * u.deg, dec * u.deg)
   316	    with fits.open(ft1) as h:
   317	        ev = h["EVENTS"].data
   318	        t, e = ev["TIME"], ev["ENERGY"]
   319	        c = SkyCoord(ev["RA"] * u.deg, ev["DEC"] * u.deg)
   320	    sep = c.separation(seed).deg
   321	    m = (sep <= radius_deg) & (e >= emin_mev) & \
   322	        (t >= t0_met - window_s) & (t <= t0_met + window_s)
   323	    tt, ee, ss = t[m], e[m], sep[m]
   324	    order = np.argsort(tt)
   325	    tt, ee, ss = tt[order], ee[order], ss[order]
   326	    # largest run of photons within any 100 s sub-window (temporal multiplet)
   327	    best = 0
   328	    for i in range(len(tt)):
   329	        j = np.searchsorted(tt, tt[i] + 100.0, side="right")
   330	        best = max(best, int(j - i))
   331	    return TripletResult(
   332	        n_photons=int(len(tt)), best_multiplet=best,
   333	        max_energy_mev=float(ee.max()) if len(ee) else 0.0,
   334	        window_s=window_s, radius_deg=radius_deg,
   335	        photons=[(float(a), float(b), float(cc)) for a, b, cc in zip(tt, ee, ss)][:50])
   336	
   337	
   338	# --- (4) sigma_sys-aware region ----------------------------------------------
   339	
   340	def sigma_sys_region(theta_off: float, n_phot: float, emax_gev: float,
   341	                     gamma: float, r90_stat: float | None):
   342	    """Corrected region via the validated calibration (GRB-domain only)."""
   343	    import sys
   344	    sys.path.insert(0, "/Users/salim/Desktop/Projects/LAT_Localization_Systematics")
   345	    import lat_sigma_sys as L
   346	    ss = L.sigma_sys(theta_off, n_phot, emax_gev, gamma)  # (median, p16, p84)
   347	    r90t = None
   348	    if r90_stat is not None:
   349	        r90t = L.r90_corrected(r90_stat, theta_off, n_phot, emax_gev, gamma)[0]  # median
   350	    return float(ss[0]), (float(r90t) if r90t is not None else None)
   351	
   352	
   353	# --- driver + report ---------------------------------------------------------
   354	
   355	def run_search(wd, ra, dec, t0_met, name="TARGET", channel="grb",
   356	               theta_off=None, emax_gev=None, r90_stat=None, gamma=-2.0):
   357	    """Orchestrate the seeded search on prepared data in `wd` and build a report.
   358	    `wd` must already contain the fermitools products (ft1/ft2/diffrsp/expmap/
   359	    ltcube/model.xml) — data prep is the stage2 chain, reused separately."""
   360	    wd = Path(wd)
   361	    fermi_env()
   362	
   363	    binned = channel == "sn" and (wd / "srcmaps.fits").exists()
   364	    if binned:
   365	        lk = seeded_binned_likelihood(wd, name)
   366	    else:
   367	        lk = seeded_likelihood(wd, name, ra, dec)
   368	    trip = None
   369	    if channel == "grb":
   370	        trip = triplet_search(wd / "ft1.fits", ra, dec, t0_met)
   371	
   372	    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
   373	    # calibration is for short-window GRB localizations; never applied to SN)
   374	    if channel == "grb":
   375	        if theta_off is None:
   376	            theta_off = theta_off_from_ft2(wd / "ft2.fits", ra, dec, t0_met)
   377	        if emax_gev is None and trip and trip.n_photons > 0:
   378	            emax_gev = trip.max_energy_mev / 1000.0
   379	
   380	    # TS-map refinement for GRB detections (needs prep_grb's null model)
   381	    refined = None
   382	    if (channel == "grb" and lk.detected
   383	            and (wd / "model_nogrb.xml").exists()):
   384	        try:
   385	            refined = refine_position(wd, ra, dec)
   386	            if r90_stat is None:
   387	                r90_stat = refined["r90_stat_deg"]
   388	        except Exception as e:
   389	            refined = dict(error=str(e))
   390	
   391	    n_phot = lk.npred
   392	    ss_deg = r90t = None
   393	    if channel == "grb" and theta_off is not None and emax_gev is not None:
   394	        ss_deg, r90t = sigma_sys_region(theta_off, max(n_phot, 1.0), emax_gev,
   395	                                        lk.index or gamma, r90_stat)
   396	
   397	    if lk.detected:
   398	        verdict = (f"LAT DETECTION: TS={lk.ts:.0f} (>=%.0f), flux={lk.flux:.2e} ph/cm2/s. "
   399	                   % DETECTION_TS) + "Report to team; candidate GeV counterpart."
   400	    else:
   401	        uls = f"{lk.upper_limit:.2e}" if lk.upper_limit else "n/a"
   402	        verdict = (f"No LAT detection (TS={lk.ts:.1f} < {DETECTION_TS:.0f}); "
   403	                   f"95% UL = {uls} ph/cm2/s.")
   404	        if trip and trip.best_multiplet >= 3:
   405	            verdict += (f" FLAG: {trip.best_multiplet}-photon multiplet within 100 s "
   406	                        f"({trip.max_energy_mev/1000:.1f} GeV max) — GRB-like, inspect.")
   407	
   408	    rep = SearchReport(
   409	        ra_deg=ra, dec_deg=dec, t0_met=t0_met, channel=channel,
   410	        theta_off_deg=theta_off,
   411	        likelihood=asdict(lk),
   412	        triplet=asdict(trip) if trip else None,
   413	        sigma_sys_deg=ss_deg, r90_total_deg=r90t, verdict=verdict,
   414	        refined=refined)
   415	    return rep
   416	
   417	
   418	def write_report(rep, out_dir):
   419	    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
   420	    (out / "report.json").write_text(json.dumps(asdict(rep), indent=2))
   421	    lk = rep.likelihood
   422	    md = [f"# LAT search report", "",
   423	          f"- Position: RA={rep.ra_deg:.4f}, Dec={rep.dec_deg:.4f}  (channel: {rep.channel})",
   424	          f"- Seeded likelihood: **TS = {lk['ts']:.1f}**, Npred = {lk['npred']:.1f}",
   425	          f"- Detected (TS>=25): **{lk['detected']}**"]
   426	    if lk["detected"]:
   427	        md.append(f"- Flux = {lk['flux']:.3e} ph/cm2/s, index = {lk['index']}")
   428	    else:
   429	        md.append(f"- 95% UL = {lk['upper_limit']}")
   430	    if rep.triplet:
   431	        t = rep.triplet
   432	        md.append(f"- Triplet: {t['n_photons']} photons in box, "
   433	                  f"largest multiplet = {t['best_multiplet']} within 100 s, "
   434	                  f"max E = {t['max_energy_mev']/1000:.1f} GeV")
   435	    if rep.refined and "best_ra" in rep.refined:
   436	        rf = rep.refined
   437	        md.append(f"- Refined position: RA={rf['best_ra']:.4f}, "
   438	                  f"Dec={rf['best_dec']:.4f} (TSmap max={rf['ts_max']:.0f}, "
   439	                  f"R90_stat={rf['r90_stat_deg']:.3f} deg, "
   440	                  f"offset from seed={rf['offset_from_seed_deg']*60:.1f}')")
   441	    if rep.sigma_sys_deg is not None:
   442	        md.append(f"- sigma_sys = {rep.sigma_sys_deg:.3f} deg"
   443	                  + (f", R90_total = {rep.r90_total_deg:.3f} deg" if rep.r90_total_deg else ""))
   444	    md += ["", f"**Verdict:** {rep.verdict}"]
   445	    (out / "report.md").write_text("\n".join(md))
   446	    return out / "report.md"
   447	
   448	
   449	if __name__ == "__main__":
   450	    import argparse
   451	    ap = argparse.ArgumentParser(description="Seeded Fermi-LAT search at a position.")
   452	    ap.add_argument("wd", help="working dir with prepared fermitools products")
   453	    ap.add_argument("ra", type=float); ap.add_argument("dec", type=float)
   454	    ap.add_argument("t0_met", type=float)
   455	    ap.add_argument("--name", default="TARGET")
   456	    ap.add_argument("--channel", choices=["grb", "sn"], default="grb")
   457	    ap.add_argument("--theta", type=float, default=None)
   458	    ap.add_argument("--emax-gev", type=float, default=None)
   459	    ap.add_argument("--r90-stat", type=float, default=None)
   460	    ap.add_argument("--out", default=None)
   461	    a = ap.parse_args()
   462	    rep = run_search(a.wd, a.ra, a.dec, a.t0_met, name=a.name, channel=a.channel,
   463	                     theta_off=a.theta, emax_gev=a.emax_gev, r90_stat=a.r90_stat)
   464	    p = write_report(rep, a.out or (Path(a.wd) / "rubinlat_report"))
   465	    print(p.read_text())

exec
/bin/zsh -lc 'nl -ba engine/connector.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat connector — THIN broker clients (Layer 1).
     2	
     3	Scope guard (user directive 2026-07-21): this is a CONNECTOR to existing
     4	brokers, never a broker of our own. No queues, no Kafka consumers, no identity
     5	model — each client turns an alert/object ID into an AlertTarget(ra, dec, t0,
     6	channel) via one or two REST calls. Live Kafka subscription (Fink/Lasair push)
     7	is a deliberate non-goal here; archival/replay REST lookup covers M1.
     8	
     9	Rubin context (verified in PROJECT_BRIEF §constraints): Rubin alert stream live
    10	2026-02-24; LSST survey since 2026-06-30; Fink began processing Rubin alerts
    11	2026-02-25 (fink-broker.org/news/2026-02-26-first-alerts). Fink serves LSST and
    12	ZTF from DIFFERENT bases (doc.lsst.fink-broker.org/data/ztf_to_lsst):
    13	
    14	  LSST:  https://api.lsst.fink-portal.org   numeric diaObjectId
    15	         /api/v1/sources  (per-alert rows: position + epoch)
    16	         /api/v1/objects  (summary stats)
    17	         /api/v1/resolver (name_or_id — resolves e.g. TNS names)
    18	  ZTF :  https://api.ztf.fink-portal.org    string "ZTF..." objectId
    19	         /api/v1/objects  (per-alert rows, i:/d:/v: prefixed fields)
    20	
    21	LSST per-row field names are schema-evolving (alert packet v11.x is nullable /
    22	partially populated by design — PROJECT_BRIEF [F7]); we therefore parse rows
    23	TOLERANTLY: first key matching ra/dec/epoch candidates wins, and the matched
    24	keys are recorded in AlertTarget.meta for auditability.
    25	
    26	Channel heuristic: classification/tags containing SN/supernova/SLSN -> "sn";
    27	GRB/orphan/afterglow/kilonova/fast -> "grb"; unknown -> "sn" (conservative
    28	long-window choice). Override with --channel at the CLI.
    29	"""
    30	from __future__ import annotations
    31	
    32	import os
    33	from dataclasses import dataclass, field
    34	
    35	import requests
    36	
    37	from fetch import MET_EPOCH_MJD
    38	
    39	FINK_LSST = "https://api.lsst.fink-portal.org"
    40	FINK_ZTF = "https://api.ztf.fink-portal.org"
    41	ALERCE_BASE = "https://api.alerce.online/ztf/v1"
    42	LASAIR_BASE = "https://lasair-ztf.lsst.ac.uk/api"
    43	
    44	GRBLIKE = ("grb", "orphan", "afterglow", "kilonova", "fast", "kn ")
    45	SNLIKE = ("sn", "supernova", "slsn", "ia", "ibc", "ii")
    46	
    47	RA_KEYS = ("i:ra", "ra", "r:ra", "d:ra", "meanra", "ramean")
    48	DEC_KEYS = ("i:dec", "dec", "r:dec", "d:dec", "meandec", "decmean", "decl", "i:decl")
    49	MJD_KEYS = ("r:midpointmjdtai", "i:midpointmjdtai", "midpointmjdtai",
    50	            "i:mjd", "mjd", "firstmjd")
    51	JD_KEYS = ("i:jd", "jd")
    52	CLS_KEYS = ("v:classification", "classification", "v:tags", "tags", "f:tags",
    53	            "r:tags", "d:tag", "class_name")
    54	
    55	
    56	@dataclass
    57	class AlertTarget:
    58	    name: str
    59	    ra: float
    60	    dec: float
    61	    t0_mjd: float          # discovery / first-detection epoch
    62	    channel: str           # "grb" | "sn"
    63	    broker: str
    64	    classification: str
    65	    meta: dict = field(default_factory=dict)
    66	
    67	    @property
    68	    def t0_met(self) -> float:
    69	        return (self.t0_mjd - MET_EPOCH_MJD) * 86400.0
    70	
    71	
    72	def _channel_from_class(cls: str) -> str:
    73	    c = (cls or "").lower()
    74	    if any(k in c for k in GRBLIKE):
    75	        return "grb"
    76	    if any(k in c for k in SNLIKE):
    77	        return "sn"
    78	    return "sn"
    79	
    80	
    81	def _pick(row: dict, candidates) -> tuple[str, object] | tuple[None, None]:
    82	    """First matching key (case-insensitive) in a schema-evolving row."""
    83	    lower = {k.lower(): k for k in row}
    84	    for c in candidates:
    85	        if c in lower:
    86	            return lower[c], row[lower[c]]
    87	    return None, None
    88	
    89	
    90	def _parse_rows(rows: list, name: str, broker: str) -> AlertTarget:
    91	    if not rows:
    92	        raise ValueError(f"{broker}: no alerts for {name}")
    93	    epochs = []
    94	    for r in rows:
    95	        km, vm = _pick(r, MJD_KEYS)
    96	        if km is not None:
    97	            epochs.append((float(vm), r, km))
    98	            continue
    99	        kj, vj = _pick(r, JD_KEYS)
   100	        if kj is not None:
   101	            epochs.append((float(vj) - 2400000.5, r, kj))
   102	    if not epochs:
   103	        raise ValueError(
   104	            f"{broker}: no epoch key in rows; keys seen: {sorted(rows[0])[:20]}")
   105	    epochs.sort(key=lambda t: t[0])
   106	    t0_mjd, _, epoch_key = epochs[0]
   107	    newest = epochs[-1][1]
   108	    kra, ra = _pick(newest, RA_KEYS)
   109	    kdec, dec = _pick(newest, DEC_KEYS)
   110	    if kra is None or kdec is None:
   111	        raise ValueError(
   112	            f"{broker}: no ra/dec key; keys seen: {sorted(newest)[:20]}")
   113	    kcls, cls = _pick(newest, CLS_KEYS)
   114	    cls = str(cls) if cls is not None else ""
   115	    return AlertTarget(
   116	        name=name, ra=float(ra), dec=float(dec), t0_mjd=t0_mjd,
   117	        channel=_channel_from_class(cls), broker=broker, classification=cls,
   118	        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
   119	                                    classification=kcls),
   120	                  n_alerts=len(rows)))
   121	
   122	
   123	# --- Fink / LSST (the Rubin path — primary) ----------------------------------
   124	
   125	def fink_lsst_resolve(name_or_id: str) -> int:
   126	    """Resolve a name (TNS etc.) to a numeric diaObjectId via Fink's resolver."""
   127	    r = requests.post(f"{FINK_LSST}/api/v1/resolver",
   128	                      json={"name_or_id": str(name_or_id),
   129	                            "output-format": "json"}, timeout=30)
   130	    r.raise_for_status()
   131	    hits = r.json()
   132	    if not hits:
   133	        raise ValueError(f"Fink/LSST resolver: nothing for {name_or_id!r}")
   134	    row = hits[0]
   135	    k, v = _pick(row, ("diaobjectid", "i:diaobjectid", "d:diaobjectid"))
   136	    if k is None:
   137	        raise ValueError(f"resolver row lacks diaObjectId; keys: {sorted(row)}")
   138	    return int(v)
   139	
   140	
   141	def from_fink_lsst(object_id: str | int) -> AlertTarget:
   142	    oid = object_id
   143	    if not str(oid).isdigit():
   144	        oid = fink_lsst_resolve(str(object_id))
   145	    r = requests.post(f"{FINK_LSST}/api/v1/sources",
   146	                      json={"diaObjectId": str(oid), "output-format": "json"},
   147	                      timeout=30)
   148	    r.raise_for_status()
   149	    t = _parse_rows(r.json(), str(object_id), "fink-lsst")
   150	    t.meta["diaObjectId"] = int(oid)
   151	    return t
   152	
   153	
   154	# --- Fink / ZTF (legacy replay) ----------------------------------------------
   155	
   156	def from_fink_ztf(object_id: str) -> AlertTarget:
   157	    r = requests.post(f"{FINK_ZTF}/api/v1/objects",
   158	                      json={"objectId": object_id, "output-format": "json"},
   159	                      timeout=30)
   160	    r.raise_for_status()
   161	    return _parse_rows(r.json(), object_id, "fink-ztf")
   162	
   163	
   164	# --- ALeRCE (ZTF; LSST rollout in progress) ----------------------------------
   165	
   166	def from_alerce(object_id: str) -> AlertTarget:
   167	    r = requests.get(f"{ALERCE_BASE}/objects/{object_id}", timeout=30)
   168	    r.raise_for_status()
   169	    o = r.json()
   170	    cls = ""
   171	    try:
   172	        pr = requests.get(f"{ALERCE_BASE}/objects/{object_id}/probabilities",
   173	                          timeout=30).json()
   174	        ranked = [p for p in pr if p.get("ranking") == 1]
   175	        if ranked:
   176	            cls = str(ranked[0].get("class_name", ""))
   177	    except Exception:
   178	        pass
   179	    return AlertTarget(
   180	        name=object_id, ra=float(o["meanra"]), dec=float(o["meandec"]),
   181	        t0_mjd=float(o["firstmjd"]),
   182	        channel=_channel_from_class(cls), broker="alerce", classification=cls)
   183	
   184	
   185	# --- Lasair (token-gated) ----------------------------------------------------
   186	
   187	def from_lasair(object_id: str) -> AlertTarget:
   188	    token = os.environ.get("LASAIR_TOKEN")
   189	    if not token:
   190	        raise RuntimeError(
   191	            "Lasair needs a token: register (free) at "
   192	            "https://lasair-ztf.lsst.ac.uk, then `export LASAIR_TOKEN=...`. "
   193	            "Fink needs no auth — use it for replay.")
   194	    r = requests.get(f"{LASAIR_BASE}/objects/",
   195	                     params={"objectIds": object_id, "format": "json"},
   196	                     headers={"Authorization": f"Token {token}"}, timeout=30)
   197	    r.raise_for_status()
   198	    o = r.json()[0]
   199	    cls = str(o.get("sherlock", {}).get("classification", ""))
   200	    return AlertTarget(
   201	        name=object_id,
   202	        ra=float(o["objectData"]["ramean"]),
   203	        dec=float(o["objectData"]["decmean"]),
   204	        t0_mjd=float(o["objectData"]["jdmin"]) - 2400000.5,
   205	        channel=_channel_from_class(cls), broker="lasair", classification=cls)
   206	
   207	
   208	BROKERS = {"fink-lsst": from_fink_lsst, "fink-ztf": from_fink_ztf,
   209	           "alerce": from_alerce, "lasair": from_lasair}
   210	
   211	
   212	def resolve(object_id: str, broker: str | None = None) -> AlertTarget:
   213	    """Route by ID shape: numeric or TNS-like -> Rubin via Fink/LSST;
   214	    'ZTF...' -> legacy ZTF brokers."""
   215	    if broker:
   216	        return BROKERS[broker](object_id)
   217	    order = (["fink-ztf", "alerce"] if str(object_id).startswith("ZTF")
   218	             else ["fink-lsst"])
   219	    errs = []
   220	    for b in order:
   221	        try:
   222	            return BROKERS[b](object_id)
   223	        except Exception as e:
   224	            errs.append(f"{b}: {e}")
   225	    raise RuntimeError(f"broker lookup failed for {object_id!r} — " + " | ".join(errs))
   226	
   227	
   228	if __name__ == "__main__":
   229	    import argparse, json, dataclasses
   230	    ap = argparse.ArgumentParser(description="Resolve a broker object ID.")
   231	    ap.add_argument("object_id")
   232	    ap.add_argument("--broker", choices=sorted(BROKERS), default=None)
   233	    a = ap.parse_args()
   234	    t = resolve(a.object_id, a.broker)
   235	    print(json.dumps({**dataclasses.asdict(t), "t0_met": t.t0_met}, indent=2))

exec
/bin/zsh -lc 'nl -ba engine/rubinlat_run.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""rubinlat-run — the end-to-end pipeline in one cron-able command.
     2	
     3	    broker alert (or raw position)  ->  fetch  ->  prep  ->  search  ->  report
     4	
     5	Usage:
     6	    rubinlat_run.py --alert ZTF24xxxxxxx [--broker fink] [--channel grb|sn]
     7	    rubinlat_run.py --name X --ra 154.773 --dec 46.453 --t0-mjd 57896 --channel sn
     8	
     9	Windows (per PROFILE_GRB-r1 / PROFILE_SN-r1):
    10	    grb:  T0 - 300 s  ->  T0 + 1000 s,   12 deg selection radius
    11	    sn :  T0         ->  min(T0 + 365 d, now - 12 h),   15 deg radius
    12	
    13	Latency floor: public LAT data lags ~8-12 h, so a window whose end is more
    14	recent than (now - 12 h) cannot be complete. grb windows entirely inside the
    15	latency gap -> exit 2 with the earliest viable run time (cron retries later).
    16	sn windows are truncated to now - 12 h and run with what exists.
    17	
    18	This is deliberately a single sequential command, not a daemon — scheduling
    19	belongs to cron/launchd (or a broker-side Kafka trigger later), not to us.
    20	"""
    21	from __future__ import annotations
    22	
    23	import argparse
    24	import json
    25	import sys
    26	import time
    27	from pathlib import Path
    28	
    29	ENGINE = Path(__file__).resolve().parent
    30	sys.path.insert(0, str(ENGINE))
    31	
    32	from fetch import fetch, mjd_to_met, met_to_mjd
    33	from prep import prep_grb, prep_sn
    34	from rubinlat_search import fermi_env, run_search, write_report
    35	
    36	DATA = ENGINE.parent / "data"
    37	LATENCY_S = 12 * 3600.0
    38	MET_NOW = lambda: time.time() - 978307200.0   # unix epoch of 2001-01-01 UTC
    39	
    40	
    41	def main():
    42	    ap = argparse.ArgumentParser(description="Broker alert -> LAT search -> report.")
    43	    ap.add_argument("--alert", help="broker object ID (e.g. ZTF24aaaaaaa)")
    44	    ap.add_argument("--broker", choices=["fink", "alerce", "lasair"], default=None)
    45	    ap.add_argument("--name", help="target name (with --ra/--dec)")
    46	    ap.add_argument("--ra", type=float); ap.add_argument("--dec", type=float)
    47	    ap.add_argument("--t0-mjd", type=float); ap.add_argument("--t0-met", type=float)
    48	    ap.add_argument("--channel", choices=["grb", "sn"], default=None)
    49	    ap.add_argument("--sn-days", type=float, default=365.0,
    50	                    help="SN monitoring window length in days (default 365)")
    51	    a = ap.parse_args()
    52	
    53	    if a.alert:
    54	        from connector import resolve
    55	        tgt = resolve(a.alert, a.broker)
    56	        name, ra, dec = tgt.name, tgt.ra, tgt.dec
    57	        if name.isdigit():
    58	            # all-numeric source names break gtsrcmaps: CFITSIO parses the
    59	            # extension "srcmaps.fits[<digits>]" as an HDU number
    60	            name = f"DIA{name}"
    61	        t0_met = tgt.t0_met
    62	        channel = a.channel or tgt.channel
    63	        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
    64	              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
    65	    else:
    66	        if a.ra is None or a.dec is None or not a.name:
    67	            ap.error("need --alert, or --name/--ra/--dec (+ --t0-mjd or --t0-met)")
    68	        name, ra, dec = a.name, a.ra, a.dec
    69	        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
    70	        channel = a.channel or "sn"
    71	
    72	    now = MET_NOW()
    73	    if channel == "grb":
    74	        met1, met2, radius = t0_met - 300.0, t0_met + 1000.0, 12.0
    75	        if now - LATENCY_S < met2:
    76	            wait_h = (met2 + LATENCY_S - now) / 3600.0
    77	            print(f"[latency] LAT data for this window lands in ~{wait_h:.1f} h "
    78	                  f"(earliest run: MET {met2 + LATENCY_S:.0f}); retry then.")
    79	            sys.exit(2)
    80	    else:
    81	        met1 = t0_met
    82	        met2 = min(t0_met + a.sn_days * 86400.0, now - LATENCY_S)
    83	        radius = 15.0
    84	        if met2 - met1 < 86400.0:
    85	            print("[latency] <1 d of LAT data available after T0; retry later.")
    86	            sys.exit(2)
    87	        print(f"[window] sn: MJD {met_to_mjd(met1):.1f} -> {met_to_mjd(met2):.1f} "
    88	              f"({(met2-met1)/86400.0:.0f} d)")
    89	
    90	    slug = f"{name}_{channel}_{int(met1)}_{int(met2)}"
    91	    fr = fetch(slug, ra, dec, radius, met1, met2, DATA / "fetch" / slug)
    92	    print(f"[fetch] {fr.status}: {fr.n_ph_chunks} PH chunk(s)")
    93	    if fr.status not in ("ok", "cached"):
    94	        sys.exit(f"fetch failed: {fr.status}")
    95	
    96	    fermi_env()
    97	    wd = DATA / "runs" / slug
    98	    ph_list, ft2 = Path(fr.dest) / "ph_list.txt", Path(fr.ft2)
    99	    if channel == "grb":
   100	        prep = prep_grb(wd, name, ra, dec, t0_met, ph_list=ph_list, ft2=ft2)
   101	    else:
   102	        prep = prep_sn(wd, name, ra, dec, met1, met2, ph_list=ph_list, ft2=ft2)
   103	    print(f"[prep] {prep['status']} (n_events={prep.get('n_events')})")
   104	    if prep["status"] != "ok":
   105	        sys.exit(1)
   106	
   107	    rep = run_search(wd, ra, dec, t0_met, name=name, channel=channel)
   108	    p = write_report(rep, wd / "rubinlat_report")
   109	    print(f"[report] {p}")
   110	    print(p.read_text())
   111	
   112	
   113	if __name__ == "__main__":
   114	    main()

exec
/bin/zsh -lc 'nl -ba engine/regress_emptyfield.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — empty field UL + injected-source recovery.
     2	
     3	PROJECT_BRIEF §9 M1b exit criteria covered here:
     4	  (a) "empty-field UL present with converged fit"
     5	  (b) "injected source at 3x UL recovered with TS >= 25"
     6	
     7	Field: (RA, Dec) = (150.0, 55.0) — high latitude (b ~ 53 deg, Lockman Hole
     8	region), no 4FGL source within the seed's PSF; GRB-channel window (-300 s,
     9	+1000 s) at an arbitrary quiet 2015 epoch.
    10	
    11	Injection method (documented for audit): gtobssim generates ONLY the injected
    12	point source (PowerLaw Gamma=2, integral 0.1-100 GeV flux = 3x the measured
    13	95% UL) against the real FT2 pointing; its photons are superposed on the REAL
    14	empty-field events (real background, no diffuse simulation), gtdiffrsp is
    15	recomputed on the merged file, and the standard seeded likelihood is re-run.
    16	"""
    17	import json
    18	import shutil
    19	import sys
    20	from pathlib import Path
    21	
    22	import numpy as np
    23	from astropy.io import fits
    24	
    25	ENGINE = Path(__file__).resolve().parent
    26	sys.path.insert(0, str(ENGINE))
    27	
    28	from fetch import fetch
    29	from prep import prep_grb, run_gt, GAL_TEMPLATE, ISO_SOURCE  # noqa: F401
    30	from rubinlat_search import (fermi_env, find_observable_t0, run_search,
    31	                             write_report)
    32	
    33	NAME = "EMPTYFIELD"
    34	RA, DEC = 150.0, 55.0
    35	DAY_MET = 454809600.0           # 2015-06-01 00:00:00 UTC (quiet survey epoch)
    36	FETCH = ENGINE.parent / "data" / "fetch" / (NAME + "_day")
    37	WD = ENGINE.parent / "data" / "runs" / NAME
    38	WD_INJ = ENGINE.parent / "data" / "runs" / NAME + "_inj" if False else \
    39	    ENGINE.parent / "data" / "runs" / (NAME + "_inj")
    40	
    41	SIM_XML = """<source_library title="injection">
    42	  <source name="INJECTED" flux="{flux_m2}">
    43	    <spectrum escale="MeV">
    44	      <particle name="gamma">
    45	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
    46	      </particle>
    47	      <celestial_dir ra="{ra}" dec="{dec}"/>
    48	    </spectrum>
    49	  </source>
    50	</source_library>
    51	"""
    52	
    53	
    54	def merge_sim_into_ft1(real_ft1: Path, sim_ft1: Path, out: Path):
    55	    """Superpose simulated source events on the real event file, preserving the
    56	    real file's column set and GTIs."""
    57	    with fits.open(real_ft1) as hr, fits.open(sim_ft1) as hs:
    58	        re_, se = hr["EVENTS"], hs["EVENTS"]
    59	        sim_cols = {c.name for c in se.columns}
    60	        n_new = len(se.data)
    61	        merged = fits.BinTableHDU.from_columns(re_.columns,
    62	                                               nrows=len(re_.data) + n_new,
    63	                                               header=re_.header)
    64	        for c in re_.columns:
    65	            if c.name in sim_cols:
    66	                merged.data[c.name][len(re_.data):] = se.data[c.name]
    67	            # columns absent from the sim file keep from_columns' zero-fill
    68	        order = np.argsort(merged.data["TIME"])
    69	        merged.data = merged.data[order]
    70	        out_hdus = fits.HDUList([hr[0].copy(), merged, hr["GTI"].copy()])
    71	        out_hdus.writeto(out, overwrite=True)
    72	    return n_new
    73	
    74	
    75	def main():
    76	    fermi_env()
    77	
    78	    # ---- (a) empty-field UL --------------------------------------------------
    79	    # fetch a full day, then anchor T0 inside a real FoV passage (first run
    80	    # used an arbitrary instant and got 0 events — the field was simply not
    81	    # being observed; the LAT covers ~20% of the sky at a time)
    82	    fr = fetch(NAME + "_day", RA, DEC, 12.0, DAY_MET, DAY_MET + 86400.0, FETCH)
    83	    print(f"[fetch] {fr.status}", flush=True)
    84	    if fr.status not in ("ok", "cached"):
    85	        sys.exit(f"fetch failed: {fr.status}")
    86	    t0 = find_observable_t0(Path(fr.ft2), RA, DEC, duration_s=1300.0,
    87	                            max_theta_deg=40.0)
    88	    if t0 is None:
    89	        sys.exit("field never in FoV during the fetched day — widen the fetch")
    90	    print(f"[observability] T0 anchored at MET {t0:.0f} "
    91	          f"({(t0 - DAY_MET)/3600.0:.2f} h into the day)", flush=True)
    92	    prep = prep_grb(WD, NAME, RA, DEC, t0,
    93	                    ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
    94	    print(f"[prep] {json.dumps(prep)}", flush=True)
    95	    if prep["status"] != "ok":
    96	        sys.exit(1)
    97	    rep = run_search(WD, RA, DEC, t0, name=NAME, channel="grb")
    98	    write_report(rep, WD / "rubinlat_report")
    99	    ts0, ul = rep.likelihood["ts"], rep.likelihood["upper_limit"]
   100	    print(f"[empty] TS={ts0:.2f}, UL95={ul}", flush=True)
   101	    ok_empty = (not rep.likelihood["detected"]) and ul is not None
   102	
   103	    # ---- (b) inject at 3x UL -------------------------------------------------
   104	    ok_inj, ts_inj, n_inj = False, None, 0
   105	    if ok_empty:
   106	        WD_INJ.mkdir(parents=True, exist_ok=True)
   107	        sim_xml = WD_INJ / "sim_model.xml"
   108	        # gtobssim flux unit is m^-2 s^-1 (ph): 3x UL [cm^-2 s^-1] * 1e4
   109	        sim_xml.write_text(SIM_XML.format(flux_m2=3.0 * ul * 1e4, ra=RA, dec=DEC))
   110	        (WD_INJ / "srclist.txt").write_text("INJECTED\n")
   111	        run_gt("gtobssim", infile=str(sim_xml), srclist=str(WD_INJ / "srclist.txt"),
   112	               scfile=str(WD / "ft2.fits"), evroot=str(WD_INJ / "sim"),
   113	               simtime=1300.0, tstart=t0 - 300.0, use_ac="no",
   114	               irfs="P8R3_SOURCE_V3", seed=20260731)
   115	        sim_ft1 = sorted(WD_INJ.glob("sim_events_*.fits"))[0]
   116	        n_inj = merge_sim_into_ft1(WD / "gtmktime.fits", sim_ft1,
   117	                                   WD_INJ / "gtmktime.fits")
   118	        print(f"[inject] {n_inj} simulated events superposed", flush=True)
   119	        # reuse the field's ft2/ltcube; recompute diffrsp+expmap on merged file
   120	        for f in ("ft2.fits", "ltcube.fits", "model.xml", "model_nogrb.xml"):
   121	            shutil.copy(WD / f, WD_INJ / f)
   122	        shutil.copy(WD_INJ / "gtmktime.fits", WD_INJ / "ft1.fits")
   123	        shutil.copy(WD_INJ / "gtmktime.fits", WD_INJ / "diffrsp.fits")
   124	        run_gt("gtdiffrsp", evfile=str(WD_INJ / "diffrsp.fits"),
   125	               scfile=str(WD_INJ / "ft2.fits"),
   126	               srcmdl=str(WD_INJ / "model.xml"), irfs="P8R3_SOURCE_V3")
   127	        run_gt("gtexpmap", evfile=str(WD_INJ / "diffrsp.fits"),
   128	               scfile=str(WD_INJ / "ft2.fits"), expcube=str(WD_INJ / "ltcube.fits"),
   129	               outfile=str(WD_INJ / "expmap.fits"), irfs="P8R3_SOURCE_V3",
   130	               srcrad=22, nlong=120, nlat=120, nenergies=20)
   131	        rep_inj = run_search(WD_INJ, RA, DEC, t0, name=NAME, channel="grb")
   132	        write_report(rep_inj, WD_INJ / "rubinlat_report")
   133	        ts_inj = rep_inj.likelihood["ts"]
   134	        ok_inj = ts_inj >= 25.0
   135	        print(f"[inject] TS={ts_inj:.2f}", flush=True)
   136	
   137	    gate = "PASS" if (ok_empty and ok_inj) else "FAIL"
   138	    print(f"\nREGRESSION GATE (empty UL + 3xUL recovery TS>=25): {gate}"
   139	          f"  [TS_empty={ts0:.2f}, UL={ul}, TS_inj={ts_inj}, n_inj={n_inj}]",
   140	          flush=True)
   141	    (WD / "gate.json").write_text(json.dumps(
   142	        dict(gate=gate, ts_empty=ts0, ul95=ul, ts_injected=ts_inj,
   143	             n_injected=n_inj, inj_flux_factor=3.0)))
   144	    sys.exit(0 if gate == "PASS" else 1)
   145	
   146	
   147	if __name__ == "__main__":
   148	    main()

exec
/bin/zsh -lc 'nl -ba engine/regress_grb090902b.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — GRB 090902B, END-TO-END from a fresh SSC fetch.
     2	
     3	Unlike the 2026-07-21 demo (which reused cached stage2 products), this run
     4	consumes only what engine/fetch.py downloaded from the LAT Data Server, proving
     5	the full Layer-2+3+4 chain:  fetch -> prep_grb -> run_search.
     6	
     7	Gates (PROJECT_BRIEF §9 M1b):  TS >= 1000  AND  refined position within 0.1 deg
     8	of the Swift-XRT Enhanced position (264.93904, 27.32397; err 2").
     9	(Cached-products run 2026-07-21 gave TS = 3129.9.)
    10	"""
    11	import json
    12	import math
    13	import sys
    14	from pathlib import Path
    15	
    16	ENGINE = Path(__file__).resolve().parent
    17	sys.path.insert(0, str(ENGINE))
    18	
    19	from fetch import mjd_to_met  # noqa: F401  (module import also validates it)
    20	from prep import prep_grb
    21	from rubinlat_search import fermi_env, run_search, write_report
    22	
    23	RA, DEC = 264.95, 27.33
    24	T0_MET = 273582310.32
    25	XRT_RA, XRT_DEC = 264.93904, 27.32397    # Swift-XRT Enhanced (2" error)
    26	FETCH = ENGINE.parent / "data" / "fetch" / "GRB090902B_fresh"
    27	WD = ENGINE.parent / "data" / "runs" / "GRB090902B_fresh"
    28	
    29	
    30	def main():
    31	    fermi_env()
    32	    prep = prep_grb(WD, "GRB090902B", RA, DEC, T0_MET,
    33	                    ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits")
    34	    print("prep:", json.dumps(prep))
    35	    if prep["status"] != "ok":
    36	        sys.exit(f"PREP FAILED: {prep}")
    37	    rep = run_search(WD, RA, DEC, T0_MET, name="GRB090902B", channel="grb")
    38	    p = write_report(rep, WD / "rubinlat_report")
    39	    print(p.read_text())
    40	    ts = rep.likelihood["ts"]
    41	    d_xrt = None
    42	    if rep.refined and "best_ra" in rep.refined:
    43	        from astropy.coordinates import SkyCoord
    44	        import astropy.units as u
    45	        d_xrt = float(SkyCoord(rep.refined["best_ra"] * u.deg,
    46	                               rep.refined["best_dec"] * u.deg).separation(
    47	            SkyCoord(XRT_RA * u.deg, XRT_DEC * u.deg)).deg)
    48	    ok_ts = ts >= 1000.0
    49	    ok_pos = d_xrt is not None and d_xrt <= 0.1
    50	    gate = "PASS" if (ok_ts and ok_pos) else "FAIL"
    51	    print(f"\nREGRESSION GATE (TS>=1000 AND refined-XRT<=0.1deg): {gate}"
    52	          f"  [TS={ts:.1f}, d_xrt={d_xrt if d_xrt is None else round(d_xrt, 4)} deg]")
    53	    (WD / "gate.json").write_text(json.dumps(
    54	        dict(gate=gate, ts=ts, ts_threshold=1000.0,
    55	             d_refined_xrt_deg=d_xrt, pos_threshold_deg=0.1,
    56	             refined=rep.refined, source="fresh_ssc_fetch")))
    57	    sys.exit(0 if gate == "PASS" else 1)
    58	
    59	
    60	if __name__ == "__main__":
    61	    main()

exec
/bin/zsh -lc 'nl -ba engine/regress_sn2017egm.py' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""M1b regression — SN 2017egm, the --channel sn path (binned, long window).
     2	
     3	Window W2 = the A&A 709, A229 (2026) Bayesian block, MJD 57939-58051 (112 d),
     4	seeded at the SN optical position. Full spec + provenance:
     5	notes/sn2017egm_regression_target.md.
     6	
     7	Gate (single-component pipeline tolerance; PROJECT_BRIEF §9 M1b is authoritative
     8	and slightly stricter than the notes file: Gamma in [1.7, 2.6], not 2.7):
     9	  TS in [20, 40]   (paper: TS=33 with PSF-type summed likelihood)
    10	  if TS >= 25 and the index refit succeeded: Gamma in [1.7, 2.6]
    11	"""
    12	import json
    13	import sys
    14	from pathlib import Path
    15	
    16	ENGINE = Path(__file__).resolve().parent
    17	sys.path.insert(0, str(ENGINE))
    18	
    19	from fetch import mjd_to_met
    20	from prep import prep_sn
    21	from rubinlat_search import fermi_env, run_search, write_report
    22	
    23	RA, DEC = 154.773, 46.453          # SN optical position (Table 1)
    24	MET1, MET2 = mjd_to_met(57939.0), mjd_to_met(58051.0)
    25	T0_MET = mjd_to_met(57896.0)       # discovery epoch
    26	FETCH = ENGINE.parent / "data" / "fetch" / "SN2017egm_W2"
    27	WD = ENGINE.parent / "data" / "runs" / "SN2017egm_W2"
    28	
    29	
    30	def main():
    31	    fermi_env()
    32	    # Paper-exact W2 recipe (A&A 709 A229 Sect. 3.3): zmax=100 single band
    33	    # (Li et al. config), edisp_bins=-2, Gal diffuse norm FROZEN at the
    34	    # 20-month value 0.89, iso free (default), brightest ROI source
    35	    # 4FGL J1015.0+4926 norm free, other field sources frozen.
    36	    prep = prep_sn(WD, "SN2017egm", RA, DEC, MET1, MET2,
    37	                   ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits",
    38	                   zmax=100.0, edisp_bins=-2, gal_norm=0.89,
    39	                   free_radius=0.0, free_sources=("4FGL J1015.0+4926",))
    40	    print("prep:", json.dumps(prep), flush=True)
    41	    if prep["status"] != "ok":
    42	        sys.exit(f"PREP FAILED: {prep}")
    43	    rep = run_search(WD, RA, DEC, T0_MET, name="SN2017egm", channel="sn")
    44	    p = write_report(rep, WD / "rubinlat_report")
    45	    print(p.read_text(), flush=True)
    46	
    47	    ts = rep.likelihood["ts"]
    48	    idx = rep.likelihood["index"]
    49	    ok_ts = 20.0 <= ts <= 40.0
    50	    ok_idx = True
    51	    if ts >= 25.0 and idx is not None:
    52	        ok_idx = 1.7 <= -idx <= 2.6   # model Index is negative-convention
    53	    gate = "PASS" if (ok_ts and ok_idx) else "FAIL"
    54	    print(f"\nREGRESSION GATE (TS in [20,40], Gamma in [1.7,2.6]): {gate}"
    55	          f"  [TS={ts:.1f}, index={idx}]", flush=True)
    56	    (WD / "gate.json").write_text(json.dumps(
    57	        dict(gate=gate, ts=ts, index=idx, ts_range=[20, 40],
    58	             gamma_range=[1.7, 2.6], window_mjd=[57939, 58051])))
    59	    sys.exit(0 if gate == "PASS" else 1)
    60	
    61	
    62	if __name__ == "__main__":
    63	    main()

codex
Source authentication matches the manifest for all audited files. One gate-level issue is already concrete: the SN driver only enforces Γ when `TS >= 25` and an index exists, although §9 requires Γ for every passing TS in `[20,40]`; that exception is not disclosed. I’m now independently cross-checking each scientific chain against the FITS products, headers, logs, and report values before assigning severity or verdict.
exec
/bin/zsh -lc "rg --files data/runs/GRB090902B_fresh data/runs/SN2017egm_W2 data/runs/EMPTYFIELD data/runs/EMPTYFIELD_inj data/runs/AT2026wki 2>/dev/null | sort && find data/runs/GRB090902B_fresh data/runs/SN2017egm_W2 data/runs/EMPTYFIELD data/runs/EMPTYFIELD_inj data/runs/AT2026wki -type f -maxdepth 3 -exec stat -f '%Sm %z %N' -t '%Y-%m-%dT%H:%M:%S' {} \\; 2>/dev/null | sort" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 188ms:
2026-07-31T11:45:06 25920 data/runs/GRB090902B_fresh/ft2.fits
2026-07-31T11:45:08 44809920 data/runs/SN2017egm_W2/ft2.fits
2026-07-31T11:45:32 16548480 data/runs/GRB090902B_fresh/ltcube.fits
2026-07-31T11:45:32 69120 data/runs/GRB090902B_fresh/ft1.fits
2026-07-31T11:45:32 69120 data/runs/GRB090902B_fresh/gtmktime.fits
2026-07-31T11:45:32 69120 data/runs/GRB090902B_fresh/selected.fits
2026-07-31T11:45:33 19 data/runs/SN2017egm_W2/pid.txt
2026-07-31T11:45:41 69120 data/runs/GRB090902B_fresh/diffrsp.fits
2026-07-31T11:48:25 1169280 data/runs/GRB090902B_fresh/expmap.fits
2026-07-31T11:58:14 1116 data/runs/GRB090902B_fresh/model_nogrb.xml
2026-07-31T11:58:14 1725 data/runs/GRB090902B_fresh/model.xml
2026-07-31T11:59:04 1627200 data/runs/AT2026wki/ft2.fits
2026-07-31T11:59:05 803520 data/runs/AT2026wki/gtmktime.fits
2026-07-31T11:59:05 803520 data/runs/AT2026wki/selected.fits
2026-07-31T11:59:13 16548480 data/runs/AT2026wki/ltcube.fits
2026-07-31T11:59:13 3870720 data/runs/AT2026wki/ccube.fits
2026-07-31T11:59:48 49017600 data/runs/AT2026wki/bexpmap.fits
2026-07-31T11:59:48 70416 data/runs/AT2026wki/model.xml
2026-07-31T12:03:49 14400 data/runs/GRB090902B_fresh/tsmap_nogrb.fits
2026-07-31T12:03:49 1838 data/runs/GRB090902B_fresh/regress2.log
2026-07-31T12:03:49 442 data/runs/GRB090902B_fresh/gate.json
2026-07-31T12:03:49 547 data/runs/GRB090902B_fresh/rubinlat_report/report.md
2026-07-31T12:03:49 5959 data/runs/GRB090902B_fresh/rubinlat_report/report.json
2026-07-31T12:04:52 150 data/runs/SN2017egm_W2/gate_run2_ts19.9.json
2026-07-31T12:04:52 941 data/runs/SN2017egm_W2/regress_run2_ts19.9.log
2026-07-31T12:04:55 4178880 data/runs/SN2017egm_W2/gtmktime.fits
2026-07-31T12:04:55 4184640 data/runs/SN2017egm_W2/selected.fits
2026-07-31T12:05:11 448217280 data/runs/AT2026wki/srcmaps.fits
2026-07-31T12:05:12 212 data/runs/AT2026wki/prep_meta.json
2026-07-31T12:05:43 13435 data/runs/AT2026wki/search.log
2026-07-31T12:05:43 2278 data/runs/AT2026wki/at2026wki_result.json
2026-07-31T12:08:18 16574400 data/runs/SN2017egm_W2/ltcube.fits
2026-07-31T12:08:19 3896640 data/runs/SN2017egm_W2/ccube.fits
2026-07-31T12:08:34 34560 data/runs/EMPTYFIELD/ft1.fits
2026-07-31T12:08:34 34560 data/runs/EMPTYFIELD/gtmktime.fits
2026-07-31T12:08:34 34560 data/runs/EMPTYFIELD/selected.fits
2026-07-31T12:08:34 420480 data/runs/EMPTYFIELD/ft2.fits
2026-07-31T12:08:35 16548480 data/runs/EMPTYFIELD/ltcube.fits
2026-07-31T12:08:39 34560 data/runs/EMPTYFIELD/diffrsp.fits
2026-07-31T12:08:56 49043520 data/runs/SN2017egm_W2/bexpmap.fits
2026-07-31T12:08:56 78016 data/runs/SN2017egm_W2/model.xml
2026-07-31T12:11:31 1169280 data/runs/EMPTYFIELD/expmap.fits
2026-07-31T12:14:31 306 data/runs/SN2017egm_W2/prep_meta.json
2026-07-31T12:14:31 496281600 data/runs/SN2017egm_W2/srcmaps.fits
2026-07-31T12:14:39 12681 data/runs/SN2017egm_W2/regress.log
2026-07-31T12:14:39 150 data/runs/SN2017egm_W2/gate.json
2026-07-31T12:14:39 317 data/runs/SN2017egm_W2/rubinlat_report/report.md
2026-07-31T12:14:39 572 data/runs/SN2017egm_W2/rubinlat_report/report.json
2026-07-31T12:16:09 7173 data/runs/EMPTYFIELD/regress_run2_profileUL.log
2026-07-31T12:16:10 1116 data/runs/EMPTYFIELD/model_nogrb.xml
2026-07-31T12:16:10 1723 data/runs/EMPTYFIELD/model.xml
2026-07-31T12:16:16 1116 data/runs/EMPTYFIELD_inj/model_nogrb.xml
2026-07-31T12:16:16 16548480 data/runs/EMPTYFIELD_inj/ltcube.fits
2026-07-31T12:16:16 1723 data/runs/EMPTYFIELD_inj/model.xml
2026-07-31T12:16:16 20 data/runs/EMPTYFIELD_inj/sim_srcIds.txt
2026-07-31T12:16:16 28800 data/runs/EMPTYFIELD_inj/sim_events_0000.fits
2026-07-31T12:16:16 319 data/runs/EMPTYFIELD_inj/sim_model.xml
2026-07-31T12:16:16 340 data/runs/EMPTYFIELD/rubinlat_report/report.md
2026-07-31T12:16:16 34560 data/runs/EMPTYFIELD_inj/ft1.fits
2026-07-31T12:16:16 34560 data/runs/EMPTYFIELD_inj/gtmktime.fits
2026-07-31T12:16:16 420480 data/runs/EMPTYFIELD_inj/ft2.fits
2026-07-31T12:16:16 663 data/runs/EMPTYFIELD/rubinlat_report/report.json
2026-07-31T12:16:16 9 data/runs/EMPTYFIELD_inj/srclist.txt
2026-07-31T12:16:20 34560 data/runs/EMPTYFIELD_inj/diffrsp.fits
2026-07-31T12:18:49 1169280 data/runs/EMPTYFIELD_inj/expmap.fits
2026-07-31T12:21:08 1329 data/runs/EMPTYFIELD_inj/rubinlat_report/report.json
2026-07-31T12:21:08 14400 data/runs/EMPTYFIELD_inj/tsmap_nogrb.fits
2026-07-31T12:21:08 158 data/runs/EMPTYFIELD/gate.json
2026-07-31T12:21:08 3678 data/runs/EMPTYFIELD/regress.log
2026-07-31T12:21:08 534 data/runs/EMPTYFIELD_inj/rubinlat_report/report.md

exec
/bin/zsh -lc 'shasum -a 256 data/fetch/GRB090902B_fresh/ph_0000.fits data/fetch/GRB090902B_fresh/ft2.fits data/fetch/SN2017egm_W2/ph_0000.fits data/fetch/SN2017egm_W2/ft2.fits data/fetch/EMPTYFIELD_day/ph_0000.fits data/fetch/EMPTYFIELD_day/ft2.fits ../LAT_Localization_Systematics/data/gll_psc_v35.fit data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json data/runs/GRB090902B_fresh/rubinlat_report/report.json data/runs/SN2017egm_W2/rubinlat_report/report.json data/runs/AT2026wki/at2026wki_result.json data/runs/SN2017egm_W2/gate_run2_ts19.9.json data/runs/GRB090902B_fresh/regress2.log data/runs/SN2017egm_W2/regress.log data/runs/SN2017egm_W2/regress_run2_ts19.9.log data/runs/EMPTYFIELD/regress.log data/runs/EMPTYFIELD/regress_run2_profileUL.log' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 308ms:
680d340adf275a5267e5ece350c2690b3ee4131ed8fd7f0fe9c95faa7e025f0d  data/fetch/SN2017egm_W2/ph_0000.fits
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits
23737cf1fa761622679600d1f0b0ea066805de2767ac5c565d1e2aca13e9c235  data/fetch/EMPTYFIELD_day/ph_0000.fits
20ea78592b997feab646265b9051a39671d5a43a6e38ab83f3ab6165dc384c52  data/fetch/EMPTYFIELD_day/ft2.fits
e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  ../LAT_Localization_Systematics/data/gll_psc_v35.fit
7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
092b9d9fbab74162718f5920b31913cbeb11a20808b18511c96392d3b08ca5de  data/runs/GRB090902B_fresh/rubinlat_report/report.json
6559d733d31d7637761ba21a2ee2f7c66ca291020c0c7270f6d9d822254be463  data/runs/SN2017egm_W2/rubinlat_report/report.json
ee6ecd5094cf40975c3d0c0e48522bd37d9846a952b3bbe8b572ddeac6e15be6  data/runs/AT2026wki/at2026wki_result.json
f2d9897af8d5d111100119c893fefbfc155727170607fdc5912c5ca766d9d7f9  data/runs/SN2017egm_W2/gate_run2_ts19.9.json
7aed96e10db4d98196e1c9c4f0363cd599946339e524d35d30fc476b4d1b86c8  data/runs/GRB090902B_fresh/regress2.log
8279dffda1b760436113126529e83b32b00c9c62f5a41f86dc398691a2f13f20  data/runs/SN2017egm_W2/regress.log
af2132fc1f4c34c69b0b0643acf72cb6d322f1412de22a29ce5c5d4a4b4f0dd1  data/runs/SN2017egm_W2/regress_run2_ts19.9.log
3e0fe0d8c4cd8c90833b99a6dca1ab8b60f42bbf2ed3dbfaab93f2bded0b9b29  data/runs/EMPTYFIELD/regress.log
b7ac1005b6c0601839799164d838265b13ea3d360d7424acdfa4c058a0e97594  data/runs/EMPTYFIELD/regress_run2_profileUL.log

exec
/bin/zsh -lc 'jq . data/runs/GRB090902B_fresh/gate.json data/runs/GRB090902B_fresh/rubinlat_report/report.json data/runs/SN2017egm_W2/gate_run2_ts19.9.json data/runs/SN2017egm_W2/gate.json data/runs/SN2017egm_W2/prep_meta.json data/runs/SN2017egm_W2/rubinlat_report/report.json data/runs/EMPTYFIELD/gate.json data/runs/EMPTYFIELD/rubinlat_report/report.json data/runs/EMPTYFIELD_inj/rubinlat_report/report.json data/runs/AT2026wki/at2026wki_result.json' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 168ms:
{
  "gate": "PASS",
  "ts": 3164.5346041746034,
  "ts_threshold": 1000.0,
  "d_refined_xrt_deg": 0.003979119251521602,
  "pos_threshold_deg": 0.1,
  "refined": {
    "best_ra": 264.93874453232763,
    "best_dec": 27.31999954904288,
    "ts_max": 1906.5570068359375,
    "r90_stat_deg": 0.040000000317318006,
    "r68_stat_deg": 0.0282842713462052,
    "map_half_width_deg": 0.5,
    "r90_at_map_edge": false,
    "offset_from_seed_deg": 0.014142135673094745
  },
  "source": "fresh_ssc_fetch"
}
{
  "ra_deg": 264.95,
  "dec_deg": 27.33,
  "t0_met": 273582310.32,
  "channel": "grb",
  "theta_off_deg": 50.89694591858414,
  "likelihood": {
    "ts": 3164.5346041746034,
    "detected": true,
    "index": -2.0,
    "index_err": 0.0,
    "flux": 0.00006350550286278082,
    "flux_err": null,
    "upper_limit": null,
    "npred": 334.685505552787
  },
  "triplet": {
    "n_photons": 150,
    "best_multiplet": 113,
    "max_energy_mev": 21718.44140625,
    "window_s": 259200.0,
    "radius_deg": 1.0,
    "photons": [
      [
        273582313.2153524,
        1278.803466796875,
        0.32094255089759827
      ],
      [
        273582313.3616126,
        286.37176513671875,
        0.8266400098800659
      ],
      [
        273582313.8146132,
        353.3272705078125,
        0.6612195372581482
      ],
      [
        273582317.33140415,
        1026.8638916015625,
        0.1715918630361557
      ],
      [
        273582317.33775467,
        342.15570068359375,
        0.23618362843990326
      ],
      [
        273582318.3521112,
        966.3163452148438,
        0.5591217875480652
      ],
      [
        273582318.3562176,
        880.470947265625,
        0.8813743591308594
      ],
      [
        273582318.5237663,
        106.012939453125,
        0.9707226157188416
      ],
      [
        273582318.7818954,
        701.395751953125,
        0.3789093792438507
      ],
      [
        273582318.880275,
        790.5316162109375,
        0.8740515112876892
      ],
      [
        273582319.1072018,
        288.1552734375,
        0.9660154581069946
      ],
      [
        273582319.1952094,
        1079.7239990234375,
        0.5848900675773621
      ],
      [
        273582319.1998986,
        1777.7930908203125,
        0.5520527362823486
      ],
      [
        273582319.3370791,
        355.4611511230469,
        0.7635325789451599
      ],
      [
        273582319.56915736,
        3055.90478515625,
        0.053729090839624405
      ],
      [
        273582319.8438506,
        975.8104248046875,
        0.4425552785396576
      ],
      [
        273582319.8622345,
        1084.1136474609375,
        0.7383555173873901
      ],
      [
        273582320.02735406,
        897.5556640625,
        0.7189618349075317
      ],
      [
        273582320.1368444,
        545.39892578125,
        0.5612885355949402
      ],
      [
        273582320.16858286,
        3101.113037109375,
        0.26278337836265564
      ],
      [
        273582320.31747115,
        7720.28515625,
        0.05102578550577164
      ],
      [
        273582320.4005081,
        543.0888061523438,
        0.5352968573570251
      ],
      [
        273582320.6427367,
        317.8309326171875,
        0.7175122499465942
      ],
      [
        273582320.7932278,
        1543.269775390625,
        0.7485448718070984
      ],
      [
        273582320.89717656,
        896.5157470703125,
        0.5851766467094421
      ],
      [
        273582320.9607731,
        1282.3970947265625,
        0.15905776619911194
      ],
      [
        273582320.98975354,
        2095.497802734375,
        0.13371357321739197
      ],
      [
        273582321.0703481,
        528.3008422851562,
        0.2399083375930786
      ],
      [
        273582321.34102285,
        229.95468139648438,
        0.40366485714912415
      ],
      [
        273582321.3432373,
        2006.715576171875,
        0.06683976948261261
      ],
      [
        273582321.4294163,
        369.461181640625,
        0.3559865951538086
      ],
      [
        273582321.7330983,
        402.5362548828125,
        0.7972429990768433
      ],
      [
        273582321.9842668,
        11887.04296875,
        0.06751878559589386
      ],
      [
        273582322.1531719,
        1810.031982421875,
        0.10119705647230148
      ],
      [
        273582322.1853658,
        375.80877685546875,
        0.4844267964363098
      ],
      [
        273582322.2396617,
        234.28492736816406,
        0.8802891373634338
      ],
      [
        273582322.5629204,
        295.6791076660156,
        0.8290491104125977
      ],
      [
        273582322.68961614,
        213.4153289794922,
        0.34362417459487915
      ],
      [
        273582322.88172936,
        730.9818725585938,
        0.478350967168808
      ],
      [
        273582323.86693305,
        474.67132568359375,
        0.17521680891513824
      ],
      [
        273582324.1257009,
        291.8758239746094,
        0.7333925366401672
      ],
      [
        273582324.12710744,
        308.00927734375,
        0.8091394901275635
      ],
      [
        273582324.2720632,
        1039.9288330078125,
        0.1624119132757187
      ],
      [
        273582324.47930557,
        14219.3876953125,
        0.09592509269714355
      ],
      [
        273582324.81052613,
        353.1322021484375,
        0.32256731390953064
      ],
      [
        273582324.8314042,
        543.54833984375,
        0.7938699126243591
      ],
      [
        273582325.1772802,
        274.4104309082031,
        0.8043957948684692
      ],
      [
        273582325.21782625,
        1986.3018798828125,
        0.14331687986850739
      ],
      [
        273582325.7104253,
        5187.251953125,
        0.0716162845492363
      ],
      [
        273582325.7736516,
        278.0364074707031,
        0.46815359592437744
      ]
    ]
  },
  "sigma_sys_deg": 0.03192897140979767,
  "r90_total_deg": 0.07933966983457308,
  "verdict": "LAT DETECTION: TS=3165 (>=25), flux=6.35e-05 ph/cm2/s. Report to team; candidate GeV counterpart.",
  "refined": {
    "best_ra": 264.93874453232763,
    "best_dec": 27.31999954904288,
    "ts_max": 1906.5570068359375,
    "r90_stat_deg": 0.040000000317318006,
    "r68_stat_deg": 0.0282842713462052,
    "map_half_width_deg": 0.5,
    "r90_at_map_edge": false,
    "offset_from_seed_deg": 0.014142135673094745
  }
}
{
  "gate": "FAIL",
  "ts": 19.908255002104852,
  "index": -2.325096331205374,
  "ts_range": [
    20,
    40
  ],
  "gamma_range": [
    1.7,
    2.6
  ],
  "window_mjd": [
    57939,
    58051
  ]
}
{
  "gate": "PASS",
  "ts": 30.129600440704962,
  "index": -2.538060310986079,
  "ts_range": [
    20,
    40
  ],
  "gamma_range": [
    1.7,
    2.6
  ],
  "window_mjd": [
    57939,
    58051
  ]
}
{
  "status": "ok",
  "n_events": 42039,
  "n_4fgl": 120,
  "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2",
  "channel": "sn",
  "npix": 200,
  "binsz": 0.05,
  "enumbins": 24,
  "zmax": 100.0,
  "edisp_bins": -2,
  "gal_norm": 0.89,
  "free_sources": [
    "4FGL J1015.0+4926"
  ]
}
{
  "ra_deg": 154.773,
  "dec_deg": 46.453,
  "t0_met": 517190400.0,
  "channel": "sn",
  "theta_off_deg": null,
  "likelihood": {
    "ts": 30.129600440704962,
    "detected": true,
    "index": -2.538060310986079,
    "index_err": 0.3014549282377386,
    "flux": 1.8865097433048058E-8,
    "flux_err": null,
    "upper_limit": null,
    "npred": 61.01047943279906
  },
  "triplet": null,
  "sigma_sys_deg": null,
  "r90_total_deg": null,
  "verdict": "LAT DETECTION: TS=30 (>=25), flux=1.89e-08 ph/cm2/s. Report to team; candidate GeV counterpart.",
  "refined": null
}
{
  "gate": "PASS",
  "ts_empty": -0.00000802650339437605,
  "ul95": 7.80000486793269E-7,
  "ts_injected": 28.343239948321525,
  "n_injected": 10,
  "inj_flux_factor": 3.0
}
{
  "ra_deg": 150.0,
  "dec_deg": 55.0,
  "t0_met": 454815016.6,
  "channel": "grb",
  "theta_off_deg": 28.41368871237693,
  "likelihood": {
    "ts": -0.00000802650339437605,
    "detected": false,
    "index": -2.0,
    "index_err": 0.0,
    "flux": null,
    "flux_err": null,
    "upper_limit": 7.80000486793269E-7,
    "npred": 0.00000657265599484982
  },
  "triplet": {
    "n_photons": 0,
    "best_multiplet": 0,
    "max_energy_mev": 0.0,
    "window_s": 259200.0,
    "radius_deg": 1.0,
    "photons": []
  },
  "sigma_sys_deg": null,
  "r90_total_deg": null,
  "verdict": "No LAT detection (TS=-0.0 < 25); 95% UL = 7.80e-07 ph/cm2/s.",
  "refined": null
}
{
  "ra_deg": 150.0,
  "dec_deg": 55.0,
  "t0_met": 454815016.6,
  "channel": "grb",
  "theta_off_deg": 28.41368871237693,
  "likelihood": {
    "ts": 28.343239948321525,
    "detected": true,
    "index": -2.0,
    "index_err": 0.0,
    "flux": 0.0000015599509341151626,
    "flux_err": null,
    "upper_limit": null,
    "npred": 8.41350651963335
  },
  "triplet": {
    "n_photons": 3,
    "best_multiplet": 1,
    "max_energy_mev": 3602.438232421875,
    "window_s": 259200.0,
    "radius_deg": 1.0,
    "photons": [
      [
        454815481.64317876,
        879.3428344726562,
        0.4345898926258087
      ],
      [
        454815677.9509813,
        3602.438232421875,
        0.05959779769182205
      ],
      [
        454815996.16074574,
        153.38232421875,
        0.8876938223838806
      ]
    ]
  },
  "sigma_sys_deg": 0.09966051578521729,
  "r90_total_deg": 0.4378826102621733,
  "verdict": "LAT DETECTION: TS=28 (>=25), flux=1.56e-06 ph/cm2/s. Report to team; candidate GeV counterpart.",
  "refined": {
    "best_ra": 149.8433632605088,
    "best_dec": 54.929899227070734,
    "ts_max": 30.06683349609375,
    "r90_stat_deg": 0.38210158895682506,
    "r68_stat_deg": 0.24413190259073136,
    "map_half_width_deg": 0.5,
    "r90_at_map_edge": false,
    "offset_from_seed_deg": 0.11401756578628804
  }
}
{
  "name": "AT2026wki",
  "ra": 295.28407,
  "dec": 60.82161,
  "t0_disc_mjd": 61250.242,
  "window_mjd": [
    61248.242,
    61252.207109119074
  ],
  "likelihood": {
    "ts": -0.0000030229475669329986,
    "detected": false,
    "index": null,
    "index_err": null,
    "flux": null,
    "flux_err": null,
    "upper_limit": 8.651553055264152E-9,
    "npred": 0.000005558434168161608
  },
  "triplet": {
    "n_photons": 17,
    "best_multiplet": 1,
    "max_energy_mev": 618.2434692382812,
    "window_s": 171292.7139441371,
    "radius_deg": 1.0,
    "photons": [
      [
        806824462.6962098,
        116.6795883178711,
        0.8746343851089478
      ],
      [
        806829519.4037814,
        224.48191833496094,
        0.9440643787384033
      ],
      [
        806834773.4889307,
        145.76751708984375,
        0.8624452948570251
      ],
      [
        806847629.8877028,
        162.1519012451172,
        0.278704971075058
      ],
      [
        806852195.3744243,
        618.2434692382812,
        0.6958543062210083
      ],
      [
        806853139.1124866,
        132.48866271972656,
        0.17639723420143127
      ],
      [
        806862917.2125227,
        109.0274887084961,
        0.8167576789855957
      ],
      [
        806881258.0833894,
        176.17892456054688,
        0.6103779673576355
      ],
      [
        806937074.4170729,
        270.8317565917969,
        0.22669275104999542
      ],
      [
        806941918.3984005,
        105.37106323242188,
        0.6144760251045227
      ],
      [
        806988563.690454,
        117.95021057128906,
        0.8587000966072083
      ],
      [
        807015368.3440958,
        232.3392333984375,
        0.40321847796440125
      ],
      [
        807022487.6669546,
        231.08343505859375,
        0.7174975275993347
      ],
      [
        807027840.984681,
        270.83026123046875,
        0.4596467614173889
      ],
      [
        807079111.8557522,
        180.1988067626953,
        0.9532305002212524
      ],
      [
        807101047.4605243,
        100.74522399902344,
        0.6086713075637817
      ],
      [
        807111980.1339417,
        265.4150390625,
        0.5499754548072815
      ]
    ]
  },
  "astronote": "2026-232"
}

exec
/bin/zsh -lc 'nl -ba data/runs/GRB090902B_fresh/regress2.log' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	prep: {"status": "ok", "n_events": 360, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh", "channel": "grb"}
     2	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=264.95 yref=27.33 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
     3	....................!
     4	real 329.58
     5	user 319.79
     6	sys 7.66
     7	WARNING: FITSFixedWarning: 'datfix' made the change 'Set MJD-OBS to 55076.458430 from DATE-OBS.
     8	Set MJD-END to 55076.472252 from DATE-END'. [astropy.wcs.wcs]
     9	# LAT search report
    10	
    11	- Position: RA=264.9500, Dec=27.3300  (channel: grb)
    12	- Seeded likelihood: **TS = 3164.5**, Npred = 334.7
    13	- Detected (TS>=25): **True**
    14	- Flux = 6.351e-05 ph/cm2/s, index = -2.0
    15	- Triplet: 150 photons in box, largest multiplet = 113 within 100 s, max E = 21.7 GeV
    16	- Refined position: RA=264.9387, Dec=27.3200 (TSmap max=1907, R90_stat=0.040 deg, offset from seed=0.8')
    17	- sigma_sys = 0.032 deg, R90_total = 0.079 deg
    18	
    19	**Verdict:** LAT DETECTION: TS=3165 (>=25), flux=6.35e-05 ph/cm2/s. Report to team; candidate GeV counterpart.
    20	
    21	REGRESSION GATE (TS>=1000 AND refined-XRT<=0.1deg): PASS  [TS=3164.5, d_xrt=0.004 deg]

exec
/bin/zsh -lc 'nl -ba data/runs/SN2017egm_W2/regress_run2_ts19.9.log && nl -ba data/runs/SN2017egm_W2/regress.log' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	prep: {"status": "ok", "n_events": 35567, "n_4fgl": 120, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 90.0}
     2	0 0.6957654899656371 -0.0002215658241766505 1.1122081625324756e-08
     3	1 0.7833977344250681 0.07557772927248152 1.1991734745031606e-08
     4	2 0.8710299788844991 0.29042994595874916 1.2859003723297847e-08
     5	3 0.95866222334393 0.6271455063506437 1.379197432473366e-08
     6	4 1.046294467803361 1.0722267425335303 1.4674612629761645e-08
     7	5 1.1111632830076736 1.4647664575677481 1.5309409699853283e-08
     8	# LAT search report
     9	
    10	- Position: RA=154.7730, Dec=46.4530  (channel: sn)
    11	- Seeded likelihood: **TS = 19.9**, Npred = 48.1
    12	- Detected (TS>=25): **False**
    13	- 95% UL = 1.5131900461960577e-08
    14	
    15	**Verdict:** No LAT detection (TS=19.9 < 25); 95% UL = 1.51e-08 ph/cm2/s.
    16	
    17	REGRESSION GATE (TS in [20,40], Gamma in [1.7,2.6]): FAIL  [TS=19.9, index=-2.325096331205374]
     1	time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/SN2017egm_W2/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/selected.fits ra=154.773 dec=46.453 rad=15.0 tmin=520905600.0 tmax=530582400.0 emin=100.0 emax=100000.0 zmin=0.0 zmax=100.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
     2	Done.
     3	real 1.53
     4	user 1.38
     5	sys 0.11
     6	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=no evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
     7	real 0.46
     8	user 0.34
     9	sys 0.09
    10	time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=100.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    11	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits
    12	.....................!
    13	real 203.33
    14	user 201.36
    15	sys 0.95
    16	time -p gtbin evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gtmktime.fits scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ccube.fits algorithm="CCUBE" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 denergy=0.0 ebinfile=NONE tbinalg="LIN" tstart=0.0 tstop=0.0 dtime=0.0 tbinfile=NONE snratio=0.0 lcemin=0.0 lcemax=0.0 nxpix=200 nypix=200 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 rafield="RA" decfield="DEC" proj="STG" hpx_ordering_scheme="RING" hpx_order=3 hpx_ebin=yes hpx_region="" evtable="EVENTS" sctable="SC_DATA" efield="ENERGY" tfield="TIME" chatter=2 clobber=yes debug=no gui=no mode="ql"
    17	This is gtbin version HEAD
    18	real 0.31
    19	user 0.24
    20	sys 0.05
    21	time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
    22	Computing binned exposure map....................!
    23	Using evtype=3 (i.e., FRONT/BACK irfs)
    24	real 36.74
    25	user 35.87
    26	sys 0.45
    27	time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
    28	Generating SourceMap for 4FGL J0851.9+4845 25....................!
    29	Generating SourceMap for 4FGL J0901.4+4542 25....................!
    30	Generating SourceMap for 4FGL J0903.1+4652 25....................!
    31	Generating SourceMap for 4FGL J0903.5+4057 25....................!
    32	Generating SourceMap for 4FGL J0904.6+4238 25....................!
    33	Generating SourceMap for 4FGL J0904.6+5200 25....................!
    34	Generating SourceMap for 4FGL J0906.7+4950 25....................!
    35	Generating SourceMap for 4FGL J0910.0+4257 25....................!
    36	Generating SourceMap for 4FGL J0910.8+3859 25....................!
    37	Generating SourceMap for 4FGL J0912.2+4127 25....................!
    38	Generating SourceMap for 4FGL J0916.7+3856 25....................!
    39	Generating SourceMap for 4FGL J0916.7+5238 25....................!
    40	Generating SourceMap for 4FGL J0920.9+4441 25....................!
    41	Generating SourceMap for 4FGL J0922.6+4454 25....................!
    42	Generating SourceMap for 4FGL J0923.5+3852 25....................!
    43	Generating SourceMap for 4FGL J0923.5+4125 25....................!
    44	Generating SourceMap for 4FGL J0923.5+4210 25....................!
    45	Generating SourceMap for 4FGL J0926.4+5412 25....................!
    46	Generating SourceMap for 4FGL J0928.5+3916 25....................!
    47	Generating SourceMap for 4FGL J0928.5+4048 25....................!
    48	Generating SourceMap for 4FGL J0929.3+5014 25....................!
    49	Generating SourceMap for 4FGL J0929.6+4621 25....................!
    50	Generating SourceMap for 4FGL J0930.5+4951 25....................!
    51	Generating SourceMap for 4FGL J0930.5+5132 25....................!
    52	Generating SourceMap for 4FGL J0930.7+3502 25....................!
    53	Generating SourceMap for 4FGL J0932.1+3634 25....................!
    54	Generating SourceMap for 4FGL J0932.6+5306 25....................!
    55	Generating SourceMap for 4FGL J0934.3+3926 25....................!
    56	Generating SourceMap for 4FGL J0937.1+5008 25....................!
    57	Generating SourceMap for 4FGL J0938.8+5155 25....................!
    58	Generating SourceMap for 4FGL J0941.7+4125 25....................!
    59	Generating SourceMap for 4FGL J0943.6+4207 25....................!
    60	Generating SourceMap for 4FGL J0944.2+5557 25....................!
    61	Generating SourceMap for 4FGL J0944.6+5729 25....................!
    62	Generating SourceMap for 4FGL J0945.2+5200 25....................!
    63	Generating SourceMap for 4FGL J0945.5+4635 25....................!
    64	Generating SourceMap for 4FGL J0945.7+5759 25....................!
    65	Generating SourceMap for 4FGL J0946.0+4735 25....................!
    66	Generating SourceMap for 4FGL J0949.0+4038 25....................!
    67	Generating SourceMap for 4FGL J0949.7+5819 25....................!
    68	Generating SourceMap for 4FGL J0950.2+4553 25....................!
    69	Generating SourceMap for 4FGL J0952.1+3932 25....................!
    70	Generating SourceMap for 4FGL J0954.2+4913 25....................!
    71	Generating SourceMap for 4FGL J0955.1+3551 25....................!
    72	Generating SourceMap for 4FGL J0955.2+4725 25....................!
    73	Generating SourceMap for 4FGL J0956.0+3936 25....................!
    74	Generating SourceMap for 4FGL J0957.6+5523 25....................!
    75	Generating SourceMap for 4FGL J0957.8+3423 25....................!
    76	Generating SourceMap for 4FGL J0958.0+3222 25....................!
    77	Generating SourceMap for 4FGL J0958.0+4728 25....................!
    78	Generating SourceMap for 4FGL J0958.4+5042 25....................!
    79	Generating SourceMap for 4FGL J0959.1+5719 25....................!
    80	Generating SourceMap for 4FGL J0959.6+4606 25....................!
    81	Generating SourceMap for 4FGL J1007.0+3455 25....................!
    82	Generating SourceMap for 4FGL J1007.6+4253 25....................!
    83	Generating SourceMap for 4FGL J1008.1+4706 25....................!
    84	Generating SourceMap for 4FGL J1011.6+3600 25....................!
    85	Generating SourceMap for 4FGL J1012.7+4228 25....................!
    86	Generating SourceMap for 4FGL J1013.7+3444 25....................!
    87	Generating SourceMap for 4FGL J1014.3+4112 25....................!
    88	Generating SourceMap for 4FGL J1014.6+6126 25....................!
    89	Generating SourceMap for 4FGL J1014.7+3210 25....................!
    90	Generating SourceMap for 4FGL J1015.0+4926 25....................!
    91	Generating SourceMap for 4FGL J1015.6+5553 25....................!
    92	Generating SourceMap for 4FGL J1017.3+5204 25....................!
    93	Generating SourceMap for 4FGL J1017.4+5956 25....................!
    94	Generating SourceMap for 4FGL J1018.4+3540 25....................!
    95	Generating SourceMap for 4FGL J1018.8+5913 25....................!
    96	Generating SourceMap for 4FGL J1019.3+5625 25....................!
    97	Generating SourceMap for 4FGL J1021.3+3805 25....................!
    98	Generating SourceMap for 4FGL J1021.9+5123 25....................!
    99	Generating SourceMap for 4FGL J1023.1+3949 25....................!
   100	Generating SourceMap for 4FGL J1030.7+6118 25....................!
   101	Generating SourceMap for 4FGL J1031.3+5053 25....................!
   102	Generating SourceMap for 4FGL J1031.6+6019 25....................!
   103	Generating SourceMap for 4FGL J1032.0+5725 25....................!
   104	Generating SourceMap for 4FGL J1032.6+3737 25....................!
   105	Generating SourceMap for 4FGL J1033.1+4115 25....................!
   106	Generating SourceMap for 4FGL J1033.5+4221 25....................!
   107	Generating SourceMap for 4FGL J1033.7+3708 25....................!
   108	Generating SourceMap for 4FGL J1033.9+6050 25....................!
   109	Generating SourceMap for 4FGL J1035.3+5541 25....................!
   110	Generating SourceMap for 4FGL J1035.6+4409 25....................!
   111	Generating SourceMap for 4FGL J1036.2+5701 25....................!
   112	Generating SourceMap for 4FGL J1037.7+5711 25....................!
   113	Generating SourceMap for 4FGL J1038.5+3926 25....................!
   114	Generating SourceMap for 4FGL J1039.2+3258 25....................!
   115	Generating SourceMap for 4FGL J1041.7+3902 25....................!
   116	Generating SourceMap for 4FGL J1043.0+5316 25....................!
   117	Generating SourceMap for 4FGL J1046.0+5448 25....................!
   118	Generating SourceMap for 4FGL J1049.7+5011 25....................!
   119	Generating SourceMap for 4FGL J1051.4+3942 25....................!
   120	Generating SourceMap for 4FGL J1051.6+3253 25....................!
   121	Generating SourceMap for 4FGL J1053.7+4930 25....................!
   122	Generating SourceMap for 4FGL J1054.2+3926 25....................!
   123	Generating SourceMap for 4FGL J1057.2+5510 25....................!
   124	Generating SourceMap for 4FGL J1058.0+4305 25....................!
   125	Generating SourceMap for 4FGL J1058.6+5627 25....................!
   126	Generating SourceMap for 4FGL J1100.3+4020 25....................!
   127	Generating SourceMap for 4FGL J1101.4+4108 25....................!
   128	Generating SourceMap for 4FGL J1101.5+3904 25....................!
   129	Generating SourceMap for 4FGL J1102.6+5251 25....................!
   130	Generating SourceMap for 4FGL J1104.4+3812 25....................!
   131	Generating SourceMap for 4FGL J1104.9+5748 25....................!
   132	Generating SourceMap for 4FGL J1105.8+3944 25....................!
   133	Generating SourceMap for 4FGL J1106.7+3623 25....................!
   134	Generating SourceMap for 4FGL J1109.6+3735 25....................!
   135	Generating SourceMap for 4FGL J1109.8+4406 25....................!
   136	Generating SourceMap for 4FGL J1111.0+3542 25....................!
   137	Generating SourceMap for 4FGL J1111.8+4858 25....................!
   138	Generating SourceMap for 4FGL J1113.9+5523 25....................!
   139	Generating SourceMap for 4FGL J1118.0+5356 25....................!
   140	Generating SourceMap for 4FGL J1120.8+4212 25....................!
   141	Generating SourceMap for 4FGL J1122.2+3926 25....................!
   142	Generating SourceMap for 4FGL J1124.9+4934 25....................!
   143	Generating SourceMap for 4FGL J1125.1+4811 25....................!
   144	Generating SourceMap for 4FGL J1127.4+5648 25....................!
   145	Generating SourceMap for 4FGL J1131.6+4657 25....................!
   146	Generating SourceMap for 4FGL J1133.1+5135 25....................!
   147	Generating SourceMap for 4FGL J1138.4+4857 25....................!
   148	Generating SourceMap for GalDiffuse 25....................!
   149	Generating SourceMap for IsoDiffuse 25....................!
   150	Generating SourceMap for SN2017egm 25....................!
   151	real 335.27
   152	user 325.63
   153	sys 8.31
   154	prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": 0.89, "free_sources": ["4FGL J1015.0+4926"]}
   155	# LAT search report
   156	
   157	- Position: RA=154.7730, Dec=46.4530  (channel: sn)
   158	- Seeded likelihood: **TS = 30.1**, Npred = 61.0
   159	- Detected (TS>=25): **True**
   160	- Flux = 1.887e-08 ph/cm2/s, index = -2.538060310986079
   161	
   162	**Verdict:** LAT DETECTION: TS=30 (>=25), flux=1.89e-08 ph/cm2/s. Report to team; candidate GeV counterpart.
   163	
   164	REGRESSION GATE (TS in [20,40], Gamma in [1.7,2.6]): PASS  [TS=30.1, index=-2.538060310986079]

exec
/bin/zsh -lc 'nl -ba data/runs/EMPTYFIELD/regress_run2_profileUL.log && nl -ba data/runs/EMPTYFIELD/regress.log' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/astroquery/fermi/__init__.py:37: UserWarning: Experimental: Fermi-LAT has not yet been refactored to have its API match the rest of astroquery.
     2	  warnings.warn("Experimental: Fermi-LAT has not yet been refactored to have "
     3	[fetch] ok
     4	[observability] T0 anchored at MET 454815017 (1.50 h into the day)
     5	time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/selected.fits ra=150.0 dec=55.0 rad=12.0 tmin=454814716.6 tmax=454816016.6 emin=100.0 emax=100000.0 zmin=0.0 zmax=105.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
     6	Done.
     7	real 0.14
     8	user 0.09
     9	sys 0.03
    10	time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=yes evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
    11	real 0.12
    12	user 0.07
    13	sys 0.03
    14	time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=105.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    15	Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits
    16	.......................!
    17	real 0.49
    18	user 0.27
    19	sys 0.14
    20	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    21	adding source GalDiffuse
    22	adding source IsoDiffuse
    23	Working on...
    24	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/diffrsp.fits..............!
    25	real 4.50
    26	user 3.86
    27	sys 0.51
    28	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    29	The exposure maps generated by this tool are meant
    30	to be used for *unbinned* likelihood analysis only.
    31	Do not use them for binned analyses.
    32	real 171.20
    33	user 163.05
    34	sys 7.26
    35	[prep] {"status": "ok", "n_events": 14, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD", "channel": "grb"}
    36	0 0.00012183806177886198 -1.0604572310057847e-05 1.2176560194318472e-12
    37	1 0.0686469285856708 0.002244590101895483 6.860610271325918e-10
    38	2 0.13717201910956275 0.004499301181425608 1.3709043982457514e-09
    39	3 0.2056971096334547 0.006755916758038438 2.055747769358912e-09
    40	4 0.2742222001573466 0.009013579942234173 2.7405911404720716e-09
    41	0 0.00012183806177886198 -1.2889450317743467e-05 1.2176560194318472e-12
    42	1 0.6853727433006983 0.0225743915825376 6.849651367151031e-09
    43	2 1.3706236485396177 0.04523162875372577 1.3698085078282628e-08
    44	3 2.055874553778537 0.06795785185823888 2.0546518789414226e-08
    45	4 2.7411254590174563 0.09075210965846736 2.7394952500545828e-08
    46	5 41.45195113826617 1.4656972236744252 4.142729873060204e-07
    47	[empty] TS=-0.00, UL95=3.8312532627066753e-07
    48	time -p gtobssim infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml srclist=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/srclist.txt scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" evroot="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim" evtable="EVENTS" simtime=1300.0 ltfrac=0.9 tstart=454814716.6 nevents=no maxtime=315500000.0 startdate="2001-01-01 00:00:00" offset=0 rockangle="INDEF" use_ac=no ra=0.0 dec=0.0 radius=20.0 emin=1.0 emax=1000000.0 edisp=yes irfs="P8R3_SOURCE_V3" evtype="none" area=1.0 maxrows=1000000 seed=20260731 chatter=2 clobber=yes debug=no gui=no mode="ql"
    49	added source "INJECTED"
    50	Generating events for a simulation time of 1300 seconds....
    51	Done.
    52	real 0.79
    53	user 0.25
    54	sys 0.04
    55	[inject] 2 simulated events superposed
    56	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    57	adding source GalDiffuse
    58	adding source IsoDiffuse
    59	Working on...
    60	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits................!
    61	real 4.09
    62	user 3.59
    63	sys 0.47
    64	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    65	The exposure maps generated by this tool are meant
    66	to be used for *unbinned* likelihood analysis only.
    67	Do not use them for binned analyses.
    68	real 162.88
    69	user 155.61
    70	sys 6.94
    71	0 0.0001348109067992915 -1.2316737382889187e-05 1.347307317209001e-12
    72	1 0.0753891675270603 0.002261076991004529 7.534433189350626e-10
    73	2 0.15064352414732132 0.004534066218326416 1.5055393305529161e-09
    74	3 0.22589788076758233 0.006809045567763405 2.2576353421707697e-09
    75	4 0.30115223738784336 0.009087813920558574 3.009731353788623e-09
    76	0 0.0001348109067992915 -1.2699394176252099e-05 1.347307317209001e-12
    77	1 0.7526783771094095 0.02275627162651972 7.522307423495746e-09
    78	2 1.5052219433120198 0.045592154360775794 1.504326753967428e-08
    79	3 2.2577655095146296 0.06849412081783157 2.256422765585281e-08
    80	4 3.01030907571724 0.09146136357415457 3.008518777203135e-08
    81	5 45.36028952466807 1.4694822249198864 4.5333312740260626e-07
    82	[inject] TS=-0.00
    83	
    84	REGRESSION GATE (empty UL + 3xUL recovery TS>=25): FAIL  [TS_empty=-0.00, UL=3.8312532627066753e-07, TS_inj=-8.15440546375612e-06, n_inj=2]
     1	[fetch] cached
     2	[observability] T0 anchored at MET 454815017 (1.50 h into the day)
     3	[prep] {"status": "ok", "n_events": 14, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD", "channel": "grb"}
     4	[empty] TS=-0.00, UL95=7.80000486793269e-07
     5	time -p gtobssim infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml srclist=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/srclist.txt scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" evroot="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim" evtable="EVENTS" simtime=1300.0 ltfrac=0.9 tstart=454814716.6 nevents=no maxtime=315500000.0 startdate="2001-01-01 00:00:00" offset=0 rockangle="INDEF" use_ac=no ra=0.0 dec=0.0 radius=20.0 emin=1.0 emax=1000000.0 edisp=yes irfs="P8R3_SOURCE_V3" evtype="none" area=1.0 maxrows=1000000 seed=20260731 chatter=2 clobber=yes debug=no gui=no mode="ql"
     6	added source "INJECTED"
     7	Generating events for a simulation time of 1300 seconds....
     8	Done.
     9	real 0.35
    10	user 0.29
    11	sys 0.04
    12	[inject] 10 simulated events superposed
    13	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    14	adding source GalDiffuse
    15	adding source IsoDiffuse
    16	Working on...
    17	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits........................!
    18	real 3.97
    19	user 3.54
    20	sys 0.40
    21	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    22	The exposure maps generated by this tool are meant
    23	to be used for *unbinned* likelihood analysis only.
    24	Do not use them for binned analyses.
    25	real 149.16
    26	user 142.05
    27	sys 6.73
    28	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=150.0 yref=55.0 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
    29	....................!
    30	real 134.77
    31	user 128.09
    32	sys 6.23
    33	WARNING: FITSFixedWarning: 'datfix' made the change 'Set MJD-OBS to 57174.059185 from DATE-OBS.
    34	Set MJD-END to 57174.074231 from DATE-END'. [astropy.wcs.wcs]
    35	[inject] TS=28.34
    36	
    37	REGRESSION GATE (empty UL + 3xUL recovery TS>=25): PASS  [TS_empty=-0.00, UL=7.80000486793269e-07, TS_inj=28.343239948321525, n_inj=10]

exec
/bin/zsh -lc "stat -f '%Sm %z %N' -t '%Y-%m-%dT%H:%M:%S' engine/*.py audits/M1b_engine/run1/*.md data/fetch/GRB090902B_fresh/* data/fetch/SN2017egm_W2/* data/fetch/EMPTYFIELD_day/* | sort" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2026-07-31T11:41:29 6137 engine/fetch.py
2026-07-31T11:42:20 76910400 data/fetch/SN2017egm_W2/ph_0000.fits
2026-07-31T11:42:46 318 data/fetch/SN2017egm_W2/fetch_manifest.json
2026-07-31T11:42:46 37 data/fetch/SN2017egm_W2/ph_list.txt
2026-07-31T11:42:46 44809920 data/fetch/SN2017egm_W2/ft2.fits
2026-07-31T11:42:46 66240 data/fetch/GRB090902B_fresh/ph_0000.fits
2026-07-31T11:42:47 25920 data/fetch/GRB090902B_fresh/ft2.fits
2026-07-31T11:42:47 334 data/fetch/GRB090902B_fresh/fetch_manifest.json
2026-07-31T11:42:47 41 data/fetch/GRB090902B_fresh/ph_list.txt
2026-07-31T11:51:54 9095 engine/connector.py
2026-07-31T11:56:44 2420 engine/regress_grb090902b.py
2026-07-31T11:58:03 3522 engine/search_at2026wki.py
2026-07-31T12:00:47 3312 audits/M1b_engine/run1/SPEC.md
2026-07-31T12:03:39 4729 engine/rubinlat_run.py
2026-07-31T12:04:35 10654 engine/prep.py
2026-07-31T12:04:41 2594 engine/regress_sn2017egm.py
2026-07-31T12:05:44 4810 audits/M1b_engine/run1/KNOWN_LIMITS.md
2026-07-31T12:07:41 6847 engine/regress_emptyfield.py
2026-07-31T12:08:32 60480 data/fetch/EMPTYFIELD_day/ph_0000.fits
2026-07-31T12:08:34 420480 data/fetch/EMPTYFIELD_day/ft2.fits
2026-07-31T12:08:34 443 data/fetch/EMPTYFIELD_day/fetch_manifest.json
2026-07-31T12:08:34 78 data/fetch/EMPTYFIELD_day/ph_list.txt
2026-07-31T12:15:53 20380 engine/rubinlat_search.py
2026-07-31T12:21:36 4913 audits/M1b_engine/run1/MANIFEST.md
2026-07-31T12:25:40 142708 audits/M1b_engine/run1/codex_findings.md

exec
/bin/zsh -lc "git status --short && git log -5 --oneline --decorate --all -- engine audits/M1b_engine/run1 2>/dev/null && git diff -- engine audits/M1b_engine/run1 2>/dev/null | sed -n '1,320p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 6033ms:
2026-07-31 12:26:13.913 xcodebuild[97032:8467591]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-31 12:26:14.066 xcodebuild[97032:8467587] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
git: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
git: error: couldn't create cache file '/tmp/xcrun_db-5MDllQDa' (errno=Operation not permitted)
2026-07-31 12:26:14.567 xcodebuild[97049:8467651]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-07-31 12:26:14.727 xcodebuild[97049:8467650] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
?? AUDIT_PROTOCOL.md
?? PROJECT_BRIEF.md
?? audits/
?? code/
?? data/
?? engine/
?? env/
?? notes/

exec
/bin/zsh -lc "wc -l notes/sn2017egm_regression_target.md && nl -ba notes/sn2017egm_regression_target.md | sed -n '1,360p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     258 notes/sn2017egm_regression_target.md
     1	# SN 2017egm — Fermi-LAT detection paper extraction (M1 regression target)
     2	
     3	**Primary source:** Fermi-LAT Collaboration (F. Acero, A. Acharyya, A. Adelfio, M. Ajello, E. Aviano, L. Baldini, et al.),
     4	"Gamma-ray signature of superluminous supernovae: Fermi-LAT GeV detection of SN 2017egm and evidence of a central engine",
     5	**A&A 709, A229 (2026)**, arXiv:2605.29909. Received 2025-12-12, accepted 2026-03-07.
     6	Extraction made from the arXiv HTML full text (LaTeXML rendering, generated 2026-05-28). Quotes are verbatim from that HTML; **section numbers are given instead of page numbers** (the HTML rendering carries no journal pagination).
     7	
     8	**Context/earlier-claim source:** Li, Liang, Liao, Lei & Fan, "Evidence for GeV emission of the superluminous supernova SN 2017egm", **Phys. Rev. Lett. 136, 111402 (2026)**, arXiv:2407.05968. (Referred to as "Li et al. (2026)" throughout the A&A paper.)
     9	
    10	**Rendering quirk to be aware of:** in the arXiv HTML, several in-text references read "Fig. 15" (e.g., "as is shown in Fig. 15"); these resolve to the figure whose caption is "Figure 3" (the 15-day light-curve / magnetar-model comparison figure). This is a LaTeXML cross-reference artifact, not a 15th figure.
    11	
    12	---
    13	
    14	## 1. Position and host galaxy
    15	
    16	Table 1 ("Sample of nearby (< 200 Mpc) SLSNe used in this study...", Sect. 2.1) lists for SN 2017egm:
    17	
    18	| Name | Type | RA (deg) | Dec (deg) | Discovery date | z | Distance | Peak Mag (r) | Peak date (MJD) | Fermi-LAT TS |
    19	|---|---|---|---|---|---|---|---|---|---|
    20	| SN 2017egm | I | **154.773** | **46.453** | 2017-05-23 | 0.0307 | 135 Mpc | −20.9 | 57926.4 | 25.7 |
    21	
    22	Host galaxy — verbatim (Sect. 1):
    23	
    24	> "The host galaxy of SN 2017egm (NGC 3191) is a massive, metal-rich spiral galaxy, in contrast with most Type I SLSNe, which are mostly found in metal-poor dwarf galaxies (Nicholl et al., 2017)."
    25	
    26	Discovery — verbatim (Sect. 1):
    27	
    28	> "SN 2017egm was first reported by the Gaia telescope as Gaia17biu on May 23, 2017. At a redshift of z=0.03 (135 Mpc ...), it was the closest type I SLSNe at the time of detection"
    29	
    30	The LAT analyses are run **at the SN optical position** (Table 1 note: "The TS of a putative γ-ray signal was evaluated with a Fermi-LAT analysis at the SN optical position"). The best-fit γ-ray localization (Sect. 3.3) is:
    31	
    32	> "The best localization is at RAJ2000=154.81°, DecJ2000=46.41° (∼0.05° from the optical position; see also Sect. 4) with a 95% error radius of 0.12°."
    33	
    34	(For comparison, Li et al. (2026) quote the SN optical position as RA=154.79°, Dec=46.40° and a γ-ray localization 95% error radius of 0.18° — from the Li et al. arXiv HTML, summarized retrieval; see Sect. 6 below.)
    35	
    36	## 2. Explosion / discovery epoch T0
    37	
    38	The paper anchors T0 to the **discovery date**, MJD 57896 = 2017-05-23. Verbatim (Appendix B):
    39	
    40	> "As in Sects. 3 and 5.2, T0 is set to the discovery time (57896 MJD)."
    41	
    42	Figure 3 caption states (verbatim):
    43	
    44	> "Hereafter the T0 value is taken at the discovery date 23 of March 2017."
    45	
    46	**Note:** "23 of March 2017" is an apparent typo **in the paper itself** (checked against the raw HTML); the discovery date given everywhere else (Table 1, Sect. 1, Appendix B) is 2017-05-23, and MJD 57896 = 2017-05-23. Use **T0 = MJD 57896 (2017-05-23)**.
    47	
    48	Optical r-band peak (Sect. 2.2, verbatim): "Using Gaussian process interpolation we obtained the r band peak epoch of SN 2017egm to be MJD 57926.4±1."
    49	
    50	The paper uses "post-explosion" and "post-discovery" loosely interchangeably; all quoted day offsets ("~50 days", "~120 days", "~130 days") are measured from T0 = MJD 57896. (With that T0, the Bayesian block spans days 43–155; the abstract rounds this to "between 50 and 160 days after explosion".)
    51	
    52	## 3. LAT analysis configuration (Sect. 2.3 unless noted)
    53	
    54	Energy range and event class — verbatim:
    55	
    56	> "we performed two different types of Fermi-LAT light curve analyses in the 100 MeV – 100 GeV energy range. A first one spanning the entire dataset available (16.5 years; 2008-08-05 to 2025-02-05) with a time bin of 6 months using Pass8 R3 SOURCE events (Atwood et al., 2013; Bruel et al., 2018)."
    57	
    58	> "Then a second light curve with finer 15-day time bins over 20 months around the SN (2 months before and 18 months after) is produced for the interesting candidates."
    59	
    60	Summed likelihood over PSF event types, with the zenith cuts — verbatim:
    61	
    62	> "We performed a summed likelihood with 4 components: three components (PSF1, PSF2, and PSF3) in the 100 MeV – 1 GeV energy range, with a zenith angle cut of <90° and a single component above 1 GeV with all event types and a broader maximum zenith angle cut of 105°."
    63	
    64	(Note: the preceding sentence says they "jointly fit events with different angular reconstruction quality (the so called PSF0 to PSF3 event types)"; PSF0 is dropped below 1 GeV per the quote above.)
    65	
    66	Binning, ROI, tools, energy dispersion — verbatim:
    67	
    68	> "We performed a binned analysis within a region of interest (ROI) of 10°×10° centered at the SLSN optical position with 8 energy bins per decade, and spatial bins of 0.05°. The data reduction was performed using the LAT Fermitools version 2.4.0 and fermipy (Wood et al., 2017) version 1.4."
    69	
    70	> "we used the science tools parameter edisp_bins = −2."
    71	
    72	Diffuse and catalog background model — verbatim:
    73	
    74	> "The Galactic diffuse emission was modeled by the standard file gll_iem_v07.fits (Acero et al., 2016) and the isotropic diffuse emission were described by the tabulated model in iso_P8R3_SOURCE_V3_v1.txt."
    75	
    76	> "our starting point is the latest release of the Fermi-LAT catalog (4FGL-DR4), which is based on 14 years of data (Abdollahi et al., 2022; Ballet et al., 2023). We added all sources up to a distance of 15° from the center of the ROI."
    77	
    78	Fitting procedure — verbatim:
    79	
    80	> "We then used the optimize function of fermipy ... Finally we performed another fit leaving only the normalization of the nearby sources (<3°) free to vary, together with the isotropic and diffuse components."
    81	
    82	Target source hypothesis — verbatim:
    83	
    84	> "we added a point source to the sky model at the optical SN position with a simple power-law spectrum E^−Γ with a fixed spectral index of Γ=2."
    85	
    86	Light-curve fitting — verbatim:
    87	
    88	> "we performed our light curve analysis with the lightcurve function of fermipy with 6-month and 15-day time bins where the Galactic diffuse background normalization is frozen to the best-fit value of the full time period. In order to accommodate variable sources in the ROI over time (other than our target), the normalization was set free for any source reaching TS>16 in any time bin."
    89	
    90	Upper limits: Bayesian (Helene 1983) via `IntegralUpperLimit.calc_int`; "upper limits at a 95% confidence level are reported for detections with TS<4 and flux points otherwise."
    91	
    92	### Time windows analyzed
    93	
    94	1. **Fixed discovery window (trial-minimizing detection window):** "a fixed time window (T_SN ⟹ T_SN + 12 months), and with a fixed spectral index of 2.0" (Sect. 3). With T0 = MJD 57896 this is **MJD 57896 → ~58261**.
    95	2. **Long-term light curve:** 6-month bins over 16 yr; figure spans Fermi launch to Aug 2024; dataset given as 2008-08-05 to 2025-02-05 (Sects. 2.3, 3.1).
    96	3. **Refined light curve:** 15-day bins, "starting 2 months before the SN explosion and extending to 18 months after" (Sect. 3.2), i.e., approx. MJD 57835 → 58443 (the paper's own block edges below imply the binning grid runs 57835 → 58482).
    97	4. **Bayesian-block detection window (the "50–160 d" window)** — verbatim (Sect. 3.2):
    98	
    99	> "A total of three blocks are found: two non-detections and a γ-ray signal well represented by a single block from 57939 MJD (2017-07-05) to 58051 MJD (2017-10-25) for a total duration of 112 days."
   100	
   101	5. **Spectral-analysis window** = the 112-day block, with (Sect. 3.3, verbatim): "the level of Galactic diffuse emission cannot be well constrained, and its normalization is fixed to the best-fit value derived from the 20-month analysis (norm=0.89). The isotropic diffuse emission and the normalization of the brightest source 4FGL J1015.0+4926 in the ROI was set free."
   102	
   103	## 4. Reported detection
   104	
   105	Abstract — verbatim:
   106	
   107	> "Among the sample, only SN 2017egm shows significant γ-ray emission, with likelihood test statistic (TS) values of 26-33 (i.e., >5σ) depending on the adopted time window. The signal arises between 50 and 160 days after explosion and is well described by a power-law spectrum with index Γ=2.17±0.23."
   108	
   109	Fixed one-year window (Sect. 3) — verbatim:
   110	
   111	> "only SN 2017egm shows a significant γ-ray emission within the first year with a TS of 25.7 corresponding to ∼5σ pretrial for one degree of freedom (the normalization) and 4.7σ post-trial considering that six SLSNe were tested. When the spectral index is let free (2 degrees of freedom) for SN 2017egm, the best fitted index is 2.1±0.2 for a TS of 28.1, which also corresponds to ∼5σ."
   112	
   113	15-day light curve (Sect. 3.2) — verbatim:
   114	
   115	> "no signal is detected within the first ∼50 days after the explosion. Then the γ-ray emission rises, reaching a peak significance of TS∼22 at T∼130 days post-explosion."
   116	
   117	(Also Sect. 3.2: the finer light curve "confirms the detection of a delayed γ-ray emission that peaks approximately 120 days after the SN explosion".)
   118	
   119	Bayesian-block window (Sect. 3.3) — verbatim:
   120	
   121	> "Assuming a power-law spectral model, the likelihood analysis results in a significance of TS=33 for SN 2017egm when the position is fixed at the SN optical position. With two degrees of freedom for the source (normalization and spectral index), this corresponds to a 5.4σ detection."
   122	
   123	Spectral parameters (Sect. 3.3) — verbatim:
   124	
   125	> "The SN best-fit spectral model parameters are Γ=2.17±0.23 and a normalization N0=(0.82±0.22)×10^−12 cm−2 s−1 MeV−1 for a reference energy of 1 GeV."
   126	
   127	> "We tested for spectral curvature with an exponential cutoff power-law model, which resulted in a marginal likelihood improvement of ΔlogL∼3."
   128	
   129	Robustness to single photon (Sect. 3.3) — verbatim:
   130	
   131	> "in the Bayesian block time interval, one photon of high energy (E= 6.8 GeV) has a high association probability (0.94) ... we performed a likelihood analysis where this single photon is removed. This resulted in a TS=25 (instead of 33) indicating that most of the significance does not depend on a single photon."
   132	
   133	Conclusions (Sect. 8, item 1) — verbatim:
   134	
   135	> "We found the likelihood TS to be TS=26 in a fixed one-year time window post-explosion or TS=33 in the Bayesian time block. Both TS are reported assuming a position fixed to the SN optical one. The optimal time window starts ∼50 days after the explosion and lasts for 112 days up to late October of the same year."
   136	
   137	### Associated photons (Appendix A, Table 2)
   138	
   139	Table 2 caption (verbatim): "Arrival time, energy, and distance from the nominal optical position of SN 2017egm for the list of events shown in Fig. 4 with an association probability larger than 50%. Time is provided in mission elapsed time (MET)." — **12 events** are listed over the 20-month window:
   140	
   141	| MET (s) | Prob. | Energy (GeV) | Dist. (deg) |
   142	|---|---|---|---|
   143	| 514977340.8 | 0.72 | 2.34 | 0.071 |
   144	| 525330848.1 | 0.57 | 0.76 | 0.053 |
   145	| 527775943.4 | 0.57 | 3.55 | 0.213 |
   146	| 527900219.8 | 0.71 | 1.74 | 0.142 |
   147	| 529193069.7 | 0.95 | 6.87 | 0.056 |
   148	| 529535373.0 | 0.58 | 1.56 | 0.045 |
   149	| 530258550.6 | 0.84 | 2.07 | 0.016 |
   150	| 533858313.2 | 0.91 | 6.41 | 0.054 |
   151	| 548673784.0 | 0.87 | 3.05 | 0.087 |
   152	| 559162934.5 | 0.67 | 2.03 | 0.151 |
   153	| 563875293.0 | 0.80 | 2.52 | 0.121 |
   154	| 566353118.7 | 0.66 | 1.89 | 0.180 |
   155	
   156	DERIVED (my MET→UTC conversion, not stated in the paper): 6 of the 12 events (MET ≈ 525.33e6 – 530.26e6) fall inside the Bayesian block MJD 57939–58051; the first event (MET 514977340.8 ≈ 2017-04-27) precedes T0 and lies in the "2 months before" part of the light-curve window. Treat these date assignments as approximate (leap-second-level accuracy only).
   157	
   158	### SED points (Appendix A, Table 3; Bayesian-block interval, Γ=2 fixed per bin)
   159	
   160	Caption (verbatim): "Fermi-LAT energy flux data points in the time interval defined by the Bayesian block algorithm (2017-07-05 to 2017-10-25) ... errors in parenthesis are statistical and at the 1σ level, while upper limits are provided at 2σ level."
   161	
   162	| E (GeV) [band] | E²dN/dE (10⁻¹² erg cm⁻² s⁻¹) | TS |
   163	|---|---|---|
   164	| 0.19 (0.10–0.37) | 1.07 (−0.99, +1.06) | 1.2 |
   165	| 0.72 (0.37–1.39) | 1.72 (−0.54, +0.63) | 18.2 |
   166	| 2.68 (1.39–5.18) | 1.27 (−0.58, +0.72) | 11.6 |
   167	| 10.00 (5.18–19.31) | 0.76 (−0.59, +0.98) | 5.5 |
   168	| 37.28 (19.31–71.97) | <3.8 | 0.0 |
   169	
   170	### Flux / luminosity
   171	
   172	- The paper quotes the power-law **normalization** (above) rather than an integrated photon/energy flux for its own analysis. **DERIVED (not in paper):** integrating N0=(0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹, Γ=2.17 over 0.1–100 GeV gives photon flux ≈ 1.0×10⁻⁸ ph cm⁻² s⁻¹ and energy flux ≈ 8×10⁻¹² erg cm⁻² s⁻¹, i.e., L_γ ≈ 1.7×10⁴³ erg s⁻¹ at 135 Mpc (~25% statistical uncertainty from N0 alone). Consistent with the paper's statement (Sect. 5.2, verbatim): "one can compare the energy radiated in optical and in γ-rays at ∼100 days post-SN explosion, which in our case yields Lγ/Lopt∼1 for simultaneous observations".
   173	- For context, Li et al. (2026) quote (their paper, 0.5–500 GeV): flux (1.9±0.6)×10⁻⁹ ph cm⁻² s⁻¹ and isotropic luminosity (9.0±2.4)×10⁴² erg s⁻¹. (Retrieved from the Li et al. arXiv HTML via summarization — treat exact wording as UNVERIFIED verbatim, numbers cross-checked against the A&A paper where overlapping.)
   174	
   175	## 5. Upper limits in other windows / targets
   176	
   177	- Other five SLSNe in the sample (SN 2018bsz, SN 2019ieh, SN 2020wnt, SN 2021adxl, SN 2022mma): one-year-window TS values in Table 1 are 0, 5.9, 0, 2.2, 0. Sect. 3.1 (verbatim): "besides SN 2017egm, no time bin with TS>4 is observed for other targets". For SN 2019ieh (Sect. 3): "we changed it to 1.5 (2.5), which resulted in a TS of 9.6 (4.3) for SN 2019ieh" and (Sect. 3.1) "the light curve with 6 month time bins confirms that there is no significant emission."
   178	- SN 2017egm non-detection blocks (Sect. 3.2, verbatim): "We computed upper limits for the blocks with non-detections. The first corresponds to a single bin prior to the γ-ray emission (from MJD 57835 to 57939), while the last block is divided in two bins (MJD 58051 to 58192 and MJD 58239 to 58482) as per the coverage limitations owing to recovery from the failure of one of the solar array rotator drives on Fermi." **Numeric UL values for these blocks are shown only in the figure (Fig. 3), not tabulated — UNVERIFIED numerically.**
   179	- Highest SED band UL: <3.8×10⁻¹² erg cm⁻² s⁻¹ (2σ, 19.31–71.97 GeV; Table 3).
   180	- Late-time constraint (Sect. 5.1, verbatim): "this is not possible for SN 2017egm, as the upper limits derived at later times are not sufficiently constraining."
   181	- All light-curve ULs are 95% CL, Bayesian (Helene 1983), reported when TS<4.
   182	
   183	## 6. Relation to the earlier Li et al. (2026) claim
   184	
   185	Overall: **agreement / confirmation**, with quantitative differences attributed to setup. Sect. 3.4 (verbatim):
   186	
   187	> "Our detailed study confirms the evidence found by Li et al. (2026). We note that there are some variations in the analysis setup such as energy range, time range, and spatial binning size that could explain some of the differences in TS that are observed. In particular their 1-year analysis (shown in their Fig. S2) starts on August 4, 2017, and yields a TS=23.8. As our Bayesian block analysis yields a starting date on July 5, 2017, we can assume that some signal is lost by starting in August. This difference and the fact that we carry out a joint likelihood with PSF event type (i.e., a more sensitive analysis) might explain the slight differences observed."
   188	
   189	> "Concerning the spectral parameters obtained in this study (Γ=2.17±0.23), they indicate a marginally harder spectrum compared to those reported by Li et al. (2026) of Γ=2.6±0.4. This difference may be attributed to the differing energy ranges employed; 0.5–500 GeV in the aforementioned study, whereas our analysis was conducted within the 0.1–100 GeV range. If we reproduce the same energy range of their analysis, we obtain similar results (Γ=2.6±0.3)."
   190	
   191	Localization (Sect. 3.3, verbatim): "This localization is compatible with the position reported in Li et al. (2026) with a slightly smaller 95% error compared to their study (0.18°)."
   192	
   193	Conclusions (Sect. 8, verbatim): "From the targets in our sample, only SN 2017egm is detected, confirming the report by Li et al. (2026)."
   194	
   195	On the earlier Acharyya et al. (2023) non-detection — Sect. 1 (verbatim): "in a 6 month time bin for SN 2017egm with Fermi-LAT data an interesting hint of a signal (test statistic TS of 10.1) is reported but not considered further"; and Sect. 3.4 (verbatim): "for faint sources, the coarse spatial bin size (0.1°) can significantly degrade the source significance".
   196	
   197	Counterpart caveat (Sect. 4, verbatim): "although the giga-electronvolt excess is spatially consistent with the position of several quasars, the existing multiwavelength monitoring does not strongly support any association other than SN 2017egm."
   198	
   199	Li et al. (2026) headline numbers for context (from their abstract, verbatim, and arXiv HTML): "a transient γ-ray source appearing about 2 months after this event and lasting a few months. Monte Carlo simulations show that the γ-ray signal has a global significance of at least 4σ". Their config: 0.5–500 GeV, P8R3_SOURCE_V3 (evclass=128, evtype=3), zmax=100°, 14°×14° ROI, TS≈29.6–30.1 in a window 2017-07-23 → 2017-11-23. (HTML-summarization retrieval; verbatim wording UNVERIFIED, but Γ, energy range, and 0.18° r95 independently corroborated by the A&A paper's Sects. 3.3–3.4.)
   200	
   201	---
   202	
   203	## M1 regression spec (RubinLAT pipeline)
   204	
   205	Translation of the A&A 709, A229 (2026) configuration into concrete pipeline-test parameters. Everything below is traceable to Sects. 2.3, 3, 3.2, 3.3 above unless marked DERIVED or UNVERIFIED.
   206	
   207	### Target / seed
   208	| Parameter | Value | Provenance |
   209	|---|---|---|
   210	| Seed position (SN optical) | RA=154.773°, Dec=46.453° (J2000) | Table 1 |
   211	| Cross-check localization | RA=154.81°, Dec=46.41°, r95=0.12° | Sect. 3.3 |
   212	| Host | NGC 3191, z=0.0307, d=135 Mpc | Table 1, Sect. 1 |
   213	| T0 | MJD 57896.0 = 2017-05-23 (discovery; paper's Fig. 3 caption "23 of March 2017" is a typo) | Appendix B, Table 1 |
   214	
   215	### Time windows
   216	| Window | MJD range | Purpose | Paper result |
   217	|---|---|---|---|
   218	| W1: fixed 1-yr | 57896 → 58261 (T0 + 12 months; end MJD DERIVED as T0+365 d, exact stop not stated) | detection test, Γ=2 fixed | TS=25.7 (Γ free: TS=28.1, Γ=2.1±0.2) |
   219	| W2: Bayesian block | 57939 → 58051 (112 d) | spectral window | TS=33 (5.4σ, 2 dof), Γ=2.17±0.23 |
   220	| W3: pre-block | 57835 → 57939 | UL bin | TS<4, 95% UL (numeric value UNVERIFIED) |
   221	| W4a/W4b: post-block | 58051 → 58192 and 58239 → 58482 | UL bins | TS<4, 95% ULs (numeric values UNVERIFIED) |
   222	| LC binning | 15-d bins over T0−2 months → T0+18 months | light curve | peak bin TS≈22 near T0+130 d |
   223	
   224	### Analysis configuration (replicate exactly for tightest tolerance)
   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
   226	- Events: **P8R3 SOURCE** (evclass=128). Summed likelihood, 4 components: PSF1/PSF2/PSF3 in 0.1–1 GeV with **zmax=90°**; all event types (evtype=3) in 1–100 GeV with **zmax=105°**.
   227	- Binned analysis; ROI **10°×10°**, pixel **0.05°**, centered on SN optical position.
   228	- Backgrounds: `gll_iem_v07.fits` + `iso_P8R3_SOURCE_V3_v1.txt`; **4FGL-DR4** sources to 15°; free normalizations for sources <3° + iso + Galactic diffuse in the baseline fit; for the W2 spectral fit freeze Galactic norm to 0.89 (their 20-month value) and free only iso + 4FGL J1015.0+4926.
   229	- Target model: point source at optical position, power law; Γ=2 fixed for detection/LC runs; Γ free for spectral run.
   230	- Software of record: Fermitools 2.4.0, fermipy 1.4 (fermipy `lightcurve`, `optimize`, `localize`; `gtsrcprob` for photon weights; ULs via `IntegralUpperLimit.calc_int`, 95% CL when TS<4).
   231	
   232	### Pass criteria (proposed; tolerances are DERIVED engineering choices, not from the paper)
   233	| Check | Expected | Tolerance / gate |
   234	|---|---|---|
   235	| TS in W2 (Γ free, optical position) | 33 | pass: TS in [26, 40] if PSF-type summed likelihood replicated; widen to [20, 40] for a single-component (no PSF split) pipeline — cross-study spread is documented: 23.8 (Li setup), 10.1 (Acharyya 0.1°-pixel setup) |
   236	| TS in W1 (Γ=2 fixed) | 25.7 | pass: TS in [20, 32] (same caveats) |
   237	| Photon index in W2 | 2.17 ± 0.23 | pass: within ±2σ combined, i.e. Γ in [1.7, 2.7] |
   238	| N0 @ 1 GeV in W2 | (0.82±0.22)e−12 cm⁻² s⁻¹ MeV⁻¹ | pass: within a factor 2 |
   239	| Photon flux 0.1–100 GeV, W2 (DERIVED) | ≈1.0e−8 ph cm⁻² s⁻¹ | sanity only, factor 2 |
   240	| Energy flux 0.1–100 GeV, W2 (DERIVED) | ≈8e−12 erg cm⁻² s⁻¹ (L_γ≈1.7e43 erg s⁻¹ @135 Mpc) | sanity only, factor 2 |
   241	| Single-photon leverage | removing the E=6.87 GeV photon (MET 529193069.7, P=0.95, 0.056° offset) drops TS 33→25 | qualitative: pipeline `gtsrcprob` should find this photon with P>0.9 |
   242	| Localization | fit within 0.12° (r95) of RA=154.81°, Dec=46.41°; consistent with optical position (ΔlogL≈0.5 only) | pass if optical position inside fitted r95 |
   243	| Null windows W3/W4 | TS<4 | pass: TS<9 (allows fluctuation); report 95% ULs |
   244	| SED shape | bin TS pattern ≈ {1.2, 18.2, 11.6, 5.5, 0.0} across the 5 Table-3 bands; signal dominated by 0.37–5.18 GeV | qualitative match |
   245	
   246	### Known systematics that move TS (document, don't fail on them)
   247	1. Spatial pixel size: 0.1° pixels can severely degrade faint-source TS (Sect. 3.4, citing Acero et al. 2022 Kepler SNR case). Use 0.05°.
   248	2. Window start: starting 2017-08-04 instead of 2017-07-05 loses signal (Li et al. TS=23.8 vs 33).
   249	3. Energy range: 0.5–500 GeV yields softer Γ=2.6±0.3 (paper reproduced Li et al. with their range).
   250	4. No PSF-type summed likelihood → less sensitive analysis, lower TS.
   251	5. Fermi solar-array anomaly: ~18 days of data lost in March–April 2018 (affects W4 coverage only, not W2).
   252	
   253	### UNVERIFIED / not stated in the paper
   254	- Exact stop MET/MJD of the W1 one-year window ("T_SN + 12 months" only).
   255	- Numeric UL values for W3/W4 blocks (figure-only).
   256	- gtmktime filter expression, DATA_QUAL/LAT_CONFIG cuts (not stated; assume standard `(DATA_QUAL>0)&&(LAT_CONFIG==1)`— UNVERIFIED assumption).
   257	- Whether the 15-day LC bins align exactly to MJD 57835 grid (inferred from block edges).
   258	- Li et al. verbatim internals (retrieved via summarization, not direct quotation).

exec
/bin/zsh -lc "stat -f '%Sm %z %N' -t '%Y-%m-%dT%H:%M:%S' notes/sn2017egm_regression_target.md PROJECT_BRIEF.md AUDIT_PROTOCOL.md audits/M1b_engine/run1/audit_prompt.txt data/runs/SN2017egm_W2/gate_run2_ts19.9.json" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2026-07-17T11:12:46 22833 notes/sn2017egm_regression_target.md
2026-07-17T12:52:27 21087 PROJECT_BRIEF.md
2026-07-17T12:26:57 2656 AUDIT_PROTOCOL.md
2026-07-31T12:06:07 2202 audits/M1b_engine/run1/audit_prompt.txt
2026-07-31T12:04:52 150 data/runs/SN2017egm_W2/gate_run2_ts19.9.json

exec
/bin/zsh -lc "rg -n \"def build_4fgl_blocks|free_radius|exclude_radius|free=|Prefactor|Normalization\" code/vendor/lat_loc/add_4fgl.py && nl -ba code/vendor/lat_loc/add_4fgl.py | sed -n '1,280p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
9:  * Every field source is FROZEN at catalog values (free="0").  A ~1000 s window
39:    # Prefactor scale = catalog PL_Flux_Density; value=1 so Prefactor*scale = density
42:      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{flux_density:.6e}" value="1.0"/>
43:      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="{gamma:.4f}"/>
44:      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{pivot:.4f}"/>
47:      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra:.4f}"/>
48:      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="{dec:.4f}"/>
62:def build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
63:                       free_radius=0.0, exclude_radius=0.0):
66:    free_radius : norms of sources within this radius (deg) are left free
68:    exclude_radius : drop catalog sources within this radius of the GRB seed
76:        if d < exclude_radius:
87:                                  free_norm=(d <= free_radius)))
93:                      free_radius=0.0, exclude_radius=0.0, title="GRB + 4FGL-DR4"):
99:                                      free_radius=free_radius,
100:                                      exclude_radius=exclude_radius)
120:                                     free_radius=args.free_radius)
     1	"""Inject 4FGL-DR4 catalog sources into a LAT source-model XML.
     2	
     3	Pedagogical, transparent companion to the GRB-localization notebook: instead of
     4	the gtburst/make4FGLxml black box, this reads the 4FGL-DR4 catalog FITS
     5	(gll_psc_v35.fit) directly and writes one frozen PointSource per catalog source
     6	inside the ROI.
     7	
     8	Design choices (correct for a short GRB/transient window):
     9	  * Every field source is FROZEN at catalog values (free="0").  A ~1000 s window
    10	    has no leverage to refit a 14-yr-averaged AGN; freeing them only adds noise.
    11	  * Each source is written as a frozen PowerLaw at its catalog Pivot_Energy with
    12	    PL_Flux_Density and PL_Index.  The catalog provides these for ALL sources
    13	    (even curved ones); for frozen, faint field sources over a short window the
    14	    PL-vs-(LogParabola/PLEC) difference changes predicted counts negligibly and
    15	    never biases the GRB centroid.  Use exact_shapes=True to write the catalog's
    16	    native LogParabola / PLSuperExpCutoff4 forms instead.
    17	  * The GRB + the two diffuse templates come from the caller's base model; this
    18	    function only appends the field sources.
    19	
    20	Typical use:
    21	    add_4fgl_sources(
    22	        catalog_fits="gll_psc_v35.fit",
    23	        ra=41.928, dec=7.727, roi_radius=15.0,
    24	        base_sources=[grb_source_xml, gal_template_xml, iso_template_xml],
    25	        out_xml="model_with_4fgl.xml",
    26	    )
    27	"""
    28	from __future__ import annotations
    29	import numpy as np
    30	from astropy.io import fits
    31	from astropy.table import Table
    32	from astropy.coordinates import SkyCoord
    33	import astropy.units as u
    34	
    35	
    36	def _pl_source(name, ra, dec, pivot, flux_density, gamma, free_norm=False):
    37	    """One frozen (or norm-free) PowerLaw PointSource block."""
    38	    fn = "1" if free_norm else "0"
    39	    # Prefactor scale = catalog PL_Flux_Density; value=1 so Prefactor*scale = density
    40	    return f"""  <source name="{name}" type="PointSource">
    41	    <spectrum type="PowerLaw">
    42	      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{flux_density:.6e}" value="1.0"/>
    43	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="{gamma:.4f}"/>
    44	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{pivot:.4f}"/>
    45	    </spectrum>
    46	    <spatialModel type="SkyDirFunction">
    47	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra:.4f}"/>
    48	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="{dec:.4f}"/>
    49	    </spatialModel>
    50	  </source>"""
    51	
    52	
    53	def select_4fgl(catalog_fits, ra, dec, roi_radius):
    54	    """Return the catalog rows within roi_radius (deg) of (ra, dec)."""
    55	    t = Table.read(catalog_fits, hdu="LAT_Point_Source_Catalog")
    56	    center = SkyCoord(ra * u.deg, dec * u.deg)
    57	    srcs = SkyCoord(t["RAJ2000"], t["DEJ2000"], unit="deg")
    58	    sep = center.separation(srcs).deg
    59	    return t[sep <= roi_radius], sep[sep <= roi_radius]
    60	
    61	
    62	def build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
    63	                       free_radius=0.0, exclude_radius=0.0):
    64	    """Build the XML <source> blocks for all 4FGL sources in the ROI.
    65	
    66	    free_radius : norms of sources within this radius (deg) are left free
    67	                  (default 0 → all frozen, correct for transients).
    68	    exclude_radius : drop catalog sources within this radius of the GRB seed
    69	                  (default 0 → keep all; set ~0.1° to avoid a catalog source
    70	                  sitting on top of the GRB and competing with it).
    71	    """
    72	    sel, sep = select_4fgl(catalog_fits, ra, dec, roi_radius)
    73	    blocks = []
    74	    kept = 0
    75	    for row, d in zip(sel, sep):
    76	        if d < exclude_radius:
    77	            continue
    78	        name = str(row["Source_Name"]).strip()
    79	        # PL_Flux_Density is dN/dE at Pivot_Energy [ph/cm^2/s/MeV]; PL_Index is +Gamma
    80	        flux_density = float(row["PL_Flux_Density"])
    81	        gamma = float(row["PL_Index"])
    82	        pivot = float(row["Pivot_Energy"])
    83	        if not (np.isfinite(flux_density) and flux_density > 0):
    84	            continue
    85	        blocks.append(_pl_source(name, float(row["RAJ2000"]), float(row["DEJ2000"]),
    86	                                  pivot, flux_density, gamma,
    87	                                  free_norm=(d <= free_radius)))
    88	        kept += 1
    89	    return blocks, kept
    90	
    91	
    92	def add_4fgl_sources(catalog_fits, ra, dec, roi_radius, base_sources, out_xml,
    93	                      free_radius=0.0, exclude_radius=0.0, title="GRB + 4FGL-DR4"):
    94	    """Write a full source_library: base_sources + 4FGL field sources.
    95	
    96	    base_sources : list of XML <source>...</source> strings (GRB + diffuse).
    97	    """
    98	    blocks, n4fgl = build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
    99	                                      free_radius=free_radius,
   100	                                      exclude_radius=exclude_radius)
   101	    body = "\n".join(list(base_sources) + blocks)
   102	    xml = f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n'
   103	    with open(out_xml, "w") as f:
   104	        f.write(xml)
   105	    return n4fgl
   106	
   107	
   108	if __name__ == "__main__":
   109	    import argparse, sys
   110	    p = argparse.ArgumentParser()
   111	    p.add_argument("catalog_fits")
   112	    p.add_argument("--ra", type=float, required=True)
   113	    p.add_argument("--dec", type=float, required=True)
   114	    p.add_argument("--roi", type=float, default=15.0)
   115	    p.add_argument("--free-radius", type=float, default=0.0)
   116	    args = p.parse_args()
   117	    sel, sep = select_4fgl(args.catalog_fits, args.ra, args.dec, args.roi)
   118	    print(f"4FGL-DR4 sources within {args.roi}° of ({args.ra}, {args.dec}): {len(sel)}")
   119	    blocks, kept = build_4fgl_blocks(args.catalog_fits, args.ra, args.dec, args.roi,
   120	                                     free_radius=args.free_radius)
   121	    print(f"  written as frozen PowerLaw blocks: {kept}")

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.table import Table; from astropy.coordinates import SkyCoord; import astropy.units as u; t=Table.read(\"../LAT_Localization_Systematics/data/gll_psc_v35.fit\",hdu=\"LAT_Point_Source_Catalog\"); r=t[[str(x).strip()==\"4FGL J1015.0+4926\" for x in t[\"Source_Name\"]]][0]; c=SkyCoord(154.773*u.deg,46.453*u.deg); s=SkyCoord(float(r[\"RAJ2000\"])*u.deg,float(r[\"DEJ2000\"])*u.deg); ks=[\"Source_Name\",\"RAJ2000\",\"DEJ2000\",\"SpectrumType\",\"Pivot_Energy\",\"PL_Flux_Density\",\"PL_Index\",\"LP_Flux_Density\",\"LP_Index\",\"LP_beta\",\"Signif_Avg\"]; [print(k,repr(r[k])) for k in ks if k in r.colnames]; print(\"sep_deg\",c.separation(s).deg)'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 549ms:
Source_Name '4FGL J1015.0+4926 '
RAJ2000 153.768
DEJ2000 49.4336
SpectrumType 'LogParabola      '
Pivot_Energy 1051.6537
PL_Flux_Density 5.870331e-12
PL_Index 1.8498057
LP_Flux_Density 6.1762396e-12
LP_Index 1.7614858
LP_beta 0.044024117
Signif_Avg 177.83748
sep_deg 3.0556035064649767

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.table import Table; from astropy.coordinates import SkyCoord; import astropy.units as u, numpy as np; t=Table.read(\"../LAT_Localization_Systematics/data/gll_psc_v35.fit\",hdu=\"LAT_Point_Source_Catalog\"); c=SkyCoord(154.773*u.deg,46.453*u.deg); s=SkyCoord(t[\"RAJ2000\"],t[\"DEJ2000\"],unit=\"deg\"); m=c.separation(s).deg<=15; q=t[m]; print(\"n\",len(q)); from collections import Counter; print(\"spectra\",Counter(str(x).strip() for x in q[\"SpectrumType\"])); print(\"extended\",[(str(r[\"Source_Name\"]).strip(),str(r[\"Extended_Source_Name\"]).strip()) for r in q if \"Extended_Source_Name\" in q.colnames and str(r[\"Extended_Source_Name\"]).strip()])'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 491ms:
n 120
spectra Counter({'PowerLaw': 75, 'LogParabola': 44, 'PLSuperExpCutoff': 1})
extended []

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'import xml.etree.ElementTree as E; p=\"data/runs/SN2017egm_W2/model.xml\"; root=E.parse(p).getroot(); free=[]; print(\"sources\",len(root.findall(\"source\"))); [(free.append((s.get(\"name\"),par.get(\"name\"),par.get(\"value\"),par.get(\"scale\"),s.find(\"spectrum\").get(\"type\"))) if par.get(\"free\")==\"1\" else None) for s in root.findall(\"source\") for par in s.findall(\"./spectrum/parameter\")]; print(\"free\",free); [print(s.get(\"name\"),[(p.get(\"name\"),p.get(\"free\"),p.get(\"value\"),p.get(\"scale\")) for p in s.findall(\"./spectrum/parameter\")],s.find(\"spectrum\").get(\"type\")) for s in root.findall(\"source\") if s.get(\"name\") in [\"SN2017egm\",\"GalDiffuse\",\"IsoDiffuse\",\"4FGL J1015.0+4926\"]]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
sources 123
free [('SN2017egm', 'Prefactor', '1.0', '1e-12', 'PowerLaw'), ('IsoDiffuse', 'Normalization', '1.0', '1.0', 'FileFunction'), ('4FGL J1015.0+4926', 'Prefactor', '1.0', '5.870331e-12', 'PowerLaw')]
SN2017egm [('Prefactor', '1', '1.0', '1e-12'), ('Index', '0', '-2.0', '1.0'), ('Scale', '0', '1000.0', '1.0')] PowerLaw
GalDiffuse [('Prefactor', '0', '0.89', '1.0'), ('Index', '0', '0.0', '1.0'), ('Scale', '0', '100', '1.0')] PowerLaw
IsoDiffuse [('Normalization', '1', '1.0', '1.0')] FileFunction
4FGL J1015.0+4926 [('Prefactor', '1', '1.0', '5.870331e-12'), ('Index', '0', '1.8498', '-1.0'), ('Scale', '0', '1051.6537', '1.0')] PowerLaw

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.table import Table; from astropy.coordinates import SkyCoord; import astropy.units as u; t=Table.read(\"../LAT_Localization_Systematics/data/gll_psc_v35.fit\",hdu=\"LAT_Point_Source_Catalog\"); c=SkyCoord(154.773*u.deg,46.453*u.deg); s=SkyCoord(t[\"RAJ2000\"],t[\"DEJ2000\"],unit=\"deg\"); d=c.separation(s).deg; i=d.argmin(); print(str(t[i][\"Source_Name\"]).strip(),float(d[i]))'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 491ms:
4FGL J1008.1+4706 1.9866222143173218

exec
/bin/zsh -lc 'shasum -a 256 data/runs/GRB090902B_fresh/ft2.fits data/fetch/GRB090902B_fresh/ft2.fits data/runs/GRB090902B_fresh/selected.fits data/runs/GRB090902B_fresh/ft1.fits data/runs/GRB090902B_fresh/gtmktime.fits data/runs/EMPTYFIELD/ft2.fits data/fetch/EMPTYFIELD_day/ft2.fits data/runs/EMPTYFIELD/selected.fits data/runs/EMPTYFIELD/ft1.fits data/runs/EMPTYFIELD/gtmktime.fits data/runs/SN2017egm_W2/ft2.fits data/fetch/SN2017egm_W2/ft2.fits' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 225ms:
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/runs/SN2017egm_W2/ft2.fits
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.io import fits; ps=[\"data/fetch/GRB090902B_fresh/ph_0000.fits\",\"data/runs/GRB090902B_fresh/selected.fits\",\"data/runs/GRB090902B_fresh/gtmktime.fits\",\"data/runs/GRB090902B_fresh/diffrsp.fits\",\"data/fetch/SN2017egm_W2/ph_0000.fits\",\"data/runs/SN2017egm_W2/selected.fits\",\"data/runs/SN2017egm_W2/gtmktime.fits\",\"data/fetch/EMPTYFIELD_day/ph_0000.fits\",\"data/runs/EMPTYFIELD/gtmktime.fits\",\"data/runs/EMPTYFIELD_inj/sim_events_0000.fits\",\"data/runs/EMPTYFIELD_inj/gtmktime.fits\"]; ks=[\"NAXIS2\",\"TSTART\",\"TSTOP\",\"DATE-OBS\",\"DATE-END\",\"PASS_VER\",\"IRF_VERSION\",\"EVCLASS\",\"EVTYPE\",\"DSVAL1\",\"DSVAL2\",\"DSVAL3\",\"DSVAL4\",\"DSVAL5\",\"DSTYP1\",\"DSTYP2\",\"DSTYP3\",\"DSTYP4\",\"DSTYP5\"]; [(print(\"\\n\",p),print({k:fits.getheader(p,\"EVENTS\").get(k) for k in ks if fits.getheader(p,\"EVENTS\").get(k) is not None}),print(\"cols\",fits.getdata(p,\"EVENTS\").columns.names)) for p in ps]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 964ms:

 data/fetch/GRB090902B_fresh/ph_0000.fits
{'NAXIS2': 369, 'TSTART': 273582010.32, 'TSTOP': 273583310.32, 'DATE-OBS': '2009-09-02T11:00:08.3200', 'DATE-END': '2009-09-02T11:21:48.3200', 'PASS_VER': 'P8R3', 'DSVAL1': 'TABLE', 'DSVAL2': '1:1', 'DSVAL3': 'circle(264.95000000,27.33000000,12.00000000)', 'DSVAL4': '273582010.320000:273583310.320000', 'DSVAL5': '100.000000:100000.000000', 'DSTYP1': 'TIME', 'DSTYP2': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP3': 'POS(RA,DEC)', 'DSTYP4': 'TIME', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/GRB090902B_fresh/selected.fits
{'NAXIS2': 365, 'TSTART': 273582010.32, 'TSTOP': 273583310.32, 'DATE-OBS': '2009-09-02T11:00:08.3200', 'DATE-END': '2009-09-02T11:21:48.3200', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(264.95,27.33,12)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/GRB090902B_fresh/gtmktime.fits
{'NAXIS2': 360, 'TSTART': 273582010.32, 'TSTOP': 273583310.32, 'DATE-OBS': '2009-09-02T11:00:08.3200', 'DATE-END': '2009-09-02T11:21:48.3200', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(264.95,27.33,12)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/GRB090902B_fresh/diffrsp.fits
{'NAXIS2': 360, 'TSTART': 273582010.32, 'TSTOP': 273583310.32, 'DATE-OBS': '2009-09-02T11:00:08.3200', 'DATE-END': '2009-09-02T11:21:48.3200', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(264.95,27.33,12)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/fetch/SN2017egm_W2/ph_0000.fits
{'NAXIS2': 784216, 'TSTART': 520905600.0, 'TSTOP': 530582400.0, 'DATE-OBS': '2017-07-04T23:59:55.9999', 'DATE-END': '2017-10-24T23:59:55.9999', 'PASS_VER': 'P8R3', 'DSVAL1': 'TABLE', 'DSVAL2': '1:1', 'DSVAL3': 'circle(154.77300000,46.45300000,15.00000000)', 'DSVAL4': '520905600.000000:530582400.000000', 'DSVAL5': '100.000000:100000.000000', 'DSTYP1': 'TIME', 'DSTYP2': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP3': 'POS(RA,DEC)', 'DSTYP4': 'TIME', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/SN2017egm_W2/selected.fits
{'NAXIS2': 42089, 'TSTART': 520905600.0, 'TSTOP': 530582400.0, 'DATE-OBS': '2017-07-04T23:59:54.9999', 'DATE-END': '2017-10-24T23:59:54.9999', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(154.773,46.453,15)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/SN2017egm_W2/gtmktime.fits
{'NAXIS2': 42039, 'TSTART': 520905600.0, 'TSTOP': 530582400.0, 'DATE-OBS': '2017-07-04T23:59:54.9999', 'DATE-END': '2017-10-24T23:59:54.9999', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(154.773,46.453,15)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/fetch/EMPTYFIELD_day/ph_0000.fits
{'NAXIS2': 301, 'TSTART': 454809600.0, 'TSTOP': 454896000.0, 'DATE-OBS': '2015-05-31T23:59:57.0000', 'DATE-END': '2015-06-01T23:59:57.0000', 'PASS_VER': 'P8R3', 'DSVAL1': 'TABLE', 'DSVAL2': '1:1', 'DSVAL3': 'circle(150.00000000,55.00000000,12.00000000)', 'DSVAL4': '454809600.000000:454896000.000000', 'DSVAL5': '100.000000:100000.000000', 'DSTYP1': 'TIME', 'DSTYP2': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP3': 'POS(RA,DEC)', 'DSTYP4': 'TIME', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/EMPTYFIELD/gtmktime.fits
{'NAXIS2': 14, 'TSTART': 454814716.6, 'TSTOP': 454816016.6, 'DATE-OBS': '2015-06-01T01:25:13.6000', 'DATE-END': '2015-06-01T01:46:53.6000', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(150,55,12)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/EMPTYFIELD_inj/sim_events_0000.fits
{'NAXIS2': 10, 'TSTART': 454814716.6, 'TSTOP': 454816016.6, 'DATE-OBS': '2015-06-01T01:25:13.6000', 'DATE-END': '2015-06-01T01:46:53.6000', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1000000', 'DSVAL2': '1:1', 'DSVAL3': 'TABLE', 'DSTYP1': 'ENERGY', 'DSTYP2': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP3': 'TIME'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4', 'MC_SRC_ID', 'MCENERGY']

 data/runs/EMPTYFIELD_inj/gtmktime.fits
{'NAXIS2': 24, 'TSTART': 454814716.6, 'TSTOP': 454816016.6, 'DATE-OBS': '2015-06-01T01:25:13.6000', 'DATE-END': '2015-06-01T01:46:53.6000', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(150,55,12)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.io import fits; from astropy.coordinates import SkyCoord; import astropy.units as u, numpy as np; p=\"data/runs/EMPTYFIELD_inj/sim_events_0000.fits\"; e=fits.getdata(p,\"EVENTS\"); g=fits.getdata(\"data/runs/EMPTYFIELD/gtmktime.fits\",\"GTI\"); sep=SkyCoord(e[\"RA\"]*u.deg,e[\"DEC\"]*u.deg).separation(SkyCoord(150*u.deg,55*u.deg)).deg; ing=np.array([any((t>=x[\"START\"]) and (t<=x[\"STOP\"]) for x in g) for t in e[\"TIME\"]]); print(\"n\",len(e),\"E\",e[\"ENERGY\"].min(),e[\"ENERGY\"].max(),\"sep\",sep.min(),sep.max(),\"zen\",e[\"ZENITH_ANGLE\"].min(),e[\"ZENITH_ANGLE\"].max(),\"theta\",e[\"THETA\"].min(),e[\"THETA\"].max()); print(\"event_class\",e[\"EVENT_CLASS\"]); print(\"event_type\",e[\"EVENT_TYPE\"]); print(\"in_real_GTI\",ing,\"n\",ing.sum()); print(\"times\",e[\"TIME\"]); print(\"gti\",[(float(x[\"START\"]),float(x[\"STOP\"])) for x in g])'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 442ms:
n 10 E 91.27074 3602.4382 sep 0.059597798 10.876759 zen 24.009634 45.084255 theta 18.836594 32.40628
event_class [[False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]]
event_type [[False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False False  True]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False False  True]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]]
in_real_GTI [ True  True  True  True  True  True  True  True  True  True] n 10
times [4.54815468e+08 4.54815482e+08 4.54815533e+08 4.54815571e+08
 4.54815630e+08 4.54815678e+08 4.54815694e+08 4.54815785e+08
 4.54815945e+08 4.54815996e+08]
gti [(454814716.6, 454816016.6)]

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.io import fits; from astropy.coordinates import SkyCoord; import astropy.units as u; e=fits.getdata(\"data/runs/EMPTYFIELD_inj/sim_events_0000.fits\",\"EVENTS\"); sep=SkyCoord(e[\"RA\"]*u.deg,e[\"DEC\"]*u.deg).separation(SkyCoord(150*u.deg,55*u.deg)).deg; [print(i,float(e[\"TIME\"][i]),float(e[\"ENERGY\"][i]),float(sep[i]),float(e[\"ZENITH_ANGLE\"][i])) for i in range(len(e))]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 432ms:
0 454815468.14019066 107.18997192382812 1.7713643312454224 31.397174835205078
1 454815481.64317876 879.3428344726562 0.4345898926258087 29.64060401916504
2 454815533.0119852 91.27073669433594 4.667472839355469 26.36687469482422
3 454815571.16171324 124.2811050415039 10.876758575439453 24.009634017944336
4 454815630.146999 114.79512786865234 1.584482192993164 32.69705581665039
5 454815677.9509813 3602.438232421875 0.05959779769182205 32.98468017578125
6 454815694.0143269 185.3536376953125 1.4641796350479126 34.22673034667969
7 454815785.1919958 130.00216674804688 2.126215934753418 35.07626724243164
8 454815945.2070414 255.42913818359375 2.9082577228546143 39.6611442565918
9 454815996.16074574 153.38232421875 0.8876938223838806 45.08425521850586

exec
/bin/zsh -lc 'nl -ba data/runs/EMPTYFIELD_inj/sim_model.xml && xxd -g 1 data/runs/EMPTYFIELD_inj/srclist.txt && shasum -a 256 data/runs/EMPTYFIELD_inj/sim_events_0000.fits data/runs/EMPTYFIELD_inj/gtmktime.fits data/runs/EMPTYFIELD_inj/diffrsp.fits data/runs/EMPTYFIELD_inj/expmap.fits data/runs/EMPTYFIELD_inj/ltcube.fits' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	<source_library title="injection">
     2	  <source name="INJECTED" flux="0.023400014603798074">
     3	    <spectrum escale="MeV">
     4	      <particle name="gamma">
     5	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
     6	      </particle>
     7	      <celestial_dir ra="150.0" dec="55.0"/>
     8	    </spectrum>
     9	  </source>
    10	</source_library>
00000000: 49 4e 4a 45 43 54 45 44 0a                       INJECTED.
36178f86d1203e62b61b310e48ec74c864a433f9731444023790888d9be36488  data/runs/EMPTYFIELD_inj/sim_events_0000.fits
5f3ef0639f621d0d0db12e1b655f281e92f06535a8127495e387f9e4a081d6f5  data/runs/EMPTYFIELD_inj/gtmktime.fits
76b38075f6fb2421143e28ab5cb9176c8bd349e1480595df3d6699eb230383b4  data/runs/EMPTYFIELD_inj/diffrsp.fits
bb2ea330571cd9b243cfc7508a52f40f1e5d07389b347966a29d241df04fb4f1  data/runs/EMPTYFIELD_inj/expmap.fits
a8d138bc27561a637d4ed2a72240fe9917844a318d3b157963c10d6bb0218d87  data/runs/EMPTYFIELD_inj/ltcube.fits

exec
/bin/zsh -lc "rg -n \"170587117705494629|matched_keys|fink-lsst|t0_mjd|midpointMjdTai|connector\" data audits engine notes --glob '"'!*.fits'"' --glob '"'!codex_findings.md'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
notes/archive/PROJECT_BRIEF_v1.md:16:- **Alert packet** carries: diaSource position (ra/dec + errors), band, midpointMjdTai, psfFlux, the **previous 12 months of diaSource+forced photometry** (lightcurve ships in-packet), and cutouts (dmtn-092.lsst.io).
engine/connector.py:1:"""rubinlat connector — THIN broker clients (Layer 1).
engine/connector.py:61:    t0_mjd: float          # discovery / first-detection epoch
engine/connector.py:69:        return (self.t0_mjd - MET_EPOCH_MJD) * 86400.0
engine/connector.py:106:    t0_mjd, _, epoch_key = epochs[0]
engine/connector.py:116:        name=name, ra=float(ra), dec=float(dec), t0_mjd=t0_mjd,
engine/connector.py:118:        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
engine/connector.py:149:    t = _parse_rows(r.json(), str(object_id), "fink-lsst")
engine/connector.py:181:        t0_mjd=float(o["firstmjd"]),
engine/connector.py:204:        t0_mjd=float(o["objectData"]["jdmin"]) - 2400000.5,
engine/connector.py:208:BROKERS = {"fink-lsst": from_fink_lsst, "fink-ztf": from_fink_ztf,
engine/connector.py:218:             else ["fink-lsst"])
engine/rubinlat_run.py:54:        from connector import resolve
engine/rubinlat_run.py:63:        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
engine/rubinlat_run.py:64:              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
engine/rubinlat_run.py:69:        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
audits/M1a_contracts/run2/KNOWN_LIMITS.md:17:   diaSource.avsc, the eligibility trio (ra/dec/midpointMjdTai) is schema-REQUIRED
data/runs/_replay_AT2026qhy/replay.log:1:[connector] fink-lsst: DIA170587117705494629 ('') ra=63.1101 dec=-46.5667 t0_mjd=61217.422 -> channel=sn
data/runs/_replay_AT2026qhy/replay.log:6:time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/selected.fits ra=63.1100610862 dec=-46.5667351866 rad=15.0 tmin=804161276.2010247 tmax=807167094.1418188 emin=100.0 emax=100000.0 zmin=0.0 zmax=100.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:11:time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=no evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:15:time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=100.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:16:Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits
data/runs/_replay_AT2026qhy/replay.log:21:time -p gtbin evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/gtmktime.fits scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits algorithm="CCUBE" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 denergy=0.0 ebinfile=NONE tbinalg="LIN" tstart=0.0 tstop=0.0 dtime=0.0 tbinfile=NONE snratio=0.0 lcemin=0.0 lcemax=0.0 nxpix=200 nypix=200 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 rafield="RA" decfield="DEC" proj="STG" hpx_ordering_scheme="RING" hpx_order=3 hpx_ebin=yes hpx_region="" evtable="EVENTS" sctable="SC_DATA" efield="ENERGY" tfield="TIME" chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:26:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:32:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:141:Generating SourceMap for DIA170587117705494629 25....................!
data/runs/_replay_AT2026qhy/replay.log:154:[report] /Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/rubinlat_report/report.md
data/runs/DIA170587117705494629_sn_804161276_807167094/prep_meta.json:5:  "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094",
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:2:  "name": "DIA170587117705494629_sn_804161276_807167094",
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:6:    "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_0000.fits"
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:8:  "ft2": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ft2.fits",
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:10:  "dest": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094"
data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_list.txt:1:/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_0000.fits
audits/M1b_engine/run1/make_manifest.sh:65:echo "\$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay"
audits/M1b_engine/run1/audit_prompt.txt:9:     engine/connector.py, engine/rubinlat_run.py, engine/regress_*.py
audits/M1b_engine/run1/audit_prompt.txt:26:  (4) the connector's tolerant schema parsing and the latency-floor logic in
audits/M1b_engine/run1/MANIFEST.md:19:aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
audits/M1b_engine/run1/MANIFEST.md:70:$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay
data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml:2:<source_library title="DIA170587117705494629 + 4FGL-DR4">
data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml:3:  <source name="DIA170587117705494629" type="PointSource">
audits/M1b_engine/run1/SPEC.md:28:- `engine/connector.py` — THIN broker clients (Fink/LSST primary — live
audits/M1b_engine/run1/KNOWN_LIMITS.md:53:   connector, never a broker). No Kafka. Exercised live against Fink/LSST
audits/M1b_engine/run1/KNOWN_LIMITS.md:54:   (object 170587117705494629, 18 alerts); Fink/ZTF + ALeRCE paths coded but
audits/M1b_engine/run1/KNOWN_LIMITS.md:65:    2026-07-21 scope correction ("connector to the brokers, not a broker of
audits/M1b_engine/run1/KNOWN_LIMITS.md:80:    evidence beyond the §9 fixtures: diaObject 170587117705494629
audits/M1b_engine/run1/KNOWN_LIMITS.md:84:    connector → fetch → prep → search → report chain on current sky.
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:2:  "name": "170587117705494629_sn_804161276_807166430",
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:6:    "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430/ph_0000.fits"
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:8:  "ft2": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430/ft2.fits",
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:10:  "dest": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430"
data/fetch/170587117705494629_sn_804161276_807166430/ph_list.txt:1:/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430/ph_0000.fits

exec
/bin/zsh -lc 'jq . data/fetch/GRB090902B_fresh/fetch_manifest.json data/fetch/SN2017egm_W2/fetch_manifest.json data/fetch/EMPTYFIELD_day/fetch_manifest.json && nl -ba data/fetch/GRB090902B_fresh/ph_list.txt data/fetch/SN2017egm_W2/ph_list.txt data/fetch/EMPTYFIELD_day/ph_list.txt' in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
{
  "name": "GRB090902B_fresh",
  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731124022F357373F21",
  "status": "ok",
  "ph_files": [
    "data/fetch/GRB090902B_fresh/ph_0000.fits"
  ],
  "ft2": "data/fetch/GRB090902B_fresh/ft2.fits",
  "n_ph_chunks": 1,
  "dest": "data/fetch/GRB090902B_fresh"
}
{
  "name": "SN2017egm_W2",
  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731124021F357373F45",
  "status": "ok",
  "ph_files": [
    "data/fetch/SN2017egm_W2/ph_0000.fits"
  ],
  "ft2": "data/fetch/SN2017egm_W2/ft2.fits",
  "n_ph_chunks": 1,
  "dest": "data/fetch/SN2017egm_W2"
}
{
  "name": "EMPTYFIELD_day",
  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731130744F357373F96",
  "status": "ok",
  "ph_files": [
    "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ph_0000.fits"
  ],
  "ft2": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ft2.fits",
  "n_ph_chunks": 1,
  "dest": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day"
}
usage: nl [-p] [-b type] [-d delim] [-f type] [-h type] [-i incr] [-l num]
          [-n format] [-s sep] [-v startnum] [-w width] [file]

exec
/bin/zsh -lc "for f in data/fetch/GRB090902B_fresh/ph_list.txt data/fetch/SN2017egm_W2/ph_list.txt data/fetch/EMPTYFIELD_day/ph_list.txt; do awk '{print FILENAME \":\" NR \":\" "'$0}'"' \""'$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
data/fetch/GRB090902B_fresh/ph_list.txt:1:data/fetch/GRB090902B_fresh/ph_0000.fits
data/fetch/SN2017egm_W2/ph_list.txt:1:data/fetch/SN2017egm_W2/ph_0000.fits
data/fetch/EMPTYFIELD_day/ph_list.txt:1:/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ph_0000.fits

exec
/bin/zsh -lc 'rg -n "''^## VERDICT|''^## Findings|'"\\[severity:|"'^### |critical|major|minor" audits/M1b_engine/run1/codex_findings.md | sed -n '"'1,240p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
45:  For each finding: [severity: critical/major/minor] [file:line] problem,

exec
/bin/zsh -lc "sed -n '1,180p' audits/M1b_engine/run1/codex_findings.md && tail -n 220 audits/M1b_engine/run1/codex_findings.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
Reading additional input from stdin...
OpenAI Codex v0.144.1
--------
workdir: /Users/salim/Desktop/Projects/RubinLAT
model: gpt-5.6-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: ultra
reasoning summaries: none
session id: 019fb932-a922-77b0-b477-dcecedb3447a
--------
user
READ-ONLY AUDIT of milestone M1b (archival engine) for the RubinLAT project.
Work from the repository root. Do NOT modify any files.

Read, in this order:
  1. audits/M1b_engine/run1/SPEC.md          (milestone definition + audit question)
  2. audits/M1b_engine/run1/KNOWN_LIMITS.md  (documented deviations — judge them)
  3. audits/M1b_engine/run1/MANIFEST.md      (hashes, rerun commands, artifact paths)
  4. The engine sources: engine/fetch.py, engine/prep.py, engine/rubinlat_search.py,
     engine/connector.py, engine/rubinlat_run.py, engine/regress_*.py
  5. The gate artifacts listed in MANIFEST.md (gate.json files, reports, logs)

Answer the SPEC's audit question. Specifically verify:
  (1) each gate.json is the genuine product of its stated rerun command on the
      pinned inputs (spot-check hashes from MANIFEST.md);
  (2) the gate implementations enforce the §9 criteria faithfully — no
      threshold softening beyond what KNOWN_LIMITS discloses; scrutinize
      KNOWN_LIMITS #2 (TS convention + configuration iteration) especially:
      is the 2-dof TS convention and the paper-recipe rebuild scientifically
      legitimate, or does it constitute gate-shopping?
  (3) the physics of each chain (GRB unbinned: gtselect/gtmktime/ltcube/
      diffrsp/expmap consistency, zmax vs roicut logic, IRF match; SN binned:
      ccube/bexpmap geometry, edisp consistency across expcube2/srcmaps/
      BinnedConfig, diffuse handling, frozen-Gal justification; TS-map
      refinement: null-model convention, Delta-TS radii; injection: gtobssim
      flux units m^-2 vs cm^-2, event superposition validity, seed handling);
  (4) the connector's tolerant schema parsing and the latency-floor logic in
      rubinlat_run.py.

Output format (markdown):
  ## VERDICT: PASS | FAIL
  ## Findings
  For each finding: [severity: critical/major/minor] [file:line] problem,
  evidence, and the minimal fix. A finding backed by a misreading of the code
  is worse than no finding — verify line numbers and quoted code before
  reporting. If a criterion is met, say so explicitly with the artifact that
  proves it.
  ## Criterion-by-criterion table
  §9 criterion | met? | evidence artifact

MANIFEST_SHA256=0ecbb979238ffa64f770ec39dd42f388852f5c42a8cab868ee00cd5c57abb4de
codex
I’ll perform this as a strict read-only audit and preserve the requested reading order. I’ll first authenticate the manifest, extract the exact gate criteria and rerun claims, then review code and artifacts with independent cross-checks for the GRB, SN/TS-map/injection, and connector/latency paths.
  → Read SPEC.md, KNOWN_LIMITS.md, and MANIFEST.md in the required order; verify manifest hash
  • Inspect all engine sources and map each §9 criterion to implementation
  • Inspect and authenticate gate artifacts, reports, and logs; reproduce or independently validate rerun results
  • Assess scientific legitimacy and gate-shopping risk, then produce line-verified findings and criterion table
exec
/bin/zsh -lc "sed -n '1,260p' audits/M1b_engine/run1/SPEC.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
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

exec
/bin/zsh -lc "sed -n '1,320p' audits/M1b_engine/run1/KNOWN_LIMITS.md" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
# M1b — KNOWN LIMITS (audit run 1)

Deviations and simplifications we already know about. Each is either accepted
for M1b scope (say why) or deferred (say to where).

1. **SN channel is a single-component binned pipeline**, not the paper's
   PSF-type summed likelihood (that upgrade is an M-later engineering item).
   Otherwise the final configuration replicates the reference W2 recipe
   (A&A 709 A229 Sect. 3.3 / Li et al. single-component): zmax=100 for the
   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
   BinnedConfig), Gal diffuse norm FROZEN at the paper's 20-month value 0.89,
   iso free, 4FGL J1015.0+4926 norm free, other field sources frozen.
   Gate widened to TS ∈ [20,40] per the documented single-component tolerance
   in `notes/sn2017egm_regression_target.md`; cross-study spread is large
   (33 paper / 23.8 Li / 10.1 Acharyya).

2. **Configuration iteration history (full disclosure).** Run 1: zmax=90,
   no edisp, Gal free, frozen-Γ 1-dof TS → 18.6 FAIL. Run 2: same products,
   TS convention corrected to 2-dof Γ-free (matching how the paper quotes
   TS=33: "two degrees of freedom") → 19.9 FAIL, Γ=2.33 (in the paper band
   2.17±0.23). Run 3: full rebuild on the paper-exact recipe above (each
   change moves TOWARD the documented reference configuration, none is a
   threshold change) → result in `gate.json`. Preserved logs:
   `regress_run2_ts19.9.log`, `gate_run2_ts19.9.json` (run-1 log was
   overwritten before preservation started; its gate value 18.6 is quoted
   here and in the session transcript).

3. **Γ gate bound**: PROJECT_BRIEF §9 says Γ ∈ [1.7,2.6]; the notes file's
   derived table says [1.7,2.7]. The stricter §9 bound is enforced.

4. **Injection methodology** (`regress_emptyfield.py`): gtobssim simulates
   ONLY the injected source (no diffuse simulation); its photons are
   superposed on the REAL empty-field events (real background), gtdiffrsp
   recomputed on the merged file, standard chain re-run. Sim-absent FT1
   columns are zero-filled (only TIME/RA/DEC/ENERGY & co. matter to the
   unbinned likelihood chain). Fluxes: gtobssim `flux` attribute is in
   m⁻² s⁻¹ (converted from the cm⁻² s⁻¹ UL by 1e4).

5. **σ_sys region is GRB-domain only** — by design (the calibration is for
   short-window GRB localizations; the paper-review scope finding). The SN
   channel never applies it.

6. **gtmktime filter for the SN chain** is the standard
   `(DATA_QUAL>0)&&(LAT_CONFIG==1)` — the reference paper does not state its
   filter (flagged UNVERIFIED in the notes file).

7. **Fetch caching is name-keyed, not content-addressed.** `fetch_manifest.json`
   marks completeness; the M1a mirror's content-addressing is parked with the
   rest of `code/`. Input pinning for THIS audit is via MANIFEST.md SHA256s of
   the actual downloaded FT1/FT2 files.

8. **Connector is REST replay only** (scope correction 2026-07-21: thin
   connector, never a broker). No Kafka. Exercised live against Fink/LSST
   (object 170587117705494629, 18 alerts); Fink/ZTF + ALeRCE paths coded but
   not exercised in this bundle; Lasair needs a user token (stub raises with
   instructions). LSST `/api/v1/sources` rows carry no classification column,
   so channel comes from the tag search or CLI override; the schema-evolving
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

 data/runs/EMPTYFIELD_inj/sim_events_0000.fits
{'NAXIS2': 10, 'TSTART': 454814716.6, 'TSTOP': 454816016.6, 'DATE-OBS': '2015-06-01T01:25:13.6000', 'DATE-END': '2015-06-01T01:46:53.6000', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1000000', 'DSVAL2': '1:1', 'DSVAL3': 'TABLE', 'DSTYP1': 'ENERGY', 'DSTYP2': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP3': 'TIME'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4', 'MC_SRC_ID', 'MCENERGY']

 data/runs/EMPTYFIELD_inj/gtmktime.fits
{'NAXIS2': 24, 'TSTART': 454814716.6, 'TSTOP': 454816016.6, 'DATE-OBS': '2015-06-01T01:25:13.6000', 'DATE-END': '2015-06-01T01:46:53.6000', 'PASS_VER': 'P8R3', 'DSVAL1': '1:1', 'DSVAL2': 'CIRCLE(150,55,12)', 'DSVAL3': 'TABLE', 'DSVAL4': '1:1', 'DSVAL5': '100:100000', 'DSTYP1': 'BIT_MASK(EVENT_CLASS,128,P8R3)', 'DSTYP2': 'POS(RA,DEC)', 'DSTYP3': 'TIME', 'DSTYP4': 'BIT_MASK(EVENT_TYPE,3,P8R3)', 'DSTYP5': 'ENERGY'}
cols ['ENERGY', 'RA', 'DEC', 'L', 'B', 'THETA', 'PHI', 'ZENITH_ANGLE', 'EARTH_AZIMUTH_ANGLE', 'TIME', 'EVENT_ID', 'RUN_ID', 'RECON_VERSION', 'CALIB_VERSION', 'EVENT_CLASS', 'EVENT_TYPE', 'CONVERSION_TYPE', 'LIVETIME', 'DIFRSP0', 'DIFRSP1', 'DIFRSP2', 'DIFRSP3', 'DIFRSP4']

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.io import fits; from astropy.coordinates import SkyCoord; import astropy.units as u, numpy as np; p=\"data/runs/EMPTYFIELD_inj/sim_events_0000.fits\"; e=fits.getdata(p,\"EVENTS\"); g=fits.getdata(\"data/runs/EMPTYFIELD/gtmktime.fits\",\"GTI\"); sep=SkyCoord(e[\"RA\"]*u.deg,e[\"DEC\"]*u.deg).separation(SkyCoord(150*u.deg,55*u.deg)).deg; ing=np.array([any((t>=x[\"START\"]) and (t<=x[\"STOP\"]) for x in g) for t in e[\"TIME\"]]); print(\"n\",len(e),\"E\",e[\"ENERGY\"].min(),e[\"ENERGY\"].max(),\"sep\",sep.min(),sep.max(),\"zen\",e[\"ZENITH_ANGLE\"].min(),e[\"ZENITH_ANGLE\"].max(),\"theta\",e[\"THETA\"].min(),e[\"THETA\"].max()); print(\"event_class\",e[\"EVENT_CLASS\"]); print(\"event_type\",e[\"EVENT_TYPE\"]); print(\"in_real_GTI\",ing,\"n\",ing.sum()); print(\"times\",e[\"TIME\"]); print(\"gti\",[(float(x[\"START\"]),float(x[\"STOP\"])) for x in g])'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 442ms:
n 10 E 91.27074 3602.4382 sep 0.059597798 10.876759 zen 24.009634 45.084255 theta 18.836594 32.40628
event_class [[False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
   True False False False False False False False]]
event_type [[False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False False  True]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False False  True]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]
 [False False False False False False False False False False False False
  False False False False False False False False False False False False
  False False False False False False  True False]]
in_real_GTI [ True  True  True  True  True  True  True  True  True  True] n 10
times [4.54815468e+08 4.54815482e+08 4.54815533e+08 4.54815571e+08
 4.54815630e+08 4.54815678e+08 4.54815694e+08 4.54815785e+08
 4.54815945e+08 4.54815996e+08]
gti [(454814716.6, 454816016.6)]

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.io import fits; from astropy.coordinates import SkyCoord; import astropy.units as u; e=fits.getdata(\"data/runs/EMPTYFIELD_inj/sim_events_0000.fits\",\"EVENTS\"); sep=SkyCoord(e[\"RA\"]*u.deg,e[\"DEC\"]*u.deg).separation(SkyCoord(150*u.deg,55*u.deg)).deg; [print(i,float(e[\"TIME\"][i]),float(e[\"ENERGY\"][i]),float(sep[i]),float(e[\"ZENITH_ANGLE\"][i])) for i in range(len(e))]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 432ms:
0 454815468.14019066 107.18997192382812 1.7713643312454224 31.397174835205078
1 454815481.64317876 879.3428344726562 0.4345898926258087 29.64060401916504
2 454815533.0119852 91.27073669433594 4.667472839355469 26.36687469482422
3 454815571.16171324 124.2811050415039 10.876758575439453 24.009634017944336
4 454815630.146999 114.79512786865234 1.584482192993164 32.69705581665039
5 454815677.9509813 3602.438232421875 0.05959779769182205 32.98468017578125
6 454815694.0143269 185.3536376953125 1.4641796350479126 34.22673034667969
7 454815785.1919958 130.00216674804688 2.126215934753418 35.07626724243164
8 454815945.2070414 255.42913818359375 2.9082577228546143 39.6611442565918
9 454815996.16074574 153.38232421875 0.8876938223838806 45.08425521850586

exec
/bin/zsh -lc 'nl -ba data/runs/EMPTYFIELD_inj/sim_model.xml && xxd -g 1 data/runs/EMPTYFIELD_inj/srclist.txt && shasum -a 256 data/runs/EMPTYFIELD_inj/sim_events_0000.fits data/runs/EMPTYFIELD_inj/gtmktime.fits data/runs/EMPTYFIELD_inj/diffrsp.fits data/runs/EMPTYFIELD_inj/expmap.fits data/runs/EMPTYFIELD_inj/ltcube.fits' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	<source_library title="injection">
     2	  <source name="INJECTED" flux="0.023400014603798074">
     3	    <spectrum escale="MeV">
     4	      <particle name="gamma">
     5	        <power_law emin="100.0" emax="100000.0" gamma="2.0"/>
     6	      </particle>
     7	      <celestial_dir ra="150.0" dec="55.0"/>
     8	    </spectrum>
     9	  </source>
    10	</source_library>
00000000: 49 4e 4a 45 43 54 45 44 0a                       INJECTED.
36178f86d1203e62b61b310e48ec74c864a433f9731444023790888d9be36488  data/runs/EMPTYFIELD_inj/sim_events_0000.fits
5f3ef0639f621d0d0db12e1b655f281e92f06535a8127495e387f9e4a081d6f5  data/runs/EMPTYFIELD_inj/gtmktime.fits
76b38075f6fb2421143e28ab5cb9176c8bd349e1480595df3d6699eb230383b4  data/runs/EMPTYFIELD_inj/diffrsp.fits
bb2ea330571cd9b243cfc7508a52f40f1e5d07389b347966a29d241df04fb4f1  data/runs/EMPTYFIELD_inj/expmap.fits
a8d138bc27561a637d4ed2a72240fe9917844a318d3b157963c10d6bb0218d87  data/runs/EMPTYFIELD_inj/ltcube.fits

exec
/bin/zsh -lc "rg -n \"170587117705494629|matched_keys|fink-lsst|t0_mjd|midpointMjdTai|connector\" data audits engine notes --glob '"'!*.fits'"' --glob '"'!codex_findings.md'"'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
notes/archive/PROJECT_BRIEF_v1.md:16:- **Alert packet** carries: diaSource position (ra/dec + errors), band, midpointMjdTai, psfFlux, the **previous 12 months of diaSource+forced photometry** (lightcurve ships in-packet), and cutouts (dmtn-092.lsst.io).
engine/connector.py:1:"""rubinlat connector — THIN broker clients (Layer 1).
engine/connector.py:61:    t0_mjd: float          # discovery / first-detection epoch
engine/connector.py:69:        return (self.t0_mjd - MET_EPOCH_MJD) * 86400.0
engine/connector.py:106:    t0_mjd, _, epoch_key = epochs[0]
engine/connector.py:116:        name=name, ra=float(ra), dec=float(dec), t0_mjd=t0_mjd,
engine/connector.py:118:        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
engine/connector.py:149:    t = _parse_rows(r.json(), str(object_id), "fink-lsst")
engine/connector.py:181:        t0_mjd=float(o["firstmjd"]),
engine/connector.py:204:        t0_mjd=float(o["objectData"]["jdmin"]) - 2400000.5,
engine/connector.py:208:BROKERS = {"fink-lsst": from_fink_lsst, "fink-ztf": from_fink_ztf,
engine/connector.py:218:             else ["fink-lsst"])
engine/rubinlat_run.py:54:        from connector import resolve
engine/rubinlat_run.py:63:        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
engine/rubinlat_run.py:64:              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
engine/rubinlat_run.py:69:        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
audits/M1a_contracts/run2/KNOWN_LIMITS.md:17:   diaSource.avsc, the eligibility trio (ra/dec/midpointMjdTai) is schema-REQUIRED
data/runs/_replay_AT2026qhy/replay.log:1:[connector] fink-lsst: DIA170587117705494629 ('') ra=63.1101 dec=-46.5667 t0_mjd=61217.422 -> channel=sn
data/runs/_replay_AT2026qhy/replay.log:6:time -p gtselect infile=@/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_list.txt outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/selected.fits ra=63.1100610862 dec=-46.5667351866 rad=15.0 tmin=804161276.2010247 tmax=807167094.1418188 emin=100.0 emax=100000.0 zmin=0.0 zmax=100.0 evclass=128 evtype=3 convtype=-1 phasemin=0.0 phasemax=1.0 evtable="EVENTS" chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:11:time -p gtmktime scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)" roicut=no evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/selected.fits evtable="EVENTS" outfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/gtmktime.fits" apply_filter=yes overwrite=no header_obstimes=yes tstart=0.0 tstop=0.0 gtifile="default" chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:15:time -p gtltcube evfile="/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/gtmktime.fits" evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits dcostheta=0.025 binsz=1.0 phibins=0 tmin=0.0 tmax=0.0 file_version="1" zmin=0.0 zmax=100.0 chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:16:Working on file /Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits
data/runs/_replay_AT2026qhy/replay.log:21:time -p gtbin evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/gtmktime.fits scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits algorithm="CCUBE" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 denergy=0.0 ebinfile=NONE tbinalg="LIN" tstart=0.0 tstop=0.0 dtime=0.0 tbinfile=NONE snratio=0.0 lcemin=0.0 lcemax=0.0 nxpix=200 nypix=200 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 rafield="RA" decfield="DEC" proj="STG" hpx_ordering_scheme="RING" hpx_order=3 hpx_ebin=yes hpx_region="" evtable="EVENTS" sctable="SC_DATA" efield="ENERGY" tfield="TIME" chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:26:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:32:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
data/runs/_replay_AT2026qhy/replay.log:141:Generating SourceMap for DIA170587117705494629 25....................!
data/runs/_replay_AT2026qhy/replay.log:154:[report] /Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/rubinlat_report/report.md
data/runs/DIA170587117705494629_sn_804161276_807167094/prep_meta.json:5:  "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094",
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:2:  "name": "DIA170587117705494629_sn_804161276_807167094",
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:6:    "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_0000.fits"
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:8:  "ft2": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ft2.fits",
data/fetch/DIA170587117705494629_sn_804161276_807167094/fetch_manifest.json:10:  "dest": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094"
data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_list.txt:1:/Users/salim/Desktop/Projects/RubinLAT/data/fetch/DIA170587117705494629_sn_804161276_807167094/ph_0000.fits
audits/M1b_engine/run1/make_manifest.sh:65:echo "\$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay"
audits/M1b_engine/run1/audit_prompt.txt:9:     engine/connector.py, engine/rubinlat_run.py, engine/regress_*.py
audits/M1b_engine/run1/audit_prompt.txt:26:  (4) the connector's tolerant schema parsing and the latency-floor logic in
audits/M1b_engine/run1/MANIFEST.md:19:aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
audits/M1b_engine/run1/MANIFEST.md:70:$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay
data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml:2:<source_library title="DIA170587117705494629 + 4FGL-DR4">
data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml:3:  <source name="DIA170587117705494629" type="PointSource">
audits/M1b_engine/run1/SPEC.md:28:- `engine/connector.py` — THIN broker clients (Fink/LSST primary — live
audits/M1b_engine/run1/KNOWN_LIMITS.md:53:   connector, never a broker). No Kafka. Exercised live against Fink/LSST
audits/M1b_engine/run1/KNOWN_LIMITS.md:54:   (object 170587117705494629, 18 alerts); Fink/ZTF + ALeRCE paths coded but
audits/M1b_engine/run1/KNOWN_LIMITS.md:65:    2026-07-21 scope correction ("connector to the brokers, not a broker of
audits/M1b_engine/run1/KNOWN_LIMITS.md:80:    evidence beyond the §9 fixtures: diaObject 170587117705494629
audits/M1b_engine/run1/KNOWN_LIMITS.md:84:    connector → fetch → prep → search → report chain on current sky.
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:2:  "name": "170587117705494629_sn_804161276_807166430",
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:6:    "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430/ph_0000.fits"
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:8:  "ft2": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430/ft2.fits",
data/fetch/170587117705494629_sn_804161276_807166430/fetch_manifest.json:10:  "dest": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430"
data/fetch/170587117705494629_sn_804161276_807166430/ph_list.txt:1:/Users/salim/Desktop/Projects/RubinLAT/data/fetch/170587117705494629_sn_804161276_807166430/ph_0000.fits

exec
/bin/zsh -lc 'jq . data/fetch/GRB090902B_fresh/fetch_manifest.json data/fetch/SN2017egm_W2/fetch_manifest.json data/fetch/EMPTYFIELD_day/fetch_manifest.json && nl -ba data/fetch/GRB090902B_fresh/ph_list.txt data/fetch/SN2017egm_W2/ph_list.txt data/fetch/EMPTYFIELD_day/ph_list.txt' in /Users/salim/Desktop/Projects/RubinLAT
 exited 1 in 0ms:
{
  "name": "GRB090902B_fresh",
  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731124022F357373F21",
  "status": "ok",
  "ph_files": [
    "data/fetch/GRB090902B_fresh/ph_0000.fits"
  ],
  "ft2": "data/fetch/GRB090902B_fresh/ft2.fits",
  "n_ph_chunks": 1,
  "dest": "data/fetch/GRB090902B_fresh"
}
{
  "name": "SN2017egm_W2",
  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731124021F357373F45",
  "status": "ok",
  "ph_files": [
    "data/fetch/SN2017egm_W2/ph_0000.fits"
  ],
  "ft2": "data/fetch/SN2017egm_W2/ft2.fits",
  "n_ph_chunks": 1,
  "dest": "data/fetch/SN2017egm_W2"
}
{
  "name": "EMPTYFIELD_day",
  "query_url": "https://fermi.gsfc.nasa.gov/cgi-bin/ssc/LAT/QueryResults.cgi?id=L260731130744F357373F96",
  "status": "ok",
  "ph_files": [
    "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ph_0000.fits"
  ],
  "ft2": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ft2.fits",
  "n_ph_chunks": 1,
  "dest": "/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day"
}
usage: nl [-p] [-b type] [-d delim] [-f type] [-h type] [-i incr] [-l num]
          [-n format] [-s sep] [-v startnum] [-w width] [file]

exec
/bin/zsh -lc "for f in data/fetch/GRB090902B_fresh/ph_list.txt data/fetch/SN2017egm_W2/ph_list.txt data/fetch/EMPTYFIELD_day/ph_list.txt; do awk '{print FILENAME \":\" NR \":\" "'$0}'"' \""'$f"; done' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
data/fetch/GRB090902B_fresh/ph_list.txt:1:data/fetch/GRB090902B_fresh/ph_0000.fits
data/fetch/SN2017egm_W2/ph_list.txt:1:data/fetch/SN2017egm_W2/ph_0000.fits
data/fetch/EMPTYFIELD_day/ph_list.txt:1:/Users/salim/Desktop/Projects/RubinLAT/data/fetch/EMPTYFIELD_day/ph_0000.fits

exec
/bin/zsh -lc 'rg -n "''^## VERDICT|''^## Findings|'"\\[severity:|"'^### |critical|major|minor" audits/M1b_engine/run1/codex_findings.md | sed -n '"'1,240p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
45:  For each finding: [severity: critical/major/minor] [file:line] problem,


codex
The final SN rebuild is evidenced, not merely asserted: its log records fresh `gtselect`/`gtmktime`/`gtltcube`/`gtbin`/`gtexpcube2`/`gtsrcmaps` runs with zmax 100 and `edisp_bins=-2`, and the model has exactly three free normalizations (target, isotropic, J1015) with Galactic fixed at 0.89. The external W2 specification and `[20,40]` tolerance predate these runs, so the 2-dof refit and recipe correction are not gate-shopping. Separate gate/parser and injection-selection defects remain under verification.
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.io import fits; ps=[\"data/runs/SN2017egm_W2/ccube.fits\",\"data/runs/SN2017egm_W2/bexpmap.fits\",\"data/runs/SN2017egm_W2/srcmaps.fits\",\"data/runs/SN2017egm_W2/ltcube.fits\",\"data/runs/GRB090902B_fresh/ltcube.fits\",\"data/runs/GRB090902B_fresh/expmap.fits\",\"data/runs/GRB090902B_fresh/tsmap_nogrb.fits\"]; [(print(\"\\nFILE\",p),[(print(\"HDU\",i,h.name,\"shape\",getattr(h.data,\"shape\",None)),print({k:h.header.get(k) for k in [\"NAXIS1\",\"NAXIS2\",\"NAXIS3\",\"NAXIS4\",\"CRVAL1\",\"CRVAL2\",\"CDELT1\",\"CDELT2\",\"CRPIX1\",\"CRPIX2\",\"CTYPE1\",\"CTYPE2\",\"IRFS\",\"IRF_VERSION\",\"EVTYPE\",\"EDISP\",\"EDISP_BINS\",\"EMIN\",\"EMAX\",\"TSTART\",\"TSTOP\",\"ZMAX\"] if h.header.get(k) is not None}),print([str(x) for x in h.header.get(\"HISTORY\",[]) if any(q in str(x).lower() for q in [\"edisp\",\"irfs\",\"evtype\",\"zmax\",\"nxpix\",\"binsz\"])])) for i,h in enumerate(fits.open(p))]) for p in ps]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 376ms:

FILE data/runs/SN2017egm_W2/ccube.fits
HDU 0 PRIMARY shape (24, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 24, 'CRVAL1': 154.773, 'CRVAL2': 46.453, 'CDELT1': -0.05, 'CDELT2': 0.05, 'CRPIX1': 100.5, 'CRPIX2': 100.5, 'CTYPE1': 'RA---STG', 'CTYPE2': 'DEC--STG'}
[]
HDU 1 EBOUNDS shape (24,)
{'NAXIS1': 10, 'NAXIS2': 24}
[]
HDU 2 GTI shape (1709,)
{'NAXIS1': 16, 'NAXIS2': 1709, 'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]

FILE data/runs/SN2017egm_W2/bexpmap.fits
HDU 0 PRIMARY shape (25, 700, 700)
{'NAXIS1': 700, 'NAXIS2': 700, 'NAXIS3': 25, 'CRVAL1': 154.773, 'CRVAL2': 46.453, 'CDELT1': -0.05, 'CDELT2': 0.05, 'CRPIX1': 350.5, 'CRPIX2': 350.5, 'CTYPE1': 'RA---STG', 'CTYPE2': 'DEC--STG', 'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]
HDU 1 ENERGIES shape (25,)
{'NAXIS1': 8, 'NAXIS2': 25}
[]
HDU 2 GTI shape (1709,)
{'NAXIS1': 16, 'NAXIS2': 1709}
[]

FILE data/runs/SN2017egm_W2/srcmaps.fits
HDU 0 PRIMARY shape (24, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 24, 'CRVAL1': 154.773, 'CRVAL2': 46.453, 'CDELT1': -0.05, 'CDELT2': 0.05, 'CRPIX1': 100.5, 'CRPIX2': 100.5, 'CTYPE1': 'RA---STG', 'CTYPE2': 'DEC--STG'}
[]
HDU 1 GTI shape (1709,)
{'NAXIS1': 16, 'NAXIS2': 1709, 'TSTART': '', 'TSTOP': ''}
[]
HDU 2 EBOUNDS shape (24,)
{'NAXIS1': 10, 'NAXIS2': 24}
[]
HDU 3 4FGL J0851.9+4845 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 4 4FGL J0901.4+4542 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 5 4FGL J0903.1+4652 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 6 4FGL J0903.5+4057 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 7 4FGL J0904.6+4238 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 8 4FGL J0904.6+5200 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 9 4FGL J0906.7+4950 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 10 4FGL J0910.0+4257 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 11 4FGL J0910.8+3859 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 12 4FGL J0912.2+4127 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 13 4FGL J0916.7+3856 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 14 4FGL J0916.7+5238 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 15 4FGL J0920.9+4441 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 16 4FGL J0922.6+4454 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 17 4FGL J0923.5+3852 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 18 4FGL J0923.5+4125 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 19 4FGL J0923.5+4210 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 20 4FGL J0926.4+5412 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 21 4FGL J0928.5+3916 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 22 4FGL J0928.5+4048 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 23 4FGL J0929.3+5014 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 24 4FGL J0929.6+4621 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 25 4FGL J0930.5+4951 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 26 4FGL J0930.5+5132 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 27 4FGL J0930.7+3502 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 28 4FGL J0932.1+3634 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 29 4FGL J0932.6+5306 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 30 4FGL J0934.3+3926 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 31 4FGL J0937.1+5008 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 32 4FGL J0938.8+5155 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 33 4FGL J0941.7+4125 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 34 4FGL J0943.6+4207 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 35 4FGL J0944.2+5557 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 36 4FGL J0944.6+5729 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 37 4FGL J0945.2+5200 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 38 4FGL J0945.5+4635 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 39 4FGL J0945.7+5759 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 40 4FGL J0946.0+4735 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 41 4FGL J0949.0+4038 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 42 4FGL J0949.7+5819 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 43 4FGL J0950.2+4553 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 44 4FGL J0952.1+3932 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 45 4FGL J0954.2+4913 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 46 4FGL J0955.1+3551 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 47 4FGL J0955.2+4725 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 48 4FGL J0956.0+3936 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 49 4FGL J0957.6+5523 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 50 4FGL J0957.8+3423 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 51 4FGL J0958.0+3222 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 52 4FGL J0958.0+4728 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 53 4FGL J0958.4+5042 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 54 4FGL J0959.1+5719 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 55 4FGL J0959.6+4606 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 56 4FGL J1007.0+3455 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 57 4FGL J1007.6+4253 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 58 4FGL J1008.1+4706 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 59 4FGL J1011.6+3600 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 60 4FGL J1012.7+4228 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 61 4FGL J1013.7+3444 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 62 4FGL J1014.3+4112 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 63 4FGL J1014.6+6126 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 64 4FGL J1014.7+3210 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 65 4FGL J1015.0+4926 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 66 4FGL J1015.6+5553 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 67 4FGL J1017.3+5204 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 68 4FGL J1017.4+5956 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 69 4FGL J1018.4+3540 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 70 4FGL J1018.8+5913 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 71 4FGL J1019.3+5625 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 72 4FGL J1021.3+3805 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 73 4FGL J1021.9+5123 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 74 4FGL J1023.1+3949 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 75 4FGL J1030.7+6118 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 76 4FGL J1031.3+5053 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 77 4FGL J1031.6+6019 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 78 4FGL J1032.0+5725 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 79 4FGL J1032.6+3737 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 80 4FGL J1033.1+4115 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 81 4FGL J1033.5+4221 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 82 4FGL J1033.7+3708 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 83 4FGL J1033.9+6050 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 84 4FGL J1035.3+5541 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 85 4FGL J1035.6+4409 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 86 4FGL J1036.2+5701 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 87 4FGL J1037.7+5711 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 88 4FGL J1038.5+3926 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 89 4FGL J1039.2+3258 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 90 4FGL J1041.7+3902 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 91 4FGL J1043.0+5316 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 92 4FGL J1046.0+5448 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 93 4FGL J1049.7+5011 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 94 4FGL J1051.4+3942 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 95 4FGL J1051.6+3253 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 96 4FGL J1053.7+4930 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 97 4FGL J1054.2+3926 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 98 4FGL J1057.2+5510 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 99 4FGL J1058.0+4305 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 100 4FGL J1058.6+5627 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 101 4FGL J1100.3+4020 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 102 4FGL J1101.4+4108 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 103 4FGL J1101.5+3904 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 104 4FGL J1102.6+5251 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 105 4FGL J1104.4+3812 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 106 4FGL J1104.9+5748 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 107 4FGL J1105.8+3944 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 108 4FGL J1106.7+3623 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 109 4FGL J1109.6+3735 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 110 4FGL J1109.8+4406 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 111 4FGL J1111.0+3542 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 112 4FGL J1111.8+4858 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 113 4FGL J1113.9+5523 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 114 4FGL J1118.0+5356 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 115 4FGL J1120.8+4212 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 116 4FGL J1122.2+3926 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 117 4FGL J1124.9+4934 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 118 4FGL J1125.1+4811 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 119 4FGL J1127.4+5648 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 120 4FGL J1131.6+4657 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 121 4FGL J1133.1+5135 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 122 4FGL J1138.4+4857 shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 123 GalDiffuse shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 124 IsoDiffuse shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]
HDU 125 SN2017egm shape (25, 200, 200)
{'NAXIS1': 200, 'NAXIS2': 200, 'NAXIS3': 25}
[]

FILE data/runs/SN2017egm_W2/ltcube.fits
HDU 0 PRIMARY shape None
{'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]
HDU 1 EXPOSURE shape (49152,)
{'NAXIS1': 168, 'NAXIS2': 49152, 'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]
HDU 2 WEIGHTED_EXPOSURE shape (49152,)
{'NAXIS1': 168, 'NAXIS2': 49152, 'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]
HDU 3 CTHETABOUNDS shape (40,)
{'NAXIS1': 8, 'NAXIS2': 40, 'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]
HDU 4 GTI shape (1709,)
{'NAXIS1': 16, 'NAXIS2': 1709, 'TSTART': 520905600.0, 'TSTOP': 530582400.0}
[]

FILE data/runs/GRB090902B_fresh/ltcube.fits
HDU 0 PRIMARY shape None
{'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]
HDU 1 EXPOSURE shape (49152,)
{'NAXIS1': 168, 'NAXIS2': 49152, 'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]
HDU 2 WEIGHTED_EXPOSURE shape (49152,)
{'NAXIS1': 168, 'NAXIS2': 49152, 'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]
HDU 3 CTHETABOUNDS shape (40,)
{'NAXIS1': 8, 'NAXIS2': 40, 'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]
HDU 4 GTI shape (1,)
{'NAXIS1': 16, 'NAXIS2': 1, 'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]

FILE data/runs/GRB090902B_fresh/expmap.fits
HDU 0 PRIMARY shape (20, 120, 120)
{'NAXIS1': 120, 'NAXIS2': 120, 'NAXIS3': 20, 'CRVAL1': 264.95, 'CRVAL2': 27.33, 'CDELT1': 0.369747899159664, 'CDELT2': 0.369747899159664, 'CRPIX1': 60.5, 'CRPIX2': 60.5, 'CTYPE1': 'RA---STG', 'CTYPE2': 'DEC--STG', 'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]
HDU 1 ENERGIES shape (20,)
{'NAXIS1': 8, 'NAXIS2': 20}
[]
HDU 2 GTI shape (1,)
{'NAXIS1': 16, 'NAXIS2': 1}
[]

FILE data/runs/GRB090902B_fresh/tsmap_nogrb.fits
HDU 0 PRIMARY shape (50, 50)
{'NAXIS1': 50, 'NAXIS2': 50, 'CRVAL1': 264.95, 'CRVAL2': 27.33, 'CDELT1': -0.02, 'CDELT2': 0.02, 'CRPIX1': 25.5, 'CRPIX2': 25.5, 'CTYPE1': 'RA---AIT', 'CTYPE2': 'DEC--AIT', 'TSTART': 273582010.32, 'TSTOP': 273583204.6}
[]

exec
/bin/zsh -lc 'rg -n "edisp_bins|BinnedConfig" /Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages 2>/dev/null | head -n 160' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 953ms:
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtlike.par:41:edisp_bins,i,h,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtdrm.par:11:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gttsmap.par:29:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtmodel.par:18:edisp_bins,i,h,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gteffbkg.par:11:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gttscube.par:18:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtsrcmaps.par:21:edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtexpcube2.par:10:edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gthealcube.par:17:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py:24:def BinnedConfig(**kwargs):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py:37:                                   kwargs.get('edisp_bins', 0),
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py:168:            config = BinnedConfig(applyPsfCorrections=psfcorr,
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4198:    def edisp_bins(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4199:        r"""edisp_bins(BinnedLikeConfig self) -> size_t"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4200:        return _pyLikelihood.BinnedLikeConfig_edisp_bins(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4402:        __init__(Drm self, double ra, double dec, Observation observation, DoubleVector ebounds, size_t edisp_bins=0) -> Drm
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4403:        __init__(Drm self, double ra, double dec, DoubleVector ebounds, DoubleVectorVector values, size_t edisp_bins=0) -> Drm
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4423:    def edisp_bins(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4424:        r"""edisp_bins(Drm self) -> size_t"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4425:        return _pyLikelihood.Drm_edisp_bins(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5820:def expand_energies(energies, edisp_bins):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5821:    r"""expand_energies(DoubleVector energies, int edisp_bins)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5822:    return _pyLikelihood.expand_energies(energies, edisp_bins)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8982:    def edisp_bins(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8983:        r"""edisp_bins(SourceMap self) -> size_t"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8984:        return _pyLikelihood.SourceMap_edisp_bins(self)

exec
/bin/zsh -lc "nl -ba /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py | sed -n '1,210p' && sed -n '1,40p' /Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtexpcube2.par && sed -n '1,45p' /Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtsrcmaps.par" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	"""
     2	Python interface for binned likelihood.
     3	
     4	@author J. Chiang <jchiang@slac.stanford.edu>
     5	"""
     6	#
     7	# $Header: /nfs/slac/g/glast/ground/cvs/pyLikelihood/python/BinnedAnalysis.py,v 1.61 2017/08/18 00:20:49 echarles Exp $
     8	#
     9	
    10	import os
    11	import sys
    12	import bisect
    13	import pyLikelihood as pyLike
    14	from SrcModel import SourceModel
    15	from AnalysisBase import AnalysisBase, _quotefn, _null_file, num
    16	try:
    17	    from tkinter.simpledialog import SimpleDialog, map, Param
    18	except ImportError:
    19	    pass
    20	
    21	_funcFactory = pyLike.SourceFactory_funcFactory()
    22	
    23	
    24	def BinnedConfig(**kwargs):
    25	    """
    26	    """
    27	    return pyLike.BinnedLikeConfig(kwargs.get('computePointSources',True),
    28	                                   kwargs.get('applyPsfCorrections',True),
    29	                                   kwargs.get('performConvolution',True),
    30	                                   kwargs.get('resample',True),
    31	                                   kwargs.get('resamp_factor',2),
    32	                                   kwargs.get('minbinsz',0.1),
    33	                                   kwargs.get('integ_type',0),
    34	                                   kwargs.get('psfEstimatorFtol',1e-3),
    35	                                   kwargs.get('psfEstimatorPeakTh',1e-6),
    36	                                   kwargs.get('verbose',True),
    37	                                   kwargs.get('edisp_bins', 0),
    38	                                   kwargs.get('use_single_fixed_map', True),
    39	                                   kwargs.get('use_linear_quadrature', False),
    40	                                   kwargs.get('save_all_srcmaps', False),
    41	                                   kwargs.get('use_single_psf', False),
    42	                                   kwargs.get('load_existing_srcmaps', True),
    43	                                   kwargs.get('delete_local_fixed', False))
    44	
    45	
    46	class BinnedObs(object):
    47	    def __init__(self, srcMaps=None, expCube=None, binnedExpMap=None,
    48	                 irfs=None, phased_expmap=None):
    49	        if srcMaps is None or expCube is None:
    50	            srcMaps, expCube, binnedExpMap, irfs = self._obsDialog(srcMaps,
    51	                                                                   expCube)
    52	        self._inputs ='\n'.join(('Source maps: ' + str(srcMaps),
    53	                                  'Exposure cube: ' + str(expCube),
    54	                                  'Exposure map: ' + str(binnedExpMap),
    55	                                  'IRFs: ' + str(irfs)))
    56	        if phased_expmap is not None:
    57	            self._inputs += '\n %s' % phased_expmap
    58	        self.srcMaps = srcMaps
    59	        self.expCube = expCube
    60	        self.binnedExpMap = binnedExpMap
    61	        self.phased_expmap = phased_expmap
    62	        if irfs is None or irfs == 'CALDB':
    63	            my_cuts = pyLike.Cuts(srcMaps, "", False, True, True)
    64	            self.irfs = my_cuts.CALDB_implied_irfs()
    65	        else:
    66	            self.irfs = irfs
    67	
    68	        pyLike.AppHelpers_checkExposureMap(srcMaps, binnedExpMap)
    69	        # EAC switch to using AppHelpers...
    70	        self.countsMap = pyLike.AppHelpers_readCountsMap(srcMaps)
    71	        self._createObservation(srcMaps, expCube, self.irfs)
    72	    def _createObservation(self, srcMaps, expCube, irfs):
    73	        self._respFuncs = pyLike.ResponseFunctions()
    74	        self._respFuncs.load_with_event_types(irfs, "", self.srcMaps, "")
    75	        self._expMap = pyLike.ExposureMap()
    76	        self._scData = pyLike.ScData()
    77	        self._roiCuts = pyLike.RoiCuts()
    78	        self._roiCuts.readCuts(srcMaps, "", False)
    79	        self._expCube = pyLike.ExposureCube()
    80	        self._expCube.readExposureCube(expCube)
    81	        self._expCube.setEfficiencyFactor(self._respFuncs.efficiencyFactor())
    82	        self._eventCont = pyLike.EventContainer(self._respFuncs,
    83	                                                self._roiCuts,
    84	                                                self._scData)
    85	        # EAC: Use AppHelpers to get the right type of BinnedExposure map
    86	        self._bexpmap = pyLike.AppHelpers_readBinnedExposure(self.binnedExpMap)
    87	        if self.phased_expmap is not None:
    88	            self._phased_expmap = pyLike.WcsMap2(self.phased_expmap)
    89	            self.observation = pyLike.Observation(self._respFuncs,
    90	                                                  self._scData,
    91	                                                  self._roiCuts,
    92	                                                  self._expCube,
    93	                                                  self._expMap,
    94	                                                  self._eventCont,
    95	                                                  self._bexpmap,
    96	                                                  self._phased_expmap)
    97	        else:
    98	            self.observation = pyLike.Observation(self._respFuncs,
    99	                                                  self._scData,
   100	                                                  self._roiCuts,
   101	                                                  self._expCube,
   102	                                                  self._expMap,
   103	                                                  self._eventCont,
   104	                                                  self._bexpmap)
   105	        self._meanPsf = pyLike.MeanPsf(self.countsMap.refDir(),
   106	                                       self.countsMap.energies(),
   107	                                       self.observation)
   108	        self.observation.setMeanPsf(self._meanPsf)
   109	    def __getattr__(self, attrname):
   110	        return getattr(self.observation, attrname)
   111	    def __repr__(self):
   112	        return self._inputs
   113	    def _obsDialog(self, srcMaps, expCube):
   114	        paramDict = MyOrderedDict()
   115	        if srcMaps is None:
   116	            paramDict['srcMaps'] = Param('file', '*.fits')
   117	        else:
   118	            paramDict['srcMaps'] = Param('file', srcMaps)
   119	        if expCube is None:
   120	            paramDict['expCube'] = Param('file', '*.fits')
   121	        else:
   122	            paramDict['expCube'] = Param('file', expCube)
   123	        paramDict['binnedExpMap'] = Param('file', '')
   124	        paramDict['irfs'] = Param('string', 'DC1A')
   125	        root = SimpleDialog(paramDict, title="Binned Analysis Elements:")
   126	        root.mainloop()
   127	        output = (paramDict['srcMaps'].value(),
   128	                  paramDict['expCube'].value(),
   129	                  paramDict['binnedExpMap'].value(),
   130	                  paramDict['irfs'].value())
   131	        return output
   132	    def state(self, output=sys.stdout):
   133	        close = False
   134	        try:
   135	            output = open(output, 'w')
   136	            close = False
   137	        except:
   138	            pass
   139	        output.write("from BinnedAnalysis import *\n")
   140	        output.write(("obs = BinnedObs(srcMaps=%s, expCube=%s, " +
   141	                      "binnedExpMap=%s, irfs='%s')\n")
   142	                     % (_quotefn(self.srcMaps), _quotefn(self.expCube),
   143	                        _quotefn(self.binnedExpMap), self.irfs))
   144	        if close:
   145	            output.close()
   146	        
   147	class BinnedAnalysis(AnalysisBase):
   148	    def __init__(self, binnedData, srcModel=None, optimizer='Drmngb',
   149	                 use_bl2=False, verbosity=0, psfcorr=True, 
   150	                 wmap=None, config=None, delete_local_fixed=False):
   151	        AnalysisBase.__init__(self)
   152	        if srcModel is None:
   153	            srcModel, optimizer = self._srcDialog()
   154	        self.binnedData = binnedData
   155	        self.srcModel = srcModel
   156	        self.optimizer = optimizer
   157	        if wmap and wmap != "none":
   158	            self.wmap = pyLike.WcsMapLibrary.instance().wcsmap(wmap,"")
   159	            self.wmap.setInterpolation(False)
   160	            self.wmap.setExtrapolation(True)
   161	        else:
   162	            self.wmap = None
   163	
   164	        if use_bl2:
   165	            raise ValueError("BinnedLikelihood2 is no longer supported")
   166	
   167	        if config is None:
   168	            config = BinnedConfig(applyPsfCorrections=psfcorr,
   169	                                  delete_local_fixed=delete_local_fixed)
   170	
   171	        self.logLike = pyLike.BinnedLikelihood(binnedData.countsMap,
   172	                                               binnedData.observation,
   173	                                               config,
   174	                                               binnedData.srcMaps,
   175	                                               self.wmap)
   176	
   177	        self.verbosity = verbosity
   178	        self.logLike.initOutputStreams()
   179	        self.logLike.readXml(srcModel, _funcFactory, False, True, False)
   180	        self.model = SourceModel(self.logLike, srcModel)
   181	        self.energies = num.array(self.logLike.energies())
   182	        self.e_vals = num.sqrt(self.energies[:-1]*self.energies[1:])
   183	        self.nobs = self.logLike.countsSpectrum()
   184	        self.nobs_wt = self.logLike.countsSpectrum(True)
   185	        self.sourceFitPlots = []
   186	        self.sourceFitResids  = []
   187	    def _inputs(self):
   188	        return '\n'.join((str(self.binnedData),
   189	                          'Source model file: ' + str(self.srcModel),
   190	                          'Optimizer: ' + str(self.optimizer)))
   191	    def _srcCnts(self, srcName, weighted=False):
   192	        cnts = num.array(self.logLike.modelCountsSpectrum(srcName, weighted))
   193	        return cnts
   194	    def state(self, output=sys.stdout):
   195	        close = False
   196	        try:
   197	            output = open(output, 'w')
   198	            close = False
   199	        except:
   200	            pass
   201	        self.binnedData.state(output)
   202	        output.write(("like = BinnedAnalysis(obs, srcModel=%s, " +
   203	                      "optimizer='%s')\n")
   204	                     % (_quotefn(self.srcModel), self.optimizer))
   205	        if close:
   206	            output.close()
   207	    def __setitem__(self, name, value):
   208	        self.model[name] = value
   209	        self.logLike.syncParams()
   210	    def addSource(self, src, binnedConfig=None):
# $Header: /nfs/slac/g/glast/ground/cvs/Likelihood/pfiles/gtexpcube2.par,v 1.13 2015/01/16 05:36:26 jchiang Exp $
#
# General parameters.
infile,f,a,"",,,"Livetime cube file"
cmap,f,a,"",,,"Counts map file"
outfile,f,a,"",,,"Output file name"
irfs,s,a,"CALDB",,,"Response functions to use"
evtype,i,h,INDEF,,,"Event type selections"

edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"

# Parameters for user-defined map.
nxpix,i,a,INDEF,,,"Size of the X axis in pixels"
nypix,i,a,INDEF,,,"Size of the Y axis in pixels"
binsz,r,a,INDEF,,,"Image scale (in degrees/pixel)"
coordsys,s,a,GAL,CEL|GAL,,"Coordinate system (CEL - celestial, GAL -galactic)"
xref,r,a,INDEF,,,"First coordinate of image center in degrees (RA or galactic l)"
yref,r,a,INDEF,,,"Second coordinate of image center in degrees (DEC or galactic b)"
axisrot,r,a,0.,,,"Rotation angle of image axis, in degrees"
proj,s,a,"CAR",,,"Projection method e.g. AIT|ARC|CAR|GLS|MER|NCP|SIN|STG|TAN"
ebinalg,s,h,LOG,LOG|FILE,,"Algorithm for defining energy bins"
emin,r,a,INDEF,,,"Start energy (MeV) of first bin"
emax,r,a,INDEF,,,"Stop energy (MeV) of last bin"
enumbins,i,a,INDEF,,,"Number of logarithmically-spaced energy bins"
ebinfile,s,a,NONE,,,"Name of FITS file containing the energy bin definition"

# Parameters for user-defined healpix map.
hpx_ordering_scheme,s,h,"RING",RING|NESTED,,"Ordering Scheme"
hpx_order,i,h,6,,,"Order of the map (int between 0 and 12, included)"

# Hidden parameters.
bincalc,s,h,"EDGE",EDGE|CENTER,,"Energy values as bounds or logrithmic centers of energy bins"
ignorephi,     b, h, "no", , , "Ignore phi information in Livetime cube"
thmax, r, h, 180,,,"Maximum off-axis angle to include in effective area integration"
thmin, r, h, 0,,,"Minimum off-axis angle to include in effective area integration"
table,         s, h, "EXPOSURE",,,"Exposure cube extension"

chatter,i,h,2,0,4,Output verbosity
clobber,        b, h, yes, , , "Overwrite existing output files"
debug,          b, h, no, , , "Activate debugging mode"
#
# $Header: /nfs/slac/g/glast/ground/cvs/ScienceTools-scons/Likelihood/pfiles/gtsrcmaps.par,v 1.38 2016/03/30 23:06:53 echarles Exp $
#
scfile,f,h,"",,,"Spacecraft data file"
sctable,s,h,"SC_DATA",,,Spacecraft data extension
expcube,fr,a,"",,,"Exposure hypercube file"
cmap,fr,a,"",,,"Counts map file"
srcmdl,fr,a,"",,,"Source model file"
bexpmap,f,a,"none",,,"Binned exposure map"
wmap,f,h,"none",,,"Likelihood weights map"
outfile,f,a,"",,,"Source maps output file"
irfs,s,a,"CALDB",,,"Response functions"
evtype,i,h,INDEF,,,"Event type selections"
convol,b,h,yes,,,"Perform convolution with psf"
resample,b,h,yes,,,"Resample input counts map for convolution"
rfactor,i,h,2,,,"Resampling factor"
minbinsz,r,h,0.1,,,"Minimum pixel size for rebinning fine maps"
ptsrc,b,h,yes,,,"Compute point source maps"
psfcorr,b,h,yes,,,"Apply psf integral corrections"
emapbnds,b,h,yes,,,"Enforce boundaries of exposure map"
edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
copyall,b,h,no,,,"Copy all source maps from input counts map file to output"

chatter,i,h,2,0,4,Output verbosity
clobber,        b, h, yes, , , "Overwrite existing output files"
debug,          b, h, no, , , "Activate debugging mode"
gui,            b, h, no, , , "GUI mode activated"
mode,           s, h, "ql", , , "Mode of automatic parameters"

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedConfig; c=BinnedConfig(edisp_bins=-2); print(c.edisp_bins())'" in /Users/salim/Desktop/Projects/RubinLAT
 exited 134 in 112ms:
libc++abi: terminating due to uncaught exception of type std::runtime_error: File not found: /refdata/fermi/caldb/software/tools/alias_config.fits

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedConfig; c=BinnedConfig(edisp_bins=-2); print(c.edisp_bins())'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 334ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
0

exec
/bin/zsh -lc 'rg -n "edisp_bins" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermipy* /Users/salim/Desktop/Projects 2>/dev/null | head -n 240' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
zsh:1: no matches found: /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermipy*

exec
/bin/zsh -lc 'rg -n "edisp_bins" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages /Users/salim/Desktop/Projects 2>/dev/null | head -n 300' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 1682ms:
/Users/salim/Desktop/Projects/GRB221009A/Logs/gtburst0.log:1462:time -p gtexpcube2 infile=gll_ft1_tr_bn221009553_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn221009553_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=288.264 yref=19.773 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=300000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/GRB221009A/Logs/gtburst0.log:1468:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn221009553/gll_ft2_tr_bn221009553_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn221009553_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn221009553_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn221009553_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn221009553_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn221009553_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/GRB221009A/Logs/gtburst0.log:1678:time -p gtmodel srcmaps=gll_ft1_tr_bn221009553_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn221009553_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn221009553_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn221009553_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn221009553_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/FBOTs_LAT/binned_crosscheck/Fermi_Stacking_Analysis/fermi_stacking/analyze_results/AnalyzeResults.py:617:        conf = BinnedConfig(edisp_bins=-1) #need to account for energy dispersion!
/Users/salim/Desktop/Projects/fermipy/docs/config.rst:83:     edisp_bins : -1
/Users/salim/Desktop/Projects/fermipy/docs/config/gtlike.csv:7:``edisp_bins``	-1	Number of bins to use for energy correction.
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py:37:                                   kwargs.get('edisp_bins', 0),
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4198:    def edisp_bins(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4199:        r"""edisp_bins(BinnedLikeConfig self) -> size_t"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4200:        return _pyLikelihood.BinnedLikeConfig_edisp_bins(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4402:        __init__(Drm self, double ra, double dec, Observation observation, DoubleVector ebounds, size_t edisp_bins=0) -> Drm
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4403:        __init__(Drm self, double ra, double dec, DoubleVector ebounds, DoubleVectorVector values, size_t edisp_bins=0) -> Drm
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4423:    def edisp_bins(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4424:        r"""edisp_bins(Drm self) -> size_t"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4425:        return _pyLikelihood.Drm_edisp_bins(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5820:def expand_energies(energies, edisp_bins):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5821:    r"""expand_energies(DoubleVector energies, int edisp_bins)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5822:    return _pyLikelihood.expand_energies(energies, edisp_bins)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8982:    def edisp_bins(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8983:        r"""edisp_bins(SourceMap self) -> size_t"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8984:        return _pyLikelihood.SourceMap_edisp_bins(self)
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/notebooks/mgf/MGF_GRB_200415A_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/notebooks/mgf/MGF_GRB_200415A_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:581:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:582:      "time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:1073:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:1074:      "time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1026:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1027:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1582:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1583:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:558:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:559:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1015:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1016:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1595:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1596:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1018:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1019:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1572:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1573:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1026:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1027:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1582:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1583:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_200423A/MGF_GRB_200423A_LAT_v1.ipynb:576:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/GRB200423A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/L250924145324039FD35856_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=308.71805 yref=60.153678 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_200423A/MGF_GRB_200423A_LAT_v1.ipynb:577:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/GRB200423A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/L250924145324039FD35856_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=308.71805 yref=60.153678 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_200423A/MGF_GRB_200423A_LAT_v1.ipynb:1049:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/GRB200423A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/L250924145324039FD35856_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=308.71805 yref=60.153678 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_200423A/MGF_GRB_200423A_LAT_v1.ipynb:1050:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/GRB200423A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/L250924145324039FD35856_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=308.71805 yref=60.153678 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_200423A/MGF_GRB_200423A_LAT_v1.ipynb:1614:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/GRB200423A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/L250924145324039FD35856_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=308.71805 yref=60.153678 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGF_LAT_Analysis/data/results/GRB_200423A/MGF_GRB_200423A_LAT_v1.ipynb:1615:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/GRB200423A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/L250924145324039FD35856_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/GRB200423A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=308.71805 yref=60.153678 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:33:    # (Li et al. config), edisp_bins=-2, Gal diffuse norm FROZEN at the
/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:38:                   zmax=100.0, edisp_bins=-2, gal_norm=0.89,
/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:172:    # honor the prep's energy-dispersion setting (paper: edisp_bins=-2)
/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:176:        eb = _json.loads((wd / "prep_meta.json").read_text()).get("edisp_bins", 0)
/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:179:            config = BinnedConfig(edisp_bins=int(eb))
/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:161:            edisp_bins: int = -2,
/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:165:    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:207:               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:230:               edisp_bins=edisp_bins, ptsrc="yes")
/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:234:                edisp_bins=edisp_bins, gal_norm=gal_norm,
/Users/salim/Desktop/Projects/RubinLAT/data/runs/_replay_AT2026qhy/replay.log:26:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/_replay_AT2026qhy/replay.log:32:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/prep_meta.json:11:  "edisp_bins": -2,
/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:28:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=150.0 yref=55.0 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log:21:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log:27:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log:154:prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": 0.89, "free_sources": ["4FGL J1015.0+4926"]}
/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/prep_meta.json:11:  "edisp_bins": -2,
/Users/salim/Desktop/Projects/fermipy/fermipy/defaults.py:149:    'edisp_bins': (-1, 'Number of bins to use for energy correction.', int),
/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/search.log:25:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=0 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=295.28407 yref=60.82161 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/search.log:31:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/AT2026wki/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/regress2.log:2:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=264.95 yref=27.33 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:610:                 edisp_bins=-1):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:628:            self.binned_config = ba.BinnedConfig(use_edisp=edisp_bins != 0,
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:635:                                                 edisp_bins=edisp_bins)        
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:108:    if 'edisp_bins' in gtapp.pars.keys():
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:110:            edisp_bins = config['gtlike']['edisp_bins']
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:112:            edisp_bins = 0
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:113:        kw['edisp_bins'] = edisp_bins
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1401:        use_edisp = self.config['gtlike']['edisp'] and self.config['gtlike']['edisp_bins'] != 0
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4378:    def compute_drm(self, edisp_bins=1, overwrite=False):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4383:            # edisp_bins is number of bins that are appended and prepended 
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4385:            c._drm_app(edisp_bins=edisp_bins, overwrite=overwrite)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5971:    def _drm_app(self, overwrite=False, edisp_bins=1, **kwargs):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5988:        # edisp_bins is number of bins that are attached to low and high energy 
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5996:                  edisp_bins=edisp_bins
/Users/salim/Desktop/Projects/RubinLAT/notes/sn2017egm_regression_target.md:70:> "we used the science tools parameter edisp_bins = −2."
/Users/salim/Desktop/Projects/RubinLAT/notes/sn2017egm_regression_target.md:225:- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
/Users/salim/Desktop/Projects/RubinLAT/code/manifests/PROFILE_SN-r1.yaml:23:  edisp_bins: -2
/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run1/codex_findings.md:3462:    23	  edisp_bins: -2
/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run1/codex_findings.md:3661:    70	> "we used the science tools parameter edisp_bins = −2."
/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run1/codex_findings.md:3816:   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
/Users/salim/Desktop/Projects/RubinLAT/audits/M1a_contracts/run2/codex_findings.md:4555:    23	  edisp_bins: -2
/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run3/codex_findings.md:677:    70	> "we used the science tools parameter edisp_bins = −2."
/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run3/codex_findings.md:832:   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run5/codex_findings.md:2956:   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run2/codex_findings.md:663:    70	> "we used the science tools parameter edisp_bins = −2."
/Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/run2/codex_findings.md:818:   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:133:   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:631:   161	            edisp_bins: int = -2,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:635:   165	    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:677:   207	               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:700:   230	               edisp_bins=edisp_bins, ptsrc="yes")
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:704:   234	                edisp_bins=edisp_bins, gal_norm=gal_norm,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:883:   172	    # honor the prep's energy-dispersion setting (paper: edisp_bins=-2)
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:887:   176	        eb = _json.loads((wd / "prep_meta.json").read_text()).get("edisp_bins", 0)
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:890:   179	            config = BinnedConfig(edisp_bins=int(eb))
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:1791:    33	    # (Li et al. config), edisp_bins=-2, Gal diffuse norm FROZEN at the
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:1796:    38	                   zmax=100.0, edisp_bins=-2, gal_norm=0.89,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2274:  "edisp_bins": -2,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2513:     2	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=264.95 yref=27.33 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2574:    21	time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=154.773 yref=46.453 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2580:    27	time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2707:   154	prep: {"status": "ok", "n_events": 42039, "n_4fgl": 120, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2", "channel": "sn", "npix": 200, "binsz": 0.05, "enumbins": 24, "zmax": 100.0, "edisp_bins": -2, "gal_norm": 0.89, "free_sources": ["4FGL J1015.0+4926"]}
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2833:    28	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=150.0 yref=55.0 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:2964:    70	> "we used the science tools parameter edisp_bins = −2."
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:3119:   225	- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:3527:data/runs/_replay_AT2026qhy/replay.log:26:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:3528:data/runs/_replay_AT2026qhy/replay.log:32:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:3742:   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:3930:data/runs/_replay_AT2026qhy/replay.log:26:time -p gtexpcube2 infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits irfs="P8R3_SOURCE_V3" evtype=3 edisp_bins=-2 nxpix=700 nypix=700 binsz=0.05 coordsys="CEL" xref=63.1100610862 yref=-46.5667351866 axisrot=0.0 proj="STG" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=24 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:3931:data/runs/_replay_AT2026qhy/replay.log:32:time -p gtsrcmaps scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ltcube.fits cmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/ccube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/model.xml bexpmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/bexpmap.fits wmap=none outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/DIA170587117705494629_sn_804161276_807167094/srcmaps.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" convol=yes resample=yes rfactor=2 minbinsz=0.1 ptsrc=yes psfcorr=yes emapbnds=yes edisp_bins=-2 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4012:The final SN rebuild is evidenced, not merely asserted: its log records fresh `gtselect`/`gtmktime`/`gtltcube`/`gtbin`/`gtexpcube2`/`gtsrcmaps` runs with zmax 100 and `edisp_bins=-2`, and the model has exactly three free normalizations (target, isotropic, J1015) with Galactic fixed at 0.89. The external W2 specification and `[20,40]` tolerance predate these runs, so the 2-dof refit and recipe correction are not gate-shopping. Separate gate/parser and injection-selection defects remain under verification.
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4470:/bin/zsh -lc 'rg -n "edisp_bins|BinnedConfig" /Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages 2>/dev/null | head -n 160' in /Users/salim/Desktop/Projects/RubinLAT
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4472:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtlike.par:41:edisp_bins,i,h,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4473:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtdrm.par:11:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4474:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gttsmap.par:29:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4475:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtmodel.par:18:edisp_bins,i,h,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4476:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gteffbkg.par:11:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4477:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gttscube.par:18:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4478:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtsrcmaps.par:21:edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4479:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gtexpcube2.par:10:edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4480:/Users/salim/anaconda3/envs/threeML/share/fermitools/syspfiles/gthealcube.par:17:edisp_bins,i,a,0,,,"Number of bins to consider energy dispersion for"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4482:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py:37:                                   kwargs.get('edisp_bins', 0),
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4484:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4198:    def edisp_bins(self):
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4485:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4199:        r"""edisp_bins(BinnedLikeConfig self) -> size_t"""
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4486:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4200:        return _pyLikelihood.BinnedLikeConfig_edisp_bins(self)
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4487:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4402:        __init__(Drm self, double ra, double dec, Observation observation, DoubleVector ebounds, size_t edisp_bins=0) -> Drm
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4488:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4403:        __init__(Drm self, double ra, double dec, DoubleVector ebounds, DoubleVectorVector values, size_t edisp_bins=0) -> Drm
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4489:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4423:    def edisp_bins(self):
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4490:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4424:        r"""edisp_bins(Drm self) -> size_t"""
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4491:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:4425:        return _pyLikelihood.Drm_edisp_bins(self)
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4492:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5820:def expand_energies(energies, edisp_bins):
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4493:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5821:    r"""expand_energies(DoubleVector energies, int edisp_bins)"""
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4494:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:5822:    return _pyLikelihood.expand_energies(energies, edisp_bins)
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4495:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8982:    def edisp_bins(self):
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4496:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8983:        r"""edisp_bins(SourceMap self) -> size_t"""
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4497:/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:8984:        return _pyLikelihood.SourceMap_edisp_bins(self)
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4538:    37	                                   kwargs.get('edisp_bins', 0),
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4721:edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4772:edisp_bins,i,h,0,,,"Number of extra bins to compute for energy dispersion purposes"
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4782:/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedConfig; c=BinnedConfig(edisp_bins=-2); print(c.edisp_bins())'" in /Users/salim/Desktop/Projects/RubinLAT
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4787:/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedConfig; c=BinnedConfig(edisp_bins=-2); print(c.edisp_bins())'" in /Users/salim/Desktop/Projects/RubinLAT
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4793:/bin/zsh -lc 'rg -n "edisp_bins" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermipy* /Users/salim/Desktop/Projects 2>/dev/null | head -n 240' in /Users/salim/Desktop/Projects/RubinLAT
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/codex_findings.md:4798:/bin/zsh -lc 'rg -n "edisp_bins" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages /Users/salim/Desktop/Projects 2>/dev/null | head -n 300' in /Users/salim/Desktop/Projects/RubinLAT
/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/KNOWN_LIMITS.md:10:   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_10000.log:727:time -p gtexpcube2 infile=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_10000.log:733:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn200415367/gll_ft2_tr_bn200415367_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn200415367_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn200415367_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn200415367_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_10000.log:872:time -p gtmodel srcmaps=gll_ft1_tr_bn200415367_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn200415367_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn200415367_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_100sec.log:712:time -p gtexpcube2 infile=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_100sec.log:718:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn200415367/gll_ft2_tr_bn200415367_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn200415367_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn200415367_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn200415367_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_100sec.log:857:time -p gtmodel srcmaps=gll_ft1_tr_bn200415367_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn200415367_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn200415367_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 expcube=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_1000sec.log:615:time -p gtexpcube2 infile=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_1000sec.log:621:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn200415367/gll_ft2_tr_bn200415367_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn200415367_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn200415367_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn200415367_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_gtburst/gtburst_1000sec.log:760:time -p gtmodel srcmaps=gll_ft1_tr_bn200415367_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn200415367_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn200415367_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn200415367_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn200415367_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT.ipynb:439:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/ltcube.fits srcmdl=GRB200415A_fit_wo_src.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=GRB200415A_TSmap_nosrc.fits nxpix=25 nypix=25 binsz=0.5 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"STG\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT.ipynb:1206:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/ltcube.fits srcmdl=GRB200415A_fit.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=GRB200415A_TSmap_resid.fits nxpix=25 nypix=25 binsz=0.5 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"STG\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT.ipynb:1244:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/ltcube.fits srcmdl=GRB200415A_model_1.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=GRB200415A_TSmap_nosrc.fits nxpix=25 nypix=25 binsz=0.5 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"STG\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT_v2.ipynb:525:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/tsmap_nogrb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT_v2.ipynb:526:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_usingOldCatalogFiles/tsmap_nogrb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT_oldversion.ipynb:517:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_0_1000_ts/GRB200415A_model_nogrb.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/tsmap_no_grb.fits nxpix=51 nypix=51 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/_archive/MGF_GRB_200415A_LAT_oldversion.ipynb:522:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/model_with_grb.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/Interval_custom/tsmap_resid_with_grb.fits nxpix=51 nypix=51 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/MGF_GRB_200415A_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/MGF_GRB_200415A_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/L250924144758039FD35863_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200415A/GRB200415A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/gtburst_10000.log:975:time -p gtexpcube2 infile=gll_ft1_tr_bn120616630_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn120616630_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=56.7021 yref=68.0961 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/gtburst_10000.log:981:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn120616630/gll_ft2_tr_bn120616630_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn120616630_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn120616630_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn120616630_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn120616630_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn120616630_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/gtburst_10000.log:1146:time -p gtmodel srcmaps=gll_ft1_tr_bn120616630_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn120616630_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn120616630_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn120616630_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn120616630_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/gtburst_10000.log:1934:time -p gtexpcube2 infile=gll_ft1_tr_bn120616630_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn120616630_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=56.7021 yref=68.0961 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/gtburst_10000.log:1940:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn120616630/gll_ft2_tr_bn120616630_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn120616630_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn120616630_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn120616630_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn120616630_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn120616630_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/gtburst_10000.log:2105:time -p gtmodel srcmaps=gll_ft1_tr_bn120616630_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn120616630_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn120616630_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn120616630_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn120616630_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:581:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:582:      "time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:1073:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/MGF_GRB_120616A_LAT_v1.ipynb:1074:      "time -p gttsmap irfs=\"P8R3_TRANSIENT010E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/GRB120616A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/L250924145213039FD35840_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_120616A/GRB120616A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=56.702142 yref=68.096106 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_10000.log:776:time -p gtexpcube2 infile=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_10000.log:782:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn231024556/gll_ft2_tr_bn231024556_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn231024556_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn231024556_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn231024556_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_10000.log:917:time -p gtmodel srcmaps=gll_ft1_tr_bn231024556_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn231024556_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn231024556_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_100sec.log:915:time -p gtexpcube2 infile=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_100sec.log:921:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn231024556/gll_ft2_tr_bn231024556_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn231024556_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn231024556_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn231024556_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_100sec.log:1060:time -p gtmodel srcmaps=gll_ft1_tr_bn231024556_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn231024556_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn231024556_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 expcube=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1026:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1027:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1582:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/MGF_GRB_231024_LAT_v1.ipynb:1583:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/GRB231024A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/L250924145416039FD35828_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/GRB231024A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_1000sec.log:780:time -p gtexpcube2 infile=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_1000sec.log:786:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn231024556/gll_ft2_tr_bn231024556_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn231024556_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn231024556_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn231024556_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231024A/gtburst_1000sec.log:925:time -p gtmodel srcmaps=gll_ft1_tr_bn231024556_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn231024556_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn231024556_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn231024556_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn231024556_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_100sec.log:884:time -p gtexpcube2 infile=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_100sec.log:890:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn081213173/gll_ft2_tr_bn081213173_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn081213173_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn081213173_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn081213173_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_100sec.log:1025:time -p gtmodel srcmaps=gll_ft1_tr_bn081213173_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn081213173_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn081213173_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 expcube=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_10000sec.log:711:time -p gtexpcube2 infile=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_10000sec.log:717:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn081213173/gll_ft2_tr_bn081213173_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn081213173_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn081213173_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn081213173_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_10000sec.log:852:time -p gtmodel srcmaps=gll_ft1_tr_bn081213173_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn081213173_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn081213173_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_1000sec.log:719:time -p gtexpcube2 infile=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_1000sec.log:725:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn081213173/gll_ft2_tr_bn081213173_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn081213173_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn081213173_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn081213173_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/gtburst_1000sec.log:860:time -p gtmodel srcmaps=gll_ft1_tr_bn081213173_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn081213173_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn081213173_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn081213173_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn081213173_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:558:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:559:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1015:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1016:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1595:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/MGF_GRB_081213A_LAT_v1.ipynb:1596:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/GRB081213A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/L251013184128F357373F31_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_081213A/GRB081213A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_10000.log:797:time -p gtexpcube2 infile=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_10000.log:803:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn180128215/gll_ft2_tr_bn180128215_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn180128215_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn180128215_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn180128215_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_10000.log:942:time -p gtmodel srcmaps=gll_ft1_tr_bn180128215_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn180128215_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn180128215_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1018:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1019:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1572:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/MGF_GRB_180128A_LAT_v1.ipynb:1573:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/GRB180128A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/L250924145019039FD35899_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/GRB180128A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_1000sec.log:740:time -p gtexpcube2 infile=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_1000sec.log:746:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn180128215/gll_ft2_tr_bn180128215_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn180128215_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn180128215_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn180128215_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_1000sec.log:889:time -p gtmodel srcmaps=gll_ft1_tr_bn180128215_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn180128215_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn180128215_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_1000sec.log:1629:time -p gtexpcube2 infile=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=11.8881 yref=-25.2888 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_1000sec.log:1635:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn180128215/gll_ft2_tr_bn180128215_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn180128215_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn180128215_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn180128215_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_180128A/gtburst_1000sec.log:1774:time -p gtmodel srcmaps=gll_ft1_tr_bn180128215_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn180128215_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn180128215_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn180128215_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn180128215_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_100sec.log:797:time -p gtexpcube2 infile=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=148.9685 yref=69.6797 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_100sec.log:803:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn231115650/gll_ft2_tr_bn231115650_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn231115650_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn231115650_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn231115650_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_100sec.log:988:time -p gtmodel srcmaps=gll_ft1_tr_bn231115650_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn231115650_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn231115650_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 expcube=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_10000sec.log:817:time -p gtexpcube2 infile=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=148.9685 yref=69.6797 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_10000sec.log:823:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn231115650/gll_ft2_tr_bn231115650_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn231115650_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn231115650_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn231115650_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_10000sec.log:1008:time -p gtmodel srcmaps=gll_ft1_tr_bn231115650_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn231115650_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn231115650_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_1000sec.log:1425:time -p gtexpcube2 infile=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=148.9685 yref=69.6797 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_1000sec.log:1431:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn231115650/gll_ft2_tr_bn231115650_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn231115650_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn231115650_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn231115650_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/gtburst_1000sec.log:1616:time -p gtmodel srcmaps=gll_ft1_tr_bn231115650_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn231115650_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn231115650_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn231115650_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn231115650_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/clamped_pm100s_run.log:66:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/model_BEFORE_frozen_for_tsmap.xml statistic="UNBINNED" optimizer="NEWMINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/filtered_gti.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/expmap.fits cmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB210410A/expmap.fits bexpmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB210410A/expmap.fits wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/tsmap_BEFORE.fits nxpix=80 nypix=80 binsz=0.2 coordsys="CEL" xref=11.8881 yref=-25.2888 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/clamped_pm100s_run.log:77:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/model_AFTER_frozen_for_tsmap.xml statistic="UNBINNED" optimizer="NEWMINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/filtered_gti.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/expmap.fits cmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB210410A/expmap.fits bexpmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB210410A/expmap.fits wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis_pm100s_clamped/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys="CEL" xref=11.8881 yref=-25.2888 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/MGF_GRB_200415A_NextBestTriplet.ipynb:714:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_SOURCE_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/MGF_GRB_200415A_NextBestTriplet.ipynb:715:      "time -p gttsmap irfs=\"P8R3_SOURCE_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/MGF_GRB_200415A_NextBestTriplet.ipynb:1153:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_SOURCE_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/GRB200415A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/MGF_GRB_200415A_NextBestTriplet.ipynb:1154:      "time -p gttsmap irfs=\"P8R3_SOURCE_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/GRB200415A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/MGF_GRB_200415A_NextBestTriplet.ipynb:1782:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_SOURCE_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/MGF_GRB_200415A_NextBestTriplet.ipynb:1783:      "time -p gttsmap irfs=\"P8R3_SOURCE_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/GRB200415A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/data/L260507174104F357373F69_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/MGFs_LAT/MGF_Tripplet_Analysis/GRB_200415A/NextBest_Triplet_TSmap/Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=11.888058 yref=-25.2888 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:561:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:562:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc22.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1026:      "[gttsmap no-src] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1027:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_psc35_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_nogrb_psc35.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1582:      "[gttsmap residual] time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/MGF_GRB_231115A_LAT_v1.ipynb:1583:      "time -p gttsmap irfs=\"P8R3_TRANSIENT020E_V3\" evtype=\"INDEF\" expcube=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/ltcube.fits srcmdl=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/GRB231115A_frozen_for_tsmap.xml statistic=\"UNBINNED\" optimizer=\"NEWMINUIT\" ftol=0.001 toltype=\"ABS\" evfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/filtered_gti.fits evtable=\"EVENTS\" scfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/L250924144851039FD35858_SC00.fits sctable=\"SC_DATA\" expmap=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_231115A/GRB231115A_Analysis/tsmap_with_grb.fits nxpix=80 nypix=80 binsz=0.2 coordsys=\"CEL\" xref=148.968458 yref=69.679703 proj=\"AIT\" chatter=2 debug=no clobber=yes gui=no mode=\"ql\"\n",
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_10000.log:805:time -p gtexpcube2 infile=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=308.7181 yref=60.1537 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_10000.log:811:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn200423579/gll_ft2_tr_bn200423579_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn200423579_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn200423579_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn200423579_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_10000.log:959:time -p gtmodel srcmaps=gll_ft1_tr_bn200423579_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn200423579_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn200423579_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_1000sec.log:992:time -p gtexpcube2 infile=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=308.7181 yref=60.1537 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_1000sec.log:998:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn200423579/gll_ft2_tr_bn200423579_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn200423579_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn200423579_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn200423579_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_1000sec.log:1150:time -p gtmodel srcmaps=gll_ft1_tr_bn200423579_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn200423579_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn200423579_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT020E_V3" evtype=3 expcube=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_1000sec.log:1907:time -p gtexpcube2 infile=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit cmap=none outfile=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 edisp_bins=0 nxpix=36 nypix=36 binsz=1.0 coordsys="CEL" xref=308.7181 yref=60.1537 axisrot=0.0 proj="AIT" ebinalg="LOG" emin=100.0 emax=100000.0 enumbins=10 ebinfile="NONE" hpx_ordering_scheme="RING" hpx_order=6 bincalc="EDGE" ignorephi=no thmax=180.0 thmin=0.0 table="EXPOSURE" chatter=2 clobber=yes debug=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_1000sec.log:1913:time -p gtsrcmaps scfile=/Users/salim/FermiData/bn200423579/gll_ft2_tr_bn200423579_v00.fit sctable="SC_DATA" expcube=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit cmap=gll_ft1_tr_bn200423579_v00_filt_skycube.fit srcmdl=gll_ft1_tr_bn200423579_v00_filt_likeRes.xml bexpmap=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit wmap=none outfile=gll_ft1_tr_bn200423579_v00_filt_srcMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 convol=yes resample=no rfactor=2 minbinsz=1.0 ptsrc=yes psfcorr=no emapbnds=no edisp_bins=0 copyall=no chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/MGFs_LAT/MGF_LAT_analysis_trigger/GRB_200423A/gtburst_1000sec.log:2061:time -p gtmodel srcmaps=gll_ft1_tr_bn200423579_v00_filt_srcMap.fit srcmdl=gll_ft1_tr_bn200423579_v00_filt_likeRes.xml outfile=gll_ft1_tr_bn200423579_v00_filt_modelMap.fit irfs="P8R3_TRANSIENT010E_V3" evtype=3 expcube=gll_ft1_tr_bn200423579_v00_filt_ltcube.fit bexpmap=gll_ft1_tr_bn200423579_v00_filt_binExpMap.fit convol=yes resample=yes rfactor=2 outtype="CMAP" psfcorr=yes phased_expmap=none edisp_bins=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:33:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB141028A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB141028A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB141028A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB141028A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB141028A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB141028A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.032400000000000005 coordsys="CEL" xref=322.78 yref=-0.64 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:72:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150202B/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150202B/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150202B/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150202B/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150202B/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150202B/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.039599999999999996 coordsys="CEL" xref=86.27 yref=59.05 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:111:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150314A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150314A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150314A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150314A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150314A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150314A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0864 coordsys="CEL" xref=126.12 yref=63.79 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:150:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150403A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150403A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150403A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150403A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150403A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150403A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.027600000000000003 coordsys="CEL" xref=311.75 yref=-62.46 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:189:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150523A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150523A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150523A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150523A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150523A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150523A/tsmap_nogrb.fits nxpix=48 nypix=48 binsz=0.01 coordsys="CEL" xref=115.34 yref=-45.43 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:228:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150627A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150627A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150627A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150627A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150627A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150627A/tsmap_nogrb.fits nxpix=36 nypix=36 binsz=0.01 coordsys="CEL" xref=117.5 yref=-51.55 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:267:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150902A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150902A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150902A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150902A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150902A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB150902A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0216 coordsys="CEL" xref=214.95 yref=-69.38 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:306:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB151006A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB151006A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB151006A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB151006A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB151006A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB151006A/tsmap_nogrb.fits nxpix=30 nypix=30 binsz=0.01 coordsys="CEL" xref=147.426 yref=70.504 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:345:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160325A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160325A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160325A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160325A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160325A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160325A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0288 coordsys="CEL" xref=16.21 yref=-72.66 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:384:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160422A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160422A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160422A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160422A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160422A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160422A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.012000000000000002 coordsys="CEL" xref=42.05 yref=-57.9 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:423:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160509A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160509A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160509A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160509A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160509A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160509A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.036 coordsys="CEL" xref=310.39 yref=76.04 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:462:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160521B/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160521B/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160521B/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160521B/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160521B/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160521B/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.015600000000000001 coordsys="CEL" xref=148.04 yref=79.02 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:501:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160623A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160623A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160623A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160623A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160623A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160623A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0108 coordsys="CEL" xref=315.25 yref=42.22 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:540:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160816A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160816A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160816A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160816A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160816A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160816A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.027600000000000003 coordsys="CEL" xref=322.32 yref=37.14 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_1.log:579:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160905A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160905A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160905A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160905A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160905A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160905A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.012000000000000002 coordsys="CEL" xref=162.01 yref=-50.88 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:33:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB080916C/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB080916C/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB080916C/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB080916C/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB080916C/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB080916C/tsmap_nogrb.fits nxpix=42 nypix=42 binsz=0.01 coordsys="CEL" xref=119.89 yref=-56.7 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:72:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB090926A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB090926A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB090926A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB090926A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB090926A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB090926A/tsmap_nogrb.fits nxpix=36 nypix=36 binsz=0.01 coordsys="CEL" xref=353.56 yref=-66.37 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:111:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100414A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100414A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100414A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100414A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100414A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100414A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0108 coordsys="CEL" xref=192.15 yref=8.56 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:150:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100728A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100728A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100728A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100728A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100728A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB100728A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0216 coordsys="CEL" xref=88.79 yref=-15.41 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:189:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB110731A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB110731A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB110731A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB110731A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB110731A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB110731A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0288 coordsys="CEL" xref=280.42 yref=-28.65 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:239:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB120729A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB120729A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB120729A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB120729A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB120729A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB120729A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0456 coordsys="CEL" xref=13.26 yref=49.91 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:278:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB121011A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB121011A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB121011A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB121011A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB121011A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB121011A/tsmap_nogrb.fits nxpix=30 nypix=30 binsz=0.01 coordsys="CEL" xref=260.2 yref=41.14 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:326:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130504C/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130504C/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130504C/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130504C/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130504C/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130504C/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0144 coordsys="CEL" xref=91.55 yref=3.78 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:365:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130518A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130518A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130518A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130518A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130518A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130518A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0228 coordsys="CEL" xref=355.59 yref=47.53 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:404:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130702A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130702A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130702A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130702A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130702A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB130702A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0744 coordsys="CEL" xref=216.39 yref=16.15 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:443:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131108A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131108A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131108A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131108A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131108A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131108A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0264 coordsys="CEL" xref=156.81 yref=9.57 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:482:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131231A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131231A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131231A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131231A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131231A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB131231A/tsmap_nogrb.fits nxpix=30 nypix=30 binsz=0.01 coordsys="CEL" xref=10.55 yref=-1.72 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_0.log:521:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB140102A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB140102A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB140102A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB140102A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB140102A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB140102A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0288 coordsys="CEL" xref=212.02 yref=1.47 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_2.log:33:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160910A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160910A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160910A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160910A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160910A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB160910A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0708 coordsys="CEL" xref=221.31 yref=38.81 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_2.log:72:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB161015A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB161015A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB161015A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB161015A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB161015A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB161015A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0504 coordsys="CEL" xref=269.13 yref=30.16 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_2.log:111:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170405A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170405A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170405A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170405A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170405A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170405A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.066 coordsys="CEL" xref=219.59 yref=-25.21 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
/Users/salim/Desktop/Projects/LAT_Localization_Systematics/logs/chunk_2.log:150:time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170510A/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170510A/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170510A/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170510A/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170510A/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/stage2_results/GRB170510A/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.0588 coordsys="CEL" xref=160.21 yref=-39.28 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"

exec
/bin/zsh -lc 'rg -n "edisp_bins" /Users/salim/Desktop/Projects/fermipy/fermipy /Users/salim/Desktop/Projects/fermipy/docs/config.rst /Users/salim/Desktop/Projects/fermipy/docs/config/gtlike.csv | head -n 220' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/fermipy/docs/config/gtlike.csv:7:``edisp_bins``	-1	Number of bins to use for energy correction.
/Users/salim/Desktop/Projects/fermipy/docs/config.rst:83:     edisp_bins : -1
/Users/salim/Desktop/Projects/fermipy/fermipy/defaults.py:149:    'edisp_bins': (-1, 'Number of bins to use for energy correction.', int),
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:610:                 edisp_bins=-1):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:628:            self.binned_config = ba.BinnedConfig(use_edisp=edisp_bins != 0,
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:635:                                                 edisp_bins=edisp_bins)        
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:108:    if 'edisp_bins' in gtapp.pars.keys():
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:110:            edisp_bins = config['gtlike']['edisp_bins']
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:112:            edisp_bins = 0
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:113:        kw['edisp_bins'] = edisp_bins
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1401:        use_edisp = self.config['gtlike']['edisp'] and self.config['gtlike']['edisp_bins'] != 0
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4378:    def compute_drm(self, edisp_bins=1, overwrite=False):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4383:            # edisp_bins is number of bins that are appended and prepended 
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4385:            c._drm_app(edisp_bins=edisp_bins, overwrite=overwrite)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5971:    def _drm_app(self, overwrite=False, edisp_bins=1, **kwargs):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5988:        # edisp_bins is number of bins that are attached to low and high energy 
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5996:                  edisp_bins=edisp_bins

exec
/bin/zsh -lc "nl -ba /Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py | sed -n '590,650p' && nl -ba /Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py | sed -n '80,125p' && nl -ba /Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py | sed -n '1380,1420p' && rg -n \"use_edisp\" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/BinnedAnalysis.py /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py | head -n 40" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
   590	
   591	            if src == self.components[0]._ts_src.getName():
   592	                continue
   593	
   594	            parameter = self.normPar(src)
   595	            if (parameter.isFree() and
   596	                    self.components[0]._isDiffuseOrNearby(src)):
   597	                oldValue = parameter.getValue()
   598	                newValue = oldValue * self.renormFactor
   599	                # ensure new value is within parameter bounds
   600	                xmin, xmax = parameter.getBounds()
   601	                if xmin <= newValue and newValue <= xmax:
   602	                    parameter.setValue(newValue)
   603	
   604	
   605	class BinnedAnalysis(ba.BinnedAnalysis):
   606	
   607	    def __init__(self, binnedData, srcModel=None, optimizer='Drmngb',
   608	                 use_bl2=False, verbosity=0, psfcorr=True, convolve=True,
   609	                 resample=True, resamp_fact=2, minbinsz=0.1, wmap=None, 
   610	                 edisp_bins=-1):
   611	        AnalysisBase.__init__(self)
   612	        if srcModel is None:
   613	            srcModel, optimizer = self._srcDialog()
   614	        self.binnedData = binnedData
   615	        self.srcModel = srcModel
   616	        self.optimizer = optimizer
   617	        if use_bl2:
   618	            raise ValueError("BinnedLikelilihood2 is not longer supported")
   619	
   620	        if wmap is None or wmap == "none":
   621	            self._wmap = None
   622	        else:
   623	            self._wmap = pyLike.WcsMapLibrary.instance().wcsmap(wmap, "")
   624	            self._wmap.setInterpolation(False)
   625	            self._wmap.setExtrapolation(True)
   626	
   627	        try:
   628	            self.binned_config = ba.BinnedConfig(use_edisp=edisp_bins != 0,
   629	                                                 applyPsfCorrections=psfcorr,
   630	                                                 performConvolutiion=convolve,
   631	                                                 resample=resample,
   632	                                                 resamp_factor=resamp_fact,
   633	                                                 minbinsz=minbinsz,
   634	                                                 verbose=(verbosity>0),
   635	                                                 edisp_bins=edisp_bins)        
   636	
   637	            self.logLike = pyLike.BinnedLikelihood(binnedData.countsMap,
   638	                                                   binnedData.observation,
   639	                                                   self.binned_config,
   640	                                                   binnedData.srcMaps,
   641	                                                   self._wmap) 
   642	        except NotImplementedError as msg:
   643	            print("Failed to construct a BinnedLikelihood object because of a mismatch between fermipy and fermitools versions")
   644	            raise NotImplementedError(msg)
   645	
   646	        self.verbosity = verbosity
   647	        self.logLike.initOutputStreams()
   648	        self.logLike.readXml(srcModel, _funcFactory, False, True, False)
   649	        self.model = SourceModel(self.logLike, srcModel)
   650	        self.energies = np.array(self.logLike.energies())
    80	    'PLSuperExpCutoff3': ['IndexS', 'Expfactor2'],
    81	    'PLSuperExpCutoff4': ['IndexS', 'ExpfactorS'],
    82	    'ExpCutoff': ['Index1', 'Cutoff'],
    83	    'FileFunction': [],
    84	    'DMFitFunction': ['mass'],
    85	    'Gaussian': ['Mean', 'Sigma'],
    86	}
    87	
    88	index_parameters = {
    89	    'ConstantValue': [],
    90	    'PowerLaw': ['Index'],
    91	    'PowerLaw2': ['Index'],
    92	    'BrokenPowerLaw': ['Index1', 'Index2'],
    93	    'SmoothBrokenPowerLaw': ['Index1', 'Index2'],
    94	    'LogParabola': ['alpha', 'beta'],
    95	    'PLSuperExpCutoff': ['Index1', 'Index2'],
    96	    'PLSuperExpCutoff2': ['Index1', 'Index2'],
    97	    'PLSuperExpCutoff3': ['IndexS', 'Index2'],
    98	    'PLSuperExpCutoff4': ['IndexS', 'Index2'],
    99	    'ExpCutoff': ['Index1'],
   100	    'FileFunction': [],
   101	    'DMFitFunction': [],
   102	    'Gaussian': [],
   103	}
   104	
   105	
   106	def set_edisp_kwargs(app, config, kw):
   107	    gtapp = GtApp.GtApp(app)
   108	    if 'edisp_bins' in gtapp.pars.keys():
   109	        if config['gtlike']['edisp']:
   110	            edisp_bins = config['gtlike']['edisp_bins']
   111	        else:
   112	            edisp_bins = 0
   113	        kw['edisp_bins'] = edisp_bins
   114	    elif 'edisp' in gtapp.pars.keys():
   115	        kw['edisp'] = config['gtlike']['edisp']
   116	
   117	
   118	def make_scaled_srcmap(roi, srcmap0,
   119	                       bexp_file0, bexproi_file0,
   120	                       bexp_file1, bexproi_file1,
   121	                       ccubefile1,
   122	                       outfile):
   123	
   124	    bexp0 = Map.read(bexp_file0)
   125	    bexp1 = Map.read(bexp_file1)
  1380	        if self.roi.has_source(name):
  1381	            msg = 'Source %s already exists.' % name
  1382	            self.logger.error(msg)
  1383	            raise Exception(msg)
  1384	
  1385	        loglevel = kwargs.pop('loglevel', self.loglevel)
  1386	
  1387	        self.logger.log(loglevel, 'Adding source ' + name)
  1388	
  1389	        src = self.roi.create_source(name, src_dict, rescale=True)
  1390	        self.make_template(src)
  1391	
  1392	        for c in self.components:
  1393	            c.add_source(name, src_dict, free=free,
  1394	                         save_source_maps=save_source_maps,
  1395	                         use_pylike=use_pylike,
  1396	                         use_single_psf=use_single_psf)
  1397	
  1398	        if self._like is None:
  1399	            return
  1400	
  1401	        use_edisp = self.config['gtlike']['edisp'] and self.config['gtlike']['edisp_bins'] != 0
  1402	        if use_edisp and src.name not in \
  1403	                self.config['gtlike']['edisp_disable']:
  1404	            self.set_edisp_flag(src.name, True)
  1405	
  1406	        self.like.syncSrcParams(str(name))
  1407	        self.like.model = self.like.components[0].model
  1408	        # if free is not None:
  1409	        #    self.free_norm(name, free, loglevel=logging.DEBUG)
  1410	
  1411	        if init_source:
  1412	            self._init_source(name)
  1413	            self._update_roi()
  1414	
  1415	        if self._fitcache is not None:
  1416	            self._fitcache.update_source(name)
  1417	
  1418	    def add_sources_from_roi(self, names, roi, free=False, **kwargs):
  1419	        """Add multiple sources to the current ROI model copied from another ROI model.
  1420	
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9910:    def use_edisp(self):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9911:        r"""use_edisp(Source self) -> bool"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:9912:        return _pyLikelihood.Source_use_edisp(self)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12076:    def set_edisp_flag(self, use_edisp):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12077:        r"""set_edisp_flag(BinnedLikelihood self, bool use_edisp)"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12078:        return _pyLikelihood.BinnedLikelihood_set_edisp_flag(self, use_edisp)
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12295:    def use_edisp(self, *args):
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12296:        r"""use_edisp(BinnedLikelihood self, std::string const & srcname="") -> bool"""
/Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py:12297:        return _pyLikelihood.BinnedLikelihood_use_edisp(self, *args)

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedConfig; [print(x,BinnedConfig(edisp_bins=x).edisp_bins()) for x in [-3,-2,-1,0,1,2,3]]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 310ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
-3 0
-2 0
-1 0
0 0
1 1
2 2
3 3

exec
/bin/zsh -lc 'rg -n "set_edisp_flag|set_edisp|use_edisp" /Users/salim/Desktop/Projects/fermipy/fermipy | head -n 140 && rg -n "def set_edisp_flag" /Users/salim/Desktop/Projects/fermipy/fermipy -C 8' in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
/Users/salim/Desktop/Projects/fermipy/fermipy/gtutils.py:628:            self.binned_config = ba.BinnedConfig(use_edisp=edisp_bins != 0,
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:106:def set_edisp_kwargs(app, config, kw):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1401:        use_edisp = self.config['gtlike']['edisp'] and self.config['gtlike']['edisp_bins'] != 0
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1402:        if use_edisp and src.name not in \
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1404:            self.set_edisp_flag(src.name, True)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1730:    def set_edisp_flag(self, name, flag=True):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1737:            c.like[name].src.set_edisp_flag(flag)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4901:    def set_edisp_flag(self, name, flag=True):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4906:        self.like[name].src.set_edisp_flag(flag)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5388:        set_edisp_kwargs('gtexpcube2', self.config, kw)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5435:        set_edisp_kwargs('gtsrcmaps', self.config, kw)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5482:        set_edisp_kwargs('gtlike', self.config, kw)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5498:            self.set_edisp_flag(s, False)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:5814:            set_edisp_kwargs('gtmodel', self.config, kw)
/Users/salim/Desktop/Projects/fermipy/fermipy/irfs.py:515:               ndtheta=500, use_edisp=False, fn=None, nbin=64):
/Users/salim/Desktop/Projects/fermipy/fermipy/irfs.py:532:        use_edisp : bool
/Users/salim/Desktop/Projects/fermipy/fermipy/irfs.py:555:        if use_edisp:
/Users/salim/Desktop/Projects/fermipy/fermipy/tests/test_irfs.py:117:                               ndtheta=100, use_edisp=True, nbin=64)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1722-                                    square=square,
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1723-                                    coordsys=self.config['binning']['coordsys'])
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1724-
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1725-        for s in srcs:
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1726-            self.free_source(s.name, free=free, pars=pars, **kwargs)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1727-
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1728-        return srcs
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1729-
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:1730:    def set_edisp_flag(self, name, flag=True):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1731-        """Enable or disable the energy dispersion correction for the
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1732-        given source."""
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1733-        src = self.roi.get_source_by_name(name)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1734-        name = src.name
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1735-
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1736-        for c in self.components:
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1737-            c.like[name].src.set_edisp_flag(flag)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-1738-
--
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4893-        if scale is None and name not in self._src_expscale:
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4894-            return
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4895-        elif scale is None:
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4896-            scale = self._src_expscale.get(name, 1.0)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4897-        else:
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4898-            self._src_expscale[name] = scale
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4899-        self._scale_srcmap({name: scale})
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4900-
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py:4901:    def set_edisp_flag(self, name, flag=True):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4902-        """Enable/Disable the energy dispersion correction for a
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4903-        source."""
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4904-        src = self.roi.get_source_by_name(name)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4905-        name = src.name
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4906-        self.like[name].src.set_edisp_flag(flag)
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4907-
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4908-    def set_energy_range(self, logemin, logemax):
/Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py-4909-        """Set the energy range of the analysis.

exec
/bin/zsh -lc "nl -ba /Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py | sed -n '5360,5515p' && rg -n \"edisp_disable|edisp.*True|set_edisp_flag\\(\" /Users/salim/Desktop/Projects/fermipy/fermipy/gtanalysis.py | head -n 80" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
  5360	        loglevel = kwargs.get('loglevel', self.loglevel)
  5361	
  5362	        if os.path.isfile(self.files['bexpmap']) and not overwrite:
  5363	            self.logger.log(loglevel, 'Skipping gtexpcube.')
  5364	            return
  5365	
  5366	        if self.config['gtlike']['irfs'] == 'CALDB':
  5367	            if self.projtype == "HPX":
  5368	                cmap = None
  5369	            else:
  5370	                cmap = self.files['ccube']
  5371	        else:
  5372	            cmap = 'none'
  5373	
  5374	        # Run gtexpcube2
  5375	        kw = dict(infile=self.files['ltcube'], cmap=cmap,
  5376	                  ebinalg='LOG',
  5377	                  emin=self.config['selection']['emin'],
  5378	                  emax=self.config['selection']['emax'],
  5379	                  enumbins=self._enumbins,
  5380	                  outfile=self.files['bexpmap'], proj='CAR',
  5381	                  nxpix=360, nypix=180, binsz=1,
  5382	                  xref=0.0, yref=0.0,
  5383	                  evtype=self.config['selection']['evtype'],
  5384	                  irfs=self.config['gtlike']['irfs'],
  5385	                  coordsys=self.config['binning']['coordsys'],
  5386	                  chatter=self.config['logging']['chatter'])
  5387	
  5388	        set_edisp_kwargs('gtexpcube2', self.config, kw)
  5389	        
  5390	        run_gtapp('gtexpcube2', self.logger, kw, loglevel=loglevel)
  5391	
  5392	        if self.projtype == "WCS":
  5393	            kw = dict(infile=self.files['ltcube'], cmap='none',
  5394	                      ebinalg='LOG',
  5395	                      emin=self.config['selection']['emin'],
  5396	                      emax=self.config['selection']['emax'],
  5397	                      enumbins=self._enumbins,
  5398	                      outfile=self.files['bexpmap_roi'], proj='CAR',
  5399	                      nxpix=self.npix[0], nypix=self.npix[1],
  5400	                      binsz=self.config['binning']['binsz'],
  5401	                      xref=self._xref, yref=self._yref,
  5402	                      evtype=self.config['selection']['evtype'],
  5403	                      irfs=self.config['gtlike']['irfs'],
  5404	                      coordsys=self.config['binning']['coordsys'],
  5405	                      chatter=self.config['logging']['chatter'])
  5406	
  5407	            run_gtapp('gtexpcube2', self.logger, kw, loglevel=loglevel)
  5408	        elif self.projtype == "HPX":
  5409	            self.logger.debug('Skipping local gtexpcube for HEALPix')
  5410	        else:
  5411	            raise Exception(
  5412	                "Did not recognize projection type %s", self.projtype)
  5413	
  5414	    def _create_srcmaps(self, overwrite=False, **kwargs):
  5415	
  5416	        loglevel = kwargs.get('loglevel', self.loglevel)
  5417	        use_scaled_srcmap = self.config['gtlike']['use_scaled_srcmap']
  5418	
  5419	        # Run gtsrcmaps
  5420	        kw = dict(scfile=self.data_files['scfile'],
  5421	                  expcube=self.files['ltcube'],
  5422	                  cmap=self.files['ccube'],
  5423	                  srcmdl=self.files['srcmdl'],
  5424	                  bexpmap=self.files['bexpmap'],
  5425	                  outfile=self.files['srcmap'],
  5426	                  irfs=self.config['gtlike']['irfs'],
  5427	                  wmap=self.files['wmap'],
  5428	                  evtype=self.config['selection']['evtype'],
  5429	                  rfactor=self.config['gtlike']['rfactor'],
  5430	                  #                   resample=self.config['resample'],
  5431	                  minbinsz=self.config['gtlike']['minbinsz'],
  5432	                  chatter=self.config['logging']['chatter'],
  5433	                  emapbnds='no')
  5434	
  5435	        set_edisp_kwargs('gtsrcmaps', self.config, kw)
  5436	
  5437	        if os.path.isfile(self.files['srcmap']) and not overwrite:
  5438	            self.logger.log(loglevel, 'Skipping gtsrcmaps.')
  5439	        elif use_scaled_srcmap:
  5440	            make_scaled_srcmap(self.roi,
  5441	                               self.config['gtlike']['srcmap_base'],
  5442	                               self.config['gtlike']['bexpmap_base'],
  5443	                               self.config['gtlike']['bexpmap_roi_base'],
  5444	                               self.files['bexpmap'],
  5445	                               self.files['bexpmap_roi'],
  5446	                               self.files['ccube'],
  5447	                               self.files['srcmap'])
  5448	        else:
  5449	            run_gtapp('gtsrcmaps', self.logger, kw, loglevel=loglevel)
  5450	
  5451	    def _create_binned_analysis(self, xmlfile=None, **kwargs):
  5452	
  5453	        loglevel = kwargs.get('loglevel', self.loglevel)
  5454	
  5455	        self.logger.log(loglevel, 'Creating BinnedAnalysis for component %s.',
  5456	                        self.name)
  5457	
  5458	        srcmdl_file = self.files['srcmdl']
  5459	        if xmlfile is not None:
  5460	            srcmdl_file = self.get_model_path(xmlfile)
  5461	
  5462	        # Create BinnedObs
  5463	        self.logger.debug('Creating BinnedObs')
  5464	        kw = dict(srcMaps=self.files['srcmap'], expCube=self.files['ltcube'],
  5465	                  binnedExpMap=self.files['bexpmap'],
  5466	                  irfs=self.config['gtlike']['irfs'])
  5467	        self.logger.debug(kw)
  5468	
  5469	        self._obs = ba.BinnedObs(**utils.unicode_to_str(kw))
  5470	
  5471	
  5472	        # Create BinnedAnalysis
  5473	        self.logger.debug('Creating BinnedAnalysis')
  5474	        kw = dict(srcModel=srcmdl_file,
  5475	                  optimizer='MINUIT',
  5476	                  wmap=self._files['wmap'],
  5477	                  convolve=self.config['gtlike']['convolve'],
  5478	                  resample=self.config['gtlike']['resample'],
  5479	                  minbinsz=self.config['gtlike']['minbinsz'],
  5480	                  resamp_fact=self.config['gtlike']['rfactor'])
  5481	
  5482	        set_edisp_kwargs('gtlike', self.config, kw)
  5483	        self.logger.debug(kw)
  5484	
  5485	        self._like = BinnedAnalysis(binnedData=self._obs,
  5486	                                    **utils.unicode_to_str(kw))
  5487	
  5488	#        print(self.like.logLike.use_single_fixed_map())
  5489	#        self.like.logLike.set_use_single_fixed_map(False)
  5490	#        print(self.like.logLike.use_single_fixed_map())
  5491	
  5492	        for s in self.config['gtlike']['edisp_disable']:
  5493	
  5494	            if not self.roi.has_source(s):
  5495	                continue
  5496	
  5497	            self.logger.debug('Disabling energy dispersion for %s', s)
  5498	            self.set_edisp_flag(s, False)
  5499	
  5500	        if hasattr(self._like.logLike, 'set_save_all_srcmaps'):
  5501	            self._like.logLike.set_save_all_srcmaps(True)
  5502	
  5503	        # Recompute fixed model weights
  5504	        self.logger.debug('Computing fixed weights')
  5505	        self.like.logLike.buildFixedModelWts()
  5506	        self.logger.debug('Updating source maps')
  5507	        if not self.config['gtlike']['use_external_srcmap']:
  5508	            self.like.logLike.saveSourceMaps(str(self.files['srcmap']))
  5509	
  5510	        # Apply exposure corrections
  5511	        self._scale_srcmap(self._src_expscale)
  5512	
  5513	    def _scale_srcmap(self, scale_map, check_header=True, names=None):
  5514	        """Apply exposure corrections to the source map file.
  5515	
1403:                self.config['gtlike']['edisp_disable']:
1404:            self.set_edisp_flag(src.name, True)
1730:    def set_edisp_flag(self, name, flag=True):
1737:            c.like[name].src.set_edisp_flag(flag)
4901:    def set_edisp_flag(self, name, flag=True):
4906:        self.like[name].src.set_edisp_flag(flag)
5492:        for s in self.config['gtlike']['edisp_disable']:
5498:            self.set_edisp_flag(s, False)

exec
/bin/zsh -lc "rg -n \"class BinnedLikeConfig|__init__\\(BinnedLikeConfig|BinnedLikeConfig self\" /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py | head -n 80 && nl -ba /Users/salim/anaconda3/envs/threeML/lib/python3.9/site-packages/fermitools/pyLikelihood.py | sed -n '4140,4220p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
4137:class BinnedLikeConfig(object):
4150:        __init__(BinnedLikeConfig self, bool computePointSources=True, bool applyPsfCorrections=True, bool performConvolution=True, bool resample=True, double resamp_factor=2, double minbinsz=0.1, Likelihood::PsfIntegConfig::PSFIntegType integ_type=adaptive, double psfEstimatorFtol=1e-3, double psfEstimatorPeakTh=1e-6, bool verbose=True, int edisp_val=0, bool use_single_fixed_map=True, bool use_linear_quadrature=False, bool save_all_srcmaps=False, bool use_single_psf=False, bool load_existing_srcmaps=True, bool delete_local_fixed=False) -> BinnedLikeConfig
4151:        __init__(BinnedLikeConfig self, BinnedLikeConfig other) -> BinnedLikeConfig
4157:        psf_integ_config(BinnedLikeConfig self) -> PsfIntegConfig
4158:        psf_integ_config(BinnedLikeConfig self) -> PsfIntegConfig
4163:        r"""set_computePointSources(BinnedLikeConfig self, bool val)"""
4167:        r"""set_edisp_val(BinnedLikeConfig self, int val)"""
4171:        r"""set_use_single_fixed_map(BinnedLikeConfig self, bool val)"""
4175:        r"""set_use_linear_quadrature(BinnedLikeConfig self, bool val)"""
4179:        r"""set_save_all_srcmaps(BinnedLikeConfig self, bool val)"""
4183:        r"""set_load_existing_srcmaps(BinnedLikeConfig self, bool val)"""
4187:        r"""set_delete_local_fixed(BinnedLikeConfig self, bool val)"""
4191:        r"""computePointSources(BinnedLikeConfig self) -> bool"""
4195:        r"""edisp_val(BinnedLikeConfig self) -> int"""
4199:        r"""edisp_bins(BinnedLikeConfig self) -> size_t"""
4203:        r"""drm_bins(BinnedLikeConfig self) -> size_t"""
4207:        r"""use_single_fixed_map(BinnedLikeConfig self) -> bool"""
4211:        r"""use_linear_quadrature(BinnedLikeConfig self) -> bool"""
4215:        r"""save_all_srcmaps(BinnedLikeConfig self) -> bool"""
4219:        r"""load_existing_srcmaps(BinnedLikeConfig self) -> bool"""
4223:        r"""delete_local_fixed(BinnedLikeConfig self) -> bool"""
  4140	    thisown = property(lambda x: x.this.own(), lambda x, v: x.this.own(v), doc="The membership flag")
  4141	    __repr__ = _swig_repr
  4142	
  4143	    @staticmethod
  4144	    def get_envars(integ_type, estimatorFtol, estimatorPeakTh, edisp_val, use_linear_quadrature, save_all_srcmaps, use_single_psf):
  4145	        r"""get_envars(Likelihood::PsfIntegConfig::PSFIntegType & integ_type, double & estimatorFtol, double & estimatorPeakTh, int & edisp_val, bool & use_linear_quadrature, bool & save_all_srcmaps, bool & use_single_psf)"""
  4146	        return _pyLikelihood.BinnedLikeConfig_get_envars(integ_type, estimatorFtol, estimatorPeakTh, edisp_val, use_linear_quadrature, save_all_srcmaps, use_single_psf)
  4147	
  4148	    def __init__(self, *args):
  4149	        r"""
  4150	        __init__(BinnedLikeConfig self, bool computePointSources=True, bool applyPsfCorrections=True, bool performConvolution=True, bool resample=True, double resamp_factor=2, double minbinsz=0.1, Likelihood::PsfIntegConfig::PSFIntegType integ_type=adaptive, double psfEstimatorFtol=1e-3, double psfEstimatorPeakTh=1e-6, bool verbose=True, int edisp_val=0, bool use_single_fixed_map=True, bool use_linear_quadrature=False, bool save_all_srcmaps=False, bool use_single_psf=False, bool load_existing_srcmaps=True, bool delete_local_fixed=False) -> BinnedLikeConfig
  4151	        __init__(BinnedLikeConfig self, BinnedLikeConfig other) -> BinnedLikeConfig
  4152	        """
  4153	        _pyLikelihood.BinnedLikeConfig_swiginit(self, _pyLikelihood.new_BinnedLikeConfig(*args))
  4154	
  4155	    def psf_integ_config(self, *args):
  4156	        r"""
  4157	        psf_integ_config(BinnedLikeConfig self) -> PsfIntegConfig
  4158	        psf_integ_config(BinnedLikeConfig self) -> PsfIntegConfig
  4159	        """
  4160	        return _pyLikelihood.BinnedLikeConfig_psf_integ_config(self, *args)
  4161	
  4162	    def set_computePointSources(self, val):
  4163	        r"""set_computePointSources(BinnedLikeConfig self, bool val)"""
  4164	        return _pyLikelihood.BinnedLikeConfig_set_computePointSources(self, val)
  4165	
  4166	    def set_edisp_val(self, val):
  4167	        r"""set_edisp_val(BinnedLikeConfig self, int val)"""
  4168	        return _pyLikelihood.BinnedLikeConfig_set_edisp_val(self, val)
  4169	
  4170	    def set_use_single_fixed_map(self, val):
  4171	        r"""set_use_single_fixed_map(BinnedLikeConfig self, bool val)"""
  4172	        return _pyLikelihood.BinnedLikeConfig_set_use_single_fixed_map(self, val)
  4173	
  4174	    def set_use_linear_quadrature(self, val):
  4175	        r"""set_use_linear_quadrature(BinnedLikeConfig self, bool val)"""
  4176	        return _pyLikelihood.BinnedLikeConfig_set_use_linear_quadrature(self, val)
  4177	
  4178	    def set_save_all_srcmaps(self, val):
  4179	        r"""set_save_all_srcmaps(BinnedLikeConfig self, bool val)"""
  4180	        return _pyLikelihood.BinnedLikeConfig_set_save_all_srcmaps(self, val)
  4181	
  4182	    def set_load_existing_srcmaps(self, val):
  4183	        r"""set_load_existing_srcmaps(BinnedLikeConfig self, bool val)"""
  4184	        return _pyLikelihood.BinnedLikeConfig_set_load_existing_srcmaps(self, val)
  4185	
  4186	    def set_delete_local_fixed(self, val):
  4187	        r"""set_delete_local_fixed(BinnedLikeConfig self, bool val)"""
  4188	        return _pyLikelihood.BinnedLikeConfig_set_delete_local_fixed(self, val)
  4189	
  4190	    def computePointSources(self):
  4191	        r"""computePointSources(BinnedLikeConfig self) -> bool"""
  4192	        return _pyLikelihood.BinnedLikeConfig_computePointSources(self)
  4193	
  4194	    def edisp_val(self):
  4195	        r"""edisp_val(BinnedLikeConfig self) -> int"""
  4196	        return _pyLikelihood.BinnedLikeConfig_edisp_val(self)
  4197	
  4198	    def edisp_bins(self):
  4199	        r"""edisp_bins(BinnedLikeConfig self) -> size_t"""
  4200	        return _pyLikelihood.BinnedLikeConfig_edisp_bins(self)
  4201	
  4202	    def drm_bins(self):
  4203	        r"""drm_bins(BinnedLikeConfig self) -> size_t"""
  4204	        return _pyLikelihood.BinnedLikeConfig_drm_bins(self)
  4205	
  4206	    def use_single_fixed_map(self):
  4207	        r"""use_single_fixed_map(BinnedLikeConfig self) -> bool"""
  4208	        return _pyLikelihood.BinnedLikeConfig_use_single_fixed_map(self)
  4209	
  4210	    def use_linear_quadrature(self):
  4211	        r"""use_linear_quadrature(BinnedLikeConfig self) -> bool"""
  4212	        return _pyLikelihood.BinnedLikeConfig_use_linear_quadrature(self)
  4213	
  4214	    def save_all_srcmaps(self):
  4215	        r"""save_all_srcmaps(BinnedLikeConfig self) -> bool"""
  4216	        return _pyLikelihood.BinnedLikeConfig_save_all_srcmaps(self)
  4217	
  4218	    def load_existing_srcmaps(self):
  4219	        r"""load_existing_srcmaps(BinnedLikeConfig self) -> bool"""
  4220	        return _pyLikelihood.BinnedLikeConfig_load_existing_srcmaps(self)

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedConfig; [print(x,BinnedConfig(edisp_bins=x).edisp_val(),BinnedConfig(edisp_bins=x).edisp_bins(),BinnedConfig(edisp_bins=x).drm_bins()) for x in [-3,-2,-1,0,1,2,3]]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 356ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
-3 -3 0 3
-2 -2 0 2
-1 -1 0 1
0 0 0 0
1 1 1 1
2 2 2 2
3 3 3 3

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedObs,BinnedAnalysis,BinnedConfig; w=\"data/runs/SN2017egm_W2\"; o=BinnedObs(srcMaps=w+\"/srcmaps.fits\",expCube=w+\"/ltcube.fits\",binnedExpMap=w+\"/bexpmap.fits\",irfs=\"P8R3_SOURCE_V3\"); c=BinnedConfig(edisp_bins=-2); l=BinnedAnalysis(o,w+\"/model.xml\",optimizer=\"NewMinuit\",config=c); print(\"config\",c.edisp_val(),c.edisp_bins(),c.drm_bins()); print(\"use_all\",l.logLike.use_edisp()); print(\"target\",l.model[\"SN2017egm\"].src.use_edisp(),\"gal\",l.model[\"GalDiffuse\"].src.use_edisp(),\"iso\",l.model[\"IsoDiffuse\"].src.use_edisp())'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 6397ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
config -2 0 2
use_all True
target True gal True iso True

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedObs,BinnedAnalysis,BinnedConfig; w=\"data/runs/SN2017egm_W2\"; o=BinnedObs(srcMaps=w+\"/srcmaps.fits\",expCube=w+\"/ltcube.fits\",binnedExpMap=w+\"/bexpmap.fits\",irfs=\"P8R3_SOURCE_V3\"); c=BinnedConfig(edisp_bins=-2); l=BinnedAnalysis(o,w+\"/model.xml\",optimizer=\"NewMinuit\",config=c); r1=l.fit(verbosity=0); t1=float(l.Ts(\"SN2017egm\")); l.model[\"SN2017egm\"].funcs[\"Spectrum\"].getParam(\"Index\").setFree(True); r2=l.fit(verbosity=0); t2=float(l.Ts(\"SN2017egm\")); p=l.model[\"SN2017egm\"].funcs[\"Spectrum\"].getParam(\"Index\"); print(\"fit1\",r1,\"ts1\",t1); print(\"fit2\",r2,\"ts2\",t2,\"idx\",p.value(),\"err\",p.error()); print(\"optclass\",type(l.optObject),[x for x in dir(l.optObject) if \"ret\" in x.lower() or \"stat\" in x.lower() or \"qual\" in x.lower()])'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 8319ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
fit1 27576.325581419653 ts1 26.79918365229969
fit2 27574.737459610144 ts2 30.129600440704962 idx -2.538060310986079 err 0.3014549282377386
optclass <class 'pyLikelihood.Optimizer'> ['getRetCode', 'stat']

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from UnbinnedAnalysis import UnbinnedObs,UnbinnedAnalysis; cases=[(\"data/runs/GRB090902B_fresh\",\"GRB090902B\"),(\"data/runs/EMPTYFIELD\",\"EMPTYFIELD\"),(\"data/runs/EMPTYFIELD_inj\",\"EMPTYFIELD\")];
for w,n in cases:
 o=UnbinnedObs(w+\"/diffrsp.fits\",w+\"/ft2.fits\",expMap=w+\"/expmap.fits\",expCube=w+\"/ltcube.fits\",irfs=\"P8R3_SOURCE_V3\"); l=UnbinnedAnalysis(o,w+\"/model.xml\",optimizer=\"NewMinuit\"); fit=l.fit(verbosity=0); print(w,\"fit\",fit,\"ret\",l.optObject.getRetCode(),\"stat\",l.optObject.stat(),\"TS\",float(l.Ts(n)),\"Npred\",float(l.NpredValue(n)))'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 11244ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
data/runs/GRB090902B_fresh fit 2091.6386645131897 ret 0 stat <pyLikelihood.Statistic; proxy of <Swig Object of type 'optimizers::Statistic *' at 0x11513a390> > TS 3164.5346041746034 Npred 334.685505552787
data/runs/EMPTYFIELD fit 141.3084233690339 ret 0 stat <pyLikelihood.Statistic; proxy of <Swig Object of type 'optimizers::Statistic *' at 0x115121060> > TS -8.02650339437605e-06 Npred 6.57265599484982e-06
data/runs/EMPTYFIELD_inj fit 213.1275874908169 ret 0 stat <pyLikelihood.Statistic; proxy of <Swig Object of type 'optimizers::Statistic *' at 0x11513a810> > TS 28.343239948321525 Npred 8.41350651963335

exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 PATH=/Users/salim/anaconda3/envs/threeML/bin:$PATH FERMI_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools FERMI_INST_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools EXTFILESSYS=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi TIMING_DIR=/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/jplephem CALDB=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb CALDBALIAS=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits CALDBCONFIG=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config CALDBROOT=/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb /Users/salim/anaconda3/envs/threeML/bin/python -c '"'from BinnedAnalysis import BinnedObs,BinnedAnalysis,BinnedConfig; w=\"data/runs/SN2017egm_W2\"; o=BinnedObs(srcMaps=w+\"/srcmaps.fits\",expCube=w+\"/ltcube.fits\",binnedExpMap=w+\"/bexpmap.fits\",irfs=\"P8R3_SOURCE_V3\"); c=BinnedConfig(edisp_bins=-2); l=BinnedAnalysis(o,w+\"/model.xml\",optimizer=\"NewMinuit\",config=c); r1=l.fit(verbosity=0); rc1=l.optObject.getRetCode(); t1=float(l.Ts(\"SN2017egm\")); l.model[\"SN2017egm\"].funcs[\"Spectrum\"].getParam(\"Index\").setFree(True); r2=l.fit(verbosity=0); rc2=l.optObject.getRetCode(); t2=float(l.Ts(\"SN2017egm\")); p=l.model[\"SN2017egm\"].funcs[\"Spectrum\"].getParam(\"Index\"); print(\"fit1\",r1,\"ret1\",rc1,\"ts1\",t1); print(\"fit2\",r2,\"ret2\",rc2,\"ts2\",t2,\"idx\",p.value(),\"err\",p.error(),\"edisp\",c.edisp_val(),c.drm_bins(),l.logLike.use_edisp())'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 7791ms:
OMP: Warning #179: Function Can't set size of /tmp file failed:
fit1 27576.325581419653 ret1 0 ts1 26.79918365229969
fit2 27574.737459610144 ret2 0 ts2 30.129600440704962 idx -2.538060310986079 err 0.3014549282377386 edisp -2 2 True

exec
/bin/zsh -lc "shasum -a 256 /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/data/posterior.npz 2>/dev/null; rg --files /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb | rg 'P8R3_SOURCE_V3|p8r3_source_v3' | sort | head -n 200" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 1246ms:
2cef0173af218c6aa3d644b5a477eae00b0079d7a11d1a911f897e33fcc56285  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits
db12b756f33d84153e3a3084d9833dafa68f51dbd3c2685c60c5bc9b129fa095  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/data/posterior.npz
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_EDISP.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_PSF.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_EDISP.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_PSF.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_EDISP.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
/Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_PSF.fits

exec
/bin/zsh -lc "nl -ba audits/M1b_engine/run1/make_manifest.sh | sed -n '1,180p' && nl -ba audits/M1b_engine/run1/SPEC.md | sed -n '35,90p' && nl -ba audits/M1b_engine/run1/MANIFEST.md | sed -n '1,120p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	#!/bin/zsh
     2	# Generate MANIFEST.md for the M1b run1 bundle: SHA256 of every audited
     3	# source, pinned input, and gate artifact; env identification; rerun commands.
     4	set -e
     5	cd /Users/salim/Desktop/Projects/RubinLAT
     6	RUN=audits/M1b_engine/run1
     7	PY=/Users/salim/anaconda3/envs/threeML/bin/python
     8	
     9	{
    10	echo "# M1b run1 — MANIFEST"
    11	echo
    12	echo "Generated: $(date -u '+%Y-%m-%dT%H:%M:%SZ') on $(hostname)"
    13	echo
    14	echo "## Environment"
    15	echo '```'
    16	echo "python: $($PY --version 2>&1)"
    17	$PY - <<'EOF'
    18	import importlib
    19	for m in ("fermitools", "astropy", "astroquery", "numpy"):
    20	    try:
    21	        mod = importlib.import_module(m)
    22	        print(f"{m}: {getattr(mod, '__version__', 'installed (no __version__)')}")
    23	    except ImportError:
    24	        print(f"{m}: MISSING")
    25	EOF
    26	echo "conda env: /Users/salim/anaconda3/envs/threeML"
    27	echo "FERMI refdata: share/fermitools/refdata (gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt)"
    28	echo "4FGL catalog: ../LAT_Localization_Systematics/data/gll_psc_v35.fit (DR4)"
    29	echo '```'
    30	echo
    31	echo "## Audited sources (SHA256)"
    32	echo '```'
    33	shasum -a 256 engine/*.py
    34	shasum -a 256 $RUN/SPEC.md $RUN/KNOWN_LIMITS.md $RUN/audit_prompt.txt
    35	echo '```'
    36	echo
    37	echo "## Pinned fixture inputs (SHA256)"
    38	echo '```'
    39	shasum -a 256 data/fetch/GRB090902B_fresh/ph_0000.fits data/fetch/GRB090902B_fresh/ft2.fits
    40	shasum -a 256 data/fetch/SN2017egm_W2/ph_0000.fits data/fetch/SN2017egm_W2/ft2.fits
    41	shasum -a 256 data/fetch/EMPTYFIELD_day/ph_0000.fits data/fetch/EMPTYFIELD_day/ft2.fits
    42	shasum -a 256 ../LAT_Localization_Systematics/data/gll_psc_v35.fit
    43	echo '```'
    44	echo
    45	echo "## Gate artifacts (SHA256)"
    46	echo '```'
    47	shasum -a 256 data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json
    48	shasum -a 256 data/runs/GRB090902B_fresh/rubinlat_report/report.json data/runs/SN2017egm_W2/rubinlat_report/report.json
    49	shasum -a 256 data/runs/AT2026wki/at2026wki_result.json 2>/dev/null || true
    50	echo '```'
    51	echo
    52	echo "## Gate values (verbatim)"
    53	echo '```json'
    54	for f in data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json; do
    55	  echo "--- $f"; cat $f; echo
    56	done
    57	echo '```'
    58	echo
    59	echo "## Rerun commands (each regenerates its gate.json from the pinned inputs)"
    60	echo '```'
    61	echo "PY=/Users/salim/anaconda3/envs/threeML/bin/python   # cwd = repo root"
    62	echo "\$PY -u engine/regress_grb090902b.py    # -> data/runs/GRB090902B_fresh/gate.json"
    63	echo "\$PY -u engine/regress_sn2017egm.py     # -> data/runs/SN2017egm_W2/gate.json"
    64	echo "\$PY -u engine/regress_emptyfield.py    # -> data/runs/EMPTYFIELD/gate.json"
    65	echo "\$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay"
    66	echo "\$PY -u engine/search_at2026wki.py      # user-requested target"
    67	echo "NOTE: regress reruns reuse cached chain products in data/runs/<fixture>/;"
    68	echo "for a from-scratch rerun delete the run dir first (fetch dirs are the pinned inputs)."
    69	echo '```'
    70	echo
    71	echo "## Run logs preserved in run dirs"
    72	echo '```'
    73	ls -la data/runs/SN2017egm_W2/*.log data/runs/EMPTYFIELD/*.log data/runs/GRB090902B_fresh/*.log 2>/dev/null | awk '{print $NF, $5}'
    74	echo '```'
    75	} > $RUN/MANIFEST.md
    76	echo "MANIFEST written: $RUN/MANIFEST.md ($(wc -l < $RUN/MANIFEST.md) lines)"
    35	
    36	## Exit-criterion mapping
    37	
    38	| §9 criterion | Where checked | Artifact |
    39	|---|---|---|
    40	| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], pinned window | `regress_sn2017egm.py` | `data/runs/SN2017egm_W2/gate.json` |
    41	| 090902B TS ≥ 1000 | `regress_grb090902b.py` | `data/runs/GRB090902B_fresh/gate.json` |
    42	| 090902B refined position ≤ 0.1° from XRT | same (TS-map refinement) | same |
    43	| empty-field UL, converged fit | `regress_emptyfield.py` stage (a) | `data/runs/EMPTYFIELD/gate.json` |
    44	| injected 3×UL recovered TS ≥ 25 | `regress_emptyfield.py` stage (b) | same |
    45	| input hashes pinned | MANIFEST.md SHA256 of every fetched input + product | `MANIFEST.md` |
    46	
    47	## Audit question
    48	
    49	Does `engine/` meet the §9 M1b exit criteria on the pinned fixtures, with every
    50	quoted number backed by an on-disk artifact listed in MANIFEST.md? Specifically:
    51	(1) are the four gate.json files genuine machine-checked results of the stated
    52	commands (rerun commands in MANIFEST.md), (2) are the gate implementations
    53	faithful to the criteria (no threshold softening beyond the documented
    54	KNOWN_LIMITS), (3) is the physics of each chain sound (selection, ltcube zmax
    55	consistency, IRF choice, diffuse handling, injection methodology), and (4) are
    56	the deviations in KNOWN_LIMITS.md acceptable for an M1b (archival engine)
    57	milestone or must any be fixed before PASS?
     1	# M1b run1 — MANIFEST
     2	
     3	Generated: 2026-07-31T17:21:35Z on 6e-28-3b-95-e9-b7.wlan.lsu.edu
     4	
     5	## Environment
     6	```
     7	python: Python 3.9.20
     8	fermitools: installed (no __version__)
     9	astropy: 6.0.1
    10	astroquery: 0.4.7
    11	numpy: 1.26.4
    12	conda env: /Users/salim/anaconda3/envs/threeML
    13	FERMI refdata: share/fermitools/refdata (gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt)
    14	4FGL catalog: ../LAT_Localization_Systematics/data/gll_psc_v35.fit (DR4)
    15	```
    16	
    17	## Audited sources (SHA256)
    18	```
    19	aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
    20	db564bbf6d417f965a64557b4ce85f03a4a944f183134d1e39fd00f918b68109  engine/fetch.py
    21	e2a918399b466596504e10f1583c540f494e7dc1c9cdd1a5140797325fc0d5b2  engine/prep.py
    22	8e364685c4473f1723b2469b000e581a0316bc458515edc85a8bc0cc9be5cde0  engine/regress_emptyfield.py
    23	3c0d050bccfa118de40544081dfd446124149bd83afc930eeba710dd5cf691fa  engine/regress_grb090902b.py
    24	8da14d4baedfb99c84f02702de883c6965675988ff9193c8b51d3e9f07029efa  engine/regress_sn2017egm.py
    25	fb6b2dc8b4e54894b3c4914ec69b4df4ebefc9091fc30a4aea33100eddf0ac61  engine/rubinlat_run.py
    26	0eed1a8535fa29042a553be46786ee04fc04c4be2fdca3949ccbd36f97afab67  engine/rubinlat_search.py
    27	6de9c85c5311b0545a07fb3fdab204406da8bb08f0164783ade72c1ffec7f3d4  engine/search_at2026wki.py
    28	f503d891ed8e6bb848807c6de2bf8b52d8493c1a359e186b38041ec3e487ce78  audits/M1b_engine/run1/SPEC.md
    29	c1713445c5b5e0ae8592228568f0e2622369aabf1e49d8848844218129028132  audits/M1b_engine/run1/KNOWN_LIMITS.md
    30	17a986e2cdf0b64e35c2bb0e834fd0bce1046a565465763dd1248976db0fd11d  audits/M1b_engine/run1/audit_prompt.txt
    31	```
    32	
    33	## Pinned fixture inputs (SHA256)
    34	```
    35	1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
    36	cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
    37	680d340adf275a5267e5ece350c2690b3ee4131ed8fd7f0fe9c95faa7e025f0d  data/fetch/SN2017egm_W2/ph_0000.fits
    38	e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits
    39	23737cf1fa761622679600d1f0b0ea066805de2767ac5c565d1e2aca13e9c235  data/fetch/EMPTYFIELD_day/ph_0000.fits
    40	20ea78592b997feab646265b9051a39671d5a43a6e38ab83f3ab6165dc384c52  data/fetch/EMPTYFIELD_day/ft2.fits
    41	e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  ../LAT_Localization_Systematics/data/gll_psc_v35.fit
    42	```
    43	
    44	## Gate artifacts (SHA256)
    45	```
    46	7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
    47	5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
    48	0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
    49	092b9d9fbab74162718f5920b31913cbeb11a20808b18511c96392d3b08ca5de  data/runs/GRB090902B_fresh/rubinlat_report/report.json
    50	6559d733d31d7637761ba21a2ee2f7c66ca291020c0c7270f6d9d822254be463  data/runs/SN2017egm_W2/rubinlat_report/report.json
    51	ee6ecd5094cf40975c3d0c0e48522bd37d9846a952b3bbe8b572ddeac6e15be6  data/runs/AT2026wki/at2026wki_result.json
    52	```
    53	
    54	## Gate values (verbatim)
    55	```json
    56	--- data/runs/GRB090902B_fresh/gate.json
    57	{"gate": "PASS", "ts": 3164.5346041746034, "ts_threshold": 1000.0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 1906.5570068359375, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "source": "fresh_ssc_fetch"}
    58	--- data/runs/SN2017egm_W2/gate.json
    59	{"gate": "PASS", "ts": 30.129600440704962, "index": -2.538060310986079, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051]}
    60	--- data/runs/EMPTYFIELD/gate.json
    61	{"gate": "PASS", "ts_empty": -8.02650339437605e-06, "ul95": 7.80000486793269e-07, "ts_injected": 28.343239948321525, "n_injected": 10, "inj_flux_factor": 3.0}
    62	```
    63	
    64	## Rerun commands (each regenerates its gate.json from the pinned inputs)
    65	```
    66	PY=/Users/salim/anaconda3/envs/threeML/bin/python   # cwd = repo root
    67	$PY -u engine/regress_grb090902b.py    # -> data/runs/GRB090902B_fresh/gate.json
    68	$PY -u engine/regress_sn2017egm.py     # -> data/runs/SN2017egm_W2/gate.json
    69	$PY -u engine/regress_emptyfield.py    # -> data/runs/EMPTYFIELD/gate.json
    70	$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay
    71	$PY -u engine/search_at2026wki.py      # user-requested target
    72	NOTE: regress reruns reuse cached chain products in data/runs/<fixture>/;
    73	for a from-scratch rerun delete the run dir first (fetch dirs are the pinned inputs).
    74	```
    75	
    76	## Run logs preserved in run dirs
    77	```
    78	data/runs/EMPTYFIELD/regress.log 3678
    79	data/runs/EMPTYFIELD/regress_run2_profileUL.log 7173
    80	data/runs/GRB090902B_fresh/regress2.log 1838
    81	data/runs/SN2017egm_W2/regress.log 12681
    82	data/runs/SN2017egm_W2/regress_run2_ts19.9.log 941
    83	```

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.table import Table; from astropy.coordinates import SkyCoord; import astropy.units as u; t=Table.read(\"../LAT_Localization_Systematics/data/gll_psc_v35.fit\",hdu=\"LAT_Point_Source_Catalog\"); c=SkyCoord(150*u.deg,55*u.deg); s=SkyCoord(t[\"RAJ2000\"],t[\"DEJ2000\"],unit=\"deg\"); d=c.separation(s).deg; idx=d.argsort()[:8]; ks=[\"Source_Name\",\"RAJ2000\",\"DEJ2000\",\"CLASS1\",\"SpectrumType\",\"Signif_Avg\",\"Flux1000\"]; [(print(float(d[i]),{k:str(t[i][k]).strip() for k in ks if k in t.colnames})) for i in idx]'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 418ms:
0.5083233118057251 {'Source_Name': '4FGL J0957.6+5523', 'RAJ2000': '149.4161', 'DEJ2000': '55.3838', 'CLASS1': 'fsrq', 'SpectrumType': 'LogParabola', 'Signif_Avg': '210.69171', 'Flux1000': '1.0088313e-08'}
2.3276796340942383 {'Source_Name': '4FGL J0959.1+5719', 'RAJ2000': '149.792', 'DEJ2000': '57.3248', 'CLASS1': '', 'SpectrumType': 'PowerLaw', 'Signif_Avg': '2.9383469', 'Flux1000': '5.3597404e-11'}
2.3892617225646973 {'Source_Name': '4FGL J1015.6+5553', 'RAJ2000': '153.9105', 'DEJ2000': '55.8893', 'CLASS1': 'fsrq', 'SpectrumType': 'PowerLaw', 'Signif_Avg': '11.888984', 'Flux1000': '1.703982e-10'}
2.4274606704711914 {'Source_Name': '4FGL J0944.2+5557', 'RAJ2000': '146.069', 'DEJ2000': '55.9659', 'CLASS1': 'bll', 'SpectrumType': 'LogParabola', 'Signif_Avg': '5.9423685', 'Flux1000': '1.1068111e-10'}
3.0749244689941406 {'Source_Name': '4FGL J1019.3+5625', 'RAJ2000': '154.844', 'DEJ2000': '56.4189', 'CLASS1': '', 'SpectrumType': 'PowerLaw', 'Signif_Avg': '5.1780515', 'Flux1000': '5.6013756e-11'}
3.277204990386963 {'Source_Name': '4FGL J0944.6+5729', 'RAJ2000': '146.1738', 'DEJ2000': '57.4955', 'CLASS1': '', 'SpectrumType': 'PowerLaw', 'Signif_Avg': '5.5083375', 'Flux1000': '7.405669e-11'}
3.5769357681274414 {'Source_Name': '4FGL J0945.7+5759', 'RAJ2000': '146.432', 'DEJ2000': '57.9871', 'CLASS1': 'bll', 'SpectrumType': 'LogParabola', 'Signif_Avg': '14.2344055', 'Flux1000': '2.7571997e-10'}
3.6134564876556396 {'Source_Name': '4FGL J0949.7+5819', 'RAJ2000': '147.4368', 'DEJ2000': '58.3283', 'CLASS1': 'bcu', 'SpectrumType': 'PowerLaw', 'Signif_Avg': '13.199801', 'Flux1000': '2.2433226e-10'}

exec
/bin/zsh -lc "rg --files | rg 'PROFILE_SN|profile_sn|profiles' | sort && rg -n \"PROFILE_SN|zmax|edisp|gal|free_radius|roi|fgl|SN2017egm\" code engine notes PROJECT_BRIEF.md --glob '*.yaml' --glob '*.yml' --glob '*.py' --glob '*.md' | head -n 260" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
code/manifests/PROFILE_SN-r1.yaml
notes/sn2017egm_regression_target.md:14:## 1. Position and host galaxy
notes/sn2017egm_regression_target.md:22:Host galaxy — verbatim (Sect. 1):
notes/sn2017egm_regression_target.md:24:> "The host galaxy of SN 2017egm (NGC 3191) is a massive, metal-rich spiral galaxy, in contrast with most Type I SLSNe, which are mostly found in metal-poor dwarf galaxies (Nicholl et al., 2017)."
notes/sn2017egm_regression_target.md:70:> "we used the science tools parameter edisp_bins = −2."
notes/sn2017egm_regression_target.md:199:Li et al. (2026) headline numbers for context (from their abstract, verbatim, and arXiv HTML): "a transient γ-ray source appearing about 2 months after this event and lasting a few months. Monte Carlo simulations show that the γ-ray signal has a global significance of at least 4σ". Their config: 0.5–500 GeV, P8R3_SOURCE_V3 (evclass=128, evtype=3), zmax=100°, 14°×14° ROI, TS≈29.6–30.1 in a window 2017-07-23 → 2017-11-23. (HTML-summarization retrieval; verbatim wording UNVERIFIED, but Γ, energy range, and 0.18° r95 independently corroborated by the A&A paper's Sects. 3.3–3.4.)
notes/sn2017egm_regression_target.md:225:- Energy: **0.1–100 GeV**; 8 energy bins/decade; `edisp_bins=-2`.
notes/sn2017egm_regression_target.md:226:- Events: **P8R3 SOURCE** (evclass=128). Summed likelihood, 4 components: PSF1/PSF2/PSF3 in 0.1–1 GeV with **zmax=90°**; all event types (evtype=3) in 1–100 GeV with **zmax=105°**.
code/vendor/lat_loc/add_4fgl.py:15:    never biases the GRB centroid.  Use exact_shapes=True to write the catalog's
code/vendor/lat_loc/add_4fgl.py:21:    add_4fgl_sources(
code/vendor/lat_loc/add_4fgl.py:23:        ra=41.928, dec=7.727, roi_radius=15.0,
code/vendor/lat_loc/add_4fgl.py:24:        base_sources=[grb_source_xml, gal_template_xml, iso_template_xml],
code/vendor/lat_loc/add_4fgl.py:25:        out_xml="model_with_4fgl.xml",
code/vendor/lat_loc/add_4fgl.py:53:def select_4fgl(catalog_fits, ra, dec, roi_radius):
code/vendor/lat_loc/add_4fgl.py:54:    """Return the catalog rows within roi_radius (deg) of (ra, dec)."""
code/vendor/lat_loc/add_4fgl.py:59:    return t[sep <= roi_radius], sep[sep <= roi_radius]
code/vendor/lat_loc/add_4fgl.py:62:def build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
code/vendor/lat_loc/add_4fgl.py:63:                       free_radius=0.0, exclude_radius=0.0):
code/vendor/lat_loc/add_4fgl.py:66:    free_radius : norms of sources within this radius (deg) are left free
code/vendor/lat_loc/add_4fgl.py:72:    sel, sep = select_4fgl(catalog_fits, ra, dec, roi_radius)
code/vendor/lat_loc/add_4fgl.py:87:                                  free_norm=(d <= free_radius)))
code/vendor/lat_loc/add_4fgl.py:92:def add_4fgl_sources(catalog_fits, ra, dec, roi_radius, base_sources, out_xml,
code/vendor/lat_loc/add_4fgl.py:93:                      free_radius=0.0, exclude_radius=0.0, title="GRB + 4FGL-DR4"):
code/vendor/lat_loc/add_4fgl.py:98:    blocks, n4fgl = build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
code/vendor/lat_loc/add_4fgl.py:99:                                      free_radius=free_radius,
code/vendor/lat_loc/add_4fgl.py:105:    return n4fgl
code/vendor/lat_loc/add_4fgl.py:114:    p.add_argument("--roi", type=float, default=15.0)
code/vendor/lat_loc/add_4fgl.py:117:    sel, sep = select_4fgl(args.catalog_fits, args.ra, args.dec, args.roi)
code/vendor/lat_loc/add_4fgl.py:118:    print(f"4FGL-DR4 sources within {args.roi}° of ({args.ra}, {args.dec}): {len(sel)}")
code/vendor/lat_loc/add_4fgl.py:119:    blocks, kept = build_4fgl_blocks(args.catalog_fits, args.ra, args.dec, args.roi,
code/vendor/lat_loc/add_4fgl.py:120:                                     free_radius=args.free_radius)
PROJECT_BRIEF.md:117:            YAML manifest [F10] (energy range, evclass/evtype, zmax, IRFs, diffuse+4FGL
PROJECT_BRIEF.md:122:              PROFILE_SN-r1:  binned, long windows, fermipy-style (SN 2017egm-paper-
PROJECT_BRIEF.md:123:                like); PROFILE_SN-r2 (adds PSF-type partitioning) is a tracked
PROJECT_BRIEF.md:220:  Exit (all machine-checked, golden JSON): SN 2017egm/PROFILE_SN TS ∈ [20,40] with
engine/regress_sn2017egm.py:26:FETCH = ENGINE.parent / "data" / "fetch" / "SN2017egm_W2"
engine/regress_sn2017egm.py:27:WD = ENGINE.parent / "data" / "runs" / "SN2017egm_W2"
engine/regress_sn2017egm.py:32:    # Paper-exact W2 recipe (A&A 709 A229 Sect. 3.3): zmax=100 single band
engine/regress_sn2017egm.py:33:    # (Li et al. config), edisp_bins=-2, Gal diffuse norm FROZEN at the
engine/regress_sn2017egm.py:36:    prep = prep_sn(WD, "SN2017egm", RA, DEC, MET1, MET2,
engine/regress_sn2017egm.py:38:                   zmax=100.0, edisp_bins=-2, gal_norm=0.89,
engine/regress_sn2017egm.py:39:                   free_radius=0.0, free_sources=("4FGL J1015.0+4926",))
engine/regress_sn2017egm.py:43:    rep = run_search(WD, RA, DEC, T0_MET, name="SN2017egm", channel="sn")
engine/prep.py:18:TS in [20, 40] accordingly): no PSF-type summed likelihood; one zmax=90 cut for
engine/prep.py:19:the whole band (paper: 90 below / 105 above 1 GeV); no edisp unless BinnedConfig
engine/prep.py:29:GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
engine/prep.py:30:ISO_SOURCE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
engine/prep.py:66:def _gal_block(norm: float | None = None):
engine/prep.py:104:             roi: float = 12.0, force: bool = False) -> dict:
engine/prep.py:112:               ra=ra, dec=dec, rad=roi,
engine/prep.py:114:               emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
engine/prep.py:121:               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
engine/prep.py:129:               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=105.0)
engine/prep.py:132:               [_target_block(name, ra, dec), _gal_block(), _iso_block()],
engine/prep.py:134:    _write_xml(wd / "model_nogrb.xml", [_gal_block(), _iso_block()],
engine/prep.py:147:               irfs=IRF, srcrad=roi + 10, nlong=120, nlat=120, nenergies=20)
engine/prep.py:158:            enumbins: int = 24, zmax: float = 100.0,
engine/prep.py:159:            fgl_radius: float = 15.0, free_radius: float = 3.0,
engine/prep.py:160:            gal_norm: float | None = None, free_sources: tuple = (),
engine/prep.py:161:            edisp_bins: int = -2,
engine/prep.py:163:    """gal_norm: None -> Gal diffuse norm free; value -> frozen (paper W2: 0.89).
engine/prep.py:164:    free_sources: 4FGL names whose norms are freed regardless of free_radius.
engine/prep.py:165:    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
engine/prep.py:168:    from add_4fgl import build_4fgl_blocks
engine/prep.py:179:               emin=100.0, emax=1e5, zmax=zmax, evclass=128, evtype=3)
engine/prep.py:184:               roicut="no")
engine/prep.py:192:               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=zmax)
engine/prep.py:204:        # must cover every model source (fgl_radius) + PSF margin, else
engine/prep.py:207:               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
engine/prep.py:213:              _gal_block(gal_norm), _iso_block()]
engine/prep.py:214:    fgl_blocks, n4fgl = build_4fgl_blocks(str(FGL_CATALOG), ra, dec, fgl_radius,
engine/prep.py:215:                                          free_radius=free_radius,
engine/prep.py:218:        fgl_blocks = [
engine/prep.py:222:            for b in fgl_blocks]
engine/prep.py:223:    _write_xml(wd / "model.xml", blocks + fgl_blocks, f"{name} + 4FGL-DR4")
engine/prep.py:230:               edisp_bins=edisp_bins, ptsrc="yes")
engine/prep.py:232:    meta = dict(status="ok", n_events=n, n_4fgl=n4fgl, wd=str(wd), channel="sn",
engine/prep.py:233:                npix=npix, binsz=binsz, enumbins=enumbins, zmax=zmax,
engine/prep.py:234:                edisp_bins=edisp_bins, gal_norm=gal_norm,
notes/archive/PROJECT_BRIEF_v1.md:19:  - **Fink** — LSST REST (`api.lsst.fink-portal.org`) + Kafka livestream with topic-per-filter (e.g. `fink_sn_near_galaxy_candidate_lsst`), `fink-client` python, 7-day replayable queue (doc.lsst.fink-broker.org).
notes/archive/PROJECT_BRIEF_v1.md:20:  - **ALeRCE** — simplest REST + classifier probabilities (stamp: SN/AGN/VS/asteroid/bogus; lightcurve taxonomy), `pip install alerce` (alerce.readthedocs.io).
engine/rubinlat_search.py:172:    # honor the prep's energy-dispersion setting (paper: edisp_bins=-2)
engine/rubinlat_search.py:176:        eb = _json.loads((wd / "prep_meta.json").read_text()).get("edisp_bins", 0)
engine/rubinlat_search.py:179:            config = BinnedConfig(edisp_bins=int(eb))
engine/rubinlat_run.py:9:Windows (per PROFILE_GRB-r1 / PROFILE_SN-r1):
code/rubinlat/identity.py:59:PROFILE_RELEASES = ("PROFILE_GRB-r1", "PROFILE_SN-r1")
code/rubinlat/manifests.py:30:    """Load + validate a manifest by profile release name (e.g. 'PROFILE_SN-r1').
code/vendor/lat_loc/localize_validated.py:27:GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
code/vendor/lat_loc/localize_validated.py:28:ISO_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
code/vendor/lat_loc/localize_validated.py:82:def add_4fgl(model_path, ra, dec, out_path, src_radius_deg=18.0):
code/vendor/lat_loc/localize_validated.py:83:    """Append frozen 4FGL-DR4 point sources within src_radius_deg (gtburst roi+8=18),
code/vendor/lat_loc/localize_validated.py:84:    read directly from the catalog FITS (no fermipy) via the project's add_4fgl module."""
code/vendor/lat_loc/localize_validated.py:87:    from add_4fgl import build_4fgl_blocks
code/vendor/lat_loc/localize_validated.py:88:    blocks, n = build_4fgl_blocks(CATALOG_FITS, ra, dec, src_radius_deg, exclude_radius=0.1)
code/vendor/lat_loc/localize_validated.py:133:               gal_norm=gv, gal_pegged=bool(abs(gv - gmin) < 1e-3 or abs(gv - gmax) < 1e-3))
code/vendor/lat_loc/localize_validated.py:210:    n4 = add_4fgl(work_dir / "model_base.xml", seed_ra, seed_dec, work_dir / "model.xml")
code/vendor/lat_loc/localize_validated.py:240:        burst=burst, method=method, flags=flags, n_4fgl=n4,
code/vendor/lat_loc/localize_validated.py:244:        gal_norm=fit["gal_norm"], gal_pegged=fit["gal_pegged"], fit_retcode=fit["retcode"],
code/rubinlat/store.py:282:        if (channel == "SN") != profile_release.startswith("PROFILE_SN"):
code/vendor/PROVENANCE.md:17:`localize_validated.py` + `add_4fgl.py` read large fermitools refdata that is
code/vendor/PROVENANCE.md:25:The vendored *code* is complete (add_4fgl.py included); these DATA files are
code/tests/test_run2_hardening.py:23:    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
code/tests/test_run2_hardening.py:24:    "catalog_versions": {"4fgl": "DR4"}}
code/tests/test_run2_hardening.py:37:            "logical_id": {"event": _EVREF, "channel": "SN", "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
code/tests/test_run2_hardening.py:50:                             "analysis_manifest_versions": ["PROFILE_SN-r1/1"]}}
code/tests/test_run2_hardening.py:129:    lid = s.ensure_job("OBJ", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_run2_hardening.py:179:    v = manifests.version_of("PROFILE_SN-r1")
code/tests/test_run2_hardening.py:180:    assert v.startswith("PROFILE_SN-r1/1+") and len(v.split("+")[1]) == 12
code/manifests/PROFILE_SN-r1.yaml:1:# Analysis manifest PROFILE_SN-r1, version 1  (PROJECT_BRIEF v8 §3/§4)
code/manifests/PROFILE_SN-r1.yaml:7:# PROFILE_SN-r2 (tracked) adds the partitioning.
code/manifests/PROFILE_SN-r1.yaml:8:manifest_version: "PROFILE_SN-r1/1"
code/manifests/PROFILE_SN-r1.yaml:17:  zmax_deg: 90.0          # conservative single value (paper: 90 below 1 GeV, 105 above)
code/manifests/PROFILE_SN-r1.yaml:18:  roi_deg: 15.0
code/manifests/PROFILE_SN-r1.yaml:23:  edisp_bins: -2
code/manifests/PROFILE_SN-r1.yaml:26:  roicut: false
code/manifests/PROFILE_SN-r1.yaml:32:    galactic: {template: gll_iem_v07, norm_free: true}
code/manifests/PROFILE_SN-r1.yaml:66:    - {field: event_selection.zmax_deg, r1: 90.0,
code/manifests/PROFILE_SN-r1.yaml:68:       reason: "r1 uses a single conservative zmax=90; the split zmax is bound to r2 PSF partitioning"}
code/tests/test_identity.py:15:    "analysis_manifest_version": "PROFILE_SN-r1/1",
code/tests/test_identity.py:16:    "catalog_versions": {"4fgl": "DR4"},
code/tests/test_identity.py:56:    ("analysis_manifest_version", "PROFILE_SN-r1/2"),
code/tests/test_identity.py:66:    changed["catalog_versions"] = {"4fgl": "DR5"}
code/tests/test_identity.py:85:    j = identity.logical_job_str("31004", 0, "SN", "PROFILE_SN-r1", "SN_W2")
code/tests/test_identity.py:86:    assert j == "31004/0/SN/PROFILE_SN-r1/SN_W2"
code/tests/test_identity.py:88:        identity.logical_job_str("31004", 0, "SN", "PROFILE_SN-r1", "SN_W9")
code/tests/test_schemas.py:37:    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
code/tests/test_schemas.py:38:    "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07"},
code/tests/test_schemas.py:43:                   "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
code/tests/test_schemas.py:77:                     "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
code/tests/test_vertical_slice.py:79:                        "PROFILE_SN-r1", "SN_W1")
code/tests/test_vertical_slice.py:86:        "analysis_manifest_version": "PROFILE_SN-r1/1",
code/tests/test_vertical_slice.py:87:        "catalog_versions": {"4fgl": "DR4", "gal_diffuse": "gll_iem_v07",
code/tests/test_vertical_slice.py:111:                       "profile_release": "PROFILE_SN-r1", "window_slot": "SN_W1"},
code/tests/test_vertical_slice.py:151:                         "analysis_manifest_versions": ["PROFILE_SN-r1/1"]},
code/tests/test_observability.py:35:    lid = st.ensure_job("obj", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_observability.py:40:        "analysis_manifest_version": "PROFILE_SN-r1/1", "catalog_versions": {}})
code/tests/test_manifests.py:12:@pytest.mark.parametrize("name", ["PROFILE_GRB-r1", "PROFILE_SN-r1"])
code/tests/test_manifests.py:24:    m = manifests.load("PROFILE_SN-r1")
code/tests/test_manifests.py:32:    src = yaml.safe_load((manifests.MANIFEST_DIR / "PROFILE_SN-r1.yaml").read_text())
code/tests/test_manifests.py:34:    p = tmp_path / "PROFILE_SN-r1.yaml"
code/tests/test_manifests.py:39:    assert release != "PROFILE_SN-r1"  # the loader's extra check is what rejects it
code/tests/test_manifests.py:43:    m = manifests.load("PROFILE_SN-r1")
code/tests/test_manifests.py:51:    m = manifests.load("PROFILE_SN-r1")
code/tests/test_store_scheduler.py:18:    "data_snapshot_sha256": "b" * 64, "analysis_manifest_version": "PROFILE_SN-r1/1",
code/tests/test_store_scheduler.py:19:    "catalog_versions": {"4fgl": "DR4"},
code/tests/test_store_scheduler.py:107:        st.ensure_job("ghost", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:113:    la = st.ensure_job("A", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:114:    lb = st.ensure_job("B", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:125:    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:143:    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:154:    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:171:    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:182:    lid = st.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:198:    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/tests/test_store_scheduler.py:235:    lid = s.ensure_job("31004", 0, "SN", "PROFILE_SN-r1", "SN_W1")
code/manifests/PROFILE_GRB-r1.yaml:15:  zmax_deg: 105.0
code/manifests/PROFILE_GRB-r1.yaml:16:  roi_deg: 12.0
code/manifests/PROFILE_GRB-r1.yaml:19:  roicut: true
code/manifests/PROFILE_GRB-r1.yaml:25:    galactic: {template: gll_iem_v07, norm_free: true,

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'import sys; sys.path.insert(0,\"engine\"); import connector as c; tests=[(\"case_ok\",[{\"i:midpointMjdTai\":61217.5,\"i:ra\":1.2,\"i:dec\":3.4}]),(\"nullable_epoch\",[{\"i:midpointMjdTai\":None,\"mjd\":61217.5,\"i:ra\":1.2,\"i:dec\":3.4}]),(\"nullable_latest_pos\",[{\"mjd\":1,\"ra\":1,\"dec\":2},{\"mjd\":2,\"ra\":None,\"dec\":None}])];
for n,rows in tests:
 try: print(n,c._parse_rows(rows,\"x\",\"b\"))
 except Exception as e: print(n,type(e).__name__,str(e));
print(\"BROKERS\",sorted(c.BROKERS))'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 118ms:
case_ok AlertTarget(name='x', ra=1.2, dec=3.4, t0_mjd=61217.5, channel='sn', broker='b', classification='', meta={'matched_keys': {'ra': 'i:ra', 'dec': 'i:dec', 'epoch': 'i:midpointMjdTai', 'classification': None}, 'n_alerts': 1})
nullable_epoch TypeError float() argument must be a string or a number, not 'NoneType'
nullable_latest_pos TypeError float() argument must be a string or a number, not 'NoneType'
BROKERS ['alerce', 'fink-lsst', 'fink-ztf', 'lasair']

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/envs/threeML/bin/python -c 'from astropy.time import Time; m=61217.422; naive=(m-51910.0)*86400.; physical=(Time(m,format=\"mjd\",scale=\"tai\")-Time(\"2001-01-01T00:00:00\",scale=\"utc\")).sec; utc=Time(m,format=\"mjd\",scale=\"tai\").utc; print(\"naive\",naive,\"physical_MET_like\",physical,\"delta_s\",naive-physical,\"utc\",utc.isot); print(\"current_leap_offset_s\",(Time(m,format=\"mjd\",scale=\"tai\")-Time(m,format=\"mjd\",scale=\"utc\")).sec)'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 370ms:
WARNING: CacheMissingWarning: Not clearing data from cache - problem arose PermissionError: [Errno 1] Operation not permitted: '/Users/salim/.astropy/cache/download/url/rmtree-9x6mtpqo' [astropy.utils.data]
WARNING: CacheMissingWarning: Not clearing data from cache - problem arose PermissionError: [Errno 1] Operation not permitted: '/Users/salim/.astropy/cache/download/url/rmtree-imhlwx80' [astropy.utils.data]
naive 804161260.7999998 physical_MET_like 804161228.7999998 delta_s 32.0 utc 2026-06-26T10:07:03.800
current_leap_offset_s -36.99999999999779

codex
The numerical results themselves are authentic: independent read-only likelihood reconstructions reproduce GRB TS 3164.5346, SN TS 30.1296/Γ 2.5381 with energy dispersion active, empty TS ≈0 and injected TS 28.3432; optimizer return codes are 0. The audit still fails at the milestone level because some required conditions are not machine-enforced, several scientific inputs/intermediates are unpinned, and the “empty field”/UL history exposes an undisclosed outcome-determining iteration.
exec
/bin/zsh -lc "nl -ba AUDIT_PROTOCOL.md | sed -n '1,180p' && nl -ba audits/M1b_engine/run1/KNOWN_LIMITS.md | sed -n '1,120p' && ls /Users/salim/anaconda3/envs/threeML/conda-meta/fermitools-*.json 2>/dev/null && shasum -a 256 code/vendor/lat_loc/add_4fgl.py" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	# Audit protocol — Codex gate on every milestone (v3)
     2	
     3	v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
     4	(per-run immutability; concrete background invocation).
     5	
     6	**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**
     7	
     8	## Per-run immutable bundles [N7]
     9	
    10	Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
    11	audit starts (fixes go into the working tree and the NEXT run's bundle — never back
    12	into an audited run):
    13	
    14	1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
    15	   PROJECT_BRIEF §9**, plus the audit question.
    16	2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
    17	3. The artifacts (or, for docs audited in place, their exact paths — pinned by hash).
    18	4. `MANIFEST.md` — SHA256 of every audited file and every input/config; exact rerun
    19	   commands for every claimed result; environment identification (conda-lock hash /
    20	   container tag, fermitools + key package versions); paths to raw outputs backing
    21	   every quoted number.
    22	5. `codex_findings.md` — written into the run directory by the audit itself; bound to
    23	   the bundle by quoting `MANIFEST.md`'s own SHA256 in the invocation prompt.
    24	
    25	## Running the audit [N9]
    26	
    27	The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
    28	SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
    29	Runs exceed 10 min; never use a foreground timeout:
    30	
    31	```bash
    32	cd ~/Desktop/Projects/RubinLAT
    33	RUN=audits/M<N>_<slug>/run<K>
    34	nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
    35	```
    36	(When driven from a Claude session, the harness's background-task mechanism replaces
    37	`nohup`/PID capture but must still execute `RERUN.sh` itself.)
    38	- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
    39	  (verified from run headers — the tier Vikas specified).
    40	- Other codex jobs from other projects may be running on this machine — never kill
    41	  codex processes broadly; address only the PID in `$RUN/codex.pid`.
    42	
    43	## Loop
    44	
    45	Triage findings → fix critical/major, fix-or-document minor → re-run audit in a new
    46	`run<K>/` bundle (every run directory kept, immutable) → on PASS, mark the milestone
    47	✅ in PROJECT_BRIEF §9 with date + run count.  Each bundle ships an executable
    48	`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
    49	bundle and arbitrated by Vikas.
    50	
    51	## Division of labor
    52	
    53	Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
    54	Vikas arbitrates.
     1	# M1b — KNOWN LIMITS (audit run 1)
     2	
     3	Deviations and simplifications we already know about. Each is either accepted
     4	for M1b scope (say why) or deferred (say to where).
     5	
     6	1. **SN channel is a single-component binned pipeline**, not the paper's
     7	   PSF-type summed likelihood (that upgrade is an M-later engineering item).
     8	   Otherwise the final configuration replicates the reference W2 recipe
     9	   (A&A 709 A229 Sect. 3.3 / Li et al. single-component): zmax=100 for the
    10	   whole band, `edisp_bins=-2` end to end (gtexpcube2, gtsrcmaps,
    11	   BinnedConfig), Gal diffuse norm FROZEN at the paper's 20-month value 0.89,
    12	   iso free, 4FGL J1015.0+4926 norm free, other field sources frozen.
    13	   Gate widened to TS ∈ [20,40] per the documented single-component tolerance
    14	   in `notes/sn2017egm_regression_target.md`; cross-study spread is large
    15	   (33 paper / 23.8 Li / 10.1 Acharyya).
    16	
    17	2. **Configuration iteration history (full disclosure).** Run 1: zmax=90,
    18	   no edisp, Gal free, frozen-Γ 1-dof TS → 18.6 FAIL. Run 2: same products,
    19	   TS convention corrected to 2-dof Γ-free (matching how the paper quotes
    20	   TS=33: "two degrees of freedom") → 19.9 FAIL, Γ=2.33 (in the paper band
    21	   2.17±0.23). Run 3: full rebuild on the paper-exact recipe above (each
    22	   change moves TOWARD the documented reference configuration, none is a
    23	   threshold change) → result in `gate.json`. Preserved logs:
    24	   `regress_run2_ts19.9.log`, `gate_run2_ts19.9.json` (run-1 log was
    25	   overwritten before preservation started; its gate value 18.6 is quoted
    26	   here and in the session transcript).
    27	
    28	3. **Γ gate bound**: PROJECT_BRIEF §9 says Γ ∈ [1.7,2.6]; the notes file's
    29	   derived table says [1.7,2.7]. The stricter §9 bound is enforced.
    30	
    31	4. **Injection methodology** (`regress_emptyfield.py`): gtobssim simulates
    32	   ONLY the injected source (no diffuse simulation); its photons are
    33	   superposed on the REAL empty-field events (real background), gtdiffrsp
    34	   recomputed on the merged file, standard chain re-run. Sim-absent FT1
    35	   columns are zero-filled (only TIME/RA/DEC/ENERGY & co. matter to the
    36	   unbinned likelihood chain). Fluxes: gtobssim `flux` attribute is in
    37	   m⁻² s⁻¹ (converted from the cm⁻² s⁻¹ UL by 1e4).
    38	
    39	5. **σ_sys region is GRB-domain only** — by design (the calibration is for
    40	   short-window GRB localizations; the paper-review scope finding). The SN
    41	   channel never applies it.
    42	
    43	6. **gtmktime filter for the SN chain** is the standard
    44	   `(DATA_QUAL>0)&&(LAT_CONFIG==1)` — the reference paper does not state its
    45	   filter (flagged UNVERIFIED in the notes file).
    46	
    47	7. **Fetch caching is name-keyed, not content-addressed.** `fetch_manifest.json`
    48	   marks completeness; the M1a mirror's content-addressing is parked with the
    49	   rest of `code/`. Input pinning for THIS audit is via MANIFEST.md SHA256s of
    50	   the actual downloaded FT1/FT2 files.
    51	
    52	8. **Connector is REST replay only** (scope correction 2026-07-21: thin
    53	   connector, never a broker). No Kafka. Exercised live against Fink/LSST
    54	   (object 170587117705494629, 18 alerts); Fink/ZTF + ALeRCE paths coded but
    55	   not exercised in this bundle; Lasair needs a user token (stub raises with
    56	   instructions). LSST `/api/v1/sources` rows carry no classification column,
    57	   so channel comes from the tag search or CLI override; the schema-evolving
    58	   row parse is tolerant and records matched keys in `AlertTarget.meta`.
    59	
    60	9. **Empty-field choice** (150°, 55°), 2015-06-01 epoch: high-latitude
    61	   (Lockman region), no 4FGL source at the seed; arbitrary quiet epoch.
    62	   The criterion asks for one empty field, not a battery.
    63	
    64	10. **`code/` (M1a substrate) is OUT OF SCOPE for this audit** — parked by the
    65	    2026-07-21 scope correction ("connector to the brokers, not a broker of
    66	    ourselves"). M1a's own gate remains blocked-at-run-3 separately.
    67	
    68	11. **Engine imports `lat_sigma_sys` and `add_4fgl` from the sibling
    69	    LAT_Localization_Systematics project via sys.path/vendor copies** —
    70	    acceptable on this machine; packaging is deferred.
    71	
    72	12. **The heavy fixtures ran concurrently on one machine**; wall-clock in
    73	    logs reflects contention, not tool cost.
    74	
    75	13. **All-numeric likelihood source names break gtsrcmaps** (CFITSIO parses
    76	    `file[123...]` as an HDU number). Found via the AT2026qhy live replay;
    77	    fixed in `rubinlat_run.py` by prefixing numeric diaObjectIds with "DIA".
    78	
    79	14. **Two live end-to-end replays on real Rubin-era targets** are included as
    80	    evidence beyond the §9 fixtures: diaObject 170587117705494629
    81	    (AT 2026qhy, LSST deep-drilling SN candidate) and AT 2026wki
    82	    (ZTF26abkoycd, TNS AstroNote 2026-232 orphan-afterglow candidate,
    83	    user-requested). Neither has a pass/fail gate; they demonstrate the
    84	    connector → fetch → prep → search → report chain on current sky.
/Users/salim/anaconda3/envs/threeML/conda-meta/fermitools-2.2.0-py39h5f0296b_0.json
/Users/salim/anaconda3/envs/threeML/conda-meta/fermitools-data-0.18-0.json
4045fb912c87eb19655f694c6b3e652f7087820e3a5c543620e0d18b93c6e598  code/vendor/lat_loc/add_4fgl.py

exec
/bin/zsh -lc "ls -l audits/M1b_engine/run1 && shasum -a 256 audits/M1b_engine/run1/RERUN.sh audits/M1b_engine/run1/make_manifest.sh 2>/dev/null && nl -ba audits/M1b_engine/run1/RERUN.sh | sed -n '1,180p' 2>/dev/null" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
total 1280
-rw-r--r--  1 salim  staff    4810 Jul 31 12:05 KNOWN_LIMITS.md
-rw-r--r--  1 salim  staff    4913 Jul 31 12:21 MANIFEST.md
-rwxr-xr-x  1 salim  staff     313 Jul 31 12:06 RERUN.sh
-rw-r--r--  1 salim  staff    3312 Jul 31 12:00 SPEC.md
-rw-r--r--  1 salim  staff    2202 Jul 31 12:06 audit_prompt.txt
-rw-r--r--  1 salim  staff       6 Jul 31 12:22 codex.pid
-rw-r--r--  1 salim  staff  573513 Jul 31 12:41 codex_findings.md
-rwxr-xr-x  1 salim  staff    3210 Jul 31 12:17 make_manifest.sh
a2e29d1bac967dc34e9709eeacde4800c22f3531fc20b393f69636d47c67a6ec  audits/M1b_engine/run1/RERUN.sh
a6bf2090b50ea01f9dd840adb830e402d9f0a13a9068bb139161fa16e8c1dfef  audits/M1b_engine/run1/make_manifest.sh
     1	#!/bin/zsh
     2	set -e
     3	cd /Users/salim/Desktop/Projects/RubinLAT
     4	RUN=audits/M1b_engine/run1
     5	MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
     6	codex exec --skip-git-repo-check --sandbox read-only \
     7	  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
     8	  < /dev/null > $RUN/codex_findings.md 2>&1

Required documents and sources were read in order; hashes, FITS lineage, logs, model freedom, geometry, IRF/edisp behavior, and numerical likelihood outputs have been independently cross-checked read-only. I am consolidating only line-verified findings and the final criterion table.
  ✓ Read SPEC.md, KNOWN_LIMITS.md, and MANIFEST.md in the required order; verify manifest hash
  ✓ Inspect all engine sources and map each §9 criterion to implementation
  ✓ Inspect and authenticate gate artifacts, reports, and logs; reproduce or independently validate rerun results
  → Assess scientific legitimacy and gate-shopping risk, then produce line-verified findings and criterion table
exec
/bin/zsh -lc "nl -ba ../LAT_Localization_Systematics/lat_sigma_sys/core.py | sed -n '35,70p' && nl -ba engine/rubinlat_search.py | sed -n '100,215p' && nl -ba engine/rubinlat_search.py | sed -n '365,405p' && nl -ba engine/connector.py | sed -n '44,125p' && nl -ba engine/connector.py | sed -n '205,226p' && nl -ba engine/rubinlat_run.py | sed -n '35,90p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
    35	            _chain = np.load(f)["chain"]
    36	    return _chain
    37	
    38	
    39	def sigma_sys(theta_off: float, N_phot: float,
    40	              Emax_GeV: float, gamma: float) -> Tuple[float, float, float]:
    41	    """Return (median, p16, p84) of σ_sys (deg) at the given covariates.
    42	
    43	    Parameters
    44	    ----------
    45	    theta_off : float
    46	        Off-axis angle at LAT trigger time (deg). 0 = on-axis, 90 = horizon.
    47	    N_phot : float
    48	        Number of events with >90% GRB-association probability.
    49	    Emax_GeV : float
    50	        Maximum-energy event with >90% GRB association (GeV).
    51	    gamma : float
    52	        LAT-time-window spectral index (negative; e.g. −2.0).
    53	
    54	    Returns
    55	    -------
    56	    (median, p16, p84) : floats
    57	        σ_sys (degrees), with 68% credible interval bounds.
    58	    """
    59	    chain = _load_chain()
    60	    z_th = (float(theta_off) - _THETA_CENTER) / _THETA_SCALE
    61	    z_N  = np.log10(float(N_phot)) - _LOG_N_CENTER
    62	    z_E  = np.log10(float(Emax_GeV)) - _LOG_E_CENTER
    63	    z_g  = float(gamma) - _GAMMA_CENTER
    64	    log_s = (chain[:, 0]
    65	             + chain[:, 1] * z_th
    66	             + chain[:, 2] * z_N
    67	             + chain[:, 3] * z_E
    68	             + chain[:, 4] * z_g)
    69	    s = np.exp(log_s)
    70	    p16, p50, p84 = np.percentile(s, [16, 50, 84])
   100	
   101	DETECTION_TS = 25.0          # 5-sigma gate (the LTF/validated threshold)
   102	
   103	
   104	def _upper_limit_95(like, name: str) -> float | None:
   105	    """95% CL integral UL, 0.1-100 GeV. Bayesian (Helene) calc_int is the
   106	    documented convention (notes/sn2017egm_regression_target.md: 'ULs via
   107	    IntegralUpperLimit.calc_int, 95% CL') and behaves correctly at the
   108	    zero-count floor where the profile method under-covers; fall back to the
   109	    profile UpperLimits only if calc_int fails."""
   110	    try:
   111	        import IntegralUpperLimit
   112	        ul, _ = IntegralUpperLimit.calc_int(like, name, cl=0.95,
   113	                                            emin=100, emax=100000)
   114	        return float(ul)
   115	    except Exception:
   116	        try:
   117	            from UpperLimits import UpperLimits
   118	            return float(UpperLimits(like)[name].compute(emin=100, emax=100000)[0])
   119	        except Exception:
   120	            return None
   121	
   122	
   123	# --- (1) seeded likelihood ---------------------------------------------------
   124	
   125	def seeded_likelihood(wd: Path, name: str, ra: float, dec: float,
   126	                      irf: str = "P8R3_SOURCE_V3",
   127	                      events: str = "diffrsp.fits") -> LikelihoodResult:
   128	    """Unbinned likelihood at the seed. Detects (TS>=25) -> flux+index, else a
   129	    95% CL integral upper limit. Reuses the cached data-prep products in wd."""
   130	    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
   131	    from UpperLimits import UpperLimits
   132	
   133	    obs = UnbinnedObs(str(wd / events), str(wd / "ft2.fits"),
   134	                      expMap=str(wd / "expmap.fits"), expCube=str(wd / "ltcube.fits"),
   135	                      irfs=irf)
   136	    like = UnbinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   137	    like.fit(verbosity=0)
   138	    ts = float(like.Ts(name))
   139	    npred = float(like.NpredValue(name))
   140	    detected = ts >= DETECTION_TS
   141	    idx = idx_err = flux = flux_err = ul = None
   142	    try:
   143	        idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   144	        idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   145	    except Exception:
   146	        pass
   147	    if detected:
   148	        flux = float(like.flux(name, energyFlux=False))
   149	        try:
   150	            flux_err = float(like.fluxError(name, energyFlux=False))
   151	        except Exception:
   152	            flux_err = None
   153	    else:
   154	        ul = _upper_limit_95(like, name)
   155	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul, npred)
   156	
   157	
   158	# --- (1b) binned likelihood (SN channel: long window, prep_sn products) ------
   159	
   160	def seeded_binned_likelihood(wd: Path, name: str,
   161	                             irf: str = "P8R3_SOURCE_V3",
   162	                             free_index_refit: bool = True) -> LikelihoodResult:
   163	    """Binned likelihood on prep_sn products (srcmaps/ltcube/bexpmap/model.xml).
   164	    Detection fit runs with the model's frozen Gamma=2 (the paper's
   165	    trial-minimizing convention); on detection, the index is freed and refit
   166	    to report a spectrum."""
   167	    from BinnedAnalysis import BinnedObs, BinnedAnalysis
   168	
   169	    obs = BinnedObs(srcMaps=str(wd / "srcmaps.fits"),
   170	                    expCube=str(wd / "ltcube.fits"),
   171	                    binnedExpMap=str(wd / "bexpmap.fits"), irfs=irf)
   172	    # honor the prep's energy-dispersion setting (paper: edisp_bins=-2)
   173	    config = None
   174	    try:
   175	        import json as _json
   176	        eb = _json.loads((wd / "prep_meta.json").read_text()).get("edisp_bins", 0)
   177	        if eb:
   178	            from BinnedAnalysis import BinnedConfig
   179	            config = BinnedConfig(edisp_bins=int(eb))
   180	    except Exception:
   181	        config = None
   182	    if config is not None:
   183	        like = BinnedAnalysis(obs, str(wd / "model.xml"),
   184	                              optimizer="NewMinuit", config=config)
   185	    else:
   186	        like = BinnedAnalysis(obs, str(wd / "model.xml"), optimizer="NewMinuit")
   187	    like.fit(verbosity=0)
   188	    ts = float(like.Ts(name))
   189	    npred = float(like.NpredValue(name))
   190	    idx = idx_err = flux = flux_err = ul = None
   191	    # The reference analyses (A&A 709 A229 Sect. 3.3) quote the 2-dof TS with
   192	    # the index FREE; refit whenever the frozen-Gamma fit shows a hint, so the
   193	    # reported TS follows the same convention.
   194	    if ts >= 10.0 and free_index_refit:
   195	        try:
   196	            like.model[name].funcs["Spectrum"].getParam("Index").setFree(True)
   197	            like.fit(verbosity=0)
   198	            ts = float(like.Ts(name))
   199	            idx = float(like.model[name].funcs["Spectrum"].getParam("Index").value())
   200	            idx_err = float(like.model[name].funcs["Spectrum"].getParam("Index").error())
   201	        except Exception:
   202	            pass
   203	    detected = ts >= DETECTION_TS
   204	    if detected:
   205	        flux = float(like.flux(name, energyFlux=False))
   206	        try:
   207	            flux_err = float(like.fluxError(name, energyFlux=False))
   208	        except Exception:
   209	            flux_err = None
   210	    else:
   211	        ul = _upper_limit_95(like, name)
   212	    return LikelihoodResult(ts, detected, idx, idx_err, flux, flux_err, ul, npred)
   213	
   214	
   215	# --- (2) TS-map position refinement (GRB detections) --------------------------
   365	        lk = seeded_binned_likelihood(wd, name)
   366	    else:
   367	        lk = seeded_likelihood(wd, name, ra, dec)
   368	    trip = None
   369	    if channel == "grb":
   370	        trip = triplet_search(wd / "ft1.fits", ra, dec, t0_met)
   371	
   372	    # auto-covariates for the sigma_sys calibration (GRB domain ONLY — the
   373	    # calibration is for short-window GRB localizations; never applied to SN)
   374	    if channel == "grb":
   375	        if theta_off is None:
   376	            theta_off = theta_off_from_ft2(wd / "ft2.fits", ra, dec, t0_met)
   377	        if emax_gev is None and trip and trip.n_photons > 0:
   378	            emax_gev = trip.max_energy_mev / 1000.0
   379	
   380	    # TS-map refinement for GRB detections (needs prep_grb's null model)
   381	    refined = None
   382	    if (channel == "grb" and lk.detected
   383	            and (wd / "model_nogrb.xml").exists()):
   384	        try:
   385	            refined = refine_position(wd, ra, dec)
   386	            if r90_stat is None:
   387	                r90_stat = refined["r90_stat_deg"]
   388	        except Exception as e:
   389	            refined = dict(error=str(e))
   390	
   391	    n_phot = lk.npred
   392	    ss_deg = r90t = None
   393	    if channel == "grb" and theta_off is not None and emax_gev is not None:
   394	        ss_deg, r90t = sigma_sys_region(theta_off, max(n_phot, 1.0), emax_gev,
   395	                                        lk.index or gamma, r90_stat)
   396	
   397	    if lk.detected:
   398	        verdict = (f"LAT DETECTION: TS={lk.ts:.0f} (>=%.0f), flux={lk.flux:.2e} ph/cm2/s. "
   399	                   % DETECTION_TS) + "Report to team; candidate GeV counterpart."
   400	    else:
   401	        uls = f"{lk.upper_limit:.2e}" if lk.upper_limit else "n/a"
   402	        verdict = (f"No LAT detection (TS={lk.ts:.1f} < {DETECTION_TS:.0f}); "
   403	                   f"95% UL = {uls} ph/cm2/s.")
   404	        if trip and trip.best_multiplet >= 3:
   405	            verdict += (f" FLAG: {trip.best_multiplet}-photon multiplet within 100 s "
    44	GRBLIKE = ("grb", "orphan", "afterglow", "kilonova", "fast", "kn ")
    45	SNLIKE = ("sn", "supernova", "slsn", "ia", "ibc", "ii")
    46	
    47	RA_KEYS = ("i:ra", "ra", "r:ra", "d:ra", "meanra", "ramean")
    48	DEC_KEYS = ("i:dec", "dec", "r:dec", "d:dec", "meandec", "decmean", "decl", "i:decl")
    49	MJD_KEYS = ("r:midpointmjdtai", "i:midpointmjdtai", "midpointmjdtai",
    50	            "i:mjd", "mjd", "firstmjd")
    51	JD_KEYS = ("i:jd", "jd")
    52	CLS_KEYS = ("v:classification", "classification", "v:tags", "tags", "f:tags",
    53	            "r:tags", "d:tag", "class_name")
    54	
    55	
    56	@dataclass
    57	class AlertTarget:
    58	    name: str
    59	    ra: float
    60	    dec: float
    61	    t0_mjd: float          # discovery / first-detection epoch
    62	    channel: str           # "grb" | "sn"
    63	    broker: str
    64	    classification: str
    65	    meta: dict = field(default_factory=dict)
    66	
    67	    @property
    68	    def t0_met(self) -> float:
    69	        return (self.t0_mjd - MET_EPOCH_MJD) * 86400.0
    70	
    71	
    72	def _channel_from_class(cls: str) -> str:
    73	    c = (cls or "").lower()
    74	    if any(k in c for k in GRBLIKE):
    75	        return "grb"
    76	    if any(k in c for k in SNLIKE):
    77	        return "sn"
    78	    return "sn"
    79	
    80	
    81	def _pick(row: dict, candidates) -> tuple[str, object] | tuple[None, None]:
    82	    """First matching key (case-insensitive) in a schema-evolving row."""
    83	    lower = {k.lower(): k for k in row}
    84	    for c in candidates:
    85	        if c in lower:
    86	            return lower[c], row[lower[c]]
    87	    return None, None
    88	
    89	
    90	def _parse_rows(rows: list, name: str, broker: str) -> AlertTarget:
    91	    if not rows:
    92	        raise ValueError(f"{broker}: no alerts for {name}")
    93	    epochs = []
    94	    for r in rows:
    95	        km, vm = _pick(r, MJD_KEYS)
    96	        if km is not None:
    97	            epochs.append((float(vm), r, km))
    98	            continue
    99	        kj, vj = _pick(r, JD_KEYS)
   100	        if kj is not None:
   101	            epochs.append((float(vj) - 2400000.5, r, kj))
   102	    if not epochs:
   103	        raise ValueError(
   104	            f"{broker}: no epoch key in rows; keys seen: {sorted(rows[0])[:20]}")
   105	    epochs.sort(key=lambda t: t[0])
   106	    t0_mjd, _, epoch_key = epochs[0]
   107	    newest = epochs[-1][1]
   108	    kra, ra = _pick(newest, RA_KEYS)
   109	    kdec, dec = _pick(newest, DEC_KEYS)
   110	    if kra is None or kdec is None:
   111	        raise ValueError(
   112	            f"{broker}: no ra/dec key; keys seen: {sorted(newest)[:20]}")
   113	    kcls, cls = _pick(newest, CLS_KEYS)
   114	    cls = str(cls) if cls is not None else ""
   115	    return AlertTarget(
   116	        name=name, ra=float(ra), dec=float(dec), t0_mjd=t0_mjd,
   117	        channel=_channel_from_class(cls), broker=broker, classification=cls,
   118	        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
   119	                                    classification=kcls),
   120	                  n_alerts=len(rows)))
   121	
   122	
   123	# --- Fink / LSST (the Rubin path — primary) ----------------------------------
   124	
   125	def fink_lsst_resolve(name_or_id: str) -> int:
   205	        channel=_channel_from_class(cls), broker="lasair", classification=cls)
   206	
   207	
   208	BROKERS = {"fink-lsst": from_fink_lsst, "fink-ztf": from_fink_ztf,
   209	           "alerce": from_alerce, "lasair": from_lasair}
   210	
   211	
   212	def resolve(object_id: str, broker: str | None = None) -> AlertTarget:
   213	    """Route by ID shape: numeric or TNS-like -> Rubin via Fink/LSST;
   214	    'ZTF...' -> legacy ZTF brokers."""
   215	    if broker:
   216	        return BROKERS[broker](object_id)
   217	    order = (["fink-ztf", "alerce"] if str(object_id).startswith("ZTF")
   218	             else ["fink-lsst"])
   219	    errs = []
   220	    for b in order:
   221	        try:
   222	            return BROKERS[b](object_id)
   223	        except Exception as e:
   224	            errs.append(f"{b}: {e}")
   225	    raise RuntimeError(f"broker lookup failed for {object_id!r} — " + " | ".join(errs))
   226	
    35	
    36	DATA = ENGINE.parent / "data"
    37	LATENCY_S = 12 * 3600.0
    38	MET_NOW = lambda: time.time() - 978307200.0   # unix epoch of 2001-01-01 UTC
    39	
    40	
    41	def main():
    42	    ap = argparse.ArgumentParser(description="Broker alert -> LAT search -> report.")
    43	    ap.add_argument("--alert", help="broker object ID (e.g. ZTF24aaaaaaa)")
    44	    ap.add_argument("--broker", choices=["fink", "alerce", "lasair"], default=None)
    45	    ap.add_argument("--name", help="target name (with --ra/--dec)")
    46	    ap.add_argument("--ra", type=float); ap.add_argument("--dec", type=float)
    47	    ap.add_argument("--t0-mjd", type=float); ap.add_argument("--t0-met", type=float)
    48	    ap.add_argument("--channel", choices=["grb", "sn"], default=None)
    49	    ap.add_argument("--sn-days", type=float, default=365.0,
    50	                    help="SN monitoring window length in days (default 365)")
    51	    a = ap.parse_args()
    52	
    53	    if a.alert:
    54	        from connector import resolve
    55	        tgt = resolve(a.alert, a.broker)
    56	        name, ra, dec = tgt.name, tgt.ra, tgt.dec
    57	        if name.isdigit():
    58	            # all-numeric source names break gtsrcmaps: CFITSIO parses the
    59	            # extension "srcmaps.fits[<digits>]" as an HDU number
    60	            name = f"DIA{name}"
    61	        t0_met = tgt.t0_met
    62	        channel = a.channel or tgt.channel
    63	        print(f"[connector] {tgt.broker}: {name} ({tgt.classification!r}) "
    64	              f"ra={ra:.4f} dec={dec:.4f} t0_mjd={tgt.t0_mjd:.3f} -> channel={channel}")
    65	    else:
    66	        if a.ra is None or a.dec is None or not a.name:
    67	            ap.error("need --alert, or --name/--ra/--dec (+ --t0-mjd or --t0-met)")
    68	        name, ra, dec = a.name, a.ra, a.dec
    69	        t0_met = a.t0_met if a.t0_met is not None else mjd_to_met(a.t0_mjd)
    70	        channel = a.channel or "sn"
    71	
    72	    now = MET_NOW()
    73	    if channel == "grb":
    74	        met1, met2, radius = t0_met - 300.0, t0_met + 1000.0, 12.0
    75	        if now - LATENCY_S < met2:
    76	            wait_h = (met2 + LATENCY_S - now) / 3600.0
    77	            print(f"[latency] LAT data for this window lands in ~{wait_h:.1f} h "
    78	                  f"(earliest run: MET {met2 + LATENCY_S:.0f}); retry then.")
    79	            sys.exit(2)
    80	    else:
    81	        met1 = t0_met
    82	        met2 = min(t0_met + a.sn_days * 86400.0, now - LATENCY_S)
    83	        radius = 15.0
    84	        if met2 - met1 < 86400.0:
    85	            print("[latency] <1 d of LAT data available after T0; retry later.")
    86	            sys.exit(2)
    87	        print(f"[window] sn: MJD {met_to_mjd(met1):.1f} -> {met_to_mjd(met2):.1f} "
    88	              f"({(met2-met1)/86400.0:.0f} d)")
    89	
    90	    slug = f"{name}_{channel}_{int(met1)}_{int(met2)}"

exec
/bin/zsh -lc "nl -ba data/runs/SN2017egm_W2/model.xml | sed -n '1,35p;700,735p' && nl -ba engine/prep.py | sed -n '99,175p;202,238p' && nl -ba engine/regress_sn2017egm.py | sed -n '28,61p' && nl -ba engine/regress_emptyfield.py | sed -n '1,20p;75,145p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	<?xml version="1.0" ?>
     2	<source_library title="SN2017egm + 4FGL-DR4">
     3	  <source name="SN2017egm" type="PointSource">
     4	    <spectrum type="PowerLaw">
     5	      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
     6	      <parameter free="0" max="-1.0" min="-5.0" name="Index" scale="1.0" value="-2.0"/>
     7	      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
     8	    </spectrum>
     9	    <spatialModel type="SkyDirFunction">
    10	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="154.773"/>
    11	      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="46.453"/>
    12	    </spatialModel>
    13	  </source>
    14	  <source name="GalDiffuse" type="DiffuseSource">
    15	    <spectrum type="PowerLaw">
    16	      <parameter free="0" max="10" min="0.1" name="Prefactor" scale="1.0" value="0.89"/>
    17	      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
    18	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    19	    </spectrum>
    20	    <spatialModel file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits" type="MapCubeFunction">
    21	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    22	    </spatialModel>
    23	  </source>
    24	  <source name="IsoDiffuse" type="DiffuseSource">
    25	    <spectrum file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt" type="FileFunction">
    26	      <parameter free="1" max="100" min="0.01" name="Normalization" scale="1.0" value="1.0"/>
    27	    </spectrum>
    28	    <spatialModel type="ConstantValue">
    29	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    30	    </spatialModel>
    31	  </source>
    32	  <source name="4FGL J0851.9+4845" type="PointSource">
    33	    <spectrum type="PowerLaw">
    34	      <parameter free="0" max="1e4" min="1e-4" name="Prefactor" scale="1.227297e-13" value="1.0"/>
    35	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="2.5069"/>
   700	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="61.4371"/>
   701	    </spatialModel>
   702	  </source>
   703	  <source name="4FGL J1014.7+3210" type="PointSource">
   704	    <spectrum type="PowerLaw">
   705	      <parameter free="0" max="1e4" min="1e-4" name="Prefactor" scale="1.076834e-14" value="1.0"/>
   706	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="1.9094"/>
   707	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="3541.9570"/>
   708	    </spectrum>
   709	    <spatialModel type="SkyDirFunction">
   710	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="153.6846"/>
   711	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="32.1733"/>
   712	    </spatialModel>
   713	  </source>
   714	  <source name="4FGL J1015.0+4926" type="PointSource">
   715	    <spectrum type="PowerLaw">
   716	      <parameter free="1" max="1e4" min="1e-4" name="Prefactor" scale="5.870331e-12" value="1.0"/>
   717	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="1.8498"/>
   718	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="1051.6537"/>
   719	    </spectrum>
   720	    <spatialModel type="SkyDirFunction">
   721	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="153.7680"/>
   722	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="49.4336"/>
   723	    </spatialModel>
   724	  </source>
   725	  <source name="4FGL J1015.6+5553" type="PointSource">
   726	    <spectrum type="PowerLaw">
   727	      <parameter free="0" max="1e4" min="1e-4" name="Prefactor" scale="8.165599e-13" value="1.0"/>
   728	      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="2.6405"/>
   729	      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="666.3484"/>
   730	    </spectrum>
   731	    <spatialModel type="SkyDirFunction">
   732	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="153.9105"/>
   733	      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="55.8893"/>
   734	    </spatialModel>
   735	  </source>
    99	# --- GRB channel (unbinned, validated stage2 chain) ---------------------------
   100	
   101	def prep_grb(wd: Path, name: str, ra: float, dec: float, t0_met: float,
   102	             ph_list: Path, ft2: Path,
   103	             tstart_rel: float = -300.0, tstop_rel: float = 1000.0,
   104	             roi: float = 12.0, force: bool = False) -> dict:
   105	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   106	    if not (wd / "ft2.fits").exists():
   107	        shutil.copy(ft2, wd / "ft2.fits")
   108	
   109	    sel = wd / "selected.fits"
   110	    if force or not sel.exists():
   111	        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
   112	               ra=ra, dec=dec, rad=roi,
   113	               tmin=t0_met + tstart_rel, tmax=t0_met + tstop_rel,
   114	               emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)
   115	    if not (wd / "ft1.fits").exists():
   116	        shutil.copy(sel, wd / "ft1.fits")   # merged ROI selection, for triplet
   117	
   118	    mkt = wd / "gtmktime.fits"
   119	    if force or not mkt.exists():
   120	        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
   121	               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
   122	    n = n_events(mkt)
   123	    if n < 5:
   124	        return dict(status="FAIL_too_few_events", n_events=n)
   125	
   126	    ltc = wd / "ltcube.fits"
   127	    if force or not ltc.exists():
   128	        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
   129	               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=105.0)
   130	
   131	    _write_xml(wd / "model.xml",
   132	               [_target_block(name, ra, dec), _gal_block(), _iso_block()],
   133	               f"{name} model")
   134	    _write_xml(wd / "model_nogrb.xml", [_gal_block(), _iso_block()],
   135	               f"{name} null model")
   136	
   137	    drsp = wd / "diffrsp.fits"
   138	    if force or not drsp.exists():
   139	        shutil.copy(mkt, drsp)
   140	        run_gt("gtdiffrsp", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   141	               srcmdl=str(wd / "model.xml"), irfs=IRF)
   142	
   143	    emp = wd / "expmap.fits"
   144	    if force or not emp.exists():
   145	        run_gt("gtexpmap", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
   146	               expcube=str(ltc), outfile=str(emp),
   147	               irfs=IRF, srcrad=roi + 10, nlong=120, nlat=120, nenergies=20)
   148	
   149	    return dict(status="ok", n_events=n, wd=str(wd), channel="grb")
   150	
   151	
   152	# --- SN channel (binned, long window) ----------------------------------------
   153	
   154	def prep_sn(wd: Path, name: str, ra: float, dec: float,
   155	            met_start: float, met_stop: float,
   156	            ph_list: Path, ft2: Path,
   157	            select_rad: float = 15.0, npix: int = 200, binsz: float = 0.05,
   158	            enumbins: int = 24, zmax: float = 100.0,
   159	            fgl_radius: float = 15.0, free_radius: float = 3.0,
   160	            gal_norm: float | None = None, free_sources: tuple = (),
   161	            edisp_bins: int = -2,
   162	            force: bool = False) -> dict:
   163	    """gal_norm: None -> Gal diffuse norm free; value -> frozen (paper W2: 0.89).
   164	    free_sources: 4FGL names whose norms are freed regardless of free_radius.
   165	    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
   166	    import sys
   167	    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code" / "vendor" / "lat_loc"))
   168	    from add_4fgl import build_4fgl_blocks
   169	
   170	    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
   171	    if not (wd / "ft2.fits").exists():
   172	        shutil.copy(ft2, wd / "ft2.fits")
   173	
   174	    sel = wd / "selected.fits"
   175	    if force or not sel.exists():
   202	    bexp = wd / "bexpmap.fits"
   203	    if force or not bexp.exists():
   204	        # must cover every model source (fgl_radius) + PSF margin, else
   205	        # gtsrcmaps dies with "outside of the map boundaries": 35 deg wide
   206	        run_gt("gtexpcube2", infile=str(ltc), cmap="none", outfile=str(bexp),
   207	               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
   208	               nxpix=700, nypix=700, binsz=binsz, coordsys="CEL",
   209	               xref=ra, yref=dec, axisrot=0.0, proj="STG",
   210	               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)
   211	
   212	    blocks = [_target_block(name, ra, dec, gamma=-2.0, free_index=False),
   213	              _gal_block(gal_norm), _iso_block()]
   214	    fgl_blocks, n4fgl = build_4fgl_blocks(str(FGL_CATALOG), ra, dec, fgl_radius,
   215	                                          free_radius=free_radius,
   216	                                          exclude_radius=0.1)
   217	    if free_sources:   # free the norms of specifically named 4FGL sources
   218	        fgl_blocks = [
   219	            (b.replace('free="0" max="1e4" min="1e-4" name="Prefactor"',
   220	                       'free="1" max="1e4" min="1e-4" name="Prefactor"')
   221	             if any(fs in b.split("\n", 1)[0] for fs in free_sources) else b)
   222	            for b in fgl_blocks]
   223	    _write_xml(wd / "model.xml", blocks + fgl_blocks, f"{name} + 4FGL-DR4")
   224	
   225	    srcmaps = wd / "srcmaps.fits"
   226	    if force or not srcmaps.exists():
   227	        run_gt("gtsrcmaps", scfile=str(wd / "ft2.fits"), expcube=str(ltc),
   228	               cmap=str(ccube), srcmdl=str(wd / "model.xml"),
   229	               bexpmap=str(bexp), outfile=str(srcmaps), irfs=IRF,
   230	               edisp_bins=edisp_bins, ptsrc="yes")
   231	
   232	    meta = dict(status="ok", n_events=n, n_4fgl=n4fgl, wd=str(wd), channel="sn",
   233	                npix=npix, binsz=binsz, enumbins=enumbins, zmax=zmax,
   234	                edisp_bins=edisp_bins, gal_norm=gal_norm,
   235	                free_sources=list(free_sources))
   236	    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
   237	    return meta
    28	
    29	
    30	def main():
    31	    fermi_env()
    32	    # Paper-exact W2 recipe (A&A 709 A229 Sect. 3.3): zmax=100 single band
    33	    # (Li et al. config), edisp_bins=-2, Gal diffuse norm FROZEN at the
    34	    # 20-month value 0.89, iso free (default), brightest ROI source
    35	    # 4FGL J1015.0+4926 norm free, other field sources frozen.
    36	    prep = prep_sn(WD, "SN2017egm", RA, DEC, MET1, MET2,
    37	                   ph_list=FETCH / "ph_list.txt", ft2=FETCH / "ft2.fits",
    38	                   zmax=100.0, edisp_bins=-2, gal_norm=0.89,
    39	                   free_radius=0.0, free_sources=("4FGL J1015.0+4926",))
    40	    print("prep:", json.dumps(prep), flush=True)
    41	    if prep["status"] != "ok":
    42	        sys.exit(f"PREP FAILED: {prep}")
    43	    rep = run_search(WD, RA, DEC, T0_MET, name="SN2017egm", channel="sn")
    44	    p = write_report(rep, WD / "rubinlat_report")
    45	    print(p.read_text(), flush=True)
    46	
    47	    ts = rep.likelihood["ts"]
    48	    idx = rep.likelihood["index"]
    49	    ok_ts = 20.0 <= ts <= 40.0
    50	    ok_idx = True
    51	    if ts >= 25.0 and idx is not None:
    52	        ok_idx = 1.7 <= -idx <= 2.6   # model Index is negative-convention
    53	    gate = "PASS" if (ok_ts and ok_idx) else "FAIL"
    54	    print(f"\nREGRESSION GATE (TS in [20,40], Gamma in [1.7,2.6]): {gate}"
    55	          f"  [TS={ts:.1f}, index={idx}]", flush=True)
    56	    (WD / "gate.json").write_text(json.dumps(
    57	        dict(gate=gate, ts=ts, index=idx, ts_range=[20, 40],
    58	             gamma_range=[1.7, 2.6], window_mjd=[57939, 58051])))
    59	    sys.exit(0 if gate == "PASS" else 1)
    60	
    61	
     1	"""M1b regression — empty field UL + injected-source recovery.
     2	
     3	PROJECT_BRIEF §9 M1b exit criteria covered here:
     4	  (a) "empty-field UL present with converged fit"
     5	  (b) "injected source at 3x UL recovered with TS >= 25"
     6	
     7	Field: (RA, Dec) = (150.0, 55.0) — high latitude (b ~ 53 deg, Lockman Hole
     8	region), no 4FGL source within the seed's PSF; GRB-channel window (-300 s,
     9	+1000 s) at an arbitrary quiet 2015 epoch.
    10	
    11	Injection method (documented for audit): gtobssim generates ONLY the injected
    12	point source (PowerLaw Gamma=2, integral 0.1-100 GeV flux = 3x the measured
    13	95% UL) against the real FT2 pointing; its photons are superposed on the REAL
    14	empty-field events (real background, no diffuse simulation), gtdiffrsp is
    15	recomputed on the merged file, and the standard seeded likelihood is re-run.
    16	"""
    17	import json
    18	import shutil
    19	import sys
    20	from pathlib import Path
    75	def main():
    76	    fermi_env()
    77	
    78	    # ---- (a) empty-field UL --------------------------------------------------
    79	    # fetch a full day, then anchor T0 inside a real FoV passage (first run
    80	    # used an arbitrary instant and got 0 events — the field was simply not
    81	    # being observed; the LAT covers ~20% of the sky at a time)
    82	    fr = fetch(NAME + "_day", RA, DEC, 12.0, DAY_MET, DAY_MET + 86400.0, FETCH)
    83	    print(f"[fetch] {fr.status}", flush=True)
    84	    if fr.status not in ("ok", "cached"):
    85	        sys.exit(f"fetch failed: {fr.status}")
    86	    t0 = find_observable_t0(Path(fr.ft2), RA, DEC, duration_s=1300.0,
    87	                            max_theta_deg=40.0)
    88	    if t0 is None:
    89	        sys.exit("field never in FoV during the fetched day — widen the fetch")
    90	    print(f"[observability] T0 anchored at MET {t0:.0f} "
    91	          f"({(t0 - DAY_MET)/3600.0:.2f} h into the day)", flush=True)
    92	    prep = prep_grb(WD, NAME, RA, DEC, t0,
    93	                    ph_list=Path(fr.dest) / "ph_list.txt", ft2=Path(fr.ft2))
    94	    print(f"[prep] {json.dumps(prep)}", flush=True)
    95	    if prep["status"] != "ok":
    96	        sys.exit(1)
    97	    rep = run_search(WD, RA, DEC, t0, name=NAME, channel="grb")
    98	    write_report(rep, WD / "rubinlat_report")
    99	    ts0, ul = rep.likelihood["ts"], rep.likelihood["upper_limit"]
   100	    print(f"[empty] TS={ts0:.2f}, UL95={ul}", flush=True)
   101	    ok_empty = (not rep.likelihood["detected"]) and ul is not None
   102	
   103	    # ---- (b) inject at 3x UL -------------------------------------------------
   104	    ok_inj, ts_inj, n_inj = False, None, 0
   105	    if ok_empty:
   106	        WD_INJ.mkdir(parents=True, exist_ok=True)
   107	        sim_xml = WD_INJ / "sim_model.xml"
   108	        # gtobssim flux unit is m^-2 s^-1 (ph): 3x UL [cm^-2 s^-1] * 1e4
   109	        sim_xml.write_text(SIM_XML.format(flux_m2=3.0 * ul * 1e4, ra=RA, dec=DEC))
   110	        (WD_INJ / "srclist.txt").write_text("INJECTED\n")
   111	        run_gt("gtobssim", infile=str(sim_xml), srclist=str(WD_INJ / "srclist.txt"),
   112	               scfile=str(WD / "ft2.fits"), evroot=str(WD_INJ / "sim"),
   113	               simtime=1300.0, tstart=t0 - 300.0, use_ac="no",
   114	               irfs="P8R3_SOURCE_V3", seed=20260731)
   115	        sim_ft1 = sorted(WD_INJ.glob("sim_events_*.fits"))[0]
   116	        n_inj = merge_sim_into_ft1(WD / "gtmktime.fits", sim_ft1,
   117	                                   WD_INJ / "gtmktime.fits")
   118	        print(f"[inject] {n_inj} simulated events superposed", flush=True)
   119	        # reuse the field's ft2/ltcube; recompute diffrsp+expmap on merged file
   120	        for f in ("ft2.fits", "ltcube.fits", "model.xml", "model_nogrb.xml"):
   121	            shutil.copy(WD / f, WD_INJ / f)
   122	        shutil.copy(WD_INJ / "gtmktime.fits", WD_INJ / "ft1.fits")
   123	        shutil.copy(WD_INJ / "gtmktime.fits", WD_INJ / "diffrsp.fits")
   124	        run_gt("gtdiffrsp", evfile=str(WD_INJ / "diffrsp.fits"),
   125	               scfile=str(WD_INJ / "ft2.fits"),
   126	               srcmdl=str(WD_INJ / "model.xml"), irfs="P8R3_SOURCE_V3")
   127	        run_gt("gtexpmap", evfile=str(WD_INJ / "diffrsp.fits"),
   128	               scfile=str(WD_INJ / "ft2.fits"), expcube=str(WD_INJ / "ltcube.fits"),
   129	               outfile=str(WD_INJ / "expmap.fits"), irfs="P8R3_SOURCE_V3",
   130	               srcrad=22, nlong=120, nlat=120, nenergies=20)
   131	        rep_inj = run_search(WD_INJ, RA, DEC, t0, name=NAME, channel="grb")
   132	        write_report(rep_inj, WD_INJ / "rubinlat_report")
   133	        ts_inj = rep_inj.likelihood["ts"]
   134	        ok_inj = ts_inj >= 25.0
   135	        print(f"[inject] TS={ts_inj:.2f}", flush=True)
   136	
   137	    gate = "PASS" if (ok_empty and ok_inj) else "FAIL"
   138	    print(f"\nREGRESSION GATE (empty UL + 3xUL recovery TS>=25): {gate}"
   139	          f"  [TS_empty={ts0:.2f}, UL={ul}, TS_inj={ts_inj}, n_inj={n_inj}]",
   140	          flush=True)
   141	    (WD / "gate.json").write_text(json.dumps(
   142	        dict(gate=gate, ts_empty=ts0, ul95=ul, ts_injected=ts_inj,
   143	             n_injected=n_inj, inj_flux_factor=3.0)))
   144	    sys.exit(0 if gate == "PASS" else 1)
   145	

exec
/bin/zsh -lc "nl -ba data/runs/EMPTYFIELD/model.xml | sed -n '1,45p' && nl -ba data/runs/EMPTYFIELD/regress_run2_profileUL.log | sed -n '35,90p' && nl -ba data/runs/EMPTYFIELD/regress.log | sed -n '1,45p' && nl -ba engine/regress_emptyfield.py | sed -n '50,75p'" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
     1	<?xml version="1.0" ?>
     2	<source_library title="EMPTYFIELD model">
     3	  <source name="EMPTYFIELD" type="PointSource">
     4	    <spectrum type="PowerLaw">
     5	      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
     6	      <parameter free="0" max="-1.0" min="-5.0" name="Index" scale="1.0" value="-2.0"/>
     7	      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
     8	    </spectrum>
     9	    <spatialModel type="SkyDirFunction">
    10	      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="150.0"/>
    11	      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="55.0"/>
    12	    </spatialModel>
    13	  </source>
    14	  <source name="GalDiffuse" type="DiffuseSource">
    15	    <spectrum type="PowerLaw">
    16	      <parameter free="1" max="10" min="0.1" name="Prefactor" scale="1.0" value="1.0"/>
    17	      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
    18	      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    19	    </spectrum>
    20	    <spatialModel file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits" type="MapCubeFunction">
    21	      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    22	    </spatialModel>
    23	  </source>
    24	  <source name="IsoDiffuse" type="DiffuseSource">
    25	    <spectrum file="/Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt" type="FileFunction">
    26	      <parameter free="1" max="100" min="0.01" name="Normalization" scale="1.0" value="1.0"/>
    27	    </spectrum>
    28	    <spatialModel type="ConstantValue">
    29	      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    30	    </spatialModel>
    31	  </source>
    32	</source_library>
    35	[prep] {"status": "ok", "n_events": 14, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD", "channel": "grb"}
    36	0 0.00012183806177886198 -1.0604572310057847e-05 1.2176560194318472e-12
    37	1 0.0686469285856708 0.002244590101895483 6.860610271325918e-10
    38	2 0.13717201910956275 0.004499301181425608 1.3709043982457514e-09
    39	3 0.2056971096334547 0.006755916758038438 2.055747769358912e-09
    40	4 0.2742222001573466 0.009013579942234173 2.7405911404720716e-09
    41	0 0.00012183806177886198 -1.2889450317743467e-05 1.2176560194318472e-12
    42	1 0.6853727433006983 0.0225743915825376 6.849651367151031e-09
    43	2 1.3706236485396177 0.04523162875372577 1.3698085078282628e-08
    44	3 2.055874553778537 0.06795785185823888 2.0546518789414226e-08
    45	4 2.7411254590174563 0.09075210965846736 2.7394952500545828e-08
    46	5 41.45195113826617 1.4656972236744252 4.142729873060204e-07
    47	[empty] TS=-0.00, UL95=3.8312532627066753e-07
    48	time -p gtobssim infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml srclist=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/srclist.txt scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" evroot="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim" evtable="EVENTS" simtime=1300.0 ltfrac=0.9 tstart=454814716.6 nevents=no maxtime=315500000.0 startdate="2001-01-01 00:00:00" offset=0 rockangle="INDEF" use_ac=no ra=0.0 dec=0.0 radius=20.0 emin=1.0 emax=1000000.0 edisp=yes irfs="P8R3_SOURCE_V3" evtype="none" area=1.0 maxrows=1000000 seed=20260731 chatter=2 clobber=yes debug=no gui=no mode="ql"
    49	added source "INJECTED"
    50	Generating events for a simulation time of 1300 seconds....
    51	Done.
    52	real 0.79
    53	user 0.25
    54	sys 0.04
    55	[inject] 2 simulated events superposed
    56	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    57	adding source GalDiffuse
    58	adding source IsoDiffuse
    59	Working on...
    60	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits................!
    61	real 4.09
    62	user 3.59
    63	sys 0.47
    64	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    65	The exposure maps generated by this tool are meant
    66	to be used for *unbinned* likelihood analysis only.
    67	Do not use them for binned analyses.
    68	real 162.88
    69	user 155.61
    70	sys 6.94
    71	0 0.0001348109067992915 -1.2316737382889187e-05 1.347307317209001e-12
    72	1 0.0753891675270603 0.002261076991004529 7.534433189350626e-10
    73	2 0.15064352414732132 0.004534066218326416 1.5055393305529161e-09
    74	3 0.22589788076758233 0.006809045567763405 2.2576353421707697e-09
    75	4 0.30115223738784336 0.009087813920558574 3.009731353788623e-09
    76	0 0.0001348109067992915 -1.2699394176252099e-05 1.347307317209001e-12
    77	1 0.7526783771094095 0.02275627162651972 7.522307423495746e-09
    78	2 1.5052219433120198 0.045592154360775794 1.504326753967428e-08
    79	3 2.2577655095146296 0.06849412081783157 2.256422765585281e-08
    80	4 3.01030907571724 0.09146136357415457 3.008518777203135e-08
    81	5 45.36028952466807 1.4694822249198864 4.5333312740260626e-07
    82	[inject] TS=-0.00
    83	
    84	REGRESSION GATE (empty UL + 3xUL recovery TS>=25): FAIL  [TS_empty=-0.00, UL=3.8312532627066753e-07, TS_inj=-8.15440546375612e-06, n_inj=2]
     1	[fetch] cached
     2	[observability] T0 anchored at MET 454815017 (1.50 h into the day)
     3	[prep] {"status": "ok", "n_events": 14, "wd": "/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD", "channel": "grb"}
     4	[empty] TS=-0.00, UL95=7.80000486793269e-07
     5	time -p gtobssim infile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml srclist=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/srclist.txt scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/ft2.fits sctable="SC_DATA" evroot="/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim" evtable="EVENTS" simtime=1300.0 ltfrac=0.9 tstart=454814716.6 nevents=no maxtime=315500000.0 startdate="2001-01-01 00:00:00" offset=0 rockangle="INDEF" use_ac=no ra=0.0 dec=0.0 radius=20.0 emin=1.0 emax=1000000.0 edisp=yes irfs="P8R3_SOURCE_V3" evtype="none" area=1.0 maxrows=1000000 seed=20260731 chatter=2 clobber=yes debug=no gui=no mode="ql"
     6	added source "INJECTED"
     7	Generating events for a simulation time of 1300 seconds....
     8	Done.
     9	real 0.35
    10	user 0.29
    11	sys 0.04
    12	[inject] 10 simulated events superposed
    13	time -p gtdiffrsp evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model.xml irfs="P8R3_SOURCE_V3" evclsmin=0 evclass="INDEF" evtype="INDEF" convert=no chatter=2 clobber=no debug=no gui=no mode="ql"
    14	adding source GalDiffuse
    15	adding source IsoDiffuse
    16	Working on...
    17	/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits........................!
    18	real 3.97
    19	user 3.54
    20	sys 0.40
    21	time -p gtexpmap evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits irfs="P8R3_SOURCE_V3" evtype="INDEF" srcrad=22.0 nlong=120 nlat=120 nenergies=20 submap=no nlongmin=0 nlongmax=0 nlatmin=0 nlatmax=0 chatter=2 clobber=yes debug=no gui=no mode="ql"
    22	The exposure maps generated by this tool are meant
    23	to be used for *unbinned* likelihood analysis only.
    24	Do not use them for binned analyses.
    25	real 149.16
    26	user 142.05
    27	sys 6.73
    28	time -p gttsmap irfs="P8R3_SOURCE_V3" evtype="INDEF" expcube=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ltcube.fits srcmdl=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/model_nogrb.xml statistic="UNBINNED" optimizer="MINUIT" ftol=0.001 toltype="ABS" evfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/diffrsp.fits evtable="EVENTS" scfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/ft2.fits sctable="SC_DATA" expmap=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/expmap.fits cmap=none bexpmap=none wmap=none psfcorr=yes edisp_bins=0 outfile=/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/tsmap_nogrb.fits nxpix=50 nypix=50 binsz=0.02 coordsys="CEL" xref=150.0 yref=55.0 proj="AIT" chatter=2 debug=no clobber=yes gui=no mode="ql"
    29	....................!
    30	real 134.77
    31	user 128.09
    32	sys 6.23
    33	WARNING: FITSFixedWarning: 'datfix' made the change 'Set MJD-OBS to 57174.059185 from DATE-OBS.
    34	Set MJD-END to 57174.074231 from DATE-END'. [astropy.wcs.wcs]
    35	[inject] TS=28.34
    36	
    37	REGRESSION GATE (empty UL + 3xUL recovery TS>=25): PASS  [TS_empty=-0.00, UL=7.80000486793269e-07, TS_inj=28.343239948321525, n_inj=10]
    50	</source_library>
    51	"""
    52	
    53	
    54	def merge_sim_into_ft1(real_ft1: Path, sim_ft1: Path, out: Path):
    55	    """Superpose simulated source events on the real event file, preserving the
    56	    real file's column set and GTIs."""
    57	    with fits.open(real_ft1) as hr, fits.open(sim_ft1) as hs:
    58	        re_, se = hr["EVENTS"], hs["EVENTS"]
    59	        sim_cols = {c.name for c in se.columns}
    60	        n_new = len(se.data)
    61	        merged = fits.BinTableHDU.from_columns(re_.columns,
    62	                                               nrows=len(re_.data) + n_new,
    63	                                               header=re_.header)
    64	        for c in re_.columns:
    65	            if c.name in sim_cols:
    66	                merged.data[c.name][len(re_.data):] = se.data[c.name]
    67	            # columns absent from the sim file keep from_columns' zero-fill
    68	        order = np.argsort(merged.data["TIME"])
    69	        merged.data = merged.data[order]
    70	        out_hdus = fits.HDUList([hr[0].copy(), merged, hr["GTI"].copy()])
    71	        out_hdus.writeto(out, overwrite=True)
    72	    return n_new
    73	
    74	
    75	def main():

exec
/bin/zsh -lc "stat -f '%Sm %z %N' -t '%Y-%m-%dT%H:%M:%S' code/vendor/lat_loc/add_4fgl.py data/runs/SN2017egm_W2/model.xml data/runs/SN2017egm_W2/srcmaps.fits data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json engine/prep.py engine/rubinlat_search.py" in /Users/salim/Desktop/Projects/RubinLAT
 succeeded in 0ms:
2026-07-20T12:15:10 5711 code/vendor/lat_loc/add_4fgl.py
2026-07-31T12:08:56 78016 data/runs/SN2017egm_W2/model.xml
2026-07-31T12:14:31 496281600 data/runs/SN2017egm_W2/srcmaps.fits
2026-07-31T12:03:49 442 data/runs/GRB090902B_fresh/gate.json
2026-07-31T12:14:39 150 data/runs/SN2017egm_W2/gate.json
2026-07-31T12:21:08 158 data/runs/EMPTYFIELD/gate.json
2026-07-31T12:04:35 10654 engine/prep.py
2026-07-31T12:15:53 20380 engine/rubinlat_search.py

The audit is complete: all requested files were read in order, listed hashes were checked, likelihood values were independently reproduced read-only, and the scientific/configuration findings were line-verified.
  ✓ Read SPEC.md, KNOWN_LIMITS.md, and MANIFEST.md in the required order; verify manifest hash
  ✓ Inspect all engine sources and map each §9 criterion to implementation
  ✓ Inspect and authenticate gate artifacts, reports, and logs; reproduce or independently validate rerun results
  ✓ Assess scientific legitimacy and gate-shopping risk, then produce line-verified findings and criterion table
codex
## VERDICT: FAIL

The reported numbers are reproducible from the cached products, but M1b’s stronger requirements—faithful machine gates, sound fixtures, exact input pinning, and validation of the CLI profile—are not met.

## Findings

- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.

- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.

- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.

- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.

- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.

- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.

- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.

- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.

- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.

- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.

- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.

- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.

- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.

### Explicitly verified

- `MANIFEST.md` hashes to the supplied `0ecbb979…`; every hash actually listed in it matches.
- GRB TS=3164.5346 and XRT separation=0.003979° are genuine. Selection, `roicut=yes`, zmax=105 in selection/ltcube, GTIs, diffuse response, exposure map, SOURCE/FRONT+BACK IRF, null-model TS map, and ΔTS thresholds 4.61/2.30 are consistent. Evidence: [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json), [report.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/rubinlat_report/report.json), and [regress2.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/regress2.log).
- The final SN products are a genuine full rebuild: 200×200×24, 0.05° counts cube; 700×700 exposure map; zmax=100; `edisp_bins=-2` in `gtexpcube2`, `gtsrcmaps`, and active `BinnedConfig`; Galactic fixed at 0.89, isotropic and J1015 free. Evidence: [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log), [prep_meta.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/prep_meta.json), and [model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml).
- KNOWN_LIMITS #2 is not SN gate-shopping: the `[20,40]` tolerance and paper recipe predate the run, W2 explicitly uses two source degrees of freedom, and increasing the single-component zmax restored the paper’s key 6.87-GeV photon that zmax=90 excluded. The single zmax=100 remains a disclosed approximation, not “paper-exact.”
- Injection flux conversion is correct: \(3\times7.8000049\times10^{-7}\ {\rm cm^{-2}s^{-1}}\times10^4=0.0234000146\ {\rm m^{-2}s^{-1}}\). Real-background superposition, fixed seed `20260731`, GTI/FT2/ltcube reuse, and response recomputation are otherwise valid. Evidence: [sim_model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml) and [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log).
- The latency branches themselves correctly delay GRB execution until window-end+12 h and truncate SN data at now−12 h; the defect is the time-scale conversion.

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], MJD 57939–58051 | **No — numerical value yes, machine gate/profile no** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gate.json): TS 30.1296, Γ 2.5381; Γ gate fails open and model differs from CLI |
| GRB 090902B TS ≥ 1000 | **Yes** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json): TS 3164.5346 |
| GRB refined position ≤0.1° from XRT | **Yes** | Same gate plus [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits): 0.003979° |
| Empty-field UL present with converged fit | **No — UL and actual convergence verified, but not machine-checked; fixture is not empty** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/gate.json) contains UL but no convergence status |
| Injected source at 3×UL recovered with TS ≥25 | **No — raw value yes, acceptance invalid** | Same gate: TS 28.3432; outcome depends on undisclosed UL switch and unmodeled nearby source |
| Every fixture input hash pinned | **No** | [MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) omits diffuse, CALDB/IRF, helper/config, and cached-product hashes |
tokens used
300,655
## VERDICT: FAIL

The reported numbers are reproducible from the cached products, but M1b’s stronger requirements—faithful machine gates, sound fixtures, exact input pinning, and validation of the CLI profile—are not met.

## Findings

- [severity: major] [audits/M1b_engine/run1/MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) The provenance chain is incomplete. The manifest hashes FT1/FT2/catalog files but not the Galactic/isotropic templates, CALDB/IRF files, imported `add_4fgl.py`, exact Fermitools build, or cached prepared products. Lines 72–73 admit that the rerun commands reuse those unpinned products. The manifest contains three current gate files although [SPEC.md:51](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/SPEC.md:51) asks about four; the historical SN run-2 gate is not hashed. No numerical fabrication was found—read-only refits reproduced the values exactly—but the stated commands are not clean reruns from fully pinned inputs. Minimal fix: run each gate in a fresh directory and hash every dependency, configuration, intermediate, log, and exact environment; correct the three/four-gate inconsistency.

- [severity: major] [engine/regress_sn2017egm.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:49) The Γ gate fails open. `ok_idx` defaults to true and Γ is checked only when `TS >= 25` and an index exists. TS 20–25, or a refit exception swallowed at [rubinlat_search.py:194](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:194), can therefore pass without the required Γ. The current Γ=2.538 is within range, but the implementation does not faithfully enforce §9. Minimal fix: require a finite index and `1.7 <= -index <= 2.6` unconditionally for every passing TS.

- [severity: major] [engine/regress_sn2017egm.py:36](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_sn2017egm.py:36) The SN gate tests a special configuration not used by the end-to-end CLI. The regression freezes Galactic emission at 0.89 and frees only J1015 plus isotropic; [rubinlat_run.py:102](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:102) calls `prep_sn` defaults, which leave Galactic and all sources within 3° free. Thus the passing gate does not validate the claimed CLI profile. Minimal fix: centralize and hash the profile configuration, and make both the CLI and regression consume it.

- [severity: major] [engine/prep.py:167](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:167) The SN background model imports a GRB-specific catalog simplifier. [add_4fgl.py:36](/Users/salim/Desktop/Projects/RubinLAT/code/vendor/lat_loc/add_4fgl.py:36) converts every DR4 source to a PowerLaw. The SN field actually contains 44 LogParabola and one cutoff source; critically, DR4 identifies free source J1015.0+4926 as a bright LogParabola, while [model.xml:714](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml:714) models it as a PowerLaw. This undisclosed approximation can move TS and Γ. Minimal fix: preserve native DR4 spectral forms and rebuild the SN gate.

- [severity: major] [engine/rubinlat_search.py:136](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:136) Fit convergence is not captured or enforced. [regress_emptyfield.py:101](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:101) accepts any non-detection with a non-null UL, and its gate JSON has no optimizer or UL-fit status. The current realization independently returns NewMinuit code 0 and a valid UL fit, but a nonconverged fit that returns normally could pass. Minimal fix: serialize and require optimizer return/validity, covariance/boundary diagnostics, and UL fit status.

- [severity: major] [engine/rubinlat_search.py:104](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:104) The UL definition is not immutable and its undisclosed change determined the injection outcome. The preserved [profile-UL log:47](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress_run2_profileUL.log:47) gives UL \(3.8313\times10^{-7}\), two simulated photons, and FAIL; the current [regress.log:4](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log:4) uses Bayesian UL \(7.8000\times10^{-7}\), ten photons, and PASS. Bayesian `calc_int` is scientifically defensible, but the post-failure switch is not disclosed and the code silently falls back to the profile method. Minimal fix: predeclare one estimator, fail closed if unavailable, record it in `gate.json`, disclose the iteration, and rerun cleanly.

- [severity: major] [engine/regress_emptyfield.py:7](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:7) The claimed empty field is not empty at LAT PSF scale. The pinned DR4 catalog contains bright FSRQ 4FGL J0957.6+5523 only 0.5083° from the seed (`Signif_Avg=210.7`), while [EMPTYFIELD/model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/model.xml) contains only the trial source and diffuse components. This contradicts “no 4FGL source within the seed’s PSF.” Minimal fix: choose a genuinely catalog-clear seed or model the nearby source before recomputing the UL/injection gate.

- [severity: major] [engine/connector.py:94](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:94) The “tolerant” parser is not nullable-safe. It immediately calls `float()` on the first matching epoch and uses RA/Dec only from the newest row; null or NaN values raise or propagate even when another valid key/row exists. Direct tests with nullable LSST-style rows raised `TypeError`. Minimal fix: search candidate keys and rows for finite non-null values and retain matched-key provenance.

- [severity: major] [engine/connector.py:49](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:49) `midpointMjdTai` is treated as scale-free MJD at [connector.py:69](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:69). For a representative 2026 LSST epoch this produces Fermi MET 32 seconds late. [rubinlat_run.py:38](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:38) also derives “current MET” from Unix time without leap seconds. The 12-hour logic is otherwise correctly structured, but GRB windows and timestamps are shifted. Minimal fix: convert explicit TAI/UTC scales with `astropy.time.Time` and use the mission MET epoch consistently.

- [severity: major] [engine/rubinlat_search.py:377](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_search.py:377) The reported systematic localization uses uncalibrated proxy covariates: aperture maximum energy and `Npred`. The calibration requires the count and maximum energy of photons with >90% source-association probability, as documented at [lat_sigma_sys/core.py:47](/Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py:47). The numerical effect is small for 090902B, but `sigma_sys`/`r90_total` are not generally valid. Minimal fix: derive covariates with source probabilities and a fitted Γ, or omit the calibrated region.

- [severity: minor] [engine/rubinlat_run.py:44](/Users/salim/Desktop/Projects/RubinLAT/engine/rubinlat_run.py:44) `--broker fink` is accepted and advertised, but [connector.py:208](/Users/salim/Desktop/Projects/RubinLAT/engine/connector.py:208) only defines `fink-lsst` and `fink-ztf`; the override raises `KeyError`. Minimal fix: map `fink` explicitly or expose the actual connector names.

- [severity: minor] [engine/prep.py:115](/Users/salim/Desktop/Projects/RubinLAT/engine/prep.py:115) `ft1.fits` is copied before `gtmktime`, then used for triplets. The GRB artifact contains 365 pre-filter events versus 360 accepted events, changing the triplet count from 149 to 150. Minimal fix: use the post-`gtmktime` file.

- [severity: minor] [engine/regress_emptyfield.py:54](/Users/salim/Desktop/Projects/RubinLAT/engine/regress_emptyfield.py:54) Simulated rows are concatenated without reapplying selection. One injected row has reconstructed energy 91.27 MeV although the merged FITS declares 100–100000 MeV. The likelihood’s DSS filtering excludes it, so TS is unaffected, but `n_injected=10` is not the analyzed count. Minimal fix: run the merged events through the same selection or filter before writing.

### Explicitly verified

- `MANIFEST.md` hashes to the supplied `0ecbb979…`; every hash actually listed in it matches.
- GRB TS=3164.5346 and XRT separation=0.003979° are genuine. Selection, `roicut=yes`, zmax=105 in selection/ltcube, GTIs, diffuse response, exposure map, SOURCE/FRONT+BACK IRF, null-model TS map, and ΔTS thresholds 4.61/2.30 are consistent. Evidence: [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json), [report.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/rubinlat_report/report.json), and [regress2.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/regress2.log).
- The final SN products are a genuine full rebuild: 200×200×24, 0.05° counts cube; 700×700 exposure map; zmax=100; `edisp_bins=-2` in `gtexpcube2`, `gtsrcmaps`, and active `BinnedConfig`; Galactic fixed at 0.89, isotropic and J1015 free. Evidence: [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/regress.log), [prep_meta.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/prep_meta.json), and [model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/model.xml).
- KNOWN_LIMITS #2 is not SN gate-shopping: the `[20,40]` tolerance and paper recipe predate the run, W2 explicitly uses two source degrees of freedom, and increasing the single-component zmax restored the paper’s key 6.87-GeV photon that zmax=90 excluded. The single zmax=100 remains a disclosed approximation, not “paper-exact.”
- Injection flux conversion is correct: \(3\times7.8000049\times10^{-7}\ {\rm cm^{-2}s^{-1}}\times10^4=0.0234000146\ {\rm m^{-2}s^{-1}}\). Real-background superposition, fixed seed `20260731`, GTI/FT2/ltcube reuse, and response recomputation are otherwise valid. Evidence: [sim_model.xml](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD_inj/sim_model.xml) and [regress.log](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/regress.log).
- The latency branches themselves correctly delay GRB execution until window-end+12 h and truncate SN data at now−12 h; the defect is the time-scale conversion.

## Criterion-by-criterion table

| §9 criterion | met? | evidence artifact |
|---|---|---|
| SN 2017egm TS ∈ [20,40], Γ ∈ [1.7,2.6], MJD 57939–58051 | **No — numerical value yes, machine gate/profile no** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/SN2017egm_W2/gate.json): TS 30.1296, Γ 2.5381; Γ gate fails open and model differs from CLI |
| GRB 090902B TS ≥ 1000 | **Yes** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/gate.json): TS 3164.5346 |
| GRB refined position ≤0.1° from XRT | **Yes** | Same gate plus [tsmap_nogrb.fits](/Users/salim/Desktop/Projects/RubinLAT/data/runs/GRB090902B_fresh/tsmap_nogrb.fits): 0.003979° |
| Empty-field UL present with converged fit | **No — UL and actual convergence verified, but not machine-checked; fixture is not empty** | [gate.json](/Users/salim/Desktop/Projects/RubinLAT/data/runs/EMPTYFIELD/gate.json) contains UL but no convergence status |
| Injected source at 3×UL recovered with TS ≥25 | **No — raw value yes, acceptance invalid** | Same gate: TS 28.3432; outcome depends on undisclosed UL switch and unmodeled nearby source |
| Every fixture input hash pinned | **No** | [MANIFEST.md:33](/Users/salim/Desktop/Projects/RubinLAT/audits/M1b_engine/run1/MANIFEST.md:33) omits diffuse, CALDB/IRF, helper/config, and cached-product hashes |
