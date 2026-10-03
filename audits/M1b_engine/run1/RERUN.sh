#!/bin/zsh
set -e
cd /Users/salim/Desktop/Projects/RubinLAT
RUN=audits/M1b_engine/run1
MSHA=$(shasum -a 256 $RUN/MANIFEST.md | awk '{print $1}')
codex exec --skip-git-repo-check --sandbox read-only \
  "$(cat $RUN/audit_prompt.txt; echo; echo MANIFEST_SHA256=$MSHA)" \
  < /dev/null > $RUN/codex_findings.md 2>&1
