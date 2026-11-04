# Brief, phase 1: Orcus connector, ledger, self-healing supervisor, autofix loop, logs, bug catalogue, ask-pi

You work in the git worktree /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
(branch `orcus-pipeline`, made from main at d13b110). The plan and this brief are NOT in your worktree,
because they are uncommitted in main. Read the plan first, at its absolute path:
/Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_pipeline_plan_2026-10-23.md, §§2, 5, 6, 7 and 8.
Data root for this phase: run with RUBINLAT_DATA=<worktree>/RubinLAT_data, which the worktree's .gitignore
already ignores. Never write into the main repo's RubinLAT_data. This phase builds the plumbing only. It adds no
new science: keep the existing channel windows (rubinlat_run.py: sn and grb) unchanged.

## Facts already verified (2026-10-23, live, with the read-only token)
- The base URL is https://orcusgate.org (SkyPortal v1.4.0). Auth header: `Authorization: token <ORCUS_TOKEN>`.
  The token is in /Users/salim/Desktop/Projects/RubinLAT/.env, which is outside your worktree, as
  `ORCUS_TOKEN=...`. Load it from the path in the env var RUBINLAT_ENV_FILE, defaulting to the main repo's .env.
  NEVER print, log, store or commit the token, and never put it in an exception message or a report.
- Endpoints that answered 200:
  - `/api/internal/profile` (username vikas-chand-physics; token ACLs []);
  - `/api/sources?group_ids=13&numPerPage=N&pageNumber=P` returns data.totalMatches and data.sources. Group 13 is
    Superphot ZTF (152 sources), 12 is LIONS ZTF (2) and 2 is Sitewide (22.7k);
  - `/api/sources/<id>` has the keys ra, dec, redshift, redshift_origin, tns_name, t0 (null so far),
    classifications[{classification, probability, ml, author_name, created_at}], groups and tags;
  - `/api/sources/<id>/photometry` returns a list of points with mjd, mag (null for non-detections),
    limiting_mag, filter, instrument_name;
  - `/api/gcn_event?numPerPage=N` returns 280 events. Inspect the structure for dateobs, aliases, tags and
    localizations; error radii can be read from the localization names, e.g. "320.88330_38.11670_35.05000".
- `/api/sources` REJECTS `includeClassifications` ("Extra inputs are not permitted"), so classifications need
  the per-source GET. Fetching 152 sources one by one in sequence took more than 45 s, so use a small thread
  pool (≤ 4), a local cache and polite retries.

## Build
A. `engine/orcus.py`: a read-only SkyPortal client. It provides list_sources(group_ids, saved_after),
   get_source, photometry and list_gcn_events. From photometry it derives first_det_mjd, the last non-detection
   before it, the peak, and the instruments. It returns the existing `connector.AlertTarget`, extended in a
   backward-compatible way with origin="orcus", t_last_nondet_mjd, redshift, the classification list, group ids
   and the Orcus id. Channel mapping: a GCN event with error radius ≤ 1° → grb. A source → sn by default, and
   grb when its classification or tags say GRB/afterglow/orphan. Keep that mapping in one function with tests.
B. `engine/ledger.py`: a durable state store (SQLite under $RUBINLAT_DATA/state/) keyed by (orcus_id, channel,
   window_label). The states are:
   `new → waiting_data → queued → running → done | failed_infra(retry_at) | parked(signature) | held`.
   It must be idempotent: polling twice must not duplicate work.
C. `engine/supervisor.py`: runs one queued item through the stages (connector → fetch → prep → search →
   report). Each stage sits in try/except, and a failure is classified as follows.
   - **INFRA** (network or HTTP errors, LAT-server pending/timeout, the latency exit) → failed_infra, retried
     with backoff.
   - **CODE** (any other exception) → incident.
   - **Science outcomes** (fit_status ≠ 0, ul_status, TS-map issues) are NOT exceptions. Record them as results.
   Write every stage's start and end to `$RUBINLAT_DATA/logs/pipeline_events.jsonl`: time, item, stage,
   duration, status, git sha, and the exception type and signature when there is one.
   Fermitools may run only one process at a time: serialize with a file lock under $RUBINLAT_DATA/state/.
D. `engine/autofix.py`: the incident loop.
   1. Bundle `$RUBINLAT_DATA/incidents/<id>/`: traceback, item JSON, stage, input paths, git sha,
      `pip freeze` of the env, and the signature.
   2. Signature = exception type + innermost frame under engine/ (file:function) + message normalised by
      stripping numbers and paths. If a fix for the signature is already open or applied, park the item and
      stop.
   3. Create a worktree `$RUBINLAT_DATA/autofix/worktrees/<id>` on branch `autofix/<id>`.
   4. Launch the agent (configurable; default
      `codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh -s workspace-write -C <worktree> "<brief>" < /dev/null`,
      in the background, with its PID recorded). The brief is `skills/AUTOFIX_BRIEF.md` filled with the bundle
      paths.
   5. What the agent must produce in the worktree:
      - the patch;
      - `engine/tests/test_incident_<id>.py`, which reproduces the bundle;
      - `incidents/<id>/REPORT.md` covering cause, category, fix, the earlier runs that went through the same
        code, and the time of failure;
      - a new BUG_CATALOGUE entry.
   6. The supervisor verifies; the agent never verifies itself:
      - the new test fails on the base commit and passes on the patch;
      - `pytest engine/tests` is all green;
      - the diff touches no protected path (engine/profiles.py, the gate thresholds in regress_*.py,
        skills/ASK_PI.md rulings, .env, .gitignore, $RUBINLAT_DATA);
      - for Phase 1, the smoke check is the unit-test suite only. Add a hook for a cached-data rerun to be
        wired in phase 2.
   7. Policy flag in `engine/pipeline_config.py`: `AUTO_APPROVE = True`, with the comment
      "PI 2026-10-23: 'I think at first auto approve'".
      - If the policy is on and every check passes, merge as ONE commit `autofix(<id>): <one line>`, with the
        report path in the body, then requeue the parked items. Auto-approve authorises the pipeline to commit
        its own autofix merges and nothing else.
      - If a check fails or a protected path is touched, the state is `held`: write an ask-pi request
        (§F) and do not merge.
   8. Limits (config): one agent at a time, at most 2 attempts per signature, at most 10 agent launches per
      day.
   9. Ledger: `$RUBINLAT_DATA/logs/autofix_ledger.jsonl`, one line per incident event
      (opened/agent_started/agent_done/verified/merged/held/rejected), with category and commit sha.
