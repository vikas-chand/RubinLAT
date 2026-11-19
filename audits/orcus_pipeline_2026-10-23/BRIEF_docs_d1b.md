# Brief D1b: fix the two documentation findings (2026-11-05)

W = `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline` (branch orcus-pipeline at 2026263,
plus the uncommitted D1 docs). Read `W/RubinLAT_data/test_tmp_phase3/docs_d1_verify/` (`VERIFY_D1.md`,
`findings.json`, `supplementary_link_checks.json`) and quote each finding's evidence before fixing it.

## Fix
1. **V-D1-01 (medium): broken links in downloaded or static evidence Markdown.**
   - Render the evidence documents as site pages with resolved links, or rewrite their links to stable site-relative
     URLs and bundle what they point to.
   - Label any intentionally unbundled reference as "local audit file, not published".
   - Remove every absolute `/Users/...` path from published output. Use repository-relative paths.
   - Extend `docs/_ext/check_build.py` to check Markdown and downloads as well as HTML, and to fail on any
     absolute local path.
2. **V-D1-02 (low): the build writes into the source tree.**
   - The `builder-inited` step copies sources into `docs/_static/source`. Make the build write only into the
     output directory, or into a temporary staging directory under it, so a read-only source tree builds
     successfully.
   - Keep the generated CLI reference generated from the real parsers.

## Rules
- Write only under `W/docs/`, `W/README.md`, `W/TESTING.md`, `W/CHANGELOG.md` and `W/.gitignore`.
- No engine, test, notes or audit edits.
- No network, no git writes, no Fermitools, never the live root `W/RubinLAT_data/` (a live daemon runs there).
- At most 4 processes.

## Verify and report
- Build with `/Users/salim/anaconda3/bin/python3 -m sphinx -W --keep-going -b html docs docs/_build/html`, and
  again into a scratch output with the source tree read-only. Both must pass. Run the extended link check.
- Append a "D1b" section to `W/docs/BUILD_REPORT.md`. First line of the section:
  `DOCS D1b: DONE|PARTIAL; V-D1-01 fixed: yes|no; V-D1-02 fixed: yes|no; absolute local paths in output: 0|N; unresolved links: 0|N`.
