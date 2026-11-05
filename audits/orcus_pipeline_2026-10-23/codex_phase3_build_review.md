1. **MAJOR — FINAL queries can remain permanently short of their required horizon.**

   If `W_end + 72 h` falls outside an FT1 GTI, querying only through that instant returns a last GTI STOP below the FINAL threshold. Every retry requests the same endpoint, even months later.

   **Evidence:** [r5_data.py:276](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:276): `met_stop=stop+72*3600 if final`; [r5_maturity.py:6](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_maturity.py:6): both horizons must be `>= required`.

   **Repro:** R1 in the shared command below advances the clock while returning an FT1 GTI ending 100 seconds before the requested endpoint:
   ```text
   R1 [(260200.0, 'PROVISIONAL'), (260200.0, 'PROVISIONAL')]
   ```
   **Exact fix:** Let FINAL acquisitions extend beyond the maturity threshold as delivered data advance—for example, use `max(stop + 72*3600, now_met - LATENCY_S)`, retrying until the measured horizons qualify. Preserve the full-window re-fetch and existing evidence requirements.

2. **MAJOR — FINAL overlays corrupt processing-version provenance and cause repeated invalidation.**

   A version-2 FINAL acquisition over version-1 holdings produces a holdings-wide `PROC_VER=[1,2]`, including for windows entirely replaced by version 2. The same corrected window therefore has different digests in the fresh acquisition and holdings. Re-merging those holdings then loses version 2 because their FITS headers still say version 1. Completed checkpoints can repeatedly requeue, and processing-version changes can disappear from provenance.

   **Evidence:** [r5_data.py:134](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:134) reads versions from headers; [r5_data.py:173](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:173) preserves the first input’s header; [r5_data.py:201](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_data.py:201) hashes the entire bundle’s `proc_ver`.

   **Repro:** R2 overlays version 2, compares an identical corrected window, then re-merges:
   ```text
   R2 ['2'] ['1', '2'] False ['1']
   ```
   **Exact fix:** Preserve processing-version provenance with its contributing rows/coverage through every union and overlay. Hash only the provenance applicable to the requested window. Remove superseded contributions during FINAL replacement; never reconstruct union provenance solely from the first FITS header.

3. **MAJOR — Restarting an interrupted update can promote stale IMAGE/POSITION/SPECTRUM products to FINAL.**

   Suppose corrected inputs produce new SUMMARY records, then SIGKILL interrupts execution before IMAGE is rebuilt. On restart, SUMMARY already matches the new digest, so `changed['cum']` becomes false. The old IMAGE is reused or promoted without checking its digest. POSITION and SPECTRUM have the same failure.

   **Evidence:** [r5_runner.py:133](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:133): matching SUMMARY sets `changed[role] = False`; [r5_runner.py:156](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_runner.py:156): `if prior and not changed['cum']` skips rebuilding the dependent product.

   **Repro:** R3 supplies current SUMMARY digest `new` and IMAGE digest `old`:
   ```text
   R3 0 [('SUMMARY', 'new'), ('SUMMARY', 'new'), ('IMAGE', 'old')]
   ```
   Zero product builds occur; the old IMAGE is promoted.

   **Exact fix:** Compare each dependent product’s stored science digest and applicable plan against the current cumulative SUMMARY. Rebuild mismatches regardless of whether SUMMARY was fitted during this invocation. Promote only matching products.

4. **MAJOR — Resolved scheduling holds leave checkpoints permanently held.**

   An admitted optical event temporarily loses its qualifying nondetection and becomes `no_bracket`. When the original photometry returns, its anchor is unchanged. Reconciliation reactivates the event but leaves every checkpoint `held_config`; none can be claimed. Temporary classification loss has the same problem.

   **Evidence:** [r5_state.py:100](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:100) holds all non-running items; [r5_state.py:113](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:113) releases only messages in `('trigger detail pending','t0_conflict')`.

   **Repro:** R4 schedules → removes the nondetection → restores it:
   ```text
   R4 {'held_config': 30} None
   ```
   **Exact fix:** Apply scheduling/admission holds at event level without overwriting checkpoint states; `claim()` already requires an ACTIVE event. Recover existing scheduling-held items using their preserved finality, outcome and phase, while retaining unrelated execution/configuration holds.

