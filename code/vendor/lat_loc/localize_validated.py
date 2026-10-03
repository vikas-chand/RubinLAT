"""Validated LTF-faithful localizer (our method) for the sigma_sys validation batch.

Replicates Ajello+2019 (2FLGC) sec 3.2 step 1-3 and our GCN-validated GRB260226A
notebook: build model {GRB + 4FGL-DR4 (frozen) + Galactic + isotropic diffuse with a
gtburst Gaussian prior N(1.0,0.15) on the Galactic norm} -> UnbinnedAnalysis fit ->
gttsmap finding map -> gtfindsrc (Minuit, ftol=1e-10, reopt). This is the gtfindsrc
refinement the production stage2_localize.py (TS-argmax only) skips.

Controlled comparison: reuses the production's SAME SOURCE-class data + window
(gtmktime/ltcube/expmap from data/stage2_results/<burst>/), so the ONLY change vs the
production reproc is the localization METHOD. IRF = P8R3_SOURCE_V3 (matches the reused
SOURCE-class events). Each burst writes to its own dir.
"""
from __future__ import annotations
import json, os, re, shutil, contextlib
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
import xml.etree.ElementTree as ET
import gt_apps

FERMI = Path(os.environ.get("FERMI_DIR") or
             (Path(os.environ.get("CONDA_PREFIX", "/opt/anaconda/envs/fermi")) / "share/fermitools"))
GAL_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/gll_iem_v07.fits"
ISO_TEMPLATE = FERMI / "refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt"
IRF = "P8R3_SOURCE_V3"
# 4FGL-DR4 catalog FITS (read directly, no fermipy) — project copy or $FGL_CATALOG
CATALOG_FITS = os.environ.get("FGL_CATALOG",
                              str(Path(__file__).resolve().parent.parent / "data" / "gll_psc_v35.fit"))


@contextlib.contextmanager
def _quiet():
    dn = os.open(os.devnull, os.O_WRONLY); o, e = os.dup(1), os.dup(2)
    try:
        os.dup2(dn, 1); os.dup2(dn, 2); yield
    finally:
        os.dup2(o, 1); os.dup2(e, 2); os.close(dn); os.close(o); os.close(e)


def write_base_model(path, grb, ra, dec, include_grb=True):
    """GRB (PowerLaw) + Galactic + isotropic diffuse, gtburst-faithful diffuse bounds."""
    grb_block = "" if not include_grb else f"""
  <source name="{grb}" type="PointSource">
    <spectrum type="PowerLaw">
      <parameter free="1" max="1e4" min="1e-6" name="Prefactor" scale="1e-9" value="1.0"/>
      <parameter free="1" max="-1.0" min="-5.0" name="Index" scale="1.0" value="-2.0"/>
      <parameter free="0" max="2e5" min="30" name="Scale" scale="1.0" value="1000.0"/>
    </spectrum>
    <spatialModel type="SkyDirFunction">
      <parameter free="0" max="360" min="-360" name="RA" scale="1.0" value="{ra}"/>
      <parameter free="0" max="90" min="-90" name="DEC" scale="1.0" value="{dec}"/>
    </spatialModel>
  </source>"""
    Path(path).write_text(f"""<?xml version="1.0" ?>
<source_library title="{grb} model">{grb_block}
  <source name="GalDiffuse" type="DiffuseSource">
    <spectrum type="PowerLaw">
      <parameter free="1" max="1.3" min="0.7" name="Prefactor" scale="1.0" value="1.0"/>
      <parameter free="0" name="Index" scale="1.0" value="0.0"/>
      <parameter free="0" name="Scale" scale="1.0" value="100"/>
    </spectrum>
    <spatialModel file="{GAL_TEMPLATE}" type="MapCubeFunction">
      <parameter free="0" max="1000" min="0.0" name="Normalization" scale="1.0" value="1.0"/>
    </spatialModel>
  </source>
  <source name="IsoDiffuse" type="DiffuseSource">
    <spectrum file="{ISO_TEMPLATE}" type="FileFunction">
      <parameter free="1" max="10" min="0.1" name="Normalization" scale="1.0" value="1.0"/>
    </spectrum>
    <spatialModel type="ConstantValue">
      <parameter free="0" name="Value" scale="1.0" value="1.0"/>
    </spatialModel>
  </source>
</source_library>
""")


def add_4fgl(model_path, ra, dec, out_path, src_radius_deg=18.0):
    """Append frozen 4FGL-DR4 point sources within src_radius_deg (gtburst roi+8=18),
    read directly from the catalog FITS (no fermipy) via the project's add_4fgl module."""
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    from add_4fgl import build_4fgl_blocks
    blocks, n = build_4fgl_blocks(CATALOG_FITS, ra, dec, src_radius_deg, exclude_radius=0.1)
    tree = ET.parse(model_path); root = tree.getroot()
    for blk in blocks:
        root.append(ET.fromstring(blk))
    tree.write(out_path)
    return n


