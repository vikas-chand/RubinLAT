# lat_sigma_sys

Calibrated Fermi-LAT GRB localization-systematic-floor evaluator.

Usage:

```python
from lat_sigma_sys import sigma_sys, r90_corrected

# σ_sys for a sparse soft-corner burst
s50, s16, s84 = sigma_sys(theta_off=65, N_phot=10, Emax_GeV=0.5, gamma=-2.5)
# → (0.066, 0.047, 0.094)  deg  [validated-localizer fit]

# σ_sys-corrected 90% containment for an LTF R_90 = 0.5°:
R50, R16, R84 = r90_corrected(0.5, theta_off=65, N_phot=10,
                                Emax_GeV=0.5, gamma=-2.5)
# → (0.530, 0.524, 0.539)  deg
```

CLI:

```
lat-sigma-sys --theta 65 --N 10 --Emax 0.5 --gamma -2.5 --R90 0.5
```

Reference: Chand et al. (2026), "An Empirical Calibration of Fermi-LAT GRB
Localization Systematics", in preparation.
