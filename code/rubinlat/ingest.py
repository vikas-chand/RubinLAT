"""Rubin packet -> eligibility extraction -> AlertEvent construction.

Field mapping verified against the real lsst.v11.1 sample packet
(tests/fixtures/PROVENANCE.md): object id lives in diaSource.diaObjectId
(nullable!) with diaObject.diaObjectId as fallback; ra/dec/midpointMjdTai on
the diaSource. Every non-eligibility field is optional (audit F7); a packet
missing any eligibility field can only become an INCOMPLETE raw message,
never an AlertEvent (audit runs 5-6).
"""
from __future__ import annotations

from . import avro_check, timescale


ELIGIBILITY_FIELDS = ("diaObjectId", "ra", "dec", "midpointMjdTai")


class PacketSchemaError(ValueError):
    """The packet does not conform to the pinned v11.1 Avro schema."""


def gate_packet(packet: dict, avsc_dir=None) -> None:
    """Reject a packet that violates the pinned Avro schema BEFORE any
    eligibility use (run-2 #12). A boolean RA or object-valued diaObjectId is
    caught here rather than silently coerced downstream."""
    problems = avro_check.validate_packet(packet, avsc_dir)
    if problems:
        raise PacketSchemaError("; ".join(problems))


def extract_eligibility(packet: dict, gate: bool = True) -> tuple[dict | None, list[str]]:
    """Returns (eligibility, missing). eligibility is None if anything missing.
    When gate=True (default), the packet is Avro-validated first."""
    if gate:
        gate_packet(packet)
    src = packet.get("diaSource") or {}
    obj = packet.get("diaObject") or {}
    dia_object_id = src.get("diaObjectId")
    if dia_object_id is None:
        dia_object_id = obj.get("diaObjectId")  # v11.1 sample: only here
    ra = src.get("ra")
    dec = src.get("dec")
    mjd_tai = src.get("midpointMjdTai")

    missing = []
    if dia_object_id is None:
        missing.append("diaObjectId")
    if ra is None:
        missing.append("ra")
    if dec is None:
        missing.append("dec")
    if mjd_tai is None:
        missing.append("midpointMjdTai")
    if missing:
        return None, missing
    return {"diaObjectId": str(dia_object_id), "ra_deg": float(ra),
            "dec_deg": float(dec), "mjd_tai": float(mjd_tai)}, []


def alert_event(packet: dict, raw_message_key: dict, received_utc: str,
                policy_version: str, channel: str, episode_id: int,
                classification: dict | None = None) -> dict:
    """Build a schema-valid AlertEvent from an eligible packet.

    t_ref: GRB_LIKE -> T_ALERT = observation epoch;
           SN       -> T_EXP revision 0 = observation epoch (the crude
           first-detection estimate; refined estimators bump the revision).
    """
    elig, missing = extract_eligibility(packet)
    if elig is None:
        raise ValueError(f"packet not eligible; missing {missing}")
    kind = "T_ALERT" if channel == "GRB_LIKE" else "T_EXP"
    event = {
        "schema_version": "1",
        "identity": {"diaObjectId": elig["diaObjectId"], "episodeId": episode_id},
        "provenance": {"raw_message_key": raw_message_key,
                       "received_utc": received_utc,
                       "admitting_policy_version": policy_version},
        "eligibility": {"ra_deg": elig["ra_deg"], "dec_deg": elig["dec_deg"],
                        "epoch": timescale.triple_from_mjd_tai(elig["mjd_tai"])},
        "channel": channel,
        "t_ref": {"kind": kind, "value_mjd_tai": elig["mjd_tai"], "revision": 0,
                  "estimator_version": "first_detection_r0"},
    }
    if classification is not None:
        event["classification"] = classification
    return event
