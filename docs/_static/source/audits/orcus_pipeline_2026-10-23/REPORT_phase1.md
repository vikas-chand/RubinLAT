VERDICT: BUILT; tests 57 passed / 0 failed

# Orcus pipeline — phase 1

Built in `/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`, branch
`orcus-pipeline`, HEAD `d13b110`. All build changes remain uncommitted. Git commits and autofix
merges were exercised only in disposable test repositories. No live Orcus request, LAT-server
query, Fermitools execution, real repair-agent launch, or write to the main repository's data
root was performed. The external `.env` was not opened during this build.

## Files

| File | Purpose |
|---|---|
| `engine/connector.py` | Six defaulted AlertTarget fields; old positional construction preserved |
| `engine/orcus.py` | GET-only client, pagination, bounded detail lookups, cache/retries, photometry summaries and channel mapping |
| `engine/ledger.py` | SQLite item/incident/launch registry and atomic claims |
| `engine/pipeline_config.py` | Operational policy and limits; AUTO_APPROVE=True with the PI's dated quotation |
| `engine/pipeline_common.py` | File locks, durable writes, credential redaction and infrastructure exceptions |
| `engine/pipeline_stages.py` | Lazy adapters to existing functions; unchanged channel window calculations |
| `engine/supervisor.py` | Stage boundaries, retry/incident routing, dry-run planning and queue execution |
| `engine/results.py` | Locked, header-checked, append-only CSV with compound-key deduplication |
| `engine/autofix.py` | Bundles, signature deduplication, limits, worktrees, independent checks and one-commit integration |
| `engine/autofix_worker.py` | Detached agent wrapper, PID/completion records, timeout and redacted output |
| `engine/askpi.py` | Scoped, dated evidence search and local held-incident receipts |
| `engine/rubinlat_orcus.py` | poll/run/status/incidents/approve/reject CLI |
| `engine/tests/conftest.py` | HTTP prohibition and disposable repository fixtures |
| `engine/tests/test_orcus.py` | Mocked HTTP, classification, photometry, pagination, cache, retries and credentials |
| `engine/tests/test_ledger.py` | Durable idempotency, concurrent claims, retry clocks and interprocess locking |
| `engine/tests/test_autofix.py` | Stub-agent integration, base/patch checks, protected paths, limits, rejection and restart behavior |
| `engine/tests/test_supervisor.py` | Window/time anchors, dry-run isolation, all stage failures, science outcomes and CSV |
| `engine/tests/test_cli.py` | Mocked poll twice, dry-run, status and incidents |
| `skills/BUG_CATALOGUE.md` | 50 source-quoted entries |
| `skills/AUTOFIX_BRIEF.md` | Isolated repair template and required outputs |
| `skills/ASK_PI.md` | RubinLAT adaptation of the supplied PI escalation protocol |
| `audits/orcus_pipeline_2026-10-23/pytest_phase1.txt` | Final captured pytest output |
| `audits/orcus_pipeline_2026-10-23/REPORT_phase1.md` | This report |

## Decisions and behavior

### Orcus

Only GET is implemented; redirects are disabled so the authorization header cannot follow a
redirect to another host. The client reads ORCUS_TOKEN from the environment or the selected env
file; RUBINLAT_ENV_FILE defaults to the main repository's `.env`. It reads only that assignment.
No response body, request object, header, or token appears in HTTP exceptions. Persistent
diagnostics are redacted, and child processes receive an environment with credential variables
and RUBINLAT_ENV_FILE removed.

Source listing supplies group_ids and optionally SkyPortal's savedAfter parameter. Source details
and photometry are cached for 900 seconds; lists remain fresh. Detail requests use at most four
workers. Network failures, 429 and 5xx responses receive bounded retries, including Retry-After.
Other HTTP errors are classified as infrastructure without immediate retry storms.

The raw API methods retain API dictionaries; `source_target()` and `gcn_target()` produce the
extended AlertTarget. The photometry summary contains first finite detection, the last finite
limiting-magnitude non-detection strictly before it, the brightest observed magnitude with its
filter/instrument, and all instruments. A missing detection stays waiting_data. Original
classifications, groups, redshift provenance, TNS name and routing metadata are retained.

