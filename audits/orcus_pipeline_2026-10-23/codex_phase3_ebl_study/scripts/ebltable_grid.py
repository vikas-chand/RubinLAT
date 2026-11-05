"""Independent Python ebltable primitive (run with base Anaconda Python)."""
from pathlib import Path
import json,hashlib,importlib.metadata
import numpy as np
from scipy.optimize import brentq
from ebltable.tau_from_model import OptDepth
import ebltable
S=Path(__file__).resolve().parents[1];O=S/'outputs'
e=np.geomspace(.1,100,601);zs=[.03,.1,.3,.5,1,2,3,4]
result={'implementation':'ebltable','version':importlib.metadata.version('ebltable'),'energy_GeV':e.tolist(),'redshifts':zs,'models':{}}
for model in ['dominguez','gilmore','saldana-lopez']:
 t=OptDepth.readmodel(model=model)
 grid=np.array([t.opt_depth(z,e/1000) for z in zs]); roots=[]
 for z in zs:
  roots.append(float(10**brentq(lambda loge:t.opt_depth(z,10**loge/1000)-1,0,5)))
 result['models'][model]={'tau':grid.tolist(),'tau1_GeV':roots}
result['local_files']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(ebltable.__file__).parent.rglob('*') if p.is_file() and p.suffix in ['.py','.dat','.out']}
(O/'ebltable_grid.json').write_text(json.dumps(result,indent=2)+'\n')
print({m:r['tau1_GeV'] for m,r in result['models'].items()})
