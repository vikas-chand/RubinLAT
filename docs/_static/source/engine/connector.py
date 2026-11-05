"""rubinlat connector — THIN broker clients (Layer 1).

Scope guard (user directive 2026-07-21): this is a CONNECTOR to existing
brokers, never a broker of our own. No queues, no Kafka consumers, no identity
model — each client turns an alert/object ID into an AlertTarget(ra, dec, t0,
channel) via one or two REST calls. Live Kafka subscription (Fink/Lasair push)
is a deliberate non-goal here; archival/replay REST lookup covers M1.

Rubin context (verified in PROJECT_BRIEF §constraints): Rubin alert stream live
2026-02-24; LSST survey since 2026-06-30; Fink began processing Rubin alerts
2026-02-25 (fink-broker.org/news/2026-02-26-first-alerts). Fink serves LSST and
ZTF from DIFFERENT bases (doc.lsst.fink-broker.org/data/ztf_to_lsst):

  LSST:  https://api.lsst.fink-portal.org   numeric diaObjectId
         /api/v1/sources  (per-alert rows: position + epoch)
         /api/v1/objects  (summary stats)
         /api/v1/resolver (name_or_id — resolves e.g. TNS names)
  ZTF :  https://api.ztf.fink-portal.org    string "ZTF..." objectId
         /api/v1/objects  (per-alert rows, i:/d:/v: prefixed fields)

LSST per-row field names are schema-evolving (alert packet v11.x is nullable /
partially populated by design — PROJECT_BRIEF [F7]); we therefore parse rows
TOLERANTLY: first key matching ra/dec/epoch candidates wins, and the matched
keys are recorded in AlertTarget.meta for auditability.

Channel heuristic: classification/tags containing SN/supernova/SLSN -> "sn";
GRB/orphan/afterglow/kilonova/fast -> "grb"; unknown -> "sn" (conservative
long-window choice). Override with --channel at the CLI.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field

import requests

FINK_LSST = "https://api.lsst.fink-portal.org"
FINK_ZTF = "https://api.ztf.fink-portal.org"
ALERCE_BASE = "https://api.alerce.online/ztf/v1"
LASAIR_BASE = "https://lasair-ztf.lsst.ac.uk/api"

GRBLIKE = ("grb", "orphan", "afterglow", "kilonova", "fast", "kn ")
SNLIKE = ("sn", "supernova", "slsn", "ia", "ibc", "ii")

RA_KEYS = ("i:ra", "ra", "r:ra", "d:ra", "meanra", "ramean")
DEC_KEYS = ("i:dec", "dec", "r:dec", "d:dec", "meandec", "decmean", "decl", "i:decl")
MJD_KEYS = ("r:midpointmjdtai", "i:midpointmjdtai", "midpointmjdtai",
            "i:mjd", "mjd", "firstmjd")
JD_KEYS = ("i:jd", "jd")
CLS_KEYS = ("v:classification", "classification", "v:tags", "tags", "f:tags",
            "r:tags", "d:tag", "class_name")


@dataclass
class AlertTarget:
    name: str
    ra: float
    dec: float
    t0_mjd: float          # discovery / first-detection epoch
    channel: str           # "grb" | "sn"
    broker: str
    classification: str
    epoch_scale: str = "utc"   # "tai" for LSST midpointMjdTai epochs
    meta: dict = field(default_factory=dict)
    origin: str | None = None
    t_last_nondet_mjd: float | None = None
    redshift: float | None = None
    classifications: list = field(default_factory=list)
    group_ids: list[int] = field(default_factory=list)
    orcus_id: str | None = None

    @property
    def t0_met(self) -> float:
        from fetch import mjd_to_met
        return mjd_to_met(self.t0_mjd, scale=self.epoch_scale)


def _channel_from_class(cls: str) -> str:
    c = (cls or "").lower()
    if any(k in c for k in GRBLIKE):
        return "grb"
    if any(k in c for k in SNLIKE):
        return "sn"
    return "sn"


def _finite(v) -> float | None:
    """float(v) if it is a real finite number, else None. LSST alert packets
    are nullable-by-design (PROJECT_BRIEF [F7]) — every field access must
    survive None/NaN/strings."""
    if v is None:
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    import math
    return f if math.isfinite(f) else None


def _pick_finite(row: dict, candidates) -> tuple[str, float] | tuple[None, None]:
    """First candidate key (case-insensitive) whose value is a finite number
    — a matching key with a null value does NOT stop the search."""
    lower = {k.lower(): k for k in row}
    for c in candidates:
        if c in lower:
            f = _finite(row[lower[c]])
            if f is not None:
                return lower[c], f
    return None, None


def _parse_rows(rows: list, name: str, broker: str) -> AlertTarget:
    if not rows:
        raise ValueError(f"{broker}: no alerts for {name}")
    epochs = []   # (mjd, row, key, scale)
    for r in rows:
        km, vm = _pick_finite(r, MJD_KEYS)
        if km is not None:
            scale = "tai" if "tai" in km.lower() else "utc"
            epochs.append((vm, r, km, scale))
            continue
        kj, vj = _pick_finite(r, JD_KEYS)
        if kj is not None:
            epochs.append((vj - 2400000.5, r, kj, "utc"))
    if not epochs:
        raise ValueError(
            f"{broker}: no finite epoch in any row; keys seen: {sorted(rows[0])[:20]}")
    epochs.sort(key=lambda t: t[0])
    t0_mjd, _, epoch_key, epoch_scale = epochs[0]
    # position: newest row with a finite (ra, dec) pair; walk back if nulled
    kra = kdec = None
    ra = dec = None
    pos_row_offset = None
    for i, (_, r, _, _) in enumerate(reversed(epochs)):
        kra, ra = _pick_finite(r, RA_KEYS)
        kdec, dec = _pick_finite(r, DEC_KEYS)
        if kra is not None and kdec is not None:
            pos_row_offset = i
            break
    if ra is None or dec is None:
        raise ValueError(
            f"{broker}: no row with finite ra/dec; keys seen: {sorted(rows[0])[:20]}")
    newest = epochs[-1][1]
    kcls = None
    cls = ""
    for _, r, _, _ in reversed(epochs):
        lower = {k.lower(): k for k in r}
        for c in CLS_KEYS:
            if c in lower and r[lower[c]] not in (None, "", "nan"):
                kcls, cls = lower[c], str(r[lower[c]])
                break
        if kcls:
            break
    return AlertTarget(
        name=name, ra=ra, dec=dec, t0_mjd=t0_mjd,
        channel=_channel_from_class(cls), broker=broker, classification=cls,
        epoch_scale=epoch_scale,
        meta=dict(matched_keys=dict(ra=kra, dec=kdec, epoch=epoch_key,
                                    classification=kcls),
                  epoch_scale=epoch_scale,
                  pos_rows_from_newest=pos_row_offset,
                  n_alerts=len(rows)))


# --- Fink / LSST (the Rubin path — primary) ----------------------------------

def _pick_id(row: dict, candidates) -> tuple[str, object] | tuple[None, None]:
    """First candidate key with a non-null value, returned VERBATIM — never
    through float() (18-digit diaObjectIds lose precision as floats)."""
    lower = {k.lower(): k for k in row}
    for c in candidates:
        if c in lower and row[lower[c]] not in (None, "", "nan"):
            return lower[c], row[lower[c]]
    return None, None


def fink_lsst_resolve(name_or_id: str) -> int:
    """Resolve a name (TNS etc.) to a numeric diaObjectId via Fink's resolver."""
    r = requests.post(f"{FINK_LSST}/api/v1/resolver",
                      json={"name_or_id": str(name_or_id),
                            "output-format": "json"}, timeout=30)
    r.raise_for_status()
    hits = r.json()
    if not hits:
        raise ValueError(f"Fink/LSST resolver: nothing for {name_or_id!r}")
    row = hits[0]
    k, v = _pick_id(row, ("diaobjectid", "i:diaobjectid", "d:diaobjectid",
                          "r:diaobjectid"))
    if k is None:
        raise ValueError(f"resolver row lacks diaObjectId; keys: {sorted(row)}")
    return int(v)


