"""rubinlat analysis profiles — THE single source of configuration truth.

Both the end-to-end CLI (rubinlat_run.py) and every regression driver consume
these dicts; neither may restate analysis parameters inline (codex M1b run-1
finding: the SN gate validated a configuration the CLI never ran).

Versioning: bump the release tag when any value changes; the audit MANIFEST
hashes this file, which pins every profile parameter.

UL estimator (predeclared, immutable per release): Bayesian 95% CL via
IntegralUpperLimit.calc_int (Helene 1983) — the convention of the SN reference
paper (A&A 709 A229) and of notes/sn2017egm_regression_target.md. There is NO
fallback estimator: if calc_int fails, the pipeline reports ul=None with
ul_status="failed" and any gate requiring a UL fails closed.
(Disclosure: run-1 used the profile-likelihood UpperLimits first, switched
after the injection fixture exposed its under-coverage at the zero-count
floor; see audits/M1b_engine/run2/KNOWN_LIMITS.md.)
"""

PROFILE_GRB_R3 = dict(
    release="GRB-r3",
    channel="grb",
    # window & selection
    tstart_rel_s=-300.0, tstop_rel_s=1000.0, select_radius_deg=12.0,
    emin_mev=100.0, emax_mev=1e5, zmax_deg=105.0,
    evclass=128, evtype=3, irf="P8R3_SOURCE_V3",
    mktime_filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="yes",
    # model: diffuse + target only (validated stage2 convention for short
    # windows; field sources contribute negligibly in 1300 s).
    # Diffuse norms FROZEN at nominal 1.0: a ~1300 s window has no leverage
    # to fit them and leaving them free drives the isotropic norm into its
    # lower bound (codex M1b run-2: bound-stuck nuisance in all three
    # short-window fits). Freezing at nominal is the standard short-window
    # convention (gtburst). Target power-law index FREE (as in the validated
    # stage2 chain), so detections report a fitted Gamma for sigma_sys.
    field_sources=False,
    gal_norm=1.0, iso_norm=1.0,
    target_index_free=True,
    # detection / refinement
    detection_ts=25.0,
    tsmap_half_deg=0.5, tsmap_binsz_deg=0.02,
    # fit quality: no free parameter may sit within this fraction of its
    # bound range from a bound (target normalization exempt on the UL path)
    bound_tol_frac=1e-3,
    # UL estimator (see module docstring)
    ul_method="bayesian_calc_int_95",
    # sigma_sys covariates: from gtsrcprob photons with P > this threshold;
    # if srcprob fails, sigma_sys is OMITTED (never proxy covariates)
    srcprob_min=0.90,
)

PROFILE_SN_R3 = dict(
    release="SN-r3",
    channel="sn",
    select_radius_deg=15.0, emin_mev=100.0, emax_mev=1e5, zmax_deg=100.0,
    evclass=128, evtype=3, irf="P8R3_SOURCE_V3",
    mktime_filter="(DATA_QUAL>0)&&(LAT_CONFIG==1)", roicut="no",
    npix=200, binsz_deg=0.05, enumbins=24, proj="STG",
    edisp_bins=-2,
    fgl_radius_deg=15.0, fgl_exact_shapes=True, fgl_exclude_radius_deg=0.1,
    # general profile: Gal + iso norms free, field-source norms free < 3 deg
    gal_norm=None, free_radius_deg=3.0, free_sources=(),
    detection_ts=25.0,
    # 2-dof TS convention: index freed whenever frozen-Gamma fit gives TS>=10
    free_index_refit_ts=10.0,
    bound_tol_frac=1e-3,
    ul_method="bayesian_calc_int_95",
    monitor_days=365.0,
)

# Per-target overrides used by regression fixtures ONLY, each with a rationale.
# A regression that applies one must gate with the override DISCLOSED in its
# gate.json (field "profile_overrides").
REGRESSION_OVERRIDES = {
    # SN 2017egm W2: the reference paper's exact spectral-window recipe
    # (A&A 709 A229 Sect. 3.3): Gal norm frozen at their 20-month value,
    # iso free, only the ROI's brightest source free.
    "SN2017egm_W2_paper_recipe": dict(
        gal_norm=0.89, free_radius_deg=0.0,
        free_sources=("4FGL J1015.0+4926",)),
}
