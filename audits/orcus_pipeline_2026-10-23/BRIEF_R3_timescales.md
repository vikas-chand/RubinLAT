# Brief, R3: likelihood timescales designed to find each class's emission

You work in /Users/salim/Desktop/Projects/RubinLAT. Read these first:
- the spec, notes/orcus_LAT_analysis_spec_r2_2026-10-23.md: its key table (lines 35–50), §1 rows F1–F9 and C2/C4,
  the §3 trial table (the rows starting "| F1 GRB | trigger"), and the closing section "PI rulings after
  revision 2" (R1–R3);
- the PI's words for R3: "for others we need to create timescales in a way that we can solve the purpose of
  finding their emission".

The r2 windows were copied from published searches. Your job is to design windows for **our** detection problem
and to measure how much better or worse they are than the r2 windows. Triplets are out of scope: under R2 they are
reserved for flashes on the GRB prompt-emission scale.

## Per family (F1–F9, plus the generic C2 ladder and the C4 gap scan)

1. **Mechanism.** Which process predicts GeV emission (e.g. CSM interaction with γγ opacity, a jet, nova
   shocks). Give citations only from local text, as file:line. The literature extracts are in
   `/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/txt/<arXiv>.txt`
   (the spec's TXT key); also use FB, FXT and FBM from the key table. If no local source exists, write
   UNSOURCED, give the rule in parametric form only, and add the paper you need to a "papers to fetch" list.
   Never take a number from memory.
2. **Clock zero.** Which physical time anchors the emission (explosion, shock breakout, disruption, optical peak).
   Say how to estimate it from what Orcus gives: t_last_nondet, t_first_det, the peak (mjd, mag, filter), and the
   photometry series. Give its uncertainty, and say how that uncertainty widens or shifts the windows. Some LSST
   sources have no last non-detection (ledger items 5 and 7), so cover that case.
3. **Predicted shape.** Give onset, rise, duration and decay as ranges, with sources.
4. **Window design.** Derive the windows that maximise the expected TS for that shape.
   - **Background-limited regime:** maximise (∫f e dt)² / (∫b e dt).
   - **Few-photon regime:** use the exact Poisson TS, 2[(S+B)ln(1+S/B) − S].
   - Take realistic rates from our own run products:
     - `RubinLAT_data/runs/*_r6_isoedisp/` (SN 2017egm, GRB 090902B, empty field);
     - the first Orcus run, `RubinLAT_data/worktrees/orcus-pipeline/RubinLAT_data/runs/ac79a0dd4ddc427b_sn_800967295_814448978/d13b1107b583_attempt2/rubinlat_report/report.json`.
   - Exposure is strongly modulated below ~1e4 s (survey rocking, SAA). State how you treat that.
   - Then choose the smallest ladder that keeps each shape in the class's range at ≥ 90% of its optimal S/√B. Make
     90% a parameter: it becomes PI decision D44.
5. **Comparison with r2.** For each family, give:
   - the trials;
   - the efficiency on the predicted shapes;
   - the post-trial sensitivity, as the flux needed for 3σ and 5σ.

   Do this for the r2 ladder and for yours. Where the published ladder already serves the purpose (likely F1 and
   F2), say so and keep it.
6. **Validation plan.** Design an injection–recovery test on real LAT data, per family, with the fluxes and the
   number of injections. Do not run Fermitools: a batch is using them now. Claude will run the test.

## Outputs
- `notes/orcus_LAT_timescales_R3_2026-10-24.md`.
  - First line: `VERDICT: DESIGNED n/N families; UNSOURCED k`.
  - Then a summary table: family | mechanism | clock zero | r2 windows | R3 windows | trials r2→R3 | efficiency
    r2→R3 | sources.
  - Then one section per family, each ≤ 200 words, then the "papers to fetch" list and the open PI decisions
    (D44 onward).
- Computations go in `audits/orcus_pipeline_2026-10-23/timescales_R3/`, as scripts plus a JSON sidecar with every
  number in the note. Every computed number in the note must come from that sidecar.

## Rules
- No network. No Fermitools. Do not edit the spec, engine code, the worktree or the ledger. Write only the two
  output paths above.
- Never read or print .env. Never `pkill`. Do not commit.