def from_fink_lsst(object_id: str | int) -> AlertTarget:
    oid = object_id
    if not str(oid).isdigit():
        oid = fink_lsst_resolve(str(object_id))
    r = requests.post(f"{FINK_LSST}/api/v1/sources",
                      json={"diaObjectId": str(oid), "output-format": "json"},
                      timeout=30)
    r.raise_for_status()
    t = _parse_rows(r.json(), str(object_id), "fink-lsst")
    t.meta["diaObjectId"] = int(oid)
    return t


# --- Fink / ZTF (legacy replay) ----------------------------------------------

def from_fink_ztf(object_id: str) -> AlertTarget:
    r = requests.post(f"{FINK_ZTF}/api/v1/objects",
                      json={"objectId": object_id, "output-format": "json"},
                      timeout=30)
    r.raise_for_status()
    return _parse_rows(r.json(), object_id, "fink-ztf")


# --- ALeRCE (ZTF; LSST rollout in progress) ----------------------------------

def from_alerce(object_id: str) -> AlertTarget:
    r = requests.get(f"{ALERCE_BASE}/objects/{object_id}", timeout=30)
    r.raise_for_status()
    o = r.json()
    cls = ""
    try:
        pr = requests.get(f"{ALERCE_BASE}/objects/{object_id}/probabilities",
                          timeout=30).json()
        ranked = [p for p in pr if p.get("ranking") == 1]
        if ranked:
            cls = str(ranked[0].get("class_name", ""))
    except Exception:
        pass
    return AlertTarget(
        name=object_id, ra=float(o["meanra"]), dec=float(o["meandec"]),
        t0_mjd=float(o["firstmjd"]),
        channel=_channel_from_class(cls), broker="alerce", classification=cls)


