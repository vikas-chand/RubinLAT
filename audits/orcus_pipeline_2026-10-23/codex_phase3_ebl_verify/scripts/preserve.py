from pathlib import Path
import hashlib,json,shutil,sys,datetime
V=Path(__file__).resolve().parents[1];W=V.parents[2];O=V/'outputs'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()
def paths():
 roots=[W/'engine',W/'code',W/'ops',W/'skills',W/'RubinLAT_data/test_tmp_phase3/ebl_study']
 for root in roots:
  for p in root.rglob('*'):
   if p.is_file() and not p.is_symlink() and '__pycache__' not in p.parts and 'tests' not in p.parts and p.name!='fssc_probe.py':yield p
 yield W/'RubinLAT_data/state/ledger.sqlite3'
if sys.argv[-1]=='start':
 d={str(p):sha(p) for p in paths()};(O/'preservation_before.json').write_text(json.dumps(d,indent=2)+'\n')
 assert d[str(W/'RubinLAT_data/state/ledger.sqlite3')]=='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8'
 dest=O/'live_state_copy';dest.mkdir(exist_ok=True)
 for p in (W/'RubinLAT_data/state').glob('ledger.sqlite3*'):shutil.copyfile(p,dest/p.name)
 (V/'WORK_STATE.txt').write_text('RUNNING: independent EBL verification.\nWrite boundary: '+str(V)+'\nRead brief/study/scripts; no study code imported or run. No network or commits.\nPreservation baseline and private ledger copy captured.\nNext: raw-table interpolation, response folding, own Poisson likelihood, source audit.\nRound-13 probe/tests/report/evidence excluded from preservation checks.\n')
 print('Baseline files:',len(d))
else:
 d=json.loads((O/'preservation_before.json').read_text());changes={p:[a,sha(Path(p)) if Path(p).exists() else None] for p,a in d.items() if not Path(p).exists() or sha(Path(p))!=a}
 out=dict(checked=len(d),changed=changes,live_ledger_sha=sha(W/'RubinLAT_data/state/ledger.sqlite3'),exclusions=['engine/fssc_probe.py','all tests','report','round13_replay'],utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
 (O/'preservation_after.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
