#!/usr/bin/env python3
"""Render the authorized R3 note from the computed, provenance-rich sidecar.

Run after compute_timescales.py. Source statements and report presentation constants
are added to report_context before rendering; numerical results are never invented
or silently filled when a computed field is absent.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SIDECAR = HERE / "timescales_R3.json"
NOTE = ROOT / "notes/orcus_LAT_timescales_R3_2026-10-24.md"
ORDER = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "C2", "C4"]
SCRATCH = "/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad"

# These are reviewed local-source statements, not computed performance results.
# They are copied into JSON before they are used in the document.
CONTEXT = {
    "family_count": 11,
    "section_word_limit": 200,
    "physical_family_completeness_count": 0,
    "labels": {
        "F1": "GRB", "F2": "FXT", "F3": "ORPH", "F4": "SLSN",
        "F5": "IIn", "F6": "CCSN", "F7": "TDE", "F8": "LFBOT",
        "F9": "NOVA", "C2": "generic ladder", "C4": "gap scan",
    },
    "source_paths": {
        "SPEC": str(ROOT / "notes/orcus_LAT_analysis_spec_r2_2026-10-23.md"),
        "TXT/<id>": SCRATCH + "/txt/<id>.txt",
        "ARX/<id>": SCRATCH + "/arx/<id>.txt",
        "CMP": SCRATCH + "/lat_compare_report.md",
        "TGT": str(ROOT / "notes/sn2017egm_regression_target.md"),
        "FXT": "/Users/salim/Desktop/Projects/FXTs/FXT_LAT_draft/FXT_ms_canonical.tex",
        "FBM": "/Users/salim/Desktop/Projects/FBOTs_LAT/paper/FBOT_ms_v7.tex",
        "FB-LIT": "/Users/salim/Desktop/Projects/FBOTs_LAT/literature/README.md",
        "ORCUS": str(ROOT / "RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/runs/ac79a0dd4ddc427b_sn_800967295_814448978/d13b1107b583_attempt2"),
    },
    "summary": {
        "F1": ["jet prompt / external-shock afterglow", "external trigger", "TXT/1906.11403:2165–2189,3022–3041,4411–4418"],
        "F2": ["heterogeneous engines; GeV kinetics UNSOURCED", "X-ray onset/trigger", "FXT:56,63–65,163–166"],
        "F3": ["external-shock afterglow; GeV kinetics UNSOURCED", "explosion/jet launch posterior", "TXT/2201.12366:110–122,351–359,405"],
        "F4": ["magnetar nebula / Bethe–Heitler opacity", "explosion plus transparency time", "ARX/2604.16595:1; CMP:132–135,183"],
        "F5": ["CSM shock; transparent/calorimetric conditional case", "dynamical age, registered to optical peak", "TXT/1807.01460:432–447,716–753; TXT/1506.01647:394–403"],
        "F6": ["wind shock; a specified inverse-time benchmark", "explosion posterior", "TXT/2404.10487:283–300,580–586"],
        "F7": ["jet inverse Compton / hadronic outflow", "jet onset; disruption latent", "TXT/1601.02734:47–57,214–237; TXT/2005.05340:301–309"],
        "F8": ["jet / magnetar nebula / inverse Compton", "explosion/engine onset", "FBM:143–146,884–910; FB-LIT:40–51"],
        "F9": ["ejecta/internal or external shocks", "optical peak; eruption model", "TXT/1408.0735:23–31,64–66; TXT/2207.02921:257–263,320–325"],
        "C2": ["no common physical mechanism; box DESIGN", "known onset benchmark; operational first detection", "SPEC:84,227"],
        "C4": ["unknown-onset flash DESIGN", "finite optical gap or external onset bound", "SPEC:86,228,835,868–879"],
    },
    "family_prose": {
        "F1": """Jet prompt emission and external-shock afterglow motivate different clocks (TXT/1906.11403:3022–3041). The catalog describes a late power-law decay and a broad index distribution (:2165–2189); neither establishes a universal rise law. Use the independently recorded gamma-ray trigger, including timing uncertainty. Optical last nondetection is unnecessary with that trigger; without it, use the orphan/gap route. The finite templates use observed post-peak tails (:4411–4418), with an instantaneous start and terminal cutoff imposed as DESIGN restrictions. Retain the published ladder operationally and compare additional benchmark windows using their union trial count. A failed r2 benchmark efficiency is evidence against a universal coverage claim. Re-randomize spacecraft phase in paired injections; an ideal constant-exposure result cannot certify the shortest windows, and few-photon optimization is amplitude-dependent.""",
        "F2": """The local manuscript calls the population “heterogeneous” and names merger, magnetar, off-axis jet and disruption channels (FXT:63–65). It reports no significant GeV detection (FXT:56). Consequently, numeric GeV onset, rise, duration and decay ranges are **UNSOURCED**; X-ray durations do not supply those ranges. Anchor to the independently measured X-ray onset/trigger (FXT:163), propagate onset uncertainty and optical-model lag, and retain r2. A missing optical nondetection is harmless with a reliable X-ray onset; without either, the physical age is unbounded. Optimize a supplied channel-specific f(t−t_on;θ), paying for each window and clock hypothesis. The comparison table therefore gives formulas and unavailable flux thresholds. Recovery injections await that physical template; test the existing ladder on the measured X-ray history only as an explicitly conditional cross-band proxy.""",
        "F3": """An external shock can produce an orphan afterglow, but optical orphan does not uniquely mean off-axis (TXT/2201.12366:110–122). The source warns that estimated onset is uncertain (:405). Numeric GeV rise, peak delay and decay ranges are **UNSOURCED**. Estimate jet/explosion time from a joint optical-rise/decay fit including censored nondetections, with an explicit optical-to-physical lag. First detection is not jet launch: the local example has a preceding GRB trigger (TXT/2201.12366:351–359). Without a useful nondetection or identifiable rise, retain an unbounded earlier age and do not claim gap coverage. Preserve r2 as a baseline; optimize f_jet(t−t_j;θ_view,θ_jet,E,n) only after a sourced GeV model fixes its range. Injections must vary viewing angle and clock posterior; matched external triggers reuse the GRB route with explicit cross-family accounting.""",
        "F4": """The local primary text identifies Bethe–Heitler absorption and magnetar spin-down, with L_sd=L_0/(1+t/T_sd)^2 (ARX/2604.16595:1). It also says T_sd exceeds the transparency time for named targets; a late t^−2 limit is not generally valid at transparency. MOSFiT ejecta/velocity/spin-down posteriors are absent from Orcus, and the transparency estimates themselves differ between text and table (CMP:132–135,183). Thus class-wide numeric onset, rise and decay remain **UNSOURCED**. Fit an explosion posterior from the photometry and nondetection likelihood, retaining optical-emergence lag; missing nondetection leaves an earlier bound unidentified. Parametrically optimize L_sd(t) times energy-dependent transmission, applying cosmological time dilation. The reported delayed block is an event benchmark, not a population range (TGT:99,115–117). Keep r2 until template-specific, opacity-aware injections constrain the missing parameters.""",
        "F5": """Collisionless CSM shocks produce pions and escaping gamma rays (TXT/1506.01647:213–229). A local SN2010jl model specifies L_sh∝t^−α with “α = 3 − a(5 − w)” and model parameters (TXT/1807.01460:432–447,716–719). The conditional benchmark assumes calorimetry and transparent escape, making gamma luminosity track shock power (:737–753). It does not model attenuation, which the source says can remain important (:728–735), or establish family-wide onset/rise/decay bounds. The model clock is dynamical age. Registering optical peak to its breakout age is DESIGN, motivated by the approximate peak–breakout relation (TXT/1506.01647:394–395). Estimate peak from same-filter photometry and preserve alternatives; missing nondetection is acceptable with a bracketed peak, otherwise the offset remains uncertain. Optimize the conditional template while retaining r2; include energy-dependent absorption and clock offsets in injections. The baseline endpoint/fallback ambiguity is listed above (SPEC:92,233; TXT/1506.01647:401–403).""",
        "F6": """The wind-shock model has f∝t^−1 (TXT/2404.10487:283–289), evaluated starting after explosion (:293–300). The dense-CSM crossing estimate supplies the finite benchmark horizon (:580–586). This is a specified wind/Type-II case, not a range for every II/IIb/Ib/Ic event. The benchmark uses an abrupt onset and terminal truncation as DESIGN approximations; its scale is held fixed while endpoints are optimized. Estimate explosion time from a censored early-light-curve fit and propagate emergence lag. Without nondetection or constrained rise, first detection supplies only a one-sided age bound, so the displayed coverage fails to extend to the operational clock. The compact R3 interval concentrates exposure on the bright early decline; r2 already performs well for this benchmark. Inject the stated shape over the clock posterior and real exposure/background strata before changing the class ladder.""",
        "F7": """Jet electrons predict inverse Compton emission: “One would naturally expect inverse-Compton scattering” (TXT/1601.02734:49–51). Local text also supplies gamma-gamma suppression and hadronic alternatives (:214–237; TXT/2005.05340:301–309). Numeric GeV onset, rise, duration and decay are **UNSOURCED**. The long published block was “motivated by the multi-wavelength behavior,” not a measured emission duration (TXT/2005.05340:1017–1021). Anchor jet emission to an independent X-ray/BAT onset; disruption remains latent. Optical peak and first detection do not identify it. Fit optical emergence plus a physically supplied disruption lag; missing nondetection otherwise leaves no finite earlier bound. Parametrically optimize L_jet T_γ or L_shock T_γ, counting any neutrino-clock alternative. Preserve r2, leave numerical sensitivities unavailable, and require the missing time-dependent model before class-representative injections.""",
        "F8": """Jet afterglow and inverse Compton channels are stated locally (FBM:143–146); the magnetar alternative includes opacity, asymmetric escape and cascades (:884–910). The source warning is explicit: “do NOT convert exp(-tau) into a band transmission” (FB-LIT:40–45). Therefore a characteristic transparency epoch cannot supply LAT-band onset, rise, width or decay: those ranges are **UNSOURCED**. The clock is explosion/engine onset, inferred from an optical-emergence fit with censored nondetections and a model-dependent lag. Without a nondetection or identifiable rise, retain the unknown earlier bound; do not start short triggered windows at first detection by assumption (FBM:240–248). Optimize the spectrum-integrated L_engine(t;θ)T(E,t;θ) through the response. Keep the r2 early ladder and late box as references, and require energy-dependent jet/nebula models before physical injection tests.""",
        "F9": """Shocks in ejecta or the companion wind power GeV emission (TXT/1408.0735:23–31). Classical examples have peaks lasting 2–3 days, reached 3–5 days after first LAT detection (:64–66), while reported detected durations span 17–55 days (TXT/1710.04736:235–240). Exposure affects those durations (TXT/1408.0735:565–568). The fast benchmark uses the RS Oph onset, rise, plateau and power-law tail (TXT/2207.02921:257–263,320–325); its interpolation and cutoff at last detection are DESIGN, not population bounds. Fit optical peak per filter, preserving alternatives. Missing nondetection is acceptable with an observed peak; otherwise propagate the uncertain peak rather than equating it to discovery. Add the compact fast benchmark only as a candidate alongside the retained classical scan. Injections include RS Oph parameter variations and classical light curves, treating upper limits as censored values; optical decline time alone cannot predict gamma duration (TXT/1710.04736:78–83).""",
        "C2": """No common emission mechanism exists across admitted objects. This ladder is an explicit mathematical DESIGN for a constant-flux box with known start and duration inside the spec's search horizon (SPEC:84,227), not a physical population prediction. Fit the clock before choosing intervals; operational first detection is only a proxy. With no nondetection, neither the earlier start nor a rising source's peak is identified. For uniform exposure/background the box efficiency is sqrt(min(T,w)/max(T,w)); equal spacing in log duration gives an analytic minimum-cardinality covering ladder. The sidecar stores its continuous-domain certificate. Unknown onset, non-box shapes and actual exposure modulation fall outside that certificate. Inject box durations including between-rung adversaries on real LAT backgrounds, then test non-box shapes separately. Aperture on/off significance requires the actual off-region exposure and counts, unavailable in these likelihood-run summaries.""",
        "C4": """This is a cheap scan for a short unknown-onset flash, not a new GeV mechanism or a triplet test (SPEC:86,868–879). Use a finite last-nondetection/first-detection bracket only when photometry and a source model justify the physical-onset bound. Missing nondetection means NO_BRACKET unless independent observations supply a bound. The analytic design covers continuous box duration and arbitrary onset within its stated constant-exposure domain, with pulses fully contained in the gap and explicit boundary windows. Its minimum certificate concerns the number of distinct widths, not the total scanned intervals. Account for every interval and any likelihood escalation; one calibrated scan statistic retains the internal search penalty. Refine endpoints using real exposure and verify the shortest rung against FT2 cadence. Injections randomize onset, between-rung duration, clock edges and spacecraft phase; confirm performance with the aperture statistic and its matched off-time null.""",
    },
    "method_text": {
        "clock": """Use t_last_nondet as a censored flux measurement in its own filter, not an unconditional physical-explosion bound. Fit the photometry and the reported peak (mjd, mag, filter) jointly, including peak interpolation error and a physical-to-optical lag. For a posterior [t_lo,t_hi], a candidate physical interval [a,b] becomes the conservative union [t_lo+a,t_hi+b], or a preregistered bank of shifted intervals. Widening loses background-limited sensitivity; shifting adds trials. Recompute coverage for the clock posterior rather than applying the table's zero-uncertainty efficiencies unchanged. With no last nondetection, a known external trigger or identifiable rise can constrain the clock; otherwise the earlier age is unbounded and full timing coverage is unavailable. Multiple peaks and alternative trigger associations remain separate hypotheses.""",
        "objective": """Let f(t) be the normalized temporal shape, e(t) the source response and b(t)e(t) the background count rate in the chosen counting statistic. For a window W, set X_W=∫_W f e dt, B_W=∫_W b e dt and S_W=F X_W. In the background limit maximize X_W²/B_W. For few photons use TS_A=2[(S_W+B_W)ln(1+S_W/B_W)−S_W], with a separately treated zero-background limit. Free interval endpoints satisfy f/b=X_W/(2B_W) in the background limit; real GTI boundaries must also be candidates. Optimize each shape's continuous/numerical interval first, then minimize the number of candidate windows meeting the recorded efficiency criteria. Exact-Poisson optima depend on amplitude; checks at named threshold amplitudes do not establish all-flux coverage. Finite set-cover minimality applies only to its stored candidates, shapes and amplitude constraints. Independent intermediate-grid and exposure-phase tests remain necessary; the cheap box ladders also have separate analytic domain certificates.""",
        "trials": """The displayed thresholds use nominal one-sided Gaussian tail probabilities and Bonferroni accounting: p_z=1−Φ(z), τ_K(z)=[Φ⁻¹(1−p_z/K)]². Solve the Poisson TS equation for each window's F, then take the least required F in that ladder; this can select a different window than the background-limit optimizer. The range reported over shapes is an Asimov counting sensitivity, not a recovery quantile or a calibrated LAT discovery flux. The retained operational union pays for all its unique windows. Controls are not additional signal trials, while alternative clocks, new spectral hypotheses and source/period multiplicity add trials beyond these per-object figures. The spec requires empirical nulls and documents limitations of nominal tails (SPEC:304–326); no post-trial significance claim is authorized by this planning calculation.""",
        "exposure": """The run products provide real aggregate count/exposure scales but do not supply a source-effective background history or a common aperture on/off calibration. Whole-ROI events include neighboring sources and, for detected regressions, the target itself. They are used only as explicitly labelled counting-surrogate backgrounds, never as fitted LAT effective backgrounds. Source-response maps or target predicted counts divided by fitted flux provide response estimates under their recorded spectrum/ROI assumptions. Spectral, spatial and nuisance-parameter profiling change the likelihood information, so calibrated likelihood fluxes remain unavailable. Below about 10⁴ s, survey rocking, SAA and direction-dependent response invalidate average-exposure timing guarantees. Before adoption, integrate actual good-time FT2 histories with the source's energy-dependent response, including zero-exposure gaps, and re-optimize/inject at different spacecraft phases. The aggregate proxy does not perform that validation.""",
        "validation": """Run paired r2/R3/operational injections into the same real LAT off-time data, with identical injected photons and nuisance treatment. Draw the family-specific clock posterior and cover background, exposure and spacecraft-phase strata. Include null injections and intermediate/adversarial shapes withheld from set-cover construction. The bank sizes and flux multipliers below are DESIGN allocations; unresolved physical shapes must be supplied before those banks become scientifically executable. Use the actual LAT likelihood for full families and the conditional aperture statistic for the cheap routes. Measure detection fraction, flux bias and the empirical distribution of the maximum over the entire ladder. A modest injection bank tests recovery and coverage but cannot directly establish the extreme null tail needed for a calibrated 5σ claim. No Fermitools or injection jobs were run in this pass.""",
    },
    "f5_ambiguity": {
        "paper_interval_days_relative_to_peak": [-30, 335],
        "alternative_spec_interval_days_relative_to_peak": [-30, 365],
        "year_days_design": 365,
        "source": "TXT/1506.01647:390–403; SPEC:92,233",
    },
    "nova_source_facts": {
        "classical_peak_width_d": [2, 3], "classical_rise_after_first_LAT_detection_d": [3, 5],
        "detected_durations_d": [22, 17, 22, 27, 39, 55],
        "sources": ["TXT/1408.0735:64–66", "TXT/1710.04736:235–240"],
    },
    "paper_source_pointers": {
        "F4": "Additional primary text: Vurm & Metzger, arXiv:2101.05299, ‘Gamma-Ray Thermalization and Leakage from Millisecond Magnetar Nebulae’; identifier verified in ARX/2605.29909:1. The cached SLSN primary papers are already available; the missing input is a usable transport grid and joint physical-parameter posterior.",
        "F5": "Already consulted locally: Murase et al., arXiv:1807.01460, SN2010jl time-dependent model (TXT/1807.01460:432–447,716–753). Additional primary texts to locate/fetch: Murase et al., arXiv:1012.2834 and arXiv:1311.6778, with identifiers verified in ARX/2605.29909:1.",
        "F8": "Already present as local PDFs, to consult for full energy-dependent temporal models: Fang et al., arXiv:1812.11673, and Liu et al., arXiv:2206.03303, in /Users/salim/Desktop/Projects/FBOTs_LAT/literature/ (FB-LIT:8–10). They are not missing PDFs; the current local-text summaries do not supply the required LAT-band shape grid.",
    },
}


