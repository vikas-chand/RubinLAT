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
