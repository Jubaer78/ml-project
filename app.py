"""
ArtRAG — Streamlit Frontend
"""

import os
import time
import shutil
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="ArtRAG — Art Knowledge AI",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
[data-testid="stSidebar"] {
    min-width: 280px !important;
    max-width: 280px !important;
    transform: none !important;
    visibility: visible !important;
}
[data-testid="collapsedControl"] { display: none !important; }
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Crimson+Text:ital@0;1&family=DM+Mono:wght@400;500&display=swap');
html, body, [class*="css"] { font-family: 'Crimson Text', Georgia, serif; background-color: #0f0e0d; color: #e8e0d0; }
.stApp { background: #0f0e0d; }
[data-testid="stSidebar"] { background: #1a1714 !important; border-right: 1px solid #2e2a24; }
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 { font-family: 'Playfair Display', serif; color: #c9a84c; }
.artrag-header { text-align: center; padding: 2.5rem 0 1.5rem; border-bottom: 1px solid #2e2a24; margin-bottom: 2rem; }
.artrag-title { font-family: 'Playfair Display', serif; font-size: 3.2rem; font-weight: 700; color: #e8e0d0; letter-spacing: 0.05em; margin: 0; line-height: 1.1; }
.artrag-title span { color: #c9a84c; font-style: italic; }
.artrag-subtitle { font-family: 'Crimson Text', serif; font-size: 1.15rem; color: #9e8f78; font-style: italic; margin-top: 0.5rem; letter-spacing: 0.03em; }
.artrag-divider { width: 60px; height: 1px; background: #c9a84c; margin: 1rem auto; }
.chat-container { max-width: 860px; margin: 0 auto; padding: 0 1rem; }
.msg-user { display: flex; justify-content: flex-end; margin-bottom: 1.4rem; }
.msg-user .bubble { background: #2a2218; border: 1px solid #3d3426; border-radius: 16px 16px 4px 16px; padding: 0.9rem 1.3rem; max-width: 75%; font-size: 1.05rem; color: #e8e0d0; line-height: 1.6; }
.msg-assistant { display: flex; justify-content: flex-start; margin-bottom: 1.4rem; }
.msg-assistant .bubble { background: #171411; border: 1px solid #2e2a24; border-left: 3px solid #c9a84c; border-radius: 4px 16px 16px 16px; padding: 1.1rem 1.4rem; max-width: 85%; font-size: 1.05rem; color: #e8e0d0; line-height: 1.75; }
.msg-avatar { width: 32px; height: 32px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1rem; flex-shrink: 0; margin-top: 0.2rem; }
.avatar-user { background: #2a2218; border: 1px solid #3d3426; margin-left: 0.6rem; }
.avatar-bot { background: #1e1a15; border: 1px solid #c9a84c44; margin-right: 0.6rem; }
.sources-card { background: #13110e; border: 1px solid #2e2a24; border-radius: 10px; padding: 0.9rem 1.1rem; margin-top: 0.6rem; max-width: 85%; }
.sources-title { font-family: 'DM Mono', monospace; font-size: 0.7rem; color: #c9a84c; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 0.5rem; }
.source-item { font-family: 'DM Mono', monospace; font-size: 0.78rem; color: #7a6e5e; padding: 0.25rem 0; border-top: 1px solid #1e1a15; display: flex; justify-content: space-between; align-items: center; }
.source-item:first-of-type { border-top: none; }
.source-score { background: #1e1a15; border: 1px solid #2e2a24; border-radius: 4px; padding: 0.1rem 0.4rem; font-size: 0.72rem; color: #c9a84c; }
.stChatInputContainer { border-top: 1px solid #2e2a24 !important; background: #0f0e0d !important; padding: 1rem 0 !important; }
.stChatInput textarea { background: #1a1714 !important; border: 1px solid #2e2a24 !important; color: #e8e0d0 !important; font-family: 'Crimson Text', serif !important; font-size: 1.05rem !important; border-radius: 12px !important; }
.stChatInput textarea:focus { border-color: #c9a84c !important; box-shadow: 0 0 0 2px #c9a84c22 !important; }
.stButton > button { background: #1a1714 !important; border: 1px solid #3d3426 !important; color: #c9a84c !important; font-family: 'DM Mono', monospace !important; font-size: 0.8rem !important; letter-spacing: 0.05em !important; border-radius: 8px !important; transition: all 0.2s !important; }
.stButton > button:hover { background: #2a2218 !important; border-color: #c9a84c !important; }
[data-testid="metric-container"] { background: #1a1714; border: 1px solid #2e2a24; border-radius: 10px; padding: 0.8rem 1rem; }
[data-testid="metric-container"] [data-testid="stMetricLabel"] { font-family: 'DM Mono', monospace; font-size: 0.72rem; color: #7a6e5e; letter-spacing: 0.08em; text-transform: uppercase; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { font-family: 'Playfair Display', serif; font-size: 1.6rem; color: #c9a84c; }
.streamlit-expanderHeader { font-family: 'DM Mono', monospace !important; font-size: 0.8rem !important; color: #7a6e5e !important; background: #13110e !important; border: 1px solid #2e2a24 !important; border-radius: 8px !important; }
.stSpinner > div { border-color: #c9a84c transparent transparent transparent !important; }
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0f0e0d; }
::-webkit-scrollbar-thumb { background: #2e2a24; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #3d3426; }
.stTextInput > div > div > input, .stSelectbox > div > div { background: #1a1714 !important; border: 1px solid #2e2a24 !important; color: #e8e0d0 !important; border-radius: 8px !important; }
.stTextInput > label, .stSelectbox > label { color: #9e8f78 !important; font-family: 'DM Mono', monospace !important; font-size: 0.78rem !important; }
.status-badge { display: inline-flex; align-items: center; gap: 0.4rem; background: #1a1714; border: 1px solid #2e2a24; border-radius: 20px; padding: 0.25rem 0.75rem; font-family: 'DM Mono', monospace; font-size: 0.72rem; color: #7a6e5e; }
.status-dot { width: 7px; height: 7px; border-radius: 50%; background: #4caf7d; animation: pulse 2s infinite; }
@keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.4; } }
.welcome-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.75rem; margin: 1.5rem 0; }
.welcome-card { background: #13110e; border: 1px solid #2e2a24; border-radius: 12px; padding: 1rem 1.2rem; cursor: pointer; transition: border-color 0.2s; }
.welcome-card:hover { border-color: #c9a84c44; }
.welcome-card-icon { font-size: 1.4rem; margin-bottom: 0.4rem; }
.welcome-card-q { font-family: 'Crimson Text', serif; font-size: 0.95rem; color: #c4b89a; line-height: 1.4; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
defaults = {
    "messages"      : [],
    "artrag"        : None,
    "initialising"  : False,
    "init_done"     : False,
    "api_key"       : os.getenv("MISTRAL_API_KEY", ""),
    "show_sources"  : True,
    "query_count"   : 0,
    "pending_query" : None,
    "use_wikiart_hf": False,
    "wikiart_max"   : 5000,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Auto-init from .env key ───────────────────────────────────────────────────
if (
    st.session_state.api_key
    and not st.session_state.init_done
    and not st.session_state.initialising
):
    st.session_state.initialising = True
    st.rerun()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:1.2rem 0 1rem;">
        <div style="font-size:2.5rem;">🎨</div>
        <div style="font-family:'Playfair Display',serif; font-size:1.4rem; color:#c9a84c; margin-top:0.3rem;">ArtRAG</div>
        <div style="font-family:'DM Mono',monospace; font-size:0.7rem; color:#7a6e5e; letter-spacing:0.1em;">ART KNOWLEDGE AI</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    if st.session_state.init_done:
        # ── Status badge ──────────────────────────────────────────────────────
        st.markdown("""
        <div class="status-badge">
            <div class="status-dot"></div>
            System Ready
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Stats ─────────────────────────────────────────────────────────────
        if st.session_state.artrag:
            col1, col2 = st.columns(2)
            col1.metric("Docs",    st.session_state.artrag.index.ntotal)
            col2.metric("Queries", st.session_state.query_count)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Settings ──────────────────────────────────────────────────────────
        st.markdown(
            '<div style="font-family:\'DM Mono\',monospace;font-size:0.72rem;color:#7a6e5e;'
            'letter-spacing:0.08em;text-transform:uppercase;margin-bottom:0.5rem;">Settings</div>',
            unsafe_allow_html=True,
        )
        st.session_state.show_sources = st.toggle(
            "Show sources", value=st.session_state.show_sources
        )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🔄  Rebuild index", use_container_width=True):
            from rag_engine import DATA_DIR
            if DATA_DIR.exists():
                shutil.rmtree(DATA_DIR)
            st.session_state.artrag       = None
            st.session_state.init_done    = False
            st.session_state.initialising = False
            st.session_state.messages     = []
            st.rerun()

        if st.button("🗑️  Clear chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        st.divider()

        # ── About ─────────────────────────────────────────────────────────────
        with st.expander("ℹ️  About"):
            st.markdown("""
            **ArtRAG** uses Retrieval-Augmented Generation to answer art questions
            grounded in a curated knowledge base.

            **Stack:**
            - 🔍 FAISS vector search
            - 🧠 SentenceTransformers embeddings
            - 🤖 Mistral LLM
            - 📖 WikiArt + Wikipedia data

            **Data covers:**
            - 30+ famous artworks
            - 15+ artist biographies
            - 8 art movements
            - Wikipedia supplement
            """)

        # ── HuggingFace WikiArt ───────────────────────────────────────────────
        with st.expander("🌐  HuggingFace WikiArt"):
            st.markdown("""
            <div style="font-family:'DM Mono',monospace;font-size:0.75rem;color:#7a6e5e;line-height:1.6;">
            Load up to 80,000 artworks from the
            <b style="color:#c9a84c;">huggan/wikiart</b> dataset.
            Cached after first download.
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

            use_hf = st.toggle(
                "Enable HuggingFace WikiArt",
                value=st.session_state.use_wikiart_hf,
                key="use_wikiart_hf",
            )
            max_artworks = st.slider(
                "Max artworks to load",
                min_value=500, max_value=20000,
                value=st.session_state.wikiart_max,
                step=500, key="wikiart_max",
            )
            if use_hf:
                st.markdown(
                    f'<div style="font-family:\'DM Mono\',monospace;font-size:0.72rem;'
                    f'color:#c9a84c;margin-top:0.3rem;">'
                    f'⚠️ Loading {max_artworks:,} artworks will take a few minutes on first run.</div>',
                    unsafe_allow_html=True,
                )
            if st.button("🔄  Rebuild with these settings", use_container_width=True):
                from rag_engine import DATA_DIR
                if DATA_DIR.exists():
                    shutil.rmtree(DATA_DIR)
                st.session_state.artrag       = None
                st.session_state.init_done    = False
                st.session_state.initialising = False
                st.session_state.messages     = []
                st.rerun()

        # ── Add artwork ───────────────────────────────────────────────────────
        with st.expander("➕  Add artwork"):
            with st.form("add_art_form"):
                title  = st.text_input("Title")
                artist = st.text_input("Artist")
                year   = st.text_input("Year")
                style  = st.text_input("Style")
                desc   = st.text_area("Description", height=100)
                submit = st.form_submit_button("Add to knowledge base")
            if submit and st.session_state.artrag and title and artist:
                st.session_state.artrag.add_document({
                    "title": title, "artist": artist,
                    "year": year or "N/A", "style": style or "N/A",
                    "genre": "Custom", "medium": "N/A",
                    "location": "N/A", "description": desc or "",
                })
                st.success(f"✅ Added '{title}'")

    else:
        # ── No key warning ────────────────────────────────────────────────────
        if not st.session_state.api_key:
            st.warning("⚠️ No API key found in `.env`")
            st.markdown("""
            <div style="font-family:'DM Mono',monospace;font-size:0.72rem;color:#7a6e5e;line-height:1.6;margin-top:0.5rem;">
            Create a <b style="color:#c9a84c;">.env</b> file in the project folder:<br><br>
            <code style="color:#c9a84c;">MISTRAL_API_KEY=your_key_here</code>
            <br><br>Then restart the app.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="font-family:'DM Mono',monospace;font-size:0.72rem;color:#7a6e5e;
                        text-align:center;margin-top:1rem;">
                Initialising…
            </div>
            """, unsafe_allow_html=True)


# ── Initialisation screen ─────────────────────────────────────────────────────
if st.session_state.initialising and not st.session_state.init_done:
    from rag_engine import initialise

    st.markdown("""
    <div class="artrag-header">
        <div class="artrag-title">Art<span>RAG</span></div>
        <div class="artrag-divider"></div>
        <div class="artrag-subtitle">Initialising knowledge base…</div>
    </div>
    """, unsafe_allow_html=True)

    progress_bar = st.progress(0)
    status_text  = st.empty()
    status_text.markdown(
        '<div style="text-align:center;font-family:\'DM Mono\',monospace;'
        'font-size:0.8rem;color:#7a6e5e;">Loading embedding model…</div>',
        unsafe_allow_html=True,
    )

    def wiki_cb(current, total, topic):
        progress_bar.progress(int(current / total * 100))
        status_text.markdown(
            f'<div style="text-align:center;font-family:\'DM Mono\',monospace;'
            f'font-size:0.8rem;color:#7a6e5e;">'
            f'Fetching Wikipedia: {topic} ({current}/{total})</div>',
            unsafe_allow_html=True,
        )

    def hf_cb(current, total):
        progress_bar.progress(int(current / total * 100))
        status_text.markdown(
            f'<div style="text-align:center;font-family:\'DM Mono\',monospace;'
            f'font-size:0.8rem;color:#7a6e5e;">'
            f'Loading WikiArt: {current:,} / {total:,} artworks…</div>',
            unsafe_allow_html=True,
        )

    try:
        artrag = initialise(
            mistral_api_key     = st.session_state.api_key,
            use_wikiart_hf      = st.session_state.use_wikiart_hf,
            wikiart_max         = st.session_state.wikiart_max,
            wiki_progress_cb    = wiki_cb,
            wikiart_progress_cb = hf_cb,
        )
        st.session_state.artrag       = artrag
        st.session_state.init_done    = True
        st.session_state.initialising = False
        progress_bar.progress(100)
        status_text.markdown(
            '<div style="text-align:center;font-family:\'DM Mono\',monospace;'
            'font-size:0.8rem;color:#4caf7d;">✓ Ready</div>',
            unsafe_allow_html=True,
        )
        time.sleep(0.8)
        st.rerun()
    except Exception as e:
        st.session_state.initialising = False
        st.error(f"Initialisation failed: {e}")
    st.stop()


# ── Main header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="artrag-header">
    <div class="artrag-title">Art<span>RAG</span></div>
    <div class="artrag-divider"></div>
    <div class="artrag-subtitle">Ask anything about art, paintings, and the artists who made them</div>
</div>
""", unsafe_allow_html=True)


# ── Not initialised screen ────────────────────────────────────────────────────
if not st.session_state.init_done:
    st.markdown("""
    <div style="max-width:680px;margin:2rem auto;text-align:center;">
        <div style="font-family:'Crimson Text',serif;font-size:1.2rem;color:#9e8f78;margin-bottom:2rem;">
            Add your Mistral API key to the <code>.env</code> file and restart the app.
        </div>
    </div>
    <div style="max-width:680px;margin:0 auto;">
        <div style="font-family:'DM Mono',monospace;font-size:0.72rem;color:#7a6e5e;
                    letter-spacing:0.1em;text-transform:uppercase;margin-bottom:1rem;text-align:center;">
            Example questions you can ask
        </div>
        <div class="welcome-grid">
            <div class="welcome-card"><div class="welcome-card-icon">🖼️</div>
                <div class="welcome-card-q">Tell me about the Mona Lisa and where it is today</div></div>
            <div class="welcome-card"><div class="welcome-card-icon">🌙</div>
                <div class="welcome-card-q">What makes The Starry Night so emotionally powerful?</div></div>
            <div class="welcome-card"><div class="welcome-card-icon">🎭</div>
                <div class="welcome-card-q">What is Impressionism and who were its key artists?</div></div>
            <div class="welcome-card"><div class="welcome-card-icon">✍️</div>
                <div class="welcome-card-q">Describe Leonardo da Vinci's sfumato technique</div></div>
            <div class="welcome-card"><div class="welcome-card-icon">⚔️</div>
                <div class="welcome-card-q">Why did Picasso paint Guernica in black and white?</div></div>
            <div class="welcome-card"><div class="welcome-card-icon">💎</div>
                <div class="welcome-card-q">Who is depicted in Girl with a Pearl Earring?</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()


# ── Suggested questions (empty chat) ─────────────────────────────────────────
SUGGESTED = [
    "Tell me about the Mona Lisa",
    "What is Impressionism?",
    "Who was Frida Kahlo?",
    "Explain Cubism",
    "What is sfumato?",
    "Tell me about Guernica",
]

if not st.session_state.messages:
    st.markdown("""
    <div style="max-width:860px;margin:0 auto 1.5rem;text-align:center;">
        <div style="font-family:'Crimson Text',serif;font-size:1.1rem;color:#9e8f78;
                    font-style:italic;margin-bottom:1.2rem;">
            The knowledge base is ready. What would you like to explore?
        </div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(len(SUGGESTED))
    for i, q in enumerate(SUGGESTED):
        with cols[i]:
            if st.button(q, key=f"sug_{i}", use_container_width=True):
                st.session_state.pending_query = q
                st.rerun()


# ── Render chat history ───────────────────────────────────────────────────────
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="chat-container">
            <div class="msg-user">
                <div class="bubble">{msg["content"]}</div>
                <div class="msg-avatar avatar-user">👤</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-container">
            <div class="msg-assistant">
                <div class="msg-avatar avatar-bot">🎨</div>
                <div class="bubble">{msg["content"]}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.session_state.show_sources and msg.get("sources"):
            sources_html = "".join(
                f'<div class="source-item">'
                f'<span>{s["doc"]["title"]} — {s["doc"]["artist"]}</span>'
                f'<span class="source-score">{s["score"]:.3f}</span>'
                f'</div>'
                for s in msg["sources"]
            )
            st.markdown(f"""
            <div class="chat-container">
                <div style="padding-left:38px;">
                    <div class="sources-card">
                        <div class="sources-title">📚 Sources retrieved</div>
                        {sources_html}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)


# ── Process query ─────────────────────────────────────────────────────────────
def process_query(query: str):
    st.session_state.messages.append({"role": "user", "content": query})
    st.session_state.query_count += 1
    with st.spinner(""):
        try:
            answer, sources = st.session_state.artrag.answer(query)
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources,
            })
        except Exception as e:
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"⚠️ Error: {e}",
                "sources": [],
            })


# ── Suggestion button handler ─────────────────────────────────────────────────
if st.session_state.pending_query:
    q = st.session_state.pending_query
    st.session_state.pending_query = None
    process_query(q)
    st.rerun()


# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ask about any artwork, artist, or art movement…"):
    process_query(prompt)
    st.rerun()