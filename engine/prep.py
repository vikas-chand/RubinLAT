"""rubinlat prep — fermitools data preparation for both science channels.

Layer 3: fetched PH chunks + FT2  ->  analysis-ready products in a working dir.

GRB channel (short window, unbinned) — the VALIDATED stage2 chain from
LAT_Localization_Systematics/code/stage2_localize.py, generalized to @ph_list
input:  gtselect -> gtmktime -> gtltcube -> model.xml -> gtdiffrsp -> gtexpmap.
Products match what rubinlat_search.seeded_likelihood expects
(diffrsp.fits / ft2.fits / expmap.fits / ltcube.fits / model.xml), plus
ft1.fits (= the ROI-selected merge, for the triplet search).

SN channel (long window, BINNED) — single-component translation of the
A&A 709, A229 (2026) SN 2017egm configuration (see
notes/sn2017egm_regression_target.md):  0.1-100 GeV, evclass=128 evtype=3,
10x10 deg ROI, 0.05 deg pixels, 8 log bins/decade, 4FGL-DR4 sources to 15 deg
(norms free < 3 deg), gll_iem_v07 + iso_P8R3_SOURCE_V3_v1.
KNOWN single-component deviations from the paper (documented, gate widened to
TS in [20, 40] accordingly): no PSF-type summed likelihood; one zmax=90 cut for
the whole band (paper: 90 below / 105 above 1 GeV); no edisp unless BinnedConfig
is available.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

FERMI = Path("/Users/salim/anaconda3/envs/threeML/share/fermitools")
GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
ISO_SOURCE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
FGL_CATALOG = Path("/Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit")
IRF = "P8R3_SOURCE_V3"   # SSC delivers SOURCE class; matching IRF


def run_gt(tool, **params):
    from GtApp import GtApp
    a = GtApp(tool)
    for k, v in params.items():
        a[k] = v
    a.run()


def n_events(p: Path) -> int:
    from astropy.io import fits
    with fits.open(p) as h:
        return len(h["EVENTS"].data)


# --- shared XML blocks --------------------------------------------------------

def _target_block(name, ra, dec, gamma=-2.0, free_index=False):
    fi = "1" if free_index else "0"
    return f"""  <source name="{name}" type="PointSource">
    <spectrum type="PowerLaw">
      <parameter free="1" max="1e6" min="1e-6" name="Prefactor" scale="1e-12" value="1.0"/>
      <parameter free="{fi}" max="-1.0" min="-5.0" name="Index" scale="1.0" value="{gamma}"/>
      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    </spectrum>
    <spatialModel type="SkyDirFunction">
      <parameter free="0" max="360.0" min="-360.0" name="RA" scale="1.0" value="{ra}"/>
      <parameter free="0" max="90.0"  min="-90.0" name="DEC" scale="1.0" value="{dec}"/>
    </spatialModel>
  </source>"""


def _gal_block(norm: float | None = None):
    """norm=None -> free normalization; a value -> frozen at that value
    (the A&A 709 A229 W2 recipe freezes Gal at its 20-month value 0.89)."""
    free = "1" if norm is None else "0"
    val = 1.0 if norm is None else norm
    return f"""  <source name="GalDiffuse" type="DiffuseSource">
    <spectrum type="PowerLaw">
      <parameter free="{free}" max="10" min="0.1" name="Prefactor" scale="1.0" value="{val}"/>
      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    </spectrum>
    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    </spatialModel>
  </source>"""


def _iso_block(norm: float | None = None):
    """norm=None -> free; a value -> frozen (short GRB windows freeze at 1.0:
    no leverage to fit, and a free iso norm bound-sticks — codex run-2)."""
    free = "1" if norm is None else "0"
    val = 1.0 if norm is None else norm
    return f"""  <source name="IsoDiffuse" type="DiffuseSource" apply_edisp="false">
    <spectrum file="{ISO_SOURCE}" type="FileFunction">
      <parameter free="{free}" max="100" min="0.01" name="Normalization" scale="1.0" value="{val}"/>
    </spectrum>
    <spatialModel type="ConstantValue">
      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    </spatialModel>
  </source>"""


def _write_xml(path: Path, blocks, title):
    body = "\n".join(blocks)
    path.write_text(f'<?xml version="1.0" ?>\n<source_library title="{title}">\n{body}\n</source_library>\n')


# --- GRB channel (unbinned, validated stage2 chain) ---------------------------

def prep_grb(wd: Path, name: str, ra: float, dec: float, t0_met: float,
             ph_list: Path, ft2: Path,
             tstart_rel: float = -300.0, tstop_rel: float = 1000.0,
             roi: float = 12.0,
             gal_norm: float | None = 1.0, iso_norm: float | None = 1.0,
             target_index_free: bool = True,
             force: bool = False) -> dict:
    """Diffuse norms default FROZEN at nominal (PROFILE_GRB_R3: a ~1300 s
    window has no leverage to fit them; free norms bound-stick). Target
    power-law index free by default (validated stage2 convention) so
    detections report a fitted Gamma."""
    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
    if not (wd / "ft2.fits").exists():
        shutil.copy(ft2, wd / "ft2.fits")

    sel = wd / "selected.fits"
    if force or not sel.exists():
        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
               ra=ra, dec=dec, rad=roi,
               tmin=t0_met + tstart_rel, tmax=t0_met + tstop_rel,
               emin=100.0, emax=1e5, zmax=105.0, evclass=128, evtype=3)

    mkt = wd / "gtmktime.fits"
    if force or not mkt.exists():
        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes")
    if force or not (wd / "ft1.fits").exists():
        # triplet input = the GTI-filtered file, so the multiplet scan sees
        # exactly the events the likelihood analyzes (codex run-1 minor)
        shutil.copy(mkt, wd / "ft1.fits")
    n = n_events(mkt)
    if n < 5:
        return dict(status="FAIL_too_few_events", n_events=n)

    ltc = wd / "ltcube.fits"
    if force or not ltc.exists():
        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=105.0)

    _write_xml(wd / "model.xml",
               [_target_block(name, ra, dec, free_index=target_index_free),
                _gal_block(gal_norm), _iso_block(iso_norm)],
               f"{name} model")
    _write_xml(wd / "model_nogrb.xml",
               [_gal_block(gal_norm), _iso_block(iso_norm)],
               f"{name} null model")

    drsp = wd / "diffrsp.fits"
    if force or not drsp.exists():
        shutil.copy(mkt, drsp)
        run_gt("gtdiffrsp", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
               srcmdl=str(wd / "model.xml"), irfs=IRF)

    emp = wd / "expmap.fits"
    if force or not emp.exists():
        run_gt("gtexpmap", evfile=str(drsp), scfile=str(wd / "ft2.fits"),
               expcube=str(ltc), outfile=str(emp),
               irfs=IRF, srcrad=roi + 10, nlong=120, nlat=120, nenergies=20)

    meta = dict(status="ok", n_events=n, wd=str(wd), channel="grb",
                roi=roi, tstart_rel=tstart_rel, tstop_rel=tstop_rel,
                zmax=105.0, evclass=128, evtype=3, irf=IRF,
                gal_norm=gal_norm, iso_norm=iso_norm,
                target_index_free=target_index_free)
    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
    return meta


# --- SN channel (binned, long window) ----------------------------------------

def prep_sn(wd: Path, name: str, ra: float, dec: float,
            met_start: float, met_stop: float,
            ph_list: Path, ft2: Path,
            select_rad: float = 15.0, npix: int = 200, binsz: float = 0.05,
            enumbins: int = 24, zmax: float = 100.0,
            fgl_radius: float = 15.0, free_radius: float = 3.0,
            gal_norm: float | None = None, free_sources: tuple = (),
            edisp_bins: int = -2,
            force: bool = False) -> dict:
    """gal_norm: None -> Gal diffuse norm free; value -> frozen (paper W2: 0.89).
    free_sources: 4FGL names whose norms are freed regardless of free_radius.
    edisp_bins: passed to gtexpcube2/gtsrcmaps (-2 = paper; 0 disables)."""
    from fgl_xml import build_blocks

    wd = Path(wd); wd.mkdir(parents=True, exist_ok=True)
    if not (wd / "ft2.fits").exists():
        shutil.copy(ft2, wd / "ft2.fits")

    sel = wd / "selected.fits"
    if force or not sel.exists():
        run_gt("gtselect", infile=f"@{ph_list}", outfile=str(sel),
               ra=ra, dec=dec, rad=select_rad,
               tmin=met_start, tmax=met_stop,
               emin=100.0, emax=1e5, zmax=zmax, evclass=128, evtype=3)
    mkt = wd / "gtmktime.fits"
    if force or not mkt.exists():
        run_gt("gtmktime", scfile=str(wd / "ft2.fits"), evfile=str(sel),
               outfile=str(mkt), filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)",
               roicut="no")
    n = n_events(mkt)
    if n < 50:
        return dict(status="FAIL_too_few_events", n_events=n)

    ltc = wd / "ltcube.fits"
    if force or not ltc.exists():
        run_gt("gtltcube", evfile=str(mkt), scfile=str(wd / "ft2.fits"),
               outfile=str(ltc), dcostheta=0.025, binsz=1.0, zmax=zmax)

    ccube = wd / "ccube.fits"
    if force or not ccube.exists():
        run_gt("gtbin", algorithm="CCUBE", evfile=str(mkt),
               scfile=str(wd / "ft2.fits"), outfile=str(ccube),
               nxpix=npix, nypix=npix, binsz=binsz, coordsys="CEL",
               xref=ra, yref=dec, axisrot=0.0, proj="STG",
               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)

    bexp = wd / "bexpmap.fits"
    if force or not bexp.exists():
        # must cover every model source (fgl_radius) + PSF margin, else
        # gtsrcmaps dies with "outside of the map boundaries": 35 deg wide
        run_gt("gtexpcube2", infile=str(ltc), cmap="none", outfile=str(bexp),
               irfs=IRF, evtype=3, edisp_bins=edisp_bins,
               nxpix=700, nypix=700, binsz=binsz, coordsys="CEL",
               xref=ra, yref=dec, axisrot=0.0, proj="STG",
               ebinalg="LOG", emin=100.0, emax=1e5, enumbins=enumbins)

    blocks = [_target_block(name, ra, dec, gamma=-2.0, free_index=False),
              _gal_block(gal_norm), _iso_block()]
    # native DR4 spectral shapes (LogParabola / PLSuperExpCutoff4) — the
    # PowerLaw-only simplifier is a GRB-window approximation, not valid over
    # a long SN integration (codex run-1 major)
    fgl_blocks, shape_counts = build_blocks(
        str(FGL_CATALOG), ra, dec, fgl_radius,
        free_radius=free_radius, exclude_radius=0.1,
        free_sources=tuple(free_sources), exact_shapes=True)
    n4fgl = sum(shape_counts.values())
    _write_xml(wd / "model.xml", blocks + fgl_blocks, f"{name} + 4FGL-DR4")

    srcmaps = wd / "srcmaps.fits"
    if force or not srcmaps.exists():
        run_gt("gtsrcmaps", scfile=str(wd / "ft2.fits"), expcube=str(ltc),
               cmap=str(ccube), srcmdl=str(wd / "model.xml"),
               bexpmap=str(bexp), outfile=str(srcmaps), irfs=IRF,
               edisp_bins=edisp_bins, ptsrc="yes")

    meta = dict(status="ok", n_events=n, n_4fgl=n4fgl,
                fgl_shape_counts=shape_counts, wd=str(wd), channel="sn",
                npix=npix, binsz=binsz, enumbins=enumbins, zmax=zmax,
                edisp_bins=edisp_bins, gal_norm=gal_norm,
                free_radius=free_radius, free_sources=list(free_sources))
    (wd / "prep_meta.json").write_text(json.dumps(meta, indent=2))
    return meta
