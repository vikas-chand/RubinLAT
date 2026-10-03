"""Schema loading + validation (jsonschema Draft 2020-12 with cross-file refs)."""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"
SCHEMA_NAMES = ("common.defs", "rawmessage.schema", "alertevent.schema",
                "latjob.schema", "result.schema", "report.schema")


@lru_cache(maxsize=1)
def _registry() -> Registry:
    resources = []
    for name in SCHEMA_NAMES:
        contents = json.loads((SCHEMA_DIR / f"{name}.json").read_text())
        resources.append((contents["$id"], Resource.from_contents(contents)))
        # also register under the bare relative name used by $ref
        resources.append((f"https://rubinlat.local/schemas/v1/{name}.json",
                          Resource.from_contents(contents)))
    return Registry().with_resources(resources)


@lru_cache(maxsize=None)
def validator(schema_name: str) -> Draft202012Validator:
    contents = json.loads((SCHEMA_DIR / f"{schema_name}.json").read_text())
    # format_checker: actually enforce date-time etc. (M1a audit finding 6 —
    # jsonschema ignores "format" unless a checker is supplied).
    from jsonschema import FormatChecker
    return Draft202012Validator(contents, registry=_registry(),
                                format_checker=FormatChecker())


def validate(schema_name: str, instance: dict) -> None:
    """Raise jsonschema.ValidationError on the first violation."""
    validator(schema_name).validate(instance)


def is_valid(schema_name: str, instance: dict) -> bool:
    return validator(schema_name).is_valid(instance)
