"""Candidate-bounded element matching; outputs suggestions only, never actions."""
from __future__ import annotations
import json, math, re
from pathlib import Path
from typing import Any


def load(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _tokens(value: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", value.casefold()))


def exact(design: dict, tree: dict) -> list[dict]:
    out=[]
    candidates=tree.get("candidates", [])
    for element in design.get("elements", []):
        exact_id=[c for c in candidates if c.get("resource_id")==element.get("id")]
        exact_label=[c for c in candidates if c.get("label")==element.get("label")]
        matches=exact_id or exact_label
        if len(matches)==1:
            c=matches[0]
            out.append(_suggest(element,c,1.0,["resource_id_exact"] if exact_id else ["label_exact"],"exact-v1"))
        elif len(matches)>1:
            out.append(_abstain(element,"ambiguous_exact_match",[c["candidate_id"] for c in matches],"exact-v1"))
        else:
            out.append(_abstain(element,"no_exact_candidate",[],"exact-v1"))
    return out


def semantic_local(design: dict, tree: dict, threshold: float=.45, min_margin: float=.08) -> list[dict]:
    """Lightweight token-overlap semantic proxy, not an embedding model.

    Kept behind an explicit name so fixture scoring cannot be represented as AI or
    embeddings. It offers suggestions from observed inputs only.
    """
    out=[]; candidates=tree.get("candidates", [])
    for element in design.get("elements", []):
        query=_tokens(" ".join(str(element.get(k,"")) for k in ("label","type")))
        ranked=[]
        for c in candidates:
            attrs=_tokens(" ".join(str(c.get(k,"")) for k in ("label","resource_id","control_type")))
            union=query|attrs
            score=len(query&attrs)/len(union) if union else 0.0
            # Exact IDs/labels are left to the explicit exact baseline.
            ranked.append((score,c,sorted(query&attrs)))
        ranked.sort(key=lambda row:(row[0],row[1].get("candidate_id","")),reverse=True)
        best=ranked[0] if ranked else (0,None,[])
        second=ranked[1][0] if len(ranked)>1 else 0
        if not best[1] or best[0]<threshold:
            out.append(_abstain(element,"insufficient_semantic_overlap",[],"token-overlap-proxy-v1"))
        elif best[0]-second<min_margin:
            tied=[c["candidate_id"] for score,c,_ in ranked if best[0]-score<min_margin]
            out.append(_abstain(element,"ambiguous_semantic_candidates",tied,"token-overlap-proxy-v1"))
        else:
            out.append(_suggest(element,best[1],best[0],["token:"+t for t in best[2]],"token-overlap-proxy-v1"))
    return out


def _suggest(element: dict,candidate: dict,score: float,evidence: list[str],method: str)->dict:
    return {"design_element_id":element["id"],"candidate_id":candidate["candidate_id"],"selector":{"using":"resource-id","value":candidate.get("resource_id") or candidate["candidate_id"]},"evidence_attributes":evidence,"score":round(float(score),6),"method":method,"review_state":"pending"}


def _abstain(element: dict,reason: str, candidates: list[str],method: str)->dict:
    return {"design_element_id":element["id"],"abstention_reason":reason,"candidate_ids_considered":candidates,"score":0.0,"method":method,"review_state":"needs_human"}


def validate_candidates(results: list[dict], tree: dict) -> None:
    allowed={c["candidate_id"] for c in tree.get("candidates",[])}
    for r in results:
        if r.get("candidate_id") is not None and r["candidate_id"] not in allowed:
            raise ValueError("suggestion references candidate outside supplied tree")
