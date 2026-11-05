I read every assigned file. All but two in full: AgentArchitecture.md and BurstWalkthrough.md were read in part (details below). Every claim below cites a local file and line; no literature was used. The harness root is `/Users/salim/Desktop/Projects/SingleRest/Two_Breaks/`, and cites without a path prefix are relative to it. The stamp file is `/Users/salim/Desktop/Projects/GRB260924A/sweep106/APPROVALS.json` (APR below).

**How much I read:**
- **In full:** `dev/action_event.py`, `dev/provenance_stamp.py`, `dev/approval_currency.py`, `dev/build_report.py`, `dev/sign_report_part.py`, `dev/live_report.py` (1228 lines), `dev/ai_guides/PI_REVIEW_PROTOCOL.md`, `.claude/agents/ask-pi.md`, `.claude/agents/distiller.md`.
- **Schemas in full:** action_event, approval_stamp, approvals_file, run_mode, promotion_receipt, fit_sidecar, p0_frozen. Partly: report_part.base:130-276 and fit_table_audit:1-60. The others only by grep.
- **AgentArchitecture.md:** lines 1-135 and 203-222 in full. Of rows 136-202, I read the provenance rows in full (NR-64-66, 68, 76, 77, 79, 81-83, 85-89, 98-101, 111, 117-121, 124-126). For the other rows I read only the first 120 characters.
- **BurstWalkthrough.md:** lines 1-239 and 268-427. Lines 239-267 (ADOPT mode) were not read.
- **APR:** its structure plus entries "2" and "5" only.
- **Extras, read in part:** `dev/queue_gates.py` (1-31, 52-270), tests/test_lesson_ids.py (full), tests/test_register_ids.py (1-95), tests/test_register_ids_unique.py (full), and the headers of dep_shas.py, make_repro_record.py, verify_bindings.py, invalidate_downstream.py, distill_loss_test.py, build_learning_curve.py, verdict_time.py and test_immutable_records_append_only.py. In RubinLAT: `engine/profiles.py` (1-20) and `audits/M1b_engine/run2/make_manifest.sh` (1-40).

## (1) Record formats

### A. Step approval stamp (`APPROVALS.json`)
The file holds one object per burst, keyed by step (`schemas/approvals_file.schema.json:5-11`). It lives at `results/sweep106/<trig>/` (`dev/live_report.py:537-539`). APR is 18819 bytes, with keys 0a, 0b, 2, 3, 4, 5 and 1. Six steps are APPROVED; step 5 is PRESENTED.

| field | what fills it |
|---|---|
| `status` | PRESENTED from `--present` (live_report.py:1195); APPROVED from `--approve` (:1215); SUPERSEDED_BY_FAILED_VERIFICATION from approval_currency.py:304. The schema enum also has FEEDBACK, DEMOTED and REINSTATED (approval_stamp.schema.json:12-21). |
| `by` | `--by` passed through `_clean` (live_report.py:54-56, :1195, :1215). On the step path only truthiness is checked (:1156, :1199). The literal strings None/null are refused only on the run-mode path (:936-943). The approver allowlist is checked at write only on bursts that have a run-mode record (:1130-1139). |
| `utc` | Now, in the form `%Y-%m-%dT%H:%M:%SZ` (:1108). |
| `opener` | A dict with the keys WHAT I DID / WHAT I FOUND / WHAT I NEED FROM YOU / WHAT HAPPENS NEXT (:550). It is parsed from `--opener` (:557-570). A missing key is refused (:1166-1174), and so is any match of the jargon regex (:551-554, :1175-1181). It is written only at PRESENT. APPROVE does not overwrite it, so the approved stamp carries the presented opener. Example: APR:108-113. |
| `products[]` | `product_binding()` runs at PRESENT and again at APPROVE (:1196, :1216). Each entry is `{path, sha256, manifest_version: 1, step, bytes}` (:700-716); a directory gets sha256 None. Example: APR:114-121. Verdict-ledger entries add `kind: "verdict_record"`, `review_version: 2`, `section_header` and `prefix_lines`; their sha256 covers the section's first N non-blank lines (:719-747; example APR:228-237). Which files are included comes from `evidence()`/`product_paths()`: hard-coded paths and globs per step, plus report parts whose `% steps:` header names the step (:577-617, :620-687, :750-767). |
| `feedback[]` | `{text, by, utc, routed}` (:1220-1222). `routed` is set to "(pre-approval)" when the step is approved (:1219). Example: APR:123-134. |
| `superseded[]` | `{record: the prior stamp verbatim, replaced_utc, replaced_by, via}`. Written when `--present --represent` replaces a stamp or the run mode switches (:1182-1194, :1210-1214). Example APR:247-297: the 2026-09-25T16:19:52Z approval by Vikas Chand is kept after the seat re-presented the step. |
| `superseded_by`, `superseded_utc` | Written by `approval_currency --stamp` beside the original stamp (approval_currency.py:302-306). |
| `run_mode` | Written only on FAST stamps; absent means COMPLETE (live_report.py:927-933). |
| `model_id`, `harness` | In the schema as "PROPOSED 2026-09-02" (approval_stamp.schema.json:60-66). live_report never writes them, and APR has none. So no step stamp carries a provenance stamp. |

