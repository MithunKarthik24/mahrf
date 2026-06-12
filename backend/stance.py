"""
backend/stance.py — Stance detection and argument structuring for the debate stage.
"""

from __future__ import annotations

NEG_WORDS = ["not", "no", "never", "does not", "cannot", "isn't", "aren't",
             "wasn't", "weren't", "don't", "doesn't", "didn't"]


def detect_stance(query: str, text: str) -> str:
    """Polarity-match stance detection; returns NEUTRAL for short/weak text."""
    if len(text.strip()) < 40:
        return "NEUTRAL"
    q_neg = any(w in query.lower() for w in NEG_WORDS)
    t_neg = any(w in text.lower()  for w in NEG_WORDS)
    return "SUPPORT" if q_neg == t_neg else "REFUTE"


def fallback_stance(text: str) -> str:
    """Lightweight keyword-based stance for lower-ranked docs."""
    neg_count = sum(1 for w in NEG_WORDS if w in text.lower())
    if neg_count >= 2:
        return "REFUTE"
    if neg_count == 0 and len(text) > 60:
        return "SUPPORT"
    return "NEUTRAL"


def _argument_type(stance: str, claim_type: str) -> str:
    if claim_type == "causal":
        return "Causal Support"      if stance == "SUPPORT" else "Causal Refutation"
    if claim_type == "comparison":
        return "Comparative Support" if stance == "SUPPORT" else "Comparative Refutation"
    return "Factual Support"         if stance == "SUPPORT" else "Factual Refutation"


def build_argument(doc: dict, stance: str, claim_type: str) -> dict:
    return {
        "argument_type":   _argument_type(stance, claim_type),
        "evidence_source": doc.get("source", "unknown"),
        "strength_score":  round(doc.get("strength", 0.0), 4),
        "text":            doc.get("text", ""),
        "stance":          stance,
    }


def split_by_stance(
    docs: list[dict], query: str, claim_type: str
) -> tuple[list[dict], list[dict], list[dict]]:
    """
    AGENT 6 — annotate each doc with stance and partition into support/refute/neutral.
    LLM-LITE: top-2 docs use detect_stance(); the rest use the cheap fallback.
    """
    support_docs: list[dict] = []
    refute_docs:  list[dict] = []
    neutral_docs: list[dict] = []

    for i, d in enumerate(docs):
        stance    = detect_stance(query, d.get("text", "")) if i < 2 else fallback_stance(d.get("text", ""))
        d["stance"]   = stance
        d["argument"] = build_argument(d, stance, claim_type)

        if stance == "SUPPORT":
            support_docs.append(d)
        elif stance == "REFUTE":
            refute_docs.append(d)
        else:
            neutral_docs.append(d)

    return support_docs, refute_docs, neutral_docs
