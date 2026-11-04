"""Assemble phase-0 tables from archived reports; never invoke Fermitools."""
import csv
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
RUNS = ROOT / "RubinLAT_data/runs"
CASES = [("SN CLI profile", "SN2017egm_W2", "", "SN2017egm"),
         ("SN paper-recipe crosscheck (informational)", "SN2017egm_W2", "_paper", "SN2017egm"),
         ("GRB 090902B", "GRB090902B", "", "GRB090902B"),
         ("Empty field", "EMPTYFIELD2", "", "EMPTYFIELD2"),
         ("Empty field + injection", "EMPTYFIELD2", "_inj", "EMPTYFIELD2")]


def read(wd, target):
    report = json.loads((wd / "rubinlat_report/report.json").read_text())
    lk = report["likelihood"]
    free = {(p["source"], p["param"]): p for p in lk["fit_quality"]["free_params"]}
    norms = {}
    for s in ET.parse(wd / "model_fitted.xml").getroot().findall("source"):
        spec = s.find("spectrum")
        for p in spec.findall("parameter"):
            if p.attrib["name"] not in ("Prefactor", "norm", "Normalization"):
                continue
            attr = p.attrib
            fp = free.get((s.attrib["name"], attr["name"]))
            norms[s.attrib["name"]] = dict(
                value=fp["value"] if fp else float(attr["value"]),
                error=fp["error"] if fp else None,
                scale=float(attr["scale"]), free=attr["free"] == "1")
    gate = json.loads((wd / "gate.json").read_text()) if (wd / "gate.json").exists() else None
    return dict(path=str(wd), target=target, likelihood=lk, norms=norms, gate=gate)


def fmt(x):
    return "n/a" if x is None else f"{x:.9g}"


def norm(row, source, physical=False):
    p = row["norms"].get(source)
    if p is None:
        return "absent from model"
    scale = p["scale"] if physical else 1
    text = fmt(p["value"] * scale)
    return text + (" ± " + fmt(p["error"] * scale) if p["free"] else " (fixed)")


def metric_rows(row):
    lk, fq = row["likelihood"], row["likelihood"]["fit_quality"]
    index = fmt(-lk["index"]) + " ± " + fmt(lk["index_err"]) if lk["index"] is not None else "n/a"
    if lk["index_err"] == 0:
        index += " (fixed)"
    return dict(TS=fmt(lk["ts"]), **{
        "Γ ± error": index,
        "Target N0 ± error [ph cm⁻² s⁻¹ MeV⁻¹ at 1 GeV]": norm(row, row["target"], True),
        "Galactic norm": norm(row, "GalDiffuse"),
        "Isotropic norm": norm(row, "IsoDiffuse"),
        "J1008.1+4706 norm / catalog value": norm(row, "4FGL J1008.1+4706"),
        "J1015.0+4926 norm / catalog value": norm(row, "4FGL J1015.0+4926"),
        "Fit status": str(lk["fit_status"]),
        "Nuisances at bound / bad errors": f"{fq['nuisance_at_bound']} / {fq['bad_errors']}",
        "Covariance available": str(fq["covariance_available"]),
        "95% UL [ph cm⁻² s⁻¹, 0.1–100 GeV]": fmt(lk["upper_limit"]),
        "UL status": lk["ul_status"] or "n/a (detection)",
        "Target predicted counts": fmt(lk["npred"]),
        "Gate verdict": row["gate"]["gate"] if row["gate"] else (
            "included in EMPTY gate" if row["target"] == "EMPTYFIELD2"
            else "not separately gated (informational)")})


