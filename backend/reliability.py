"""
backend/reliability.py — Source trustworthiness scoring and result ranking.
"""

from __future__ import annotations

from backend.config import TRUSTED_SOURCES, RESEARCH_HINTS, TRUSTED_TLDS, TRUSTED_DOMAINS


def compute_reliability(doc: dict) -> float:
    """Return source trustworthiness in [0.50, 0.95]."""
    source      = doc.get("source", "").lower()
    source_type = doc.get("source_type", "ddg")

    if source_type == "kb":
        return 0.95 if source in TRUSTED_SOURCES else 0.90
    if any(tld in source for tld in TRUSTED_TLDS):
        return 0.92
    if any(d in source for d in TRUSTED_DOMAINS):
        return 0.90
    if any(h in source for h in RESEARCH_HINTS):
        return 0.85
    if source_type == "wiki":
        return 0.75
    if source_type == "tavily":
        return 0.65
    return 0.50


def compute_score(doc: dict) -> float:
    """Final score = relevance × reliability."""
    return doc.get("similarity", 0.5) * compute_reliability(doc)


def rank_results(docs: list[dict]) -> list[dict]:
    """Annotate each doc with reliability, relevance, score, and strength; sort descending."""
    for d in docs:
        d["reliability"] = round(compute_reliability(d), 4)
        d["relevance"]   = round(d.get("similarity", 0.5), 4)
        d["score"]       = round(compute_score(d), 4)
        d["strength"]    = d["score"]
    docs.sort(key=lambda x: x["score"], reverse=True)
    return docs
