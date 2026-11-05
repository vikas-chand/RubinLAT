export const meta = {
  name: 'rubinlat-analysis-spec',
  description: 'Define the Orcus->LAT analysis menu, products, computation recipes and provenance, from engine, literature, in-house protocols and prior designs',
  phases: [
    { title: 'Gather', detail: 'five blind readers: engine, literature by class, in-house protocols, provenance designs, Two_Breaks harness' },
    { title: 'Design', detail: 'three independent spec drafts: science, operations, rigor' },
    { title: 'Synthesize', detail: 'merge into one spec' },
    { title: 'Verify', detail: 'claims-vs-sources check and completeness critic' },
    { title: 'Revise', detail: 'apply verified corrections' },
  ],
}

const CTX = `
PROJECT CONTEXT (read carefully; it is the ground truth you start from)
- Project: RubinLAT, at /Users/salim/Desktop/Projects/RubinLAT. It runs Fermi-LAT follow-up of optical and X-ray
  transients. PI: Vikas Chand (LSU). Collaborators: Eric Burns (Orcus lead), Michela Negro, Ashley Villar (the
  Superphot+ SN classifier).
- Triggers now come from Orcus (https://orcusgate.org), a SkyPortal v1.4.0 deployment. Verified live on 2026-10-23:
  - it ingests 8 brokers: ALeRCE, ANTARES, BOOM (ZTF, LSST, DECam, Argus), Fink ZTF, Fink LSST, Lasair ZTF, Lasair LSST;
  - about 22.7k saved sources in the Sitewide group, mostly TNS AT objects. Ashley Villar's Superphot+ stream is the
    Superphot ZTF group (152 sources);
  - 280 GCN events: Fermi GBM, Einstein Probe WXT, IceCube/AMON, SNEWS;
  - analysis services FLEET (SLSN/TDE classifier), Fiesta (light-curve fitting), NGSF and SNID-SAGE (spectral
    classification), all run through an OSG plugin;
  - per-source fields: ra, dec, redshift (origin often null), and classifications (classification, probability, ml
    flag, author). Photometry has mjd, mag (null for non-detections), limiting_mag, filter, instrument.
  - One example: ZTF26aaujcck (AT 2026kyv). FLEET labels it II-SLSN at p = 0.575, with z = 0.03 and a peak
    i = 17.76, which is only about -18 mag, so the label and the redshift conflict.
- The PI's requirements, verbatim:
  - "we want alerts coming there to be analyzed for emission in LAT"
  - "for various timescales and also you know triplet analysis etc"
  - "it should be a pipeline which do Try Except when exception occur it should go to AI Agent to fix it and write a
    report and send to approval and patch the bug"
  - "I think at first auto approve"; "then we will learn from a big log"
  - "I think we need to understand also what kind of various analysis we want to run and what will be the products
    and how products will be calculated and how provenance will be made sure."
- The PI's own plan (Slack group DM with Eric Burns and Michela Negro, 2026-10-23, verbatim):
  "I am thinking to first test on some existing works, and also use analysis structure similar to them.
   1. Find workflows/pipeline those work of specific to the type of transients.
   2. Use Try Except where Exception brings an agent entry to dynamically debugging.
   3. Write results through pipeline.
   4. Interesting events, hand over to Agents to write report.
   5. Test on archival data."
  So each transient class gets the analysis structure of the published works for that class. Each analysis
  must REPRODUCE a published result on archival data before it runs live.
- PROVENANCE MODEL THE PI WANTS: the one in his Two_Breaks harness. PI to Michela, 2026-10-20: "the report is so
  beautiful.. all approved and hash minted for provenance". From his 2026-10-02 talk abstract: "Analysis state,
  provenance and approvals are retained, and verified failures become versioned lessons." Concretely, in
  /Users/salim/Desktop/Projects/SingleRest/Two_Breaks:
  - APPROVALS.json stamps: status, by, utc, a four-sentence opener, and products[] with path + sha256 + bytes +
    manifest_version + step. Example: /Users/salim/Desktop/Projects/GRB260924A/sweep106/APPROVALS.json;
  - dev/action_event.py: an append-only JSONL record of every regulated action, carrying a provenance stamp
    (model_id, harness, session, git head, tree-dirty flag), validated against a schema;
  - NR-68 in dev/ai_guides/AgentArchitecture.md: "AN APPROVAL IS A STATEMENT ABOUT A PRODUCT VERSION". A change in
    the product bytes, or a later FAIL, retires the approval;
  - products bind by hash, generators bind by commit;
  - lessons have stable IDs, and failures become versioned skill entries.
- Eric Burns (2026-06-29): "penalty trials are enormous, so targeted searches may be interesting".
- Eric Burns (2026-10-20): Orcus funding is mainly for technical automation at full scale.
- Key documents:
  - plan: /Users/salim/Desktop/Projects/RubinLAT/notes/orcus_LAT_pipeline_plan_2026-10-23.md
  - deep comparison of SLSN LAT methods (LAT Collab 2026 SN 2017egm detection, arXiv 2605.29909; Crnogorcevic et al.
    2026, arXiv 2604.16595; Li et al. 2024; our engine):
    /private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/lat_compare_report.md
  - engine: /Users/salim/Desktop/Projects/RubinLAT/engine/*.py; audits: /Users/salim/Desktop/Projects/RubinLAT/audits/;
    brief: /Users/salim/Desktop/Projects/RubinLAT/PROJECT_BRIEF.md; protocol: /Users/salim/Desktop/Projects/RubinLAT/AUDIT_PROTOCOL.md
  - in-house LAT campaign protocol: /Users/salim/Desktop/Projects/FBOTs_LAT/SKILL_lat_transient_search.md, plus its
    notes/ (FXT_LESSONS_BUG_CATALOGUE.md, AUDIT_AND_WRITING_PROTOCOL.md)
  - a delivered single-event LAT report: /Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/
  - project memory: /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/*.md
- Known engine facts:
  - The SN profile is binned, FRONT+BACK, 0.1-100 GeV, zmax 100, 15 deg, 4FGL-DR4, gll_iem_v07, iso P8R3_SOURCE_V3.
    Detection is TS >= 25 with 2 free parameters, which is 4.63 sigma, not 5 sigma; 5 sigma at 2 dof is TS 28.74.
    The UL is Bayesian calc_int at 95%.
  - The GRB channel is unbinned over T0-300 s to T0+1000 s.
  - The triplet search counts photons within 1 deg in 100 s sub-windows over +-3 d, with no FAR calibration.
  - The isotropic apply_edisp placement is under test right now.
  - Only one Fermitools process may run at a time.
  - Public LAT data arrive with a latency of about 8-12 h.

RULES FOR YOU
- READ-ONLY. Do NOT create, edit or delete any file anywhere under /Users/salim. Two codex jobs are editing RubinLAT
  right now.
- Do NOT run Fermitools, LAT data-server queries, codex or any long computation. Do NOT read any .env file or token.
- Cite every factual claim: file:line for local files, arXiv ID or URL for literature. Say whether you read the full
  text or only the abstract.
- Never write a number you did not read from a source or compute in your answer. If you do not know, say UNKNOWN.
`

