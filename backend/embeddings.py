"""
backend/embeddings.py — Embedding model and cross-encoder, cached at load time.
"""

from __future__ import annotations

import numpy as np
from functools import lru_cache
from sentence_transformers import SentenceTransformer, CrossEncoder


@lru_cache(maxsize=1)
def get_model() -> SentenceTransformer:
    return SentenceTransformer("all-MiniLM-L6-v2")


@lru_cache(maxsize=1)
def get_reranker() -> CrossEncoder:
    return CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def embed(texts: list[str]) -> np.ndarray:
    return get_model().encode(texts, convert_to_numpy=True)
