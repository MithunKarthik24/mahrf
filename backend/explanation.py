"""
backend/explanation.py — Answer and explanation generation.
"""

from __future__ import annotations


def generate_answer(results: list[dict]) -> str:
    return results[0]["text"] if results else "No clear answer found."


def generate_explanation(
    query: str,
    support_docs: list[dict],
    refute_docs: list[dict],
    verdict: str,
    domain: str,
) -> str:
    """Structured paragraph citing top evidence per domain from both sides."""
    top_support = support_docs[0]["text"] if support_docs else None
    top_refute  = refute_docs[0]["text"]  if refute_docs  else None

    if verdict == "INSUFFICIENT":
        return (
            f"Insufficient evidence was found to verify the claim about '{query}'. "
            "Consider refining the query or checking primary sources directly."
        )

    if verdict == "FALSE":
        out = f"The claim appears to be FALSE in the {domain} domain. "
        if top_refute:
            out += f"Evidence contradicting the claim: \"{top_refute[:200]}\". "
        if top_support:
            out += "Some sources partially align, but the overall weight of evidence refutes the claim."
        return out.strip()

    if verdict == "TRUE":
        out = f"The claim appears to be TRUE in the {domain} domain. "
        if top_support:
            out += f"Supporting evidence: \"{top_support[:200]}\". "
        if top_refute:
            out += "Minor contradictory signals were noted but are outweighed by supporting sources."
        return out.strip()

    # MISLEADING
    out = f"The claim is MISLEADING. Evidence in the {domain} domain is mixed. "
    if top_support:
        out += f"Supporting: \"{top_support[:150]}\". "
    if top_refute:
        out += f"Contradicting: \"{top_refute[:150]}\". "
    out += "The claim may be partially correct but lacks full context."
    return out.strip()
