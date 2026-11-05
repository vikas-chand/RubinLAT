# Brief, phase 2: local LAT products service in the Swift-XRT style, plus the small fixes it depends on

You work in the git worktree /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
(branch `orcus-pipeline`; the phase-1 work is uncommitted on top of d13b110, and that is expected).
Data root: RUBINLAT_DATA=<worktree>/RubinLAT_data. The PI said: "build it, first we will build it locally".

## Read first (absolute paths; they are outside your worktree)
1. The PI's rulings R1–R4. Read the closing section "PI rulings after revision 2" of
   /Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md. R4 is the target.
2. From the same spec: §2 product table rows P6–P16 and P26 (the lines starting "| P"); §6.1–6.4 on provenance;
   §4.6 on data maturity.
3. The service we are copying, as the PI chose it: https://www.swift.ac.uk/xrt_products/index.php. You have no
   network, so R4 summarises it.
4. Your phase-1 report, `audits/orcus_pipeline_2026-10-23/REPORT_phase1.md`, plus `skills/BUG_CATALOGUE.md`,
   both in your worktree.
5. The figure style, /Users/salim/Desktop/Projects/reference_general_figure_style.md (§1–13 are defaults).
6. The gttsmap dropout lesson,
   /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/gttsmap-silent-dropouts.md.

## Step A: the design memo, before any code
Write `audits/orcus_pipeline_2026-10-23/PLAN_phase2.md` (≤ 2 pages):
- the module layout;
- the product record schema;
- the site layout;
- the CLI;
- how you will test it;
- an **Objections** section for anything in this brief you think is wrong or risky.

Then proceed with the safest reading of the brief. Do not stop to wait for answers.

## Step B: build

### B1. Products for each event
Each product is written to `$RUBINLAT_DATA/products/<event>/<product>/`. A product is a JSON record, a figure
(PNG for the web, PDF for print), its data files, and a `<product>.prov.json` (spec §6.1). The prov file holds
the input sha256s, the git sha with a dirty flag and a diff hash, the Fermitools/IRF/4FGL/diffuse versions with
their file shas, the parameters, and a UTC creation time.

| product | content | method |
|---|---|---|
| SUMMARY | Per window: TS_g2 (Γ fixed at 2, 1 dof) and TS_free kept separate; photon and energy flux 0.1–100 GeV ± err, or UL95 (profile at Γ=2 and Bayesian); npred; fit QC; PROVISIONAL/FINAL. Clip TS < 0 to 0 and keep TS_raw. | spec P9. Reuse `rubinlat_search` likelihood functions; add the Γ=2 fit as a new function, not an edit of the existing one. |
| IMAGE | Counts map with the target, the 4FGL sources in the ROI and the PSF68 at 1 GeV marked | From the run's events or ccube |
| POSITION | TS map 51×51 at 0.1° made with the target removed from the model, the dropout mask, and the best position with R68/R90 only if the peak TS ≥ 25. Otherwise "no localization" with the map shown. | spec P13. Reuse `refine_position` / `_fit_r90`. Apply the dropout rule from the memory file. |
| LIGHTCURVE | Per bin: TS_g2 and flux, or UL95 when TS_g2 < 4 | spec P15. The binning is an option (fixed width, log, or N bins). The default per channel comes from P15. |
| SPECTRUM | Γ ± σ when TS_g2 ≥ 9, else Γ fixed at 2; SED at 2 bins per decade with per-bin TS and ULs; an E²dN/dE plot | spec P11, P16 |
| FLASH | The triplet result where one exists (GRB channel today). Δt₃ cap of 100 s, as a parameter (D42 open). | R2. Do not add triplets to the SN channel in this phase. |
| COINCIDENCES | The Orcus GCN events whose 90% localization holds the source, with dateobs in [t_last_nondet, t_first_det] | R1: `/api/sources` with localizationDateobs, localizationName, localizationCumprob=0.9, and startDate/endDate (both required, or the API returns 400). Build it against mocked HTTP; Claude runs it live. |
| DATA | The selected events, FT2, input and fitted model XML, each with its sha256 | Links to existing files; no copies |
| ORCUS PAYLOADS | `orcus_annotation.json`, shaped like other Orcus pipelines: `{"origin": "fermilat", "data": {flat keys}}`. Other origins on Orcus are `superphot_plus`, `prost_cfa` and `iinuclear_cfa`. Also `orcus_comment.json`, whose text is the one-line verdict plus the report's file name. | Written locally only. No code path may POST to Orcus in this phase. |

### B2. Report
For each event, write `<Event>_FermiLAT_search_report_rN.{pdf,json}`, e.g. `AT2026nlu_FermiLAT_search_report_r1.pdf`.
- Set the PDF metadata: title, subject, and keywords holding both "AT 2026nlu" and "AT2026nlu".
- The revision rN goes up only when a product's sha changes. Never overwrite an earlier revision.