5. **MAJOR — Shortening the class horizon leaves withdrawn results selected as current.**

   After SLSN→CCSN reclassification, a published 365-day checkpoint becomes `not_applicable`. Nevertheless, SUMMARY/IMAGE pointers remain at 365 days, even after publishing the new 31-day endpoint.

   **Evidence:** [r5_state.py:152](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_state.py:152) marks surplus items `not_applicable` without updating selectors; [r5_products.py:49](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_products.py:49) advances pointers only when `tk>=old['t_k']`.

   **Repro:**
   ```text
   R5 2678400 31536000 not_applicable
   ```
   These are the new horizon, selected SUMMARY checkpoint, and that checkpoint’s outcome.

   **Exact fix:** Reconcile product selectors whenever the schedule changes. Select the latest applicable checkpoint whose record matches its current item plan; exclude withdrawn or stale records. Preserve monotonic promotion within that applicable schedule, rather than across obsolete schedules.

6. **MAJOR — Incident ownership allows legacy/R5 cross-talk.**

   R5 filters its incident list, but legacy enumeration includes R5 incidents. Consequently, legacy `AutoFix.open()` can attach a legacy failure to an R5 incident with the same signature. Legacy `tick()` or CLI approval can also process an R5 incident using `Ledger.for_signature()`, leaving the R5 items parked after resolution.

   **Evidence:** [ledger.py:144](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/ledger.py:144): unrestricted `SELECT * FROM incidents`; [autofix.py:69](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/autofix.py:69): deduplication uses `self.ledger.incidents()`; [autofix.py:332](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/autofix.py:332): resolution updates through the caller’s ledger.

   **Repro:** R6 prints the R5 and legacy incident views:
   ```text
   R6 ['r5-incident'] ['r5-incident']
   ```
   **Exact fix:** Namespace incident ownership and signature deduplication. Exclude R5 incidents from legacy lifecycle processing, and dispatch explicit incident commands to the owning state implementation. Keep global agent-capacity accounting separate and shared.

7. **MAJOR — Failed-QC fits appear as successful measurements on the event page and light curve.**

   The likelihood routine can return a converged optimizer result with science QC FAIL. R5 labels it `ok`, retains its numerical flux, and plots it according to TS alone. The HTML table does not display QC, so an invalid estimate appears as an ordinary measurement.

   **Evidence:** [r5_recipes.py:97](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_recipes.py:97): unconditional `r['outcome'] = 'ok'`; [r5_products.py:137](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_products.py:137): plotting chooses flux using TS only; [r5_products.py:144](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_products.py:144): displayed columns omit QC.

   **Repro:**
   ```text
   R7 ok FAIL 25 1e-05
   ```
   **Exact fix:** Map failed science QC to `fit_failed`, retain raw estimates as diagnostics, and suppress measurement markers/ULs for `QC_FAIL`. Include QC status and reason in history and HTML. Do not overwrite `QC_FAIL` with the NO_CROSSING display label.

8. **MAJOR — Multiple valid classification records can make a supported source unschedulable.**

   Two Orcus classifications both saying `SN II` become the string `SN II; SN II`. The exact-match classifier then rejects the event as `unmapped class`. The same failure affects repeated IIn classifications.

   **Evidence:** [orcus.py:166](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/orcus.py:166): classifications are joined with `'; '`; [r5_policy.py:89](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/r5_policy.py:89): `is_ccsn(label)` receives that combined string; [product_science.py:223](/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/worktrees/orcus-pipeline/engine/product_science.py:223) requires an exact normalized label.

   **Repro:**
   ```text
   R8 {'hold': 'unmapped class'}
   ```
   **Exact fix:** Map individual structured classification entries, deduplicate equivalent labels/families, and admit an unambiguous supported family. Treat genuinely conflicting families as an explicit conflict rather than treating concatenated labels as one taxonomy value.

<details>
<summary>Shared reproduction command for R1–R8</summary>

Run from the reviewed worktree. SQLite and filesystem mutations are confined to in-memory substitutes.

