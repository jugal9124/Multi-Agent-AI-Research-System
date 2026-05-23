import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap');

/* ── Root variables ── */
:root {
    --bg:        #0a0c10;
    --surface:   #111318;
    --border:    #1e2230;
    --accent:    #00e5ff;
    --accent2:   #7c3aed;
    --muted:     #4a5568;
    --text:      #e2e8f0;
    --text-dim:  #718096;
    --success:   #10b981;
    --warning:   #f59e0b;
    --danger:    #ef4444;
}

/* ── Global resets ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
}
[data-testid="stHeader"] { background: transparent !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ── Main container ── */
.main .block-container {
    max-width: 1100px;
    padding: 2.5rem 2rem 4rem;
}

/* ── Hero banner ── */
.hero {
    text-align: center;
    padding: 3.5rem 1rem 2rem;
    position: relative;
}
.hero-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    color: var(--accent);
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif !important;
    font-size: clamp(2.2rem, 5vw, 3.8rem) !important;
    font-weight: 800 !important;
    line-height: 1.1 !important;
    background: linear-gradient(135deg, #ffffff 0%, var(--accent) 60%, var(--accent2) 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    margin: 0 !important;
    padding: 0 !important;
}
.hero-sub {
    margin-top: 0.9rem;
    color: var(--text-dim);
    font-size: 0.85rem;
    letter-spacing: 0.05em;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border), transparent);
    margin: 1.8rem 0;
}

/* ── Pipeline stage cards ── */
.stage-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin: 1.5rem 0 2rem;
}
.stage-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 0.8rem;
    text-align: center;
    transition: border-color 0.3s, box-shadow 0.3s;
    position: relative;
    overflow: hidden;
}
.stage-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: var(--border);
    transition: background 0.3s;
}
.stage-card.active::before  { background: var(--accent); }
.stage-card.done::before    { background: var(--success); }
.stage-card.active {
    border-color: var(--accent);
    box-shadow: 0 0 20px rgba(0,229,255,0.1);
}
.stage-card.done {
    border-color: rgba(16,185,129,0.4);
}
.stage-icon { font-size: 1.5rem; margin-bottom: 0.4rem; }
.stage-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--text);
    letter-spacing: 0.05em;
}
.stage-status {
    font-size: 0.6rem;
    margin-top: 0.3rem;
    color: var(--text-dim);
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.stage-card.active .stage-status { color: var(--accent); }
.stage-card.done .stage-status   { color: var(--success); }

/* ── Input area ── */
.stTextInput > div > div > input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(0,229,255,0.08) !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder { color: var(--muted) !important; }
label[data-testid="stWidgetLabel"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    color: var(--text-dim) !important;
    text-transform: uppercase !important;
}

/* ── Primary button ── */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), #0099cc) !important;
    color: #000 !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    padding: 0.65rem 2rem !important;
    transition: opacity 0.2s, transform 0.15s !important;
    width: 100% !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Result panels ── */
.result-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 1.2rem;
    overflow: hidden;
}
.result-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.9rem 1.2rem;
    border-bottom: 1px solid var(--border);
    background: rgba(255,255,255,0.02);
}
.result-header-icon { font-size: 1.1rem; }
.result-header-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--text);
}
.result-header-badge {
    margin-left: auto;
    background: rgba(0,229,255,0.1);
    border: 1px solid rgba(0,229,255,0.25);
    border-radius: 4px;
    padding: 0.15rem 0.5rem;
    font-size: 0.6rem;
    letter-spacing: 0.1em;
    color: var(--accent);
    text-transform: uppercase;
}
.result-body {
    padding: 1.2rem;
    font-size: 0.82rem;
    line-height: 1.75;
    color: var(--text);
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 420px;
    overflow-y: auto;
}
.result-body::-webkit-scrollbar { width: 4px; }
.result-body::-webkit-scrollbar-track { background: var(--bg); }
.result-body::-webkit-scrollbar-thumb {
    background: var(--border);
    border-radius: 2px;
}

/* ── Report panel special styling ── */
.result-panel.report { border-color: rgba(124,58,237,0.4); }
.result-panel.report .result-header { border-bottom-color: rgba(124,58,237,0.3); }
.result-panel.report .result-header-badge {
    background: rgba(124,58,237,0.15);
    border-color: rgba(124,58,237,0.35);
    color: #a78bfa;
}

