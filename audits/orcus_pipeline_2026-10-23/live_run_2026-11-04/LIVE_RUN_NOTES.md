# First live follow-up run (2026-11-04)

- **PI approvals (2026-11-04):** live run on the backlog; 2–3 events first, then 8 workers; disk floor 20 GB;
  autofix patches held for approval.
- **Code:** frozen checkout `RubinLAT_data/worktrees/live-p3`, branch live-p3 at cf257b0. That is verified P3
  (99414d6) plus AUTO_APPROVE=False. P4 edits on orcus-pipeline do not touch it.
- **Environment:**
  - RUBINLAT_DATA = the live root `worktrees/orcus-pipeline/RubinLAT_data`;
  - RUBINLAT_FGL = `gll_psc_v35.fit`;
  - RUBINLAT_R5_MIN_FREE_GB = 20;
  - RUBINLAT_AUTOFIX_COMMAND = ["/usr/bin/true"] (the plist placeholder; no agent wired; crashes are held).
- **Ledger before the run:** `ledger_before_live_run.sqlite3`, sha d6e625317c760b18… (the frozen pre-live value).
  The live ledger changes from this run on; later rounds must not expect the old sha.
- **Test cycle 1** (22:47–22:55Z, `daemon --live --once --workers 2 --max-per-cycle 6`, 439 s wall):
  - Orcus poll: 48 → 54 active events.
  - 1 checkpoint processed: gcn:2 (EP-WXT FXT, T0 2026-09-05), 1000 s, 322 s wall: TS_g2 0.0, UL95 7.49e-7
    ph cm-2 s-1, livetime 463 s, Sun 122°, QC PASS, PROVISIONAL.
  - 5 gcn:1 checkpoints were deferred as rate_limited (FSSC slot), with a 30 s retry.
- **Continuous daemon:** started by the PI at 22:58Z (classifier blocked Claude's launch): `daemon --live --workers 8
  --interval 600`, PID 94421; log `daemon_8w.log`. Claude watches the heartbeat, disk and the parallel log. Stop with
  SIGTERM to the coordinator: in-flight items finish.
2026-11-04T23:43Z daemon stopped by Claude (two SIGTERMs; PI closing laptop). In-flight items requeued by design. Restart with the same PI command.
2026-11-05T03:18:48Z Claude: graceful stop (SIGTERM) of daemon 54254 to restart at 4 workers: swap 21.5 GB used, free disk 44->29 GB in ~2.3 h, throughput ~46/h. 8 workers x ~3.7 GB exceed RAM with other jobs.
2026-11-05T03:34:40Z Claude: daemon restarted at 4 workers (pid 80027) after the 8-worker run swapped (24.6 GB swap, disk 22 GB). Since the 8-worker restart: 69 processed (52 ok, 16 no_exposure, 1 zero counts).
2026-11-05T16:43:35Z Claude: daemon stopped (paused at the disk floor ~20 GB; PI: 'we don't have space left'). About 300 checkpoints done (208 ok, 88 no_exposure, 4 zero counts). Restart with the 4-worker command once there are >=40 GB free.

## 2026-11-08: daemon stopped (user `kill -TERM 80028`, ~17:56Z)
- Cause: its 4 workers had grown to ~80 GB (32/20/15/13 GB, mostly swapped). Swap hit 27 GB and free disk fell to ~3 GB.
  The daemon then idled under its 20 GB disk floor (heartbeat cycle 503: processed 0, claimed 0).
- Output: 474 checkpoint results for 21 GCN events, the last on 2026-11-05. The highest TS_g2 is 7.1 (gcn:15,
  500 ks bin). Nothing is notable.
- Backlog at stop: 1402 queued + 187 waiting_data R5 checkpoints, 59 ACTIVE events, ~134 lane-hours;
  166 checkpoints marked rate_limited.
- Rubin: 8 LSST diaObjects are in group 13 (6 COSMOS, 2 near Virgo; t0 MJD 61024–61136). All are held_config
  "unmapped class; no_bracket": they carry no classification, so no profile or window is assigned. None has arrived
  since 2026-11-05.
- Held events: 110 GCN as "unmapped stream", 151 ZTF as "unmapped class", 3 as t0_conflict.
- Before a restart: fix the worker memory growth (e.g. recycle workers per task) and get a PI decision on
  unclassified Rubin objects.

## 2026-12-07: PI ruling — analyze every object that arrives through Orcus, classified or not
- PI: "even if no classification is there but if they are coming through Orcus then analyze them"; window 1 yr;
  CHIME FRB and AMON neutrino alerts too ("yes 1 yr too").
- Applied as configuration only (no code change): `RubinLAT_data/state/r5_policies.json` (live root), was `{}`
  (backup `r5_policies.json.before_2026-12-07`), now `unmapped class` and `unmapped stream` = "365 d generic ladder",
  `no_bracket` = "10 d floor" (keeps a classified object's own window; unclassified objects get 1 yr through
  `unmapped class`).
- Read-only scheduler preview (`schedule --dry-run`): admitted events 59 → 319 of 323; still held: 3 t0_conflict,
  1 missing T0. Fit workload 134 → 1220 single-lane hours (cost model; excludes TS maps, downloads and refits).
  Beyond 30 d the LONG recipe (reference reproduction failed) applies; products carry NOT_VALIDATED.
- Takes effect at the next daemon restart, which still needs the worker memory fix and ≥40 GB free disk.