def cell(value):
    if value is None:
        return "—"
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False)
    return str(value).replace("|", "\\|").replace("\n", " ")


def num(value, sig=4):
    if value is None:
        return "unavailable"
    value = float(value)
    if not math.isfinite(value):
        return "unavailable"
    return f"{value:.{sig}g}"


def readable(value):
    text = str(value)
    for old, new in {"full2d": "full 2 d", "100,1000,10000s": "100, 1000, 10000 s",
                     "10s disabled": "10 s disabled", "duration100s": "duration 100 s",
                     "through2d": "through 2 d", "known2d": "known 2 d",
                     "duration1 through365d": "duration 1 through 365 d",
                     "default0.90": "default 0.90", "via--eta": "via --eta",
                     "admission,100s": "admission, 100 s", "nominal3sigma/5sigma": "nominal 3σ/5σ",
                     "TypeII": "Type II", "F1/F6/F9": "F1/F6/F9"}.items():
        text = text.replace(old, new)
    return text


def interval(values):
    if values is None:
        return "unavailable"
    if isinstance(values, (int, float)):
        return num(values)
    if len(values) == 2:
        return num(values[0]) if values[0] == values[1] else f"{num(values[0])}–{num(values[1])}"
    return cell(values)


def minimum_eff(family, key):
    comp = family.get("comparison") or {}
    value = (comp.get("efficiency_" + key) or {}).get("min")
    return "UNSOURCED / unavailable" if value is None else f"{100 * value:.2f}%"


