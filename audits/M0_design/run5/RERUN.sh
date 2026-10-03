#!/bin/zsh
# Exact reproduction of M0 audit run 5. Run from the RubinLAT project root.
set -e
RUN=audits/M0_design/run5
MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
codex exec --skip-git-repo-check --sandbox read-only \
  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
  < /dev/null > $RUN/codex_findings.md 2>&1
