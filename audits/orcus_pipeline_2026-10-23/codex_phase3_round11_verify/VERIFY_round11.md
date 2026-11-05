VERIFY: CONFIRMED_WITH_FINDINGS; findings 1 (blocking 0); live ledger sha unchanged: yes

Independent verification of both Round-11 repairs is complete. No builder probe scripts were reused; all writes are confined to this verifier directory.

| id | severity | claim | evidence | file:line |
|---|---|---|---|---|
| R11V-1 | low; nonblocking | Existing concurrency test can fail despite correct capacity enforcement: its shared result-file updates race. Use a Queue or separate result files. | [Set-run failure](tests_set_v2.log); [independent reproduction](race_results.json): BP+OK, exit codes 0/0, one DB attempt, but file contains only BP. Test/store unchanged since Round 10. | code/tests/test_store_scheduler.py:221, :223, :244 |

**FT2 resolution:** 48 independent cases pass using four-HDU files, reordered columns, three rows per chunk and four chunks. They cover extension/primary precedence, both scalar/split epoch directions, frame aliases, TIMEZERO, every required family, m/km/missing units, contradictory encodings and last-chunk conflicts. Each checks resolved metadata through the Moon path; incompatible joins leave no output. Seven supplementary schema/tolerance controls pass. Native FSSC split/rejoin preserves **496,125 rows and all 31 decoded columns**, geometry and input SHA. See [FT2 results](ft2_results_v2.json), [supplementary results](edge_results_v3.json), and [native proof](native_results_v2.json).

**Warning:** Both signs match the brief exactly in the per-source field, immutable record, FINAL recomputation/promotion, history and HTML, including escaped source names. Identical inputs give exact Round-10 parity in every non-wording field. Aperture, energy cut, source selection and strict >3σ threshold are unchanged. Code/settings changes affect science identity; FINAL preserves the digest and fit reference. [Warning/identity evidence](warning_results.json).

**Review/report:** The saved diff matches the independently extracted Round-10 source; all nine protected files match. The archive comparison confirms only three production changes and the authorized report update, plus the new test file. All 29 report checks and links pass, including 67 live state/log files and 461,775 prior metadata entries. R9V-3 is now fixed. Historical 717/717 suite counts are supported by their logs; the independent set-run discrepancy is R11V-1. [Source review](source_review.json) · [Report audit](report_audit.json).

**Tests:** Clean-shell `engine/tests code/tests`: **717 passed / 0 failed unset; 716 / 1 set**, with two existing dependency warnings. The isolated failing test passes on both versions; the forced interleaving reproduces its lost result. New tests on Round 10 yield **14 expected failures / 19 passing controls**, no errors/skips; failing IDs match the pre-fix run. [Test summary](tests_summary.json).

**Preservation:** Source, tests, report, Round-11 evidence, live state/log bytes and git state match this verifier's baseline. Ledger SHA remains `d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8`. No network, Fermitools or project commits. Superseded guard/fixture attempts are retained and explained in [findings.json](findings.json); the successful reruns above determine the verdict. [Final hashes](preservation.json).
