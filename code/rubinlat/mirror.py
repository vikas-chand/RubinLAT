"""Content-addressed LAT data mirror (rewritten after M1a audit finding 9).

Layout:
  root/objects/<sha256>     immutable content blobs (never overwritten)
  root/MANIFEST.json        name -> sha256 current-pointer map (atomic swap)

Properties:
- Old snapshot hashes keep their bytes: a regenerated weekly file lands as a
  NEW object; the manifest pointer moves; prior objects remain for any revision
  fingerprint that referenced them.
- sync is idempotent AND self-healing: if the on-disk object is missing or
  corrupt, an identical upstream fetch rewrites it (changed=False, healed=True).
- Analyses resolve data through `path_for(name)`/`open_object(sha)` only.
"""
from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from pathlib import Path

from astropy.io import fits

MANIFEST_NAME = "MANIFEST.json"


@dataclass
class SyncResult:
    name: str
    sha256: str
    changed: bool
    healed: bool = False


class Mirror:
    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.objects = self.root / "objects"
        self.objects.mkdir(parents=True, exist_ok=True)
        self._manifest_path = self.root / MANIFEST_NAME

    # --- manifest ---------------------------------------------------------

    def manifest(self) -> dict:
        if self._manifest_path.exists():
            return json.loads(self._manifest_path.read_text())
        return {}

    def _write_manifest(self, m: dict) -> None:
        tmp = self._manifest_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(m, indent=1, sort_keys=True))
        os.replace(tmp, self._manifest_path)  # atomic pointer swap

    def snapshot_sha256(self) -> str:
        """Hash of the CURRENT name->object map, and durably retain that exact
        map keyed by the hash (run-2 #9): an old revision can later reconstruct
        its snapshot even after the current pointer moves."""
        m = self.manifest()
        canon = json.dumps(sorted(m.items()), separators=(",", ":")).encode()
        sha = hashlib.sha256(canon).hexdigest()
        snap_path = self.root / "snapshots" / f"{sha}.json"
        if not snap_path.exists():
            snap_path.parent.mkdir(parents=True, exist_ok=True)
            tmp = snap_path.with_suffix(".tmp")
            tmp.write_text(canon.decode())
            os.replace(tmp, snap_path)
        return sha

    def resolve(self, snapshot_sha: str, name: str) -> Path:
        """Resolve a file THROUGH a recorded immutable snapshot, NOT the mutable
        current pointer (run-2 #9/new-1)."""
        snap_path = self.root / "snapshots" / f"{snapshot_sha}.json"
        if not snap_path.exists():
            raise KeyError(f"no retained snapshot {snapshot_sha}")
        mapping = dict(json.loads(snap_path.read_text()))
        if name not in mapping:
            raise KeyError(f"{name!r} not in snapshot {snapshot_sha}")
        obj_sha = mapping[name]
        if not self._object_ok(obj_sha):
            raise IOError(f"object {obj_sha} for {name!r} in snapshot missing/corrupt")
        return self._object_path(obj_sha)

    # --- content-addressed storage ---------------------------------------

    def _object_path(self, sha: str) -> Path:
        return self.objects / sha

    def _object_ok(self, sha: str) -> bool:
        p = self._object_path(sha)
        return p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == sha

    def _store_object(self, data: bytes, sha: str) -> None:
        tmp = self._object_path(sha).with_suffix(".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, self._object_path(sha))  # atomic; durable before pointer

    def sync_file(self, name: str, fetcher) -> SyncResult:
        data = fetcher(name)
        sha = hashlib.sha256(data).hexdigest()
        m = self.manifest()
        pointer_current = m.get(name) == sha
        object_ok = self._object_ok(sha)
        if pointer_current and object_ok:
            return SyncResult(name, sha, changed=False)
        if not object_ok:
            self._store_object(data, sha)  # new content OR healing corruption
        if not pointer_current:
            m[name] = sha
            self._write_manifest(m)  # pointer moves only after object durable
            return SyncResult(name, sha, changed=True)
        return SyncResult(name, sha, changed=False, healed=True)

    def path_for(self, name: str) -> Path:
        sha = self.manifest()[name]
        p = self._object_path(sha)
        if not self._object_ok(sha):
            raise IOError(f"object for {name!r} ({sha}) missing or corrupt")
        return p

    def verify(self) -> list[str]:
        """Names whose current object is missing/corrupt (objects are
        immutable, so corruption means external interference)."""
        return [name for name, sha in self.manifest().items()
                if not self._object_ok(sha)]

    # --- data horizons ----------------------------------------------------

    @staticmethod
    def ft1_horizon_met(ft1_path: str | Path) -> float:
        with fits.open(ft1_path) as hdul:
            times = hdul["EVENTS"].data["TIME"]
            return float(times.max()) if len(times) else 0.0

    @staticmethod
    def ft2_horizon_met(ft2_path: str | Path) -> float:
        with fits.open(ft2_path) as hdul:
            stops = hdul["SC_DATA"].data["STOP"]
            return float(stops.max()) if len(stops) else 0.0