- `save()` writes with a plain `json.dump` and no validation (live_report.py:545-548).
- Stamps are schema-checked only in tests (tests/test_schemas.py:56).
- `products[]` is not defined in the schema; it gets through because the schema sets `additionalProperties: true` (approval_stamp.schema.json:75).

### B. Run-mode record
This is the one hash-chained approval in the harness.
- **File:** `<trig>_run_mode.json` (live_report.py:134-139), schema `run_mode/1` (run_mode.schema.json:1-92).
- **Entry:** `entries[]`, each `{declaration, presented_sha256, approval}`.
  - `declaration` = `{trig, run_mode, steps, not_in_mode, presented_by, presented_utc, opener, supersedes, consequence}`. `supersedes` is null or `{entry, run_mode, entry_sha256}`.
  - `approval` is null or `{by, utc, declaration_sha256}`.
- **Hashing:** `declaration_sha256` is the sha256 of canonical JSON, sorted keys with compact separators (live_report.py:142-146). Each entry chains the sha of the whole previous entry (:149-153, :291-296).
- **Approve:** refused if the declaration changed after it was presented (:1058-1061).
- **Write:** schema plus semantic checks run before writing; the write is atomic, a tmp file then `os.replace` (:961-974).
- **Read:** the reader blocks with a named reason: UNREADABLE, INVALID, UNAPPROVED, DRIFTED, UNRECOGNIZED_HUMAN or RECORD_MISSING (:303-383).

### C. Verification receipt (`<part>.verify.json`)
- **Fields** (sign_report_part.py:126-140): `schema: report-part-verification.v1`, `part`, `verified_utc` (date only by default, :107), `verifier`, `producer`, `producer_excluded`, `verdict` (PASS or PASS_WITH_CORRECTIONS; a FAIL is refused, :101-102), `claims_checked`, `unsupported`, `corrections_applied`, `signed_sha256`, `signature_covers`, `checks[{claim, verdict, primitive}]`.
- **Hash:** `signed_sha256` covers the part body with its visible note removed, so signing twice gives the same result (:40-46). The visible note is :144-155.
- **Independence check:** producer and verifier must have a name-token Jaccard below 0.5 (:89-100).

### D. Action event
Built at action_event.py:68-90; schema action_event.schema.json:1-189.
- `event_id`: uuid4 hex
- `utc`
- `primitive`: one of present, approve, feedback, promote, quarantine, invalidate, launch_producer, deliver, verify, distill, refer, stamp, write, other
- `phase`: intent, preflight, commit, finalize or refused
- `actor`: `{kind (human/agent/hook/script), identity, model_id, harness}`; model_id and harness are copied from the provenance stamp
- `trigger_scope`, `step`
- `inputs[]` and `outputs[]`: `{path, sha256 or null}`, no extra keys allowed
- `verdict`, `rules_discharged[]`, `tokens`, `wall_s`, `cost_usd`, `note`
- `provenance`: required keys model_id, harness, harness_version, utc
- `validated`: true, or false when jsonschema is not importable (:54-65)

Required fields are event_id, utc, primitive, actor, trigger_scope and phase (schema :6-13). Each event is one `os.write` with O_APPEND to `results/campaign/traces/actions.jsonl` (action_event.py:44-45, :93-102). A CLI takes `--input path:sha` (:135-148).

