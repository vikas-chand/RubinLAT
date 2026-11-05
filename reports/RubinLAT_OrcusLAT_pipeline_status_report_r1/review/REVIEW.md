# Independent review: RubinLAT_OrcusLAT_pipeline_status_report_r1.pdf

Reviewer: independent agent (did not write the report). Date: 2026-10-27.
Scope: all 14 PDF pages rendered at 150 dpi (zoomed crops at 250–300 dpi) into
`/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/report_r1/review/pages/`.
I compared the source `.tex`, the claims JSON and the pipeline code. I did not edit the report.

Page numbers below are PDF pages (1–14). The title page has no number, so the printed number is the PDF page minus 1.

## Verdict

The workflow diagrams match the code on every rule the brief listed. The figures for the live status and the GRB replay are correct. The LaTeX log is clean.
The report is **not releasable as it stands**, for two reasons:

- The literal placeholder `%%STAMP%%` is printed twice.
- Several statements are stale or contradict each other: the per-event cost, the cycle time budget, the two meanings of "LONG", and the count of classes with no published GeV time profile.

Some internal process language and pipeline-diagnostic jargon also remain.

## What I verified as correct (against the code)

| Rule in report | Code evidence |
|---|---|
| Checkpoint ladder; 27/28/30/31/38/40/43 counts per class (Table 1, Fig. 2) | `engine/r5_policy.py:17-27` (CLASS_TABLE stop times), `:30-38` (ladder); recount reproduces every row |
| SHORT ≤1e5 s, MEDIUM 1e5 s–30 d, LONG >30 d | `engine/r5_policy.py:101-103` |
| MEDIUM freezes all nuisances (gal/iso norms 1, no free 4FGL sources) | `engine/r5_policy.py:111-113` |
| LONG: diffuse norms free, 4FGL norms within 3° free; 15° ROI, zenith 100°, 200×200×0.05°, 24 bins | `engine/profiles.py:52-66` |
| SHORT: 12° ROI, zenith 105°, diffuse fixed at 1, no field sources | `engine/profiles.py:20-38` |
| Free-index refit only for MEDIUM/LONG at TS≥10; Γ=2 result kept | `engine/profiles.py:65`; `engine/r5_recipes.py:133-153` |
| Zero in-view livetime → "not in LAT view", no fit, no UL | `engine/r5_data.py:377`; `engine/r5_runner.py:254-257`; `engine/r5_render.py:117` |
| In view = DATA_QUAL>0, LAT_CONFIG==1, target within 65° of the LAT axis | `engine/r5_data.py:357` |
| Sun cut 25° on MEDIUM/LONG only; SHORT flag only; Sun-excluded → no UL | `engine/r5_policy.py:15,107-108,167-168`; `engine/r5_recipes.py:47-49`; `engine/r5_data.py:367-377` |
| Moon flag 15°, no cut | `engine/r5_policy.py:15`; `engine/r5_runner.py:241-243` (flag only; no Moon term in the time filter at `r5_recipes.py:46-49`) |
| At-limit QC: 1σ or 0.1%; missing/non-finite error fails; target norm at its lower bound is exempt | `engine/r5_qc.py:6-29`; `engine/r5_policy.py:109` |
| Neighbour check: 5° radius, 1° aperture, >1 GeV, 3σ, MEDIUM/LONG only | `engine/r5_policy.py:109-110` |
| Due at T0+t_k+12 h | `engine/r5_state.py:221`; `engine/rubinlat_run.py:37` |
| Waiting for data: 900 s doubling, capped at 6 h | `engine/r5_runner.py:161` (`min(21600,900*2**min(waits,5))`) |
| Deep products at TS≥9 with QC pass or a coincidence, then 1e4, 1e5, 8.64e5, 1e7, 1e8 s and the stop time | `engine/r5_policy.py:13,179-185` |
| FINAL needs the window end +72 h and a fresh query | `engine/r5_maturity.py:2-14` |
| Light curve: flux point if TS≥4, else UL; QC failures not plotted | `engine/r5_render.py:93-96` |
| FSSC ≥30 s apart, ≤60 per hour; HTTPS from fermi.gsfc.nasa.gov only | `engine/fssc_rate.py:21-22`; `engine/r5_data.py:37-40` |
| Fig. 9 right: bin SHORT/MEDIUM/LONG = 1279/11/2, cum = 895/386/11; 48 ACTIVE, 264 held | read-only copy of the ledger (sha256 d6e62531…d28d2c8 before and after; the live file was never opened): `r5_items` waiting_data plans |
| Fig. 9 left counts | `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/live_schedule_2026-10-26/summary.json` keys `ledger.active_by_class`, `ledger.held` |
| §1.2 luminosities 6.5e40 / 2.4e43 / 1.3e45 erg/s | re-derived: `scratchpad/report_r1/review/scripts/lum_check.py` → 6.5e40, 2.42e43, 1.33e45 |
| Backlog 109.2 h | `.../live_schedule_2026-10-26/schedule_stdout.txt` key `backlog_lane_hours` 109.21473; cost_model SHORT 117.997, MEDIUM 328.113, LONG 345.086, IMAGE 1.470 |
| LaTeX build | log `RubinLAT_OrcusLAT_pipeline_status_report_r1.log:1692` "14 pages". No Overfull or Underfull boxes, no undefined references, no `??` in the PDF text |