# --- Lasair (token-gated) ----------------------------------------------------

def from_lasair(object_id: str) -> AlertTarget:
    token = os.environ.get("LASAIR_TOKEN")
    if not token:
        raise RuntimeError(
            "Lasair needs a token: register (free) at "
            "https://lasair-ztf.lsst.ac.uk, then `export LASAIR_TOKEN=...`. "
            "Fink needs no auth — use it for replay.")
    r = requests.get(f"{LASAIR_BASE}/objects/",
                     params={"objectIds": object_id, "format": "json"},
                     headers={"Authorization": f"Token {token}"}, timeout=30)
    r.raise_for_status()
    o = r.json()[0]
    cls = str(o.get("sherlock", {}).get("classification", ""))
    return AlertTarget(
        name=object_id,
        ra=float(o["objectData"]["ramean"]),
        dec=float(o["objectData"]["decmean"]),
        t0_mjd=float(o["objectData"]["jdmin"]) - 2400000.5,
        channel=_channel_from_class(cls), broker="lasair", classification=cls)


def _fink_auto(object_id: str) -> AlertTarget:
    """'fink' alias: LSST service for numeric/TNS IDs, ZTF service for ZTF IDs."""
    if str(object_id).startswith("ZTF"):
        return from_fink_ztf(object_id)
    return from_fink_lsst(object_id)


BROKERS = {"fink": _fink_auto, "fink-lsst": from_fink_lsst,
           "fink-ztf": from_fink_ztf, "alerce": from_alerce,
           "lasair": from_lasair}


def resolve(object_id: str, broker: str | None = None) -> AlertTarget:
    """Route by ID shape: numeric or TNS-like -> Rubin via Fink/LSST;
    'ZTF...' -> legacy ZTF brokers."""
    if broker:
        return BROKERS[broker](object_id)
    order = (["fink-ztf", "alerce"] if str(object_id).startswith("ZTF")
             else ["fink-lsst"])
    errs = []
    for b in order:
        try:
            return BROKERS[b](object_id)
        except Exception as e:
            errs.append(f"{b}: {e}")
    raise RuntimeError(f"broker lookup failed for {object_id!r} — " + " | ".join(errs))


if __name__ == "__main__":
    import argparse, json, dataclasses
    ap = argparse.ArgumentParser(description="Resolve a broker object ID.")
    ap.add_argument("object_id")
    ap.add_argument("--broker", choices=sorted(BROKERS), default=None)
    a = ap.parse_args()
    t = resolve(a.object_id, a.broker)
    print(json.dumps({**dataclasses.asdict(t), "t0_met": t.t0_met}, indent=2))
