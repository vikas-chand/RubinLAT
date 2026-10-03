# M1b run3 — MANIFEST

Generated: 2026-07-31T19:00:11Z on 6e-28-3b-95-e9-b7.wlan.lsu.edu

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
134de5750d6edc7b0ecb65bf66526e1b7ba0e68b66d9076d3755664b64336282  engine/fetch.py
c8ceea197c4f3bce4e2a396dddfd768dc6c02336260abd55e0281fe91d1ffe8f  engine/fgl_xml.py
83a18e57a85b10fe6589a319914698deb682982b5535caa7d213fefcb3d6e878  engine/prep.py
ceff7f89e1f2fd99d1b880d531bd08df7fdd2915963576b5058e51247b401be9  engine/profiles.py
f345ff666a1deaa3f698a145065a861a4c22e38bf6517d7ca6ce8fb133997f81  engine/regress_emptyfield.py
07edc1ffab347c53d1188c4f93ecc8bc40b2603e50b64799960aa369a6968b4b  engine/regress_grb090902b.py
eab9c546e7e394975a7a1101dfdff9a7e91f11ace99b807797bb18013ac3e26f  engine/regress_sn2017egm.py
71bce85412607db2591bed11adbe0cef399895a67c2e3f0af6744e081ddaf822  engine/rubinlat_run.py
0bfd4b45353d0b86a3f6afbfd8c19cedf31c1e8a90aba9d32ab1eeba28b6cdf3  engine/rubinlat_search.py
8b5f729cf60960bd02e0f7dbb1f358bb7a3af90998fd4083f28684867727b320  engine/search_at2026wki.py
a2bc719f2fe2ea7544ee768caededf36fb81245dd8d727c401e7aaabf8e14589  audits/M1b_engine/run3/SPEC.md
33cc2e70e319babcc98a20e199d8670dd0d56ef13396dd876107e202f6573a78  audits/M1b_engine/run3/KNOWN_LIMITS.md
2156ee65f16846d430d6171a2844aaf4f4f19fe14ad36549228f90c80c060592  audits/M1b_engine/run3/audit_prompt.txt
c34b8d435d47ef1deba836bf755cf5ee200de69d988a98460f727d7bfad50db4  audits/M1b_engine/run3/make_manifest.sh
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
71aa946a489b010990bf508ee813f76fd6990b35250098cedfa6ee35eaf50998  data/runs/GRB090902B_r3/tsmap_nogrb.fits
1c2a5faeb4fbd61983b30a612c856bd167f2a0a7f1ea31deebe2cfe7a3bb04e6  data/runs/GRB090902B_r3/gtmktime.fits
5dc59a18daa78c8d534d394c2eb46a5dc1b3f21e916713d92b8d021377779559  data/runs/GRB090902B_r3/model_fitted.xml
1c2a5faeb4fbd61983b30a612c856bd167f2a0a7f1ea31deebe2cfe7a3bb04e6  data/runs/GRB090902B_r3/ft1.fits
bdaffd58e2c824e80ee484471a97955883a0f9210cc35d2a92f162853802b16a  data/runs/GRB090902B_r3/model_nogrb.xml
95165893b2fe68a9e6d8a2c3b2f4d599b0ca253915e66ee841d571db7520892b  data/runs/GRB090902B_r3/rubinlat_report/report.json
e874a469ebe7dc186071775432323e597cd011dc7b890fdb56044a23922628cd  data/runs/GRB090902B_r3/gate.json
bcb708f006ef798882aaf310a187f73704088cf491691ed6c71fcebfac99f065  data/runs/GRB090902B_r3/expmap.fits
16daccfc75c3b38e75b69cc5064ef844e1350100c528a346426b30216b21adc8  data/runs/GRB090902B_r3/model.xml
f35007a11a31f8ca20ed6c8839b80dfa3268c85af37afcc28e5737ef98da7fea  data/runs/GRB090902B_r3/diffrsp.fits
442282df4dda436e23497dedebbba10d0f968abe9d861c4474d7f205cc88a4f2  data/runs/GRB090902B_r3/selected.fits
e08e6c9c94e413716e15d7204ae1b6001fffcb80c80e5fa59ac551dd1a70d88b  data/runs/GRB090902B_r3/ltcube.fits
64b0c3461dc7d6028894e67238b36f288d48fda9af92d512857e48b1fdbbd55d  data/runs/GRB090902B_r3/prep_meta.json
fbc0f9a473000fd8ab1d875f32c6fb48eb3391b21ba1fdbc4bce07d91bb0cedd  data/runs/GRB090902B_r3/srcprob.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/runs/GRB090902B_r3/ft2.fits
72bf9236702600d36b5b9cbb5639dae4738411a68305e0b9289b8cd8b57fdca4  data/runs/SN2017egm_W2_r3/ccube.fits
1cb343b6be86857cc927a1108da17be84cbedc14381bdb31595883424fcd3a8c  data/runs/SN2017egm_W2_r3/gtmktime.fits
79c05335dd57f8bdd65cdbf8a30ac184b49832f3e37bb6eb63d940fcd9474bab  data/runs/SN2017egm_W2_r3/model_fitted.xml
bf92764ccda20d76cc728f696022eff5913d14d105cde3fe53b0aa20418ca64a  data/runs/SN2017egm_W2_r3/rubinlat_report/report.json
adf7f54d02a84dd2430ac8c9b62f46c53b72da31841070ab9f27ff70a1e67be9  data/runs/SN2017egm_W2_r3/gate.json
b6e7a29104da104001bab8a5132f0fae6b1978889d5d4d9b76a203488808c7ad  data/runs/SN2017egm_W2_r3/model.xml
646669aa1da7d7cf4c39cce1eb76378c62b907b6518bc091c8c75489c5ab4da6  data/runs/SN2017egm_W2_r3/selected.fits
efec10c82abdf7a1bd4c248d82503afb220141d6b748073329c2704acb94a48b  data/runs/SN2017egm_W2_r3/ltcube.fits
aa9b21107be6344d934b6b9ebcc55905e92664a018edd3ae3123368c4beda8d1  data/runs/SN2017egm_W2_r3/prep_meta.json
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r3/ft2.fits
ae5efeb4ba2b2183fb7aa540fd8e5cb48a7f1e57400a0ca4428d8ccb4716b0ac  data/runs/SN2017egm_W2_r3/bexpmap.fits
931cc382a317aea6175d9dee8cd7e95699ee3cb23f165d677c34b06ee7818131  data/runs/SN2017egm_W2_r3/srcmaps.fits
6dfbdadc5be9f4346cfc21ad5172ed13ef0ae1c16770e60d39d78df7faed3beb  data/runs/SN2017egm_W2_r3_paper/ccube.fits
e9aef304b9fab4dab0662ce2f74bb9791b115600b4815309166719412fb00a52  data/runs/SN2017egm_W2_r3_paper/gtmktime.fits
4885d20bf5bfc27a46784f5269b25fbbca43a97995ff43dc7a46f5337ef11ddc  data/runs/SN2017egm_W2_r3_paper/model_fitted.xml
a9f4eb6929fd070f892a3d6ae38e56acd4de329647d5d800197cac51ce81e2e8  data/runs/SN2017egm_W2_r3_paper/rubinlat_report/report.json
5317970b586b19691a3e8f84c1c9b0fae10af036ff91638f53fa7f0094a413f6  data/runs/SN2017egm_W2_r3_paper/model.xml
6fb1490db3927faa21910b74eea9495b6bc3ddf50fd2c47a29c66e562c3ab5cb  data/runs/SN2017egm_W2_r3_paper/selected.fits
1d4894e4b3de07e38dae77f020943dd74aaeda8b416cdceb9d39b0ec02a69f56  data/runs/SN2017egm_W2_r3_paper/ltcube.fits
495aaaad32834be7e522addfe7f770bab2c04c4793487936b5a99248672c9758  data/runs/SN2017egm_W2_r3_paper/prep_meta.json
d4cb963010f36a8bf61b880a2f4f0b867e035df70197f556760f7f4b4e3e6079  data/runs/SN2017egm_W2_r3_paper/ft2.fits
cec307d31c19824c0c6133266355dbbd4af963b2869e3fe66ced4af45c22b30e  data/runs/SN2017egm_W2_r3_paper/bexpmap.fits
972a5dc37ba3423f28e7c290ce6eea96c033def8ddc0013318bf7dbf89064637  data/runs/SN2017egm_W2_r3_paper/srcmaps.fits
53e9a8142cd916ddc383ff8f4b5f418706ea1e415caf186b54d61de302bea1ed  data/runs/EMPTYFIELD2_r3/gtmktime.fits
36350c082950a9a4e18721729781f36b5f30e15198b33a15f65ab5ff6819445f  data/runs/EMPTYFIELD2_r3/model_fitted.xml
53e9a8142cd916ddc383ff8f4b5f418706ea1e415caf186b54d61de302bea1ed  data/runs/EMPTYFIELD2_r3/ft1.fits
bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r3/model_nogrb.xml
a30bff42d3cea5f35cae3dd5de0a85e8a8c36ef4ce781343bfebec5e82644e81  data/runs/EMPTYFIELD2_r3/rubinlat_report/report.json
e4c12b7ce0da5975fe921cc15071fa0831313df9103b4262044d03a962c476c3  data/runs/EMPTYFIELD2_r3/gate.json
edd5337f6dbb3eada2780f2c1c6fc72a79fa8a41bfac022b89d07c02837d5059  data/runs/EMPTYFIELD2_r3/expmap.fits
d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r3/model.xml
ef66bc515d7ce06c1c43d64b151374a2e56f289ffb87195c29ecb5413d964c98  data/runs/EMPTYFIELD2_r3/diffrsp.fits
8faa3b3c85198f8067a833dd4c3e5380db7658a54877dd250ca079ac3d9e90e1  data/runs/EMPTYFIELD2_r3/selected.fits
6848a1ba6cfab262f10b34d437ff2c46ca256a1b701fc8e20b61bffbd49477e8  data/runs/EMPTYFIELD2_r3/ltcube.fits
d42cfaa1bd8d7160499513360fb946caf19578a689965a5bf9a8a541690ceaa7  data/runs/EMPTYFIELD2_r3/prep_meta.json
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r3/ft2.fits
2fd0348b2e9cd7530b41ce6462b43c7267b7a0b4b82d69b67f93d56fb2be9a43  data/runs/EMPTYFIELD2_r3_inj/tsmap_nogrb.fits
847f30ea1c564342b3fc05234793fb3e959158c84dc744df38ee27415c049808  data/runs/EMPTYFIELD2_r3_inj/gtmktime.fits
2a7d39ab7fb680a576f0527f441a2b955514d1cba4a9c5128e47d92e35df1412  data/runs/EMPTYFIELD2_r3_inj/merged_raw.fits
58f4363d4228c56dae13e083bae6a79a2f62263e6a64aa861fc269fc09e6ee79  data/runs/EMPTYFIELD2_r3_inj/model_fitted.xml
847f30ea1c564342b3fc05234793fb3e959158c84dc744df38ee27415c049808  data/runs/EMPTYFIELD2_r3_inj/ft1.fits
bb99f34ec95fce1f7fe8c30836564f07a6af8bfa99c58a48233857a0500bcdcf  data/runs/EMPTYFIELD2_r3_inj/model_nogrb.xml
cff7939a0b749c43b980822d6cb3b9ad2f873b01193b4af8dd969a9cc46280f7  data/runs/EMPTYFIELD2_r3_inj/rubinlat_report/report.json
d53682837707307cb4b3f4bdb753758698097b35644edd647a7127bcef7d0a4c  data/runs/EMPTYFIELD2_r3_inj/sim_events_0000.fits
5c669796d3c4804d5772247c209d87060937ebc9c889a17cabe45fb11303156a  data/runs/EMPTYFIELD2_r3_inj/expmap.fits
d32a29b2a2161a9b24d20f4b1ddbf67a263e1a87d47451fb18335f6835a8ea4f  data/runs/EMPTYFIELD2_r3_inj/model.xml
2369c8a73563e533e02af94634c89610e9ee7b327da1593cd5832f0fe97e62ea  data/runs/EMPTYFIELD2_r3_inj/diffrsp.fits
66a0a8485db3dc53fce8fffc8b83faa56067be7f4cf95e8e99ddcf9a6b15f819  data/runs/EMPTYFIELD2_r3_inj/selected.fits
6848a1ba6cfab262f10b34d437ff2c46ca256a1b701fc8e20b61bffbd49477e8  data/runs/EMPTYFIELD2_r3_inj/ltcube.fits
d42cfaa1bd8d7160499513360fb946caf19578a689965a5bf9a8a541690ceaa7  data/runs/EMPTYFIELD2_r3_inj/prep_meta.json
ac37fd2b1cd45d74955c4478d9fea0fd6c68d980304ebf1657690eded5dff4f0  data/runs/EMPTYFIELD2_r3_inj/srcprob.fits
1643309d18bf9cfff526cc30c810d7adf8ca8a1542e0a3f74af4beafe959ed38  data/runs/EMPTYFIELD2_r3_inj/sim_model.xml
baa37957e6b815d1e2db41058abd63f297326e23980eedf6400042a8edc84d4f  data/runs/EMPTYFIELD2_r3_inj/ft2.fits
```

## Preserved logs incl. iteration history (SHA256)
```
5ea0fc74dcf3b35e8b6798720c6a382de80bc10ceece6ed6773591e36a9fe8df  data/runs/GRB090902B_r3/regress_boundmetric_v1.log
adbf6247d4eba1a361183810ea89b1b3a06c4d1091ae122f18ff98b7c41bcaae  data/runs/GRB090902B_r3/regress.log
9c6bb6b58d9327a9ee5d844cce50199a08bbc8d43f0d2f06b78fabc513616988  data/runs/SN2017egm_W2_r3/regress_boundmetric_v1.log
da54ad54488ca52a54cf14edfda8ee265b82a33980c9eee7db5d8e8ee6e2e3c3  data/runs/SN2017egm_W2_r3/regress.log
be498067f0364d666818c938ff69916fda418e3549e0b120eaf0090c51dfb255  data/runs/EMPTYFIELD2_r3/regress_boundmetric_v1.log
f43958cd78396a2bc9e8939023354d45af697c7ad88b4c81f0c75a95dfb8ad1d  data/runs/EMPTYFIELD2_r3/regress.log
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
--- data/runs/GRB090902B_r3/gate.json
{"gate": "PASS", "ts": 3279.785282101896, "ts_threshold": 1000.0, "fit_status": 0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 3280.220947265625, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "fit_quality": {"ret_code": 0, "free_params": [{"source": "GRB090902B", "param": "Prefactor", "value": 7007.993889029016, "error": 477.4975553262191, "min": 1e-06, "max": 1000000.0, "at_bound": false}, {"source": "GRB090902B", "param": "Index", "value": -1.8988692643237854, "error": 0.04614017992266977, "min": -5.0, "max": -1.0, "at_bound": false}], "nuisance_at_bound": [], "bound_tol_rel": 0.01}, "sigma_sys_deg": 0.036810219287872314, "r90_total_deg": 0.08854360456745133, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2_r3/gate.json
{"gate": "PASS", "ts": 29.15124157169339, "index": -2.4883545500597686, "fit_status": 0, "fit_quality": {"ret_code": 0, "free_params": [{"source": "4FGL J1008.1+4706", "param": "Prefactor", "value": 3.857827642634011, "error": 3.3848017690119936, "min": 0.0001, "max": 10000.0, "at_bound": false}, {"source": "GalDiffuse", "param": "Prefactor", "value": 0.4078194244002814, "error": 0.34088967469332054, "min": 0.1, "max": 10.0, "at_bound": false}, {"source": "IsoDiffuse", "param": "Normalization", "value": 1.553454421390497, "error": 0.23102544516824394, "min": 0.01, "max": 100.0, "at_bound": false}, {"source": "SN2017egm", "param": "Prefactor", "value": 0.8212361733086324, "error": 0.23130588664130655, "min": 1e-06, "max": 1000000.0, "at_bound": false}, {"source": "SN2017egm", "param": "Index", "value": -2.4883545500597686, "error": 0.33927187327271263, "min": -5.0, "max": -1.0, "at_bound": false}], "nuisance_at_bound": [], "bound_tol_rel": 0.01}, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051], "profile": "SN-r3", "profile_overrides": {}, "paper_recipe_crosscheck": {"ts": 30.34170574091695, "index": -2.6794649324526887, "fit_status": 0, "overrides": {"gal_norm": 0.89, "free_radius_deg": 0.0, "free_sources": ["4FGL J1015.0+4926"]}}}
--- data/runs/EMPTYFIELD2_r3/gate.json
{"gate": "PASS", "ts_empty": -1.6375664927181788e-05, "ul95": 7.074242693076412e-07, "ul_method": "bayesian_calc_int_95", "ul_status": "ok", "fit_status_empty": 0, "ts_injected": 40.184588497190816, "n_injected_analyzed": 7, "fit_status_injected": 0, "inj_flux_factor": 3.0, "fit_quality_empty": {"ret_code": 0, "free_params": [{"source": "EMPTYFIELD2", "param": "Prefactor", "value": 0.00030698301670151033, "error": 0.15260401753232264, "min": 1e-06, "max": 1000000.0, "at_bound": false}, {"source": "EMPTYFIELD2", "param": "Index", "value": -1.3985236505923861, "error": 220.9363917933221, "min": -5.0, "max": -1.0, "at_bound": false}], "nuisance_at_bound": [], "bound_tol_rel": 0.01}, "ul_diagnostics": {"all_frozen": false, "ul_frac": 0.95, "ul_flux": 7.074242693076412e-07, "ul_value": 113.46992960953062, "ul_trapz": 117.38073050547838, "ul_spl": 113.46992960953062, "peak_fitstatus": 0, "peak_value": 0.0013152855692636248, "peak_dvalue": 0.2876328732189103, "peak_loglike": -143.02888213949234, "prof_ul_frac1": 0.95, "prof_ul_dlogL1": -1.920729410347062, "prof_ul_value1": 73.56489130646278, "prof_ul_frac2": 0.8999999999999999, "prof_ul_dlogL2": -1.3527717270477064, "prof_ul_value2": 51.93198594396812, "flux_emin": 100, "flux_emax": 100000}, "seed": {"ra": 354.0, "dec": -11.75, "nearest_4fgl_deg": 4.375}}
```

## Empty-field seed selection (reproducible)
```
grid search maximizing distance to nearest 4FGL-DR4 source, |b|>40:
coarse 2-deg grid then 0.25-deg refinement -> (354.0, -11.75), 4.375 deg
(script inline in session; catalog hash pinned above)
```

## RERUN.sh (the audit invocation itself, hashed)
\`\`\`
7e0650496c08063811ff1dcce27b47c27c29be0abcd10c9b387323d4b18747c5  audits/M1b_engine/run3/RERUN.sh
\`\`\`

## Rerun commands (cwd = repo root; each regenerates its gate.json)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python
rm -rf data/runs/GRB090902B_r3 && $PY -u engine/regress_grb090902b.py
rm -rf data/runs/SN2017egm_W2_r3 data/runs/SN2017egm_W2_r3_paper && $PY -u engine/regress_sn2017egm.py
rm -rf data/runs/EMPTYFIELD2_r3 data/runs/EMPTYFIELD2_r3_inj && $PY -u engine/regress_emptyfield.py
(fetch dirs under data/fetch/ are the pinned inputs and must NOT be deleted)
```