### E. Provenance stamp (`provenance_stamp.py:38-49`)
- `model_id`: argument, else `TB_MODEL_ID`, else "unknown"
- `harness`: argument, else `TB_HARNESS`, else "claude-code" when the `CLAUDE_CODE`/`CLAUDECODE` variable is set, else "unknown"
- `harness_version`: argument, else `TB_HARNESS_VERSION`, else "unknown"
- `session_id`: argument, else `CLAUDE_SESSION_ID`, else `TB_SESSION_ID`, else None
- `utc`
- `git_head`: `rev-parse --short=12`
- `tree_dirty`: `status --porcelain --untracked-files=no`

"unknown" is treated as an honest value (:14-18). The function never raises (:31-35).

## (2) Binding and currency

### How a product binds
- **The rule:** "products bind by hash, generators by commit" (action_event.py:18-19). NR-29 adds: "a blank sha is a STOP" (AgentArchitecture.md:104).
- **Product to stamp:** through `products[]`. `manifest_version` 1 means the member list is complete (live_report.py:750-756). A stamp without a complete versioned binding is "legacy" and reads UNBOUND (:770-780). At step 8, a newly added member counts as drift (:808-812).
- **Growing ledgers:** bound by the section-prefix hash, so appends do not drift (:719-747). NR-82: "a whole-file hash is not a drift test" (AgentArchitecture.md:157).
- **Directories:** recorded with sha None and never checked (live_report.py:700-706). NR-68 says such evidence "supports no claim of currency" (AgentArchitecture.md:143). The gate fingerprints a directory as the literal "DIRECTORY" (queue_gates.py:170-171).

### How generators and inputs bind
- **Report parts:** `generated_by{producer, producer_sha256, git_head, note}` and `file_ref{path, sha256, role, rows}` (report_part.base.schema.json:146-177, :243-274).
- **Fit tables:** the fit sidecar carries `engine_sha256`, `run_argv` and `model_id` (fit_sidecar.schema.json:77-90). The audit requires `table_sha256` and `engine_sha256` (fit_table_audit.schema.json:6-33). The promotion receipt carries `input_fingerprint`, `ecsv_sha256` and `json_sha256` (promotion_receipt.schema.json:6-62).
- **Code identity:**
  - `dep_shas.py` hashes every dev module a producer imports, following imports transitively (:1-16).
  - `make_repro_record.py` records the git commit, the dirty flag, each script's sha, the argv and the parameter bounds (:2-12).
  - NR-50 (each tool records its own sha) is only half landed (:125).
  - NR-7 (a full invocation receipt written at run time) is still PROPOSED (:83).
- **Input checks:** NR-28 (report sha = figure sha = promoted-table sha) is PROPOSED (:103). `verify_bindings.py` checks the input binding and the output reading (:12-21).
- **Gate fingerprint:** `queue_gates` hashes all inputs, length-framed. It describes the fingerprint as "not an approval or a verifier certificate" (queue_gates.py:64-97).

### How currency is decided
- **Bound, drifted or unbound:** `check_products` (live_report.py:816-835) and `product_drift` (:783-813) report each changed path with its old and new sha, or MISSING.
- **Failed:** `approval_currency.assessment` (:158-199) reads `VISION_QC.md`.
  - A verdict counts only where the ledger declares it: a table cell, a "VERDICT:" label, or an emphasised mark; the worst verdict wins (:25-38, :75-89).
  - A section that mentions a verdict word without declaring one is UNKNOWN (:87-88).
  - The step comes from "step-N" in the section header or its first 400 characters (:47-58).
  - A FAIL definitely after the stamp makes the approval stale. Ordering that cannot be decided (date-only stamps) and UNKNOWN sections not older than the stamp make it uncertain (:182-198; verdict_time.py:1-11).
  - FAIL sections that name no step are reported (:96-119) and block the gate as UNATTRIBUTED_FAILURE (queue_gates.py:136-139). A human can clear one with the line "ATTRIBUTION: not a step product …, by <name>" (approval_currency.py:40-44).
- **Retired:** nothing is ever deleted. There are three routes:
  1. `--stamp` writes SUPERSEDED_BY_FAILED_VERIFICATION plus `superseded_by` and `superseded_utc`. It refuses rows whose ordering is uncertain or whose stamp changed (approval_currency.py:292-309).
  2. A re-present moves the old stamp into `superseded[]` (live_report.py:1143-1196).
  3. Drift shows only in the rebuilt live report as "SUPERSEDED — N product(s) CHANGED"; the stamp is not rewritten (:886-893).