def table(headers, rows):
    return "\n".join([
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
        *["| " + " | ".join(cell(v) for v in row) + " |" for row in rows],
    ])


def format_sensitivity(family, ladder):
    sensitivity = family.get("sensitivity") or {}
    values = (sensitivity.get("ranges") or {}).get(ladder)
    if not values:
        return "UNAVAILABLE; parametric"
    return f"{interval(values.get('F3'))} / {interval(values.get('F5'))}"


def certificate_text(certificate):
    if not certificate:
        return "unavailable"
    if certificate.get("kind", "").startswith("analytic"):
        return f"{certificate['kind']}; minimum {certificate['minimum_cardinality']}; {certificate.get('formula', '')}"
    terms = [str(certificate.get("kind", "finite cover"))]
    for key, label in [("minimum_cardinality", "selected"), ("integer_lower_bound", "lower bound"),
                       ("constraint_count", "constraints"),
                       ("candidate_windows", "candidates"), ("mip_gap", "solver gap")]:
        if key in certificate:
            terms.append(label + " " + num(certificate[key], 8))
    return "; ".join(terms)


def numeric_shape_description(family, data):
    comparison = family.get("comparison") or {}
    templates = comparison.get("templates") or []
    params = [x.get("parameters", {}) for x in templates]
    if family["id"] == "F1":
        pairs = "; ".join(f"({num(p['onset_s'])} s, {num(p['alpha'])})" for p in params)
        return f"Observed post-peak (t_peak, α) pairs: {pairs}; f=(t/t_peak)^−α. Instant onset at peak and cutoff {num(params[0]['cut_s'])} s are DESIGN. Rise, prompt pulses, flares and slope uncertainty are excluded."
    if family["id"] == "F5":
        p = params[0]
        day = data["constants"]["seconds_per_day"]
        age0, age1, shift = p["onset_s"]/day, p["cut_s"]/day, p["clock_shift_s"]/day
        return f"Conditional transparent, calorimetric SN2010jl model: f=[(t_peakrel+{num(shift)} d)/{num(age0)} d]^−{num(p['alpha'])} on peak-relative [{num(age0-shift)}, {num(age1-shift)}] d. Model ages [{num(age0)}, {num(age1)}] d are sourced. Peak=breakout-age registration and transparent escape are DESIGN conditions; no rise or evolving-opacity coverage."
    if family["id"] == "F6":
        scale = data["constants"]["seconds_per_day"]
        cutoffs = ", ".join(num(p["cut_s"] / scale) for p in params)
        return f"Wind-shock f=(t/{num(params[0]['onset_s']/scale)} d)^−{num(params[0]['alpha'])}; cutoff at {cutoffs} d. Abrupt onset/cutoff are DESIGN. Other CCSN mechanisms and clock/exposure uncertainty are excluded."
    if family["id"] == "F9":
        p = data["sources"]["nova"]["values"]
        grids = "; ".join(key + "={" + ", ".join(num(v) for v in sorted({row[key] for row in params})) + "}" for key in ["rise", "decay", "optical_peak_d"])
        return f"RS Oph: u=t_since_optical_peak+p. Zero before {num(p['onset_d'])} d; rise (u/{num(p['peak_d'])})^a to {num(p['peak_d'])} d; flat through {num(p['plateau_end_d'])} d; tail (u/{num(p['plateau_end_d'])})^−b through {num(p['last_detection_design_cut_d'])} d. {grids}. Interpolation and cutoff at last detection are DESIGN; not classical-nova population bounds."
    if not params:
        return readable(family.get("predicted_shape"))
    keys = sorted(set().union(*(set(p) for p in params)))
    unique = {key: sorted({p[key] for p in params if key in p}) for key in keys}
    compact = {}
    for key, values in unique.items():
        compact[key] = values if len(values) <= 8 else [min(values), max(values)]
    printable = "; ".join(key + "=" + ", ".join(num(v) for v in values) for key, values in compact.items())
    return readable(family.get("predicted_shape", "")) + " Parameters: " + printable


