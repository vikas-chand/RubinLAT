# Seeded LAT search at one position and time

## Read the cached GRB 090902B result

The corrected phase-0 regression uses RA=264.95°, Dec=27.33° and T0=273582310.31 MET. Its stored result has TS=3279.7852821019 and photon flux (6.1749322682±0.3553422723)×10⁻⁵ ph cm⁻² s⁻¹. `upper_limit` is null because this legacy detection path reports a flux. This TS uses a free target index; it is not TS_g2.

Read the copied JSON without running science tools:

```python
import json
from pathlib import Path
report = json.loads(Path(
    "docs/_static/evidence/GRB090902B_r6_isoedisp/rubinlat_report/report.json"
).read_text())
fit = report["likelihood"]
print(fit["ts"], fit["flux"], fit["upper_limit"])
```

For a later authorized rerun, the existing prepared-input CLI accepts the working directory, seed coordinates and MET as positional arguments. It runs Fermitools and writes a report; D1 did not execute it:

```bash
python -m engine.rubinlat_search   RubinLAT_data/runs/GRB090902B_r6_isoedisp   264.95 27.33 273582310.31 --name GRB090902B --channel grb
```

## Empty-field upper limit

The corrected EMPTYFIELD2 regression stores TS=−1.0309520349×10⁻⁷ and a Bayesian 95% UL of 9.0593687401×10⁻⁷ ph cm⁻² s⁻¹. It is a legacy regression result. The R5 product path instead displays profile limits, with the analytic zero-count branch when exposed and empty. See [the estimator guide](../products/index.md#upper-limits).

No new fit, download or localization was performed for this page. The stored GRB and empty-field reports are copied under `docs/_static/evidence/`; the build report records their original paths.
