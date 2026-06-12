"""
backend/config.py — Constants and configuration for the full pipeline.
"""

# ---------------------------------------------------------------------------
# Claim Analysis
# ---------------------------------------------------------------------------

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "shall",
    "should", "may", "might", "can", "could", "to", "of", "in", "on",
    "at", "by", "for", "with", "about", "that", "this", "and", "or",
    "but", "so", "it", "its", "not", "no", "more", "than", "from",
}

CAUSAL_WORDS = {"causes", "leads", "results", "produces", "triggers", "due"}
COMPARISON_WORDS = {"more", "less", "better", "worse", "higher", "lower", "than"}

EXPANSION_MAP: dict[str, list[str]] = {
    "vaccine":    ["vaccination", "immunisation", "inoculation", "jab"],
    "vaccines":   ["vaccination", "immunisation", "inoculation"],
    "climate":    ["global warming", "climate change", "greenhouse effect"],
    "emissions":  ["carbon dioxide", "CO2", "greenhouse gases"],
    "electric":   ["EV", "battery-powered", "zero-emission"],
    "cancer":     ["malignancy", "tumour", "carcinoma", "oncology"],
    "ai":         ["artificial intelligence", "machine learning", "deep learning"],
    "quantum":    ["quantum computing", "qubit", "superposition"],
    "antibiotic": ["antibiotics", "antimicrobial", "penicillin"],
    "inflation":  ["price rise", "CPI", "cost of living"],
    "gdp":        ["gross domestic product", "economic output", "national income"],
    "election":   ["vote", "ballot", "polling", "democracy"],
    "smoking":    ["tobacco", "cigarettes", "nicotine"],
    "exercise":   ["physical activity", "fitness", "workout"],
    "pollution":  ["contamination", "air quality", "particulates"],
    "dna":        ["genome", "genetics", "nucleotide"],
    "earth":      ["planet", "geology", "geophysics"],
}

# ---------------------------------------------------------------------------
# Reliability Agent
# ---------------------------------------------------------------------------

TRUSTED_SOURCES  = {"who", "cdc", "nasa", "ipcc", "epa", "nih", "fda",
                    "imf", "worldbank", "un", "unesco"}
RESEARCH_HINTS   = {"journal", "research", "study", "nature", "science", "pubmed"}
TRUSTED_TLDS     = {".gov", ".edu"}
TRUSTED_DOMAINS  = {"nature.com", "science.org", "pubmed.ncbi", "imf.org",
                    "worldbank.org", "un.org", "britannica.com"}

# ---------------------------------------------------------------------------
# Verdict thresholds
# ---------------------------------------------------------------------------

ABSOLUTE_WORDS   = {"all", "always", "zero", "completely", "never", "every",
                    "none", "entirely", "totally", "impossible", "guaranteed"}
REFUTE_SIGNALS   = {"not", "no evidence", "limited", "disproven", "false",
                    "myth", "incorrect", "debunked", "misleading", "exaggerated"}

MIN_SCORE            = 0.3
MISLEADING_THRESHOLD = 0.15
INSUFFICIENT_SCORE   = 0.10
