# M1b run2 — MANIFEST

Generated: 2026-07-31T18:12:24Z on 6e-28-3b-95-e9-b7.wlan.lsu.edu

## Environment
```
python: Python 3.9.20
fermitools installed
astropy 6.0.1
astroquery 0.4.7
numpy 1.26.4
scipy 1.13.1
conda env: /Users/salim/anaconda3/envs/threeML
```

## Audited sources + bundle docs (SHA256)
```
4af1c6fc2d28534e67234693799ec9ffad1ac6abbc059d8b87c6b8935b39bb2f  engine/connector.py
134de5750d6edc7b0ecb65bf66526e1b7ba0e68b66d9076d3755664b64336282  engine/fetch.py
c8ceea197c4f3bce4e2a396dddfd768dc6c02336260abd55e0281fe91d1ffe8f  engine/fgl_xml.py
6291a3b32bf4d336a783430b849a0d829ed2b551c7457e040f044755a4d1ef7b  engine/prep.py
cb28caf6809fc8bef3e50cdcbab8064aff0bdc544e2356a393ae504cd46bf469  engine/profiles.py
e107bb7e504a3b4e404186913badc10f1e9658d7bab64e7bc06a2334a4f95de4  engine/regress_emptyfield.py
fa33aff75ab612b996a009962d1f0d26f61c05460890beb794f32f391d05f194  engine/regress_grb090902b.py
a71f1744ae7072b4729ade5eb947b3bf3a90fd2aeadafac3a8982eb0840338e1  engine/regress_sn2017egm.py
db00a3c2a5eff1ab43e7a1e4a674f61a3e22004078e41c8fc828ab0c7994603e  engine/rubinlat_run.py
be98e3323fdd7c707e1eab16dd98ff251259335dcb9369509a3c989c80eae36e  engine/rubinlat_search.py
6de9c85c5311b0545a07fb3fdab204406da8bb08f0164783ade72c1ffec7f3d4  engine/search_at2026wki.py
c452b1f67ef6be7ee0049a8a3e9758138eedd343ce3a9b9d5a9b5dc3865fc0ad  audits/M1b_engine/run2/SPEC.md
03484d19bd0a043872d7506877a380a24e21aabb1406c59094aad63339c400e0  audits/M1b_engine/run2/KNOWN_LIMITS.md
a727e7b3a09cffb67778f625461d1154f80c9757c76451ddf8bd3c9d296073fc  audits/M1b_engine/run2/audit_prompt.txt
b09c22bdaf25c6ddba58f598cc62ebae4d8e2da2a66543440c0f0ad5c639a486  audits/M1b_engine/run2/make_manifest.sh
```

## Helper/config dependencies (SHA256)
```
80536ed667532a93deba21396c8fced25f85d1bb9bf91a0f8a6f1addbe07e0b3  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/core.py
63d9fcf88017d0e7f664f9b475dc52229eb9434f65f01586943cc5aa7f5b0576  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/__init__.py
2ac5161854e1442141a3f01d50e6121c5d89d4a4a38f3e65bb91e89e3d417df5  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/lat_sigma_sys/data/posterior.npz
e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  /Users/salim/Desktop/Projects/LAT_Localization_Systematics/data/gll_psc_v35.fit
fcc2ed9d3aea4babc55b99beaceed1c6066049f6c7a958f86368ceeb9a124996  notes/sn2017egm_regression_target.md
804bebb96808da9f54c74cb38646856e350f12ea1680fdda0fa048753077ac62  PROJECT_BRIEF.md
6181cbfdc25af33e70457be801e6ab41554a2b3b357a513d6594bbf59820c5d2  AUDIT_PROTOCOL.md
```

## Diffuse / CALDB / IRF dependencies (SHA256)
```
2cef0173af218c6aa3d644b5a477eae00b0079d7a11d1a911f897e33fcc56285  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/gll_iem_v07.fits
db12b756f33d84153e3a3084d9833dafa68f51dbd3c2685c60c5bc9b129fa095  /Users/salim/anaconda3/envs/threeML/share/fermitools/refdata/fermi/galdiffuse/iso_P8R3_SOURCE_V3_v1.txt
808414ef6db1a8e6b7e361021499f55e3f39fb3cc2e3446530f83294de243e87  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/alias_config.fits
d8b9df1ed9f1bdb61cabfaddc4824953b1de8ee29910b7802590e075e74ce3f0  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/software/tools/caldb.config
2fee015b371b33feda646cf858f71c4c2d6071d8517c704233775cfab75d2adf  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/ea/aeff_P8R3_SOURCE_V3_FB.fits
```

