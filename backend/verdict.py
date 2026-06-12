"""
backend/verdict.py — Judge agent: verdict logic with accuracy overrides.
"""

from __future__ import annotations

from backend.config import (
    ABSOLUTE_WORDS, REFUTE_SIGNALS,
    MISLEADING_THRESHOLD, INSUFFICIENT_SCORE,
)


def is_absolute(query: str) -> bool:
    """True if the query makes a universal/absolute claim (ALL, always, zero, …)."""
    return any(w in query.lower().split() for w in ABSOLUTE_WORDS)


def has_strong_refute(results: list[dict]) -> bool:
    """True if any retrieved doc contains hard refutation language."""
    return any(
        signal in r.get("text", "").lower()
        for r in results
        for signal in REFUTE_SIGNALS
    )


def judge_verdict(
    support_docs: list[dict],
    refute_docs: list[dict],
    query: str = "",
    all_results: list[dict] | None = None,
) -> tuple[str, float]:
    """
    AGENT 7 — aggregate strength scores and return (verdict, confidence).

    Verdicts: TRUE | FALSE | MISLEADING | INSUFFICIENT

    Accuracy overrides (applied after base verdict):
      1. Absolute claim rule — strong universal claims need > 80 % support share.
      2. Strong refute override — hard refutation language in any doc → FALSE.
    """
    support_score = sum(d.get("strength", 0) for d in support_docs)
    refute_score  = sum(d.get("strength", 0) for d in refute_docs)
    total         = support_score + refute_score + 1e-9

    best = max((d.get("strength", 0) for d in support_docs + refute_docs), default=0)
    if best < INSUFFICIENT_SCORE:
        return "INSUFFICIENT", 0.0

    diff_ratio = abs(support_score - refute_score) / total

    if diff_ratio < MISLEADING_THRESHOLD:
        base_verdict = "MISLEADING"
        base_conf    = round(0.5 + diff_ratio, 2)
    elif refute_score > support_score:
        base_verdict = "FALSE"
        base_conf    = min(round(refute_score / total, 2), 1.0)
    else:
        base_verdict = "TRUE"
        base_conf    = min(round(support_score / total, 2), 1.0)

    # Override 1: Absolute claim rule
    if query and is_absolute(query) and base_verdict == "TRUE":
        if support_score / total < 0.80:
            return "MISLEADING", base_conf

    # Override 2: Strong refute override
    if all_results and has_strong_refute(all_results):
        if base_verdict in ("MISLEADING", "TRUE"):
            return "FALSE", min(base_conf + 0.10, 1.0)

    return base_verdict, base_conf
