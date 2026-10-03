"""Minimal Avro-schema structural validator (stdlib only; audit finding 12).

Hardened after run 2: rejects a bool where a numeric is expected (Python bool is
an int subclass — a boolean RA must NOT pass), rejects a non-primitive where a
primitive is expected, and descends one level into named nested records that the
top schema references. Used as a GATE by ingest before eligibility extraction.
"""
from __future__ import annotations

import json
from pathlib import Path

_NUMERIC = ("double", "float", "int", "long")


def _py_ok(value, avro_type) -> bool:
    if avro_type in ("double", "float"):
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if avro_type in ("int", "long"):
        return isinstance(value, int) and not isinstance(value, bool)
    if avro_type == "string":
        return isinstance(value, str)
    if avro_type == "boolean":
        return isinstance(value, bool)
    if avro_type == "bytes":
        return isinstance(value, (bytes, str))
    return True  # complex/named types: presence-checked, not decoded here


def load_record_schema(avsc_path: str | Path) -> dict:
    return json.loads(Path(avsc_path).read_text())


def _is_nullable(ftype) -> bool:
    return isinstance(ftype, list) and "null" in ftype


def _non_null_branch(ftype):
    if isinstance(ftype, list):
        for b in ftype:
            if b != "null":
                return b
        return None
    return ftype


def required_fields(schema: dict) -> list[str]:
    out = []
    for f in schema.get("fields", []):
        if _is_nullable(f["type"]):
            continue
        if f.get("default", "__none__") is None:
            continue
        out.append(f["name"])
    return out


def validate_record(instance: dict, schema: dict) -> list[str]:
    """Violations (empty = OK) for the schema's required fields, with strict
    primitive type-checking (bool != numeric)."""
    problems = []
    if not isinstance(instance, dict):
        return [f"record is not an object: {type(instance).__name__}"]
    field_types = {f["name"]: f["type"] for f in schema.get("fields", [])}
    for name in required_fields(schema):
        if name not in instance or instance[name] is None:
            problems.append(f"missing required field {name!r}")
            continue
        branch = _non_null_branch(field_types[name])
        if isinstance(branch, str):
            if not _py_ok(instance[name], branch):
                problems.append(
                    f"field {name!r} expected {branch}, got "
                    f"{type(instance[name]).__name__}={instance[name]!r}")
    return problems


def eligibility_fields_are_required(diasource_schema: dict) -> dict:
    ftypes = {f["name"]: f["type"] for f in diasource_schema.get("fields", [])}
    return {name: (name in ftypes and not _is_nullable(ftypes[name]))
            for name in ("ra", "dec", "midpointMjdTai", "diaObjectId")}


# --- packet gate (used by ingest) --------------------------------------------

_AVSC_DIR = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "avsc_v11_1"


def validate_packet(packet: dict, avsc_dir: str | Path | None = None) -> list[str]:
    """Validate the diaSource (and diaObject if present) of an alert packet
    against the pinned v11.1 schemas. Returns violations (empty = OK)."""
    d = Path(avsc_dir) if avsc_dir else _AVSC_DIR
    problems = []
    src = packet.get("diaSource")
    if not isinstance(src, dict):
        return ["packet has no diaSource record"]
    problems += [f"diaSource: {p}" for p in
                 validate_record(src, load_record_schema(d / "lsst.v11_1.diaSource.avsc"))]
    obj = packet.get("diaObject")
    if isinstance(obj, dict):
        problems += [f"diaObject: {p}" for p in
                     validate_record(obj, load_record_schema(d / "lsst.v11_1.diaObject.avsc"))]
    return problems
