# Phase 2: Claude's live checks and findings (2026-10-24, ~23:40 UTC)

## The live checks codex requested (REPORT_phase2.md "Commands for Claude's live check")
- **Coincidences, AT 2026nlu (ZTF26aayhboi) and AT 2026kyv (ZTF26aaujcck).** Both returned status complete with 0
  matches. The query paged through 3 pages of /api/gcn_event (Orcus holds 282 GCN events, 2026-08-29 to
  2026-10-24).
  - No GCN dateobs fell inside either optical bracket: AT 2026nlu MJD 61163.4954–61163.5004 (about 7 min);
    AT 2026kyv MJD 61147.4617–61148.4393.
  - So the localization-membership step (/api/sources with localization*) was **not exercised live**. It needs an
    event with a GCN inside its bracket.
- **On-demand build, AT2026nlu_check (summary, image).** Wall time 302.7 s. It reproduces the pipeline product to
  every printed digit: TS_g2 3.510598, F 2.435095e-9, UL95 profile 6.090312e-9, Bayesian 6.715275e-9, fit QC
  PASS.

## Findings for phase 3 (protected files: they need PI approval, not autofix)
1. **GCN T0 is rounded.** `orcus.gcn_target` (engine/orcus.py) takes T0 from Orcus `dateobs`, which is whole
   seconds.
   - GRB 261024A: Orcus `2026-10-24T16:23:01`; GBM trigger `814551785.78892` = 16:23:00.79 (GCN 46019), so the
     error is 0.21 s. It is up to 0.5 s in general.
   - This is harmless for windows ≥ 100 s, but not for the prompt-scale FLASH/triplet search (R2) or 10-s windows.
   - Fix: take T0 from the instrument's trigger notice (the alias FERMI#bn… gives the trigger MET).
2. **Localization choice.** `gcn_target` picks the smallest-radius circle. For GRB 261024A that is the GBM
   ground circle 320.33_61.81_1.41.
   - The later GBM Final position (317.02, 63.10, 1.57°) is 1.8° away. Statistical radii are not comparable
     across notice types, and GBM is systematics-dominated (2FLGC, TXT/1906.11403:576-578).
   - Fix: rank by notice type (Final > Ground > Flight) or use the HEALPix map with its systematic.
3. **The direct dateobs lookup misses.** `/api/gcn_event/2026-10-24T16:23:00` returned 404, because the exact
   rounded string is required. List and match within ±1 s instead.