/* ── Critic panel special styling ── */
.result-panel.critic { border-color: rgba(245,158,11,0.35); }
.result-panel.critic .result-header-badge {
    background: rgba(245,158,11,0.12);
    border-color: rgba(245,158,11,0.3);
    color: var(--warning);
}

/* ── Metric row ── */
.metric-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin: 1.5rem 0;
}
.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    text-align: center;
}
.metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    color: var(--accent);
    line-height: 1;
}
.metric-label {
    font-size: 0.65rem;
    color: var(--text-dim);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-top: 0.35rem;
}

/* ── Progress bar override ── */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, var(--accent), var(--accent2)) !important;
    border-radius: 99px !important;
}
.stProgress > div > div > div {
    background: var(--border) !important;
    border-radius: 99px !important;
}

/* ── Spinner text ── */
.stSpinner > div { color: var(--accent) !important; }

/* ── Expander ── */
.streamlit-expanderHeader {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
    color: var(--text-dim) !important;
}

/* ── Alert boxes ── */
.stAlert {
    background: rgba(16,185,129,0.08) !important;
    border: 1px solid rgba(16,185,129,0.25) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
}

/* ── Toast-style status ── */
.status-bar {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.65rem 1rem;
    border-radius: 8px;
    font-size: 0.78rem;
    letter-spacing: 0.05em;
    margin-bottom: 1rem;
}
.status-bar.running {
    background: rgba(0,229,255,0.07);
    border: 1px solid rgba(0,229,255,0.2);
    color: var(--accent);
}
.status-bar.done {
    background: rgba(16,185,129,0.07);
    border: 1px solid rgba(16,185,129,0.2);
    color: var(--success);
}