`classify_channel()` is the sole Orcus channel rule: sources default operationally to sn; GRB,
afterglow or orphan in classification/tags selects grb. This routing does not invent a physical
classification. GCN circles must have a finite radius between 0 and 1 degree. Names of the form
RA_dec_radius are parsed in degrees; the smallest eligible circle is selected. Unknown/skymap-only
localizations are skipped. Actual live GCN envelope/localization compatibility remains for the
requested post-review smoke check; this build used representative mocked structures only.

### State, retries and results

SQLite lives under `$RUBINLAT_DATA/state/ledger.sqlite3`, uses WAL and transactions, and enforces
UNIQUE(orcus_id, channel, window_label). The phase-1 labels are simply sn and grb. Repeated polls
do not reset completed or active work. Claims are atomic; interrupted running rows are recovered
only while the exclusive supervisor lock is held. Unresolved source placeholders can redirect to
the canonical channel item after a successful lookup without executing both channels accidentally.

The first ready plan is frozen in the item, so a retry of an SN snapshot does not silently change
its stop time. There is one result per channel/window label, not an expanding SN monitoring series;
additional windows and monitoring policies are phase 2. Latency/pending/network failures become
failed_infra with exponential backoff capped at six hours. Missing photometry is waiting_data.

Every executed stage writes start/end or failure events with UTC time, item, duration, git SHA,
exception type and normalized signature. The supervisor lock prevents concurrent runners and
integration during an active run. A separate Fermitools lock covers prep/search/report. Fetch
inputs may be cached, but preparation directories include the commit and attempt number, so
repairs/retries cannot silently reuse stale science intermediates.

Returned fit_status, ul_status, TS-map diagnostics and insufficient-event prep outcomes are stored
without opening incidents. CSV rows preserve TS, signed-index-to-Γ conversion, flux/UL, status,
triplet counts and provenance. Full diagnostics remain in the ledger and report JSON. CSV header
or incomplete-row mismatches fail closed. A retry after a completed CSV append cannot duplicate
the row. TS convention notes describe existing behavior; no new significance or trials calculation
was added.

### Autofix

Signatures contain exception type, the innermost engine file/function and the message with numbers
and paths normalized. Open/applied signatures park additional items; held signatures keep them
held. A recurrence of an applied signature deliberately does not launch another agent. Rejected
items retain their disposition if a later incident with the same signature is repaired.

Each bundle contains a redacted traceback, the current item including its resolved target and
frozen plan, stage/input paths, failure time, base SHA, signature and pip freeze. Detached workers
record the wrapper PID in SQLite and the actual agent PID in agent_process.json, write redacted
agent.log, and atomically publish agent_done.json. Cron-style repeated `run` calls reap agents;
`run --max 0` services incident completion without processing science items. A worker lock is
inherited by the agent process as an additional singleton guard.

Default launch is the requested `codex exec -m gpt-6-astra -c model_reasoning_effort=xhigh
-s workspace-write -C <worktree> <brief>` with stdin=/dev/null. RUBINLAT_AUTOFIX_COMMAND can
provide a JSON argv list with `{id}`, `{worktree}`, `{bundle}` and `{brief}` substitutions. No shell
command string is evaluated. Limits are one agent, two launches per signature and ten launches
per UTC day; launch accounting survives supervisor restarts. Agent runtime is bounded to one hour.

The supervisor extracts separate base and candidate snapshots and runs the new reproducer on
both. Base collection/import errors do not count as reproductions; the base must have an actual
failing test. The patch reproducer must pass without skips, then the entire engine suite must pass.
The agent's report and appended catalogue entry are required. Verification logs and JUnit receipts
are retained under `$RUBINLAT_DATA/autofix/verification/`. `cached_data_smoke()` is the phase-2
extension hook; the default phase-1 hook adds no cached-data execution.

