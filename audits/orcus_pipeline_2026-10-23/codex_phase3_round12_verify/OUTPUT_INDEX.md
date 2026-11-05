# Verification outputs and reproduction notes

All paths below are relative to this output directory. Only this directory was written. Production source, report, prior evidence and project Git state were read-only. Internet access was blocked; probe traffic was loopback only. The EBL directory and shared Fermitools lock were left alone.

## Main results

- [VERIFY_round12.md](VERIFY_round12.md): compact verdict and findings.
- [findings.json](findings.json): three findings, two blocking, with remedies and source locations.
- [WORK_STATE.txt](WORK_STATE.txt): completed state and harness corrections.
- [NUMBER_TRACE.md](NUMBER_TRACE.md), [report_counts.json](report_counts.json): report claim audit.

## V1: race

- [race_forced.json](race_forced.json), [race_repeat.json](race_repeat.json), [race.log](race.log).
- [scripts/race_verify.py](scripts/race_verify.py): profile events rendezvous the actual old helper after reads and the actual fixed helper before writes; BP publishes before OK. This differs from Round 12's patched Path methods and opposite publication order. The fixed test itself runs 200 times. Per-iteration databases and child result files are retained under `race/`.

## V2: probe, endpoint, identity

- [probe_results.json](probe_results.json), [probe.log](probe.log): 24 cases in base Python and threeML. Tests preserve the real host check: the configured hostname remains Fermi's, its resolver is mapped to loopback, and own OpenSSL certificates exercise hostname verification. No external resolver lookup occurs. Actual TLS contexts, Session.send, urllib3 body reads and Python audit events are observed.
- [scripts/probe_verify.py](scripts/probe_verify.py), [scripts/probe_child.py](scripts/probe_child.py); temporary test certificates/keys under `certs/` are generated test material, excluded from all commit proposals.
- [endpoint_timer_results.json](endpoint_timer_results.json), [endpoint.log](endpoint.log), [scripts/endpoint_verify.py](scripts/endpoint_verify.py): captured in-memory daemon submissions (no wire POST), source AST parity and independent previous-timer controls.
- [identity_summary.json](identity_summary.json), [identity_round11.json](identity_round11.json), [identity_round12.json](identity_round12.json), [R11 log](identity_round11.log), [R12 log](identity_round12.log).
- [scripts/identity_verify.py](scripts/identity_verify.py): copy live-root areas using APFS clones, excluding scratch areas and the shared lock. [scripts/identity_child.py](scripts/identity_child.py): actual reconciliation, refresh, claim and `_one` path, intercepted at the fetch stage before any acquisition or fit. Readiness is artificial only in scratch, then state/timestamps are restored; plan revisions remain inspectable. [scripts/summarize_identity.py](scripts/summarize_identity.py) compares R11/R12 plans and counts.
- [scripts/identity_run2.py](scripts/identity_run2.py): final fresh-copy replay claims only the 1,292 waiting rows. The initial exploratory replay also queued 17 merged/done rows; its receipts/logs and copies are retained with `_exploratory` names. Final results leave those 17 unchanged. `live_copy/`, `live_round11/` and `live_round12/` retain fresh copies; none uses a live database connection.
- Identity comparison uses one controlled Python/package environment with threeML asset paths. Digests are verification-environment identities, not a prediction of the exact hash under a different future live interpreter. The environment hashes are equal; only `engine/r5_data.py` changes the source execution set.

## V3: commit plan and snapshots