/* ── Pulse dot ── */
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.3} }
.dot { width:7px;height:7px;border-radius:50%;background:currentColor;animation:pulse 1.2s infinite; }
</style>
""", unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────────────────────────

STAGES = [
    ("🔍", "Search",  "Web intelligence"),
    ("📖", "Reader",  "Deep scraping"),
    ("✍️",  "Writer",  "Report drafting"),
    ("🧠", "Critic",  "Quality review"),
]

def render_stage_cards(active: int = -1, done_up_to: int = -1):
    cols = st.columns(4)
    for i, (icon, title, subtitle) in enumerate(STAGES):
        if i <= done_up_to:
            css = "done";   status = "✓ complete"
        elif i == active:
            css = "active"; status = "● running…"
        else:
            css = "";        status = subtitle
        cols[i].markdown(f"""
        <div class="stage-card {css}">
            <div class="stage-icon">{icon}</div>
            <div class="stage-title">{title}</div>
            <div class="stage-status">{status}</div>
        </div>""", unsafe_allow_html=True)

def result_panel(icon, title, badge, content, extra_class=""):
    st.markdown(f"""
    <div class="result-panel {extra_class}">
        <div class="result-header">
            <span class="result-header-icon">{icon}</span>
            <span class="result-header-title">{title}</span>
            <span class="result-header-badge">{badge}</span>
        </div>
        <div class="result-body">{content}</div>
    </div>""", unsafe_allow_html=True)

def word_count(text: str) -> int:
    return len(text.split())


# ── App state ─────────────────────────────────────────────────────────────────
if "results"  not in st.session_state: st.session_state.results  = None
if "topic"    not in st.session_state: st.session_state.topic    = ""
if "running"  not in st.session_state: st.session_state.running  = False
if "elapsed"  not in st.session_state: st.session_state.elapsed  = 0.0


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-label">// multi-agent research system</div>
    <h1>Research Intelligence</h1>
    <div class="hero-sub">Search → Scrape → Write → Review — fully automated</div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Input row ─────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1], gap="small")

with col_input:
    topic = st.text_input(
        "RESEARCH TOPIC",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        key="topic_input",
        label_visibility="visible",
    )

with col_btn:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    run_clicked = st.button("▶  Run", key="run_btn", disabled=st.session_state.running)


# ── Pipeline stage overview ───────────────────────────────────────────────────
stage_placeholder = st.empty()
with stage_placeholder.container():
    if st.session_state.results:
        render_stage_cards(done_up_to=3)
    else:
        render_stage_cards()


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_clicked and topic.strip():
    st.session_state.running = True
    st.session_state.results = None

    progress_bar = st.progress(0, text="Initialising pipeline…")
    status_area  = st.empty()
    t0 = time.time()

    # Step callbacks with live UI updates
    def update_stage(i, label, pct):
        with stage_placeholder.container():
            render_stage_cards(active=i, done_up_to=i-1)
        progress_bar.progress(pct, text=f"Step {i+1}/4 — {label}")
        status_area.markdown(f"""
        <div class="status-bar running">
            <span class="dot"></span>
            {label}
        </div>""", unsafe_allow_html=True)

    # We monkey-patch run_research_pipeline to intercept each stage via a
    # custom wrapper so the UI can update mid-run without touching pipeline.py.
    from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

    state: dict = {}

    # Stage 1 – Search
    update_stage(0, "Search agent gathering intelligence…", 5)
    search_agent = build_search_agent()
    search_results = search_agent.invoke({
        "messages": [("user", f"find recent, reliable and detailed information about: {topic}")]
    })
    state["search_results"] = search_results["messages"][-1].content

    # Stage 2 – Reader
    update_stage(1, "Reader agent scraping top resources…", 30)
    reader_agent = build_reader_agent()
    reader_results = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about {topic},"
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search results:\n{state['search_results'][:800]}")]
    })
    state["scraped_content"] = reader_results["messages"][-1].content

    # Stage 3 – Writer
    update_stage(2, "Writer drafting the research report…", 60)
    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )
    state["report"] = writer_chain.invoke({"topic": topic, "research": research_combined})

    # Stage 4 – Critic
    update_stage(3, "Critic reviewing and scoring the report…", 85)
    state["feedback"] = critic_chain.invoke({"report": state["report"]})

    # Done
    st.session_state.elapsed = round(time.time() - t0, 1)
    st.session_state.results = state
    st.session_state.running = False

    progress_bar.progress(100, text="Pipeline complete ✓")
    status_area.markdown(f"""
    <div class="status-bar done">
        <span>✓</span>
        Completed in {st.session_state.elapsed}s
    </div>""", unsafe_allow_html=True)

    with stage_placeholder.container():
        render_stage_cards(done_up_to=3)

elif run_clicked and not topic.strip():
    st.warning("Please enter a research topic before running.")


# ── Results ───────────────────────────────────────────────────────────────────
if st.session_state.results:
    res = st.session_state.results

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

    # Metrics
    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-card">
            <div class="metric-value">{word_count(res.get('report',''))}</div>
            <div class="metric-label">Report words</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{word_count(res.get('search_results',''))}</div>
            <div class="metric-label">Search tokens</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{st.session_state.elapsed}s</div>
            <div class="metric-label">Total runtime</div>
        </div>
    </div>""", unsafe_allow_html=True)

    # Report (primary, full-width)
    result_panel(
        "✍️", "Research Report", "Final Output",
        res.get("report", "—"),
        extra_class="report"
    )

    # Search + Scraped side by side
    c1, c2 = st.columns(2)
    with c1:
        result_panel("🔍", "Search Results", "Step 1",
                    res.get("search_results", "—"))
    with c2:
        result_panel("📖", "Scraped Content", "Step 2",
                    res.get("scraped_content", "—"))

    # Critic feedback
    result_panel(
        "🧠", "Critic Feedback", "Quality Review",
        res.get("feedback", "—"),
        extra_class="critic"
    )

    # Download button
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    full_output = (
        f"TOPIC: {st.session_state.topic_input}\n"
        f"{'='*60}\n\n"
        f"REPORT\n{'-'*40}\n{res.get('report','')}\n\n"
        f"CRITIC FEEDBACK\n{'-'*40}\n{res.get('feedback','')}\n\n"
        f"SEARCH RESULTS\n{'-'*40}\n{res.get('search_results','')}\n\n"
        f"SCRAPED CONTENT\n{'-'*40}\n{res.get('scraped_content','')}\n"
    )
    st.download_button(
        label="⬇  Download full report (.txt)",
        data=full_output,
        file_name=f"research_{int(time.time())}.txt",
        mime="text/plain",
    )