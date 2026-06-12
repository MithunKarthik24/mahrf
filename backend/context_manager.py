"""
backend/context_manager.py — Detects follow-up queries and builds the enriched
context packet used by downstream agents.
"""

from __future__ import annotations

from backend.memory import conversation_memory


def context_manager_agent(query: str, analysis: dict, domain: str) -> dict:
    """
    Detects follow-up queries (< 4 words) and enriches the context with
    prior verdicts and domain-matched history.
    """
    enriched_query  = query
    verdict_history = [m["verdict"] for m in conversation_memory]
    prior_context   = [
        {"query": m["query"], "verdict": m["verdict"]}
        for m in conversation_memory
        if m.get("domain") == domain
    ]

    # Short follow-up query — prepend last query for context
    if conversation_memory and len(query.split()) < 4:
        enriched_query = conversation_memory[-1]["query"] + " " + query

    return {
        "enriched_query":  enriched_query,
        "prior_context":   prior_context,
        "verdict_history": verdict_history,
        "domain":          domain,
        "claim_type":      analysis["claim_type"],
    }