```bash
RUBINLAT_DATA=/private/tmp/claude-501/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/fdb76f9f-e493-4145-9990-d64af5923dad/scratchpad/p3codexreview \
PYTHONDONTWRITEBYTECODE=1 /Users/salim/anaconda3/bin/python -B -c '
import os, json, sqlite3
from pathlib import Path
from types import SimpleNamespace
from contextlib import ExitStack, nullcontext
from unittest.mock import patch
import numpy as np
from astropy.io import fits
from engine.tests.test_r5 import target, T0
from engine.r5_state import R5State, install
from engine.r5_policy import anchor_for, checkpoint_plan, wall_from_met, class_row
from engine.r5_maturity import maturity
from engine.r5_runner import R5Runner
from engine.ledger import Ledger
from engine import r5_data as d, r5_products as p, r5_runner as rr, prep
from engine.r5_recipes import measurement
root=Path(os.environ["RUBINLAT_DATA"])
def state(label="SN II"):
    s=R5State(root); db=sqlite3.connect(":memory:"); db.row_factory=sqlite3.Row
    s.connect=lambda:db; install(s)
    t=target("source","source",label)
    t.meta["photometry"]=[dict(mjd=t.t0_mjd,mag=18,filter="g"),
                         dict(mjd=t.t0_mjd-.01,mag=None,limiting_mag=20,filter="g")]
    return s,t
def snap(s,t,when): return s.snapshot(t,vars(t),T0+when)
a=anchor_for(target(),"s"); plan=checkpoint_plan(a,1000,0,1)
item=dict(orcus_id="x",plan=plan,t_k=1000,phase="FINAL",
          result={"provisional_query_url":"old"})
class Fetch:
    def acquire(self,q,dest):
        return dict(query=q,query_url="new",submit_met=T0+10000000,
                    ft1_horizon=q["met_stop"]-100,ft2_horizon=q["met_stop"],
                    ph_files=[],sc_files=[])
with patch.object(Path,"exists",return_value=False),patch.object(d,"write_json"),patch.object(d,"merge_acquisitions",lambda rs,dest:dict(rs[0])):
    acq=d.Acquisitions(root,Fetch()); result=[]
    for now in (T0+1000000,T0+2000000):
        b=acq.obtain(item,a,now,now)
        result.append((b["evidence"]["query"]["met_stop"]-T0,
                       maturity(dict(b["evidence"],anchor_t0=T0),T0+1000)))
    print("R1",result)
mem={}
def put(path,h): mem[str(path)]=fits.HDUList([x.copy() for x in h])
def read(path,*args,**kw): return fits.HDUList([x.copy() for x in mem[str(path)]])
def virtual_io():
    stack=ExitStack()
    for obj,name,replacement in [
        (Path,"mkdir",lambda *a,**k:None),(Path,"glob",lambda *a,**k:[]),
        (Path,"exists",lambda q:str(q) in mem),(Path,"read_text",lambda q:mem[str(q)]),
        (Path,"write_text",lambda q,v:mem.__setitem__(str(q),v)),
        (fits,"open",read),(fits.HDUList,"writeto",lambda h,q,**k:put(q,h)),
        (d,"file_record",lambda q:dict(path=str(q),sha256="mock")),
        (d,"write_json",lambda q,v:mem.__setitem__(str(q),json.dumps(v))),
        (p,"write_json",lambda q,v:mem.__setitem__(str(q),json.dumps(v))),
        (p,"file_lock",lambda q:nullcontext())]:
        stack.enter_context(patch.object(obj,name,replacement))
    return stack
def raw(name,stop,ver,times):
    base=root/name
    def table(cols,name):
        return fits.BinTableHDU.from_columns(
            [fits.Column(name=k,format="D",array=v) for k,v in cols.items()],name=name)
    ev=table(dict(RUN_ID=[1]*len(times),EVENT_ID=times,TIME=times),"EVENTS")
    ev.header["PROC_VER"]=ver
    put(base/"ph",[fits.PrimaryHDU(),ev,table(dict(START=[0],STOP=[stop]),"GTI")])
    n=stop//100; cols={c:np.ones(n) for c in d.SC_COLUMNS}
    cols.update(START=np.arange(n)*100,STOP=(np.arange(n)+1)*100,LIVETIME=np.full(n,100))
    sc=table(cols,"SC_DATA"); sc.header["PROC_VER"]=ver
    put(base/"sc",[fits.PrimaryHDU(),sc])
    return dict(ph_files=[str(base/"ph")],sc_files=[str(base/"sc")])
with virtual_io():
    base=d.merge_acquisitions([raw("old",400,"1",[10,390])],root/"base")
    fresh=d.merge_acquisitions([raw("new",300,"2",[10])],root/"fresh")
    holding=d.overlay_final(base,fresh,dict(met_start=0),root/"overlay")
    w=dict(met_start=0,met_stop=100); anchor=dict(t0_met=0,ra=1,dec=1,delta_s=0)
    same=d.window_digest(fresh,w,anchor,"c")==d.window_digest(holding,w,anchor,"c")
    repacked=d.merge_acquisitions([holding],root/"repacked")
    print("R2",fresh["proc_ver"]["FT1"],holding["proc_ver"]["FT1"],same,repacked["proc_ver"]["FT1"])
s,t=state();s.reconcile(snap(s,t,1));item=s.items()[0]
runner=R5Runner.__new__(R5Runner);runner.ledger=s;runner.data=root
built=[];promoted=[]
runner.stages=SimpleNamespace(product=lambda *a,**k:built.append(a))
def record(data,oid,tk,role,product="SUMMARY"):
    return dict(product=product,science_digest="new" if product=="SUMMARY" else "old",
                finality="PROVISIONAL",numbers=dict(TS_g2=1,fit_qc={"status":"PASS"}),
                run_dir=str(root/"run"),record_path=product+role)
def promote(data,r,evidence,stamp):
    promoted.append((r["product"],r["science_digest"]));return dict(r,finality="FINAL")
ctx=dict(bundle={},anchor=s.anchor("source"),stamp={"dep_set_sha":"c"},evidence={},
         finality="FINAL",runroot=root/"run",event=dict(name="source",orcus_id="source"))
with patch.object(rr,"window_digest",return_value="new"),patch.object(p,"current",record),patch.object(p,"promote",promote):
    runner._measure(item,ctx)
print("R3",len(built),promoted)
phot=t.meta["photometry"];t.meta["photometry"]=phot[:1];s.reconcile(snap(s,t,2))
t.meta["photometry"]=phot;s.reconcile(snap(s,t,3));s.ready(wall_from_met(T0+4000000))
print("R4",s.counts(),s.claim())
s2,t2=state("SLSN-I");s2.reconcile(snap(s2,t2,1));old=s2.items()[-1]
with virtual_io():
    def publish(row):
        p.publish(root,dict(orcus_id="source",name="source"),row["plan"],"cum","SUMMARY",
                  dict(TS_g2=10),evidence={},inputs=[],science_digest="x",stamp={},finality="FINAL")
    publish(old);t2.classification="SN II";s2.reconcile(snap(s2,t2,2))
    publish(next(x for x in s2.items() if x["t_k"]==2678400))
    ptr=json.loads(mem[str(p.event_root(root,"source")/"current/SUMMARY.json")])
    print("R5",s2.anchor("source")["t_stop_s"],ptr["t_k"],s2.get(old["id"])["outcome"])
with s.connect() as db:
    db.execute("CREATE TABLE incidents (id TEXT, signature TEXT, status TEXT, category TEXT, created_at REAL, metadata TEXT)")
    db.execute("INSERT INTO incidents VALUES (?,?,?,?,?,?)",("r5-incident","sig","open","CODE",1,json.dumps(dict(r5=True))))
legacy=Ledger.__new__(Ledger);legacy.connect=s.connect
print("R6",[r["id"] for r in s.incidents()],[r["id"] for r in legacy.incidents()])
with patch.object(prep,"n_events",return_value=3):
    r=measurement(root,dict(source_name="x"),plan["windows"]["bin"],100,
        fit=lambda *a,**k:dict(TS_g2=25,photon_flux=1e-5,fit_qc={"status":"FAIL"},display="QC_FAIL"),exposure=200)
    print("R7",r["outcome"],r["fit_qc"]["status"],r["TS_g2"],r["photon_flux"])
print("R8",class_row(dict(classification="SN II; SN II",meta={"kind":"source"})))
'
```

</details>