phase('Gather')
const GATHER = [
  { key: 'engine', prompt: `${CTX}
TASK: an exact inventory of what the RubinLAT engine computes today, and how.
Read all of engine/*.py, notes/HANDOFF_2026-10-03.md, notes/sn2017egm_regression_target.md, AUDIT_PROTOCOL.md,
PROJECT_BRIEF.md, and audits/M1b_engine/run4/ (KNOWN_LIMITS.md and any MANIFEST).
Return markdown with these sections:
(1) For each analysis it performs (GRB unbinned likelihood, SN binned likelihood, TS map and position refinement,
upper limit, index refit, triplet/multiplet, sigma_sys error region, covariates, find_observable_t0, and anything
else): its inputs; the tool chain, with function names and file:line; every parameter, with its profiles.py line;
the output fields, as the exact report JSON keys; and its known limits.
(2) Provenance mechanisms present today: what is recorded per run (fetch manifests, prep metadata, profile release
tags, git sha, checksums, MANIFEST and RERUN.sh in audits, PFILES), with file:line, and what is NOT recorded.
(3) The run directories and file naming in use.
(4) Gaps that matter for running on hundreds of alerts a day.` },
  { key: 'literature', prompt: `${CTX}
TASK: for each transient class that Orcus will deliver, what Fermi-LAT analyses does the literature run, on which
timescales, and with which products?
Classes:
- GRBs with GBM, Swift or EP localizations: prompt and extended emission;
- optical or orphan afterglows found by ZTF or Rubin;
- Einstein Probe fast X-ray transients;
- SLSNe-I;
- interacting SNe (IIn, Ia-CSM);
- nearby core-collapse SNe (II, Ibc, Ic-BL);
- TDEs, including jetted ones;
- LFBOTs (AT2018cow-like);
- classical novae;
- kilonovae and GW counterparts;
- IceCube neutrino alerts.

Start from our local syntheses: the lat_compare_report path in the context (SLSNe), and
/Users/salim/Desktop/Projects/FBOTs_LAT/SKILL_lat_transient_search.md with its notes/ (FXTs, FBOTs, MGFs). Then use
web search for the canonical papers: the LAT GRB catalogs (2FLGC), LAT novae, TDE LAT searches (e.g. AT2019dsg,
Swift J1644), the AT2018cow LAT limits, SN IIn LAT searches, the LAT GW follow-up, and the IceCube-LAT follow-up
method.
For each class give: the canonical papers (arXiv IDs); the time windows used (with numbers, cited); the analysis
type (likelihood TS/UL, light curve, stacking, TS map, photon clustering); the products reported; whether any
detection exists; and a one-line verdict on whether it is worth running on every alert of that class or only on
a targeted subset, with the reason.
Also state which classes Superphot+ actually outputs, with citation.` },
  { key: 'inhouse', prompt: `${CTX}
TASK: the products and verification practices of our own past LAT campaigns, which the Orcus pipeline must
inherit.
Read:
- /Users/salim/Desktop/Projects/FBOTs_LAT/SKILL_lat_transient_search.md and its CLAUDE.md;
- notes/FXT_LESSONS_BUG_CATALOGUE.md;
- notes/AUDIT_AND_WRITING_PROTOCOL.md (the PI number standard);
- /Users/salim/Desktop/Projects/LATfollowups_search/GRB261010A/: the report source and scripts. Do not open huge
  FITS files.
- the memory files gttsmap-silent-dropouts.md, discoverable-filenames.md, rubinlat_audit_lessons.md and
  paper_status.md under /Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory/.

Return:
(1) every product those campaigns delivered (tables, figures, ULs, TS maps, light curves, stacking, triplets with
  FAR calibration, localization error regions). For each give its definition, how it was computed (script and
  function, file:line), its conventions (energy band, UL index, CL), and its QC gate.
(2) the verification gates and audit steps used;
(3) the naming and metadata conventions;
(4) the bug-catalogue lessons that must carry into an automated multi-alert pipeline, cited by B-number.` },
  { key: 'provenance', prompt: `${CTX}
TASK: provenance design. What exists already, and what an automated alert->LAT pipeline needs.
Read:
- /Users/salim/Desktop/Projects/RubinLAT/audits/M0_design/ (newest run first; the 5-identity model RawMessage ->
  Event -> LogicalJob -> InputRevision fingerprint -> Attempt, the finality watermark T_settle, channel epochs);
- audits/M1a_contracts/ and /Users/salim/Desktop/Projects/RubinLAT/code/ (schemas, content-addressed mirror,
  manifests). This was PARKED by the 2026-07-21 scope correction: "the infrastructure be a connector to the brokers
  not a broker of ourselves";
- audits/*/MANIFEST* and RERUN.sh files, engine/fetch.py manifests, engine/paths.py, and
  audits/split_2026-10-02/CODEX_REPORT.md.
Use web sources lightly for the facts that need them: FSSC photon data latency and reprocessing (P8R3 versions),
the LAT weekly all-sky files, Fermitools, catalog and diffuse version pinning, and how SkyPortal stores analysis
results (the analysis service model).

Return:
(1) what to reuse from M0/M1a and what to drop, given the scope correction;
(2) a recommended provenance record per product: its fields, and how each field is filled;
(3) an identity and versioning scheme for Orcus alerts that update (new photometry, changed classification or
  redshift) and for windows whose LAT data were incomplete at first run;
(4) immutability rules: no overwrite, run tags;
(5) checks for rerun determinism, and the known sources of nondeterminism in Fermitools fits;
(6) how an autofix commit changes the provenance of results computed before and after it.` },
  { key: 'harness', prompt: `${CTX}
TASK: extract the provenance and approval machinery of the PI's Two_Breaks harness, so that RubinLAT can reuse it
rather than invent a new one.
Read in /Users/salim/Desktop/Projects/SingleRest/Two_Breaks:
- dev/action_event.py, dev/provenance_stamp.py, dev/approval_currency.py, dev/build_report.py (signed_sha256 and
  the product-hash checks), dev/sign_report_part.py and dev/live_report.py;
- dev/schemas/ (the action_event schema and any others);
- dev/ai_guides/AgentArchitecture.md (NR-68 and the other provenance-related NR rows; read each row's keep: clause),
  dev/ai_guides/BurstWalkthrough.md (the gates and the PRESENT four-sentence opener) and
  dev/ai_guides/PI_REVIEW_PROTOCOL.md;
- .claude/agents/ask-pi.md;
- also one real stamp file, /Users/salim/Desktop/Projects/GRB260924A/sweep106/APPROVALS.json. Read only its
  structure and two entries; do not dump it whole.

Return:
(1) the exact record formats: the approval stamp, the action event and the provenance stamp. List the fields and
  what fills each, with file:line;
(2) how a product is bound to its generator and inputs (hashes, commits, manifest versions), and how currency is
  decided (bound, unbound, failed, retired);
(3) how verified failures become versioned lessons (lesson IDs, the distiller, keep: clauses, tests);
(4) which pieces RubinLAT can import nearly as is, which need adapting for an AUTOMATED high-volume pipeline where
  most products are never human-approved one by one, and which do not fit. For example: tiers of approval, where
  auto-generated products are hash-bound but unapproved, and only "interesting" events go through a PI gate;
(5) pitfalls the harness itself recorded about provenance (cite the NR rows).` },
]
const gathered = await parallel(GATHER.map(g => () => agent(g.prompt, { label: `gather:${g.key}`, phase: 'Gather' })))
const G = {}
GATHER.forEach((g, i) => { G[g.key] = gathered[i] || '(reader failed: no output)' })
const dropped = GATHER.filter((g, i) => !gathered[i]).map(g => g.key)
if (dropped.length) log(`Readers with no output: ${dropped.join(', ')}`)

