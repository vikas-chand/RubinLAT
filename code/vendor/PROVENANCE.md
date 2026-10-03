# Vendored dependencies (M1a audit finding 10b)

Fixed-content copies of the GRB execution chain from the sibling project
`LAT_Localization_Systematics` (which is not a git repo, so we vendor by copy +
hash rather than submodule). Every file's SHA256 is pinned in `VENDOR_SHA256.txt`;
re-vendoring must update that manifest. Source paths (as of 2026-07-19):

- `lat_loc/localize_validated.py`  <- LAT_Localization_Systematics/code/localize_validated.py
  The validated hybrid localizer (4FGL-DR4 + N(1.0,0.15) prior -> gttsmap finding
  map -> gtfindsrc, TS>=25 gate, runaway guard). PROFILE_GRB-r1 is bound to it.
- `lat_loc/lat_sigma_sys/`  <- LAT_Localization_Systematics/lat_sigma_sys/
  The validated sigma_sys evaluator + posterior chain (GRB-calibrated; applied
  only on the GRB channel, per brief §3).

## Runtime data dependencies (NOT vendored — resolved at analysis time)

`localize_validated.py` + `add_4fgl.py` read large fermitools refdata that is
part of the pinned conda environment (env/threeML.conda-explicit.lock), not
vendored here:
- Galactic diffuse `gll_iem_v07.fits`, isotropic `iso_P8R3_SOURCE_V3_v1.txt`
  (from `$FERMI_DIR/refdata/fermi/...`, shipped by the `fermitools` conda pkg).
- 4FGL-DR4 catalog `gll_psc_v35.fit` (the localizer's default path points into
  the sibling project's `data/`; M1b wires an explicit, hashed catalog path into
  PROFILE_GRB-r1 rather than relying on that default).
The vendored *code* is complete (add_4fgl.py included); these DATA files are
environment/runtime inputs pinned by the conda lock + the M1b analysis manifest.
