"""Offline documentation checks: local links, anchors, hashes and notebook outputs."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re
import sys
import argparse
import io
import posixpath
import tarfile
from collections import Counter
from markdown_it import MarkdownIt
from publish import local_paths, publication_bytes, TEXT

W = Path(__file__).resolve().parents[2]
DOCS = W / 'docs'
HTML = DOCS / '_build/html'

class Links(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.remote_assets = [], set(), []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if d.get('id'): self.ids.add(d['id'])
        if tag == 'a' and d.get('name'): self.ids.add(d['name'])
        for key in ('href', 'src', 'xlink:href', 'data'):
            if key == 'data' and tag != 'object': continue
            if d.get(key): self.links.append(d[key])
        if tag in ('script', 'img', 'link'):
            v = d.get('src', d.get('href', ''))
            if v.startswith(('http:', 'https:', '//')): self.remote_assets.append(v)

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
    return h.hexdigest()


def numbers(data):
    """An independent preservation check that never calls the path rewriter."""
    found = []
    def visit(value, path=''):
        if isinstance(value, dict):
            for key, child in value.items(): visit(child, path + '/' + key)
        elif isinstance(value, list):
            for index, child in enumerate(value): visit(child, path + '/' + str(index))
        elif isinstance(value, (float, int)) and not isinstance(value, bool):
            found.append((path, value))
    visit(json.loads(data))
    return json.dumps(found, allow_nan=True), len(found)

def markdown(text):
    parsed = Links('')
    counts = Counter()
    tokens = MarkdownIt('commonmark', {'html': True}).parse(text)
    for i, token in enumerate(tokens):
        if token.type == 'heading_open':
            title = tokens[i + 1].content
            slug = re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')
            n = counts[slug]
            counts[slug] += 1
            parsed.ids.add(slug + (f'-{n}' if n else ''))
        if token.type == 'html_block': parsed.feed(token.content)
        for child in token.children or []:
            if child.type == 'link_open': parsed.links.append(child.attrGet('href'))
            if child.type == 'image': parsed.links.append(child.attrGet('src'))
            if child.type == 'html_inline': parsed.feed(child.content)
    return parsed


def link_errors(documents, files, prefix=''):
    errors, checked = [], 0
    for p, parsed in documents.items():
        for url in parsed.links:
            part = urlsplit(url)
            if part.scheme == 'file' or local_paths(url):
                errors.append(f'Absolute local link: {prefix}{p}: {url}'); continue
            if part.scheme or part.netloc or url.startswith('//'): continue
            raw = unquote(part.path)
            target = (posixpath.normpath(raw.lstrip('/') if raw.startswith('/') else
                       posixpath.join(posixpath.dirname(p), raw)) if raw else p)
            if target == '..' or target.startswith('../'):
                errors.append(f'Link escapes publication: {prefix}{p}: {url}'); continue
            if target not in files and target.rstrip('/') + '/index.html' in files:
                target = target.rstrip('/') + '/index.html'
            if target not in files:
                errors.append(f'Missing link: {prefix}{p}: {url}'); continue
            if part.fragment and target in documents and unquote(part.fragment) not in documents[target].ids:
                errors.append(f'Missing anchor: {prefix}{p}: {url}')
            checked += 1
        for asset in parsed.remote_assets:
            errors.append(f'Remote rendering asset: {prefix}{p}: {asset}')
    return checked, errors


def parse_links(name, data):
    if name.endswith(('.html', '.svg')): return Links(data.decode())
    if name.endswith(('.md', '.md.txt')): return markdown(data.decode())
    if name.endswith('.ipynb'):
        notebook = json.loads(data)
        return markdown('\n'.join(''.join(c['source']) for c in notebook['cells'] if c['cell_type'] == 'markdown'))
    return None


def absolute_paths(data, name):
    suffix = Path(name).suffix
    if suffix in TEXT:
        return len(local_paths(data.decode('utf-8', errors='replace')))
    if suffix in {'.fits', '.fit'}:
        # Binary numeric arrays contain coincidental ASCII drive-letter patterns.
        # Paths are metadata: inspect all headers, joining split HISTORY cards.
        from astropy.io import fits
        with fits.open(io.BytesIO(data), memmap=False) as hdus:
            return sum(len(local_paths('\n'.join(str(c.value) for c in h.header.cards if c.keyword != 'HISTORY') +
                                       '\n' + ''.join(str(v) for v in h.header.get('HISTORY', [])))) for h in hdus)
    if name.endswith('.tar.gz'):
        return 0  # Members and their names are checked after decompression.
    # Other binary formats: inspect printable metadata strings, not random
    # byte sequences in image pixels or compressed streams.
    return sum(len(local_paths(s.decode('ascii'))) for s in re.findall(rb'[\x20-\x7e]{32,}', data))


def scan_publication(root):
    documents, files, errors = {}, set(), []
    kinds, absolute, archive_members, archive_links = Counter(), 0, 0, 0
    for p in sorted(root.rglob('*')):
        if not p.is_file(): continue
        rel = p.relative_to(root).as_posix()
        # Build caches/staging must have been removed, not silently skipped.
        files.add(rel)
        data = p.read_bytes()
        n = absolute_paths(data, rel)
        absolute += n
        if n: errors.append(f'Absolute local paths: {rel}: {n}')
        parsed = parse_links(rel, data)
        if parsed is not None:
            documents[rel] = parsed
            kinds['markdown' if rel.endswith(('.md', '.md.txt')) else p.suffix.lstrip('.')] += 1
        if rel.endswith('.tar.gz'):
            member_docs, member_files = {}, set()
            with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
                for member in archive:
                    if not member.isfile(): continue
                    member_files.add(member.name)
                    archive_members += 1
                    raw = archive.extractfile(member).read()
                    n = absolute_paths(raw, member.name) + len(local_paths(member.name))
                    absolute += n
                    if n: errors.append(f'Absolute local paths: {rel}!{member.name}: {n}')
                    parsed = parse_links(member.name, raw)
                    if parsed is not None: member_docs[member.name] = parsed
                if 'PUBLICATION_MANIFEST.json' in member_files:
                    manifest = json.load(archive.extractfile('PUBLICATION_MANIFEST.json'))
                    for row in manifest['files']:
                        if hashlib.sha256(archive.extractfile(row['path']).read()).hexdigest() != row['published_sha256']:
                            errors.append(f'Archive publication hash mismatch: {rel}!{row["path"]}')
            n, issues = link_errors(member_docs, member_files, rel + '!')
            archive_links += n
            errors.extend(issues)
    checked, issues = link_errors(documents, files)
    errors.extend(issues)
    return dict(html_files=kinds['html'], markdown_files=kinds['markdown'], svg_files=kinds['svg'],
                published_files=len(files), archive_members=archive_members,
                local_links_checked=checked + archive_links, absolute_local_paths=absolute,
                unresolved_links=sum(e.startswith(('Missing ', 'Link escapes', 'Absolute local link')) for e in errors),
                errors=errors), documents


def check(html=HTML, report_path=None, *, allow_missing_gallery=False):
    """Check retained assets without executing a notebook or science analysis.

    Source-only mode permits a wholly absent gallery and missing original
    figure/notebook inputs. Partial galleries, available-file mismatches, and
    publication link/anchor failures remain errors.
    """
    html = Path(html).resolve()
    report_path = Path(report_path) if report_path else html.parent / 'checks.json'
    try:
        report, pages = scan_publication(html)
    except (OSError, ValueError, KeyError, tarfile.TarError) as exc:
        report, pages = dict(errors=['Cannot inspect publication: ' + str(exc)]), {}
    errors = report['errors']
    if not html.is_dir(): errors.append('Publication directory missing: ' + str(html))
    unavailable, counts, numeric_fields = [], Counter(), 0

    def display(path):
        path = Path(path)
        if path.is_relative_to(html): return 'build/' + path.relative_to(html).as_posix()
        if path.is_relative_to(W): return path.relative_to(W).as_posix()
        return str(path)

    def unavailable_check(kind, path, reason, *, allowed=False, **details):
        entry = dict(check=kind, path=display(path), reason=reason, **details)
        unavailable.append(entry)
        if not allowed: errors.append('Unavailable ' + kind + ': ' + entry['path'] + ' (' + reason + ')')

    def read_json(path, label, fallback):
        try:
            return json.loads(path.read_text())
        except (OSError, ValueError) as exc:
            unavailable_check(label, path, str(exc))
            return fallback

    def verify_hash(path, expected, label, *, allow_absent=False):
        if not path.is_file():
            unavailable_check(label, path, 'file missing', allowed=allow_absent)
            return False
        try:
            actual = sha(path)
        except OSError as exc:
            errors.append('Cannot read ' + label + ': ' + display(path) + ' (' + str(exc) + ')')
            return False
        if actual != expected:
            errors.append(label + ' hash mismatch: ' + display(path))
            return False
        return True

    def verify_figure(entry, label):
        """Check the tracked export and all displayed/downloaded build copies."""
        relative, expected = Path(entry['path']), entry['sha256']
        if verify_hash(DOCS / relative, expected, label):
            counts['bundled_figures_verified'] += 1
        copies = {html / relative}
        image = html / '_images' / relative.name
        if image.is_file(): copies.add(image)
        downloads = html / '_downloads'
        if downloads.is_dir(): copies.update(downloads.rglob(relative.name))
        for built in sorted(copies):
            if verify_hash(built, expected, 'Built ' + label):
                counts['built_figure_files_verified'] += 1

    gallery = read_json(DOCS / 'gallery_manifest.json', 'gallery manifest', {})
    gallery_files, gallery_events = gallery.get('files', []), gallery.get('events', [])
    source_gallery, built_gallery = DOCS / '_static/gallery', html / '_static/gallery'
    gallery_absent = not source_gallery.exists() and not built_gallery.exists()
    if gallery_absent and not allow_missing_gallery:
        errors.append('Gallery export missing: docs/_static/gallery (' + str(len(gallery_files)) +
                      ' expected files). Full validation requires the export; '
                      '--allow-missing-gallery opts into source-only documentation checks.')
    elif not gallery_absent:
        if not source_gallery.is_dir() or not built_gallery.is_dir():
            errors.append('Partial gallery installation: both source and built gallery directories are required')
    for f in gallery_files:
        p, built = source_gallery / f['path'], built_gallery / f['path']
        if not f['presentation_modified'] and f['sha256'] != f['source_sha256']:
            errors.append('Scientific copy changed: ' + f['path'])
        if gallery_absent:
            unavailable_check('gallery file preservation', p, 'complete gallery export is absent',
                              allowed=True, built_path=display(built))
            continue
        before = len(errors)
        source_available, built_available = p.is_file(), built.is_file()
        if source_available:
            counts['gallery_source_files_checked'] += 1
            verify_hash(p, f['sha256'], 'Gallery')
        else:
            unavailable_check('gallery source file', p, 'partial gallery; file missing')
        if built_available:
            counts['gallery_built_files_checked'] += 1
        else:
            unavailable_check('built gallery file', built, 'partial gallery; file missing')
        if not source_available or not built_available: continue
        try:
            if p.name.endswith('.tar.gz'):
                # Compare members without recompressing a potentially large
                # archive merely to reproduce its publication container hash.
                with tarfile.open(p) as original, tarfile.open(built) as published:
                    source_members = {m.name: m for m in original if m.isfile()}
                    result_members = {m.name: m for m in published if m.isfile()}
                    receipt = json.load(published.extractfile('PUBLICATION_MANIFEST.json'))
                    added = {row['path'] for row in receipt['files'] if row['source_sha256'] is None}
                    if set(result_members) != set(source_members) | added | {'PUBLICATION_MANIFEST.json'}:
                        errors.append('Archive member mismatch: ' + f['path'])
                    for name, member in source_members.items():
                        if name not in result_members: continue
                        raw = original.extractfile(member).read()
                        result = published.extractfile(name).read()
                        if name.endswith('.json'):
                            signature, count = numbers(raw)
                            if numbers(result)[0] != signature:
                                errors.append('Archive numeric value changed: ' + f['path'] + '!' + name)
                            else:
                                numeric_fields += count
                        if result != publication_bytes(raw, name):
                            errors.append('Archive content mismatch: ' + f['path'] + '!' + name)
            else:
                raw, result = p.read_bytes(), built.read_bytes()
                if p.suffix == '.json':
                    signature, count = numbers(raw)
                    if numbers(result)[0] != signature:
                        errors.append('Numeric value changed: ' + f['path'])
                    else:
                        numeric_fields += count
                if result != publication_bytes(raw, p.name):
                    errors.append('Built gallery mismatch: ' + f['path'])
        except (OSError, ValueError, KeyError, tarfile.TarError) as exc:
            errors.append('Cannot validate gallery file: ' + f['path'] + ' (' + str(exc) + ')')
        if len(errors) == before: counts['gallery_files_verified'] += 1

    figures = read_json(DOCS / 'figures_manifest.json', 'figure manifest', [])
    for f in figures:
        verify_figure(f, 'Example figure')
        if verify_hash(W / f['source'], f['sha256'], 'Original figure',
                       allow_absent=allow_missing_gallery):
            counts['original_figures_verified'] += 1

    nb = read_json(DOCS / 'examples/grb261010a_followup.ipynb', 'notebook', {})
    code = [c for c in nb.get('cells', []) if c['cell_type'] == 'code']
    if not code or any(not c.get('execution_count') for c in code): errors.append('Notebook has unexecuted cells')
    if any(o['output_type'] == 'error' for c in code for o in c.get('outputs', [])):
        errors.append('Notebook has error outputs')
    if not any('image/png' in o.get('data', {}) for c in code for o in c.get('outputs', [])):
        errors.append('Notebook figure missing')
    receipt = read_json(DOCS / 'notebook_receipt.json', 'notebook receipt', {})
    for f in receipt.get('inputs', []):
        if verify_hash(W / f['path'], f['sha256'], 'Notebook input',
                       allow_absent=allow_missing_gallery):
            counts['notebook_inputs_verified'] += 1
    for f in receipt.get('figures', []):
        verify_figure(f, 'Notebook figure')
    if receipt and not receipt.get('figures'):
        unavailable_check('notebook figure hashes', DOCS / 'notebook_receipt.json',
                          'receipt contains no exported-figure hashes', allowed=True)

    anchors = pages.get('products/index.html')
    required = {'products', 'not-in-lat-view', 'upper-limits', 'ts-map-estimator', 'quality-flags',
                'ebl-labelling', 'systematics', 'revisions'}
    if anchors is None or required - anchors.ids: errors.append('Required product About anchors missing')
    publication = read_json(html / 'publication_manifest.json', 'publication manifest', {})
    for entry in publication.get('files', []):
        verify_hash(html / entry['path'], entry['published_sha256'], 'Publication')
    gallery_complete = (not gallery_absent and bool(gallery_files) and
                        counts['gallery_files_verified'] == len(gallery_files))
    scope = ('source-only' if gallery_absent else
             'available-assets' if unavailable else 'complete-documentation-assets')
    report.update(
        status='pass' if not errors else 'fail', validation_scope=scope,
        validation_note='Checks documentation assets and retained records; no science analysis was run. '
                        'Notebook outputs were inspected as stored and were not reexecuted.',
        allow_missing_gallery=allow_missing_gallery,
        gallery_validation='unavailable' if gallery_absent else 'complete' if gallery_complete else 'incomplete',
        gallery_files=counts['gallery_files_verified'], gallery_files_expected=len(gallery_files),
        gallery_source_files_checked=counts['gallery_source_files_checked'],
        gallery_built_files_checked=counts['gallery_built_files_checked'],
        gallery_event_count=sum((source_gallery / e['path']).is_dir() for e in gallery_events),
        gallery_events_expected=len(gallery_events),
        notebook_code_cells=len(code), notebook_reexecuted=False,
        notebook_outputs='stored outputs inspected',
        notebook_inputs_verified=counts['notebook_inputs_verified'],
        notebook_inputs_expected=len(receipt.get('inputs', [])),
        bundled_figures_verified=counts['bundled_figures_verified'],
        bundled_figures_expected=len(figures) + len(receipt.get('figures', [])),
        built_figure_files_verified=counts['built_figure_files_verified'],
        original_figures_verified=counts['original_figures_verified'],
        original_figures_expected=len(figures), preserved_numeric_fields=numeric_fields,
        gallery_numeric_fields_verified=numeric_fields,
        unavailable_check_count=len(unavailable), unavailable_checks=unavailable,
        required_about_anchors=sorted(required), errors=sorted(set(errors)))
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('errors', 'unavailable_checks')}, indent=2))
    for error in report['errors'][:25]: print(error)
    if errors: print(f'{len(set(errors))} distinct errors'); return 1
    return 0

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', nargs='?', type=Path, default=HTML)
    parser.add_argument('--report', type=Path)
    parser.add_argument('--allow-missing-gallery', action='store_true',
                        help='Check source-only documentation when the complete gallery and original inputs are absent; '
                             'partial galleries and available-file mismatches still fail.')
    args = parser.parse_args()
    sys.exit(check(args.html, args.report, allow_missing_gallery=args.allow_missing_gallery))
