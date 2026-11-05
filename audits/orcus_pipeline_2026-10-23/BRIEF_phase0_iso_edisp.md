# Brief, phase 0: isotropic energy-dispersion fix, then rerun the three gates

You work in /Users/salim/Desktop/Projects/RubinLAT (git main at d13b110; `.gitignore` has one uncommitted line;
leave it). Read notes/orcus_LAT_pipeline_plan_2026-10-23.md §8 for context.

## Claim under test
`engine/prep.py:87` (`_iso_block`) puts `apply_edisp="false"` on the `<source>` element of the isotropic
template. The FSSC page "Pass8_edisp_usage" says energy dispersion is turned off for a source "by setting
apply_edisp=false in the spectrum element". If Fermitools reads the attribute only from `<spectrum>`, then the
isotropic currently HAS energy dispersion applied. That is wrong for the iso template, and it is the likely
cause of part of our SN 2017egm TS/Γ gap. AUDIT_PROTOCOL/KNOWN_LIMITS currently calls this switch a no-op;
that claim is also under test.

## Do
1. Verify at the primitive. In the threeML conda env (/Users/salim/anaconda3/envs/threeML), find where Fermitools
   (Likelihood, e.g. SourceFactory / XML parsing) reads `apply_edisp`, and quote file:line. Python wrappers alone
   are not enough: find the C++ source or the shipped headers, or show the behaviour empirically. For the
   empirical route, build the same model twice (attribute on `<source>` vs on `<spectrum>`) on the cached
   SN2017egm_W2_r5 products and compare the iso model counts per energy bin. State which element is read.
2. If the claim holds, move the attribute to `<spectrum>` in `_iso_block`. Grep every XML writer
   (engine/prep.py, engine/fgl_xml.py, any other) for the same pattern and fix each. Change nothing else.
3. Rerun the three gates in sequence, ONE Fermitools process at a time:
   - regress_sn2017egm.py: the CLI profile and the paper-recipe crosscheck;
   - regress_grb090902b.py;
   - regress_emptyfield.py.

   Each writes to a fixed `_r5` directory (regress_sn2017egm.py:35-36, regress_emptyfield.py:40-41,
   regress_grb090902b.py:29). Do NOT overwrite r5. Give the new runs the tag `_r6_isoedisp`. Either add a
   `--tag` argument or change the constant, and keep the change minimal and visible in the diff.
4. Compare r6 with r5 for each gate. Report TS, Γ±err, N0, every free nuisance norm (Galactic, isotropic,
   J1008.1+4706, J1015.0+4926), fit status, UL, and the gate verdict. For SN 2017egm, also give the
   predicted-counts difference of the isotropic between r5 and r6.

## Rules
- Do not change profiles.py, any gate threshold, or the Γ gate [1.7, 2.6], even if the SN gate now fails.
  Report the failure; the PI decides.
- One Fermitools process at a time. Another codex job (the phase-1 worktree) is told not to run Fermitools.
- Do not commit. Do not `pkill` anything. Never touch .env.

## Report
Write audits/orcus_pipeline_2026-10-23/REPORT_phase0.md. Its first line is the verdict:
`VERDICT: CLAIM CONFIRMED|REFUTED; gates SN=PASS|FAIL GRB=PASS|FAIL EMPTY=PASS|FAIL`. Then give:
- the evidence for the element read, as file:line or as the empirical table;
- the diff;
- an r5 vs r6 table for every gate;
- the paths of the new run directories;
- anything surprising.
