"""Diffuse-treatment sensitivity for the GRB channel (codex M1b r3 F8).

Run-3 KNOWN_LIMITS claimed the frozen-vs-free diffuse treatments agreed "to
<1%" for GRB 090902B. That claim was never measured and is wrong. This script
measures it, on the pinned r3 products, for the three candidate treatments,
and archives the result as the justification artifact.
"""
import json
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE))
from rubinlat_search import fermi_env, _fit_with_status   # noqa: E402

WD = ENGINE.parent / "data" / "runs" / "GRB090902B_r3"
NAME = "GRB090902B"


def run(gal_free: bool, iso_free: bool) -> dict:
    from UnbinnedAnalysis import UnbinnedObs, UnbinnedAnalysis
    obs = UnbinnedObs(str(WD / "diffrsp.fits"), str(WD / "ft2.fits"),
                      expMap=str(WD / "expmap.fits"),
                      expCube=str(WD / "ltcube.fits"), irfs="P8R3_SOURCE_V3")
    like = UnbinnedAnalysis(obs, str(WD / "model.xml"), optimizer="NewMinuit")
    for src, free in (("GalDiffuse", gal_free), ("IsoDiffuse", iso_free)):
        spec = like.model[src].funcs["Spectrum"]
        pname = "Prefactor" if src == "GalDiffuse" else "Normalization"
        spec.getParam(pname).setFree(bool(free))
    rc, q = _fit_with_status(like, target=NAME)
    out = dict(gal_free=gal_free, iso_free=iso_free,
               ts=float(like.Ts(NAME, reoptimize=True)), ret_code=rc,
               nuisance_at_bound=q["nuisance_at_bound"],
               bad_errors=q["bad_errors"])
    for src, pname in (("GalDiffuse", "Prefactor"), ("IsoDiffuse", "Normalization")):
        p = like.model[src].funcs["Spectrum"].getParam(pname)
        out[src] = dict(value=float(p.value()), error=float(p.error()))
    return out


if __name__ == "__main__":
    fermi_env(pfiles_dir=WD / "pfiles_sens")
    res = [run(False, False), run(False, True), run(True, True)]
    base = res[0]["ts"]
    for r in res:
        r["ts_rel_diff_vs_both_frozen"] = (r["ts"] - base) / base
        lbl = f"gal_free={r['gal_free']} iso_free={r['iso_free']}"
        print(f"{lbl:34s} TS={r['ts']:10.4f}  "
              f"({r['ts_rel_diff_vs_both_frozen']:+.2%})  rc={r['ret_code']}  "
              f"at_bound={r['nuisance_at_bound']}")
        print(f"    Gal={r['GalDiffuse']['value']:.4f}+/-{r['GalDiffuse']['error']:.4f}  "
              f"Iso={r['IsoDiffuse']['value']:.4f}+/-{r['IsoDiffuse']['error']:.4f}")
    (ENGINE.parent / "audits" / "M1b_engine" /
     "diffuse_sensitivity_090902B.json").write_text(json.dumps(res, indent=2))
    print("\narchived -> audits/M1b_engine/diffuse_sensitivity_090902B.json")