def strip_grb(xml_in, out_path, name):
    tree = ET.parse(xml_in); root = tree.getroot()
    n = 0
    for s in list(root.findall("source")):
        if s.get("name") == name:
            root.remove(s); n += 1
    if n == 0:
        raise RuntimeError(f"strip_grb: {name} not found in {xml_in}")
    tree.write(out_path); return out_path


def run_gtdiffrsp(evfile, scfile, srcmdl):
    a = gt_apps.GtApp("gtdiffrsp")
    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF; a["evtype"] = 3; a["clobber"] = "yes"
    with _quiet():
        a.run()


def fit_unbinned(evfile, scfile, ltcube, expmap, srcmdl, out_fitted, grb):
    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
    obs = UnbinnedObs(str(evfile), str(scfile), expMap=str(expmap), expCube=str(ltcube), irfs=IRF)
    like = UnbinnedAnalysis(obs, srcModel=str(srcmdl), optimizer="NewMinuit")
    # gtburst Gaussian prior on the Galactic normalization (free-only guard)
    gi = like.par_index("GalDiffuse", "Prefactor")
    if like[gi].isFree():
        like[gi].addGaussianPrior(1.0, 0.15)
    with _quiet():
        like.fit(covar=True, verbosity=0)
    try:
        retcode = int(like.optObject.getRetCode())
    except Exception:
        retcode = None
    like.writeXml(str(out_fitted))
    gp = like.model["GalDiffuse"].funcs["Spectrum"].getParam("Prefactor")
    gv, (gmin, gmax) = float(gp.value()), gp.getBounds()
    out = dict(ts=float(like.Ts(grb)), fitted_xml=str(out_fitted), retcode=retcode,
               gal_norm=gv, gal_pegged=bool(abs(gv - gmin) < 1e-3 or abs(gv - gmax) < 1e-3))
    try:
        out["grb_index"] = abs(float(like.model[grb].funcs["Spectrum"].getParam("Index").value()))
    except Exception:
        out["grb_index"] = None
    return out


def run_gttsmap(evfile, scfile, ltcube, expmap, srcmdl, out, ra, dec, side=2.0, binsz=0.1):
    n = int(np.ceil(side / binsz))
    a = gt_apps.GtApp("gttsmap")
    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
    a["expmap"] = str(expmap); a["expcube"] = str(ltcube)
    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF
    a["statistic"] = "UNBINNED"; a["optimizer"] = "NEWMINUIT"; a["ftol"] = 1e-3
    a["outfile"] = str(out); a["nxpix"] = n; a["nypix"] = n; a["binsz"] = binsz
    a["coordsys"] = "CEL"; a["xref"] = ra; a["yref"] = dec; a["proj"] = "AIT"
    a["cmap"] = str(expmap); a["bexpmap"] = str(expmap); a["chatter"] = 0; a["clobber"] = "yes"
    with _quiet():
        a.run()
    with fits.open(out) as h:
        ts = np.array(h[0].data, float); wcs = WCS(h[0].header)
    j, i = np.unravel_index(np.nanargmax(ts), ts.shape)
    rp, dp = [float(x) for x in wcs.all_pix2world(i, j, 0)]
    return rp, dp, float(np.nanmax(ts))


def run_gtfindsrc(evfile, scfile, ltcube, expmap, srcmdl, out_txt, ra, dec, grb):
    a = gt_apps.GtApp("gtfindsrc")
    a["evfile"] = str(evfile); a["scfile"] = str(scfile)
    a["expmap"] = str(expmap); a["expcube"] = str(ltcube)
    a["srcmdl"] = str(srcmdl); a["irfs"] = IRF; a["target"] = grb
    a["ra"] = ra; a["dec"] = dec; a["coordsys"] = "CEL"
    a["optimizer"] = "Minuit"; a["ftol"] = 1e-10; a["reopt"] = "yes"
    a["atol"] = 1e-3; a["toltype"] = "ABS"; a["posacc"] = 1e-2
    a["outfile"] = str(out_txt); a["chatter"] = 0; a["clobber"] = "yes"
    with _quiet():
        a.run()
    txt = Path(out_txt).read_text()
    m = re.search(r"final values:\s*([\d.eE+\-]+)\s+([\d.eE+\-]+)", txt)
    rows = re.findall(r"^\s*[\d.eE+\-]+\s+[\d.eE+\-]+\s+[\d.eE+\-]+\s+([\d.eE+\-]+)\s*$", txt, re.M)
    if m is None or not rows:
        raise RuntimeError(f"gtfindsrc: no source found in {out_txt}")
    return float(m.group(1)), float(m.group(2)), float(rows[-1])