def window_text(family, bank, seconds_per_day):
    row = family[bank]
    windows = row.get("windows_s") or []
    key = family["id"]
    if key == "F9" and bank == "r2":
        width = (windows[0][1] - windows[0][0]) / seconds_per_day
        step = (windows[1][0] - windows[0][0]) / seconds_per_day
        return f"{num(width)} d windows; starts {num(windows[0][0]/seconds_per_day)} to +{num(windows[-1][0]/seconds_per_day)} d, step {num(step)} d"
    if key == "F8" and bank == "r2":
        lengths = ", ".join(num(w[1]) for w in windows[:-1])
        late = [num(v/seconds_per_day) for v in windows[-1]]
        return f"Cumulative {lengths} s; late [{late[0]}, {late[1]}] d"
    if key == "F7" and bank == "r2":
        base = "; ".join(f"[{num(a)},{num(b)}]" for a,b in windows[:-1])
        return base + f" s; {num((windows[-1][1]-windows[-1][0])/seconds_per_day)} d block"
    if key == "C2":
        return "Cumulative " + ", ".join(num(w[1]/seconds_per_day, 6) for w in windows) + " d"
    return readable(row["window_text"])


def ratio_range(values):
    return interval([values["min"], values["max"]]) if values else "unavailable"


def parametric_appendix(families):
    return "\n\n".join(
        f"**{key}.** {cell(families[key].get('parametric', 'Supply a sourced f(t;θ), the source response and the background statistic; solve the common equations above.'))}"
        for key in ORDER if families[key].get("status") == "UNSOURCED_SHAPE"
    )


