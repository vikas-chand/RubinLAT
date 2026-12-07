# Search at one position and time

A seeded search fits LAT data at a supplied sky position and reference time. This example compares a bright GRB with an empty field and shows how to read the saved result before attempting a new analysis.

## Read the GRB 090902B result

The example uses RA = **264.95°**, Dec = **27.33°** and a reference time of **273582310.31 MET**. The corrected regression result gives **TS ≈ 3280** and a photon flux of **(6.17 ± 0.36) × 10⁻⁵ ph cm⁻² s⁻¹**. The `upper_limit` field is `null` because this search reports a flux measurement.

Here the target photon index is free. This TS is **not** `TS_g2`, which fixes the photon index to 2 for the checkpoint display rules. Do not substitute one statistic for the other.

From the repository root, read the bundled result without running Fermitools:

```python
import json
from pathlib import Path

result_file = next(Path("docs/_static/evidence").glob(
    "GRB090902B_*/rubinlat_report/report.json"
))
report = json.loads(result_file.read_text())
fit = report["likelihood"]
print(fit["ts"], fit["flux"], fit["upper_limit"])
```

The JSON retains the full precision of the saved measurement. Values in the explanatory text are rounded for readability.

## Compare an empty field

The corrected empty-field result has TS ≈ **−1.03 × 10⁻⁷**, numerically close to zero, and a **Bayesian 95% upper limit of 9.06 × 10⁻⁷ ph cm⁻² s⁻¹**. The small negative TS is retained in the result; it is not a significant negative source signal.

This standalone-search result uses a Bayesian limit. Checkpoint products display **profile-likelihood limits**, with an analytic branch for an exposed interval containing zero selected photons. See [upper limits](../products/index.md#upper-limits) for the definitions and visibility requirements.

## Run a new search with prepared data

A new search requires the [science environment](../installation.md#prepare-a-science-environment) and a compatible analysis directory containing the LAT inputs. A saved report alone is not sufficient.

The command accepts the prepared directory, seed coordinates and MET as positional arguments. Replace the example run directory with your own:

```bash
python engine/rubinlat_search.py \
  "$RUBINLAT_DATA/runs/GRB090902B" \
  264.95 27.33 273582310.31 --name GRB090902B --channel grb
```

This command runs Fermitools and writes a report. It is not executed when the documentation is built. The two results described above are previously computed regressions; no new fit, download or localization is implied by this page.