Protection is deliberately broader than the minimum list: all named science modules, whole
regression scripts, the stage/window adapter, verifier/worker/policy/redaction code, existing tests,
ASK_PI rulings, .env files and .gitignore are blocked. Other non-engine paths are blocked except
the incident report and append-only catalogue. Symlink escapes and ignored runtime files in the
agent checkout are rejected. The agent brief also forbids writing surrounding runtime data.

Integration requires the live checkout to remain clean at the original base SHA. Checks run
before any integration. A passing patch is applied and committed as exactly one
`autofix(<id>): ...` commit with the report path and incident trailer in its body. Only that
incident's parked/held items are requeued. A changed HEAD, dirty live tree, failed check or
protected-path patch is held; there is no automatic rebase. Interrupted integration is recognized
from its commit trailer when possible, otherwise held for inspection.

AUTO_APPROVE=False still performs verification before generating the approval receipt. `approve`
repeats the checks and cannot waive protection or limits. `reject` records the disposition and
leaves its items held. The approval channel is the local queue only; no Slack adapter is active.
After a merge, `run` reports restart_required; the next invocation imports the repaired code.

## Existing-module hooks

No changes to prep.py, rubinlat_search.py, fgl_xml.py, profiles.py, fetch.py, rubinlat_run.py or any
regression driver. The only existing-file edit is six defaulted AlertTarget fields in connector.py.

The new adapter calls these existing functions without changing their implementation:

- `fetch.mjd_to_met` and `fetch.met_now` for time conversion and planning.
- `fetch.fetch` with the same position/radius/window arguments as rubinlat_run.py.
- `rubinlat_search.fermi_env(pfiles_dir=<attempt>/pfiles)` before prep.
- `prep.prep_grb` with the profile's relative start/stop and selection radius.
- `prep.prep_sn` with the profile's radius, zmax, edisp, diffuse normalization and source freedoms.
- `rubinlat_search.run_search`, including its existing triplet call, then `write_report`.

Window source: `engine/rubinlat_run.py:10` states GRB T0−300 s to T0+1000 s and SN T0 to
min(T0+365 d, now−12 h); its operative branches are at lines 75–97. Planning reads the unchanged
PROFILE_GRB_R3/PROFILE_SN_R3 values. The existing <1 d SN availability and complete GRB latency
conditions are preserved. No gap/1/3/10/30/100/300-day ladder was introduced.

## Verification

Final command, using the available pytest environment:

```sh
cd /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
RUBINLAT_DATA="$PWD/RubinLAT_data" PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  /Users/salim/anaconda3/bin/python3 -m pytest engine/tests -q --tb=short
```

Captured in `pytest_phase1.txt`:

```text
.........................................................                [100%]
57 passed in 17.13s
```

The stub-agent tests cover actual background processes, git worktree creation, a bundle-derived
zero-division reproducer, base failure/patch success, full-suite verification, exactly one commit,
deduplication/requeue, and a complete supervisor→agent→new supervisor→CSV path. Negative cases
include protected/ignored writes, missing artifacts, collection failure, a test that passes on
base, a broken existing test, a failing smoke hook, dirty live trees, daily/attempt caps and
manual approval with checks still enforced. No real agent is used in these tests.

Also passed: Python 3.9.20 compilation and CLI imports in threeML, Python 3.12.2 unit execution,
CLI --help, and git diff --check. ThreeML does **not** currently have pytest installed. The verifier
defaults to its running interpreter and will hold if pytest is unavailable. For the explicitly
unit-only phase-1 check, set
`RUBINLAT_TEST_PYTHON=/Users/salim/anaconda3/bin/python3` when launching a threeML supervisor, or
provision pytest in that environment separately. The selected interpreter is recorded in each
verification log. No environment installation or modification was performed.

## Commands for Claude's live post-review check

Run from this worktree, with its data root explicitly set. These are provided for Claude; they
were **not run live** during the build.

```sh
cd /Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline
export RUBINLAT_DATA="$PWD/RubinLAT_data"
export RUBINLAT_ENV_FILE=/Users/salim/Desktop/Projects/RubinLAT/.env
/Users/salim/anaconda3/bin/python3 engine/rubinlat_orcus.py poll --groups 13
/Users/salim/anaconda3/bin/python3 engine/rubinlat_orcus.py run --dry-run --max 3
```