def main():
    pairs = []
    for label, base, suffix, target in CASES:
        pairs.append(dict(label=label, r5=read(RUNS / (base + "_r5" + suffix), target),
                          r6=read(RUNS / (base + "_r6_isoedisp" + suffix), target)))
    (OUT / "comparison.json").write_text(json.dumps(pairs, indent=2) + "\n")
    gates = [pairs[i]["r6"]["gate"]["gate"] for i in (0, 2, 3)]
    m = [f"VERDICT: CLAIM CONFIRMED; gates SN={gates[0]} GRB={gates[1]} EMPTY={gates[2]}", "",
         "# Phase 0: isotropic energy dispersion — 2026-10-23", "",
         "## Primitive evidence", "",
         'FSSC specifies “setting apply_edisp=false in the spectrum element”. '
         '[Authoritative guidance](https://fermi.gsfc.nasa.gov/ssc/data/analysis/documentation/Pass8_edisp_usage.html). '
         "The installed package is Fermitools 2.2.0, conda build `py39h5f0296b_0`, Python 3.9, "
         "in `/Users/salim/anaconda3/envs/threeML`.", "",
         "The empirical test loads the **same cached `SN2017egm_W2_r5` srcmaps, livetime cube and exposure map**, "
         "with `BinnedConfig(edisp_bins=-2)`, into two sequential BinnedAnalysis objects. No fit is performed. "
         "The first reads the original `model.xml`; the second differs only by moving the isotropic flag "
         "from `<source>` to `<spectrum>` (XML serialization whitespace also changes). All parameters, "
         "including isotropic normalization 1, remain identical. The installed C++ library reports "
         "`getSource('IsoDiffuse').use_edisp()` = **True → False**. "
         "The C++ accessor is shipped at "
         "`/Users/salim/anaconda3/envs/threeML/include/fermitools/Likelihood/Source.h:105`: "
         "`bool use_edisp() const { return m_useEdisp; }`. Predicted counts below come from "
         "the C++ `modelCountsSpectrum`, declared in `Likelihood/BinnedLikelihood.h:561`.", "",
         "**The `<spectrum>` element is read; the attribute on `<source>` fails to disable isotropic edisp.** "
         "This is an installed-library behavioral test, not an inference from Python wrapper text. "
         "No local C++ parser implementation was found; the empirical route establishes its behavior.", "",
         "Reproducer: `verify_iso_edisp.py`; artifacts: `primitive.log`, `primitive_spectrum.xml`, "
         "`iso_counts_primitive.json`, `iso_counts_primitive.csv` (all beside this report).", "",
         "| Energy [MeV] | `<source>` false (edisp ON) | `<spectrum>` false (edisp OFF) | Δ counts | Δ % |",
         "|---|---:|---:|---:|---:|"]
    for row in csv.DictReader((OUT / "iso_counts_primitive.csv").open()):
        r = {k: float(v) for k, v in row.items()}
        m.append(f"| {r['emin_mev']:.6g}–{r['emax_mev']:.6g} | {r['r5_or_source']:.9g} | {r['r6_or_spectrum']:.9g} | {r['delta']:+.9g} | {100*r['fractional_delta']:+.6f} |")
    prim = json.loads((OUT / "iso_counts_primitive.json").read_text())
    m += [f"| **Total** | **{prim['first']['total']:.9f}** | **{prim['second']['total']:.9f}** | **{prim['delta_total']:+.9f}** | **{100*prim['fractional_delta_total']:+.6f}** |", "",
          "## Minimal code diff", "",
          "The XML-writer scan covered `engine/`, `code/`, Python/shell writers and XML templates. "
          "Only `engine/prep.py::_iso_block` had the misplaced attribute. `engine/fgl_xml.py` emits "
          "catalog-source spectra and has no `apply_edisp`; the vendored unbinned model writer has no misplaced flag. "
          "Only the flag placement and the three regression drivers' output constants changed. "
          "Profiles, thresholds and the Γ interval [1.7, 2.6] are unchanged.", "", "```diff",
          (OUT / "phase0.patch").read_text().rstrip(), "```", "",
          "## r5 versus r6", "",
          "Values/errors are read from each archived report's `likelihood.fit_quality.free_params`; "
          "XML supplies normalization scales and fixed parameters. N0 is the target differential normalization "
          "at 1000 MeV. Diffuse norms are dimensionless; catalog norms are factors multiplying "
          "J1008.1+4706's `5.105115e-16` and J1015.0+4926's `6.17624e-12` "
          "ph cm⁻² s⁻¹ MeV⁻¹ at their respective catalog pivots. Every free nuisance is included. "
          "A null UL for a detection means the unchanged driver did not calculate one.", ""]
    for pair in pairs:
        m += ["### " + pair["label"], "", "| Metric | r5 | r6_isoedisp |", "|---|---:|---:|"]
        a, b = metric_rows(pair["r5"]), metric_rows(pair["r6"])
        m += [f"| {key} | {a[key]} | {b[key]} |" for key in a]
        m += [""]
    for version in ("r5", "r6"):
        g = pairs[2][version]["gate"]
        e = pairs[3][version]["gate"]
        m += [f"- {version}: GRB refined–XRT separation = {g['d_refined_xrt_deg']:.9g} deg "
              f"(threshold ≤0.1 deg); injected events analyzed = {e['n_injected_analyzed']}; "
              f"injection TS = {e['ts_injected']:.9g} (threshold ≥25)."]
    m += ["", "## Fitted isotropic predicted counts", "",
          "Reloaded each run's own `model_fitted.xml` and its own products without refitting. "
          "These differences include the fitted normalization response; the primitive table above isolates "
          "the flag at identical parameters. XML writes fitted values to about 10 significant digits.", "",
          "| SN model | r5 counts | r6 counts | Δ counts | Δ % |", "|---|---:|---:|---:|---:|"]
    for label, suffix in (("CLI", ""), ("Paper recipe", "_paper")):
        d = json.loads((OUT / ("iso_counts_fitted" + suffix + ".json")).read_text())
        m.append(f"| {label} | {d['first']['total']:.9f} | {d['second']['total']:.9f} | {d['delta_total']:+.9f} | {100*d['fractional_delta_total']:+.6f} |")
    m += ["", "Per-energy-bin fitted counts are in `iso_counts_fitted.csv` and `iso_counts_fitted_paper.csv`.", "",
          "## New run directories", ""]
    m += ["- `" + pair["r6"]["path"] + "`" for pair in pairs]
    m += ["", "## Execution and preservation", "",
          "Base HEAD: `d13b1107b58371e7c3f6183cebbd9e677caf8501`. "
          "Started with all five r6 directories absent. Rebuilt every preparation product from the existing "
          "cached SSC fetches, then ran SN CLI → SN paper recipe → GRB → empty field/injection, "
          "serially. The primitive count test completed before the first regression; fitted-count "
          "extraction ran only after all regressions. No concurrent Fermitools analysis was launched by this job. "
          "Regression exit codes were SN=1, GRB=0, EMPTY=0; the SN exit records the scientific gate failure "
          "(`execution_status.json`).", "",
          "```bash", "cd /Users/salim/Desktop/Projects/RubinLAT",
          "source /Users/salim/anaconda3/etc/profile.d/conda.sh",
          "conda activate /Users/salim/anaconda3/envs/threeML",
          "# Primitive test before the engine patch:",
          "python -u audits/orcus_pipeline_2026-10-23/verify_iso_edisp.py",
          "# After applying phase0.patch, on absent r6 output directories:",
          "python -u engine/regress_sn2017egm.py  # expected exit 1 if SN gate fails",
          "python -u engine/regress_grb090902b.py",
          "python -u engine/regress_emptyfield.py",
          "python -u audits/orcus_pipeline_2026-10-23/verify_iso_edisp.py --fitted",
          "python audits/orcus_pipeline_2026-10-23/summarize_phase0.py", "```", "",
          "Logs: `regress_sn2017egm_r6_isoedisp.log`, `regress_grb090902b_r6_isoedisp.log`, "
          "`regress_emptyfield_r6_isoedisp.log`, `fitted_counts.log`. Engine hashes were recorded before "
          "the clean runs in `engine_sha256.json`; r5 and protected-file hashes are in `baseline_sha256.json`. "
          "The final hash checks are recorded in `preservation_check.json`: all 440 baseline files "
          "(including r5, `.gitignore` and `profiles.py`) are unchanged, with no r5 files added or missing; "
          "all 13 engine-file hashes match the pre-run snapshot. The free/frozen isotropic XML "
          "checks and `git diff --check` also passed. No commit, process kill, "
          "or `.env` access was performed. `.gitignore` was not edited by this job.", "",
          "## Interpretation and surprises", "",
          "The historical no-op conclusion in `audits/M1b_engine/run4/KNOWN_LIMITS.md:214–242` and "
          "`audits/M1b_engine/edisp_attribute_investigation.json` is refuted for this installed version. "
          "A source-element toggle cannot establish whether the spectrum-element control works. "
          "The archived records are retained unchanged; this report supersedes that conclusion. "
          "`AUDIT_PROTOCOL.md` itself contains no `apply_edisp`/no-op claim.", "",
          "The SN CLI gate fails **only the Γ condition**: TS remains inside [20,40], the optimizer "
          "returns 0, covariance is available, and there are no nuisance-bound or error-quality flags. "
          "Γ moves from 2.488354550 ± 0.339271873 to 2.988798680 ± 0.385647377; TS moves from "
          "28.874819395 to 32.191576311. This reproduces the earlier codex r4 numerical finding "
          "(`audits/M1b_engine/run4/codex_findings.md:10074`). The Galactic norm shifts from "
          "0.407819424 to 0.883490672, and the isotropic norm from 1.553454421 to 1.191022349. "
          "The correction therefore does not restore the SN Γ gate; its disposition remains with the PI.", "",
          "The GRB, empty-field and injected-field **entire report JSON objects are identical to r5**, "
          "including fit diagnostics, UL and localization results (`preservation_check.json`). "
          "These unbinned gates remain PASS. The paper-recipe SN run is informational: it reports "
          "Γ = 2.988336739 ± 0.351628611 and TS = 33.069177118, with status 0; it has no independent gate.", "",
          "Every HDU data array in the freshly rebuilt SN CLI `gtmktime.fits`, `ltcube.fits`, "
          "`ccube.fits`, `bexpmap.fits` and `srcmaps.fits` is exactly equal to r5 "
          "(`sn_product_array_comparison.json`). Source-map equality does **not** imply equality "
          "of dispersed model counts: the flag is honored during likelihood count evaluation. "
          "The generated model's only attribute differences are the flag removal and insertion "
          "(`model_attribute_diff.json`).", "",
          "Both r5 and r6 logs contain the same `Drm_Cache::update Measured counts < 0` warning "
          "for fixed source J1036.2+5701 in energy bin 23, at approximately −6.4e−16 counts. "
          "It predates this change and is recorded here without modifying the model.", ""]
    (OUT / "REPORT_phase0.md").write_text("\n".join(m) + "\n")


if __name__ == "__main__":
    main()
