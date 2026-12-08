import hashlib, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'fixtures/manifest.json').read_text())
for artifact in manifest['artifacts']:
 p=root/artifact['path']
 print(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {artifact['path']}  {artifact['provenance']}")