- [plan_results.json](plan_results.json), [machine_paths.json](machine_paths.json), [secret_scan.json](secret_scan.json), [secret_scan_locations.txt](secret_scan_locations.txt), [secret_triage.json](secret_triage.json); [scripts/plan_verify.py](scripts/plan_verify.py).
- Own six secret pattern classes cover private-key headers, provider tokens, JWTs, credential URLs, bearer literals and quoted credential assignments. Only file:line/class is emitted. The two matches are a dynamic credential-header expression and a test fixture literal. No value is reproduced.
- `ignore_patch/` holds the applied scratch ignore patch; `ignore_repo/` is an empty disposable repository used only for Git's ignore matching. No staging or commits occurred there. No project `git add`, including dry-run, was invoked.
- [negative_candidate_results.json](negative_candidate_results.json), [candidate test log](candidate_tests/tests.log), [candidate JUnit](candidate_tests/junit.xml). `candidate_commit/` contains currently tracked files plus exactly 92 core paths and the four documented external FITS fixtures, with the proposed ignore patch. The omitted optional plist reproduces both test failures.
- [snapshots.json](snapshots.json), [prep_history.diff](prep_history.diff), [rubinlat_search_history.diff](rubinlat_search_history.diff); [scripts/snapshots.py](scripts/snapshots.py). Both specified archive SHA prefixes were checked. Extracted trees are under `phase3_round11/` and `phase3_round12/`; the new probe test was subsequently copied into the former solely for the negative control.
- Protected-file historical sources: `/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/REPORT_phase0.md:45` and `W/audits/orcus_pipeline_2026-10-23/REPORT_phase2.md:57`.

## V4: suites and negative controls

- [suite_results.json](suite_results.json); final [unset log](unset/suite.log), [set1 log](set1/suite.log), [set2 log](set2/suite.log), [set3 log](set3/suite.log). JUnit: [unset](unset/junit.xml), [set1](set1/junit.xml), [set2](set2/junit.xml), [set3](set3/junit.xml).
- [scripts/run_suites.py](scripts/run_suites.py) supplies a minimal explicit environment and starts each suite in `/bin/bash --noprofile --norc`; the four independent runs execute concurrently in separate directories. `RUBINLAT_FGL` is absent for unset and supplied explicitly for the other three. No inherited ORCUS token, live data root or FSSC-rate path is used. All caches/temp/state paths are under this verification directory.
- [scripts/sitecustomize.py](scripts/sitecustomize.py): independent audit perimeter restricts writes and SQLite connections to scratch and network connections to loopback. SQLite URI paths are decoded before confinement checks.
- [suite_results_initial.json](suite_results_initial.json) and `unset_initial/`, `set1_initial/`, `set2_initial/`, `set3_initial/`: first runs had 710 passes/24 failures each because the verifier guard treated a scratch `file:` URI as a relative filesystem path. Every failure was caused by that guard, not production. Corrected guard yielded four complete 734-pass runs. Initial tracebacks preserve the original guard source.
- [negative_round11/tests.log](negative_round11/tests.log), [negative_round11/junit.xml](negative_round11/junit.xml), [scripts/negative_and_candidate.py](scripts/negative_and_candidate.py): new probe tests fail collection on R11 because its production module is absent, as expected.

## V5: preservation and audit

- [preservation_before.json](preservation_before.json), [preservation_final.json](preservation_final.json), [metadata_before.json](metadata_before.json); [scripts/preserve.py](scripts/preserve.py). Session inventory covers 572,790 existing file entries outside verification/EBL and excluding Fermitools-lock names; no additions/removals/metadata changes detected. Content hashes additionally cover source, protected files, report and live state/logs. Git HEAD, refs, index, status and `.gitignore` match.
- [historical_metadata_cli.json](historical_metadata_cli.json), [scripts/metadata_cli.py](scripts/metadata_cli.py): independently invokes BSD `stat` on 524,525 of the original 524,798 entries. Skips the report and 272 `fermitools.lock` occurrences; zero changes in size, whole-second mtime, mode or inode. Historical nanosecond precision is not independently reproduced by this CLI check.
- [scripts/report_audit.py](scripts/report_audit.py), [scripts/finalize.py](scripts/finalize.py): parse retained artifacts, validate output invariants and write the final finding records.

Re-running scripts which create fresh directories requires new scratch subdirectories; retained evidence should not be overwritten. The `scripts/` files contain the exact interpreter/environment choices and assertions. No Round-12 replay driver was imported or executed.
