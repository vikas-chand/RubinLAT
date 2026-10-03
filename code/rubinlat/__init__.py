"""RubinLAT — Rubin/LSST broker alerts → seeded Fermi-LAT search pipeline.

Contracts and identity semantics per PROJECT_BRIEF v8 (M0 PASSED, codex audit
run 8, 2026-07-17). Five-identity model: RawMessage → AlertEvent → LogicalJob →
InputRevision → Attempt.
"""
__version__ = "0.1.0.dev0"