- **Effective state:** `effective_state` (approval_currency.py:212-268) returns APPROVED, SUPERSEDED, UNCERTAIN_ORDER, the raw status, NO-LEDGER, UNREADABLE or NO-RECORD, plus the run-mode bars (live_report.py:409-411).
- **Assembly:** `build_report` approval states: APPROVED by X / DRIFTED / SUPERSEDED / UNCERTAIN / NOT COUNTED / "<status> -- NOT an approval" / "BOUND but unstamped" / UNBOUND (:157-201). Signature states: UNSIGNED / RECEIPT-UNREADABLE / BROKEN / "<verdict> by <verifier>" (:94-109). `--strict` refuses; without it the output is labelled a DRAFT (:236-298).
- **The gate:** `queue_gates.assess_gates` is the only reader that checks everything at once (queue_gates.py:198-238): the stamp exists, is APPROVED, by an allowlisted human, with a timezone-qualified utc, not superseded, with no later or uncertain FAIL, within the run-mode scope, binding BOUND, and with at least one content-hashed product.
  - The approved prefix is sequential: later current stamps "never bridge a gap".
  - If an input changes during the check, it fails closed (:183-193).
  - `sealed_fast_product` calls it "the one owner" (live_report.py:522-534).

## (3) How verified failures become versioned lessons

- **The register:** AgentArchitecture.md:62-73. One row per guard, each born from an incident or a PI directive.
  - A PI catch means an agent was missing, and the row lands in the same session.
  - The distiller owns the register.
  - IDs are allocated from the shared remote and superseded in place, never renumbered (NR-65, :140).
  - Tests: tests/test_register_ids_unique.py:1-26 and tests/test_register_ids.py:1-73 (IDs unique, rows inside the table, no citation of a missing row).
- **Row anatomy:** where it applies | NR-n rule + incident + "Missing agent:" | status · sensor (files and tests) · keep: · "RECURRED <date, burst>" notes appended. Examples: NR-22 (:97), NR-82 (:157).
- **keep: clauses:** they state what must still hold and when to retest; a guard whose keep clause stops holding is retired or rewritten (:69-71). The test only reports rows that lack one and fails only on a malformed clause (tests/test_register_ids.py:75-95). I counted 126 NR rows, all 126 with "keep:".
- **The distiller** (.claude/agents/distiller.md:6-14): root-causes to the primitive and places the fix at the strongest layer, in the order code > hook > the artifact's own caveat > a dedicated agent, never actor prose (P5, P8; AgentArchitecture.md:29-41). It writes the lesson and the register row in the same session.
- **Skill lessons:**
  - Each skill file has its own ID prefix (BurstWalkthrough.md:85-93).
  - Each lesson names its attribution (WE, THEY or FRAME), its burst, its date and its evidence (:199-202, :394). Example: GCNIntelligence.md:184-196 (G17, G18).
  - tests/test_lesson_ids.py:1-71 checks ID uniqueness, but it reads headings only and went blind once lessons became inline tags (NR-125, :200).
- **Lessons as tests:** tests/test_lessons.py:1-12 says a lesson is not learned until it is a claim and a test. A KNOWN_STALE xfail ledger covers products made before a fix (:35-56).
  - NR-81: a gate must fire on the original defect and pass on the corrected one (:156).
  - NR-98: per-case revert records for tool changes (:173).
- **Distillation safety:** `dev/distill_loss_test.py:1-12` checks that no binding line is lost when a guide is condensed. History goes to `dev/ai_guides/archive/*_history.md` (BurstWalkthrough.md:43-44). Per-item dates (NR-86) are PROPOSED and not in force (:161; BurstWalkthrough.md:47-48).
- **Feedback routing:** PI_REVIEW_PROTOCOL.md:16-37 (routing table, verbatim capture, same-session routing). live_report echoes each feedback as an instruction to the distiller (:1223-1225). ask-pi writes each new ruling verbatim and names the test it should become (ask-pi.md:65-78).
- **"Versioned" in practice** means stable IDs, supersede in place, appended RECURRED notes, git history and the archive. I found no per-lesson version or validated-date field.

## (4) What RubinLAT can reuse

### Import nearly as is
- **`provenance_stamp.py`:** rename the `TB_*` variables.
- **`action_event.py` plus its schema**, as the record for the "exception → agent → report → approval → patch" loop:
  - Use launch_producer, verify, refused, approve, quarantine, invalidate and distill.
  - Set `trigger_scope` to the Orcus source id.
  - Extend the primitive enum: there is no value for exception, patch or retry, so today they would have to be "other".
  - It must be wired in. Two_Breaks never did that (see the pitfalls).
