# Testing RubinLAT

From the repository root, in an environment with the existing test dependencies:

```bash
python -m pytest engine/tests code/tests -q
```

`engine/tests/conftest.py` redirects data and query-quota state to temporary paths, supplies an offline FITS catalog, blocks live HTTP and forbids Fermitools imports. Some tests use disposable Git repositories, loopback HTTPS servers or multiple child processes. The full suite is therefore unsuitable for D1's no-Git-write, no-network, four-process constraints.

`RUBINLAT_FGL` selects a real catalog for science work. The engine unit fixture replaces it with its local test catalog. `RUBINLAT_TEST_PYTHON` selects the interpreter for autofix verification subprocesses; when unset, it follows the incident interpreter. The P4b builder tested unset and explicitly set cases separately. A shell's setting is not proof that an individual fixture retained it.

## Recorded counts

On **2026-11-05 UTC**, P4b's builder recorded four sequential full runs with **825 passed, 0 failed, 0 errors, 0 skipped**. See [suite summary](docs/_static/source/RubinLAT_data/test_tmp_phase3/p4b/suite_summary.json).

The independent verifier selected all 825 tests but, under stricter limits, recorded **585 passed, 240 skipped, 0 failed, 0 errors**: 216 disposable-Git cases, 23 loopback HTTPS cases and one six-child-process case were skipped. This does not independently establish all 825 passes. See [verification report](docs/_static/source/RubinLAT_data/test_tmp_phase3/p4b_verify/VERIFY_P4b.md).

The audit environment shim added **107374182400 bytes (100 GiB)** to reported disk total and free space. This compensated for the host's low free disk during synthetic tests while leaving per-test disk mocks in control. It did not allocate disk, lower the production 50 GiB threshold, change source assertions or justify bypassing real disk protection. Plugin autoload and pytest cache were disabled. Reproducing the audit counts requires its environment and allowances, not just the command above.

## Narrow CI selection

The workflow runs `code/tests/test_identity.py` only. This module exercises pure identity primitives, needs pytest and the standard library, and uses no Fermitools, external data, network or Git fixtures. It is a narrow smoke test, not the full engine suite. The workflow enables push, pull request and manual triggers; no service was connected during D1.

D1 uses this same command with bytecode and plugin autoload disabled, writing its report under docs:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1   /Users/salim/anaconda3/bin/python3 -m pytest code/tests/test_identity.py   -q -p no:cacheprovider --junitxml=docs/_build/identity-tests.xml
```

## Scientific regressions

The stored corrected phase-0 gates are GRB 090902B PASS, SN 2017egm FAIL (photon-index gate), and EMPTYFIELD2 PASS with an injection check. Historical r3 numbers are not the corrected regression. See [validation](docs/validation.md) and [phase-0 evidence](docs/_static/evidence/REPORT_phase0.md). Do not run the regression drivers as unit tests: they invoke Fermitools and can use prepared or downloaded data.

## Documentation checks

```bash
/Users/salim/anaconda3/bin/python3 docs/_ext/execute_notebook.py
/Users/salim/anaconda3/bin/python3 -m sphinx -W --keep-going -b html docs docs/_build/html
/Users/salim/anaconda3/bin/python3 docs/_ext/check_build.py
```

The notebook runner executes ordinary Python cells in process, captures real stdout and figure output, and uses only frozen files. It starts no kernel server. Sphinx sets `nbsphinx_execute = 'never'`. The build report records the D1 checks separately from inherited audit counts.
