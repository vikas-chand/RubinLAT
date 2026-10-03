# M1b run1 — MANIFEST

Generated: 2026-07-31T17:21:35Z on 6e-28-3b-95-e9-b7.wlan.lsu.edu

## Environment
```
python: Python 3.9.20
fermitools: installed (no __version__)
astropy: 6.0.1
astroquery: 0.4.7
numpy: 1.26.4
conda env: /Users/salim/anaconda3/envs/threeML
FERMI refdata: share/fermitools/refdata (gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt)
4FGL catalog: ../LAT_Localization_Systematics/data/gll_psc_v35.fit (DR4)
```

## Audited sources (SHA256)
```
aa9394062d30cffaae70b11fd1586a3302fc6ee018226ab3284887fc02f3b579  engine/connector.py
db564bbf6d417f965a64557b4ce85f03a4a944f183134d1e39fd00f918b68109  engine/fetch.py
e2a918399b466596504e10f1583c540f494e7dc1c9cdd1a5140797325fc0d5b2  engine/prep.py
8e364685c4473f1723b2469b000e581a0316bc458515edc85a8bc0cc9be5cde0  engine/regress_emptyfield.py
3c0d050bccfa118de40544081dfd446124149bd83afc930eeba710dd5cf691fa  engine/regress_grb090902b.py
8da14d4baedfb99c84f02702de883c6965675988ff9193c8b51d3e9f07029efa  engine/regress_sn2017egm.py
fb6b2dc8b4e54894b3c4914ec69b4df4ebefc9091fc30a4aea33100eddf0ac61  engine/rubinlat_run.py
0eed1a8535fa29042a553be46786ee04fc04c4be2fdca3949ccbd36f97afab67  engine/rubinlat_search.py
6de9c85c5311b0545a07fb3fdab204406da8bb08f0164783ade72c1ffec7f3d4  engine/search_at2026wki.py
f503d891ed8e6bb848807c6de2bf8b52d8493c1a359e186b38041ec3e487ce78  audits/M1b_engine/run1/SPEC.md
c1713445c5b5e0ae8592228568f0e2622369aabf1e49d8848844218129028132  audits/M1b_engine/run1/KNOWN_LIMITS.md
17a986e2cdf0b64e35c2bb0e834fd0bce1046a565465763dd1248976db0fd11d  audits/M1b_engine/run1/audit_prompt.txt
```

## Pinned fixture inputs (SHA256)
```
1c1139e2ccd6906041053052a86ffde50b6f191ea637c6bc9d9d5dad7cada3e2  data/fetch/GRB090902B_fresh/ph_0000.fits
cea0d7e60e6ad30efb051358445b2331d5b42374af316a3ac024f68645a40445  data/fetch/GRB090902B_fresh/ft2.fits
680d340adf275a5267e5ece350c2690b3ee4131ed8fd7f0fe9c95faa7e025f0d  data/fetch/SN2017egm_W2/ph_0000.fits
e73dbfe1397f9c0e7e2e99cd4a0d527c1dfe7e7b06cd2820ca0e5414b021f0df  data/fetch/SN2017egm_W2/ft2.fits
23737cf1fa761622679600d1f0b0ea066805de2767ac5c565d1e2aca13e9c235  data/fetch/EMPTYFIELD_day/ph_0000.fits
20ea78592b997feab646265b9051a39671d5a43a6e38ab83f3ab6165dc384c52  data/fetch/EMPTYFIELD_day/ft2.fits
e3b3ea278412b7bda4c259ab558f00b76605be59eb84e44086a862a179ffc3e6  ../LAT_Localization_Systematics/data/gll_psc_v35.fit
```

## Gate artifacts (SHA256)
```
7c70387b1412d945a50cef729ef0a640cf4138d32bfd656fcb9d756796812fae  data/runs/GRB090902B_fresh/gate.json
5faa4a039082942200b4853a10c8dfc00ad1aae3e66b6b4fc17bc2ea66312e97  data/runs/SN2017egm_W2/gate.json
0d54638103970ce212f21e962944cf5ac06570297aa126211cf0ef3e88c45ea5  data/runs/EMPTYFIELD/gate.json
092b9d9fbab74162718f5920b31913cbeb11a20808b18511c96392d3b08ca5de  data/runs/GRB090902B_fresh/rubinlat_report/report.json
6559d733d31d7637761ba21a2ee2f7c66ca291020c0c7270f6d9d822254be463  data/runs/SN2017egm_W2/rubinlat_report/report.json
ee6ecd5094cf40975c3d0c0e48522bd37d9846a952b3bbe8b572ddeac6e15be6  data/runs/AT2026wki/at2026wki_result.json
```

## Gate values (verbatim)
```json
--- data/runs/GRB090902B_fresh/gate.json
{"gate": "PASS", "ts": 3164.5346041746034, "ts_threshold": 1000.0, "d_refined_xrt_deg": 0.003979119251521602, "pos_threshold_deg": 0.1, "refined": {"best_ra": 264.93874453232763, "best_dec": 27.31999954904288, "ts_max": 1906.5570068359375, "r90_stat_deg": 0.040000000317318006, "r68_stat_deg": 0.0282842713462052, "map_half_width_deg": 0.5, "r90_at_map_edge": false, "offset_from_seed_deg": 0.014142135673094745}, "source": "fresh_ssc_fetch"}
--- data/runs/SN2017egm_W2/gate.json
{"gate": "PASS", "ts": 30.129600440704962, "index": -2.538060310986079, "ts_range": [20, 40], "gamma_range": [1.7, 2.6], "window_mjd": [57939, 58051]}
--- data/runs/EMPTYFIELD/gate.json
{"gate": "PASS", "ts_empty": -8.02650339437605e-06, "ul95": 7.80000486793269e-07, "ts_injected": 28.343239948321525, "n_injected": 10, "inj_flux_factor": 3.0}
```

## Rerun commands (each regenerates its gate.json from the pinned inputs)
```
PY=/Users/salim/anaconda3/envs/threeML/bin/python   # cwd = repo root
$PY -u engine/regress_grb090902b.py    # -> data/runs/GRB090902B_fresh/gate.json
$PY -u engine/regress_sn2017egm.py     # -> data/runs/SN2017egm_W2/gate.json
$PY -u engine/regress_emptyfield.py    # -> data/runs/EMPTYFIELD/gate.json
$PY -u engine/rubinlat_run.py --alert 170587117705494629 --channel sn   # live replay
$PY -u engine/search_at2026wki.py      # user-requested target
NOTE: regress reruns reuse cached chain products in data/runs/<fixture>/;
for a from-scratch rerun delete the run dir first (fetch dirs are the pinned inputs).
```

## Run logs preserved in run dirs
```
data/runs/EMPTYFIELD/regress.log 3678
data/runs/EMPTYFIELD/regress_run2_profileUL.log 7173
data/runs/GRB090902B_fresh/regress2.log 1838
data/runs/SN2017egm_W2/regress.log 12681
data/runs/SN2017egm_W2/regress_run2_ts19.9.log 941
```