## Issues, most severe first

### HIGH

**H1 — Placeholder printed (p1 Status box; p14 Provenance).** "Independent check: `%%STAMP%%`" appears literally (tex lines 82-84 and 578-580).
*Fix:* insert the real stamp, or remove the line, before anyone sees the PDF. If a post-processing step is meant to fill it in, the PDF on disk has not been through that step.

### MEDIUM

**M1 — Stale per-event cost (p5, §2.2, tex 239).** The report says: "54 fits, or 1.8 h … at 119.76 s per short window; … about 13 new events per day."
The report's own Fig. 2 shows that 8 of the 27 cumulative GRB/FXT windows (2e5 to 8.64e5 s) are MEDIUM, not SHORT. I recomputed with the measured cost model used in §5 (`schedule_stdout.txt` cost_model): 46 SHORT fits + 8 MEDIUM fits + 27 images = **2.248 h per event, 10.68 events per day**. Script: `scratchpad/report_r1/review/scripts/grb_cost.py`.
The claims JSON gives the source as `notes/orcus_LAT_analysis_spec_r2_2026-10-23.md:986-989`, which was written before MEDIUM existed. The report also quotes two different SHORT costs: 119.76 s (§2.2) and 117.997 s (§5).
*Fix:* use the §5 cost model and write about 2.2 h and about 11 events per day.

**M2 — Cycle time budget misstated (p3, §2.1, tex 186).** The report says "time budget of 1800 s per cycle".
In the code, the poll deadline and the claim deadline are both `min(interval, max_cycle_seconds)` (`engine/r5_daemon.py:295,308`). The defaults are interval 600 and max 1800 (`engine/rubinlat_orcus.py:35,38`), so the effective budget at defaults is 600 s.
*Fix:* "one cycle every 600 s; each cycle stops polling and fitting after at most 600 s (cap 1800 s)."

**M3 — Missing "carry" rule (p5 §2.2 "Each checkpoint fits two windows"; p6 Fig. 3).** Suppose the new bin has no in-view livetime, and the checkpoint is not a decade mark, the stop time or a trigger checkpoint. Then the cumulative window is **not refit**: its result is carried forward from the last checkpoint that has one (`engine/r5_runner.py:221-235`; render label "carried from …" at `engine/r5_render.py:117`). Fig. 3 has no branch for this.
*Fix:* add one sentence, plus a branch from "Not in LAT view (new bin)" to "cumulative result carried forward; refit at decade marks, stop time, trigger".

**M4 — Fig. 3 colour key contradicts the caption (p6).** The caption says red boxes "end the window without a fit". But "Waiting for data" is red, and it retries rather than ending the window. The caption also says green boxes "start or close the record", but "Deep products" is green and does neither.
*Fix:* recolour those two boxes, or reword the caption.

**M5 — The repair agent's merge policy is not disclosed (p3 §2.1, p4 Fig. 1, p7 Table 3).** The report says only that the agent works on an isolated copy of the code.
In the code, `engine/pipeline_config.py:9` sets `AUTO_APPROVE = True`. Per `engine/autofix.py:300-316`, a patch that passes the engine unit suite and a cached-data smoke check is merged with no human approval. The daemon then restarts on the changed code (Table 3, "restart when the executed code changes").
An outside scientist will want to know whether AI-written changes reach the live pipeline unreviewed.
*Fix:* state the merge policy explicitly, and say whether it will stay on for live running.