### B3. Static site in `$RUBINLAT_DATA/site/`
The pages are self-contained HTML and CSS, with no external assets, readable from file://.
- **index.html:** one row per event. Columns: event (TNS name and Orcus id), Orcus link, class, t_ref, max
  TS_g2 with its window, flux/UL, then links to Position, Light curve, Spectrum, Image, Flash, Coincidences, Data
  and Report. An empty cell reads "not built", with the command that builds it.
- **Event page:** the one-line verdict, plus a thumbnail of each product linking to its page.
- **Product page:** the figure, the numbers table, the file links, the method in about three lines, and the
  provenance block.
- Every page shows its own true generation time and revision. Swift's GRB 221009A page says "Last updated 2017
  November 14"; never do that.
- Regenerate idempotently, so the same inputs give the same bytes apart from the generation-time line.

### B4. CLI, added to `engine/rubinlat_orcus.py`
- `products <orcus_id|item_id> [--products summary,image,tsmap,lc,sed,flash,coinc] [--lc-bins ...] [--emin --emax]`
- `build --name --ra --dec --t0 [--tstart --tstop] --products ...`: on-demand products for any position, the
  "Build XRT products" equivalent.
- `site`: regenerate the site.
- `requeue <item_id>`.
- After each pipeline run, these run automatically: SUMMARY, IMAGE, COINCIDENCES, the Orcus payloads, the
  report and the site.
- POSITION, LIGHTCURVE and SPECTRUM run automatically only when the event is flagged (TS_g2 ≥ 9 in any window, a
  triplet hit, or a coincidence). Otherwise they run on demand. This is provisional; D52 decides it, from the
  cost measurement in B6.

### B5. Small fixes the products depend on
1. **Disk retention.** Once an event's products are written and hashed, delete `srcmaps.fits`, which is
   80–84% of a run directory. Record its sha256, bytes and the command that regenerates it in
   `retention_manifest.json`. Delete nothing else. Make it configurable, on by default.
2. **An ENV/CONFIG failure category** (a missing catalog file, a missing env var, a bad path). It goes to a
   `held_config` state with a clear message and never reaches the autofix agent. The first live run hit exactly
   this case, the missing 4FGL file (incident 20261023T235611_224ce1ef).
3. **The autofix allow-list guard.** Replace the deny-list in `autofix.py` (around :205-221) with an explicit
   allow-list of plumbing files: ledger, supervisor orchestration, CLI, site/report rendering, and tests.
   Everything else is protected by default, and that includes orcus.py (t0), connector.py (channel), results.py,
   profiles, prep, fetch, fgl_xml and rubinlat_search. Add tests.

### B6. Measure and demonstrate (Fermitools, one process at a time)
- Take `$RUBINLAT_DATA/state/fermitools.lock` through the existing `file_lock` for every Fermitools call.
- Build the full product set for two events from cached run data. Do not download any data.
  1. **AT 2026nlu** (Orcus `ZTF26aayhboi`, TS 3.5; its run directory is in the ledger).
  2. **SN 2017egm**, from `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/runs/SN2017egm_W2_r6_isoedisp/`.
     Read it only; write its products under your data root. This is the detected case, so it shows whether a real
     detection appears correctly in the TS map, light curve and SED.
- Record each product's wall time in `audits/orcus_pipeline_2026-10-23/phase2_costs.json`. D52 is decided from
  this.

## Tests
- Run pytest on everything: product schema, prov envelope, site structure, revision bumping, the retention
  manifest, the Orcus payload shape, the coincidence query with mocked HTTP, the allow-list guard, the ENV
  category and requeue.
- No test may call Fermitools or the network.

## Rules
- No network. The batch run that was using Fermitools has finished, but take the lock anyway.
- **Science stays put.** Do not change profiles.py, gate thresholds, channel windows, the existing likelihood
  conventions or regress_*.py. New statistics are new functions. List every hook you add to an existing module.
- Do not touch the ledger rows of the queued items, the main repo, `.env`, or anything under
  `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data` except the reads in B6.
- Never print secrets. Never `pkill`. Do not commit.
- Keep `RUBINLAT_AUTOFIX_COMMAND` behaviour unchanged. Claude keeps it at `/usr/bin/true` for live runs.

## Report
Write `audits/orcus_pipeline_2026-10-23/REPORT_phase2.md` in the worktree.
- Its first line is `VERDICT: BUILT|PARTIAL; tests N passed / M failed; products built for <events>`.
- Then give:
  - the file list;
  - the hooks into existing modules;
  - the design decisions and how the objections were resolved;
  - the measured costs;
  - the path of `site/index.html`;
  - the exact commands Claude should run live (the coincidence query for 2 events, a `build` for 1 position);
  - open questions, run through ASK_PI first.