- **The hash-chained, append-only, atomically validated record** from the run-mode file (live_report.py:142-153, :961-974).
- **The bytes-bound verification receipt**, with the NR-99, NR-124 and NR-126 fixes applied.
- **Smaller pieces:**
  - The section-prefix ledger binding.
  - Transitive import hashing (`dep_shas.py`).
  - The rule that time order is never invented and "uncertain" is a state (verdict_time.py).
  - The register with keep clauses, its ID tests and the distiller contract.
  - ask-pi, for questions put to the PI.

### Adapt for an automated, high-volume pipeline
**a. Approval tiers.** Two_Breaks has only a human tier:
- "the PI approves every step… Nothing advances on silence" (BurstWalkthrough.md:25-26).
- `DEFAULT_HUMANS = ("VIKAS","Vikas Chand")` (queue_gates.py:33); any other approver reads UNRECOGNIZED_HUMAN (:226-227).
- Fully-AI mode "needs explicit support" (AgentArchitecture.md:55-60).
- A non-human APPROVED is "the fabricated-approval class" (build_report.py:160-163).

So the PI's "auto approve" needs words of its own from one controlled vocabulary (NR-76, :151). My proposal:
- **BOUND:** every product hashed, generator-bound, with an action event.
- **AUTO_ACCEPTED:** machine checks pass, `by="pipeline:<release>"`, actor kind script, never the word APPROVED.
- **RELEASE APPROVAL:** the PI approves, once, a run-mode-style chained declaration. It holds the profile release tag (RubinLAT `engine/profiles.py:7-8`, `release="GRB-r3"` at :21, `"SN-r3"` at :53), the engine dependency shas, the environment manifest and the archival-reproduction results. AUTO_ACCEPTED counts only under an approved, undrifted release. This keeps NR-68 true: the approval is still about a version, here the generator version.
- **PI_APPROVED:** only for "interesting" events, through PRESENT with the four-sentence opener, then ask-pi, then a human stamp that binds the product bytes.
- **AI patches:** each patch is a generator change. It needs a new release entry and an `approve` event with actor kind agent. Products made before the patch then read as generator-drifted.

**b. Storage.** Plain `json.dump` rewrites with no lock (live_report.py:545-548; approval_currency.py:308) are fine for one seat. With concurrent workers, use atomic replace plus a lock, or an append-only JSONL or SQLite store.

**c. Verdicts.** Replace the regex parsing of the `VISION_QC.md` markdown (approval_currency.py:25-38) with typed JSONL verdict rows: `{product sha, step, verdict enum, utc instant, verifier}`. That removes the UNKNOWN and unattributed classes by construction.

**d. Product lists.** Each producer should emit its own declared product list, replacing the `evidence()` globs (live_report.py:620-687; NR-111 and NR-120 ask for declared lists). FT1/FT2 data directories must be hashed file by file (NR-68).

**e. Re-parameterise the GRB-specific parts:**
- the step ledger 0a-9 (live_report.py:57, :85-88);
- the trigger grammar `bn\d{9}` (:48; NR-20);
- the identities (queue_gates.py:33, :37);
- the jargon regex, which has no LAT terms (live_report.py:552-554).

**f. One currency function** that combines bytes, failures, identity and release. Two_Breaks splits this across four readers (see O3 below).

**g. Automatic cascade.** Today the cascade is a printed reminder plus a manual `--execute` (live_report.py:920-925; AgentArchitecture.md:94). At volume it must mark downstream products STALE mechanically.

**h. Per-run provenance.** Add the Fermitools/conda environment, IRFs, the diffuse and 4FGL file shas, the data-server query plus FT1/FT2 shas, and the Orcus alert-snapshot sha (classifications and redshift change). RubinLAT already does this at audit level (`audits/M1b_engine/run2/make_manifest.sh:12-40`); move it into every run (NR-7).

### Does not fit
- Per-step PI gating of every event, and the human vision gate on every figure (BurstWalkthrough.md:332-342).
- Per-step notebooks (:268-287).
- FAST/COMPLETE run modes, `FAST_HUMANS` and the GBM step seals (live_report.py:101-113, :446).
- The markdown ledger parser.
- The name-token signer-independence check, which NR-124 itself calls wrong.
- The GBM LaTeX assembler preamble (build_report.py:34-50).
- The GBM lesson prefixes. Keep the mechanism, mint new prefixes.

