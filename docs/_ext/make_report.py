"""Write the D1 delivery inventory after a successful offline build check."""
from pathlib import Path
import hashlib
import json
import shutil
import xml.etree.ElementTree as ET

W = Path(__file__).resolve().parents[2]
D = W / 'docs'

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
    return h.hexdigest()

def main():
    checks = json.loads((D / '_build/checks.json').read_text())
    assert checks['status'] == 'pass', checks['errors']
    log = (D / '_build/sphinx.log').read_text()
    assert 'build succeeded.' in log and 'WARNING:' not in log
    gallery = json.loads((D / 'gallery_manifest.json').read_text())
    selected = json.loads((D / 'figures_manifest.json').read_text())
    notebook = json.loads((D / 'notebook_receipt.json').read_text())
    pages = sorted(p for p in D.rglob('*') if p.suffix in ('.md', '.ipynb', '.rst')
                   and not any(x.startswith('_') for x in p.relative_to(D).parts)
                   and p.name != 'BUILD_REPORT.md')
    figures = [dict(path='_static/gallery/' + f['path'], source=f['source'], sha256=f['sha256'])
               for f in gallery['files'] if Path(f['path']).suffix in ('.png', '.svg', '.jpg', '.jpeg')
               or (Path(f['path']).suffix == '.pdf' and '/REPORT/' not in f['path'])]
    figures += selected
    for f in notebook['figures']:
        figures.append(dict(f, source='Replot of stored inputs listed in notebook_receipt.json; '
                            'docs/_ext/execute_notebook.py'))
    sources = json.loads((D / 'page_sources.json').read_text())
    sources.update({
        'reference/cli.md': ['docs/_ext/build_reference.py', 'engine/rubinlat_orcus.py',
                            'engine/rubinlat_run.py', 'engine/rubinlat_search.py', 'engine/fetch.py', 'engine/connector.py'],
        'reference/recipes.md': ['docs/_ext/build_reference.py', 'engine/profiles.py', 'engine/r5_policy.py'],
        'reference/schema.md': ['engine/product.schema.json', 'engine/r5_products.py', 'docs/record_sources.json'],
        'reference/api.md': ['docs/_ext/build_reference.py', 'engine/r5_policy.py', 'engine/r5_maturity.py',
                            'engine/r5_render.py', 'engine/r5_products.py', 'engine/product_likelihood.py',
                            'engine/product_science.py', 'engine/products.py'],
        'examples/grb261010a_followup.ipynb': [x['path'] for x in notebook['inputs']] + ['docs/_ext/execute_notebook.py'],
    })
    missing = [str(p.relative_to(D)) for p in pages if str(p.relative_to(D)) not in sources]
    assert not missing, missing
    junit = ET.parse(D / '_build/identity-tests.xml').getroot().find('testsuite')
    assert int(junit.get('tests')) == 20 and int(junit.get('failures')) == 0 and int(junit.get('errors')) == 0
    text = (f'DOCS D1: BUILT; sphinx -W: pass; pages {len(pages)}; examples 12; figures {len(figures)} '
            '(all from stored outputs: yes); notebook: executed\n\n')
    text += '# Build report\n\n'
    text += 'Built 2026-11-05 UTC in `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`, '
    text += 'source baseline `2026263` (P4b). D1 is built; the separately assigned independent statement-by-statement review is pending.\n\n'
    text += f'The page count is {len(pages)} Sphinx source pages. The 12 examples comprise eight product guides, '
    text += 'one checkpoint guide, two command examples and one notebook. The figure count is **file renditions**, '
    text += f'including gallery PNG/PDF/SVG files, 12 selected copies and two notebook exports; '
    text += f'{len(set(f["sha256"] for f in figures))} distinct SHA256 values. '
    text += 'The 13 product-report PDFs are downloads, not counted as figures. The original SVG logo is a design asset, '
    text += 'not a scientific figure. All scientific figures are stored outputs or replots of stored outputs.\n\n'
    text += '## Verification\n\n'
    text += '- Exact required build: `/Users/salim/anaconda3/bin/python3 -m sphinx -W --keep-going -b html docs docs/_build/html`. '
    text += 'Exit 0, no warnings. Log: `docs/_build/sphinx.log`. Builds use one Sphinx process.\n'
    text += f'- Offline checker: **{checks["local_links_checked"]} local links**, **{checks["html_files"]} HTML files**, '
    text += 'all eight required About anchors, no missing local targets/anchors and no remote rendering dependencies. '
    text += 'Command: `/Users/salim/anaconda3/bin/python3 docs/_ext/check_build.py`; receipt: `docs/_build/checks.json`.\n'
    text += f'- Gallery: {checks["gallery_files"]} copied files; non-HTML files match their frozen source hashes. '
    text += 'The built gallery also matches the documentation snapshot. Scientific files and archives were not rewritten.\n'
    text += '- Notebook: four code cells executed in process, no errors. Real stdout and PNG display output are embedded. '
    text += 'Command: `/Users/salim/anaconda3/bin/python3 docs/_ext/execute_notebook.py`. '
    text += 'Sphinx uses `nbsphinx_execute = "never"`. Input and exported-figure hashes are in `docs/notebook_receipt.json`.\n'
    text += '- Data-free CI selection: **20 passed**, 0 failed, 0 errors; `code/tests/test_identity.py`, 2026-11-05 UTC. '
    text += 'Receipt: `docs/_build/identity-tests.xml`. No full engine suite was run for this documentation change.\n'
    text += '- Inherited P4b evidence: builder 825 passed in each of four full runs; independent verifier 585 passed / 240 skipped '
    text += 'under stricter limits, both dated 2026-11-05 UTC. These are not D1 test results.\n'
    text += '- The new composite figure was visually inspected. HTML titles, product tables, figure elements and collapsed inventories '
    text += 'were checked structurally. Browser screenshot/layout verification was not performed. External links were not contacted.\n'
    text += '- No package installation, network request, Fermitools execution, Git write, live-root lock, live rendering or live-result citation '
    text += 'was used. Runtime writes are inside docs; repository changes stay in the explicitly authorized paths. '
    text += 'The full test suite was avoided because its Git, loopback-network and multiprocess fixtures exceed D1 constraints.\n\n'
    text += '## Gallery source and provenance\n\n'
    text += 'Selected source: `W/RubinLAT_data/test_tmp_phase3/p4b/site/`; no fallback was needed. '
    text += f'The copy is {sum(x["bytes"] for x in gallery["files"]):,} bytes. '
    text += 'It has six rendered event directories but five pipeline-index identities. '
    text += 'The copy script omits SQLite and lock files; it neither opens a database nor calls a renderer. '
    text += 'It adds an HTML provenance banner and rewrites About links. '
    text += '`docs/gallery_manifest.json` lists every copied file with source and output SHA256, including the HTML changes.\n\n'
    text += '| Event | Provenance label | Copied event page |\n|---|---|---|\n'
    for e in gallery['events']:
        text += f'| {e["name"]} | {e["provenance"]} | `_static/gallery/{e["path"]}/index.html` |\n'
    text += '\n**Live: none.** The historical directory component `data/live` is part of the frozen P4b export, '
    text += 'not the active data root. FINAL labels retain their data-maturity meaning.\n\n'
    text += 'Rebuild the gallery from the repository root:\n\n```bash\n/Users/salim/anaconda3/bin/python3 docs/_ext/copy_gallery.py\n'
    text += '/Users/salim/anaconda3/bin/python3 docs/_ext/prepare_examples.py\n'
    text += '/Users/salim/anaconda3/bin/python3 docs/_ext/execute_notebook.py\n'
    text += '/Users/salim/anaconda3/bin/python3 -m sphinx -W --keep-going -b html docs docs/_build/html\n'
    text += '/Users/salim/anaconda3/bin/python3 docs/_ext/check_build.py\n'
    text += '/Users/salim/anaconda3/bin/python3 docs/_ext/make_report.py\n```\n\n'
    text += 'Run Sphinx once more after updating this report to refresh its downloadable copy. '
    text += 'There is no `build_gallery.py`; all per-event pages come from the pipeline. '
    text += 'Future events require a reviewed publication snapshot and a deliberate copy-script source update.\n\n'
    text += '## Source-backed corrections and open items\n\n'
    text += '- LONG is not frozen at this baseline. `engine/r5_policy.py::recipe` freezes MEDIUM only. '
    text += 'The round-10 report states: “LONG retains its existing likelihood freedoms”. The guide follows the implementation.\n'
    text += '- Corrected phase-0 regressions are GRB PASS, EMPTY PASS and SN FAIL on the photon-index gate. '
    text += 'The older r3 SN pass is not presented as the current corrected result.\n'
    text += '- Round 14 EBL wording “observed, not EBL-corrected” and fine energy bins are briefed, **not built**.\n'
    text += '- V-P4b-01: available R5 data-horizon time is not shown in headers. **Not yet built.**\n'
    text += '- V-P4b-02: `AT2026nlu_check` is not indexed by the pipeline. **Not yet built.** '
    text += 'The documentation landing page links the existing scratch pages separately; the pipeline index is preserved.\n'
    text += '- Trigger changes and PS maps are under PI consideration. The current R5 trigger is TS_g2≥9 with QC PASS or a supported coincidence.\n'
    text += '- The P4b export has no separate quiet-event decade-map fixture. The guide shows the quiet P3 cumulative 0–10000 s window '
    text += 'and identifies this scope. It also identifies the lack of a successful GRB Flash product in this gallery. '
    text += 'The retained AT 2026nlu Flash status panel is shown as not applicable. No result or figure is invented.\n'
    text += '- MEDIUM/LONG reference validation, trial calibration and an adopted localization systematic remain open. '
    text += 'The SN map example retains its map/direct-seed mismatch.\n\n'
    text += '## Repository front page and hosting\n\n'
    text += 'Created `assets/logo.svg`, `README.md`, `LICENSE`, `CHANGELOG.md`, `TESTING.md`, `.readthedocs.yaml`, '
    text += '`docs/requirements.txt`, `examples/README.md`, and `.github/workflows/tests.yml`. '
    text += 'The README uses static shields.io badge URLs; no badge was fetched during D1. '
    text += 'The science badge reports Python 3.9.20 from the osx-64 lock; hosted docs use Python 3.12. '
    text += 'The requirements and Read the Docs config prepare a later hosting build, including Pandoc. No service is connected.\n\n'
    text += '**Top-level examples choice:** a README pointer to the single notebook under `docs/examples/`. '
    text += '**CI choice:** enabled narrow identity-only tests (push, pull request, manual), requiring no LAT data or Fermitools. '
    text += 'No workflow was submitted or executed on GitHub. The BSD-3-Clause holder and year follow the PI brief.\n\n'
    text += '**About:** Fermi-LAT follow-up products for transient positions and times, with checkpoint light curves, TS maps, spectra and provenance.\n\n'
    text += '**Topics:** `fermi-lat`, `rubin`, `time-domain-astronomy`, `gamma-ray`, `transients`, '
    text += '`follow-up`, `light-curves`, `ts-maps`, `sphinx`, `python`.\n\n'
    text += 'The PI or orchestrator applies the About text and topics. No GitHub API was called.\n\n'
    text += '## Page inventory and sources\n\n'
    text += 'Sources are repository-relative unless absolute. The supplied D1 brief is authority for requested presentation, '
    text += 'licensing and open-item labels. Generated CLI text executes the actual parser construction statements from the AST, '
    text += 'stopping before `parse_args`; no engine module or CLI dispatch is imported. '
    text += 'Recipe settings use pure definitions extracted from the code. Product fields come from actual retained records.\n\n'
    for p in pages:
        rel = str(p.relative_to(D))
        text += f'- **`docs/{rel}`** — ' + '; '.join('`' + s + '`' for s in sources[rel]) + '.\n'
    text += '\n## Figure inventory\n\n'
    text += 'Paths in the first column are relative to docs. Source paths are relative to W unless stated otherwise. '
    text += 'Copied files have identical source/output hashes. Notebook PNG/PDF exports are replots, with source hashes listed below.\n\n'
    text += '| Figure file | Source file / derivation | SHA256 |\n|---|---|---|\n'
    for f in sorted(figures, key=lambda x:x['path']):
        text += f'| `{f["path"]}` | `{f["source"]}` | `{f["sha256"]}` |\n'
    text += '\n### Notebook input hashes\n\n'
    for f in notebook['inputs']: text += f'- `{f["path"]}` — `{f["sha256"]}`.\n'
    text += '\n### External archival evidence copied for the seeded example\n\n'
    base = Path('/Users/salim/Desktop/Projects/RubinLAT')
    for p in sorted((D / '_static/evidence').rglob('*')):
        if not p.is_file(): continue
        rel = p.relative_to(D / '_static/evidence')
        source = (base / 'audits/orcus_pipeline_2026-10-23/REPORT_phase0.md' if p.name == 'REPORT_phase0.md'
                  else base / 'RubinLAT_data/runs' / rel)
        text += f'- `{p.relative_to(D)}` ← `{source}` — `{sha(p)}`.\n'
    (D / 'BUILD_REPORT.md').write_text(text)
    shutil.copyfile(D / 'BUILD_REPORT.md', D / '_static/BUILD_REPORT.md')
    (D / 'page_sources.json').write_text(json.dumps(sources, indent=2) + '\n')
    print(text.splitlines()[0])

if __name__ == '__main__': main()
