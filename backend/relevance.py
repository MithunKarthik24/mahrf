"""
backend/relevance.py — Keyword-overlap relevance scoring and hard relevance gate.
"""

from __future__ import annotations

import re


def compute_relevance(query: str, doc_text: str, expanded_terms: list[str]) -> float:
    """Keyword-overlap relevance in [0.0, 1.0]."""
    query_terms = {t.lower() for t in expanded_terms if len(t) > 2}
    if not query_terms:
        return 0.5

    doc_tokens = set(re.findall(r"[a-z]{3,}", doc_text.lower()))
    overlap    = len(query_terms & doc_tokens) / len(query_terms)

    verbatim_ratio = sum(1 for t in query_terms if t in doc_text.lower()) / max(len(query_terms), 1)

    return round(max(0.6 * overlap + 0.4 * verbatim_ratio, 0.15), 4)


def is_relevant(text: str, query: str) -> bool:
    """
    Hard relevance gate: at least 2 query words must appear in the doc.
    Prevents off-topic passages from reaching the debate stage.
    """
    q_words = set(query.lower().split())
    t_words = set(text.lower().split())
    return len(q_words & t_words) >= 2
