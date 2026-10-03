"""Baseline observability (M1a §9): structured JSON logs + state metrics."""
from __future__ import annotations

import json
import sys
import time


def log_event(kind: str, stream=None, **fields) -> dict:
    """Emit one structured JSON log line; returns the record (for tests)."""
    rec = {"ts_unix": time.time(), "kind": kind, **fields}
    print(json.dumps(rec, sort_keys=True), file=stream or sys.stderr)
    return rec


def store_metrics(store) -> dict:
    """Per-lifecycle/outcome/state counts straight from the durable store."""
    db = store.db
    out = {"queued_depth": store.queued_depth()}
    for table, col, key in (("raw_messages", "state", "messages"),
                            ("revisions", "status", "revisions"),
                            ("revisions", "finality", "finality"),
                            ("attempts", "lifecycle", "attempt_lifecycle"),
                            ("attempts", "outcome", "attempt_outcome")):
        rows = db.execute(
            f"SELECT {col}, COUNT(*) FROM {table} GROUP BY {col}").fetchall()
        out[key] = {str(k): n for k, n in rows}
    return out
