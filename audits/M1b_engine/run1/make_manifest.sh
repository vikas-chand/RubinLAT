#!/bin/zsh
# Generate MANIFEST.md for the M1b run1 bundle: SHA256 of every audited
# source, pinned input, and gate artifact; env identification; rerun commands.
set -e
cd /Users/salim/Desktop/Projects/RubinLAT
RUN=audits/M1b_engine/run1
PY=/Users/salim/anaconda3/envs/threeML/bin/python

{
echo "# M1b run1 — MANIFEST"
echo
echo "Generated: $(date -u '+%Y-%m-%dT%H:%M:%SZ') on $(hostname)"
echo
echo "## Environment"
echo '```'
echo "python: $($PY --version 2>&1)"
$PY - <<'EOF'
import importlib
for m in ("fermitools", "astropy", "astroquery", "numpy"):
    try:
        mod = importlib.import_module(m)
        print(f"{m}: {getattr(mod, '__version__', 'installed (no __version__)')}")
    except ImportError:
        print(f"{m}: MISSING")
EOF
echo "conda env: /Users/salim/anaconda3/envs/threeML"
echo "FERMI refdata: share/fermitools/refdata (gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt)"
echo "4FGL catalog: ../LAT_Localization_Systematics/data/gll_psc_v35.fit (DR4)"
echo '```'
echo
echo "## Audited sources (SHA256)"
echo '```'
shasum -a 256 engine/*.py
shasum -a 256 $RUN/SPEC.md $RUN/KNOWN_LIMITS.md $RUN/audit_prompt.txt
echo '```'
echo
echo "## Pinned fixture inputs (SHA256)"
echo '```'
shasum -a 256 data/fetch/GRB090902B_fresh/ph_0000.fits data/fetch/GRB090902B_fresh/ft2.fits
shasum -a 256 data/fetch/SN2017egm_W2/ph_0000.fits data/fetch/SN2017egm_W2/ft2.fits
shasum -a 256 data/fetch/EMPTYFIELD_day/ph_0000.fits data/fetch/EMPTYFIELD_day/ft2.fits
shasum -a 256 ../LAT_Localization_Systematics/data/gll_psc_v35.fit
echo '```'
echo
echo "## Gate artifacts (SHA256)"
echo '```'
shasum -a 256 data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json
shasum -a 256 data/runs/GRB090902B_fresh/rubinlat_report/report.json data/runs/SN2017egm_W2/rubinlat_report/report.json
shasum -a 256 data/runs/AT2026wki/at2026wki_result.json 2>/dev/null || true
echo '```'
echo
echo "## Gate values (verbatim)"
echo '```json'
for f in data/runs/GRB090902B_fresh/gate.json data/runs/SN2017egm_W2/gate.json data/runs/EMPTYFIELD/gate.json; do
  echo "--- $f"; cat $f; echo
done
echo '```'
echo
echo "## Rerun commands (each regenerates its gate.json from the pinned inputs)"
echo '```'
echo "PY=/Users/salim/anaconda3/envs/threeML/bin/python   # cwd = repo root"
echo "\$PY -u engine/regress_grb090902b.py    # -> data/runs/GRB090902B_fresh/gate.json"
echo "\$PY -u engine/regress_sn2017egm.py     # -> data/runs/SN2017egm_W2/gate.json"
echo "\$PY -u engine/regress_emptyfield.py    # -> data/runs/EMPTYFIELD/gate.json"
echo "\$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay"
echo "\$PY -u engine/search_at2026wki.py      # user-requested target"
echo "NOTE: regress reruns reuse cached chain products in data/runs/<fixture>/;"
echo "for a from-scratch rerun delete the run dir first (fetch dirs are the pinned inputs)."
echo '```'
echo
echo "## Run logs preserved in run dirs"
echo '```'
ls -la data/runs/SN2017egm_W2/*.log data/runs/EMPTYFIELD/*.log data/runs/GRB090902B_fresh/*.log 2>/dev/null | awk '{print $NF, $5}'
echo '```'
} > $RUN/MANIFEST.md
echo "MANIFEST written: $RUN/MANIFEST.md ($(wc -l < $RUN/MANIFEST.md) lines)"
