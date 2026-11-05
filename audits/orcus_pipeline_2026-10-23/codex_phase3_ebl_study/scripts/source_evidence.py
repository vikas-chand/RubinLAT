"""Pin exact code quotes supporting E1/E5; read-only on engine."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parents[1];W=S.parents[2]
spans={'engine/prep.py':[(50,57),(65,75)],'engine/r5_recipes.py':[(57,74),(120,159)],'engine/product_likelihood.py':[(122,157),(157,169),(194,223),(224,252)],'engine/r5_policy.py':[(169,176)],'engine/orcus.py':[(170,180)],'engine/connector.py':[(62,69)],'engine/r5_render.py':[(35,45)],'engine/product_science.py':[(330,355)],'engine/r5_state.py':[(103,118),(186,204)],'engine/r5_products.py':[(47,71)],'engine/r5_identity.py':[(28,48)]}
lines=['# Local source evidence (read-only)']
hashes={}
for file,ranges in spans.items():
 p=W/file;t=p.read_text().splitlines();hashes[file]=hashlib.sha256(p.read_bytes()).hexdigest()
 for a,b in ranges:
  lines.append('\n## '+file+':'+str(a)+'\n\n```text\n'+'\n'.join(f'{i}: {t[i-1]}' for i in range(a,min(b,len(t))+1))+'\n```')
(S/'outputs/source_evidence.md').write_text('\n'.join(lines)+'\n')
(S/'outputs/source_evidence_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n')
