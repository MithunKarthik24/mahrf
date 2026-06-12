# 🔎 FactLens – Multi-Agent Evidence Reasoning System

## Overview

FactLens is a Retrieval-Augmented Generation (RAG) based multi-agent fact verification system designed to analyze claims using hybrid retrieval, semantic ranking, evidence debate, contradiction detection, and confidence calibration.

The system combines:

- Hybrid Retrieval (FAISS + BM25 + Web Search)
- Multi-Agent Reasoning Pipeline
- CrossEncoder Re-ranking
- Source Reliability Scoring
- Consensus-Based Verdict Generation
- Explainable Evidence Analysis
- Streamlit Interactive UI

The project performs evidence-grounded claim verification instead of relying on direct LLM hallucinations.

---

# 🧠 System Architecture

## Multi-Agent Pipeline

The pipeline consists of the following intelligent agents:

1. Claim Analysis Agent
2. Query Expansion Agent
3. Domain Routing Agent
4. Retrieval Agent (Hybrid RAG)
5. Reliability Agent
6. Relevance Agent
7. Debate Agents
8. Argument Structuring Agent
9. Judge Agent
10. Explanation Generator Agent
11. Context Manager Agent
12. Memory Layer

---

# ⚙️ Core Features

## ✅ Hybrid Retrieval Architecture

FactLens combines multiple retrieval mechanisms:

- FAISS Dense Vector Search
- BM25 Keyword Search
- Wikipedia Retrieval
- DuckDuckGo Search
- Tavily Search API (Optional)

Hybrid retrieval improves both semantic understanding and keyword matching.

---

## ✅ CrossEncoder Re-ranking

Retrieved documents are re-ranked using:

cross-encoder/ms-marco-MiniLM-L-6-v2

This improves evidence quality and semantic relevance.

---

## ✅ Domain-Aware Routing

Claims are automatically classified into domains:

- Health
- Environment
- Technology
- Science
- Economics
- Politics
- General

Each domain uses specialized knowledge bases.

---

## ✅ Explainable AI

The system generates:

- Supporting Evidence
- Contradicting Evidence
- Confidence Scores
- Consensus Metrics
- Source Reliability
- Explainable Verdicts

---

## ✅ Verdict Types

The system produces one of four verdicts:

| Verdict | Meaning |
|---|---|
| TRUE | Strong supporting evidence |
| FALSE | Strong contradictory evidence |
| MISLEADING | Mixed or partially correct evidence |
| INSUFFICIENT | Not enough reliable evidence |

---

# 🏗️ Technologies Used

## Frontend

- Streamlit

## Backend

- Python

## Retrieval & NLP

- SentenceTransformers
- FAISS
- BM25
- CrossEncoder
- Wikipedia API
- DuckDuckGo Search

## Libraries

- NumPy
- Pandas
- Requests
- PyMuPDF
- Rank-BM25

---

# 📂 Project Structure

```bash
FactLens/
│
├── app.py
├── rag_backend.py
├── backend/
│   └── orchestrator.py
│
├── requirements.txt
├── README.md
│
└── knowledge_base/
    └── PDFs
```

---

# 🚀 Installation

## 1. Clone Repository

```bash
git clone <repository-url>
cd FactLens
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv rag_env
rag_env\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv rag_env
source rag_env/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Required Dependencies

```txt
streamlit
pandas
numpy
faiss-cpu
sentence-transformers
rank-bm25
wikipedia
requests
ddgs
pymupdf
torch
```

---

# ▶️ Running the Application

## Start Streamlit UI

```bash
streamlit run app.py
```

---

# 🧪 Example Claims

Try the following:

```txt
Smoking causes cancer
```

```txt
Electric vehicles produce zero emissions
```

```txt
Quantum computers are widely used today
```

```txt
mRNA vaccines alter human DNA
```

---

# 📊 Pipeline Flow

```text
User Query
   ↓
Claim Analysis
   ↓
Query Expansion
   ↓
Domain Routing
   ↓
Hybrid Retrieval
   ↓
CrossEncoder Re-ranking
   ↓
Relevance Filtering
   ↓
Debate Agents
   ↓
Consensus Formation
   ↓
Confidence Calibration
   ↓
Explainable Verdict
```

---

# 🔬 Retrieval Architecture

## Dense Retrieval

Uses:

all-MiniLM-L6-v2

for semantic embeddings.

---

## Sparse Retrieval

Uses:

BM25Okapi

for keyword-based retrieval.

---

## Hybrid Merge

Both dense and sparse results are:

- merged
- deduplicated
- re-ranked

before reasoning.

---

# 📈 Confidence Scoring

Confidence is computed using:

- Retrieval Relevance
- Source Reliability
- Semantic Consistency
- Contradiction Density
- Evidence Consensus

---

# 🧠 Source Reliability Scoring

| Source Type | Reliability |
|---|---|
| WHO / CDC / NASA | Very High |
| .gov / .edu | High |
| Research Sources | Moderate-High |
| Wikipedia | Moderate |
| General Web Sources | Lower |

---

# 📚 PDF Knowledge Base Support

FactLens supports custom PDF ingestion.

## Features

- PDF chunking
- Overlapping context windows
- FAISS indexing
- Domain-specific ingestion

## Example

```python
ingest_pdf_to_domain(
    "research_paper.pdf",
    "health"
)
```

---

# 🛡️ Safety Notice

This system performs probabilistic evidence analysis using retrieval-grounded reasoning.

It does NOT determine objective truth.

Human verification and primary sources are recommended for critical decisions.

---

# 📸 UI Features

The Streamlit dashboard includes:

- Live Agent Execution Timeline
- Consensus Visualization
- Supporting vs Refuting Evidence
- Retrieval Diagnostics
- Confidence Breakdown
- System Architecture View

---

# 🔮 Future Improvements

- LangGraph Integration
- Gemini/OpenAI Debate Agents
- Temporal Reasoning
- Multimodal Evidence Retrieval
- Citation Verification
- Knowledge Graph Integration

---

# 👨‍💻 Authors

Developed as a Multi-Agent RAG-based Fact Verification System for advanced evidence-grounded AI reasoning.