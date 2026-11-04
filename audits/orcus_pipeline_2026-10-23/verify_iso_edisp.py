"""Read cached products, compare the installed C++ model's count spectra.

No fits and no writes to the cached r5 directories. Run from the repo root.
"""
import csv
import gc
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "engine"))
from rubinlat_search import fermi_env

fermi_env(pfiles_dir=OUT / "primitive_pfiles")
from BinnedAnalysis import BinnedAnalysis, BinnedConfig, BinnedObs

RUNS = ROOT / "RubinLAT_data/runs"


def counts(wd, xml):
    obs = BinnedObs(srcMaps=str(wd / "srcmaps.fits"),
                    expCube=str(wd / "ltcube.fits"),
                    binnedExpMap=str(wd / "bexpmap.fits"),
                    irfs="P8R3_SOURCE_V3")
    like = BinnedAnalysis(obs, str(xml), optimizer="NewMinuit",
                          config=BinnedConfig(edisp_bins=-2))
    result = dict(use_edisp=bool(like.logLike.getSource("IsoDiffuse").use_edisp()),
                  energy_edges_mev=list(map(float, like.energies)),
                  counts=list(map(float, like.logLike.modelCountsSpectrum("IsoDiffuse"))))
    result["total"] = sum(result["counts"])
    del like, obs
    gc.collect()
    return result


def compare(label, a, b):
    assert a["energy_edges_mev"] == b["energy_edges_mev"]
    rows = []
    for i, (x, y) in enumerate(zip(a["counts"], b["counts"])):
        rows.append(dict(emin_mev=a["energy_edges_mev"][i],
                         emax_mev=a["energy_edges_mev"][i+1],
                         r5_or_source=x, r6_or_spectrum=y,
                         delta=y-x, fractional_delta=y/x-1))
    with (OUT / (label + ".csv")).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    result = dict(first=a, second=b, delta_total=b["total"]-a["total"],
                  fractional_delta_total=b["total"]/a["total"]-1)
    (OUT / (label + ".json")).write_text(json.dumps(result, indent=2) + "\n")
    print(label, json.dumps({k: v for k, v in result.items() if k not in ("first", "second")}), flush=True)
    print("use_edisp:", a["use_edisp"], "->", b["use_edisp"],
          "total counts:", a["total"], "->", b["total"], flush=True)


if __name__ == "__main__":
    if "--fitted" in sys.argv:
        for suffix in ("", "_paper"):
            r5 = RUNS / ("SN2017egm_W2_r5" + suffix)
            r6 = RUNS / ("SN2017egm_W2_r6_isoedisp" + suffix)
            compare("iso_counts_fitted" + suffix,
                    counts(r5, r5 / "model_fitted.xml"),
                    counts(r6, r6 / "model_fitted.xml"))
    else:
        wd = RUNS / "SN2017egm_W2_r5"
        original = wd / "model.xml"
        tree = ET.parse(original)
        iso = tree.getroot().find("source[@name='IsoDiffuse']")
        assert iso.attrib.pop("apply_edisp") == "false"
        iso.find("spectrum").set("apply_edisp", "false")
        changed = OUT / "primitive_spectrum.xml"
        tree.write(changed, encoding="unicode", xml_declaration=True)
        compare("iso_counts_primitive", counts(wd, original), counts(wd, changed))
