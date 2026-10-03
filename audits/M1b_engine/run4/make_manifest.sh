#!/bin/zsh
# MANIFEST for M1b run4 — full provenance (codex run-1 F1): sources, helper
# modules, diffuse/CALDB/IRF dependencies, pinned fetch inputs, every cached
# chain product, gate artifacts, preserved logs, environment identification.
set -e
cd /Users/salim/Desktop/Projects/RubinLAT
RUN=audits/M1b_engine/run4
PY=/Users/salim/anaconda3/envs/threeML/bin/python
FERMI=/Users/salim/anaconda3/envs/threeML/share/fermitools
LATLOC=/Users/salim/Desktop/Projects/LAT_Localization_Systematics

{
echo "# M1b run4 — MANIFEST"
echo
echo "Generated: $(date -u '+%Y-%m-%dT%H:%M:%SZ') on $(hostname)"
echo
echo "## Environment"
echo '```'
echo "python: $($PY --version 2>&1)"
echo "exact builds:"
/Users/salim/anaconda3/bin/conda list -p /Users/salim/anaconda3/envs/threeML 2>/dev/null | grep -E "^(fermitools|fermitools-data|astropy|astroquery|numpy|scipy) " || true
/Users/salim/anaconda3/envs/threeML/bin/conda list -p /Users/salim/anaconda3/envs/threeML 2>/dev/null | grep -E "^(fermitools|astropy|astroquery|numpy|scipy) " || \
  $PY -c "
import importlib
for m in ('fermitools','astropy','astroquery','numpy','scipy'):
    try: print(m, getattr(importlib.import_module(m), '__version__', 'installed'))
    except ImportError: print(m, 'MISSING')"
echo "conda env: /Users/salim/anaconda3/envs/threeML"
echo '```'
echo
echo "## Audited sources + bundle docs (SHA256)"
echo '```'
shasum -a 256 engine/*.py
shasum -a 256 $RUN/SPEC.md $RUN/KNOWN_LIMITS.md $RUN/audit_prompt.txt $RUN/make_manifest.sh
echo '```'
echo
echo "## Helper/config dependencies (SHA256)"
echo '```'
shasum -a 256 $LATLOC/lat_sigma_sys/core.py $LATLOC/lat_sigma_sys/__init__.py 2>/dev/null
shasum -a 256 $LATLOC/lat_sigma_sys/data/posterior.npz 2>/dev/null
shasum -a 256 $LATLOC/data/gll_psc_v35.fit
shasum -a 256 notes/sn2017egm_regression_target.md PROJECT_BRIEF.md AUDIT_PROTOCOL.md
echo '```'
echo
echo "## Diffuse / CALDB / IRF dependencies (SHA256)"
echo '```'
shasum -a 256 $FERMI/refdata/fermi/galdiffuse/gll_iem_v07.fits
shasum -a 256 $FERMI/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
shasum -a 256 $FERMI/data/caldb/software/tools/alias_config.fits $FERMI/data/caldb/software/tools/caldb.config 2>/dev/null
shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
shasum -a 256 $FERMI/data/caldb/data/glast/lat/caldb.indx
shasum -a 256 $FERMI/data/caldb/data/glast/lat/bcf/irf_index.fits
echo '```'
echo
echo "## Pinned fetch inputs (SHA256)"
echo '```'
for d in GRB090902B_fresh SN2017egm_W2_v2 EMPTYFIELD2_day; do
  shasum -a 256 data/fetch/$d/ph_*.fits data/fetch/$d/ft2.fits data/fetch/$d/ph_list.txt data/fetch/$d/fetch_manifest.json
done
echo '```'
echo
echo "## Chain products per gated run (SHA256, complete)"
echo '```'
for d in GRB090902B_r4 SN2017egm_W2_r4 SN2017egm_W2_r4_paper EMPTYFIELD2_r4 EMPTYFIELD2_r4_inj; do
  [ -d data/runs/$d ] && find data/runs/$d -type f \( -name "*.fits" -o -name "*.xml" -o -name "*.json" \) -exec shasum -a 256 {} \;
done
echo '```'
echo
echo "## Preserved logs incl. iteration history (SHA256)"
echo '```'
find data/runs/GRB090902B_r4 data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper data/runs/EMPTYFIELD2_r4 -name "*.log" -exec shasum -a 256 {} \; 2>/dev/null
# audit-run-1 era artifacts kept for the disclosed iteration history
find data/runs/SN2017egm_W2 data/runs/EMPTYFIELD data/runs/GRB090902B_fresh -name "*.log" -o -name "gate*.json" 2>/dev/null | xargs shasum -a 256 2>/dev/null
echo '```'
echo
echo "## Gate values (verbatim)"
echo '```json'
for f in data/runs/GRB090902B_r4/gate.json data/runs/SN2017egm_W2_r4/gate.json data/runs/EMPTYFIELD2_r4/gate.json; do
  echo "--- $f"; cat $f; echo
done
echo '```'
echo
echo "## Empty-field seed selection (reproducible)"
echo '```'
echo "grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:"
echo "coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg"
echo "(script inline in session; catalog hash pinned above)"
echo '```'
echo
echo "## RERUN.sh (the audit invocation itself, hashed)"
echo '\`\`\`'
shasum -a 256 $RUN/RERUN.sh
echo '\`\`\`'
echo
echo "## Rerun commands (cwd = repo root; each regenerates its gate.json)"
echo '```'
echo "PY=/Users/salim/anaconda3/envs/threeML/bin/python"
echo "rm -rf data/runs/GRB090902B_r4 && \$PY -u engine/regress_grb090902b.py"
echo "rm -rf data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper && \$PY -u engine/regress_sn2017egm.py"
echo "rm -rf data/runs/EMPTYFIELD2_r4 data/runs/EMPTYFIELD2_r4_inj && \$PY -u engine/regress_emptyfield.py"
echo "(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)"
echo '```'
} > $RUN/MANIFEST.md
echo "MANIFEST written: $RUN/MANIFEST.md ($(wc -l < $RUN/MANIFEST.md) lines)"
