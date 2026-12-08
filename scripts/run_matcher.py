#!/usr/bin/env python3
import argparse, hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from matcher.core import load, exact, semantic_local, validate_candidates
p=argparse.ArgumentParser(description="Synthetic fixture matcher; no clicks or executable code")
p.add_argument("--design",default="fixtures/design.json")
p.add_argument("--tree",default="fixtures/tree-baseline.json")
p.add_argument("--method",choices=["exact","token-overlap-proxy"],default="exact")
p.add_argument("--out",default="reports/suggestions.json")
a=p.parse_args(); design=load(a.design); tree=load(a.tree)
results=exact(design,tree) if a.method=="exact" else semantic_local(design,tree)
validate_candidates(results,tree)
for r in results: r["review_state"]="pending" if "candidate_id" in r else "needs_human"
manifest={"provenance":"synthetic fixtures; tree is not an Appium capture","input_sha256":{"design":hashlib.sha256(Path(a.design).read_bytes()).hexdigest(),"tree":hashlib.sha256(Path(a.tree).read_bytes()).hexdigest()},"method":a.method,"results":results}
Path(a.out).parent.mkdir(parents=True,exist_ok=True); Path(a.out).write_text(json.dumps(manifest,indent=2)+"\n")
print(json.dumps({"out":a.out,"method":a.method,"suggestions":sum("candidate_id" in r for r in results),"abstentions":sum("candidate_id" not in r for r in results)},indent=2))
