# Changelog

This history describes feature development, not tagged releases. Current scientific restrictions are collected in [Validation](validation.md) and [analysis policies](reference/rulings.md).

| Date | Change |
|---|---|
| 2026-07-17 | Initial pipeline design. |
| By 2026-10-03 | Core interfaces and archival-analysis engine, with limitations documented for follow-up work. |
| 2026-10-23 | Corrected the isotropic energy-dispersion configuration. The SN 2017egm photon-index regression still failed its acceptance range. |
| 2026-10-23 | Added Orcus ingestion, the event ledger, supervision and bounded automatic repair. |
| 2026-10-24 | Added local product packages and example event pages. |
| 2026-10-25 | Added checkpoint follow-up and precise trigger clocks; redesigned acquisition and completed a real-fit replay. |
| 2026-10-25–26 | Added lifecycle, deletion, recovery and disk-capacity controls. |
| 2026-10-26 | Introduced the MEDIUM recipe with fixed nuisance parameters and support for replanning. |
| 2026-10-26 | Corrected in-view exposure and refitting with complete data; retained the GRB 261010A checkpoint replay. |
| 2026-10-26 | Repaired configuration and policy identity, added MEDIUM/LONG checks, and checked command side effects. |
| 2026-10-26 | Extended the Sun cut to LONG; SHORT kept a warning only. Added Moon flags and measured Sun controls; a close-Moon control was unavailable. |
| 2026-10-27 | Added one-error parameter-bound checks and neighbouring-source diagnostics; corrected the Moon policy. |
| 2026-10-27 | Repaired spacecraft-data and neighbouring-source warnings using native-data examples. |
| 2026-10-27 | Added and repaired the FSSC reachability probe and checked the spacecraft-data repair. |
| 2026-11-03 | Added parallel checkpoint workers and a coordinator. |
| 2026-11-04 | Repaired concurrency issues. |
| 2026-11-04 | Added TS maps for flux-bearing bins and selected cumulative checkpoints; retained two real-data map examples. |
| 2026-11-04 | Added per-event product pages and download bundles. |
| 2026-11-05 UTC | Unified revision labels. Two presentation limitations remained: available photon and spacecraft coverage horizons were not displayed, and an additional test page was absent from the event index. |
| 2026-11-05 UTC | Added product documentation based on saved example outputs. |

The additional-product trigger remains **`TS_g2 ≥ 9` with quality status `PASS`, or a supported coincidence**. Proposed changes to this threshold and its trials calibration are not implemented. The [Position guide](products/position.md) explains the separate map cadence.
