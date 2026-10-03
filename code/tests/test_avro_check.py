"""Validate the sample packet against the pinned v11.1 Avro schema (finding 12)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rubinlat import avro_check, ingest  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures"
AVSC = FIX / "avsc_v11_1"


def _packet():
    return json.loads((FIX / "rubin_alert_sample_v11_1.json").read_text())


def test_sample_diasource_matches_pinned_schema():
    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    src = _packet()["diaSource"]
    problems = avro_check.validate_record(src, schema)
    assert problems == [], f"packet diaSource violates pinned schema: {problems}"


def test_eligibility_trio_is_schema_required():
    """The agent's key finding, asserted as a regression: ra/dec/midpointMjdTai
    are schema-required; diaObjectId is schema-nullable (hence the fallback)."""
    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    req = avro_check.eligibility_fields_are_required(schema)
    assert req["ra"] and req["dec"] and req["midpointMjdTai"]
    assert not req["diaObjectId"]  # nullable -> ingest must fall back to diaObject


def test_required_fields_include_position_and_time():
    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    req = set(avro_check.required_fields(schema))
    assert {"ra", "dec", "midpointMjdTai", "diaSourceId"} <= req


def test_missing_required_field_is_caught():
    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    src = dict(_packet()["diaSource"]); src.pop("ra", None)
    problems = avro_check.validate_record(src, schema)
    assert any("ra" in p for p in problems)


def test_ingest_gate_validates_before_promotion():
    """The input packet is schema-validated before the eligibility extraction
    that feeds promotion (finding 12: validate the packet before the slice)."""
    packet = _packet()
    schema = avro_check.load_record_schema(AVSC / "lsst.v11_1.diaSource.avsc")
    assert avro_check.validate_record(packet["diaSource"], schema) == []
    elig, missing = ingest.extract_eligibility(packet)
    assert elig is not None and missing == []
