# Brief D1: RubinLAT documentation site in the style of VegasAfterglow (PI request 2026-11-04)

The PI asked for documentation like VegasAfterglow (https://vegasafterglow.readthedocs.io/en/latest/examples/index.html).
That site is a Sphinx site on Read the Docs: Home, Installation, Quickstart, an Examples section grouped into
topics with subsections (each with prose, code and figures), guides, a parameter reference and an API reference. The
GitHub README gives an overview, features, installation, quick start, architecture, validation and testing,
contributing, license and citation.

W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline` (branch orcus-pipeline, at 99414d6
plus any later P3-verification fixes). Codex writes; a separate codex session checks every statement against the
code.

## Build
- **Tooling:** Sphinx with MyST Markdown sources, the Furo theme, and nbsphinx for one pre-executed notebook, under
  `W/docs/`.
  - Build with the base interpreter that already has these packages: `/Users/salim/anaconda3/bin/python3 -m sphinx -W
    --keep-going -b html docs docs/_build/html`, with warnings as errors.
  - No package installs and no network.
  - Add `docs/_build/` to `.gitignore`.
- **`W/README.md`, modelled on VegasAfterglow's README:**
  - what RubinLAT does in two sentences;
  - Features;
  - Installation (the conda environment, Fermitools, data root `RUBINLAT_DATA`, Orcus token via `.env`; never show a
    real token);
  - Quick start;
  - Architecture (an ASCII or Mermaid diagram of Orcus → ledger → checkpoint scheduler → parallel runner → products →
    pages);
  - Validation and testing (test count; the GRB 090902B, SN 2017egm and empty-field regressions);
  - Status and limitations;
  - a citation and acknowledgement placeholder;
  - one GenAI statement line (PI rule 2026-10-25).
- **Site pages:**
  - `index` (overview and feature cards), `installation`, `quickstart`.
  - `examples/index`, grouped like VegasAfterglow's:
    1. **Basic usage:** a seeded LAT search at one position and time (GRB 090902B cached data: TS, flux, UL); upper
       limits, the analytic zero-photon limit and "not in LAT view"; the photon-triplet (Flash) search.
    2. **Product packages:** building the package for an Orcus event (AT 2026nlu: Summary, Image, Position,
       Light curve, Spectrum, Coincidences, Data); the Position product (TS map, dropout detection and repair, why
       it is not a gtfindsrc localization).
    3. **XRT-style follow-up:** the checkpoint ladder and recipe choice (SHORT/MEDIUM/LONG); following GRB 261010A
       (light curve, a TS map for the flux bin, decade-mark maps; P3); optical transients and the T0-bracket merge.
    4. **Running the pipeline:** scheduling from Orcus (dry run); `daemon --workers N`, heartbeat and status;
       stopping, restarting and crash recovery; refusals; the autofix and ask-PI loop.
    5. **Long windows:** the SN 2017egm regression and the LONG recipe with frozen nuisances.
  - `guides/` (products, recipes and quality flags (Sun, Moon, neighbour flares, at-bound), EBL labelling,
    provenance and revisions).
  - `reference/` (CLI reference generated from the real argparse definitions; configuration and environment
    variables; product record schema; recipe settings table; the PI rulings summarized with dates).
  - `validation`, `changelog` (rounds 1–13, P1–P3), `citation`.
- **Figures:** use real outputs that already exist, and do not invent any.
  - Copy them into `docs/_static/examples/`, with a caption that names the source file and its provenance.
  - Sources: `RubinLAT_data/site/`, the round replays, `tsmaps_p3/real_checks/nice10_orchestrator/`, and the
    status-report figures in `/Users/salim/Desktop/Projects/RubinLAT/reports/RubinLAT_OrcusLAT_pipeline_status_report_r1/figures/`.
  - If a figure the plan needs does not exist, say so on the page, or make it from stored outputs with matplotlib,
    following `~/Desktop/Projects/reference_general_figure_style.md`.
  - No new Fermitools runs.
- **Notebook:** `docs/examples/grb261010a_followup.ipynb`, pre-executed. It loads the stored records of the P3 real
  check and the round-5 replay, plots the light curve and the bin TS map, and prints the checkpoint table. Load
  stored outputs only; no Fermitools.
- **Code blocks:** every command, option, environment variable, file path and default you document must exist in the
  code. Generate the CLI reference from the parsers (e.g. a small `docs/_ext` script that imports the parser
  builders), not by hand.

## Rules
- Write only under `W/docs/`, plus `W/README.md` and `W/.gitignore`. Do not edit engine/, code/, tests, notes or audits.
- No network, no git writes, no Fermitools, never the live root.
- Mark anything not yet built as such (e.g. round 14: EBL labels and fine energy bins are briefed, not built).
- Plain English, short sentences, an agent-first voice (`~/Desktop/Projects/WritingHelper.md`). No marketing words.

## Report
Write `W/docs/BUILD_REPORT.md`. First line:
`DOCS D1: BUILT|PARTIAL; sphinx -W: pass|fail; pages N; examples N; figures N (all from stored outputs: yes|no); notebook: executed|missing`.
Then list every page with its sources, and every figure with its source file and sha256.

## Addendum (PI, 2026-11-04): repository front page like VegasAfterglow's GitHub
The PI pointed to https://github.com/YihanWangAstro/VegasAfterglow/tree/main. Its front page shows: a logo at the top
of the README, a row of badges, a one-paragraph description, and a quick-start figure. The repository has
CHANGELOG.md, TESTING.md, a BSD-3-Clause LICENSE, docs/ with .readthedocs.yaml, tests/, notebooks in a top-level
folder, CI workflows and an About description with topics. Add to this round:
- **`assets/logo.svg`:** a simple, original text-and-shape logo. No third-party marks, and not the Fermi or Rubin
  logos.
- **README top:** the logo; static shields.io badges (license BSD-3-Clause, Python version from the environment
  lock, docs, tests count with its date); the one-paragraph description; and a quick-start figure taken from stored
  outputs (e.g. the GRB 261010A follow-up light curve with its bin TS map).
- **`LICENSE`:** BSD-3-Clause (PI choice 2026-11-04). Copyright holder: "Vikas Chand and RubinLAT contributors",
  year 2026.
- **`CHANGELOG.md`:** milestones M0/M1, phases 0–3, rounds 1–13, P1–P3, each with date and one line. Link the audit
  reports.
- **`TESTING.md`:** how to run `engine/tests code/tests`, the `RUBINLAT_FGL` and `RUBINLAT_TEST_PYTHON` settings, the
  free-disk adjustment used in the audit runs and why, the regression targets, and current counts with their date.
- **`.readthedocs.yaml` and `docs/requirements.txt`:** ready for later hosting. Do not connect any service.
- **`examples/` at top level:** the notebook, or a README pointing to `docs/examples/`. Pick one, and say which.
- **`.github/workflows/tests.yml`:** a minimal workflow for the tests that need no Fermitools and no data. If that set
  cannot be separated cleanly, write the workflow disabled (`on: workflow_dispatch` only) and explain why in TESTING.md.
- **About text and topics:** write them in `docs/BUILD_REPORT.md`, a one-line description plus about 10 topics. The
  orchestrator or the PI applies them on GitHub; do not call any GitHub API.

## Addendum 2 (PI, 2026-11-04): the site is about the follow-up PRODUCTS, as a guide and a gallery
The PI clarified: "I meant for the products we made for Rubin LAT follow ups", and chose "Both". Restructure the site
around the products. Code usage moves to a secondary section. Top-level navigation:
1. **Home:** what the Rubin–LAT follow-up delivers, with product thumbnails.
2. **Product guide** (the main section, in the style of VegasAfterglow's Examples). One page per product type:
   Summary, Image, Position (TS map), Light curve, Spectrum, Flash (photon triplets), Coincidences, Data, plus the
   XRT-style follow-up checkpoint page. Each page gives, in this order:
   - what the product answers;
   - how it is computed (recipe, estimator, thresholds; flux point at TS_g2 ≥ 4 with QC PASS; UL method; TS-map
     estimator and dropout repair; when it is built under the P3 rule);
   - how to read the figure, with every annotation and flag explained (Sun, Moon, neighbour, at-bound,
     "not in LAT view", PROVISIONAL/FINAL, revisions rN);
   - its files and record fields (generated from the real records and schemas);
   - one real example from our stored outputs, shown with its figure and source path.
   Take examples from SN 2017egm, AT 2026nlu, the GRB 261010A follow-up replay (including the new bin TS map in
   `tsmaps_p3/real_checks/nice10_orchestrator/`) and a quiet-event decade-mark map.
3. **Results gallery.** An event index and one page per event with thumbnails and links to each product, like the
   UKSSDC XRT product pages.
   - Generate it with a script (`docs/_ext/build_gallery.py`) from the stored product records and figures, so it
     can be rebuilt as live events arrive.
   - Write no gallery page by hand.
   - Include every event that has stored products: `RubinLAT_data/site/` (SN 2017egm, AT 2026nlu, AT 2026kyv) and
     the follow-up replays.
   - Label each event's provenance clearly: archival replay, test or scratch run, live (none yet). Do not present
     replay or test outputs as live results.
4. **Using RubinLAT** (secondary): installation, quick start, running the pipeline (schedule, `daemon --workers N`,
   status, recovery), the CLI and configuration reference, and the notebook.
5. **Validation, Changelog, Citation.**
- The examples grouping in the main brief folds into sections 2–4 as above.
- The README front page leads with the products: a thumbnail strip of the eight product types, then quick start.
- Everything else in the brief stands: figures only from stored outputs; every statement checkable against code
  and records; sphinx -W passes; no network; no Fermitools.
- Add to the build report: the gallery's event count with each event's provenance label, and the command that
  rebuilds the gallery.

## Addendum 3 (PI, 2026-11-04): the UKSSDC XRT follow-up pages are the model
The PI said: "I think XRT followup page is nearest example of what we want". The per-event results pages are
therefore generated by the pipeline itself, in the XRT layout (round P4, `BRIEF_phase3_xrtpages_p4.md`). They are not
a separate gallery generator in the docs. Changes to this brief:
- **Results gallery:** do not write `docs/_ext/build_gallery.py`. Embed or link the pipeline's own re-rendered site
  from round P4 (`xrtpages_p4/site/`), copied into `docs/_static/gallery/` by a small copy script, keeping the
  provenance labels.
- **Product guide:** this becomes the XRT "About these products" equivalent. Keep the anchors the P4 pages link to
  (products, not in LAT view, upper limits, TS map estimator, quality flags, EBL labelling, systematics,
  revisions), so the generated pages can point at the Sphinx page.
- **VegasAfterglow:** use it only for the docs styling and the repository front page.
- **Order:** this round runs after P4 is built and verified.

## Addendum 4 (orchestrator, 2026-11-05): starting point and live-run constraints
- **Start from** branch orcus-pipeline at 2026263 (P4b; P4 and P4b verified).
- **Gallery source:** the P4b re-render `W/RubinLAT_data/test_tmp_phase3/p4b/site/`, or `xrtpages_p4/site/` if p4b
  has no full site. Say which.
- **Known open items to list as "not yet built":** round 14 (EBL labels "observed, not EBL-corrected", fine energy
  bins on Spectrum pages); V-P4b-01 (data-horizon time in headers); V-P4b-02 (scratch AT2026nlu_check pages not
  indexed); the trigger threshold and PS maps (under PI consideration; describe the current TS_g2 ≥ 9 trigger as
  it is).
- **The live run is active** against the live root `W/RubinLAT_data/`. Never write to, lock or render into it. Do
  not cite live results: none are FINAL yet.
- **Machine:** memory-tight, so use at most 4 processes. Base Python `/Users/salim/anaconda3/bin/python3` for
  Sphinx.
