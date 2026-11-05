"""Reproducible read-only live-state snapshot and preservation baseline."""
from pathlib import Path
import json,hashlib,shutil,datetime
S=Path(__file__).resolve().parents[1];W=S.parents[2];O=S/'outputs';O.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
live=W/'RubinLAT_data/state/ledger.sqlite3';expected='d6e625317c760b185088488e9296905703fdc721938b9baa65a16e2dff28d2c8'
assert sha(live)==expected
copy=O/'live_state_copy';copy.mkdir(exist_ok=True)
for p in live.parent.glob('ledger.sqlite3*'):shutil.copyfile(p,copy/p.name)
if not (O/'baseline.json').exists():
 (O/'baseline.json').write_text(json.dumps(dict(ledger=sha(live),source={str(p.relative_to(W)):sha(p) for p in (W/'engine').glob('*.py')},utc=datetime.datetime.now(datetime.timezone.utc).isoformat()),indent=2)+'\n')
print('Live ledger matches brief; snapshot is private to',copy)