**M6 — "Five of eleven class families" contradicts Table 1 (p13 §6 vs p3 Table 1).** Table 1 lists 9 classes and marks only FXT and afterglow as "timescale unsourced".
The source note `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_timescales_R3_2026-10-24.md:1` gives "DESIGNED 6/11 families; UNSOURCED 5". The 11 are the 9 physical families plus two generic designs, C2 and C4 (lines 15-16). The unsourced five are FXT, afterglow/orphan, SLSN, TDE and LFBOT (lines 6-12, "PARAMETRIC ONLY").
*Fix:* tag the SLSN, TDE and LFBOT rows "timescale unsourced". Rewrite §6 as "five of the nine classes in Table 1 (FXT, afterglow, SLSN, TDE, LFBOT)".

**M7 — "LONG" has two meanings (p5 tex 251; p9 tex 463; p13 tex 550).** §2.2 says MEDIUM came after 8 cumulative fits of 2–10 d failed. §4.3 calls the same fits "all 8 real LONG cumulative fits", and §6 says the LONG recipe "failed quality control on all 8 real long fits".
Under Table 2, windows of 2–10 d are MEDIUM. Readers will think windows longer than 30 d were tested.
*Fix:* "8 fits of 2–10 d run with the free-nuisance settings that are now the LONG recipe".

**M8 — The validation scope in the Status box has a gap (p1, tex 105-106).** "Only short windows up to 1300 s are validated. The recipes for windows longer than 10^5 s are not yet validated." This says nothing about SHORT windows between 1300 s and 10^5 s, which the code marks NOT_VALIDATED (`engine/r5_policy.py:116-119`). Most of the live backlog falls in that range: all 10^4 s and 10^5 s bins.
*Fix:* "Only windows up to 1300 s are validated; SHORT windows from 1300 s to 10^5 s and all MEDIUM and LONG windows are not."

**M9 — Internal process jargon (p7 §3.1; p13 §6; p12–13 §5).** Examples:
- "follow-up build stages 2 to 12", "the thirteenth stage"
- "a fresh clone of the code with the planned commit set"
- "Every blocking finding was fixed in the next stage"
- "The event products of the earlier stage passed an independent audit"
- "Commit the follow-up code after review; the last build stage awaits its separate check"
- "explicit approval" (approval by whom?)

These are internal development rounds under a new name, and an outside reader cannot interpret them.
*Fix:* describe outcomes instead. For example: "developed in 13 increments; a separate AI verifier re-derived key numbers for increments 2–12; the latest is awaiting the same check; the code is not yet merged into the main repository; the first live cycle starts after the PI's approval."

**M10 — Fig. 4(a) jargon and unclear markers (p9).**
- The in-panel text "Dropout refits: 499" and "Seed map - direct TS = -1.25; validation pending" is pipeline-diagnostic language.
- An orange × at the peak is not explained in the caption. It overlaps the white cross (the optical position), which is hard to see.
- Isolated dark pixels (TS≈0) remain inside smooth regions. Read next to "dropout refits", they look like artifacts.

*Fix:* explain in the caption that 499 pixels with failed fits were refit, say what the orange × is, and comment on the remaining dark pixels. Draw the cross on top with a contrasting edge, or crop the annotation.

**M11 — Fig. 7 legibility and caption (p11).**
- Source labels and "Sun direction" are about 4 pt at page size.
- "MG1 J123931+0443" crosses the 5° circle.
- The Sun arrows are tiny; the middle panel shows only a caret.
- The right (stack) panel has no Sun arrow, yet the caption says arrows give the Sun direction at each window midpoint.
- A strong negative residual near the north edge (about +13° north offset) appears in all three panels and is not discussed. A likely candidate is 4FGL J1224.9+2122 (4C +21.35): local `gll_psc_v35.fit` gives Dec 21.3814 vs the test position at Dec 8.5, the brightest catalog source in that direction.

*Fix:* enlarge the labels, say "left and middle panels" for the arrows, and add a sentence on the negative residual.

**M12 — Fig. 8 legibility and naming (p12).**
- The in-panel text ("Γ_PL = 1.899", "N_{>10 GeV, 1°} = 6") and the legends are about 5 pt at page size.
- The middle panel title reads "MEDIUM: field target", while the caption says MG1 J123931+0443.
- N_{>10 GeV, 1°} is never defined.