## Pinned fetch inputs (SHA256)
```
1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
d0f46809f8da7833c1448fb7685613c4089d08056b47e7fbc50efc4fd7b9a075  data/fetch/GRB090902B_fresh/fetch_manifest.json
680d340adf275a5267e5ece350c2690b3ee4131ed8fd7f0fe9c95faa7e025f0d  data/fetch/SN2017egm_W2/ph_0000.fits
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits
9f15601ec9a1bb3488cfc410db90284e9cf321c62cc18681bbcb6f4058c2af2b  data/fetch/SN2017egm_W2/fetch_manifest.json
5d9a51a6610291ef3f6b764a214ead3fb5ab470ec5baa5b6ef5bab52b7bc550f  data/fetch/EMPTYFIELD2_day/ph_0000.fits
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/fetch/EMPTYFIELD2_day/ft2.fits
68750fae4b47006d4f89edb7ab5c0c11a123da54aaf39097c79c2cf9ac878344  data/fetch/EMPTYFIELD2_day/fetch_manifest.json
```

## Chain products per gated run (SHA256, complete)
```
76f31c962451e7b59e561c3d016191ee77947d50b921454d0f198098ed3c547a  data/runs/GRB090902B_r2/tsmap_nogrb.fits
f731ffc7e364a660182fd1ccbf476c9094a71b96d116175c25db447f18b24246  data/runs/GRB090902B_r2/gtmktime.fits
09ceda42f4cccba88ec973087504848838983385ec2b61f121d40033aab8a1cc  data/runs/GRB090902B_r2/model_fitted.xml
f731ffc7e364a660182fd1ccbf476c9094a71b96d116175c25db447f18b24246  data/runs/GRB090902B_r2/ft1.fits
7c8b477c7f64f84910240378f285ecb377b0380864946e4a29e834ec50bbc903  data/runs/GRB090902B_r2/model_nogrb.xml
239dad7388b7a02cb620524c52660fabef637a96bc8ae86f37e62d538ce83219  data/runs/GRB090902B_r2/rubinlat_report/report.json
213e8e2ac2965207bb7d0dcd9c4a0d9e602275edbc55c5e1e24d9b27e7ca300d  data/runs/GRB090902B_r2/gate.json
af77356ddf35aa01e0f72857e89098944087a9c440459e1a8a10254752683fa3  data/runs/GRB090902B_r2/expmap.fits
b8d6d0fffe4c6fc0414ecd0f435fd06c16a2199eaa26ffcd7653bfce5cf2c4a2  data/runs/GRB090902B_r2/model.xml
817663a5133c0c7cf7df1f4c68ecd87a5eb930ad3b3074d3ebeb150f0633c66b  data/runs/GRB090902B_r2/diffrsp.fits
07c0e177bdb2f70f742c2aa924548aa22b36e9c7665351b08508f609ee107a8e  data/runs/GRB090902B_r2/selected.fits
eef19276707d64b73c70dc41efa2da68c2c343f57ce1038baa70142ec3a7cbbc  data/runs/GRB090902B_r2/ltcube.fits
1827112d7f31af396984594f062d288133b74904ca8672162f8c4f3f86ba4ef6  data/runs/GRB090902B_r2/srcprob.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r2/ft2.fits
d49a049403992d503739fc9e6389c606c1771f5e461339b71745c65da75cf7ae  data/runs/SN2017egm_W2_r2/ccube.fits
face1823445ea1442bd567eda236693a2a633e02e2985914b29b15f4e4545f4e  data/runs/SN2017egm_W2_r2/gtmktime.fits
79c05335dd57f8bdd65cdbf8a30ac184b49832f3e37bb6eb63d940fcd9474bab  data/runs/SN2017egm_W2_r2/model_fitted.xml
db8429d3050b2b5ddf75199127b2b88436ababcd16dbe328eeefd3d0d001c7e2  data/runs/SN2017egm_W2_r2/rubinlat_report/report.json
92eea93a1f8f1f015e946ed165f50098375b7a3a6aeb596a82195626ff633e8c  data/runs/SN2017egm_W2_r2/gate.json
b6e7a29104da104001bab8a5132f0fae6b1978889d5d4d9b76a203488808c7ad  data/runs/SN2017egm_W2_r2/model.xml
4e7e926143a9edbc8f99df5dd0a6ac466fad86e9a3ee77646d13f3a53a7895fc  data/runs/SN2017egm_W2_r2/selected.fits
927c9eabf29e665394a732e45d2eb828b1ca5569fff19799ff373d8bc5ffd20d  data/runs/SN2017egm_W2_r2/ltcube.fits
ba6f6b0e3b4ae5afa31d9c65f39502ee0cd04ba308f037640f7ba3f2efb85a40  data/runs/SN2017egm_W2_r2/prep_meta.json
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/runs/SN2017egm_W2_r2/ft2.fits
ac8700c7ceded8527398568c26b6290422abc955a422f98dbfd8f60ba6fb9435  data/runs/SN2017egm_W2_r2/bexpmap.fits
61d94513aeb17366c4f64ee0c15f1f05b6bea9345dbeb41eb5c245bdf4bd1c36  data/runs/SN2017egm_W2_r2/srcmaps.fits
f4f7a6ffe111aba54e916e31da90afb0b6c628efed61800823a8f3a003cff747  data/runs/SN2017egm_W2_r2_paper/ccube.fits
224f623445876db3f02e2dd65fdf249c6fe8a2e881b49dbd020d46d8616a1850  data/runs/SN2017egm_W2_r2_paper/gtmktime.fits
4885d20bf5bfc27a46784f5269b25fbbca43a97995ff43dc7a46f5337ef11ddc  data/runs/SN2017egm_W2_r2_paper/model_fitted.xml
aa4e21dd42ad1c27f5f7c518d227577884b942cbc2bf9cff0843c13cbb58e971  data/runs/SN2017egm_W2_r2_paper/rubinlat_report/report.json
5317970b586b19691a3e8f84c1c9b0fae10af036ff91638f53fa7f0094a413f6  data/runs/SN2017egm_W2_r2_paper/model.xml
ca0a830d67e6766e8a7736e4c0c69ef3928c73b0217e890d95e7d602bb885c75  data/runs/SN2017egm_W2_r2_paper/selected.fits
f62b3db4df239fa9e33760612c1ae79e5bddf042d18321691ad4b8ad2a3a8d09  data/runs/SN2017egm_W2_r2_paper/ltcube.fits
b8c4931f0abed4adc8d023936a803dc67c5fa479ab5a352f2cfc16b4ddd4281c  data/runs/SN2017egm_W2_r2_paper/prep_meta.json
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/runs/SN2017egm_W2_r2_paper/ft2.fits
020fec19367cc60138ec6d09f7e6d3e6abaf0b6862eacbc211d278dd8ae5972d  data/runs/SN2017egm_W2_r2_paper/bexpmap.fits
c12d679358e1a150be51f2be918015b8a3378b3d6a86d5b7ccc05ccd9c8bdf74  data/runs/SN2017egm_W2_r2_paper/srcmaps.fits
61579983b6b2f2d99579d761dbf3c2bfac650c0f5a8ddc68274a65902359222d  data/runs/EMPTYFIELD2/gtmktime.fits
f30cf7039401d7908422887c4c77dccec01a8d085c729eb5eada5596112db963  data/runs/EMPTYFIELD2/model_fitted.xml
61579983b6b2f2d99579d761dbf3c2bfac650c0f5a8ddc68274a65902359222d  data/runs/EMPTYFIELD2/ft1.fits
474600ed94340fd1d9a1efe21136f2c48b5abb0e2c35a151cf58ad764596ef14  data/runs/EMPTYFIELD2/model_nogrb.xml
0ced9d3dd5cf38ca59a7b710cfa26b41fa2c38edf871048d015d63c1d206fae4  data/runs/EMPTYFIELD2/rubinlat_report/report.json
323eaf97e693aba2f0934cf9015e88872bc853f8c08528f20ca1e5a91696a057  data/runs/EMPTYFIELD2/gate.json
70ab99901b6a6994066115549d3630db1e143dc82549a89b92345eb4b9a05ec7  data/runs/EMPTYFIELD2/expmap.fits
aa8615628d797beeb1a670b85e9eddb3e41899cebe1e65dc1783439fd04f7523  data/runs/EMPTYFIELD2/model.xml
fd2650a69f7ca8750888e8fbab789bc37501c1f2b8e3a96c159f6fd71403a6c3  data/runs/EMPTYFIELD2/diffrsp.fits
94008338d126f90cf4f3cdc2de1cce862b390a99a7f7d98c558a652653981da7  data/runs/EMPTYFIELD2/selected.fits
32e6d32ccd1d8211c88ec6f9ab9590519d064412dab0965ebbf7f93442de5e0e  data/runs/EMPTYFIELD2/ltcube.fits
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2/ft2.fits
093ef20759e4751ec23afdb63d3f4435750302e37ef13e754d34044140716263  data/runs/EMPTYFIELD2_inj/tsmap_nogrb.fits
7931bc20ab1df2eb43a51934e6f6c43e49417ac3611c3f3531965980ebc11e73  data/runs/EMPTYFIELD2_inj/gtmktime.fits
e90a71d06d4511614a277b748601e07ba15a4c3bb1161aa99cab1ece5947a669  data/runs/EMPTYFIELD2_inj/model_fitted.xml
7931bc20ab1df2eb43a51934e6f6c43e49417ac3611c3f3531965980ebc11e73  data/runs/EMPTYFIELD2_inj/ft1.fits
474600ed94340fd1d9a1efe21136f2c48b5abb0e2c35a151cf58ad764596ef14  data/runs/EMPTYFIELD2_inj/model_nogrb.xml
57c1f9c140ea84d5c979092e2435399ebbb5de1028f5fe784c00127fe58dadca  data/runs/EMPTYFIELD2_inj/rubinlat_report/report.json
b72cdf824f3098ef982e2208990652af1020c951181975d4d5c9d699ee3b1fbd  data/runs/EMPTYFIELD2_inj/sim_events_0000.fits
5e77ddbd5ca138b2083af9e98626498e816bc2914b8843d6e97187d76fa51a8f  data/runs/EMPTYFIELD2_inj/expmap.fits
aa8615628d797beeb1a670b85e9eddb3e41899cebe1e65dc1783439fd04f7523  data/runs/EMPTYFIELD2_inj/model.xml
0ef3ce3239f4559fec29fa3f3be55d7c46cab10fe2804c1204d6b420d8bc6bc8  data/runs/EMPTYFIELD2_inj/diffrsp.fits
32e6d32ccd1d8211c88ec6f9ab9590519d064412dab0965ebbf7f93442de5e0e  data/runs/EMPTYFIELD2_inj/ltcube.fits
e6b60cbc07b9f0d6ab5bb3a256db2ac8b4a3c42cccce5daa8aa6f8a166192ee8  data/runs/EMPTYFIELD2_inj/srcprob.fits
36a49d466c2ccde66c471b2875ba614fd4f10d0f306d1c5f640cb69412a92eab  data/runs/EMPTYFIELD2_inj/sim_model.xml
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_inj/ft2.fits
```