def findmap_r90(tsmap_path):
    """Bounded finding-map estimate: argmax position + R_90 from the TS_max-4.61 contour."""
    with fits.open(tsmap_path) as h:
        ts = np.array(h[0].data, float); wcs = WCS(h[0].header)
    j, i = np.unravel_index(np.nanargmax(ts), ts.shape)
    bra, bdec = [float(x) for x in wcs.all_pix2world(i, j, 0)]
    yy, xx = np.indices(ts.shape)
    ra_g, dec_g = wcs.all_pix2world(xx, yy, 0)
    sep = SkyCoord(bra*u.deg, bdec*u.deg).separation(SkyCoord(ra_g*u.deg, dec_g*u.deg)).degree
    tsmax = float(np.nanmax(ts))
    mask = ts >= tsmax - 4.61
    return bra, bdec, (float(np.nanmax(sep[mask])) if mask.any() else float("nan"))


def localize(burst, seed_ra, seed_dec, xrt_ra, xrt_dec, ltf_r90, reuse_dir, work_dir,
             tsmap_side=1.0, ts_threshold=25.0, runaway_deg=2.0, max_err90_deg=1.0):
    """Hybrid LTF localizer on the reused SOURCE-class data.

    gtfindsrc (precise) only when the source is detected (finding-map TS >= ts_threshold,
    LTF's 5sigma); otherwise fall back to the bounded finding-map argmax + R_90 and FLAG.
    Safety net: reject a gtfindsrc result that runs away (err90 > max_err90_deg or position
    > runaway_deg from the LTF seed) -> fall back to bounded argmax. Returns a comparison dict.
    """
    reuse_dir, work_dir = Path(reuse_dir), Path(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    scfile = reuse_dir / "ft2.fits"; ltcube = reuse_dir / "ltcube.fits"; expmap = reuse_dir / "expmap.fits"
    ev = work_dir / "events.fits"
    shutil.copy(reuse_dir / "gtmktime.fits", ev)
    seed = SkyCoord(seed_ra*u.deg, seed_dec*u.deg)

    write_base_model(work_dir / "model_base.xml", burst, seed_ra, seed_dec, include_grb=True)
    n4 = add_4fgl(work_dir / "model_base.xml", seed_ra, seed_dec, work_dir / "model.xml")
    run_gtdiffrsp(ev, scfile, work_dir / "model.xml")
    fit = fit_unbinned(ev, scfile, ltcube, expmap, work_dir / "model.xml",
                       work_dir / "model_fitted.xml", burst)
    strip_grb(fit["fitted_xml"], work_dir / "model_nogrb.xml", burst)
    rp, dp, tsmax = run_gttsmap(ev, scfile, ltcube, expmap, work_dir / "model_nogrb.xml",
                                work_dir / "tsmap.fits", seed_ra, seed_dec, side=tsmap_side)
    bra, bdec, fm_r90 = findmap_r90(work_dir / "tsmap.fits")   # bounded fallback

    flags = []
    gf = None
    if tsmax < ts_threshold:
        ra, dec, err90, method = bra, bdec, fm_r90, "findmap_argmax"
        flags.append(f"below_TS{int(ts_threshold)}")
        if fit["ts"] < 4:
            flags.append("undetected")
    else:
        gra, gdec, gerr68 = run_gtfindsrc(ev, scfile, ltcube, expmap, fit["fitted_xml"],
                                          work_dir / "findsrc.txt", bra, bdec, burst)
        gerr90 = gerr68 * 1.422
        gmove = float(SkyCoord(gra*u.deg, gdec*u.deg).separation(seed).deg)
        gf = dict(ra=gra, dec=gdec, err90=gerr90, move_from_seed_deg=gmove)
        if gerr90 > max_err90_deg or gmove > runaway_deg:
            ra, dec, err90, method = bra, bdec, fm_r90, "findmap_argmax"
            flags.append("gtfindsrc_runaway_rejected")
        else:
            ra, dec, err90, method = gra, gdec, gerr90, "gtfindsrc"

    ours = SkyCoord(ra*u.deg, dec*u.deg)
    res = dict(
        burst=burst, method=method, flags=flags, n_4fgl=n4,
        n_events=int(fits.getval(str(ev), "NAXIS2", "EVENTS")),
        our_ra=ra, our_dec=dec, our_err90_deg=err90,
        TS_findmap=tsmax, ts_like=fit["ts"], grb_index=fit["grb_index"],
        gal_norm=fit["gal_norm"], gal_pegged=fit["gal_pegged"], fit_retcode=fit["retcode"],
        findmap_argmax=dict(ra=bra, dec=bdec, r90_deg=fm_r90), gtfindsrc=gf,
        seed_ra=seed_ra, seed_dec=seed_dec, ltf_r90_deg=ltf_r90, xrt_ra=xrt_ra, xrt_dec=xrt_dec,
        d_our_xrt_arcmin=float(ours.separation(SkyCoord(xrt_ra*u.deg, xrt_dec*u.deg)).arcmin),
        d_our_ltf_arcmin=float(ours.separation(seed).arcmin),
        d_ltf_xrt_arcmin=float(seed.separation(SkyCoord(xrt_ra*u.deg, xrt_dec*u.deg)).arcmin),
    )
    (work_dir / "result_ourmethod.json").write_text(json.dumps(res, indent=2))
    return res
