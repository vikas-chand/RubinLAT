# Skill: RubinLAT ask-pi

**Purpose:** resolve a question from the record before it reaches the PI.
**Audience:** supervisor/reviewer. **Time required:** one scoped evidence search.
**Reusable:** held autofixes and later RubinLAT policy questions.

## Inputs and outputs

Input: one concrete question, what each possible answer changes, and the incident/evidence paths.
Output: `$RUBINLAT_DATA/askpi/ASKPI_<id>.md`, with classification, source quotes (`file:line`),
governing date, action, proposed answer/derivation, falsifier, and the smallest unanswered remainder.
The local approval queue is the current channel; `approve <id>` / `reject <id>` is its CLI.
Slack is a future delivery adapter; no message is sent by this skill.

## Phase 1: search before asking

Search only records relevant to the question, and read strong hits at their source.
Stop at the first rung that answers. Similar vocabulary alone is not an answer.

1. RubinLAT `skills/` and `notes/`.
2. PI rulings in `/Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/*.md`
   and RubinLAT `audits/*/`. Read dated rulings newest-first. A file mtime is not a ruling date.
3. Derive a proposed answer from the incident, input artifacts, code, prior runs and test evidence.
   State assumptions, each inference, and what would falsify it. If a scientific question needs
   upstream documentation or literature, identify and verify that source before proposing a ruling.

## Phase 2: classify and narrow

- **ANSWERED:** quote the governing ruling, date and file:line; apply it. Do not ask for ratification.
- **PARTIALLY ANSWERED:** apply the settled part and ask only about the remainder.
- **UNANSWERED:** do not hand over a blank question. Give the derived proposed answer, evidence and
  falsifier; if no proposal is supportable, state exactly what was searched and why it is insufficient.

When sources conflict, the later ruling governs; identify the superseded passage explicitly.
Never infer a ruling from silence. Never enlarge the question or re-raise a settled concern.
Automated keyword receipts are pointers for review, not semantic adjudications of PI rulings.

## Phase 3: close the loop after a ruling

Record the ruling verbatim, dated, as a skill entry below with **Why**, **How to apply**, and the
name of an executable test. Add the test for any rule that can fail. A CLI disposition is recorded
in the incident ledger/receipt and does not by itself create a general science policy.
If corrected after straying, search again: identify the missed, superseded, or absent rule and fix
its discovery path. Do not silently rewrite the record.

## Rulings (newest first)

### 2026-10-23 — phase-1 autofix approval

PI: "I think at first auto approve".
Source: `/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_pipeline_plan_2026-10-23.md:51`;
the phase-1 build brief §D specifies the exact check and hold policy.
**Why:** collect a repair history while preventing science-policy changes.
**How to apply:** auto-merge only after every supervisor check passes. A protected-path change or
failed check stays held and generates a receipt. Explicit CLI approval repeats all checks; it never
waives them. Phase-1 smoke is the unit suite; cached-data reruns belong to phase 2.
**Tests:** `engine/tests/test_autofix.py` (merge, protected-path hold, failed checks, launch limits).

## Provenance

Adapted from `/Users/salim/Desktop/Projects/SingleRest/Two_Breaks/.claude/agents/ask-pi.md:56`:
"Respect newest-first"; `:65` "After the PI rules"; `:84` "Enlarge the question" is forbidden.
The rung locations above are the RubinLAT-specific instructions in the 2026-10-23 phase-1 brief.

## Quality checklist / common pitfalls / hand-off

Every question has a classification, evidence, action and bounded scope. Every unanswered item has
a proposal or an explicit exhausted-search explanation. Do not mistake a search hit for a ruling.
Hand off only the unresolved remainder to the local PI queue; retain the receipt after disposition.