## Preserved logs incl. iteration history (SHA256)
```
caecba5425c351f36161f636d91f727cfd6f0c68ffe1d630c3977bd16be90bb8  data/runs/GRB090902B_r2/regress.log
69e6a705497bdda3fdba174c1e7e8aecc34d8191b0d4f5b6c6aa913b67593547  data/runs/SN2017egm_W2_r2/regress.log
da5d41d0cfc715be8d58ac67cd4fda44b51670590d07247efe6f617bf266284b  data/runs/EMPTYFIELD2/regress_run1_theta40.log
0129ab8a65761735eef6f910e70658ce1c23a5b0353b281f0cdc5b04f912c1b9  data/runs/EMPTYFIELD2/regress.log
5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
af2132fc1f4c34c69b0b0643acf72cb6d322f1412de22a29ce5c5d4a4b4f0dd1  data/runs/SN2017egm_W2/regress_run2_ts19.9.log
f2d9897af8d5d111100119c893fefbfc155727170607fdc5912c5ca766d9d7f9  data/runs/SN2017egm_W2/gate_run2_ts19.9.json
8279dffda1b760436113126529e83b32b00c9c62f5a41f86dc398691a2f13f20  data/runs/SN2017egm_W2/regress.log
0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
b7ac1005b6c0601839799164d838265b13ea3d360d7424acdfa4c058a0e97594  data/runs/EMPTYFIELD/regress_run2_profileUL.log
3e0fe0d8c4cd8c90833b99a6dca1ab8b60f42bbf2ed3dbfaab93f2bded0b9b29  data/runs/EMPTYFIELD/regress.log
7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
7aed96e10db4d98196e1c9c4f0363cd599946339e524d35d30fc476b4d1b86c8  data/runs/GRB090902B_fresh/regress2.log
```

