# Results gallery

<a href="_static/gallery/index.html">Open the pipeline's XRT-style event index</a>.

This is the **P4b re-render**, copied from `RubinLAT_data/test_tmp_phase3/p4b/site/`. It contains six rendered event directories and five indexed identities. Every result below is archival, test or scratch. There are no live results. FINAL labels describe the stored acquisition evidence.

| Event | Provenance | Available entry |
|---|---|---|
| SN 2017egm | Archival replay | <a href="_static/gallery/SN2017egm/index.html">Event products</a> |
| AT 2026nlu | Test run: stored phase-2 demonstration | <a href="_static/gallery/AT2026nlu/index.html">Event products</a> |
| AT 2026kyv | Test run: stored coincidence query | <a href="_static/gallery/AT2026kyv/index.html">Event products</a> |
| GRB261010A_C5 | Archival replay: round 5 | <a href="_static/gallery/data/grb_replay/r5_products/73405e619ed2692feb0b2d11/index.html">Event products</a> |
| GRB261010A_P3 | Test on archival data: P3 real check | <a href="_static/gallery/data/real_p3/r5_products/bc5b6d27cce71644cae163de/index.html">Event products</a> |
| AT2026nlu_check | Scratch run, absent from the pipeline index (V-P4b-02) | <a href="_static/gallery/AT2026nlu_check/index.html">Stored scratch pages</a> |

The pipeline generates the per-event pages and their product links. D1 does not create a separate event-page generator. Its copy script preserves files and adds documentation provenance banners. It rewrites the existing About anchors to the [product guide](products/index.md). Missing products remain labelled as missing.

D1b publishes repository-relative provenance paths. A path under `local-audit/` denotes a **local audit file, not published**. The <a href="publication_manifest.json">publication manifest</a> records original and published hashes for rewritten files. Each download archive includes `PUBLICATION_MANIFEST.json` with member hashes. Checksums inside the original scientific records continue to identify their frozen inputs. FITS HISTORY paths are normalized; FITS data bytes, scientific numbers and figure bytes are preserved.

## Refresh the frozen copy

From the worktree root:

```bash
python3 docs/_ext/copy_gallery.py
python3 docs/_ext/prepare_examples.py
python3 -m sphinx -W --keep-going -b html docs docs/_build/html
```

The script pins the approved P4b source. It has no live-root fallback and never calls the pipeline renderer. A later publication snapshot needs an explicitly reviewed source change before copying. Re-execute the notebook if its stored inputs change.

The gallery's event links open the actual pipeline pages, with plot thumbnails, navigation and downloads. See [Position](products/position.md) for the available quiet cumulative decade map. No separate quiet-event decade fixture exists in this export.
