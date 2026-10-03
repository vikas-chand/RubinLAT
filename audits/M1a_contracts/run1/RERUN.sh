#!/bin/zsh
# Exact reproduction of M1a audit run 1. Run from the RubinLAT project root.
set -e
RUN=audits/M1a_contracts/run1
MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
codex exec --skip-git-repo-check --sandbox workspace-write \
  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
  < /dev/null > $RUN/codex_findings.md 2>&1
