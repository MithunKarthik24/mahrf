"""
data/domain_rules.py — Keyword sets used by the domain routing agent.
"""

DOMAIN_RULES: dict[str, set[str]] = {
    "health": {
        "vaccine", "vaccines", "disease", "medicine", "virus", "drug",
        "mrna", "infection", "antibiotic", "cancer", "health", "smoking",
        "exercise", "fitness", "medication", "symptom", "diagnosis",
    },
    "environment": {
        "pollution", "climate", "emissions", "carbon", "electric",
        "greenhouse", "fossil", "renewable", "temperature", "deforestation",
        "biodiversity", "ocean", "wildfire", "drought",
    },
    "tech": {
        "ai", "quantum", "software", "computer", "algorithm", "neural",
        "robot", "automation", "semiconductor", "internet", "cybersecurity",
        "blockchain", "machine", "learning", "model",
    },
    "science": {
        "physics", "biology", "chemistry", "dna", "atom", "earth",
        "space", "nasa", "experiment", "theory", "evolution", "genome",
        "particle", "gravity", "universe",
    },
    "economics": {
        "economy", "inflation", "gdp", "trade", "market", "recession",
        "interest", "rate", "unemployment", "fiscal", "monetary", "tax",
        "debt", "investment", "stock", "currency", "price",
    },
    "politics": {
        "election", "government", "policy", "law", "democracy", "senate",
        "congress", "parliament", "president", "minister", "vote", "ballot",
        "legislation", "constitution", "treaty", "sanction",
    },
}