const BUNDLE = `
=== READER: ENGINE INVENTORY ===
${G.engine}

=== READER: LITERATURE BY CLASS ===
${G.literature}

=== READER: IN-HOUSE PROTOCOLS AND PRODUCTS ===
${G.inhouse}

=== READER: PROVENANCE ===
${G.provenance}

=== READER: TWO_BREAKS HARNESS PROVENANCE AND APPROVALS ===
${G.harness}
`

const SPEC_SHAPE = `
Write a complete specification in markdown with exactly these sections (keep each prose block at 200 words or
less; tables are encouraged):
1. Analysis menu: a table with columns analysis id | trigger classes | window(s) | method | products | tier
   (cheap or full).
2. Product definitions: for every product, its definition, its exact computation recipe (tool/function,
   parameters, energy band, conventions such as the UL spectral index and CL, TS dof), its units, and its QC gate.
3. Timescale ladder and trials accounting.
4. Tiering, scheduling and data maturity (latency, re-runs when data complete).
5. What counts as "interesting", and the triggers for agent-written reports.
6. Provenance, built on the PI's harness model (hash-minted products, approval stamps, the action-event log,
   approval currency per NR-68): the record schema per product, identities and versions, immutability, rerun
   checks, approval tiers for an automated pipeline, and the effect of autofix commits.
7. Archival validation: for each analysis, the published result it must reproduce before it runs live (paper,
   object, window, number, tolerance), in the order of the PI's plan: "first test on some existing works".
8. Decisions for the PI, in ask-pi style: for each, a proposed answer and its derivation, never a blank question.

Cite the readers' citations (file:line, arXiv) for every factual claim. Mark your own design choices as DESIGN.`

