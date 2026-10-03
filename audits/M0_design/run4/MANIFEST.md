# M0 run-4 manifest (2026-07-17 11:59 CDT)

Audited files (SHA256):
a89096e551a9a5d269d6ef879efac5c160a98d95e767b0f55e491b1bc2c574b5  PROJECT_BRIEF.md
0d605b3e3c4b8cb52c6f466e4afb2c267c9742759c1645e7998cfaae20098cd7  AUDIT_PROTOCOL.md
85272b7b62e748f28ff35438cfe13b37bc6791f32b8fa895ae5bfda8a31d9291  audits/M0_design/run4/SPEC.md
ba9560f143309a9687d6295099cf74209d414f7edd77225aa7de5b8b4d1a2f06  audits/M0_design/run4/KNOWN_LIMITS.md
c540794f5e6c6b2ab172835a39003162adfdc2e14728a89dcfb8a35d2f598eff  audits/M0_design/run4/audit_prompt.txt
cbbe4eda116ce84d7c4739e1e23f1e8958dc271a1e3ef759184448a763efd1d3  audits/M0_design/run1/codex_findings.md
7cea9435df42e98a269f753a60df91bcc15f93bfee1c0f641f07bb9240ccfdef  audits/M0_design/run2/codex_findings.md
3fba28c703310369a6c30fd8782d54135c82f20def65b6e70850f5f2f5fcbf36  audits/M0_design/run3/codex_findings.md

Exact rerun command (from project root):
  codex exec --skip-git-repo-check --sandbox read-only "$(cat audits/M0_design/run4/audit_prompt.txt; echo; echo MANIFEST_SHA256=$(shasum -a 256 audits/M0_design/run4/MANIFEST.md | cut -d\" \" -f1))" < /dev/null > audits/M0_design/run4/codex_findings.md 2>&1
Environment: doc-only audit; codex gpt-5.6-sol @ ultra (per run headers)
