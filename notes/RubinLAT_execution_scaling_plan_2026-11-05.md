# RubinLAT: execution and scaling plan (2026-11-05)

Every number here is measured in our runs (sources named) unless it is marked as an estimate.

## 1. What runs
For each Orcus event in scope, the pipeline:
- fetches LAT data from the FSSC;
- measures XRT-style checkpoints (1e3 s steps to 1e4 s, 1e4 s steps to 1e5 s, then 1e5 s steps to 10 d), each with
  a bin and a cumulative result;
- builds products: a counts image at every checkpoint; TS maps for every flux bin and at 1e4 s, 1e5 s, 10 d and
  stop (P3); spectra after a trigger;
- renders XRT-style pages (P4).

The code is verified rounds 1–13 and P1–P4b. A live run uses a frozen checkout. Results are PROVISIONAL until the
FINAL refetch, 72 h after the data horizon passes each window.

## 2. Workload model
| Item | Measured cost | Source |
|---|---|---|
| SHORT checkpoint (bin + cumulative fit, including download and prep) | 322 s wall | live test, gcn:2 at 1000 s |
| SHORT fit | ~118 s | daemon cost model (`phase3_costs.json`) |
| MEDIUM fit (binned, 1–30 d) | ~328 s | same |
| TS map, short window | 105–106 s | P3 real check |
| TS map, 10-day binned | 5,700–7,800 s | SN 2017egm, AT 2026nlu |

- **Per GRB/X-ray-transient event, to 10 d:** about 2.2 h of fits plus about 1.7–2.3 h of maps, so about 4–4.5
  single-lane hours.
- **Arrival rate:** 6 new events in 9 days, about 0.7/day, so steady state is about 3 core-hours/day.
- **Backlog:** about 1,370 checkpoints, about 250 single-lane hours. That is a one-off.

## 3. Limits we hit (2026-11-04/05)
- **Memory:** a worker takes about 3.7 GB (Python plus Fermitools). Eight workers on this shared 64 GB Mac swapped
  to 24.6 GB, so we run 4.
- **Disk:**
  - swap lives on the same disk;
  - checkpoint working files are kept until FINAL (+72 h), at about 2.4 GB per about 150 checkpoints;
  - the daemon pauses at its 20 GB floor, and did so at about 300 checkpoints.
- **FSSC:** at most 2 queries at a time, and a submit quota. Waiting workers record `rate_limited` and retry,
  which is harmless.
- **Expensive maps:** 10-day binned TS maps hold a worker for 1.5–2 h each.

## 4. Execution modes
- **A. Local (now).**
  - 4 workers on this Mac, frozen verified code, autofix held for approval.
  - Steady state is easy. The backlog is disk-bound.
  - Needs about 40 GB or more free, or a dedicated external SSD as the data root.
- **B. Cluster (target for scale).**
  - One job per event (its checkpoints run in order inside the job).
  - The ledger stays a single writer on one host.
  - A data-fetch step respects the FSSC limits; each job has its own scratch; results return as records.
  - Environments go in the work area (`/RG/hiastrophy/vikasch/…`), never in home, and nothing heavy runs on the
    login node.
  - Needs the pending OK on the cluster folders, and a check of whether compute nodes can reach the FSSC.
- **C. Hybrid.** The Mac keeps the ledger, polling and pages. The cluster runs the heavy deep products (10-day maps,
  spectra).

## 5. Storage plan
- **Keep:** product records, pages, figures, product FITS (TS maps, counts maps), and the ledger.
- **Delete after FINAL:** run intermediates (source maps, exposure maps, livetime cubes, event and spacecraft
  copies). Retention exists; check that it runs, and measure GB per event.
- **Data root on a separate volume:** an external SSD of 1 TB or more, so swap and other projects cannot starve it.
- **Archive:** move closed events (past stop and FINAL) to cold storage monthly.
- **Estimate (to confirm):** about 0.5–1 GB per event in working files, with MEDIUM source maps dominating.

## 6. Scaling levers, in order of payoff
1. **Disk headroom.** A separate data volume removes the main stall.
2. **Two queues.** Light checkpoints (fits, counts maps) go first; heavy deep products go to a lower-priority
   queue. Today one 2 h map blocks a worker that could clear about 20 SHORT checkpoints.
3. **Map cost.** PS maps (Bruel 2021; fast, need no refit) as the default, with TS maps only for flagged windows.
   This is a PI decision and is pending.
4. **Cluster backend** (mode B or C) for backlog bursts and new classes (Rubin optical once classified).
5. **Reuse per event.** Cache the livetime cube and exposure across an event's checkpoints where the recipe allows.
6. **Bulk data.** Weekly LAT files instead of per-event queries if FSSC limits bind. The AWS mirror was declined
   on 2026-10-25; ask again only if needed.

## 7. Validation gates before scaling up
1. **False-alarm calibration:** run the same pipeline at about 100 blank-sky positions and times to get the real
   chance rate per checkpoint and per event, then set the trigger. The threshold (TS 9 → 16?) is pending.
2. **Injection-recovery:** inject afterglow-like signals into real data to get detection efficiency and UL coverage
   per recipe.
3. **Catalog benchmark:** compare with published LAT GRB results across many bursts.
4. **MEDIUM and LONG recipes:** clear their NOT_VALIDATED stamps with reference reproductions.
5. **SN 2017egm Γ gate:** a decision is pending (Γ = 2.99 against an expected 1.7–2.6 after the edisp fix).
6. **Outside review:** the outline Eric Burns asked for on 2 November.

## 8. Operations
- **Monitor:** heartbeat (`state/daemon_heartbeat.json`), `df`, `sysctl vm.swapusage` and the parallel log. Alert
  when the daemon exits, disk is under 25 GB or swap grows.
- **Stop:** one SIGTERM drains in-flight items; a second requeues them. Restart: the command in
  `audits/…/live_run_2026-11-04/LIVE_RUN_NOTES.md`.
- **Autofix:** a crash is held with its bundle; codex triages it; the PI approves the patch.
- **Records:** each round is committed and pushed (the PI pushes); the live code is a frozen branch (live-p3).
- **The calibration link:** RubinLAT pins the adopted `lat_sigma_sys` release (R4d, θ_expw) for the GRB-channel
  error regions.

## 9. Milestones and decisions
| # | Milestone | Owner | Needs |
|---|---|---|---|
| 1 | Data volume with at least 40 GB free (external SSD preferred) | PI | hardware or cleanup |
| 2 | Finish the backlog locally at 4 workers | Claude/codex | #1 |
| 3 | Two-queue scheduling (light vs deep products) | codex round | — |
| 4 | Trigger threshold and PS maps | PI | decision |
| 5 | Blank-sky and injection campaigns | codex + compute | #1 or cluster |
| 6 | Cluster backend (mode C first) | codex | cluster folder OK, FSSC reachability from nodes |
| 7 | Round 14 (EBL labels, fine bins, small page gaps) | codex | — |
| 8 | Pin the adopted calibration release in RubinLAT | codex | A1 done and verified |
| 9 | Outline for Eric Burns, and status report r2 | Claude/codex | #2 for live results |
