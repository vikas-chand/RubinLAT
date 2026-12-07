# RubinLAT documentation: review and polishing brief

RubinLAT runs automatic Fermi-LAT follow-up of transients that arrive through Orcus (Rubin/LSST, ZTF, GCN alerts).
These files are its Read the Docs site, built with Sphinx (Markdown pages via MyST, one Jupyter notebook).

Files
- `RubinLAT_docs_full_r1.pdf` — the whole site as one document, so you can see how every page renders.
- `RubinLAT_docs_sources_r1.zip` — the page sources to edit: `index.md` (home), `products/` (one page per
  product), `guides/`, `using/`, `examples/`, `reference/`, plus `conf.py` and the figures.

Goal
Bring the site to the standard of the threeML documentation (https://threeml.readthedocs.io/en/stable/):
neat, clean, written for users. Each page should say what a product or step is, how it is computed and how to read it.

What to change
- Remove internal process language: stage labels (R5, P3, P4b, D1, C0–C4, F1–F9), "round N", "baseline",
  "frozen", "legacy", "scratch", audit or verifier wording, decision status ("the PI has not adopted…"),
  internal file paths, and numbers quoted to many decimals.
- Improve structure and flow; merge or split pages where that helps a user. Suggest new pages (FAQ, team) and
  better example notebooks.

What must not change
- Facts: thresholds, units, definitions, settings and caveats (for example "not calibrated for trials",
  "NOT_VALIDATED" recipes). If a sentence seems wrong, flag it rather than rewrite its meaning.
- MyST syntax, file names and cross-references, so the site still builds.

Please return the edited files with the same names, plus a short list of the changes and of anything you flagged.
