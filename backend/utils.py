"""
backend/utils.py — Claim analysis (Agent 1) and domain routing (Agent 2).
"""

from __future__ import annotations

import re

from backend.config import STOPWORDS, CAUSAL_WORDS, COMPARISON_WORDS, EXPANSION_MAP
from data.domain_rules import DOMAIN_RULES


# ---------------------------------------------------------------------------
# Agent 1 — Claim Analysis
# ---------------------------------------------------------------------------

def query_expansion(keywords: list[str]) -> list[str]:
    expanded = list(keywords)
    for kw in keywords:
        expanded.extend(EXPANSION_MAP.get(kw.lower(), []))
    seen: set[str] = set()
    result: list[str] = []
    for term in expanded:
        if term.lower() not in seen:
            seen.add(term.lower())
            result.append(term)
    return result


def analyze_claim(query: str) -> dict:
    """Extract keywords, entities, claim_type, and expanded_terms."""
    tokens   = re.findall(r"[a-zA-Z]+", query)
    keywords = [t.lower() for t in tokens if t.lower() not in STOPWORDS and len(t) > 2]
    entities = [t for t in tokens if t[0].isupper() and t.lower() not in STOPWORDS]

    lower_q = query.lower()
    if any(w in lower_q for w in CAUSAL_WORDS):
        claim_type = "causal"
    elif any(w in lower_q for w in COMPARISON_WORDS):
        claim_type = "comparison"
    else:
        claim_type = "factual"

    return {
        "original":       query,
        "keywords":       keywords,
        "entities":       entities,
        "claim_type":     claim_type,
        "expanded_terms": query_expansion(keywords),
    }


# ---------------------------------------------------------------------------
# Agent 2 — Domain Routing
# ---------------------------------------------------------------------------

def classify_domain(query: str) -> str:
    """Return best-matching domain (6 domains + general fallback)."""
    tokens = set(re.findall(r"[a-z]+", query.lower()))
    scores = {domain: len(tokens & words) for domain, words in DOMAIN_RULES.items()}
    best   = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general"
