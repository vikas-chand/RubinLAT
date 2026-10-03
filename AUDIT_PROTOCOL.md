# Audit protocol — Codex gate on every milestone (v3)

v2 responded to M0 run-1 finding F15; v3 (2026-07-17) to run-2 findings N7/N9
(per-run immutability; concrete background invocation).

**Rule: each milestone must reach `VERDICT: PASS` from a Codex audit before it counts.**

## Per-run immutable bundles [N7]

Each audit run K gets its own directory `audits/M<N>_<slug>/run<K>/`, frozen once its
audit starts (fixes go into the working tree and the NEXT run's bundle — never back
into an audited run):

1. `SPEC.md` — the milestone's deliverable + exit criteria, **copied verbatim from
   PROJECT_BRIEF §9**, plus the audit question.
2. `KNOWN_LIMITS.md` — mandatory: what we already know is imperfect or deferred.
3. The artifacts (or, for docs audited in place, their exact paths — pinned by hash).
4. `MANIFEST.md` — SHA256 of every audited file and every input/config; exact rerun
   commands for every claimed result; environment identification (conda-lock hash /
   container tag, fermitools + key package versions); paths to raw outputs backing
   every quoted number.
5. `codex_findings.md` — written into the run directory by the audit itself; bound to
   the bundle by quoting `MANIFEST.md`'s own SHA256 in the invocation prompt.

## Running the audit [N9]

The canonical invocation IS the bundle's `RERUN.sh` (which computes the manifest
SHA and binds it into the prompt — see any `run<K>/RERUN.sh` for the template).
Runs exceed 10 min; never use a foreground timeout:

```bash
cd ~/Desktop/Projects/RubinLAT
RUN=audits/M<N>_<slug>/run<K>
nohup $RUN/RERUN.sh & echo $! > $RUN/codex.pid   # PID for targeted monitoring only
```
(When driven from a Claude session, the harness's background-task mechanism replaces
`nohup`/PID capture but must still execute `RERUN.sh` itself.)
- Codex config on this machine: model `gpt-5.6-sol`, reasoning effort `ultra`
  (verified from run headers — the tier Vikas specified).
- Other codex jobs from other projects may be running on this machine — never kill
  codex processes broadly; address only the PID in `$RUN/codex.pid`.

## Loop

Triage findings → fix critical/major, fix-or-document minor → re-run audit in a new
`run<K>/` bundle (every run directory kept, immutable) → on PASS, mark the milestone
✅ in PROJECT_BRIEF §9 with date + run count.  Each bundle ships an executable
`RERUN.sh` (hashed in MANIFEST.md) so the rerun command carries no quoting ambiguity. Disagreements with findings are logged in the
bundle and arbitrated by Vikas.

## Division of labor

Claude builds + bundles + invokes + fixes; Codex audits (independent model family);
Vikas arbitrates.
