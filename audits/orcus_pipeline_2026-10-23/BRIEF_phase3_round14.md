# Brief, phase 3 round 14: EBL labels and fine energy bins (PI rulings 2026-10-27)

Same worktree and rules as rounds 1–13:
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.
- **Starting point.** Round 13 is complete ("Round 13" section of `REPORT_phase3.md`; its snapshot is
  `phase3_round13_worktree.tar.gz` in the audit folder). Build on it.
- **Who does what.** Codex is out of quota until 2026-11-02. By PI ruling, a Claude agent builds this round and a separate
  Claude agent verifies it.
- **Inputs:**
  - the EBL study: `W/RubinLAT_data/test_tmp_phase3/ebl_study/EBL_STUDY.md`, with `outputs/` and `figures/`;
  - its verification: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/codex_phase3_ebl_verify/`,
    especially `outputs/flux_inventory.md`, which lists every surface that reports a flux.
- **Isolation:**
  - scratch root and no network;
  - no commits, no staging and no `git add` of any kind (the suite's disposable toy-repository commits are fine);
  - never point `RUBINLAT_DATA` at the live root for builds or tests, and write nothing under the live root.
- **Ledger.** The live sha must stay `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`.
- **Fermitools:** one process at a time, under the live `fermitools.lock`, in activated threeML, on scratch copies only.
- **Protected files.** The nine protected science files stay unchanged (`pipeline_stages.py`, `product_likelihood.py`,
  `product_science.py`, `prep.py`, `rubinlat_search.py`, `profiles.py` and the three `regress_*.py`). Where a ruling
  touches their behaviour, implement it in the R4/R5 layer and say how.
- **Evidence:**
  - do not modify earlier evidence or earlier report text;
  - put output under `round14_replay/`;
  - finish code changes before any real fit, and run every fit under the final source.
- **Probe.** Claude runs `python -m engine.rubinlat_orcus fssc-probe` every 30 minutes; keep that CLI and its exit codes
  unchanged.

## PI rulings (2026-10-27)
| id | ruling | what must hold after this round |
|---|---|---|
| P8 | EBL: label now, convert later | Every flux and upper limit, photon and energy, on every surface in `flux_inventory.md` is marked "observed, not EBL-corrected". Covers pages, PDFs, CSV/JSON, records and the Orcus annotation payload file. Fits and numbers are unchanged. Details below. |
| P9 | Fine energy bins on Spectrum pages | Spectrum products overlay fine-energy-bin flux points on the broadband model. Details below. When Spectrum products are built (decade marks or when flagged) does not change. |

### P8 details
- **The label.** Use the exact text "observed, not EBL-corrected". In machine-readable outputs, use a field that says the
  same: for example `ebl_corrected: false` with the label text. Put it once per table or record where that is clearer
  than once per number.
- **Redshift.** When the event has an Orcus redshift, show it with its `redshift_origin`.
- **High-redshift notice.** When z ≥ 0.8, add this notice beside the energy flux:
  > "At this redshift the energy flux is biased high by EBL absorption; an EBL-corrected value is pending (PI ruling
  > 2026-10-27)."

  Do not compute the corrected value in this round.
- **Identity.** The label is presentation. It must not change any fit, number, science identity or digest, and it must
  not cause reruns.
  - Prove it on your own fresh copy of the live root: the 1292 waiting checkpoints get zero reruns, zero invalidations
    and zero plan changes. Give counts by recipe.
  - If you conclude the label has to enter a digest, stop and explain why instead of doing it.

### P9 details
- **Current state.** First record what the current Spectrum product draws and fits: its bands, its points, its files,
  and where in the code (`product_science.py` is protected).
- **Bins.**
  - 4 per decade across 0.1–100 GeV.
  - Merge adjacent bins, starting from the high-energy end, until each holds at least 3 predicted target counts from
    the broadband fit.
- **Each bin is a likelihood fit:**
  - the background is frozen as the recipe freezes it;
  - the target index is fixed at the window's broadband fitted value;
  - where TS < 4, use a 95% upper limit by the recipe's own upper-limit method.
- **Display.**
  - E²dN/dE points with energy-range bars, over the broadband model.
  - The P8 label applies.
  - Add a table of the bins (range, TS, value or limit, predicted counts) and downloadable files.
- **Records.** The bin results go into the Spectrum record and through the identity and digest paths, like the existing
  bands.
  - Existing Spectrum records are not rewritten.
  - New Spectrum builds pick up the bins.
  - Show what happens to the live checkpoints, as for P8.
- **Real-data check.**
  - Build the Spectrum product with fine bins for the GRB 090902B SHORT regression window and for the 2,000,000 s MEDIUM
    window at MG1 J123931+0443, the two windows used in the EBL study.
  - Compare your bins with `ebl_study/outputs/*_spectrum_points.json`, and explain any difference.
  - Give fit counts and wall time.

## Tests
- All existing tests pass. Run `engine/tests code/tests` together, with `RUBINLAT_FGL` unset once and set three times.
- New tests are named after P8 and P9. They must fail on the round-13 snapshot and pass after.

## Report
- Append a "Round 14" section to `audits/orcus_pipeline_2026-10-23/REPORT_phase3.md` with:
  - a status table for P8 and P9 (id, status, test, file:line);
  - the P9 current-state description and the real-data comparison;
  - the live-checkpoint counts;
  - one line saying a Claude agent built this round under the codex-quota ruling.
- In the open list:
  - add "EBL-corrected energy flux for z ≥ 0.8 (pending; Domínguez 2011 default, Gilmore 2012 cross-check)";
  - add "4FGL spectra as observed spectra: not verified from local material".
- Replace the report's first line with:
  `VERDICT: BUILT|PARTIAL; tests N passed / M failed (RUBINLAT_FGL unset) and N' / M' (set, worst of 3); round-14 items done D of 2; real fits K; live ledger sha unchanged: yes|no`.
