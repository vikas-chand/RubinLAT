"""Final cached-fit demonstration, serialized after the initial full builds."""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from engine.pipeline_stages import ENGINE
from engine.pipeline_common import file_lock,write_json,utcnow
from engine.product_store import sha256,current_products
from engine.products import build_event

DATA=ROOT/'RubinLAT_data'
AUDIT=Path(__file__).resolve().parent

def main():
    costs=[]
    with file_lock(DATA/'state/fermitools.lock'):
        for name in ('SN2017egm','AT2026nlu'):
            base=DATA/'products'/name
            saved=json.loads((base/'event.json').read_text())
            prior=json.loads((base/'last_costs.json').read_text())
            candidates=[Path(r['work_dir']) for r in prior if r['product']=='LIGHTCURVE']
            prepared=candidates[-1] if candidates else None
            if prepared is not None and not all((prepared/f'bin_{i:03d}'/'srcmaps.fits').is_file() for i in range(3)):
                prepared=None
            print(json.dumps(dict(stage='FINAL_REFIT_START',event=name,utc=utcnow(),prepared_lc=str(prepared))),flush=True)
            result=build_event(DATA,saved['event'],saved['run_dir'],products='summary,lc,sed,data',
                               lc_bins='n:3',retain=False,lock_held=True,prepared_lc=prepared)
            write_json(AUDIT/(name+'_final_refit.json'),result)
            costs.extend(result['costs'])
            write_json(AUDIT/'final_refit_costs.json',dict(driver_sha256=sha256(__file__),costs=costs,
                       note='Reuses initial cached LC preparation when complete; these are refit costs, not full preparation costs.'))
            print(json.dumps(dict(stage='FINAL_REFIT_END',event=name,
                                   statuses={k:v['status'] for k,v in current_products(DATA,name).items()})),flush=True)

if __name__=='__main__':main()