## Gate values (verbatim)
```json
--- data/runs/GRB090902B_r2/gate.json
{"gate": "PASS", "ts": 3164.5346041746034, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 1906.5570068359375, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "sigma_sys_deg": 0.03998016566038132, "r90_total_deg": 0.09466238373233274, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2_r2/gate.json
{"gate": "PASS", "ts": 29.15124157169339, "index": -2.4883545500597686, "fit_status": 0, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r2", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.34170574091695, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
--- data/runs/EMPTYFIELD2/gate.json
{"gate": "PASS", "ts_empty": -2.900816866713285e-07, "ul95": 8.909910697116716e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 41.27429083116033, "n_injected_analyzed": 9, "fit_status_injected": 0, "inj_flux_factor": 3.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
```

## Empty-field seed selection (reproducible)
```
grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:
coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg
(script inline in session; catalog hash pinned above)
```

## Rerun commands (cwd = repo root; each regenerates its gate.json)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python
rm -rf data/runs/GRB090902B_r2 && $PY -u engine/regress_grb090902b.py
rm -rf data/runs/SN2017egm_W2_r2 data/runs/SN2017egm_W2_r2_paper && $PY -u engine/regress_sn2017egm.py
rm -rf data/runs/EMPTYFIELD2 data/runs/EMPTYFIELD2_inj && $PY -u engine/regress_emptyfield.py
(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)
```
