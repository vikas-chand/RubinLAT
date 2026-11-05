"""Archive-based source diff, identity review receipts, and cleanup/FINAL probe."""
from pathlib import Path
import sys,os,json,hashlib,tarfile,difflib,copy,shutil
V=Path(__file__).resolve().parents[1];W=V.parents[2];sys.path.insert(0,str(W))
os.environ['RUBINLAT_FGL']='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'

def main():
    archive=Path('/Users/salim/Desktop/Projects/RubinLAT/audits/orcus_pipeline_2026-10-23/phase3_round9_worktree.tar.gz')
    old={}
    with tarfile.open(archive) as t:
        for m in t.getmembers():
            name=m.name.removeprefix('./')
            if m.isfile() and name.split('/')[0] in ('engine','code','ops','env','skills') and not any(s.startswith('._') or s=='__pycache__' for s in Path(name).parts):old[name]=t.extractfile(m).read()
    new={str(p.relative_to(W)):p.read_bytes() for d in ('engine','code','ops','env','skills') for p in (W/d).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.name.startswith('._')}
    changed=[p for p in sorted(set(old)|set(new)) if old.get(p)!=new.get(p)]
    text=[]
    for p in changed:
        try:text.extend(difflib.unified_diff(old.get(p,b'').decode().splitlines(True),new.get(p,b'').decode().splitlines(True),fromfile='round9/'+p,tofile='round10/'+p))
        except UnicodeDecodeError:text.append('Binary changed '+p+'\n')
    (V/'independent_source.diff').write_text(''.join(text))
    reported=(V.parent/'round10_replay/source_changes.diff').read_text()
    mentioned={line[12:] for line in reported.splitlines() if line.startswith('+++ round10/')}
    # Production cleanup on a minimal closed/merged checkpoint.
    root=V/'retention_completed';run=root/'r5_runs/1/attempt/cum';run.mkdir(parents=True)
    evaluator=json.loads((V/'evaluator_probe.json').read_text())['records'][1]['diagnostic']
    numbers=copy.deepcopy(evaluator)
    for f in numbers['neighbour_check']['inputs']:
        target=run/Path(f['path']).name;shutil.copyfile(f['path'],target);f['path']=str(target)
    (run/'gtmktime.fits').write_text('discardable scratch sentinel')
    class State:
        def items(self,**kwargs):return [dict(id=1,state='done',outcome='merged',orcus_id='probe',t_k=1000,plan=dict(fingerprint='scratch'))]
    from engine.r5_safety import cleanup_runs
    removed=cleanup_runs(root,State())
    from engine.r5_neighbours import recompute
    from engine.r5_policy import recipe
    baseline=recompute(numbers,dict(recipe=recipe(864000)),dict(ra=189.885406494141,dec=4.72840023040771))
    forged=copy.deepcopy(numbers);forged['neighbour_check']['sources'][3]['observed']=-999;forged['neighbour_warnings']=[]
    final=recompute(forged,dict(recipe=recipe(864000)),dict(ra=189.885406494141,dec=4.72840023040771))
    same=final==baseline
    events=run/'neighbour_events.npz'
    with events.open('ab') as f:f.write(b'verifier corruption test')
    try:recompute(numbers,dict(recipe=recipe(864000)),dict(ra=189.885406494141,dec=4.72840023040771));error=None
    except Exception as exc:error=str(exc)
    out=dict(changed_source_paths=changed,reported_diff_paths=sorted(mentioned),diff_path_set_matches=set(changed)==mentioned,
        source_changes_review={
        'engine/r5_qc.py':'relative OR error-distance rule, lower-only target Prefactor exemption, finite-bound unreliable-error fail-closed; free_fit_qc and nested bands rescored without optimizer changes',
        'engine/r5_neighbours.py':'separate evaluator uses original catalog parameters, fitted target/diffuse; total aperture residual, not source flux; exact Poisson tails; input hashes and FINAL reevaluation',
        'engine/r5_data.py':'join compares effective metadata before output, but scalar MJDREF inherited from primary can mask extension split epoch (code_probes.json)',
        'engine/r5_moon.py':'15 degree flag/no cut; header normalization precedence defect at lines 11-14',
        'engine/r5_policy.py':'Moon/P6/P7 settings only; Sun defaults unchanged; SHORT neighbour_check=None',
        'engine/r5_runner.py':'FINAL calls recompute at lines 247-249; deep product QC adapted before file hashing/publication',
        'engine/r5_render.py':'per-source records/warnings exposed in current/history/page; warning wording overattributes total aperture counts',
        'engine/r5_recipes.py':'QC and P7 after protected fit kernel; fit inputs/kernel unchanged',
        'engine/r5_identity.py':'unchanged static import closure reaches both new modules; catalog content participates in environment identity',
        'engine/r5_safety.py':'unchanged HEAVY list keeps neighbour_counts.fits and neighbour_events.npz; direct cleanup probe confirms'},
        cleanup=dict(manifests=len(removed),gtmktime_removed=not (run/'gtmktime.fits').exists(),diagnostic_files_retained=all(Path(x['path']).is_file() for x in numbers['neighbour_check']['inputs']),FINAL_ignores_forged_values=same,corrupted_input_rejected=error))
    (V/'code_review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
