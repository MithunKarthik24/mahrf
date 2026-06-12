"""
backend/reranker.py — CrossEncoder re-ranking of retrieved documents.
"""

from __future__ import annotations

from backend.embeddings import get_reranker


def rerank_results(query: str, docs: list[dict], top_k: int = 5) -> list[dict]:
    """
    Re-rank docs using CrossEncoder scores.
    Final score = 0.65 × base_score + 0.35 × cross_score.
    """
    if not docs:
        return []

    reranker = get_reranker()
    pairs = [(query, d["text"]) for d in docs]
    scores = reranker.predict(pairs)

    for doc, score in zip(docs, scores):
        doc["cross_score"] = float(score)
        doc["score"] = round(0.65 * doc.get("score", 0.3) + 0.35 * (score / 10), 4)

    docs.sort(key=lambda x: x["score"], reverse=True)
    return docs[:top_k]
