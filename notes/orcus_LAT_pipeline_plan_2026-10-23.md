# Orcus → Fermi-LAT pipeline: plan (2026-10-23)

## 1. Goal
Every alert that reaches Orcus gets a Fermi-LAT search on several timescales, plus the photon-triplet
search. Results go into one table. An agent writes a report on each interesting event. The PI asked for this
on 2026-10-23: *"we want alerts coming there to be analyzed for emission in LAT"*, *"for various timescales and
also you know triplet analysis etc"*.

The pipeline repairs itself. A stage that raises an exception hands it to an AI agent, which fixes the code,
writes a report and sends the fix for approval. PI: *"when exception occur it should go to AI Agent to fix it
and write a report and send to approval and patch the bug"*.

## 2. Triggers: Orcus (https://orcusgate.org, SkyPortal v1.4.0)
- **Access:** the API token `RubinLAT-read` has no write permissions. It is stored in `RubinLAT/.env` as
  `ORCUS_TOKEN` (mode 600, git-ignored), sent in the header `Authorization: token …`, and never printed.
- **Sources:** start with the Superphot ZTF group, which is Ashley Villar's Superphot+ stream (152 sources on
  2026-10-23). The Sitewide group (22.7k, mostly TNS) joins later, behind the cheap tier (§8).
- **GCN events** with an error radius ≤ 1° (Swift, Einstein Probe WXT, …). GBM-only localizations are out of
  scope for now.
- **Fields per source:** RA, Dec, first detection, last non-detection before it, redshift and classifications.
  A ledger records which (alert, window) pairs have run.

## 3. Timescales (phase 2)
The windows are fixed before any data are looked at:
- The **gap** from the last non-detection to the first detection, where a GRB-like burst would sit. Both the
  likelihood and the triplet search run here.
- **1, 3, 10, 30, 100 and 300 days** after the first detection.
- **Class windows** taken from the literature, for example the SLSN transparency windows of Crnogorčević et
  al. 2026.

Every window is a trial. The trials are counted, and significance is reported after correcting for them.
Eric (2026-06-29): *"penalty trials are enormous, so targeted searches may be interesting"*.

## 4. Triplet search (phase 2)
Today the search counts photons within 1° in 100 s sub-windows over ±3 d, and it has no false-alarm
calibration (`rubinlat_search.py:500-526`). The new version runs over the whole gap with an energy-dependent
radius. Its false-alarm rate is calibrated on the same position at off-source times before any flag counts.

## 5. Self-healing supervisor
Every stage runs inside try/except: connector, fetch, prep, likelihood, triplet search and report. A failure is
sorted before anything else happens.
- **Infrastructure:** LAT data not yet public, the LAT server or Orcus down, a timeout. The stage retries with
  increasing waits, and no agent is called.
- **Code bug:** any other exception goes to the autofix agent.
- **Science outcome:** a fit that does not converge, a TS-map dropout. This is recorded as a result and is
  never "fixed": tuning a fit until it converges is a search for significance.

Alerts that hit the same bug signature share one agent and are parked until the fix lands.

## 6. Autofix, auto-approve for now
PI 2026-10-23: *"I think at first auto approve"*, *"then we will learn from a big log"*.
- **Isolation:** the agent (codex) works on its own git worktree and branch, never on the live engine.
- **What the agent writes:** the cause, the patch, a test that reproduces the crash, the list of earlier runs
  that went through the same code, and an entry for the bug catalogue.
- **Checks, run by the supervisor and not by the agent:**
  - the new test fails without the patch and passes with it;
  - every engine test passes;
  - the patch touches no protected path (`profiles.py`, the gate thresholds, the skills' rulings, `.env`);
  - a run on cached data is unchanged.
- **Merge:** a patch that passes is merged as its own commit, which can be reverted. The parked alerts then
  rerun from scratch.
- **Held:** a patch that fails a check, or that changes a science setting, is held and goes to ask-pi (§7).
- **Limits:** one agent at a time, two attempts per signature, and a daily cap.

## 7. Logs and skills
- **Event log:** `$RUBINLAT_DATA/logs/pipeline_events.jsonl` gets one line per stage run.
- **Autofix ledger:** `$RUBINLAT_DATA/logs/autofix_ledger.jsonl`. Each incident's bundle and report goes in
  `incidents/<id>/`.
- **Bug catalogue (`skills/BUG_CATALOGUE.md`):**
  - Fields per entry: what happened, why it survived, how it was detected, the fix, the test, the category.
  - Seeded from the M0–M1b audit findings and the FXT catalogue
    (`FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`).
  - The agent reads it before fixing anything, and every fix adds an entry.
  - Every week, categories that recur become rules or tests. The log also decides which categories stay
    auto-approved.
- **ask-pi (`skills/ASK_PI.md`):** a version of Two_Breaks `.claude/agents/ask-pi.md` for RubinLAT. It searches
  in rungs and stops at the first that answers:
  1. RubinLAT's skills;
  2. the PI's rulings (memory, `notes/`, `audits/`);
  3. a derivation of a proposed answer.

  Only what the record cannot answer reaches the PI, and each ruling he makes becomes a skill entry and a test.

## 8. Phases
0. **Isotropic energy-dispersion fix:** `apply_edisp` moves from `<source>` to `<spectrum>` (FSSC
   Pass8_edisp_usage), then the SN 2017egm, GRB 090902B and empty-field gates rerun.
1. **Orcus connector, ledger, supervisor, autofix loop, logs, bug catalogue and ask-pi.** Existing windows
   only, and no new science.
2. **Timescale ladder (§3) and calibrated triplets (§4).**
3. **Tiers:** a cheap photon-level pass for every alert, run from a local copy of the LAT weekly all-sky
   files, and the full likelihood for targeted classes.
4. **Results posted back to Orcus:** needs the PI's approval and a token with write rights. Later this becomes
   a registered Orcus analysis service, like FLEET.

Way of working: codex builds, Claude writes the briefs and checks the results against the artifacts. Briefs
and reports go in `audits/orcus_pipeline_2026-10-23/`.
