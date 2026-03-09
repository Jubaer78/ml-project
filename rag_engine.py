"""
ArtRAG — Core RAG Engine
Handles embedding, FAISS indexing, retrieval, and Mistral generation.
"""

import os
import json
import time
import logging
from pathlib import Path

import numpy as np
import faiss
import wikipediaapi
from tqdm import tqdm
from sentence_transformers import SentenceTransformer
from mistralai import Mistral

from knowledge_base import WIKIART_KNOWLEDGE, WIKIPEDIA_TOPICS

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
log = logging.getLogger(__name__)

# ── Paths ─────────────────────────────────────────────────────────────────────
DATA_DIR    = Path(__file__).parent / "data"
FAISS_PATH  = DATA_DIR / "artrag.faiss"
DOCS_PATH   = DATA_DIR / "artrag_docs.json"
CHUNKS_PATH = DATA_DIR / "artrag_chunks.json"

# ── Config ────────────────────────────────────────────────────────────────────
EMBED_MODEL    = "all-MiniLM-L6-v2"
MISTRAL_MODEL  = "mistral-medium-latest"
TOP_K          = 4
TEMPERATURE    = 0.3
MAX_TOKENS     = 700


def doc_to_text(doc: dict) -> str:
    """Convert an art document dict to a rich text string for embedding."""
    parts = [
        f"Title: {doc['title']}",
        f"Artist: {doc['artist']}",
        f"Year: {doc['year']}",
        f"Style: {doc['style']}",
        f"Genre: {doc['genre']}",
    ]
    if doc.get("medium") and doc["medium"] != "N/A":
        parts.append(f"Medium: {doc['medium']}")
    if doc.get("location") and doc["location"] != "N/A":
        parts.append(f"Location: {doc['location']}")
    parts.append(f"Description: {doc['description']}")
    return "\n".join(parts)


def fetch_wikipedia_docs(topics: list[str], progress_cb=None) -> list[dict]:
    """Fetch supplemental art articles from Wikipedia."""
    wiki = wikipediaapi.Wikipedia(language="en", user_agent="ArtRAG/1.0 (local)")
    docs = []
    for i, topic in enumerate(topics):
        try:
            page = wiki.page(topic)
            if page.exists():
                docs.append({
                    "title": f"Wikipedia: {topic}",
                    "artist": "Various", "year": "N/A", "style": "N/A",
                    "genre": "Wikipedia Article", "medium": "N/A", "location": "N/A",
                    "description": page.summary[:1500],
                })
        except Exception as e:
            log.warning(f"Wikipedia fetch failed for '{topic}': {e}")
        if progress_cb:
            progress_cb(i + 1, len(topics), topic)
        time.sleep(0.3)
    return docs


class ArtRAG:
    """
    ArtRAG: Retrieval-Augmented Generation for Art & Artist Knowledge.

    Pipeline:
        query  ->  embed  ->  FAISS cosine search  ->  top-k docs  ->  Mistral LLM  ->  answer
    """

    SYSTEM_PROMPT = """You are ArtRAG, an expert AI assistant specialising in art history,
artworks, and artists. You have deep knowledge of paintings, sculptures, art movements,
and the lives of great artists across all periods and cultures.

You are given relevant context passages retrieved from an art knowledge base.
Use ONLY this context to answer the user's question accurately and engagingly.

Guidelines:
- Be informative, accurate, and engaging
- Reference specific details from the context: dates, locations, techniques, dimensions
- Use art terminology appropriately (chiaroscuro, sfumato, impasto, en plein air, etc.)
- When discussing a painting, mention the artist, year, style, medium, and current location
- When discussing an artist, mention key works, period, nationality, and notable techniques
- If the context is insufficient, say so honestly and provide what general knowledge you can
"""

    def __init__(
        self,
        faiss_index,
        documents: list,
        text_chunks: list,
        embedder,
        mistral_api_key: str,
        model: str = MISTRAL_MODEL,
        top_k: int = TOP_K,
    ):
        self.index     = faiss_index
        self.documents = documents
        self.chunks    = text_chunks
        self.embedder  = embedder
        self.client    = Mistral(api_key=mistral_api_key)
        self.model     = model
        self.top_k     = top_k

    # ── Retrieval ──────────────────────────────────────────────────────────────
    def retrieve(self, query: str) -> list[dict]:
        """Embed query and return top-k most similar art documents."""
        q_emb  = self.embedder.encode([query], convert_to_numpy=True)
        q_norm = (q_emb / np.linalg.norm(q_emb)).astype("float32")
        scores, idxs = self.index.search(q_norm, self.top_k)
        return [
            {"doc": self.documents[i], "chunk": self.chunks[i], "score": float(s)}
            for s, i in zip(scores[0], idxs[0])
            if i != -1
        ]

    # ── Generation ─────────────────────────────────────────────────────────────
    def answer(self, query: str) -> tuple[str, list[dict]]:
        """
        Full RAG pipeline: retrieve context then generate answer with Mistral.
        Returns (answer_text, retrieved_sources).
        """
        retrieved = self.retrieve(query)

        sep     = "\n" + "─" * 60 + "\n"
        context = sep.join(
            f"[Source {i+1} | relevance={r['score']:.3f}]\n{r['chunk']}"
            for i, r in enumerate(retrieved)
        )
        user_message = (
            f"Art knowledge base context:\n\n{context}\n\n"
            f"{'─'*60}\n"
            f"Using the context above, answer this question:\n\n{query}"
        )

        response = self.client.chat.complete(
            model=self.model,
            messages=[
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user",   "content": user_message},
            ],
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )
        return response.choices[0].message.content, retrieved

    # ── Add document ───────────────────────────────────────────────────────────
    def add_document(self, doc: dict) -> None:
        """Add a new artwork/artist document to the live index."""
        chunk = doc_to_text(doc)
        emb   = self.embedder.encode([chunk], convert_to_numpy=True)
        emb_n = (emb / np.linalg.norm(emb)).astype("float32")
        self.documents.append(doc)
        self.chunks.append(chunk)
        self.index.add(emb_n)
        log.info(f"Added: '{doc['title']}' by {doc['artist']} | Total: {self.index.ntotal}")

    def __repr__(self):
        return f"ArtRAG(model={self.model}, top_k={self.top_k}, docs={self.index.ntotal})"