def main():
    data = json.loads(SIDECAR.read_text())
    families = data["families"]
    missing = set(ORDER) - set(families)
    if missing:
        raise ValueError(f"Missing families: {sorted(missing)}")
    data["report_context"] = CONTEXT
    context = data["report_context"]
    designed = sum(families[k].get("status") == "DESIGNED_BENCHMARK" for k in ORDER)
    unsourced = sum(families[k].get("status") == "UNSOURCED_SHAPE" for k in ORDER)
    summary_rows = []
    for key in ORDER:
        f = families[key]
        mechanism, clock, refs = context["summary"][key]
        summary_rows.append([
            key + " " + context["labels"][key], mechanism, clock,
            window_text(f, "r2", data["constants"]["seconds_per_day"]), window_text(f, "r3", data["constants"]["seconds_per_day"]),
            f"{f['r2']['trials']} → {f['r3']['trials']}",
            minimum_eff(f, "r2") + " → " + minimum_eff(f, "r3"), refs,
        ])
    pieces = [
        f"VERDICT: DESIGNED {designed}/{context['family_count']} families; UNSOURCED {unsourced}",
        table(["family", "mechanism", "clock zero", "r2 windows", "R3 windows", "trials r2→R3", "efficiency r2→R3", "sources"], summary_rows),
        f"**Scope of the verdict.** DESIGNED counts {designed} completed, explicitly bounded benchmark/mathematical designs; it does not count complete physical-class solutions. The number of physical families certified over their full shape, clock and real-exposure ranges is {context['physical_family_completeness_count']}. UNSOURCED counts {unsourced} missing numerical GeV temporal-model ranges, even where a mechanism is sourced. Table efficiencies are the minimum over each declared domain, not population detection probabilities. r2 remains the operational baseline until injection validation. A compact benchmark ladder and the retained union are distinct comparisons; the latter pays its own trials. F1/F2 are retained, and a failing F1 benchmark is not called adequate.",
        "## Local source key",
        table(["key", "local path"], context["source_paths"].items()),
        "TXT and ARX citations retain the source's actual line numbering; ARX primary-text extracts are single-line files. A citation to an observing interval supplies a baseline, not a physical light-curve range. Scripts and the JSON sidecar are in `audits/orcus_pipeline_2026-10-23/timescales_R3/`.",
        "## Clock inference and missing nondetections", context["method_text"]["clock"],
        "## Optimization and minimum-window certificates", context["method_text"]["objective"],
    ]
    certificate_rows = []
    for key in ORDER:
        f = families[key]
        if f.get("status") == "DESIGNED_BENCHMARK":
            certificate_rows.append([key, (f.get("comparison") or {}).get("template_count"),
                                     numeric_shape_description(f, data), certificate_text(f["r3"].get("minimum_certificate"))])
    pieces += [table(["family", "templates", "coverage domain", "minimum certificate"], certificate_rows),
               f"The coverage target is η={num(data['constants']['eta'])} (D44), not a recovery probability. For the analytic box ladders, q=η^−4 and w_i=T_min η^−2 q^i; adjust the last rung to η²T_max. The gap scan also requires its recorded start-step fraction and edge-aligned windows. This certifies the number of distinct widths, not minimum total scan cost. For rectangular pulses with constant known background, the corresponding Poisson-TS retention is at least the squared background-limit retention; that statement excludes an estimated aperture background and exposure modulation.",
               "## Exposure and measured run scales", context["method_text"]["exposure"]]
    # Calibration schema is supplied by compute_timescales.py; the full dictionary
    # remains in the sidecar even if a display field is absent.
    calibrations = data.get("run_calibrations", {})
    if isinstance(calibrations, list):
        calibration_items = [(x.get("name", str(i)), x) for i, x in enumerate(calibrations)]
    else:
        calibration_items = list(calibrations.items())
    calibration_rows = []
    for name, entry in calibration_items:
        calibration_rows.append([name, num(entry.get("wall_duration_s")),
                                 entry.get("selected_roi_counts"),
                                 num(entry.get("Gamma2_response_cm2s")),
                                 num(entry.get("roi_rate_per_s")),
                                 num((entry.get("FT2_cadence") or {}).get("median_s")),
                                 entry.get("qualification", "Aggregate counting proxy only")])
    pieces += [table(["run", "wall duration (s)", "ROI events", "source exposure proxy (cm² s)", "ROI rate (s⁻¹)", "median FT2 row (s)", "limits"], calibration_rows),
               "## Nominal post-trial counting sensitivity", context["method_text"]["trials"],
               f"All fluxes below are peak photon fluxes in ph cm⁻² s⁻¹ over {num(data['constants']['energy_MeV'][0]/1000)}–{num(data['constants']['energy_MeV'][1]/1000)} GeV at photon index Γ={num(data['constants']['Gamma'])}, with max(f)=1. Each entry is **3σ / 5σ**. Ranges are extrema over the stored sensitivity subset, whose size is shown; they are not extrema over an unsampled continuum. These are nominal Asimov-plus-Bonferroni counting proxies; calibrated LAT likelihood fluxes are unavailable for every family. Corrections cover within-object temporal windows only. Survey/source/quarter multiplicities and the ESC selection penalty remain additional (SPEC:241,274–298)."]
    sensitivity_rows = []
    for key in ORDER:
        f = families[key]
        sensitivity_rows.append([key, format_sensitivity(f, "r2"), format_sensitivity(f, "r3"),
                                 format_sensitivity(f, "operational"),
                                 (f.get("sensitivity") or {}).get("calibration"),
                                 len((f.get("sensitivity") or {}).get("by_template") or []),
                                 (f.get("operational") or f["r2"]).get("trials")])
    pieces.append(table(["family", "r2 F₃ / F₅", "R3 benchmark F₃ / F₅", "retained union F₃ / F₅", "proxy field", "flux templates", "union trials"], sensitivity_rows))
    ratios = []
    for key in ORDER:
        f = families[key]
        s = f.get("sensitivity") or {}
        pair = s.get("paired_flux_ratios")
        if not pair:
            continue
        exact = s.get("poisson_sqrtTS_efficiency", {}).get("r3", {})
        ratios.append([key,
                       ratio_range(pair["r3"]["F3_ratio_to_r2"]) + " / " + ratio_range(pair["r3"]["F5_ratio_to_r2"]),
                       ratio_range(pair["operational"]["F3_ratio_to_r2"]) + " / " + ratio_range(pair["operational"]["F5_ratio_to_r2"]),
                       num((exact.get("at_F3") or {}).get("min")) + " / " + num((exact.get("at_F5") or {}).get("min"))])
    pieces += ["Paired ratios compare the same injected shape. A ratio below unity lowers the required flux; above unity worsens it. The last column measures sqrt(TS_A/TS_A,opt) at each ladder's own nominal threshold flux and applies only to the stored amplitude checks.",
               table(["family", "R3/r2 flux ratio, 3σ / 5σ", "operational/r2 flux ratio, 3σ / 5σ", "minimum R3 Poisson retention, 3σ / 5σ"], ratios)]
    pieces += ["For rows without a physical temporal domain, F_z=min_W S_required(B_W,τ_K(z))/X_W remains the comparison rule. Its numerical value is unavailable until f, timing priors, source response and the background statistic are specified. Equal retained windows imply equal tests; they do not imply a known efficiency.",
               "## Paired injection–recovery allocation", context["method_text"]["validation"]]
    common_injection = families[ORDER[0]]["injection"]
    injection_design = f"Per family: {common_injection['representative_shapes']} representative shapes × {len(common_injection['indices'])} spectra (indices {cell(common_injection['indices'])}) × {len(common_injection['flux_grid'])} flux levels × {common_injection['injections_per_cell']} realizations = {common_injection['total_per_family']} injections. The levels are {cell(common_injection['flux_grid'])}, anchored to the retained operational bank's per-template F₃/F₅, not a mean over the reported range. Allocate those realizations across {common_injection['FT2_phases']} spacecraft phases and {common_injection['background_strata']} background strata; those strata do not multiply the total. For UNSOURCED rows the allocation is reserved, with fluxes and shapes pending. The spectral grid tests response sensitivity; the decision fit remains the spec's fixed index."
    pieces.append(injection_design)
    injection_rows = [[key, families[key]["injection"]["total_per_family"], families[key]["injection"]["family_test"]] for key in ORDER]
    pieces.append(table(["family", "planned injections", "specific recovery/holdout tests"], injection_rows))
    ambiguities = [(key, families[key]["r2"]["ambiguity"]) for key in ORDER if families[key]["r2"].get("ambiguity")]
    if ambiguities:
        pieces += ["## Baseline conventions requiring PI resolution", table(["family", "comparison convention and unresolved choice"], ambiguities)]
    section_words = {}
    for key in ORDER:
        prose = context["family_prose"][key]
        section_words[key] = len(re.findall(r"\S+", prose))
        if section_words[key] > context["section_word_limit"]:
            raise ValueError(f"{key} has {section_words[key]} words")
        pieces += [f"## {key} {context['labels'][key]}", prose]
    papers = []
    for entry in data.get("papers_to_fetch", []):
        updated = dict(entry)
        pointers = [context["paper_source_pointers"][key] for key in entry.get("families", []) if key in context["paper_source_pointers"]]
        updated["need"] = readable(updated["need"]) + (" " + " ".join(pointers) if pointers else "")
        papers.append(updated)
    pieces += ["## Papers and source models to fetch", render_items(papers),
               "## Open PI decisions", render_items(data.get("open_decisions", [])),
               "## Reproduction and limits",
               "Run `PYTHONDONTWRITEBYTECODE=1 python compute_timescales.py`, then `PYTHONDONTWRITEBYTECODE=1 python render_note.py` from the computation directory, using an environment with NumPy, SciPy and Astropy. The first script reads the named run products and uses locally verified source constants recorded in the sidecar; the second enriches that sidecar with sourced report statements and renders this note. No network, Fermitools, engine/spec/worktree edits, or injection jobs are part of these scripts. The sidecar retains template parameters, individual windows, optimization certificates, flux normalization, calibration inputs and residual limitations."]
    output = "\n\n".join(pieces) + "\n"
    data["report_checks"] = {
        "family_section_word_counts": section_words,
        "section_word_limit": context["section_word_limit"],
        "designed_benchmark_count": designed,
        "unsourced_temporal_range_count": unsourced,
        "family_count": context["family_count"],
        "note_path": str(NOTE),
        "all_family_sections_within_limit": True,
    }
    SIDECAR.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    NOTE.write_text(output)
    print(json.dumps(data["report_checks"], indent=2))


def render_items(items):
    if isinstance(items, dict):
        return "\n\n".join(f"**{key}.** {cell(readable(value))}" for key, value in items.items())
    rendered = []
    for item in items:
        if isinstance(item, dict) and "families" in item and "need" in item:
            rendered.append("- **" + ", ".join(item["families"]) + ".** " + item["need"])
        else:
            rendered.append(cell(item))
    return "\n\n".join(rendered) or "None recorded; inspect sidecar limitations."


if __name__ == "__main__":
    main()
