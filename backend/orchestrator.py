"""
backend/orchestrator.py — Central pipeline. Coordinates all agents end-to-end.

Pipeline:
  A  Claim Analysis & Domain Routing
  B  Context Management
  C  Retrieval (hybrid FAISS + BM25 + parallel web)
  D  Ranking → CrossEncoder Re-ranking → Filter → Dedup → Trim → Relevance Gate
  E  Debate (stance detection, LLM-lite)
  F  Verdict (+ absolute & strong-refute overrides)
  G  Explanation
  H  Evidence sources
  I  Memory
  J  Structured output
"""

from __future__ import annotations

from backend.utils           import analyze_claim, classify_domain
from backend.context_manager import context_manager_agent
from backend.retrieval       import retrieve_all, filter_results, deduplicate, trim_text
from backend.reliability     import rank_results
from backend.reranker        import rerank_results
from backend.relevance       import is_relevant
from backend.stance          import split_by_stance
from backend.verdict         import judge_verdict
from backend.explanation     import generate_answer, generate_explanation
from backend.memory          import conversation_memory


# ---------------------------------------------------------------------------
# Internal helper
# ---------------------------------------------------------------------------

def _build_evidence_sources(support_docs: list[dict], refute_docs: list[dict]) -> list[dict]:
    sources = [
        {
            "source":         doc.get("source", "unknown"),
            "stance":         doc.get("stance", "NEUTRAL"),
            "strength_score": round(doc.get("strength", 0.0), 4),
            "argument_type":  doc.get("argument", {}).get("argument_type", ""),
        }
        for doc in support_docs + refute_docs
    ]
    sources.sort(key=lambda x: x["strength_score"], reverse=True)
    return sources


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def orchestrator_agent(query: str) -> dict:
    """Run the full multi-agent fact-checking pipeline and return a structured result."""

    # A — Analysis & Routing
    analysis = analyze_claim(query)
    domain   = classify_domain(query)

    # B — Context Management
    context      = context_manager_agent(query, analysis, domain)
    active_query = context["enriched_query"]
    analysis     = analyze_claim(active_query)

    # C — Retrieval
    raw_results = retrieve_all(active_query, analysis, domain)

    # D — Ranking / Filtering
    results = rank_results(raw_results)
    results = rerank_results(active_query, results, top_k=5)
    results = filter_results(results)
    results = deduplicate(results)
    results = trim_text(results)
    results = sorted(results, key=lambda x: x["score"], reverse=True)[:5]
    results = [r for r in results if is_relevant(r.get("text", ""), active_query)]

    # E — Debate
    support_docs, refute_docs, neutral_docs = split_by_stance(
        results, active_query, analysis["claim_type"]
    )

    # F — Verdict
    verdict, confidence = judge_verdict(
        support_docs, refute_docs,
        query=active_query,
        all_results=results,
    )

    # G — Explanation
    answer      = generate_answer(results)
    explanation = generate_explanation(active_query, support_docs, refute_docs, verdict, domain)

    # H — Evidence sources
    evidence_sources = _build_evidence_sources(support_docs, refute_docs)

    # I — Memory
    conversation_memory.append({
        "query":           active_query,
        "verdict":         verdict,
        "domain":          domain,
        "claim_type":      analysis["claim_type"],
        "evidence_list":   [e["source"] for e in evidence_sources[:5]],
        "verdict_history": context["verdict_history"] + [verdict],
    })

    # J — Structured output
    return {
        "results":           results,
        "answer":            answer,
        "verdict":           verdict,
        "confidence":        confidence,
        "explanation":       explanation,
        "domain":            domain,
        "claim_type":        analysis["claim_type"],
        "evidence_sources":  evidence_sources,
        "support_arguments": [d["argument"] for d in support_docs],
        "refute_arguments":  [d["argument"] for d in refute_docs],
        "prior_context":     context["prior_context"],
        "verdict_history":   context["verdict_history"],
    }


def search_only(query: str) -> dict:
    """Public entry-point — delegates to orchestrator_agent()."""
    return orchestrator_agent(query)
