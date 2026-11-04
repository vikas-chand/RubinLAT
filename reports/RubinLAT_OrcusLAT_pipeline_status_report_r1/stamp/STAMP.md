# Independent check: RubinLAT_OrcusLAT_pipeline_status_report_r1

**Verdict: FAILED**: 225 claims, 215 PASS, 9 FAIL, 1 UNVERIFIABLE. Checked 2026-10-27T22:10:52Z.

GenAI statement verbatim: 2x in .tex, 2x in PDF text (PASS). The PDF still carries 2 `%%STAMP%%` placeholders to fill.
Live ledger sha256 d6e625317c760b18... unchanged (True). Counts came from a byte copy opened read-only.

## FAIL

- **t-live-nofit**: Contradicted: live Orcus sources were fitted by the earlier single-window pipeline. What is true is that no follow-up (R5) checkpoint has been fitted. Fix: "No follow-up checkpoint has yet been fitted on live data; the earlier single-window pipeline fitted 11 Orcus sources on 2026-10-23/24."
- **t-fssc-watch**: Stale live count: the log has grown since drafting, so "All 11 reachability checks on 2026-10-27" is no longer the day total. Direction is right (every probe failed). Fix: give the time window, e.g. "All 11 checks between 15:57 and 20:58 UTC on 2026-10-27 failed" (as in Live status), or refresh the count at final build.
- **a-gcn**: Contradicted by the live state: the cut tests only the reported radius, and GBM ground/final circles of 1.00 deg pass, so GBM-only events are being followed (3 of 19). The plan says GBM-only is "out of scope", but the code does not enforce that. Fix: "...whose reported localization radius is 1 deg or less; the cut uses the reported radius only, so 3 of the 19 followed GRBs are Fermi-GBM-only events." Science note for the PI: GBM statistical circles omit the several-degree systematic.
- **a-tab-slsn**: Omission makes the table wrong under its own caption, which defines "timescale unsourced" as no published GeV time profile. Only FXT and orphan carry the label, yet R3 counts five UNSOURCED families (F2, F3, F4, F7, F8), as the report itself says in Open items ("Five of eleven..."). Fix: append "; timescale unsourced".
- **a-tab-tde**: Same omission as a-tab-slsn: "timescale unsourced" missing. Fix: append "; timescale unsourced". The class is also held (see a-tab-pending).
- **a-tab-lfbot**: Same omission as a-tab-slsn: "timescale unsourced" missing. Fix: append "; timescale unsourced". The class is also held.
- **a-tab-pending**: Understates the status. The table caption says these are classes "that the pipeline follows", and the footnote calls their clocks only "provisional", but the scheduler holds every TDE, LFBOT and nova event. Fix the footnote: "Held: the scheduler does not schedule this class until its reference clock (block anchor or optical peak) is fixed; stop time and count are the planned values." Also soften the caption.
- **b-audit-p2**: Overstates independence. The sentence sits under "Independent checks", which the report defines as a separate session that did not write the code; this audit is the builder's own end-product audit. Fix: "The event products of the earlier stage passed the build's own end-product audit with zero errors, and a separate live check reproduced the AT 2026nlu summary to every printed digit" (FINDINGS_phase2_live_2026-10-24.md:11-13).
- **d-reg-cause**: Misdescribes the reference analysis: it is not "four PSF event types". It used PSF1-PSF3 below 1 GeV plus one all-event-type component above 1 GeV. Fix: "...a summed likelihood over four components (the PSF1, PSF2 and PSF3 event types below 1 GeV and all event types above 1 GeV)...".

## UNVERIFIABLE

- **a-orcus-content**: The broker count cannot be confirmed offline: the only source is internally inconsistent (8 stated, 7 listed). Either list the eight or say "seven broker streams".

## Method

Live counts were recounted from a copy of the ledger. Report numbers were recomputed from the raw product JSON and CSV files and the verifier outputs, not from summary lines. The ladder and backlog arithmetic, the reach formula, the TS-map offset (Vincenty) and the EBL maxima (raw CSV) were redone independently. Code claims were read against engine/*.py. Copied figures were matched by sha256; generated figures were viewed.
Also noted (PASS with notes in stamp.json): the backlog includes an unlisted IMAGE term (0.53 h); the R5 daemon disables the Orcus detail cache; the supervisor also has an ENV/CONFIG class; the independent checks were several sessions, not one; and the 6.81% SHORT benchmark is a normalization error.

Full per-claim table: `/Users/salim/Desktop/Projects/RubinLAT/reports/RubinLAT_OrcusLAT_pipeline_status_report_r1/stamp/stamp.json`.