phase('Design')
const LENSES = [
  { key: 'science', lens: 'SCIENCE-FIRST: start from the physics of each transient class. Which analyses, on which windows, have a real chance of detecting or usefully constraining GeV emission, and what does each product tell an astronomer? Drop analyses with no physical motivation.' },
  { key: 'ops', lens: 'OPERATIONS-FIRST: start from the alert volume (hundreds of TNS objects a day, a few hundred GCN events a year), LAT data latency, the single-Fermitools-process constraint, compute per analysis, a local mirror of the LAT weekly all-sky files, and the self-healing supervisor. Design tiers and scheduling so the pipeline keeps up and every product is cheap enough for its tier.' },
  { key: 'rigor', lens: 'RIGOR-FIRST: start from statistics and provenance. Pre-registration, trials accounting across windows and sources, calibration of TS and triplet false-alarm rates on off-source or off-time data, TS degrees-of-freedom bookkeeping, UL conventions, post-trials significance, and a provenance record that lets anyone rerun any product bit-for-bit or explain the difference.' },
]
const drafts = await parallel(LENSES.map(l => () => agent(`${CTX}
You are one of three independent designers. Your lens: ${l.lens}
Below are five reader reports. Use them as your evidence base; you may re-read any cited file to check it.
${BUNDLE}
${SPEC_SHAPE}`, { label: `design:${l.key}`, phase: 'Design' })))
const D = {}
LENSES.forEach((l, i) => { D[l.key] = drafts[i] || '(designer failed: no output)' })

