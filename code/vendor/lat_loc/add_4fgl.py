"""Inject 4FGL-DR4 catalog sources into a LAT source-model XML.

Pedagogical, transparent companion to the GRB-localization notebook: instead of
the gtburst/make4FGLxml black box, this reads the 4FGL-DR4 catalog FITS
(gll_psc_v35.fit) directly and writes one frozen PointSource per catalog source
inside the ROI.

Design choices (correct for a short GRB/transient window):
  * Every field source is FROZEN at catalog values (free="0").  A ~1000 s window
    has no leverage to refit a 14-yr-averaged AGN; freeing them only adds noise.
  * Each source is written as a frozen PowerLaw at its catalog Pivot_Energy with
    PL_Flux_Density and PL_Index.  The catalog provides these for ALL sources
    (even curved ones); for frozen, faint field sources over a short window the
    PL-vs-(LogParabola/PLEC) difference changes predicted counts negligibly and
    never biases the GRB centroid.  Use exact_shapes=True to write the catalog's
    native LogParabola / PLSuperExpCutoff4 forms instead.
  * The GRB + the two diffuse templates come from the caller's base model; this
    function only appends the field sources.

Typical use:
    add_4fgl_sources(
        catalog_fits="gll_psc_v35.fit",
        ra=41.928, dec=7.727, roi_radius=15.0,
        base_sources=[grb_source_xml, gal_template_xml, iso_template_xml],
        out_xml="model_with_4fgl.xml",
    )
"""
from __future__ import annotations
import numpy as np
from astropy.io import fits
from astropy.table import Table
from astropy.coordinates import SkyCoord
import astropy.units as u


def _pl_source(name, ra, dec, pivot, flux_density, gamma, free_norm=False):
    """One frozen (or norm-free) PowerLaw PointSource block."""
    fn = "1" if free_norm else "0"
    # Prefactor scale = catalog PL_Flux_Density; value=1 so Prefactor*scale = density
    return f"""  <source name="{name}" type="PointSource">
    <spectrum type="PowerLaw">
      <parameter free="{fn}" max="1e4" min="1e-4" name="Prefactor" scale="{flux_density:.6e}" value="1.0"/>
      <parameter free="0" max="6.0" min="0.0" name="Index" scale="-1.0" value="{gamma:.4f}"/>
      <parameter free="0" max="1e6" min="1.0" name="Scale" scale="1.0" value="{pivot:.4f}"/>
    </spectrum>
    <spatialModel type="SkyDirFunction">
      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra:.4f}"/>
      <parameter free="0" max="90.0" min="-90.0" name="DEC" scale="1.0" value="{dec:.4f}"/>
    </spatialModel>
  </source>"""


def select_4fgl(catalog_fits, ra, dec, roi_radius):
    """Return the catalog rows within roi_radius (deg) of (ra, dec)."""
    t = Table.read(catalog_fits, hdu="LAT_Point_Source_Catalog")
    center = SkyCoord(ra * u.deg, dec * u.deg)
    srcs = SkyCoord(t["RAJ2000"], t["DEJ2000"], unit="deg")
    sep = center.separation(srcs).deg
    return t[sep <= roi_radius], sep[sep <= roi_radius]


def build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
                       free_radius=0.0, exclude_radius=0.0):
    """Build the XML <source> blocks for all 4FGL sources in the ROI.

    free_radius : norms of sources within this radius (deg) are left free
                  (default 0 → all frozen, correct for transients).
    exclude_radius : drop catalog sources within this radius of the GRB seed
                  (default 0 → keep all; set ~0.1° to avoid a catalog source
                  sitting on top of the GRB and competing with it).
    """
    sel, sep = select_4fgl(catalog_fits, ra, dec, roi_radius)
    blocks = []
    kept = 0
    for row, d in zip(sel, sep):
        if d < exclude_radius:
            continue
        name = str(row["Source_Name"]).strip()
        # PL_Flux_Density is dN/dE at Pivot_Energy [ph/cm^2/s/MeV]; PL_Index is +Gamma
        flux_density = float(row["PL_Flux_Density"])
        gamma = float(row["PL_Index"])
        pivot = float(row["Pivot_Energy"])
        if not (np.isfinite(flux_density) and flux_density > 0):
            continue
        blocks.append(_pl_source(name, float(row["RAJ2000"]), float(row["DEJ2000"]),
                                  pivot, flux_density, gamma,
                                  free_norm=(d <= free_radius)))
        kept += 1
    return blocks, kept


def add_4fgl_sources(catalog_fits, ra, dec, roi_radius, base_sources, out_xml,
                      free_radius=0.0, exclude_radius=0.0, title="GRB + 4FGL-DR4"):
    """Write a full source_library: base_sources + 4FGL field sources.

    base_sources : list of XML <source>...</source> strings (GRB + diffuse).
    """
    blocks, n4fgl = build_4fgl_blocks(catalog_fits, ra, dec, roi_radius,
                                      free_radius=free_radius,
                                      exclude_radius=exclude_radius)
    body = "\n".join(list(base_sources) + blocks)
    xml = f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n'
    with open(out_xml, "w") as f:
        f.write(xml)
    return n4fgl


if __name__ == "__main__":
    import argparse, sys
    p = argparse.ArgumentParser()
    p.add_argument("catalog_fits")
    p.add_argument("--ra", type=float, required=True)
    p.add_argument("--dec", type=float, required=True)
    p.add_argument("--roi", type=float, default=15.0)
    p.add_argument("--free-radius", type=float, default=0.0)
    args = p.parse_args()
    sel, sep = select_4fgl(args.catalog_fits, args.ra, args.dec, args.roi)
    print(f"4FGL-DR4 sources within {args.roi}° of ({args.ra}, {args.dec}): {len(sel)}")
    blocks, kept = build_4fgl_blocks(args.catalog_fits, args.ra, args.dec, args.roi,
                                     free_radius=args.free_radius)
    print(f"  written as frozen PowerLaw blocks: {kept}")
