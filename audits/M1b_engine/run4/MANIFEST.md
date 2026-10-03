# M1b run4 — MANIFEST

Generated: 2026-08-01T04:03:23Z on Mac.lan

## Environment
```
python: Python 3.9.20
exact builds:
astropy                          6.0.1                 py39h5b4affa_0          conda-forge
astroquery                       0.4.7                 pyhd8ed1ab_0            conda-forge
fermitools                       2.2.0                 py39h5f0296b_0          fermi
fermitools-data                  0.18                  0                       fermi
numpy                            1.26.4                py39h28c39a1_0          conda-forge
scipy                            1.13.1                py39h038d4f4_0          conda-forge
fermitools installed
astropy 6.0.1
astroquery 0.4.7
numpy 1.26.4
scipy 1.13.1
conda env: /Users/salim/anaconda3/envs/threeML
```

## Audited sources + bundle docs (SHA256)
```
15f6818ff8fad87f0439629332ad64ccfd1cb0157f01bc75853a129126e677cb  engine/connector.py
65de12157f49a9d8541b4c798d248b31b353e2c733c59a1b18964dbc5900d14e  engine/diffuse_sensitivity.py
134de5750d6edc7b0ecb65bf66526e1b7ba0e68b66d9076d3755664b64336282  engine/fetch.py
c8ceea197c4f3bce4e2a396dddfd768dc6c02336260abd55e0281fe91d1ffe8f  engine/fgl_xml.py
83a18e57a85b10fe6589a319914698deb682982b5535caa7d213fefcb3d6e878  engine/prep.py
ceff7f89e1f2fd99d1b880d531bd08df7fdd2915963576b5058e51247b401be9  engine/profiles.py
db8ba31732d3ef428a65aa4844a439b4c5727a8420568f19355cb6c5da78196f  engine/regress_emptyfield.py
cf4dcc5a5431be4c8c333a068a0d987bb0b4ebe879ff883a37c1615c67913b74  engine/regress_grb090902b.py
af4f2043ff11f1201ed2fda3ee499a2889f30ea1860ff22933092cb864ae2dfe  engine/regress_sn2017egm.py
71bce85412607db2591bed11adbe0cef399895a67c2e3f0af6744e081ddaf822  engine/rubinlat_run.py
5e02b084801b24cb052bde88c02a721d9711ec24c00f7494d146d80fa61625b9  engine/rubinlat_search.py
8b5f729cf60960bd02e0f7dbb1f358bb7a3af90998fd4083f28684867727b320  engine/search_at2026wki.py
fa6f2791a80a93a7fc79fc374f074dc5c34947e37b28ec67ef9c1dbae24b31b8  audits/M1b_engine/run4/SPEC.md
0fc0bb73d5bf33a10e2cb6d4cdb4ccb3b531bdc4bc73d9e016ae4108caf69d09  audits/M1b_engine/run4/KNOWN_LIMITS.md
89315f5c07ef7511592e0f20145808ab16e37a30ba568fdd8a227e846f76e67e  audits/M1b_engine/run4/audit_prompt.txt
16915bdbf67558a1494fbed7a8bfe95296bb224a0c5d18a160c6a7924f49c6dc  audits/M1b_engine/run4/make_manifest.sh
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
73cd88da29ce9a0f899c4fc756e0970c16597a7edf8c7d8a54f69dbc4ad636e4  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/psf/psf_P8R3_SOURCE_V3_FB.fits
a2a4166c17af6a70e86775e86bc32bc1baba82b9c50eee266161d466822b774e  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/edisp/edisp_P8R3_SOURCE_V3_FB.fits
d7c0283ebff86a383606d6a446085a942463abc37f506d5545eca16bee787e68  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/caldb.indx
b3c56d08f6979a2124213f83a7f8f653f46cb8f9613ba0079deb215265cf8325  /Users/salim/anaconda3/envs/threeML/share/fermitools/data/caldb/data/glast/lat/bcf/irf_index.fits
```

## Pinned fetch inputs (SHA256)
```
1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
8da1354b7ba91eadfb4905e162586518c003aa5f72c0174b8c737d6e23d8d41f  data/fetch/GRB090902B_fresh/ph_list.txt
d0f46809f8da7833c1448fb7685613c4089d08056b47e7fbc50efc4fd7b9a075  data/fetch/GRB090902B_fresh/fetch_manifest.json
c2f13c690c8ce52d9923ee96888ebffec624b5cc6850a24062f9f439479ef007  data/fetch/SN2017egm_W2_v2/ph_0000.fits
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/fetch/SN2017egm_W2_v2/ft2.fits
0e085548b9e11b8fb13192c992f8dbfb77f926d790f36f2072095f05107dc1b5  data/fetch/SN2017egm_W2_v2/ph_list.txt
ad3aa5a7ab195a4e0cc4ced0a87f06333623b33e0fb3cf6c3853f2ffed48d829  data/fetch/SN2017egm_W2_v2/fetch_manifest.json
5d9a51a6610291ef3f6b764a214ead3fb5ab470ec5baa5b6ef5bab52b7bc550f  data/fetch/EMPTYFIELD2_day/ph_0000.fits
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/fetch/EMPTYFIELD2_day/ft2.fits
c8e519788e1009802d4e230e395084dfaaec5a6d0078df5bbc3e0813adc20598  data/fetch/EMPTYFIELD2_day/ph_list.txt
68750fae4b47006d4f89edb7ab5c0c11a123da54aaf39097c79c2cf9ac878344  data/fetch/EMPTYFIELD2_day/fetch_manifest.json
```

