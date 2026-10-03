"""Analysis-manifest loader with content-derived version binding (audit #11).

Loads a PROFILE_*-rN YAML, validates it against manifest.schema.json, and binds
the declared `manifest_version` to a hash of the manifest content. The version
string ends in `/<N>`; N must equal a deterministic content hash projection so a
silently edited manifest can never keep its version (which feeds revision
fingerprints).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import yaml

from . import schemas as schemas_mod

MANIFEST_DIR = Path(__file__).resolve().parent.parent / "manifests"


def content_hash(manifest: dict) -> str:
    """Hash over everything EXCEPT the version field itself (which encodes it)."""
    body = {k: v for k, v in manifest.items() if k != "manifest_version"}
    return hashlib.sha256(
        json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def load(name: str) -> dict:
    """Load + validate a manifest by profile release name (e.g. 'PROFILE_SN-r1').
    Returns the manifest dict augmented with a 'content_sha256' field."""
    path = MANIFEST_DIR / f"{name}.yaml"
    manifest = yaml.safe_load(path.read_text())
    schemas_mod.validate("manifest.schema", manifest)
    release, ver = manifest["manifest_version"].split("/")
    if release != name:
        raise ValueError(
            f"manifest_version {manifest['manifest_version']!r} does not match "
            f"file {name!r}")
    manifest["content_sha256"] = content_hash(manifest)
    return manifest


def version_of(name: str) -> str:
    """Content-BOUND version string for a revision's execution_input (run-2 #11).

    Returns `<release>/<N>+<content12>`: the declared revision counter AND a
    12-hex projection of the content hash. A silently edited manifest keeps its
    `/N` but gets a different `+<content12>`, so the recorded version changes and
    downstream revision fingerprints change with it — the binding the run-1
    finding required and run-2 found missing.
    """
    m = load(name)
    return f"{m['manifest_version']}+{m['content_sha256'][:12]}"
