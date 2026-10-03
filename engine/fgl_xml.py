"""4FGL-DR4 -> model XML with NATIVE spectral shapes.

Replaces the vendored add_4fgl.py PowerLaw-only simplifier for the SN (long
window) channel: over a 112-day integration the curvature of bright field
sources is not negligible (codex M1b run-1 finding: 44 of the SN2017egm field
sources are LogParabola, including the free source 4FGL J1015.0+4926).

Shapes written (per the DR4 SpectrumType column):
  PowerLaw             -> PowerLaw       (PL_Flux_Density, PL_Index, Pivot)
  LogParabola          -> LogParabola    (LP_Flux_Density, LP_Index, LP_beta)
  PLSuperExpCutoff4    -> PLSuperExpCutoff4 (PLEC_Flux_Density, PLEC_IndexS,
                                          PLEC_ExpfactorS, PLEC_Exp_Index)
Field sources are frozen unless within free_radius or named in free_sources
(only the normalization is ever freed — catalog shapes stay fixed).
"""
from __future__ import annotations

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.table import Table
import astropy.units as u


def _loc(name, ra, dec):
    return f"""    <spatialModel type="SkyDirFunction">
      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra:.4f}"/>
      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="{dec:.4f}"/>
    </spatialModel>
  </source>"""


def _pl(row, fn):
    k, g, piv = float(row["PL_Flux_Density"]), float(row["PL_Index"]), float(row["Pivot_Energy"])
    return f"""    <spectrum type="PowerLaw">
      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{k:.6e}" value="1.0"/>
      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="{g:.4f}"/>
      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{piv:.4f}"/>
    </spectrum>"""


def _lp(row, fn):
    k = float(row["LP_Flux_Density"]); a = float(row["LP_Index"])
    b = float(row["LP_beta"]); piv = float(row["Pivot_Energy"])
    return f"""    <spectrum type="LogParabola">
      <parameter free="{fn}" max="1e4" min="1e-4" name="norm" scale="{k:.6e}" value="1.0"/>
      <parameter free="0" max="6.0" min="0.0" name="alpha" scale="1.0" value="{a:.4f}"/>
      <parameter free="0" max="2.0" min="-1.0" name="beta" scale="1.0" value="{b:.4f}"/>
      <parameter free="0" max="1e6" min="1.0" name="Eb" scale="1.0" value="{piv:.4f}"/>
    </spectrum>"""


def _plec4(row, fn):
    k = float(row["PLEC_Flux_Density"]); gs = float(row["PLEC_IndexS"])
    ef = float(row["PLEC_ExpfactorS"]); b = float(row["PLEC_Exp_Index"])
    piv = float(row["Pivot_Energy"])
    return f"""    <spectrum type="PLSuperExpCutoff4">
      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{k:.6e}" value="1.0"/>
      <parameter free="0" max="10.0" min="-10.0" name="IndexS" scale="-1.0" value="{gs:.4f}"/>
      <parameter free="0" max="10.0" min="-10.0" name="ExpfactorS" scale="1.0" value="{ef:.4f}"/>
      <parameter free="0" max="5.0" min="0.0" name="Index2" scale="1.0" value="{b:.4f}"/>
      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{piv:.4f}"/>
    </spectrum>"""


def build_blocks(catalog_fits: str, ra: float, dec: float, roi_radius: float,
                 free_radius: float = 0.0, exclude_radius: float = 0.0,
                 free_sources: tuple = (), exact_shapes: bool = True):
    """Return (list of <source> XML blocks, counts-by-shape dict)."""
    t = Table.read(catalog_fits, hdu="LAT_Point_Source_Catalog")
    center = SkyCoord(ra * u.deg, dec * u.deg)
    coords = SkyCoord(np.array(t["RAJ2000"]), np.array(t["DEJ2000"]), unit="deg")
    sep = center.separation(coords).deg
    sel = t[sep <= roi_radius]
    dists = sep[sep <= roi_radius]
    blocks, counts = [], {"PowerLaw": 0, "LogParabola": 0, "PLSuperExpCutoff4": 0}
    for row, d in zip(sel, dists):
        if d < exclude_radius:
            continue
        name = str(row["Source_Name"]).strip()
        fn = "1" if (d <= free_radius or name in free_sources) else "0"
        stype = str(row["SpectrumType"]).strip() if exact_shapes else "PowerLaw"
        if stype == "LogParabola" and np.isfinite(row["LP_Flux_Density"]):
            spec, key = _lp(row, fn), "LogParabola"
        elif stype.startswith("PLSuperExpCutoff") and np.isfinite(row["PLEC_Flux_Density"]):
            spec, key = _plec4(row, fn), "PLSuperExpCutoff4"
        else:
            if not (np.isfinite(row["PL_Flux_Density"]) and row["PL_Flux_Density"] > 0):
                continue
            spec, key = _pl(row, fn), "PowerLaw"
        counts[key] += 1
        blocks.append(f'  <source name="{name}" type="PointSource">\n'
                      + spec + "\n"
                      + _loc(name, float(row["RAJ2000"]), float(row["DEJ2000"])))
    return blocks, counts