## Chain products per gated run (SHA256, complete)
```
b9e9cb9e6b1ebc72e0c40e895252e9229e8d98d86ac212ed66e0db8f174e5258  data/runs/GRB090902B_r4/tsmap_nogrb.fits
71bbaae237687e8d93dc803c18e4afc92b07333256b51e43b486f5632b085420  data/runs/GRB090902B_r4/gtmktime.fits
5dc59a18daa78c8d534d394c2eb46a5dc1b3f21e916713d92b8d021377779559  data/runs/GRB090902B_r4/model_fitted.xml
71bbaae237687e8d93dc803c18e4afc92b07333256b51e43b486f5632b085420  data/runs/GRB090902B_r4/ft1.fits
bdaffd58e2c824e80ee484471a97955883a0f9210cc35d2a92f162853802b16a  data/runs/GRB090902B_r4/model_nogrb.xml
17d53453ace6d26bfd4fe67e9d801b63a724f166e1e1956731e8f52037822568  data/runs/GRB090902B_r4/rubinlat_report/report.json
4b85df5ebe3381ac76a996b4855bee6b30b79f99351553a1989fb093edfbf346  data/runs/GRB090902B_r4/gate.json
1eaf26fab40e57801e4949dd13742137e7ee4811022469cfb2aa59d12cea1637  data/runs/GRB090902B_r4/expmap.fits
16daccfc75c3b38e75b69cc5064ef844e1350100c528a346426b30216b21adc8  data/runs/GRB090902B_r4/model.xml
16692b2ce6621cad9a125c609975942c2b122be5fdfe14ff229018efd2d889bc  data/runs/GRB090902B_r4/diffrsp.fits
04f6e61f6f906babf4306f73cb07c71369c25356257cf1d5446c18138b3c1078  data/runs/GRB090902B_r4/selected.fits
2f173bcd97986bfc8c407e78ec973c839fe23b359e45a04e7f8d1cbc16f0a092  data/runs/GRB090902B_r4/ltcube.fits
d33b6d0ea5efe6852ad980e81fe3d38d32c14e16c26e2c82962a8baadd6e0f91  data/runs/GRB090902B_r4/prep_meta.json
04ed330549d0d92e72fae31add2f596a3871ca6c9857c0592225fa4d42a68819  data/runs/GRB090902B_r4/srcprob.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r4/ft2.fits
726717949d7973498e0b0b5b801b9f1901d7a15fbb0f4ac1edb1be84cb906a7b  data/runs/SN2017egm_W2_r4/ccube.fits
d3cba4e9bb81cfd67a15a9b4d372c3ca86146e19bf3268712e7b3ba2c0df275f  data/runs/SN2017egm_W2_r4/gtmktime.fits
79c05335dd57f8bdd65cdbf8a30ac184b49832f3e37bb6eb63d940fcd9474bab  data/runs/SN2017egm_W2_r4/model_fitted.xml
0e87c80ca851ecdffe66061d7f648a205877c288fb48463c3f5dd8f17d6644a6  data/runs/SN2017egm_W2_r4/rubinlat_report/report.json
7c5d3feab6055c61be84f0d563a7e7b0bfb926b19b1de7acaa0911bf609da086  data/runs/SN2017egm_W2_r4/gate.json
b6e7a29104da104001bab8a5132f0fae6b1978889d5d4d9b76a203488808c7ad  data/runs/SN2017egm_W2_r4/model.xml
6b109942a01ba9636e4df879b8f7d70a926f4004f1be90ec603e52aaddc5bf72  data/runs/SN2017egm_W2_r4/selected.fits
74d04de1d36d01e0a100ac05cae60b1fa4fc1c3ddf2b99fabafc0365d52f3565  data/runs/SN2017egm_W2_r4/ltcube.fits
4caa769967b00398187f346a4cc96173a5ed3d4ba22377242028990dd30b366b  data/runs/SN2017egm_W2_r4/prep_meta.json
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r4/ft2.fits
d2246854c282899cf5cd8c0e1b92262c700173529cc779ffe39b01b753d4a44e  data/runs/SN2017egm_W2_r4/bexpmap.fits
32992f7d4dbd120411226fb63d6a49580df7e87498a33d223bd9241e9df70308  data/runs/SN2017egm_W2_r4/srcmaps.fits
8b7222bdcccbb47f71b912696d4d73d8f80dfc0977aa012278028bbcaf3aa500  data/runs/SN2017egm_W2_r4_paper/ccube.fits
b0f2412f733e001f9a6189727f3051124edb50f4ffffc296e9edd08b1c8c6050  data/runs/SN2017egm_W2_r4_paper/gtmktime.fits
4885d20bf5bfc27a46784f5269b25fbbca43a97995ff43dc7a46f5337ef11ddc  data/runs/SN2017egm_W2_r4_paper/model_fitted.xml
50ad47bc185e51844d615f1e0c48447e04f8b85f94261beb2158bb68aaf30d61  data/runs/SN2017egm_W2_r4_paper/rubinlat_report/report.json
5317970b586b19691a3e8f84c1c9b0fae10af036ff91638f53fa7f0094a413f6  data/runs/SN2017egm_W2_r4_paper/model.xml
740a4708cf3ae03a63aafe400c44700022bf5158115d1f01f3b438b5178f99f2  data/runs/SN2017egm_W2_r4_paper/selected.fits
65fcea43aed19e4db50b51c248a62cc47106a128f71b4bcb0ebda19266c1706c  data/runs/SN2017egm_W2_r4_paper/ltcube.fits
2d7578986b1caa547f0b49f6360ef051309eafe6cf02c979318a44a405f432f0  data/runs/SN2017egm_W2_r4_paper/prep_meta.json
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r4_paper/ft2.fits
017c82acc952f4bbc12a3200040a0f68d686cbc004b5f5c842959b3884e69c06  data/runs/SN2017egm_W2_r4_paper/bexpmap.fits
fc5f8646df8ecbb31bdc4fe61574ab5af89c32b246e8bfa65b8f7518c737e1ad  data/runs/SN2017egm_W2_r4_paper/srcmaps.fits
bc830d860c292aedcaf53676b7bd386cb44e727cd975be8ab78cb641b0df8eca  data/runs/EMPTYFIELD2_r4/gtmktime.fits
6aa5386621f1134591cb4d09b731f3ee074f9ba78ad635a06367bd18d3f5b41b  data/runs/EMPTYFIELD2_r4/model_fitted.xml
bc830d860c292aedcaf53676b7bd386cb44e727cd975be8ab78cb641b0df8eca  data/runs/EMPTYFIELD2_r4/ft1.fits
bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r4/model_nogrb.xml
9f382ebe253044b20c0d99e5d7c42a2f5693dbd3e0e78f88c293f639989cdd3f  data/runs/EMPTYFIELD2_r4/rubinlat_report/report.json
46f0727a31fd79b7e8ce0b1e33361ac4089409b4c8daca4a2953645a41806057  data/runs/EMPTYFIELD2_r4/gate.json
ab8d513f0b9203355b0ae98c59cf00b402145e6c3c756cff4a45eaa5fa4b3340  data/runs/EMPTYFIELD2_r4/expmap.fits
d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r4/model.xml
f724e5d4cca0995709b4d9510e1f40d4de4c425e879b2d33294e86af3326abca  data/runs/EMPTYFIELD2_r4/diffrsp.fits
2432a2f8be41d230f78b7ecdb6bf9ae22deba27da3619e695a30abc12ccba0db  data/runs/EMPTYFIELD2_r4/selected.fits
10c4676faf3cc01c52f68dc4b21acd1efb6b6434bc3aa0216a74989d81e353f4  data/runs/EMPTYFIELD2_r4/ltcube.fits
66afac52cb96a9fc669666af264974a33f386e7467d1d65f39bddfb80e12de7c  data/runs/EMPTYFIELD2_r4/prep_meta.json
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r4/ft2.fits
4ba8229ca3c11e6da4ba5867e8f12673baa62f0939a6e54667b744ff0c3e06a9  data/runs/EMPTYFIELD2_r4_inj/tsmap_nogrb.fits
9dc3c54f7d73f63f7c58f167bf99dbd2f911fa94b936c1637168df0bb461e3aa  data/runs/EMPTYFIELD2_r4_inj/gtmktime.fits
6ae3c07827620087a71e7a0d572e3d3b81dde6beb29c958e04da01c061117917  data/runs/EMPTYFIELD2_r4_inj/merged_raw.fits
5a09472bea6a8074c78eb76f7892cc4997d1bb8632eb3e6ada1f4ea049e01606  data/runs/EMPTYFIELD2_r4_inj/model_fitted.xml
9dc3c54f7d73f63f7c58f167bf99dbd2f911fa94b936c1637168df0bb461e3aa  data/runs/EMPTYFIELD2_r4_inj/ft1.fits
bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r4_inj/model_nogrb.xml
7f2c5f1f3efd37ac7605ee6ba305ea76fa4214e0aeedb67a09f44fc4a12833f2  data/runs/EMPTYFIELD2_r4_inj/rubinlat_report/report.json
b420a2b608f079f440f42357b4eabba667fa569219bfdd5e0396d89851aedbea  data/runs/EMPTYFIELD2_r4_inj/sim_events_0000.fits
75d186cf3d8c7c6a2538eec69668823a3ae56b9f20664594893c7c1a71cc569d  data/runs/EMPTYFIELD2_r4_inj/expmap.fits
d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r4_inj/model.xml
f2946c33d572cb8d02f2d95b7d95d35dd6c8f3987a522756478d1e8c3a2039a8  data/runs/EMPTYFIELD2_r4_inj/diffrsp.fits
957186e8438528509f887f9c046e97a7d351f238378847747196c4e75defd629  data/runs/EMPTYFIELD2_r4_inj/selected.fits
10c4676faf3cc01c52f68dc4b21acd1efb6b6434bc3aa0216a74989d81e353f4  data/runs/EMPTYFIELD2_r4_inj/ltcube.fits
66afac52cb96a9fc669666af264974a33f386e7467d1d65f39bddfb80e12de7c  data/runs/EMPTYFIELD2_r4_inj/prep_meta.json
a66fd6381a53b46cdf28c72a00f9795f99baaa1866fad98be3a8a5922bb562aa  data/runs/EMPTYFIELD2_r4_inj/srcprob.fits
e3aad5b82e7c4de57ba38f713fe92a0b31de85e364bee5ce66f674cef61f06a7  data/runs/EMPTYFIELD2_r4_inj/sim_model.xml
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r4_inj/ft2.fits
```

