# 🎨 ArtRAG — Art Knowledge AI

Retrieval-Augmented Generation system for querying art history, artworks, and artists.
Ask questions like *"Tell me about the Mona Lisa"* and get grounded, detailed answers.

---

## 🗂️ Project Structure

```
artrag/
├── app.py                     ← Streamlit frontend (run this)
├── rag_engine.py              ← RAG pipeline: embed → FAISS → Mistral
└── EDA/               
    ├── 01_eda.ipynb    
    └── report.md  
├── knowledge_base.py          ← WikiArt curated dataset + Wikipedia topics
├── .pre-commit-config.yaml       
├── src/      
    └── test_ruff.py 
├── docs/      
    └── ml_system_design_doc.md 
├── requirements.txt           ← Python dependencies
├── pyproject.toml      
├── .gitignore
└── data/                      ← Auto-created on first run
    ├── artrag.faiss           (FAISS vector index)
    ├── artrag_docs.json       (document metadata)
    └── artrag_chunks.json     (text chunks)
```

---

## ⚙️ Setup Instructions 

### Prerequisites

Make sure you have these installed:

| Tool | Version | Download |
|------|---------|----------|
| Python | 3.10 or 3.11 | https://python.org/downloads |
| pip | Latest | Comes with Python |
| VS Code | Latest | https://code.visualstudio.com |



### Setting up a virtual environment
```
python -m venv .venv
source .venv/bin/activate # Linux/Mac
```
# OR
```
.venv\Scripts\activate # Windows
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

**Total download size:** ~1.5 GB (mostly the embedding model, downloaded on first run)

---

### Run the App

```bash
streamlit run app.py
```
---

## 💬 Example Questions

| Category | Question |
|----------|----------|
| Artwork | *Tell me about the Mona Lisa* |
| Artwork | *What makes The Starry Night so special?* |
| Artwork | *Describe Guernica and what it represents* |
| Artist | *Who was Leonardo da Vinci?* |
| Artist | *Tell me about Frida Kahlo's life* |
| Artist | *What technique did Rembrandt use for lighting?* |
| Movement | *What is Impressionism?* |
| Movement | *How did Cubism change art?* |
| Movement | *What is Surrealism?* |
| Technique | *What is sfumato technique?* |
| Technique | *What is chiaroscuro?* |
| Comparison | *Compare van Gogh and Monet's styles* |

---



## 🏗️ Architecture

```
User Question
     │
     ▼
SentenceTransformer  ──  all-MiniLM-L6-v2
Embed query → 384-dim vector
     │
     ▼
FAISS IndexFlatIP
Exact cosine similarity search → Top-4 chunks
     │
     ▼
Retrieved Art Documents
(WikiArt + Wikipedia)
     │
     ▼
Mistral LLM  ──  mistral-medium-latest
System prompt + context + query → answer
     │
     ▼
✅ Grounded Art History Answer
```

---

## 🗄️ Knowledge Base Coverage

| Artist | Works | Biography |
|--------|-------|-----------|
| Leonardo da Vinci | Mona Lisa, Last Supper, Vitruvian Man | ✅ |
| Vincent van Gogh | Starry Night, Sunflowers, Bedroom in Arles | ✅ |
| Pablo Picasso | Guernica, Les Demoiselles d'Avignon | ✅ |
| Claude Monet | Impression Sunrise, Water Lilies | ✅ |
| Michelangelo | Creation of Adam, David | ✅ |
| Rembrandt van Rijn | The Night Watch | ✅ |
| Frida Kahlo | The Two Fridas | ✅ |
| Johannes Vermeer | Girl with a Pearl Earring | ✅ |
| Salvador Dalí | Persistence of Memory | ✅ |
| Sandro Botticelli | Birth of Venus | ✅ |

---

## ➕ Adding Your Own Artworks

**Via the UI:** Use the **"Add artwork"** form in the sidebar.


Disk space needed: ~1.5 GB (embedding model cache)
RAM needed: ~500 MB minimum
