# Provenance and revisions

The gallery is a frozen copy of `RubinLAT_data/test_tmp_phase3/p4b/site/`. Its `data/live/` directory is a historical export name. It is not the active live root. No live result is included in D1.

Product records retain inputs, settings, creation time, hashes and file inventories. R5 additionally records the plan, acquisition evidence, science digest and predecessor record. A `current.json` pointer selects a record; old `rN` directories retain history. Records from different recipes or data revisions should not be combined without checking those identities.

P4b assigns individual product pages the selected record revision. Event and Data pages use a persistent event-site revision. An assembled R5 light curve uses that same site counter; a legacy LIGHTCURVE page uses its own record revision. Changing an older selected record, adding a product, withdrawing one, or reaching a new checkpoint can advance the site counter. A pure re-render leaves it unchanged.

The documentation copy changes only HTML presentation: it adds provenance banners and redirects About links. Scientific files and ZIP/tar bundles remain byte-identical. `docs/gallery_manifest.json` records source and copied hashes. `docs/figures_manifest.json` records the selected guide figures. The {download}`build report <../_static/BUILD_REPORT.md>` gives the full inventory.

## Known presentation gaps

V-P4b-01: R5 headers show a checkpoint lower bound instead of the full available data horizon. Read `evidence.ft1_horizon` and `evidence.ft2_horizon` in the record.

V-P4b-02: the pipeline index omits `AT2026nlu_check`, although its pages exist. The documentation gallery page links this scratch fixture separately. The copied pipeline index is preserved.