## Preserved logs incl. iteration history (SHA256)
```
a9271695e3d58d0d5fca0fcbfe781ccc0ee2128453c7358ffc681b16a683f87a  data/runs/GRB090902B_r4/regress.log
4217aac33ce81afd19833177a41a0253ef0b744ae9a9491a74f757f3fca0dae8  data/runs/SN2017egm_W2_r4/regress.log
bbd2cf81c44abff78064a8b2908bc06d5ce8df28c298992b5406b871d3d0c675  data/runs/EMPTYFIELD2_r4/regress.log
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
--- data/runs/GRB090902B_r4/gate.json
{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2_r4/gate.json
{"gate": "PASS", "ts": 28.874819394906808, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false, "error_ok": true}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false, "error_ok": true}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.04675944623159, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
--- data/runs/EMPTYFIELD2_r4/gate.json
{"gate": "PASS", "ts_empty": -1.0309520348528167e-07, "ul95": 9.059368740062083e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 62.86353236564844, "n_injected_analyzed": 11, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 1.6295519661130654e-06, "error": 0.0063090061603211355, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "fit_quality_injected": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 245.12911574581145, "error": 113.16493581147733, "min": 1e-06, "max": 1000000.0, "at_bound": false, "error_ok": true}, {"source": "EMPTYFIELD2", "param": "Index", "value": -2.1442419780699153, "error": 0.319287682568894, "min": -5.0, "max": -1.0, "at_bound": false, "error_ok": true}], "nuisance_at_bound": [], "bad_errors": [], "covariance_available": true, "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": true, "ul_frac": 0.95, "ul_flux": 9.059368740062083e-07, "ul_value": 90.64759756570591, "ul_trapz": 93.78427011050876, "ul_spl": 90.64759756570591, "peak_fitstatus": 0, "peak_value": 1.6295519661130654e-06, "peak_dvalue": 0.0063090061603211355, "peak_loglike": -143.0288276883701, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 59.49763242130483, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 42.12829657929673, "flux_emin": 100, "flux_emax": 100000}, "ul_reference_index": 2.0, "sim_index": 2.0, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
```

## Empty-field seed selection (reproducible)
```
grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:
coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg
(script inline in session; catalog hash pinned above)
```

## RERUN.sh (the audit invocation itself, hashed)
\`\`\`
206d04429095debdc95a712506f1efff8539f9a077bddb126c55bf0073719fcc  audits/M1b_engine/run4/RERUN.sh
\`\`\`

## Rerun commands (cwd = repo root; each regenerates its gate.json)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python
rm -rf data/runs/GRB090902B_r4 && $PY -u engine/regress_grb090902b.py
rm -rf data/runs/SN2017egm_W2_r4 data/runs/SN2017egm_W2_r4_paper && $PY -u engine/regress_sn2017egm.py
rm -rf data/runs/EMPTYFIELD2_r4 data/runs/EMPTYFIELD2_r4_inj && $PY -u engine/regress_emptyfield.py
(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)
```
