# Changelog

Dates identify the recorded milestone, brief/ruling or audit interval, not a tagged release. The M1 dates are handoff bounds; no completion date or pass is inferred.

| Date | Stage | Change | Evidence |
|---|---|---|---|
| 2026-07-17 | M0 | Design v8 passed audit run 8. | [Audit](audits/M0_design/run8/codex_findings.md) |
| by 2026-10-03 | M1a | Contracts/substrate had three audits; the handoff records no pass. | [Audit](notes/HANDOFF_2026-10-03.md) |
| by 2026-10-03 | M1b | Archival engine had four audit rounds with disclosed limits. | [Audit](audits/M1b_engine/run4/KNOWN_LIMITS.md) |
| 2026-10-23 | Phase 0 | Corrected isotropic energy-dispersion placement; SN gate remained FAIL. | [Audit](docs/_static/evidence/REPORT_phase0.md) |
| 2026-10-23 | Phase 1 | Added Orcus ingestion, ledger, supervisor and bounded autofix. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase1.md) |
| 2026-10-24 | Phase 2 | Added local product packages and the stored event demonstrations. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase2.md) |
| 2026-10-25 | Phase 3 / round 1 | Added R5 checkpoint follow-up and precise trigger clocks. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#evidence-and-scope) |
| 2026-10-25 | Round 2 | Redesigned acquisition and completed a real-fit replay. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-2) |
| 2026-10-25–26 | Round 3 | Added lifecycle, deletion, recovery and disk-safety controls. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-3) |
| 2026-10-26 | Round 4 | Introduced the frozen-nuisance MEDIUM recipe and replanning. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-4) |
| 2026-10-26 | Round 5 | Corrected in-view exposure and FINAL refits; retained the C5 replay. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-5) |
| 2026-10-26 | Round 6 | Repaired configuration and policy identity; added MEDIUM/LONG checks. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-6) |
| 2026-10-26 | Round 7 | Fixed round-6 findings and checked command footprints. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-7) |
| 2026-10-26 | Round 8 | Extended the Sun cut to LONG; SHORT remained flag-only. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-8) |
| 2026-10-26 | Round 9 | Measured Sun controls and added Moon flags; close-Moon control unavailable. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-9) |
| 2026-10-27 | Round 10 | Added one-error bound QC and neighbour diagnostics; corrected Moon policy. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-10) |
| 2026-10-27 | Round 11 | Repaired FT2 and neighbour-warning issues with native-data evidence. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-11) |
| 2026-10-27 | Round 12 | Added an FSSC reachability probe and verified the FT2 repair. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-12) |
| 2026-10-27 | Round 13 | Repaired the probe and superseded the earlier commit plan. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-13) |
| 2026-11-03 | P1 | Added parallel checkpoint workers and a coordinator. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#parallel-round-p1) |
| 2026-11-04 | P2 | Fixed independently verified concurrency findings. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#parallel-round-p2-2026-11-04) |
| 2026-11-04 | P3 | Added per-flux-bin and cumulative checkpoint TS maps; retained two real maps. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-p3-ts-maps) |
| 2026-11-04 | P4 | Added XRT-style event pages and download bundles. | [Audit](audits/orcus_pipeline_2026-10-23/REPORT_phase3.md#round-p4-xrt-style-pages) |
| 2026-11-05 UTC | P4b | Unified revision labels; two inherited presentation findings remain. | [Audit](docs/_static/source/RubinLAT_data/test_tmp_phase3/p4b_verify/VERIFY_P4b.md) |
| 2026-11-05 UTC | D1 | Built product documentation from the frozen P4b export; independent statement review pending. | [Audit](docs/BUILD_REPORT.md) |

Round 14 (EBL labels and fine energy bins), V-P4b-01 and V-P4b-02 are not yet built. Trigger changes and PS maps remain under PI consideration.
