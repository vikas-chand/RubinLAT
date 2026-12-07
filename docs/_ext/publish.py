"""Build-only publication copies: portable provenance and evidence links.

Frozen inputs are never edited. Publication hashes are separate from original
scientific provenance hashes. No engine imports, live-data reads or network.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
from html import unescape
import copy
import gzip
import hashlib
import io
import json
import posixpath
import re
import shutil
import tarfile

W = Path(__file__).resolve().parents[2]
LABEL = 'supporting file not included in this publication'
# Known host filesystem roots, including encoded forms after URL/HTML decoding.
LOCAL = re.compile(r'(?<![\w:/])/(?:Users|home|tmp|private|var|opt|etc|Volumes|Applications|Library|usr|bin|sbin|dev)(?=/|\b)|file://|(?<![\w/\\:])[A-Za-z]:[\\/](?![A-Za-z]:)')
TEXT = {'.md', '.rst', '.txt', '.html', '.json', '.ipynb', '.xml', '.csv',
        '.py', '.js', '.css', '.svg', '.lock', '.yaml', '.yml'}
INLINE_LINK = re.compile(r'(!?)\[([^\]\n]+)\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+["\'][^\n]*?["\'])?\s*\)')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def local_paths(text):
    # Decode common transport escaping; a path hidden in a JSON/HTML/URL value
    # is still an absolute local path in the publication.
    text = unquote(unescape(text.replace('\\/', '/')))
    if '/' not in text and ':\\' not in text:
        return []
    return list(LOCAL.finditer(text))


def portable(text):
    """Retain repository paths; give external machine dependencies a namespace."""
    text = re.sub(r'/Users/[^/\s]+/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/[^/\s"<>`]+/?', '', text)
    text = re.sub(r'/Users/[^/\s]+/Desktop/Projects/RubinLAT/?', '', text)
    text = re.sub(r'/Users/[^/\s]+/anaconda3/envs/threeML/?', 'local-audit/threeML/', text)
    text = re.sub(r'/Users/[^/\s]+/', 'local-audit/', text)
    # Remaining generic filesystem paths are provenance, not site URLs.
    def external(match):
        value = match[0]
        if re.match(r'[A-Za-z]:', value):
            return 'local-audit/windows-' + value[0] + '/'
        return 'local-audit/' + value.lstrip('/').replace('file://', '')
    text = LOCAL.sub(external, text)
    return text


def fits_copy(data):
    """Rewrite only HISTORY provenance, preserving every data byte."""
    from astropy.io import fits
    with fits.open(io.BytesIO(data), memmap=False) as hdus:
        for hdu in hdus:
            cards = list(hdu.header.cards)
            i = 0
            while i < len(cards):
                if cards[i].keyword != 'HISTORY':
                    i += 1
                    continue
                end = i + 1
                while end < len(cards) and cards[end].keyword == 'HISTORY':
                    end += 1
                old = ''.join(str(c.value) for c in cards[i:end])
                new = portable(old)
                if new != old:
                    chunks = [new[j:j + 72] for j in range(0, len(new), 72)]
                    if len(chunks) > end - i:
                        raise ValueError('Provenance rewrite grew FITS HISTORY')
                    for j in range(i, end):
                        hdu.header[j] = ('HISTORY', chunks[j-i] if j-i < len(chunks) else '')
                i = end
            if 'CHECKSUM' in hdu.header:
                hdu.add_checksum(when='D1b repository-relative provenance')
        out = io.BytesIO()
        hdus.writeto(out)
        result = out.getvalue()
    # Independently compare the raw HDU data spans, not interpreted arrays.
    with fits.open(io.BytesIO(data), memmap=False) as before, fits.open(io.BytesIO(result), memmap=False) as after:
        assert len(before) == len(after)
        for a, b in zip(before, after):
            ai, bi = a.fileinfo(), b.fileinfo()
            assert data[ai['datLoc']:ai['datLoc']+ai['datSpan']] == result[bi['datLoc']:bi['datLoc']+bi['datSpan']]
    return result


def publication_bytes(data, name):
    """Normalize text and archive members; leave measurements and plots intact."""
    if name.endswith('.tar.gz'):
        rows, members = [], []
        with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
            for member in archive:
                if not member.isfile():
                    members.append((copy.copy(member), None))
                    continue
                raw = archive.extractfile(member).read()
                new = publication_bytes(raw, member.name)
                rows.append(dict(path=member.name, source_sha256=sha(raw), published_sha256=sha(new)))
                entry = copy.copy(member)
                entry.size = len(new)
                members.append((entry, new))
        # The frozen P3 SVG links to a POSITION page absent from its bundle.
        # Supply a small archive-local view of the already bundled map; retain
        # the scientific SVG and image bytes exactly.
        names = {entry.name for entry, _ in members}
        for entry, raw in list(members):
            if raw is None or not entry.name.endswith('.svg'):
                continue
            for href in re.findall(rb'(?:xlink:)?href="([^"]+\.html)"', raw):
                target = posixpath.normpath(posixpath.join(posixpath.dirname(entry.name), href.decode()))
                if target in names:
                    continue
                image = posixpath.dirname(target) + '/position.png'
                record = posixpath.dirname(target) + '/record.json'
                if image not in names or record not in names:
                    raise ValueError('Cannot bundle SVG target: ' + target)
                page = (b'<!doctype html><html lang="en"><head><meta charset="utf-8">'
                        b'<title>Stored POSITION map</title></head><body>'
                        b'<h1>Stored POSITION map</h1><p>Archival P3 test product. '
                        b'This archive view displays the bundled map and record.</p>'
                        b'<p><a href="record.json">Product record</a></p>'
                        b'<img src="position.png" alt="Stored POSITION map"></body></html>')
                extra = tarfile.TarInfo(target)
                extra.size = len(page)
                members.append((extra, page))
                names.add(target)
                rows.append(dict(path=target, source_sha256=None, published_sha256=sha(page),
                                 generated='Archive-local view of the bundled POSITION map'))
        receipt = json.dumps(dict(note='Paths normalized for publication; original hashes refer to frozen inputs. ' + LABEL,
                                  files=rows), indent=2).encode() + b'\n'
        buf = io.BytesIO()
        with gzip.GzipFile(fileobj=buf, mode='wb', mtime=0, filename='') as compressed:
            with tarfile.open(fileobj=compressed, mode='w') as archive:
                for entry, new in members:
                    archive.addfile(entry, io.BytesIO(new) if new is not None else None)
                entry = tarfile.TarInfo('PUBLICATION_MANIFEST.json')
                entry.size = len(receipt)
                archive.addfile(entry, io.BytesIO(receipt))
        return buf.getvalue()
    if Path(name).suffix in {'.fits', '.fit'} and b'/Users/' in data:
        return fits_copy(data)
    if Path(name).suffix in TEXT:
        new = portable(data.decode('utf-8')).encode('utf-8')
        if new != data and Path(name).suffix == '.py':
            new += (b'\n# Documentation publication copy: host paths normalized; '
                    b'use the repository original for execution.\n')
        return new
    return data


def writable_directories(root):
    """copytree preserves directory modes, including read-only source modes."""
    root.chmod(root.stat().st_mode | 0o700)
    for path in root.rglob('*'):
        if path.is_dir():
            path.chmod(path.stat().st_mode | 0o700)


def unavailable_gallery_links(text, page, unavailable):
    """Label omitted downloads without inventing pages or changing source files.

    This is used only when the entire optional gallery is absent. An installed
    but incomplete gallery remains an error, rather than being silently hidden.
    """
    def remember(label, target):
        unavailable.append(dict(page=page, target=target, label=label))
        return label + ' (requires the separate data export)'

    def markdown_link(match):
        if '_static/gallery/' not in match[3]:
            return match[0]
        return remember(match[2], match[3])

    text = INLINE_LINK.sub(markdown_link, text)
    def html_link(match):
        if '_static/gallery/' not in match[2]:
            return match[0]
        return '<span class="unavailable-download">' + remember(match[3], match[2]) + '</span>'
    text = re.sub(r'<a\b[^>]*\bhref=([\"\'])(.*?)\1[^>]*>(.*?)</a>',
                  html_link, text, flags=re.S | re.I)
    def download_role(match):
        return remember(match[1], match[2])
    return re.sub(r'\{download\}`([^`<>]+)\s*<([^>]*_static/gallery/[^>]+)>`',
                  download_role, text)


def stage_sources(app, config):
    """Give Sphinx a disposable source tree located strictly under outdir."""
    import build_reference
    source, output = Path(app.srcdir), Path(app.outdir)
    stage = output / '.publication-stage'
    if stage.exists():
        writable_directories(stage)
        shutil.rmtree(stage)
    # References regenerate on every invocation; stale pickles must not bypass
    # source-read or retain the previous staging directory.
    # Accept a doctree directory under the output directory, or a conventional
    # `doctrees`/`.doctrees` directory elsewhere (Read the Docs uses docs/_build/doctrees).
    # It is deleted here and again after the build, so it must never be the output,
    # the source tree or a parent of either.
    doctrees = Path(app.doctreedir).resolve()
    under_output = doctrees.is_relative_to(output.resolve()) and doctrees != output.resolve()
    conventional = doctrees.name in ('doctrees', '.doctrees')
    unsafe = doctrees in (output.resolve(), source.resolve()) or source.resolve().is_relative_to(doctrees) \
        or output.resolve().is_relative_to(doctrees)
    if unsafe or not (under_output or conventional):
        raise ValueError('Use a separate doctree directory under the output directory, or one named doctrees')
    if Path(app.doctreedir).exists():
        shutil.rmtree(app.doctreedir)
    def ignored(directory, names):
        return [n for n in names if n in {'_build', '_ext', '__pycache__', '.ipynb_checkpoints'}
                or (Path(directory) / n).resolve() == output.resolve()]
    shutil.copytree(source, stage, ignore=ignored, copy_function=shutil.copyfile)
    writable_directories(stage)
    for name in ('TESTING.md', 'BUILD_REPORT.md'):
        origin = W / name if name == 'TESTING.md' else source / name
        shutil.copyfile(origin, stage / '_static' / name)
    build_reference.generate(stage)
    gallery_available = (stage / '_static/gallery').exists()
    unavailable = []
    # Normalize the authored/generated pages before parsing, so search indexes
    # and rendered field inventories also contain portable paths.
    for path in stage.rglob('*'):
        if path.is_file() and '_static' not in path.relative_to(stage).parts and path.suffix in TEXT:
            raw = path.read_text()
            clean = portable(raw)
            if not gallery_available and path.suffix == '.md':
                clean = unavailable_gallery_links(clean, path.relative_to(stage).as_posix(), unavailable)
            elif not gallery_available and path.suffix == '.ipynb':
                notebook = json.loads(clean)
                changed = False
                for cell in notebook['cells']:
                    if cell['cell_type'] != 'markdown':
                        continue
                    original = ''.join(cell['source'])
                    updated = unavailable_gallery_links(original, path.relative_to(stage).as_posix(), unavailable)
                    if original != updated:
                        cell['source'] = updated.splitlines(keepends=True)
                        changed = True
                if changed:
                    clean = json.dumps(notebook, ensure_ascii=False, indent=1) + '\n'
            if raw != clean:
                path.write_text(clean)
    # Disable stale _sources exports from previous D1 builds as well.
    for name in ('_sources', '_downloads'):
        if (output / name).exists():
            shutil.rmtree(output / name)
    app._publication_stage = stage
    app._gallery_availability = dict(available=gallery_available, unavailable_links=unavailable)
    app.srcdir = stage
    app.confdir = stage


def evidence_origin(relative):
    name = relative.as_posix()
    if name.startswith('_static/source/'):
        return name[len('_static/source/'):]
    if name == '_static/TESTING.md':
        return 'TESTING.md'
    if name == '_static/BUILD_REPORT.md':
        return 'docs/BUILD_REPORT.md'
    if name.startswith('_static/evidence/'):
        return 'audits/orcus_pipeline_2026-10-23/' + relative.name
    return 'docs/' + name


def evidence_links(text, origin, destination, output):
    """Resolve copied Markdown against its original location, never the host FS."""
    def resolve(url):
        part = urlsplit(url.strip('<>'))
        if part.scheme not in ('', 'file') or part.netloc:
            return url, None
        raw = unquote(part.path)
        if raw.startswith('/') or part.scheme == 'file':
            target = portable(raw)
        elif raw:
            target = posixpath.normpath(posixpath.join(posixpath.dirname(origin), raw))
        else:
            target = origin
        # Audit citations sometimes spell line numbers as :123 rather than #L123.
        target, _, line = target.partition(':')
        if target.startswith('docs/'):
            rel = target[5:]
            if rel.endswith('.md') and not rel.startswith('_static/'):
                rel = rel[:-3] + '.html'
            candidates = [rel]
        else:
            candidates = ['_static/source/' + target]
        chosen = next((c for c in candidates if (output / c).is_file()), None)
        if not chosen:
            return None, target + (':' + line if line else '')
        link = posixpath.relpath(chosen, destination.parent.as_posix())
        if part.fragment:
            link += '#' + part.fragment
        return link, None
    def replace(match):
        link, missing = resolve(match[3])
        if missing is not None:
            return f'{match[2]} (`{missing}`; {LABEL})'
        return f'{match[1]}[{match[2]}]({link})'
    text = INLINE_LINK.sub(replace, text)
    # Reference-style destinations use the same resolution rules. If omitted,
    # keep a visible label at the definition instead of a broken destination.
    def reference(match):
        link, missing = resolve(match[2])
        if missing is not None:
            return f'{match[1]}: `{missing}` ({LABEL})'
        return f'[{match[1]}]: {link}'
    text = re.sub(r'^\s*\[([^\]\n]+)\]:\s*(\S+).*$', reference, text, flags=re.M)
    return portable(text)


def finish_publication(app, exception):
    stage = getattr(app, '_publication_stage', None)
    if stage is None:
        return
    try:
        if exception is not None:
            return
        output = Path(app.outdir)
        downloads = {}
        for source, (_, destination) in app.env.dlfiles.items():
            path = Path(source)
            relative = path.relative_to(stage) if path.is_absolute() else path
            downloads['_downloads/' + str(destination)] = relative
        records = []
        for path in sorted(output.rglob('*')):
            rel = path.relative_to(output)
            if not path.is_file() or any(p.startswith('.') for p in rel.parts):
                continue
            if rel.as_posix() == 'publication_manifest.json':
                continue
            raw = path.read_bytes()
            source_rel = downloads.get(rel.as_posix(), rel)
            if path.suffix == '.md':
                text = evidence_links(raw.decode(), evidence_origin(source_rel), rel, output)
                note = ('> Publication copy: portable provenance paths. Unbundled references are labelled '
                        f'"{LABEL}". Original checksums identify the original inputs.\n\n')
                new = (note + text).encode()
            else:
                new = publication_bytes(raw, path.name)
            if raw != new:
                path.write_bytes(new)
                records.append(dict(path=rel.as_posix(), source_sha256=sha(raw), published_sha256=sha(new)))
        (output / 'publication_manifest.json').write_text(json.dumps(dict(
            note='Publication path/link rewrites only. Scientific numbers and figure bytes are preserved. '
                 'Source checksums in retained records identify original files, not rewritten publication copies. '
                 'External provenance under local-audit/ denotes a ' + LABEL + '.',
            gallery=getattr(app, '_gallery_availability', {}), files=records), indent=2) + '\n')
    finally:
        shutil.rmtree(stage)
        # Pickles contain host paths and are internal caches, not site artifacts.
        if Path(app.doctreedir).exists():
            shutil.rmtree(app.doctreedir)