phase('Synthesize')
const spec = await agent(`${CTX}
You are the synthesizer. Three independent designers drafted a specification for the Orcus->LAT pipeline from
different lenses (science, operations, rigor). Merge them into ONE specification.
- Keep the best-motivated analyses. Make the tiers feasible, and make every statistical and provenance rule
  explicit.
- Where the drafts conflict, choose, and state the choice and the reason in one line marked RESOLVED.
- Keep every citation. Drop any claim that has none, unless it is marked DESIGN.
- Name the existing engine function that computes each product, or say NEW.

=== DRAFT: SCIENCE ===
${D.science}

=== DRAFT: OPERATIONS ===
${D.ops}

=== DRAFT: RIGOR ===
${D.rigor}

For reference, the reader reports:
${BUNDLE}
${SPEC_SHAPE}
Return the full merged specification in markdown, and nothing else.`, { label: 'synthesize', phase: 'Synthesize' })

phase('Verify')
const [v1, v2] = await parallel([
  () => agent(`${CTX}
You are an adversarial CLAIMS checker. Below is a draft specification. Check the load-bearing factual claims
against their cited sources by opening the source. Load-bearing means:
- every number (windows, thresholds, TS, energy bands, latencies, version names);
- every statement about what our engine does, which must be checked at the file:line;
- every statement about what a paper did, checked in the paper, not the abstract, where possible.
Default to SKEPTICAL. A claim whose source does not say it is WRONG or UNSUPPORTED.
Return a markdown list. Each item: the claim quoted from the spec | its section | verdict (CORRECT / WRONG /
UNSUPPORTED) | the evidence you read (file:line or arXiv + section) | the exact correction.
End with counts per verdict.

=== DRAFT SPEC ===
${spec}`, { label: 'verify:claims', phase: 'Verify' }),
  () => agent(`${CTX}
You are an adversarial COMPLETENESS and FEASIBILITY critic. Below is a draft specification. Find what is missing or
would fail in practice. Look for:
- transient classes Orcus delivers that have no analysis;
- products with no computation recipe;
- provenance holes: LAT data reprocessing, catalog or diffuse updates, Orcus records that change after a run,
  nondeterminism in fits, autofix commits in the middle of a campaign, worktree vs main;
- trials-accounting holes;
- conflicts with what the engine actually does (check engine/*.py);
- tiers that cannot keep up with the alert volume;
- products that duplicate Orcus's own services;
- anything that would let the self-healing agent change science silently.
Return a markdown list, most severe first. Each item: issue | section | why it matters (a concrete failure
scenario) | the fix.

=== DRAFT SPEC ===
${spec}`, { label: 'verify:completeness', phase: 'Verify' }),
])

phase('Revise')
const final = await agent(`${CTX}
You are the reviser. Apply the two verification reports to the draft specification.
- Fix every claim marked WRONG or UNSUPPORTED: correct it with the verifier's evidence, or remove it.
- Add the fixes for the completeness issues that are real. If you reject one, add a line in a final section
  "Rejected critic items" with the reason.
- Keep the 8-section structure, prose blocks of 200 words or less, citations, and DESIGN/RESOLVED marks.
- At the very top, add a 5-line summary for the PI in plain sentences.
Return the final specification in markdown, and nothing else.

=== DRAFT SPEC ===
${spec}

=== CLAIMS CHECK ===
${v1}

=== COMPLETENESS CRITIC ===
${v2}`, { label: 'revise', phase: 'Revise' })

return { final, claims_check: v1, completeness: v2, draft: spec, readers: G }
