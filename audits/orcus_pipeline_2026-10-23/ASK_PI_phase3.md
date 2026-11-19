# ASK_PI phase3 — local receipt, 2026-10-25

Classification: PARTIALLY ANSWERED. Current action: implement the complete v2
brief offline, retaining its DESIGN defaults and unresolved holds. No external
message was sent and no approval is required to finish this authorized build.
The governing date is 2026-10-25.

## Sources searched

- `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/BRIEF_phase3_followup.md`
  (v2), the supplied reviews and fixture README.
- `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_analysis_spec_r2_2026-10-23.md`
  and `orcus_LAT_timescales_R3_2026-10-24.md`.
- Local `skills/ASK_PI.md` and the phase-2 audit records.
- `/Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/rubinlat-pi-rulings.md:77–84`.

The dated memory says “D52–D56 were accepted at the spec defaults on
2026-10-25” and “Approved: GRB T0 comes from the instrument trigger notice”.
These are ANSWERED. Spec:1007–1016 confirms the rulings. V2's explicit scope
overrides earlier review suggestions, including a 1 h retry cap and a blanket
365 d default. No later ruling in the searched record resolves the remainders
below. Silence is not interpreted as approval.

## Four DESIGN remainders required by v2

| Remainder | Evidence quote | Proposal/action | Falsifier or decision that changes it |
|---|---|---|---|
| Exact decade marks | Brief:179: “1e4, 1e5 and 864000 s, then 1e7 and 1e8 s” | Retain these marks. D56 itself is settled; only this numerical convention is DESIGN. | A dated PI choice of another mark, especially 1e6 s. |
| Conflict tolerance and fallback precision | Brief:282–290: “fallback gets 0.5 s”; “If \|T0 − dateobs\| > 1 s” | Retain 0.5 s and >1 s. Transport failures stay pending; no timing claim is inferred from failure. | Verified stream quantization or a dated tolerance ruling inconsistent with those values. |
| Admission defaults | Brief:312: “Each hold is a config value whose default is \"hold\".” | Keep holds for unmapped stream/class and NO_BRACKET. Offer the measured conditional costs in REPORT_phase3 before choosing an alternative. | Explicit policy assignment for one or more groups; absent raw photometry must not be mistaken for a measured optical bracket. |
| Duration recipe and validation stamps | Brief:163–164: “every SHORT window longer than 1300 s” and “every LONG window” | Retain duration-based recipes and NOT_VALIDATED stamps. No field-source/model change was made. | Passing duration/field-source and LONG reproduction validation with an adopted scope. |

## Remaining clock/evidence questions

**CHIME — UNANSWERED.** Fixture README:47–49 says the content also carries
`trigger_time_inf_freq` and “Which of the two is T0, and whether FRBs are
followed at all, is a PI decision.” Proposal: keep CHIME held. If admitted,
specify one clock and a supported policy horizon together. A dated ruling is
the falsifier; no physical timing choice is defensible from a key name alone.

**TDE — UNANSWERED D50.** R3:124: “130-day block anchor is not specified in
table”. Proposal: retain the listed 11232000 s value with a hard D50 hold.
Smallest remainder: the block's zero relative to the available source clock.
A verified/adopted anchor transformation would release this hold.

**IIn — PARTIALLY ANSWERED.** Brief:95 specifies “31536000 from T0 = t_fd”;
spec:233 says “t_peak − 30 d, or t_fd if there is no peak”. Apply t_fd in this
phase, as directed. Remaining question concerns a later supported peak-relative
implementation, not a change to this authorized build. A dated override plus
the required peak evidence would falsify the current phase-specific choice.

**LFBOT/nova — UNANSWERED input contract.** Brief:97–98 says they “need t_peak
or labels the engine does not have” and “are not schedulable”. Retain descriptive
808 d / peak+35 d values with holds. The smallest remainder is an accepted
clock/label source; supplying it does not itself authorize a new physical-clock
estimator.

**SVOM — UNVERIFIED evidence, not a PI science choice.** Supplied examples
contain the `svom.voevent.eclairs` list notice but no content. Guarded standard
WhereWhen/ISOTime or explicit JSON trigger_time parsing is implemented; its
actual SVOM mapping is unvalidated. Proposal: require a single offline content
receipt before claiming validation. The falsifier is a real notice showing a
different trigger field or a creation/observation time in the assumed field.
No request to use the network was made.

**R3 — ANSWERED scope deferral.** Brief:54–56 excludes the R3 class windows;
R3:17 says “r2 remains the operational baseline until injection validation”.
Retain this as an Objection only. D53 cumulative and per-bin storage is complete;
do not ask the PI to approve it again.

## Evidence and handoff

The 320 passing tests, fixture-clock assertions, immutable-input checks, cached
PARTIAL replay and dry-run costs are linked from `REPORT_phase3.md`. This receipt
is also copied under the final replay scratch root's `askpi/ASKPI_phase3.md`,
following the local ASK_PI skill. A future ruling should be dated and recorded
verbatim with its executable regression case before changing policy.

## Round 2 — updated scope rulings

The spec's final block, “PI rulings on R5 scope (2026-10-25, ask-pi,
second round),” now explicitly says “CHIME FRBs: no R5 follow-up for now,”
“Unclassified Orcus sources: held until Orcus gives a class,” and holds
NO_BRACKET optical sources and IceCube/AMON. These admission defaults are
ANSWERED; the earlier receipt's open status is superseded. CHIME clock choice
is deferred with that class, not a blocker for this build.

The round-2 brief labels full-window acquisition DESIGN and removes the
covered-data reuse requirement. This instruction is implemented without seeking
another approval. Exact decade marks, clock tolerance/fallback precision,
recipe validation, D50, peak-based class clocks, and the missing SVOM content
receipt remain as described above. R3 class windows remain outside this phase.

## Round-2 verification receipt

The current evidence supersedes the historical round-1 counts above:
397 tests pass; the real Fermitools replay covers 17 GRB checkpoints and
27 synthetic CCSN checkpoints. The 73 completed fits include earlier GRB
reruns and the two deliberate changed-FT2 refits. The live ledger and protected
science files retain their baseline hashes. See the Round 2 section of
`REPORT_phase3.md` and `phase3_round2_artifact_validation.json`.

**Native FINAL coverage remains unverified.** The supplied GRB archive ends
at one day. Three FINAL promotions, including a threshold inside a spacecraft
gap, were demonstrated using a disclosed mock extension of the later coverage.
A longer same-region archive is needed for native three-day evidence.

**LONG recipe validation remains open.** All eight real LONG cumulative fits
failed the existing quality checks. Recorded diagnostics include nuisance
parameters at bounds in six fits and invalid parameter errors in four, with
overlap between those groups. They are labelled diagnostics and
excluded from plotted measurements. The protected likelihood conventions and
profiles were not changed. All 32 SHORT fits in the SN replay passed QC.
