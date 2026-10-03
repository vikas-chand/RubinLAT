"""Run-condition and finality decisions (PROJECT_BRIEF v8 §4).

Pure decision functions + an injectable clock, so the 30-365 d SN scheduling
ladder and PROVISIONAL->FINAL supersession are testable under a fake clock
(audit N5).

RUN CONDITIONS for window W:
  (a) BOTH FT1 and FT2/spacecraft data horizons >= W_end, AND
  (b) quality-filtered exposure at the seed in W > 0 (else NO_EXPOSURE).

FINALITY WATERMARK (single definition, anchors the M5 SLO):
  FINALIZABLE when both horizons >= W_end + T_SETTLE (72 h, the FSSC
  maximum-latency spec).
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

T_SETTLE_S = 72 * 3600.0


class Decision(Enum):
    WAIT_DATA = "WAIT_DATA"
    WAIT_EXPOSURE = "WAIT_EXPOSURE"   # data present, exposure not yet computed
    RUN_PROVISIONAL = "RUN_PROVISIONAL"
    RUN_FINAL = "RUN_FINAL"
    NO_EXPOSURE = "NO_EXPOSURE"


@dataclass
class Horizons:
    ft1_last_event_met: float
    ft2_last_met: float

    def both_reach(self, met: float) -> bool:
        return self.ft1_last_event_met >= met and self.ft2_last_met >= met


def decide(window_stop_met: float, horizons: Horizons,
           exposure_s: float | None) -> Decision:
    """exposure_s: quality-filtered exposure at the seed within the window.
    FAIL CLOSED (M1a audit finding 8): a run decision requires a computed,
    FINITE, strictly positive exposure. None (not yet computed) waits; NaN or
    negative is invalid input and raises rather than silently running."""
    if not horizons.both_reach(window_stop_met):
        return Decision.WAIT_DATA
    if exposure_s is None:
        return Decision.WAIT_EXPOSURE
    import math
    exposure = float(exposure_s)
    if not math.isfinite(exposure) or exposure < 0:  # NaN, +/-inf, or negative
        raise ValueError(f"invalid exposure_s: {exposure_s!r}")
    if exposure == 0:
        return Decision.NO_EXPOSURE
    if horizons.both_reach(window_stop_met + T_SETTLE_S):
        return Decision.RUN_FINAL
    return Decision.RUN_PROVISIONAL


class FakeClock:
    """Injectable clock for accelerated scheduling tests (audit N5)."""

    def __init__(self, start_met: float):
        self.met = float(start_met)

    def now_met(self) -> float:
        return self.met

    def advance(self, seconds: float) -> None:
        self.met += seconds


# --- SN window ladder (channel A reference epochs, §3) -------------------------

SN_LADDER_DAYS = {
    "SN_W1": (0.0, 30.0),
    "SN_W2": (30.0, 90.0),
    "SN_W3": (90.0, 180.0),
    "SN_W4": (180.0, 365.0),
    "SN_FULL": (0.0, 365.0),
}
GRB_LADDER_DAYS = {
    "GRB_W1": (-1.0, 0.0),
    "GRB_W2": (0.0, 1.0),
    "GRB_W3": (0.0, 3.0),
    "GRB_W4": (0.0, 7.0),
}


def resolve_window_met(slot: str, t_ref_met: float) -> tuple[float, float]:
    """Slot -> (start_met, stop_met) given the CURRENT reference epoch.
    The slot name is the stable logical-job component; the resolved boundaries
    feed the revision fingerprint (a revised T_exp => new revision, same job)."""
    ladder = SN_LADDER_DAYS if slot.startswith("SN") else GRB_LADDER_DAYS
    d0, d1 = ladder[slot]
    return t_ref_met + d0 * 86400.0, t_ref_met + d1 * 86400.0
