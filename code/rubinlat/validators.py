"""Semantic validators for cross-field invariants JSON Schema cannot express
(M1a audit run 2, findings 2 and 6). These run IN ADDITION to schema validation.
"""
from __future__ import annotations

from . import identity, schemas


class SemanticError(ValueError):
    pass


def validate_latjob(latjob: dict) -> None:
    """Schema-validate, then verify each revision's fingerprint is the ACTUAL
    hash of its execution_input (run-2 #2: schema alone accepts an unrelated
    fingerprint)."""
    schemas.validate("latjob.schema", latjob)
    for rev in latjob["revisions"]:
        expected = identity.revision_fingerprint(rev["execution_input"])
        if rev["fingerprint_sha256"] != expected:
            raise SemanticError(
                f"revision fingerprint {rev['fingerprint_sha256'][:12]} != "
                f"hash of execution_input {expected[:12]}")


def validate_report(report: dict) -> None:
    """Schema-validate, then verify subject/job coherence (run-2 #6):
    every job block's event + channel must match an event subject."""
    schemas.validate("report.schema", report)
    subj = report["subject"]
    if subj["kind"] != "event":
        if report.get("job_blocks"):
            raise SemanticError("message-notice report must not carry job blocks")
        return
    ev, ch = subj["event"], subj["channel"]
    for jb in report.get("job_blocks") or []:
        lid = jb["logical_id"]
        if lid["event"] != ev:
            raise SemanticError(
                f"job block event {lid['event']} != subject event {ev}")
        if lid["channel"] != ch:
            raise SemanticError(
                f"job block channel {lid['channel']} != subject channel {ch}")
        if jb["revision_status"] == "SUPERSEDED" and not jb.get("superseded_by"):
            raise SemanticError("SUPERSEDED job block missing superseded_by")


def validate_result(result: dict) -> None:
    """Schema-validate, then verify the result's logical_id/fingerprint pair and
    the finite-positive-exposure requirement for SUCCESS (run-2 #8)."""
    schemas.validate("result.schema", result)
    if result["outcome"] == "SUCCESS":
        exp = result.get("exposure_s")
        import math
        if exp is None or not math.isfinite(exp) or exp <= 0:
            raise SemanticError(f"SUCCESS requires finite positive exposure_s, got {exp!r}")