# ── Build / Load ──────────────────────────────────────────────────────────────

def build_index(all_docs: list[dict], embedder) -> tuple:
    """Build FAISS index from documents."""
    chunks = [doc_to_text(d) for d in all_docs]
    log.info(f"Embedding {len(chunks)} documents...")
    embeddings = embedder.encode(chunks, show_progress_bar=True, batch_size=32, convert_to_numpy=True)
    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    embeddings_norm = (embeddings / norms).astype("float32")
    index = faiss.IndexFlatIP(embeddings_norm.shape[1])
    index.add(embeddings_norm)
    return index, chunks


def save_index(index, all_docs: list, chunks: list) -> None:
    """Persist FAISS index and metadata to disk."""
    DATA_DIR.mkdir(exist_ok=True)
    faiss.write_index(index, str(FAISS_PATH))
    with open(DOCS_PATH,   "w", encoding="utf-8") as f:
        json.dump(all_docs, f, ensure_ascii=False, indent=2)
    with open(CHUNKS_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)
    log.info(f"Saved index ({index.ntotal} docs) to {DATA_DIR}/")


def load_index() -> tuple | None:
    """Load persisted FAISS index and metadata. Returns None if not found."""
    if not (FAISS_PATH.exists() and DOCS_PATH.exists() and CHUNKS_PATH.exists()):
        return None
    index = faiss.read_index(str(FAISS_PATH))
    with open(DOCS_PATH,   encoding="utf-8") as f:
        docs = json.load(f)
    with open(CHUNKS_PATH, encoding="utf-8") as f:
        chunks = json.load(f)
    log.info(f"Loaded index ({index.ntotal} docs) from {DATA_DIR}/")
    return index, docs, chunks


def initialise(
    mistral_api_key: str,
    rebuild: bool = False,
    use_wikiart_hf: bool = False,
    wikiart_max: int = 5000,
    wiki_progress_cb=None,
    wikiart_progress_cb=None,
) -> "ArtRAG":
    """
    Initialise ArtRAG — loads from disk if available, otherwise builds from scratch.

    Args:
        mistral_api_key     : Your Mistral API key.
        rebuild             : Force rebuild even if cached index exists.
        use_wikiart_hf      : Also load huggan/wikiart from HuggingFace.
        wikiart_max         : Max artworks to load from HuggingFace (default 5000).
        wiki_progress_cb    : Progress callback for Wikipedia fetch.
        wikiart_progress_cb : Progress callback for HuggingFace fetch.
    """
    log.info("Loading embedding model...")
    embedder = SentenceTransformer(EMBED_MODEL)

    cached = None if rebuild else load_index()

    if cached:
        index, all_docs, chunks = cached
        log.info("Using cached index.")
    else:
        log.info("Building index from scratch...")

        # 1. Curated WikiArt knowledge base
        all_docs = list(WIKIART_KNOWLEDGE)
        log.info(f"  Curated WikiArt entries : {len(all_docs)}")

        # 2. Wikipedia supplement
        log.info("  Fetching Wikipedia articles...")
        wiki_docs = fetch_wikipedia_docs(WIKIPEDIA_TOPICS, progress_cb=wiki_progress_cb)
        all_docs += wiki_docs
        log.info(f"  Wikipedia articles      : {len(wiki_docs)}")

        # 3. HuggingFace WikiArt dataset (optional)
        if use_wikiart_hf:
            try:
                from load_wikiart import load_wikiart_hf
                log.info(f"  Loading HuggingFace WikiArt (max {wikiart_max})...")
                hf_docs = load_wikiart_hf(
                    max_artworks=wikiart_max,
                    progress_cb=wikiart_progress_cb,
                )
                all_docs += hf_docs
                log.info(f"  HuggingFace artworks    : {len(hf_docs)}")
            except ImportError:
                log.warning("  load_wikiart.py not found — skipping HuggingFace WikiArt.")

        log.info(f"  TOTAL documents         : {len(all_docs)}")
        index, chunks = build_index(all_docs, embedder)
        save_index(index, all_docs, chunks)

    return ArtRAG(
        faiss_index=index,
        documents=all_docs,
        text_chunks=chunks,
        embedder=embedder,
        mistral_api_key=mistral_api_key,
    )