*Fix:* name the source in the panel title, define N in the caption, and enlarge the fonts.

### LOW

- **L1 (p10 §4.5):** The target "4FGL J1239.5+0443" is the same source as "MG1 J123931+0443", which is used everywhere else (local `gll_psc_v35.fit` row 3348, ASSOC1 = MG1 J123931+0443). Write "4FGL J1239.5+0443 (MG1 J123931+0443)" at first use.
- **L2 (p8 Tables 4 and 5):** SN 2017egm shows Γ=2.99±0.39 (Table 4) and Γ=3.00±0.38 (Table 5), both with TS 32.19. Per the claims JSON, these come from the regression run (`audits/orcus_pipeline_2026-10-23/REPORT_phase0.md:116-118`) and the product SUMMARY.json. Explain that these are two runs, or harmonise the values.
- **L3 (p9 Fig. 4c/d):** "Time from reference [days]" never defines the reference. Upper limits are red arrows here but blue triangles in Fig. 5. Panels (c) and (d) have different axes boxes. The panel letters are centred rather than upper-left (style guide §9a).
- **L4 (p5 Fig. 2):** Each dotted reference line runs through its own label ("1 d", "10 d", "30 d", "1 yr") and through the step labels "10^6 s" and "10^7 s". The labels also collide with the top-axis ticks. Large white gaps sit above Fig. 2 and between its caption and Table 2.
- **L5 (p6 Fig. 3):** The yes/no/always labels touch the vertical arrow shafts.
- **L6 (p4 Fig. 1):** "The four upper boxes run in every daemon cycle", but the first box is the Orcus input, and fetching happens only for due checkpoints. "Hold if class unknown" leaves out the other hold reasons shown in Fig. 9 (no bracket, conflicting T0, missing T0).
- **L7 (p12 Fig. 9):** "Unmapped GCN stream" (110) is not explained in the caption. The figure prints "1,279" while the text prints "1279".
- **L8 (p10 Fig. 5):** Points sit at the bin end with no horizontal extent. The upper limit at t_k=7000 s therefore sits on the edge of the grey "not in view" band. The y-label "100GeV" is missing a thin space.
- **L9 (p2 §1.2):** The quote from Eric Burns (June 2026) is private correspondence. Confirm that he agrees to be quoted, and mark it "priv. comm.".
- **L10 (p2 §1.2):** "The LAT reaches a luminosity of …": the flux of 1e-8 is not tied to any exposure or sensitivity. Rephrase as "corresponds to", or state the exposure. The numbers themselves are correct.
- **L11 (p3 Table 1):** "A design review assigned" does not say whose review. Stop times mix units: 10^6 s in one row, days elsewhere.
- **L12 (p2 §1.3 vs Table 1):** The text says "GBM-only localizations do not meet this cut", yet GBM is listed as a GRB trigger (`engine/r5_policy.py:78`). Clarify that GBM triggers qualify only with a ≤1° position from another instrument.
- **L13:** Define once, or replace: "single Fermitools lane", "daemon", "data horizon" (Fig. 1), "gate(s)", "thin connector", "checkpoint ladder".
- **L14 (layout):** p13 is two-thirds empty because of `\clearpage` before the Provenance section, and p14 is one-third used. Optionally drop the `\clearpage` to save a page.

## Jargon and private-detail scan

The PDF text has **no** matches for: codex, round N, brief, ruling, worktree, ledger, sha, finding ids (R12V-1, P7 style), local file paths, `.env`.
"Token" appears only in the generic sense "read-only / write-rights Orcus token", which is acceptable.

Remaining items to fix:
- `%%STAMP%%`
- "follow-up build stage(s)", "thirteenth stage", "planned commit set", "fresh clone", "blocking finding", "the last build stage awaits its separate check", "Commit the follow-up code"
- "explicit approval" (by whom?)
- "Dropout refits: 499", "Seed map - direct TS … validation pending" (Fig. 4a)
- "design review"
- "unmapped GCN stream"
- "single Fermitools lane", "daemon", "data horizon", "gate", "thin connector"

The claims JSON (not part of the PDF) cites private paths, for example `~/.claude/projects/.../memory/*.md`, `BRIEF_phase3_round12.md` and `codex_phase3_round9_verify`. Do not send it to collaborators.
