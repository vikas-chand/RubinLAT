"""Run only the production evaluator, on independent scratch clones, under lock.
This is a side-effect probe, never the independent numerical calculation.
"""
from pathlib import Path
import os, sys, json, hashlib, subprocess, fcntl, time
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=V.parent/'round10_replay'
sys.path[:0]=[str(W),str(W/'engine')]
os.environ['RUBINLAT_DATA']=str(V/'evaluator_data')
os.environ['RUBINLAT_FGL']='/Users/salim/Desktop/Projects/RubinLAT/RubinLAT_data/catalogs/gll_psc_v35.fit'
def hashes(root):
    return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file()}
def forbidden(*a,**kw):raise AssertionError('No optimizer calls authorized in verification')
def main():
    assert Path(sys.prefix).name=='threeML' and os.environ.get('CONDA_DEFAULT_ENV')=='threeML'
    records=[];root=V/'evaluator_copies';root.mkdir(exist_ok=True)
    # Lock before any Fermitools import and retain it across the serial sequence.
    with (W/'RubinLAT_data/state/fermitools.lock').open('rb') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        from engine.rubinlat_search import fermi_env
        fermi_env(pfiles_dir=V/'evaluator_pfiles')
        import BinnedAnalysis
        for name in ('fit','optimize'):
            setattr(BinnedAnalysis.BinnedAnalysis,name,forbidden)
        from engine.r5_neighbours import diagnose
        for window in json.loads((R/'science_progress.json').read_text())['windows']:
            if window['numbers']['outcome']=='excluded_sun':continue
            label=window['case']['label'];source=Path(window['run_dir']);dest=root/label
            subprocess.run(['/bin/cp','-cRp',str(source),str(dest)],check=True)
            # Clone-local outputs must be recreated, never overwrite evidence.
            for name in ('neighbour_counts.fits','neighbour_events.npz'):(dest/name).unlink()
            before=hashes(dest);start=time.monotonic()
            event=dict(ra=window['case']['ra'],dec=window['case']['dec'],source_name='Round10_target')
            result=diagnose(dest,event,window['plan']['windows']['cum'])
            after=hashes(dest)
            changed=[p for p in before if before[p]!=after.get(p)]
            records.append(dict(window=label,wall_seconds=time.monotonic()-start,model_g2_before=before['model_g2.xml'],model_g2_after=after['model_g2.xml'],preexisting_changed=changed,created=sorted(set(after)-set(before)),fit_calls=0,diagnostic=result))
            (V/'evaluator_probe.json').write_text(json.dumps(dict(activated_env=os.environ['CONDA_DEFAULT_ENV'],live_lock_open='rb; exclusive flock',records=records),indent=2)+'\n')
            assert not changed
            print(label,'unchanged inputs',len(before),'seconds',records[-1]['wall_seconds'],flush=True)
        fcntl.flock(lock,fcntl.LOCK_UN)
if __name__=='__main__':main()