E. Results table `$RUBINLAT_DATA/results/results.csv`: one row per (item, window). Columns: ids, ra, dec, t0,
   window, channel, TS, ts_dof_note, Γ, flux, UL95, fit_status, ul_status, best_multiplet, n_photons, git sha,
   run dir. Append-only, with header checks.
F. Skills in `skills/` at the repo root (create it):
   - `BUG_CATALOGUE.md`. Each entry: ID, date, category, what happened, why it survived, detection, fix, test.
     Seed it from:
     - the audit finding→fix maps in audits/M1b_engine/run2..run4/ and audits/split_2026-10-02/CODEX_REPORT.md;
     - the code comments that cite codex findings (grep "codex" in engine/*.py), e.g. TAI/UTC 37 s, numeric
       source names breaking gtsrcmaps, /tmp PFILES shared state, bound-stuck diffuse norms, 4FGL sources
       dropped;
     - gttsmap silent dropouts (soft index at −5), the gate that tested a configuration the CLI never runs,
       and the empty-field fixture with an FSRQ at 0.51°;
     - the entries of /Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md that apply to
       this engine, cited by their B-number.

     Quote the source of every entry (file:line). Write nothing from memory.
   - `AUTOFIX_BRIEF.md`, the template the agent receives. It has the agent read BUG_CATALOGUE.md first; forbids
     changing analysis parameters, thresholds or windows; requires the reproducing test; and forbids touching
     protected paths or printing secrets.
   - `ASK_PI.md`, a version of /Users/salim/Desktop/Projects/SingleRest/Two_Breaks/.claude/agents/ask-pi.md for
     RubinLAT. Keep its rules: search before asking, ANSWERED / PARTIALLY / UNANSWERED, derive a proposed answer,
     newest-first, never enlarge the question, after a ruling write it as a skill entry and a test.
     - Rung 1 is RubinLAT/skills/ plus notes/.
     - Rung 2 is the PI's rulings in
       /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/*.md and
       audits/*/.
     - Rung 3 is the derivation.

     Output: `$RUBINLAT_DATA/askpi/ASKPI_<id>.md` receipts. For now a held autofix writes one; the PI reads
     them. The approval channel (local queue now, Slack later) is a stub with a CLI.
G. CLI `engine/rubinlat_orcus.py` with these subcommands:
   - `poll [--groups 13] [--since ...]`: Orcus → ledger;
   - `run [--max N] [--dry-run]`: the queue → supervisor; `--dry-run` resolves and plans windows but never
     calls fetch or Fermitools;
   - `status`: ledger counts;
   - `incidents`: list them;
   - `approve <id> | reject <id>`: for held items.
H. Tests in `engine/tests/`, using pytest with mocked HTTP:
   - the classifier;
   - the signature and dedup;
   - ledger idempotency;
   - the whole autofix loop end to end, with a STUB agent (a script that applies a known patch to a deliberately
     buggy toy stage). Cover the merge path under AUTO_APPROVE, a held path for a protected-path patch, and the
     daily-limit refusal.

   Your sandbox has NO network. Do not attempt the live Orcus dry run; Claude runs it after review. Provide the
   exact commands for it in the report: `poll --groups 13` and `run --dry-run --max 3`.

## Rules
- No Fermitools and no LAT data-server queries in this phase. Phase 0 is using Fermitools in the main tree
  right now.
- Read-only toward Orcus: GET only.
- No commits: leave the worktree changes uncommitted for review. The no-commit rule covers your build; the
  merge path is exercised only inside the test sandbox repo.
- Do not touch engine science modules (prep, search, fgl_xml, profiles, fetch) beyond the minimal call hooks
  the supervisor needs, and list every such hook.
- Never `pkill`. Never print secrets.

## Report
Write audits/orcus_pipeline_2026-10-23/REPORT_phase1.md in the worktree. Its first line is
`VERDICT: BUILT|PARTIAL; tests N passed / M failed`. Then give:
- the file list;
- the design decisions;
- the hooks into existing modules;
- the test output;
- the commands Claude should run for the live dry run, and what each should print;
- the seeded BUG_CATALOGUE entry count, with its sources;
- open questions for the PI, run through ASK_PI first.
