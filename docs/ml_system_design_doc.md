# 🎨 ArtRAG — ML System Design Document

**Project:** ArtRAG — Art & Artist Knowledge Retrieval-Augmented Generation System  
**Version:** 1.0  
**Author:** Student — ITMO University  
**Date:** March 2026  
**Status:** In Development  
**Repository:** [github.com/Jubaer78/ml-sys-design-project](https://github.com/Jubaer78/ml-project)

---

## Table of Contents

- [1. Objectives and Prerequisites](#1-objectives-and-prerequisites)
  - [1.1 Why Do We Go Into Product Development?](#11-why-do-we-go-into-product-development)
  - [1.2 Business Requirements and Restrictions](#12-business-requirements-and-restrictions)
  - [1.3 Project / Iteration Scope](#13-project--iteration-scope)
  - [1.4 Prerequisites for the Solution](#14-prerequisites-for-the-solution)
- [2. Methodology](#2-methodology)
  - [2.1 Task Statement](#21-task-statement)
  - [2.2 Solution Flowchart](#22-solution-flowchart)
  - [2.3 Stages of Problem Solving](#23-stages-of-problem-solving)
- [3. Pilot Training](#3-pilot-training)
  - [3.1 Method of Pilot Evaluation](#31-method-of-pilot-evaluation)
  - [3.2 What We Consider a Successful Pilot](#32-what-we-consider-a-successful-pilot)
  - [3.3 Computational Costs](#33-computational-costs)
- [4. Implementation](#4-implementation)
  - [4.1 Solution Architecture](#41-solution-architecture)
  - [4.2 Infrastructure and Scalability](#42-infrastructure-and-scalability)
  - [4.3 System Operation Requirements](#43-system-operation-requirements)
  - [4.4 System Security](#44-system-security)
  - [4.5 Data Security and GDPR](#45-data-security-and-gdpr)
  - [4.6 Costs](#46-costs)
  - [4.7 Integration Points](#47-integration-points)
  - [4.8 Risks and Uncertainties](#48-risks-and-uncertainties)
- [Appendix A: Repository File Structure](#appendix-a-repository-file-structure)
- [Appendix B: Technology Stack](#appendix-b-technology-stack)

---

## 1. Objectives and Prerequisites

### 1.1 Why Do We Go Into Product Development?

#### 🎯 Business Goal

ArtRAG is developed to make art history knowledge universally accessible through natural language interaction. The system enables students, museum visitors, educators, and art enthusiasts to query a rich, curated knowledge base about artworks and artists, and receive accurate, grounded answers instantly — without requiring any specialist technical knowledge.

The core business motivation is to demonstrate a production-quality RAG application for domain-specific Q&A, showcasing how retrieval and generation can be combined to produce a trustworthy, verifiable AI product that is more reliable than a general-purpose LLM used alone.

**Current process being automated:** Before ArtRAG, a user wanting to answer a specific art history question had to manually search Wikipedia or Google, read through multiple unstructured articles, and synthesise the answer themselves. There was no conversational interface, no source attribution, and no protection against misinformation from unreliable sources. ArtRAG replaces this with a single natural language query that returns a grounded, sourced answer in seconds.

#### 🤖 Why Will Using ML Solve This Problem?

Traditional keyword search cannot understand semantic intent. A question such as *"What technique gave the Mona Lisa its mysterious quality?"* requires understanding of artistic concepts — not matching keywords. Machine learning enables:

- **Semantic search** — embedding-based similarity matches intent and meaning, not surface keywords
- **Contextual generation** — the Mistral LLM synthesises retrieved knowledge into coherent, human-quality prose answers
- **Scalability** — the same pipeline handles thousands of artworks without hand-authored rules
- **Grounding** — RAG prevents hallucination by anchoring every LLM response to verified source documents
- **Domain specificity** — a fine-tuned system prompt ensures the model behaves as an expert art historian

#### ✅ What Will We Consider a Successful Iteration?

- A user can ask any natural language question about a famous artwork, artist, or art movement
- The system returns an accurate, readable answer within 3 seconds on a standard laptop
- Retrieved source documents are displayed alongside each answer, enabling the user to verify facts
- The UI is intuitive — a first-time user can ask a question within 30 seconds without reading documentation
- The system launches automatically from `.env` configuration — no manual setup steps during demo
- Retrieval accuracy reaches at least 85% on the 12-query evaluation set

---

### 1.2 Business Requirements and Restrictions

#### Brief Description of the Business Task

ArtRAG is an interactive question-answering system for the art history domain. It uses a curated WikiArt knowledge base, Wikipedia supplemental articles, and optionally the full HuggingFace `huggan/wikiart` dataset (~80k artworks) as its knowledge source. Users interact via a [Streamlit](https://streamlit.io) web interface running locally on their machine.

#### Business Requirements

| Requirement | Description |
|---|---|
| Natural language input | Users ask free-form questions in English — no structured queries required |
| Grounded answers | All responses anchored to retrieved source documents, not generated from model memory alone |
| Source transparency | Each answer displays retrieved documents with relevance scores |
| Local execution | System runs entirely on a personal machine — no cloud infrastructure needed |
| Response time | Answer generated within ~3 seconds after question submission |
| Expandable knowledge base | New artworks/artists added via UI form or editing `knowledge_base.py` and rebuilding |
| Persistent index | FAISS vector index cached to disk — no full rebuild required on each launch |
| Secure configuration | API key stored in `.env` file, git-ignored — never exposed in source code or UI |

#### Business Restrictions

- **API cost** — Mistral API calls incur usage cost; model choice (small / medium / large) directly affects expense per query
- **Internet required** — Mistral API requires an active internet connection at query time; no offline generation fallback in v1.0
- **Language** — current version supports English queries and knowledge base only
- **No image understanding** — the system queries text descriptions of artworks, not artwork images themselves
- **Knowledge cutoff** — Wikipedia data is fetched at index-build time; real-time updates require a manual rebuild
- **Single-user only** — Streamlit single-session model; no multi-user or concurrent session support

#### What We Expect From This Iteration

Deliver a fully working local ArtRAG prototype with: a curated knowledge base (30+ artworks, 15+ artist biographies, 8 art movements), a polished Streamlit UI, FAISS vector search with persisted index, Mistral LLM answer generation, source attribution display, and optional HuggingFace WikiArt dataset integration up to 20,000 artworks.

#### Pilot Business Process — How the Model Is Used

| Step | Action | System Behaviour |
|---|---|---|
| 1 | User launches app | Streamlit reads `.env`, auto-triggers ArtRAG initialisation, loads or builds FAISS index from `data/` |
| 2 | User types a question | Query encoded with SentenceTransformer (all-MiniLM-L6-v2) into a 384-dim embedding vector |
| 3 | Vector retrieval | FAISS IndexFlatIP returns top-4 most semantically similar document chunks (cosine similarity) |
| 4 | LLM generation | Mistral API receives system prompt + retrieved context + user query → grounded answer |
| 5 | Display to user | Answer in chat UI; source documents with relevance scores shown in a card below |
| 6 | Follow-up questions | User continues conversation; each query triggers a fresh retrieval + generation cycle |

#### What Constitutes a Successful Pilot?

| Success Criterion | Target |
|---|---|
| Retrieval accuracy | ≥ 85% — correct document in top-4 for 12 labelled evaluation queries |
| Answer factual accuracy | Zero hallucination of artist names, dates, artwork locations on known artworks |
| Response time | ≤ 3 seconds end-to-end on a standard laptop (CPU-only, cached index) |
| Startup time | ≤ 5 seconds when loading from cached FAISS index |
| Usability | First-time user asks a question within 30 seconds without reading docs |
| Source coverage | All 8 art movements, 10 major artists, and 20+ artworks answerable from knowledge base |

#### Possible Project Development Paths

- **Path A** — Scale knowledge: load full `huggan/wikiart` dataset (~80k artworks) and evaluate recall improvement
- **Path B** — Improve embeddings: replace `all-MiniLM-L6-v2` with Mistral Embed API for domain-specific vectors
- **Path C** — Multi-turn memory: include conversation history in the Mistral prompt for contextual follow-ups
- **Path D** — Image Q&A: integrate Mistral Vision to answer questions about uploaded artwork images
- **Path E** — Deploy publicly: containerise with Docker and deploy to [Streamlit Community Cloud](https://streamlit.io/cloud) or [HuggingFace Spaces](https://huggingface.co/spaces)

---

### 1.3 Project / Iteration Scope

#### In Scope — Business Tasks Closed in This Iteration

| Deliverable | Description |
|---|---|
| Curated knowledge base | `knowledge_base.py` — 30+ artworks, 15+ biographies, 8 movements (WikiArt + Wikipedia) |
| HuggingFace integration | `load_wikiart.py` — optional loading of `huggan/wikiart` up to 20,000 artworks via UI toggle |
| Embedding pipeline | SentenceTransformer `all-MiniLM-L6-v2` — 384-dim dense vectors, CPU-friendly, free |
| Vector index | FAISS IndexFlatIP — exact cosine similarity, persisted to `data/` directory between sessions |
| RAG pipeline | `rag_engine.py` — `retrieve()`, `answer()`, `add_document()` — full pipeline with Mistral integration |
| LLM integration | Mistral API (`mistral-medium-latest`) with expert art historian system prompt |
| Streamlit UI | `app.py` — dark museum-aesthetic interface with chat, sidebar controls, source cards, add-artwork form |
| Baseline evaluation | 12-query retrieval accuracy evaluation |
| Documentation | [README.md](./README.md) with full local setup guide; this design document |

#### Out of Scope — Not Closed in This Iteration

- Image-based or visual similarity search — artwork images are not embedded in v1.0
- Multi-language support — English only in this iteration
- User authentication or multi-user session management
- Cloud deployment, containerisation (Docker / Kubernetes), or CI/CD pipeline
- Fine-tuning or training a custom LLM — Mistral API is used off-the-shelf
- Real-time knowledge base updates — index must be manually rebuilt after new documents are added
- Cross-encoder re-ranking of retrieved documents
- Conversation memory — chat history displayed to user but not sent to Mistral in the prompt

#### Code Quality and Reproducibility

- All dependencies pinned in `requirements.txt` with minimum version constraints — reproducible install
- API keys managed via `python-dotenv` (`.env` file) — no secrets in source code, safe for public GitHub
- `.gitignore` excludes `.env`, `data/`, `__pycache__/` — repository is clean and safe to publish
- `knowledge_base.py` is a pure data file — no side effects on import, independently testable
- `rag_engine.py` is stateless and deterministic — same query on a fixed index always returns the same documents
- [README.md](./README.md) provides complete zero-to-running setup instructions for any Python 3.10+ environment
- Module separation: data (`knowledge_base.py`), logic (`rag_engine.py`), UI (`app.py`) — clean architecture

#### Planned Technical Debt

- **Chunking strategy** — long Wikipedia articles truncated to 1,500 characters rather than properly chunked with overlap; degrades recall on detailed queries
- **HuggingFace descriptions** — auto-generated from metadata fields (artist, style, genre) rather than real artwork descriptions; low information density
- **No re-ranking** — top-k results returned as-is; a cross-encoder re-ranker (e.g. `ms-marco-MiniLM`) would improve precision at k=1
- **Embedding model** — `all-MiniLM-L6-v2` is fast and free but smaller than domain-specific or Mistral embed models
- **No conversation history in prompt** — Mistral receives only the current query; multi-turn context is lost
- **No LLM response caching** — identical queries always trigger a fresh API call; no cost savings on repeated questions

---

### 1.4 Prerequisites for the Solution

#### General Assumptions and Justifications

| # | Assumption | Justification |
|---|---|---|
| 1 | English-language queries and KB | WikiArt and Wikipedia data is in English; Mistral performs best in English; target user base is international academic |
| 2 | Domain-closed Q&A | Questions expected to be about art history; system prompt instructs model to flag out-of-domain queries rather than hallucinate |
| 3 | Static knowledge base is sufficient | Art history facts do not change frequently; a periodic manual rebuild is acceptable for this iteration |
| 4 | Single-user local deployment | No concurrency requirements in scope; Streamlit single-session model is adequate for academic prototype |
| 5 | GPU not required | `all-MiniLM-L6-v2` runs efficiently on CPU; FAISS flat index performs well under 100k docs without GPU |
| 6 | Mistral API availability | Assumes reliable internet and active Mistral account; acceptable dependency for local academic prototype |
| 7 | Top-4 retrieval is sufficient | 4 documents provide ~1,500–2,000 tokens of context — enough for detailed answers without exceeding prompt limits |

#### Data Blocks Used

| Data Block | Details |
|---|---|
| WikiArt curated KB | Hand-authored entries: 10 artists, 25+ artworks, 8 movements — high quality, verified, low volume (~30 docs) |
| Wikipedia API | 12 art topic articles fetched at build time via `wikipedia-api` — medium quality, structured summaries (~1,500 chars each) |
| HuggingFace `huggan/wikiart` | ~80k artwork records: artist / style / genre labels — very high volume, low description quality (auto-generated) |
| User additions | Via sidebar form or `knowledge_base.py` edit — live `add_document()` without rebuild |

#### Model Architecture and Hyperparameters

| Component | Choice | Rationale |
|---|---|---|
| Embedding model | `all-MiniLM-L6-v2` (384-dim) | Fast CPU inference, strong semantic similarity, free — ideal for local prototype |
| Vector index | FAISS IndexFlatIP | Exact search, no approximation error; suitable for < 100k docs on CPU |
| Similarity metric | Cosine (inner product after L2 normalisation) | Magnitude-invariant; standard for semantic text similarity tasks |
| Retrieval top-k | 4 documents | Balances context richness against prompt length and Mistral API cost |
| LLM | `mistral-medium-latest` | Strong instruction following; good art domain knowledge; cost-effective |
| Temperature | 0.3 | Low temperature = factual, grounded responses appropriate for Q&A |
| Max tokens | 700 | Sufficient for detailed multi-paragraph answers without excessive API cost |

#### System Pipeline Overview

```
USER QUERY  (natural language)
     │
     ▼
SentenceTransformer — all-MiniLM-L6-v2
→  384-dim L2-normalised embedding vector
     │
     ▼
FAISS IndexFlatIP — exact cosine similarity search
→  Top-4 most relevant documents
     │
     ▼
RETRIEVED CONTEXT
WikiArt curated + Wikipedia articles + HuggingFace WikiArt (optional)
     │
     ▼
MISTRAL API — mistral-medium-latest
system prompt + context + query  →  grounded answer
     │
     ▼
STREAMLIT UI
answer in chat bubble + source cards with relevance scores
```

---

## 2. Methodology

### 2.1 Task Statement


ArtRAG is a **domain-specific open-domain question answering (ODQA)** system built on Retrieval-Augmented Generation (RAG). From a technical perspective it combines two sub-tasks:

1. **Dense information retrieval** — given a natural language query, find the most semantically relevant documents from a fixed corpus using vector similarity search
2. **Conditional text generation** — given retrieved context documents, generate a factually grounded, human-quality answer using a large language model

This is **not** a classification, regression, forecasting, or optimisation task. It is a retrieval + generation pipeline where quality is measured by retrieval recall, answer factual accuracy, and response coherence.

The system is entirely **inference-time** — no model training or fine-tuning is performed. The embedding model (`all-MiniLM-L6-v2`) and LLM (Mistral) are used as pre-trained off-the-shelf components. The "learning" in the system occurs through knowledge base construction and prompt engineering.

#### Business Metric → ML Metric Mapping

| Business Metric | ML / Technical Metric | Measurement Method |
|---|---|---|
| Answer is accurate and trustworthy | Retrieval accuracy @4 ≥ 85% | 12-query labelled eval set — check if expected doc in top-4 |
| Answer contains no false facts | Hallucination rate = 0 on known queries | Manual check: 5 sampled answers vs. Wikipedia ground truth |
| System is fast enough for real use | Response latency p50 ≤ 3s | Measured end-to-end from query submit to answer display |
| RAG adds value over bare LLM | RAG vs. No-RAG specificity score | Side-by-side comparison on 3 queries: dates, locations, dimensions |
| System launches quickly | Startup time ≤ 5s (cached index) | Measured from `streamlit run app.py` to ready state |

---

### 2.2 Solution Flowchart

The diagram below shows the ArtRAG baseline architecture. The **baseline** and **main MVP** share the same pipeline — they differ only in the size and richness of the knowledge base (curated ~42-doc baseline vs. up to 20,042-doc HuggingFace-extended MVP).

```
┌─────────────────────────────────────────────────────────┐
│           KNOWLEDGE BASE CONSTRUCTION  [once]           │
│                                                         │
│  Baseline:  30+ WikiArt curated entries                 │
│           + 12 Wikipedia articles  →  ~42 docs          │
│                                                         │
│  MVP:     + HuggingFace huggan/wikiart                  │
│             (500–20,000 artworks via UI slider)         │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│              TEXT SERIALISATION & EMBEDDING             │
│                                                         │
│  doc_to_text()  →  structured string per document       │
│  SentenceTransformer (all-MiniLM-L6-v2)                 │
│  →  384-dim float32 vectors, L2-normalised              │
│  Batch size: 32                                         │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│            FAISS INDEX BUILD & PERSISTENCE              │
│                                                         │
│  IndexFlatIP  ←  normalised embedding matrix            │
│  Saved to:  data/artrag.faiss                           │
│             data/artrag_docs.json                       │
│             data/artrag_chunks.json                     │
│  Next launch: load from disk in < 1 second              │
└────────────────────────┬────────────────────────────────┘
                         │
          ┌──────────────┴──────────────┐
          │   RUNTIME  (every query)    │
          └──────────────┬──────────────┘
                         ▼
┌─────────────────────────────────────────────────────────┐
│             QUERY EMBEDDING & RETRIEVAL                 │
│                                                         │
│  User query  →  SentenceTransformer  →  384-dim vector  │
│  FAISS IndexFlatIP.search()                             │
│  →  top-k=4 documents (cosine similarity)               │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│          PROMPT CONSTRUCTION & LLM GENERATION           │
│                                                         │
│  System prompt (expert art historian)                   │
│  + Retrieved context (4 chunks)                         │
│  + User query                                           │
│  →  Mistral API  (mistral-medium-latest)                │
│     Temperature: 0.3  |  Max tokens: 700                │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│              UI DISPLAY & SOURCE ATTRIBUTION            │
│                                                         │
│  Streamlit chat bubble  →  grounded answer              │
│  Source cards  →  title, artist, relevance score        │
└─────────────────────────────────────────────────────────┘
```

---

### 2.3 Stages of Problem Solving

Each stage is described separately for the **Baseline** and the **Main MVP** where they differ.

---

#### Stage 1 — Data Preparation

**Input data and entities:**

| Data Source | Details |
|---|---|
| WikiArt curated entries | `knowledge_base.py` — hand-authored dicts: `title`, `artist`, `year`, `style`, `genre`, `medium`, `location`, `description` |
| Wikipedia API | `wikipedia-api` library — fetches article summaries for 12 art topics at build time; truncated to 1,500 chars |
| HuggingFace `huggan/wikiart` (MVP only) | Streaming load of up to 20,000 records: `artist`, `style`, `genre` label fields |
| User additions | Via Streamlit form or direct edit of `knowledge_base.py` — same dict schema as WikiArt entries |

**Data availability:**

| Source | Available? | Required Role | Quality Checked |
|---|---|---|---|
| `knowledge_base.py` | ✅ Yes — included in repo | Data Scientist | ✅ Yes — manually verified |
| Wikipedia API | ✅ Yes — free, no auth | Data Scientist | Partial — auto-fetched summaries |
| `huggan/wikiart` | ✅ Yes — free HuggingFace | Data Scientist | ❌ No — auto-generated descriptions |
| Custom user data | On demand — added via UI | Product Owner / User | ❌ No — user responsibility |

**Stage outcome:** A clean list of document dicts all following the schema `{title, artist, year, style, genre, medium, location, description}`. No missing required fields. Ready for text serialisation.

---

#### Stage 2 — Text Serialisation & Embedding

**Baseline:** `doc_to_text()` formats each document as a structured string joining all fields. SentenceTransformer (`all-MiniLM-L6-v2`) encodes all chunks in batches of 32. Duration: ~2–5 seconds for 42 docs.

**MVP:** Same pipeline scaled to up to 20,000 documents. Encoding ~5,000 docs takes approximately 60–90 seconds on CPU. Result cached to disk.

| Parameter | Value |
|---|---|
| Embedding model | `all-MiniLM-L6-v2` (sentence-transformers) |
| Vector dimension | 384 |
| Normalisation | L2 norm applied before indexing |
| Batch size | 32 |
| Baseline duration | ~2–5 seconds |
| MVP duration (5k docs) | ~60–90 seconds (CPU) |

**Quality metric:** Embedding model verified on STS Benchmark (Spearman correlation ~0.87). No domain-specific fine-tuning.

**Risk:** `all-MiniLM-L6-v2` may miss nuanced art terminology (sfumato, impasto, chiaroscuro).  
**Mitigation:** Enrich descriptions in `knowledge_base.py` with explicit technique terminology.

**Stage outcome:** `float32` numpy array of shape `[n_docs × 384]`, L2-normalised, ready for FAISS indexing.

---

#### Stage 3 — FAISS Index Construction & Validation

FAISS `IndexFlatIP` built from normalised embedding matrix. Index saved to `data/artrag.faiss`. Document metadata and text chunks saved to `data/artrag_docs.json` and `data/artrag_chunks.json`.

- **Baseline:** index contains ~42 vectors. Build time < 1 second.
- **MVP:** index contains up to 20,042 vectors. Build time < 5 seconds at max scale.

**Validation:** 12-query evaluation set with labelled expected documents. Retrieval accuracy = fraction of queries where the expected document appears in top-4 results.

| Metric | Target |
|---|---|
| Retrieval accuracy @4 | ≥ 85% (10/12 queries correct) |
| Index build time (baseline) | < 1 second |
| Index build time (MVP 5k) | < 5 seconds |
| Index load time (cached) | < 1 second |

**Risk:** FAISS `IndexFlatIP` performs exact search — no approximation risk. For > 100k docs, migration to `IndexIVFFlat` would be recommended.

**Business review:** Teacher / evaluator verifies that the index correctly retrieves expected documents for the 8 art movement queries and 12 baseline evaluation queries.

---

#### Stage 4 — RAG Pipeline Integration & Prompt Engineering

The `ArtRAG` class (`rag_engine.py`) integrates retrieval and generation. The system prompt instructs Mistral to behave as an expert art historian, use only retrieved context, reference specific dates/locations/techniques, and flag insufficient context honestly.

- **Baseline:** Single-turn Q&A. Each query triggers a fresh retrieval + generation cycle with no conversation history in the prompt.
- **MVP delta:** Same pipeline. Conversation history visible in UI but not sent to Mistral (noted as technical debt).

| Parameter | Baseline / MVP |
|---|---|
| System prompt | Expert art historian, use only context, cite dates/locations/techniques |
| Context window | 4 retrieved chunks (~1,500–2,000 tokens total context) |
| LLM | `mistral-medium-latest` |
| Temperature | 0.3 (factual, low creativity) |
| Max tokens | 700 per answer |
| Conversation history | Not included in prompt (v1.0 — technical debt) |

**Quality metric:** Factual accuracy — zero hallucination of artist names, dates, artwork locations on the 12 known-answer evaluation queries.

**Risk:** Mistral may add general knowledge not present in retrieved context if context is weak.  
**Mitigation:** System prompt explicitly instructs *"use ONLY the provided context"*.

**Business review:** Evaluator manually checks 5 sample answers against Wikipedia facts. All key facts (date, location, technique) must match.

---

#### Stage 5 — Evaluation & Baseline Comparison

Evaluation performed on a 12-query labelled test set covering: individual artworks (6), artist biographies (3), art movements (3).

| Evaluation Metric | Definition & Target |
|---|---|
| Retrieval accuracy @4 | Fraction of queries where expected doc in top-4. Target: ≥ 85% |
| Answer factual accuracy | Manual check of 5 answers: all key facts correct. Target: 100% on known-answer queries |
| RAG vs. No-RAG comparison | 3 comparison queries run with and without context to demonstrate grounding value |
| Response time | Time from query submission to answer display. Target: ≤ 3 seconds |
| Startup time | App ready from `.env` load. Target: ≤ 5 seconds (cached index) |

**Baseline comparison:** Same 3 queries answered with and without retrieved context (bare Mistral). RAG must outperform No-RAG on specificity (exact dates, locations, dimensions) to validate the approach.

---

## 3. Pilot Training

### 3.1 Method of Pilot Evaluation

The pilot is conducted as a structured A/B evaluation comparing two groups:

| Group | Description |
|---|---|
| **Group A — RAG (ArtRAG)** | User queries answered by the full RAG pipeline: SentenceTransformer retrieval + Mistral generation grounded in knowledge base context |
| **Group B — No-RAG (Baseline)** | Same user queries answered by Mistral API with no retrieved context — bare LLM with the same system prompt but empty context window |

**Evaluation procedure:**

1. Select 12 labelled evaluation queries covering artworks, artists, and movements
2. Run all 12 queries through both Group A (ArtRAG) and Group B (No-RAG)
3. For each answer pair, evaluate: factual accuracy, specificity (dates, locations, dimensions cited), and hallucination presence
4. Calculate retrieval accuracy @4 for Group A only
5. Record response time for both groups
6. Present 3 answer pairs to a human evaluator (teacher) for blind comparison

The pilot does not require a separate user panel — it is evaluated by the project author and academic supervisor on the 12-query evaluation set.

---

### 3.2 What We Consider a Successful Pilot


| Success Metric | Formalised Target |
|---|---|
| Retrieval accuracy @4 | ≥ 85% (≥ 10 of 12 queries retrieve expected document in top-4) |
| Factual accuracy | 100% — zero hallucinated artist names, dates, or artwork locations |
| RAG vs. No-RAG superiority | RAG answers score higher on specificity for ≥ 10 of 12 queries |
| Response time | ≤ 3 seconds end-to-end per query on standard laptop (CPU-only, cached index) |
| Startup time | ≤ 5 seconds from app launch to ready state using cached FAISS index |
| Art movement coverage | All 8 art movements correctly attributed in dedicated movement queries |
| Usability | First-time user asks a question within 30 seconds without documentation |
| System stability | Zero crashes or unhandled exceptions during a 20-query continuous session |

---

### 3.3 Computational Costs

The system is **inference-only** — no model training costs. All computational costs are runtime inference costs.

| Cost Component | Estimate |
|---|---|
| Embedding model download | ~90 MB — one-time, cached by `sentence-transformers` library |
| Index build time (baseline ~42 docs) | ~3–5 seconds on CPU — one-time per knowledge base version |
| Index build time (MVP 5,000 docs) | ~60–90 seconds on CPU — one-time, then loaded from disk |
| Index load time (cached) | < 1 second — fast on all subsequent launches |
| Mistral API cost per query | ~$0.002–$0.006 per query (`mistral-medium-latest`, ~700 output tokens) |
| Pilot cost (12 evaluation queries) | ~$0.03–$0.07 total — negligible |
| Monthly cost (100 queries/month) | ~$0.20–$0.60 — well within free tier or minimal budget |
| RAM usage (baseline) | ~300 MB — embedding model + FAISS index + Streamlit |
| RAM usage (MVP 5k docs) | ~500 MB — acceptable on any modern laptop |

> **Constraint:** Total pilot API cost must not exceed $1.00. At ~$0.005 per query this allows 200 evaluation queries — more than sufficient.

---

## 4. Implementation

> *Note: ArtRAG is a local prototype — not a cloud-deployed production service. Sections below address security, data compliance, and risk for the local deployment context.*

### 4.1 Solution Architecture

ArtRAG is a three-layer local application:

| Layer | Module | Responsibility |
|---|---|---|
| UI Layer | `app.py` (Streamlit) | Chat interface, sidebar controls, session state, auto-init from `.env` |
| Logic Layer | `rag_engine.py` (ArtRAG class) | Embedding, FAISS retrieval, Mistral API call, response assembly |
| Data Layer | `knowledge_base.py` + `data/` | Static knowledge base + persisted FAISS index + JSON metadata |

**Service interactions:**

- `app.py` → `rag_engine.py` — calls `initialise()` at startup and `artrag.answer(query)` on each user message
- `rag_engine.py` → SentenceTransformer — local model call for embedding (no network required)
- `rag_engine.py` → FAISS — local in-process vector search (no network required)
- `rag_engine.py` → [Mistral API](https://docs.mistral.ai/api/) — HTTPS POST to `api.mistral.ai/v1/chat/completions` (network required)
- `rag_engine.py` → disk — reads/writes `data/artrag.faiss`, `artrag_docs.json`, `artrag_chunks.json`

There are no microservices, message queues, or databases in the local prototype. The entire system runs as a **single Python process**.

**Component architecture diagram:**

```
┌─────────────────────────────────────────────────────┐
│                   USER BROWSER                      │
│              localhost:8501 (Streamlit)              │
└──────────────────────┬──────────────────────────────┘
                       │  HTTP
                       ▼
┌─────────────────────────────────────────────────────┐
│                  app.py (UI Layer)                  │
│  - Streamlit session state                          │
│  - Chat rendering                                   │
│  - Sidebar controls                                 │
│  - Auto-init from .env                              │
└──────────────────────┬──────────────────────────────┘
                       │  Python function calls
                       ▼
┌─────────────────────────────────────────────────────┐
│              rag_engine.py (Logic Layer)             │
│                                                     │
│  ┌────────────────┐    ┌──────────────────────┐     │
│  │ SentenceTransf │    │   FAISS IndexFlatIP  │     │
│  │ (local model)  │───▶│   (in-process)       │     │
│  └────────────────┘    └──────────────────────┘     │
│                                  │                  │
│                                  ▼                  │
│                      ┌───────────────────┐          │
│                      │   Mistral API     │──── 🌐   │
│                      │ (external HTTPS)  │          │
│                      └───────────────────┘          │
└──────────────────────┬──────────────────────────────┘
                       │  File I/O
                       ▼
┌─────────────────────────────────────────────────────┐
│               Data Layer (disk)                     │
│  knowledge_base.py  │  data/artrag.faiss            │
│  load_wikiart.py    │  data/artrag_docs.json        │
│                     │  data/artrag_chunks.json      │
└─────────────────────────────────────────────────────┘
```

---

### 4.2 Infrastructure and Scalability

| Infrastructure Choice | Justification |
|---|---|
| Local Python process | Zero deployment overhead; appropriate for academic prototype; no cloud costs |
| Streamlit | Rapid UI development; built-in session state; trivial to run locally with one command |
| FAISS CPU (`IndexFlatIP`) | Exact search; no GPU required; handles up to ~100k docs comfortably on CPU |
| `sentence-transformers` | Local model inference; no API cost for embedding; works offline |
| Mistral API (external) | Avoids need to host a local LLM (~7B+ params); cost-effective at low query volume |
| Disk-based persistence | Simple, portable; `data/` folder works on any OS without a database server |

**Pros:**

- Zero infrastructure cost — runs on any laptop with Python 3.10+
- No cloud account or deployment pipeline required
- Fully reproducible — clone repo, install requirements, add `.env` key, run app
- Fast iteration — change `knowledge_base.py` and rebuild index in seconds

**Cons and limitations:**

- Not scalable to concurrent users — Streamlit single-session model
- Mistral API creates internet dependency at query time
- FAISS `IndexFlatIP` linear scan becomes slow above ~500k docs
- No persistent conversation memory across sessions

**Why this is better than alternatives:**

| Alternative | Why Not Chosen |
|---|---|
| Hosted cloud (AWS/GCP) | Far more complex; no IAM, VPC, or billing config needed for academic prototype |
| Local LLM (Ollama + Llama) | Eliminates ~8 GB model download and GPU requirement; Mistral API gives better answer quality |
| ChromaDB / Pinecone | Adds operational complexity without benefit at < 100k doc scale |

**Scalability per component:**

| Component | Current Limit | Scale-Up Path |
|---|---|---|
| FAISS `IndexFlatIP` | ~100k docs on CPU before latency degrades | Migrate to `IndexIVFFlat` (approximate, faster) for > 100k docs |
| SentenceTransformer | ~5k docs/min on CPU | Add GPU acceleration or use Mistral Embed API |
| Mistral API | Rate-limited by account tier | Switch to `mistral-large` or self-hosted model for higher throughput |
| Streamlit | 1 concurrent user | Re-implement frontend in FastAPI + React for multi-user deployment |
| `data/` disk storage | ~50 MB per 10k docs | Move to PostgreSQL + pgvector for large-scale deployment |

**Potential bottlenecks:**

- **Mistral API latency** is the dominant bottleneck at ~1.5–2.5s per query
- **Index rebuild time** scales linearly with document count — becomes slow above 50k docs
- **Embedding batch processing** is CPU-bound — single-threaded by default

---

### 4.3 System Operation Requirements

**Hardware requirements:**

| Requirement | Minimum | Recommended |
|---|---|---|
| CPU | 2 cores, 2 GHz | 4+ cores, 3 GHz |
| RAM | 4 GB | 8 GB |
| Disk space | 2 GB (model cache + index) | 5 GB (with HuggingFace dataset) |
| Network | 1 Mbps (Mistral API queries) | 10 Mbps (for fast HuggingFace dataset download) |
| GPU | Not required | Optional — speeds up embedding by ~5× |
| OS | Windows 10 / macOS 12 / Ubuntu 20.04 | Any Python 3.10+ compatible OS |

**SLA and performance requirements:**

| Metric | Target |
|---|---|
| Response latency p50 | ≤ 3 seconds per query (retrieval ~50ms + Mistral API ~1.5–2.5s) |
| Response latency p95 | ≤ 6 seconds (Mistral API peak latency under load) |
| Startup time (cached index) | ≤ 5 seconds |
| Startup time (cold build, baseline) | ≤ 30 seconds |
| Throughput | 1 query at a time — single-user local prototype |
| Index update latency | < 1 second via `add_document()` for single artwork addition |

**Reliability requirements:**

| Metric | Target |
|---|---|
| Availability | Local process — availability equals user's machine uptime; no formal SLA for prototype |
| Crash recovery | Streamlit auto-reloads on file save; full recovery in < 5 seconds (cached index) |
| Data durability | FAISS index persisted to disk; no data loss on app crash |
| Mistral API failure | Handled with try/catch; error message shown in chat; retry on next query |

**Retraining / model replacement scenario:**

ArtRAG has no trained model to retrain. However, knowledge base updates follow this process:

1. Add new entries to `knowledge_base.py` or via the UI Add Artwork form
2. Delete the `data/` folder or click **Rebuild index** in the sidebar
3. App auto-rebuilds the FAISS index on next launch — no code changes required
4. To replace the embedding model: update `EMBED_MODEL` constant in `rag_engine.py`, delete `data/`, rebuild
5. To replace the LLM: update `MISTRAL_MODEL` constant in `rag_engine.py` — no index rebuild needed

---

### 4.4 System Security


| Vulnerability | Severity | Mitigation |
|---|---|---|
| API key exposure | High | `.env` file excluded from git via `.gitignore`; `.env.example` with placeholder committed instead |
| Prompt injection | Low | System prompt explicitly instructs *"use ONLY the provided context"*; single-user local deployment |
| Dependency CVEs | Low | Minimum versions pinned in `requirements.txt`; run `pip audit` periodically |
| Local file access | Low | App reads/writes only from `data/` subdirectory; no user-controllable file path input |

Overall security risk is **LOW** for a single-user local academic prototype with no public network exposure.

---

### 4.5 Data Security and GDPR


The ArtRAG knowledge base contains exclusively **public domain art history information**:

- WikiArt data — descriptions of historical artworks and deceased artists — **no personal data**
- Wikipedia data — encyclopaedic art history content — **public domain, no PII**
- HuggingFace `huggan/wikiart` — artwork metadata labels — **no personal data**
- User queries — typed locally; not stored persistently; cleared on session end or **Clear chat** button
- No user accounts, no login, no analytics, no tracking — **system collects zero user data**

**GDPR status:** NO GDPR-regulated personal data is processed. No data processing agreement required. No data retention policy needed.

The only external data transmission is the user's query text sent to the [Mistral API](https://mistral.ai/terms/) — covered by Mistral's own GDPR-compliant data processing terms.

**Other laws:** No HIPAA, CCPA, or FERPA implications. Art history Q&A has no regulatory data handling requirements.

---

### 4.6 Costs

| Cost Item | Estimate |
|---|---|
| Embedding model | Free — `all-MiniLM-L6-v2` via `sentence-transformers` (Apache 2.0) |
| FAISS | Free — Meta open source (MIT license) |
| Streamlit | Free — open source framework |
| Wikipedia API | Free — no authentication required |
| HuggingFace datasets | Free — public dataset, no API key needed |
| Mistral API — `mistral-medium` | ~$0.003 per 1k input tokens + $0.009 per 1k output tokens |
| Estimated cost per query | ~$0.003–$0.008 (1 query ≈ 800 input + 700 output tokens) |
| Monthly cost (100 queries) | ~$0.30–$0.80 / month |
| Monthly cost (500 queries) | ~$1.50–$4.00 / month |
| Infrastructure | $0 — local machine, no server or cloud costs |
| **Total monthly estimate** | **$0.30–$4.00 depending on query volume** |

---

### 4.7 Integration Points

| Service | Integration Method | Details |
|---|---|---|
| [Mistral API](https://docs.mistral.ai/api/) | HTTPS REST (`mistralai` SDK) | `POST /v1/chat/completions` — auth via Bearer token in `.env`; JSON request/response |
| SentenceTransformer | Local Python import | `SentenceTransformer.encode()` — no network call after model download |
| FAISS | Local Python import | `IndexFlatIP.search()` — in-process call; reads from `data/artrag.faiss` on disk |
| [Wikipedia API](https://wikipedia-api.readthedocs.io/) | HTTP REST (`wikipedia-api`) | `GET /api/rest_v1/page/summary/{topic}` — no auth; 0.3s rate-limit delay between calls |
| [HuggingFace Datasets](https://huggingface.co/datasets/huggan/wikiart) | Python import + HTTP stream | `load_dataset('huggan/wikiart', streaming=True)` — downloads on first use, cached |
| Disk (`data/` directory) | Local file I/O | `faiss.write_index` / `read_index` + `json.dump` / `load` for docs and chunks |

---

### 4.8 Risks and Uncertainties

| Risk | Severity | Mitigation |
|---|---|---|
| Mistral API unavailability or rate limiting | Medium | Implement retry logic; switch to `mistral-small-latest` for lower rate limit; show clear error in UI |
| Retrieval accuracy below 85% target | Medium | Enrich knowledge base descriptions; tune top-k parameter; add re-ranking in MVP |
| HuggingFace download fails or is slow | Low | HuggingFace WikiArt is optional toggle; baseline works fully without it |
| `all-MiniLM-L6-v2` misses art terminology | Low | Enrich document descriptions with explicit technique terms; consider Mistral Embed API in future |
| FAISS index corrupted on disk | Low | Delete `data/` folder and rebuild — takes < 90 seconds; documented in [README.md](./README.md) |
| Mistral API cost overrun | Low | `mistral-small-latest` available as fallback; cost per query < $0.01; monitored in [Mistral console](https://console.mistral.ai/) |
| Python version incompatibility | Low | `requirements.txt` pins all packages; [README.md](./README.md) specifies Python 3.10–3.11 |
| LLM prompt injection via user query | Low | System prompt instructs use-only-context; single-user local deployment; no public exposure |

---

### 4.9 Future System Expansion

Planned future extensions after project completion:

| Extension | Description | Impact |
|---|---|---|
| **Full WikiArt dataset** | Load all ~80k artworks from `huggan/wikiart` with real descriptions | Major recall improvement |
| **Mistral Embed API** | Replace `all-MiniLM-L6-v2` with `mistral-embed` for domain-specific vectors | Better art terminology matching |
| **Cross-encoder re-ranking** | Add `ms-marco-MiniLM` re-ranker after FAISS retrieval | Improved precision at k=1 |
| **Conversation memory** | Include last N turns in Mistral prompt for multi-turn context | Natural follow-up questions |
| **Image Q&A** | Integrate Mistral Vision API — user uploads artwork image, system answers about it | Major new use case |
| **Multi-language support** | Add translated knowledge base entries; query in French, Russian, etc. | Broader user base |
| **GPU acceleration** | Enable CUDA for SentenceTransformer embedding | ~5× faster index build |
| **FAISS IndexIVFFlat** | Replace exact search with approximate for > 100k docs | Scales to full WikiArt corpus |
| **Cloud deployment** | Docker + [Streamlit Community Cloud](https://streamlit.io/cloud) or [HuggingFace Spaces](https://huggingface.co/spaces) | Public access, no local setup |
| **Online feature store** | Add real-time artwork data feed from museum APIs (e.g. [Met API](https://metmuseum.github.io/)) | Always up-to-date knowledge base |


*ArtRAG — ML System Design Document | ITMO University | 2026*

