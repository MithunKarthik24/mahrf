"""
data/domain_kb.py — Per-domain knowledge base entries.
"""

DOMAIN_KB: dict[str, list[dict]] = {
    "health": [
        {"text": "mRNA vaccines do not alter human DNA.", "source": "WHO", "source_type": "kb"},
        {"text": "Smoking causes lung cancer and heart disease.", "source": "WHO", "source_type": "kb"},
        {"text": "Antibiotics are ineffective against viral infections.", "source": "CDC", "source_type": "kb"},
        {"text": "Regular physical exercise reduces the risk of cardiovascular disease.", "source": "WHO", "source_type": "kb"},
    ],
    "environment": [
        {"text": "Electric vehicles reduce overall air pollution compared to gasoline cars.", "source": "EPA", "source_type": "kb"},
        {"text": "Climate change is primarily driven by human greenhouse gas emissions.", "source": "IPCC", "source_type": "kb"},
    ],
    "tech": [
        {"text": "Quantum computers are not widely used today and are still experimental.", "source": "IBM", "source_type": "kb"},
    ],
    "science": [
        {"text": "The Earth is approximately 4.5 billion years old.", "source": "NASA", "source_type": "kb"},
    ],
    "economics": [
        {"text": "Inflation is the rate at which the general level of prices for goods and services rises.", "source": "IMF", "source_type": "kb"},
        {"text": "GDP measures the total monetary value of goods and services produced in a country.", "source": "WorldBank", "source_type": "kb"},
    ],
    "politics": [
        {"text": "Democratic elections involve free, fair, and periodic voting by eligible citizens.", "source": "UN", "source_type": "kb"},
        {"text": "International law is a system of rules accepted as binding between nations.", "source": "UN", "source_type": "kb"},
    ],
    "general": [
        {"text": "Critical thinking involves evaluating evidence before accepting claims as true.", "source": "UNESCO", "source_type": "kb"},
    ],
}
