# P3 real-data check (run by the orchestrator, 2026-11-04)

The P3 builder could not lower process priority in its sandbox. Claude ran the builder's prepared script unchanged:
`tsmaps_p3/scripts/launch_real.sh nice10_orchestrator` (nice 10; scratch data root; cached GRB 261010A archive; no
network). Result: `W/RubinLAT_data/test_tmp_phase3/tsmaps_p3/real_checks/nice10_orchestrator/result.json`
(status complete, finished 2026-11-04T22:00:08Z).

| checkpoint | role | TS_g2 | flux or UL (ph cm-2 s-1) | QC | product | map time | peak TS | seed map / direct TS |
|---|---|---|---|---|---|---|---|---|
| 1000 s | bin | 5.658 | flux 7.48e-7 | PASS | POSITION (bin, new under P3) | 106.4 s | 6.157 | 5.8397 / 5.8397 |
| 1000 s | cum | 5.658 | flux 7.48e-7 | PASS | IMAGE | 4.1 s | | |
| 10000 s | cum | 2.893 | UL 6.85e-7 | PASS | POSITION (decade mark, quiet event) | 105.1 s | 3.774 | 3.0980 / 3.0980 |

- Both maps report "no localization", with 0 dropout pixels.
- Measurements equal the round-5 replay (TS_g2 5.658351623002034).
- Fermitools time: gtexpmap dominates the measurement preparation (336 s of 347 s of tool time).
