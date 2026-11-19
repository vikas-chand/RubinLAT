# Brief C1: safe disk cleanup for the live run (PI-approved "Safe cleanup", 2026-11-05)

The live follow-up daemon is running and its 20 GB disk floor has been reached (19 GB free). The PI approved
deleting only regenerable files that our own build and verification rounds generated. W =
`/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline`.

## Delete only these
1. **Fermitools working FITS, matched by exact basename**, inside these scratch folders and nowhere else (all under
   `W/RubinLAT_data/test_tmp_phase3/`): parallel_p1, parallel_p2, tsmaps_p3, xrtpages_p4, xrtpages_p4_verify, p4b,
   p4b_verify, docs_d1_verify, round13_replay, ebl_study, ebl_verify.
   - Basenames: srcmaps.fits, ft2.fits, sc.fits, sc_0000.fits, sc0.fits, sc1.fits, bexpmap.fits, expmap.fits,
     ltcube.fits, ph.fits, ph_0000.fits, gtmktime.fits, selected.fits, joined.fits, joined_ft2.fits,
     corrected_ft2.fits, bad.fits, diffrsp.fits.
   - Keep every other file: TS maps, counts maps and cubes (ccube.fits, cube.fits, counts.fits), PSF files, all
     JSON/CSV/MD/HTML/PNG/PDF/XML/logs, and anything a product record or page references. If a file of a listed
     basename is referenced by a product record or page (grep the records and pages for its path), keep it and list
     it.
2. **`W/docs/_build/`**, the generated Sphinx output, rebuildable with the command in README.md.

## Rules
- First write the manifest of every file to delete (size, path, sha256 for files under 50 MB, size only above) to
  `W/RubinLAT_data/test_tmp_phase3/cleanup_c1/MANIFEST.txt`. Then delete exactly those files, using explicit
  literal paths read from the manifest, never a glob or a shell variable in a delete command.
- **Never touch the live root areas:** `W/RubinLAT_data/{state,r5_runs,r5_data,r5_products,products,site,runs,fetch,product_work,logs,catalogs}`.
  Never touch any process.
- No network, no git.

## Report
`cleanup_c1/REPORT.md`, first line `C1: DONE|PARTIAL; files deleted N; bytes freed B; kept-by-reference K`. Record
the free disk before and after (`df -g`).