`poll --groups 13` should print JSON with sources_seen, gcn_seen, gcn_eligible, source_failures and
ledger counts. The supplied baseline was 152 sources and 280 GCN events; those are expectations
from the brief, not a live measurement by this build. Eligible GCN counts depend on the actual
circle names. Missing detections appear as waiting_data; newly resolved targets appear as new.
No token is printed. A second identical poll should not increase the total number of compound keys.

`run --dry-run --max 3` should print up to three JSON plans containing item, orcus_id, channel,
dry_run=true and plan fields t0_met, met_start, met_stop, ready, radius, profile and window_label.
A missing detection instead prints ready=false and a reason. It must not create LAT fetch/run
products, claim items, open repair agents, or call Fermitools. It may resolve missing Orcus metadata.
The source-list savedAfter spelling and GCN envelope are specific live compatibility checks;
no live success is claimed here.

## Catalogue sources

50 entries, RL-001 through RL-050:

- 36 finding-to-fix rows: `audits/M1b_engine/run2/SPEC.md:18`,
  `audits/M1b_engine/run3/SPEC.md:20`, `audits/M1b_engine/run4/SPEC.md:20`.
  All rows were included; the literal `|| true` row is RL-049.
- Numeric FITS source names: `engine/rubinlat_run.py:59`.
- Split data-root/file-list hazard: `audits/split_2026-10-02/CODEX_REPORT.md:379`.
- At-bound metric correction: `audits/M1b_engine/run4/KNOWN_LIMITS.md:134`.
- TS-map dropout correction:
  `/Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/gttsmap-silent-dropouts.md:11`.
  The governing source explicitly corrects −5 to **−3.5**. No science repair was made here.
- Nine applicable cross-project lessons, cited by B-number from
  `/Users/salim/Desktop/Projects/FBOTs_LAT/notes/FXT_LESSONS_BUG_CATALOGUE.md`:
  B-03 (:103), B-06 (:184), B-08 (:240), B-13 (:405), B-20 (:635), B-29 (:910),
  B-33 (:1055), B-40 (:1282), B-50 (:1758).
- Current 4FGL row-drop branch: `engine/fgl_xml.py:86`. The branch is verified; a particular
  historical dropped-source count was not established from the supplied records. RL-050 explicitly
  records that limit rather than inventing a historical incident or claiming a phase-1 fix.

Every entry contains a file:line quote. Where the audit maps do not explain why a defect survived,
the catalogue labels its causal interpretation as inference. Historical tests/gates are distinguished
from the phase-1 tests actually run.

## ASK_PI disposition / open questions

Applied `skills/ASK_PI.md`, including the requested scoped rungs and newest-first rule. Rung-1
records and the external source behind the ruling were read; the TS-map correction was checked
at its rung-2 memory source. No unresolved policy question blocks phase 1:

| Item | Classification and evidence | Action |
|---|---|---|
| Enable automatic approval now? | ANSWERED, `skills/ASK_PI.md:50`: “I think at first auto approve”; original plan :51 | AUTO_APPROVE=True, only passing isolated repairs can commit |
| May a protected or failed patch be approved anyway? | ANSWERED, `skills/ASK_PI.md:54`: “A protected-path change or failed check stays held” | CLI approval rechecks; never waives protection |
| Need a cached-data science rerun in this phase? | ANSWERED, `skills/ASK_PI.md:56`: “Phase-1 smoke is the unit suite; cached-data reruns belong to phase 2” | Leave hook; execute no Fermitools |
| Change windows or use the superseded −5 map repair? | ANSWERED by brief §A/rules and `skills/AUTOFIX_BRIEF.md:26`; newest correction at the memory source :11 | Preserve windows; record corrected historical lesson only |

Counts: four policy items answered by the record; zero new PI questions. Live schema verification,
pytest availability in threeML and the unverified historical 4FGL count are disclosed validation
limits, not requests to reopen settled policy. Actual held autofixes generate per-incident receipts
with the reason, search hits, settled constraints, a proposed disposition and its falsifier.