## (5) Provenance pitfalls the harness recorded
- **Approvals left standing after a later FAIL (NR-68, :143):**
  - bn240403498 stayed APPROVED after a FAIL (approval_currency.py:4-6).
  - The #21 PRESENTED stamp kept pointing at a refitted table (live_report.py:21-29).
  - In APR, the step-5 approval was retired because a later-dated section held the FAIL of a side figure. The products were byte-identical, and the PI had to re-approve (APR:207-212, :247-297).
- **Failure attribution and verdict reading:**
  - 16 of 29 FAIL sections named no step (approval_currency.py:99-104).
  - #46: the prose fallback read "No hard fail." as a failure (:25-33).
  - G06: three readers gave three answers (:221-228).
- **Stamp writing:**
  - #47: `--present` overwrote three human approvals (live_report.py:1144-1147).
  - NR-21: a stripped `assert` let `by: null` through (:96).
  - NR-87: the literal-None refusal on the step path is still owed (:162).
- **Existence is not currency:**
  - NR-22: "the sidecar certifies which code existed, not which code exists"; receipts that bind nothing (:97).
  - NR-23 and NR-28: the deliverable did not record which table it read, and pairwise agreement is not enough (:98, :103).
  - NR-29: dirty-tree self-pin (:104).
  - NR-7: "A receipt assembled afterwards is a reconstruction" (:83).
  - NR-46: a vacated read path must not fall back silently (:121).
  - NR-50: tool-revision replay, half landed (:125).
- **Immutable records:**
  - NR-82: never experiment on an immutable record; copy first. A round-1 part that had FAILED was overwritten in place (:157; tests/test_immutable_records_append_only.py:1-20).
- **Signing and seals:**
  - NR-99: a verification note outlived the body it verified (:174).
  - NR-111 and NR-120: seal by declared list, not glob (:186, :195).
  - NR-124: signer independence by name-token distance; NR-126: signed counts typed free-hand (:199, :201).
- **Openers and delivery:**
  - NR-117: openers that the records do not support (:192).
  - NR-118: a delivery must carry exactly the bound bytes.
  - NR-119: an external model read the PI's private memory. This matters because RubinLAT runs codex (:193-194).
- **Process and lesson records:**
  - NR-121: the process log has no producer (:196).
  - NR-125 and NR-65: the lesson-ID test went blind, and register IDs collided (:200, :140).
  - NR-77: a "landed fix" claim that cannot be resolved reads like verification (:152).
- **Gates and tool changes:**
  - NR-64: step tools do not read the approved prefix (:139).
  - NR-81 and NR-98: gates must be proven against the defects that bore them, with revert proofs (:156, :173).
  - The hooks are "still CONDITIONAL" (:210-216).

**Gaps I found in the code that the harness does not record (my own observations):**
- **O1.** `--approve` re-hashes products at approval time. It has no PRESENTED precondition and does not compare against the presented binding (live_report.py:1198-1217). The run-mode path does compare (:1058-1061). RubinLAT should bind the presented hashes and refuse on change.
- **O2.** Approval stamps carry no provenance stamp. The action trace is dormant:
  - Outside `.claude/worktrees`, the only caller is `dev/eval_battery.sh:67`.
  - `actions.jsonl` holds 15 events, from 2026-09-02T23:46:09Z to 2026-09-03T22:15:49Z.
  - The automatic hook is still "Phase A-GATED" (action_event.py:29-31).
- **O3.** `effective_state` never checks bytes. `build_report` prints "APPROVED by <any by>" on a burst with no run-mode record (build_report.py:185-197), while the gate refuses the same stamp (queue_gates.py:226-227).
- **O4.** `build()` adds `**extra` (action_event.py:89) but the schema forbids extra keys (:188), so any extra kwarg is refused. Also:
  - `tree_dirty` ignores untracked files (provenance_stamp.py:40).
  - The atomic-append justification cites PIPE_BUF, which is a pipe guarantee, not a regular-file one (action_event.py:16-17).
- **O5.** The utc patterns accept date-only values (action_event.schema.json:18-21; approval_stamp.schema.json:26-29), and receipts default to a date (sign_report_part.py:107). That is why the UNCERTAIN ordering machinery is needed. RubinLAT should require full instants.