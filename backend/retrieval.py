"""
backend/retrieval.py — FAISS, BM25, hybrid, web, and PDF ingestion.
"""

from __future__ import annotations

import os
import re
import faiss
import numpy as np
import wikipedia
import requests
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ddgs import DDGS
from rank_bm25 import BM25Okapi

from backend.embeddings import embed
from backend.relevance import compute_relevance
from backend.config import MIN_SCORE
from data.domain_kb import DOMAIN_KB


# ---------------------------------------------------------------------------
# Build per-domain FAISS indices at import time
# ---------------------------------------------------------------------------

def _build_domain_index(docs: list[dict]) -> faiss.IndexFlatIP:
    vecs = embed([d["text"] for d in docs])
    idx = faiss.IndexFlatIP(vecs.shape[1])
    idx.add(vecs)
    return idx


_domain_indices: dict[str, tuple[faiss.IndexFlatIP, list[dict]]] = {
    domain: (_build_domain_index(docs), docs)
    for domain, docs in DOMAIN_KB.items()
}

_all_docs: list[dict] = [d for docs in DOMAIN_KB.values() for d in docs]
_all_vecs = embed([d["text"] for d in _all_docs])
_global_index = faiss.IndexFlatIP(_all_vecs.shape[1])
_global_index.add(_all_vecs)

# BM25 over the full KB
_bm25 = BM25Okapi([d["text"].lower().split() for d in _all_docs])

# ---------------------------------------------------------------------------
# Tavily key (optional)
# ---------------------------------------------------------------------------

TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY", "")


# ---------------------------------------------------------------------------
# Core retrieval functions
# ---------------------------------------------------------------------------

def faiss_search(query: str, domain: str, k: int = 3) -> list[dict]:
    """Search the per-domain FAISS index, falling back to the global index."""
    q_emb = embed([query])
    results: list[dict] = []

    if domain in _domain_indices:
        idx, docs = _domain_indices[domain]
        scores, indices = idx.search(q_emb, min(k, len(docs)))
        for sc, i in zip(scores[0], indices[0]):
            if i < 0:
                continue
            doc = docs[i].copy()
            doc["similarity"] = float(sc)
            results.append(doc)

    if len(results) < k:
        g_scores, g_indices = _global_index.search(q_emb, k)
        seen = {d["text"][:60] for d in results}
        for sc, i in zip(g_scores[0], g_indices[0]):
            if i < 0 or len(results) >= k:
                break
            doc = _all_docs[i].copy()
            if doc["text"][:60] not in seen:
                doc["similarity"] = float(sc)
                results.append(doc)

    return results


def bm25_search(query: str, k: int = 5) -> list[dict]:
    """BM25 keyword retrieval over the full KB."""
    scores = _bm25.get_scores(query.lower().split())
    top_indices = np.argsort(scores)[::-1][:k]
    results = []
    for idx in top_indices:
        doc = _all_docs[idx].copy()
        doc["similarity"] = float(scores[idx]) / 10
        doc["retrieval_type"] = "bm25"
        results.append(doc)
    return results


def hybrid_retrieval(query: str, domain: str, k: int = 5) -> list[dict]:
    """Merge FAISS + BM25, then deduplicate."""
    merged = faiss_search(query, domain, k=k) + bm25_search(query, k=k)
    return deduplicate(merged)


def wiki_search(query: str, k: int = 2) -> list[dict]:
    results: list[dict] = []
    try:
        for title in wikipedia.search(query)[:k]:
            try:
                page = wikipedia.page(title, auto_suggest=False)
                results.append({
                    "text":        page.summary,
                    "source":      page.url,
                    "source_type": "wiki",
                    "similarity":  None,
                })
            except Exception:
                continue
    except Exception:
        pass
    return results


def ddg_search(query: str, k: int = 2) -> list[dict]:
    results: list[dict] = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=k):
                results.append({
                    "text":        r.get("body", ""),
                    "source":      r.get("href", ""),
                    "source_type": "ddg",
                    "similarity":  None,
                })
    except Exception:
        pass
    return results


def tavily_search(query: str, k: int = 2) -> list[dict]:
    if not TAVILY_API_KEY:
        return []
    try:
        res = requests.post(
            "https://api.tavily.com/search",
            json={"api_key": TAVILY_API_KEY, "query": query, "max_results": k},
            timeout=5,
        )
        return [
            {
                "text":        r.get("content", ""),
                "source":      r.get("url", ""),
                "source_type": "tavily",
                "similarity":  None,
            }
            for r in res.json().get("results", [])
        ]
    except Exception:
        return []


def retrieve_all(query: str, analysis: dict, domain: str) -> list[dict]:
    """
    AGENT 3 — parallel retrieval from wiki + DDG, sequential for FAISS/Tavily.
    Sets relevance-based similarity for external docs.
    """
    expanded = analysis["expanded_terms"]
    enhanced_query = f"{query} {' '.join(expanded[:6])}".strip()

    top_k = dynamic_top_k(query)
    results: list[dict] = list(hybrid_retrieval(enhanced_query, domain, k=top_k))

    with ThreadPoolExecutor() as executor:
        wiki_future = executor.submit(wiki_search, enhanced_query)
        ddg_future  = executor.submit(ddg_search, enhanced_query)
        results.extend(wiki_future.result())
        results.extend(ddg_future.result())

    results.extend(tavily_search(enhanced_query))

    for doc in results:
        if doc.get("similarity") is None:
            doc["similarity"] = compute_relevance(query, doc.get("text", ""), expanded)

    return results


# ---------------------------------------------------------------------------
# PDF ingestion
# ---------------------------------------------------------------------------

def ingest_pdf_to_domain(pdf_path: str, domain: str, chunk_size: int = 300) -> int:
    """
    PDF → overlapping text chunks → embed → add to domain FAISS index.
    Requires PyMuPDF: pip install pymupdf
    """
    try:
        import fitz
    except ImportError:
        raise RuntimeError("PDF ingestion requires PyMuPDF: pip install pymupdf")

    doc = fitz.open(pdf_path)
    full_text = " ".join(page.get_text() for page in doc)
    doc.close()

    words   = full_text.split()
    overlap = 100
    chunks  = []
    start   = 0

    while start < len(words):
        chunk = " ".join(words[start : start + chunk_size])
        if chunk.strip():
            chunks.append(chunk)
        start += chunk_size - overlap

    if not chunks:
        return 0

    source_name = Path(pdf_path).stem
    new_docs    = [{"text": c, "source": source_name, "source_type": "kb"} for c in chunks]
    vecs        = embed(chunks)

    target_index, target_docs = _domain_indices.get(domain, _domain_indices["general"])
    target_index.add(vecs)
    target_docs.extend(new_docs)
    return len(chunks)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def dynamic_top_k(query: str) -> int:
    if len(query.split()) > 12:
        return 10
    if any(w in query.lower() for w in {"compare", "difference", "impact", "cause", "versus"}):
        return 8
    return 5


def deduplicate(docs: list[dict]) -> list[dict]:
    seen: set[str] = set()
    unique: list[dict] = []
    for d in docs:
        key = d.get("text", "")[:120].lower()
        if key not in seen:
            seen.add(key)
            unique.append(d)
    return unique


def trim_text(docs: list[dict], max_len: int = 300) -> list[dict]:
    for d in docs:
        d["text"] = d.get("text", "")[:max_len]
    return docs


def filter_results(docs: list[dict]) -> list[dict]:
    return [d for d in docs if d.get("score", 0) >= MIN_SCORE]
