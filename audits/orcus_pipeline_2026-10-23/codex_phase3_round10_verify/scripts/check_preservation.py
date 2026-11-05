"""Read-only verification of initial hashes and prior evidence metadata."""
from pathlib import Path
import json,hashlib,subprocess,datetime
V=Path(__file__).resolve().parents[1];W=V.parents[2];R=V.parent/'round10_replay'
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def main():
    base=json.loads((V/'baseline.json').read_text());changed=[]
    for path,expected in base['files'].items():
        if sha(Path(path))!=expected:changed.append(path)
    stats=json.loads((R/'preservation_stats.json').read_text());deltas=[]
    for path,before in stats.items():
        try:
            s=(W/path).stat();after=[s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns]
        except FileNotFoundError:after=None
        if after!=before:deltas.append(dict(path=path,before=before,after=after))
    snap=json.loads((R/'baseline.json').read_text())
    earlier=Path(R/'REPORT_phase3_before.md').read_text().splitlines(keepends=True)
    report=(W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md').read_text().splitlines(keepends=True)
    head=subprocess.check_output(['git','--no-optional-locks','rev-parse','HEAD'],cwd=W,text=True).strip()
    ledger=sha(W/'RubinLAT_data/state/ledger.sqlite3')
    out=dict(checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),initial_hashed_files=len(base['files']),hash_changes=changed,earlier_evidence_count_in_builder_baseline=len(snap['evidence']),prior_metadata_files_checked=len(stats),metadata_changes=deltas,head_unchanged=head==base['head'],ledger_sha256=ledger,ledger_unchanged=ledger==base['ledger_sha256']=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8',earlier_report_body_preserved=report[1:len(earlier)]==earlier[1:],report_sha256=sha(W/'audits/orcus_pipeline_2026-10-23/REPORT_phase3.md'))
    (V/'preservation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
