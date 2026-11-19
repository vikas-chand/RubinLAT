# PI rulings

This table separates implemented policy from briefed work. The source comments and audit reports retain the scope of each ruling.

| Date | Ruling and current disposition | Evidence |
|---|---|---|
| 2026-10-23 | Auto-approve permitted plumbing repairs; science remains protected. Implemented. | `engine/pipeline_config.py`; phase-1 report |
| 2026-10-25 | Include a GenAI disclosure line. D1 identifies AI-assisted drafting and pending independent statement checking. | D1 brief, PI rule date |
| 2026-10-26 | Freeze nuisances for windows >100000 s through 30 d. Implemented as MEDIUM. | `engine/r5_policy.py::recipe`; round 4 |
| 2026-10-26 | “Cut now, template later”; apply the Sun cut to LONG, keep SHORT flag-only. Implemented. | rounds 6 and 8; `engine/r5_recipes.py` |
| 2026-10-27 | Use a 15° Moon flag with no Moon cut; revisit with an ecliptic field. Implemented. | round 10; `engine/r5_policy.py` |
| 2026-10-27 | Apply the one-error at-bound rule and neighbour warning. Implemented. | round 10; `engine/r5_qc.py`, `engine/r5_neighbours.py` |
| 2026-10-27 / 2026-11-02 | EBL labels and fine energy bins. Round 14 briefed, not built. | round-14 brief |
| 2026-11-03 | Run follow-up checkpoints in parallel. P1/P2 implemented; this machine now has a tighter process budget. | `engine/pipeline_config.py`; P1/P2 reports |
| 2026-11-04 | Build maps for every flux bin and cumulative decade/final checkpoints, plus first trigger. P3 implemented. | `engine/r5_policy.py::position_due` |
| 2026-11-04 | Use per-event product pages and an About-products guide. P4/P4b built; two presentation findings remain. | P4/P4b reports and verifier |
| 2026-11-04 | BSD-3-Clause; copyright Vikas Chand and RubinLAT contributors. Applied in D1. | D1 addendum 1 |

The current TS_g2≥9 compute trigger remains in force. Trigger changes and PS maps are under consideration. A discussion or brief does not count as implementation.
