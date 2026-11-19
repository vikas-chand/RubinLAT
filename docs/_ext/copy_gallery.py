"""Copy the frozen P4b pipeline site; never invoke a renderer or open a ledger.

Run from W: python docs/_ext/copy_gallery.py
Only the documentation copy receives provenance banners and About link rewrites.
Scientific files and bundled downloads retain their original bytes.
"""
from pathlib import Path
from html import escape
import hashlib
import json
import os
import re
import shutil

W = Path(__file__).resolve().parents[2]
SOURCE = W / 'RubinLAT_data/test_tmp_phase3/p4b/site'
DEST = W / 'docs/_static/gallery'
EVENTS = {
    'SN2017egm': ('SN 2017egm', 'archival replay'),
    'AT2026nlu': ('AT 2026nlu', 'test run (stored phase-2 demonstration)'),
    'AT2026kyv': ('AT 2026kyv', 'test run (stored coincidence query)'),
    'AT2026nlu_check': ('AT2026nlu_check', 'scratch run; absent from the pipeline index (V-P4b-02)'),
    'data/grb_replay/r5_products/73405e619ed2692feb0b2d11': ('GRB261010A_C5', 'archival replay (round 5)'),
    'data/real_p3/r5_products/bc5b6d27cce71644cae163de': ('GRB261010A_P3', 'test run on archival data (P3 real check)'),
}

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
    return h.hexdigest()

def copy():
    if not (SOURCE / 'index.html').is_file():
        raise FileNotFoundError('The selected P4b frozen site is required; no live-root fallback.')
    DEST.mkdir(parents=True, exist_ok=True)
    manifest = []
    for src in sorted(SOURCE.rglob('*')):
        if not src.is_file(): continue
        rel = src.relative_to(SOURCE)
        # Database and locking state are not gallery downloads. Do not copy or open them.
        if src.suffix in ('.lock', '.sqlite3') or src.name.endswith(('.sqlite3-wal', '.sqlite3-shm')):
            continue
        if src.is_symlink() and not src.resolve().is_relative_to(SOURCE.resolve()):
            raise ValueError('Gallery symlink escapes the frozen source: ' + str(rel))
        dst = DEST / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        source_sha = sha(src)
        if src.suffix == '.html':
            body = src.read_text()
            found = next((v for k, v in EVENTS.items() if str(rel).startswith(k + '/')), None)
            label = ' — '.join(found) if found else 'Frozen P4b gallery: archival replays, tests and scratch runs'
            home = os.path.relpath(W / 'docs/gallery.html', dst.parent)
            about = os.path.relpath(W / 'docs/products/index.html', dst.parent)
            banner = ('<aside aria-label="Documentation provenance" style="padding:14px 20px;'
                      'background:#eef5f4;color:#172e38;border-bottom:3px solid #1b6b70">'
                      '<strong>' + escape(label) + '</strong>. No live results are included. '
                      'FINAL is the stored data-maturity state, not a live-publication label. '
                      '<a href="' + home + '">Documentation and provenance</a></aside>')
            body = re.sub(r'(<body\b[^>]*>)', lambda m: m[1] + banner, body, count=1)
            body = re.sub(r'(?<=href=")[^"]*about\.html#', about + '#', body)
            dst.write_text(body)
        elif not dst.exists() or sha(dst) != source_sha:
            shutil.copyfile(src, dst)
        manifest.append(dict(path=rel.as_posix(), source=str(src.relative_to(W)),
                             source_sha256=source_sha, sha256=sha(dst), bytes=dst.stat().st_size,
                             presentation_modified=src.suffix == '.html'))
    receipt = dict(source=str(SOURCE.relative_to(W)), events=[dict(path=k, name=v[0], provenance=v[1])
                   for k, v in EVENTS.items()], files=manifest)
    (W / 'docs/gallery_manifest.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(f'Copied {len(EVENTS)} event directories, {len(manifest)} files from {SOURCE.relative_to(W)}')
    return receipt

if __name__ == '__main__': copy()
