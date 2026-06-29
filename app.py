import streamlit as st

# FIRST Streamlit command
st.set_page_config(
    page_title="AI Research Studio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

from login import show_login

# Login Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    show_login()
    st.stop()

# Existing imports — unchanged
import time
from graph import app
from utils.pdf_generator import create_pdf

# ─────────────────────────────────────────
# THEME STATE
# ─────────────────────────────────────────
if "dark" not in st.session_state:
    st.session_state.dark = True


# ─────────────────────────────────────────
# LOAD STYLESHEET
# ─────────────────────────────────────────
with open("assets/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ─────────────────────────────────────────
# LIGHT MODE OVERRIDE (injected on top)
# ─────────────────────────────────────────
def apply_theme():
    if not st.session_state.dark:
        st.markdown(
            """
            <style>
            .stApp {
                background: linear-gradient(135deg, #f0f4ff 0%, #f8fafc 100%) !important;
            }
            .glass {
                background: rgba(255,255,255,0.95) !important;
                border-color: rgba(59,130,246,0.15) !important;
                box-shadow: 0 4px 24px rgba(59,130,246,0.08) !important;
            }
            .hero-banner {
                background: linear-gradient(135deg, rgba(59,130,246,0.08), rgba(139,92,246,0.08)) !important;
            }
            .hero-title {
                background: linear-gradient(90deg, #2563eb, #7c3aed) !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
            }
            .agent-card {
                background: linear-gradient(135deg, rgba(240,244,255,0.95), rgba(255,255,255,0.95)) !important;
                color: #1e293b !important;
                border-left-color: #2563eb !important;
            }
            .report-box {
                background: #f8fafc !important;
                color: #1e293b !important;
                border-color: rgba(59,130,246,0.15) !important;
            }
            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #f0f4ff, #f8fafc) !important;
                border-right: 1px solid rgba(59,130,246,0.15) !important;
            }
            [data-testid="stSidebar"] * { color: #1e293b !important; }
            .stTextInput > div > div > input {
                background: white !important;
                color: #1e293b !important;
            }
            h1, h2, h3, h4, p, span, label { color: #1e293b !important; }
            </style>
            """,
            unsafe_allow_html=True,
        )


apply_theme()


# ─────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────
with st.sidebar:

    st.markdown(
        """
        <div style="padding:10px 0 20px 0; text-align:center;">
            <span style="font-size:2rem;">🤖</span>
            <div style="font-size:1.1rem; font-weight:700; color:#60a5fa; margin-top:6px;">
                Research Studio
            </div>
            <div style="font-size:0.75rem; color:#475569; margin-top:2px;">
                Multi-Agent AI System
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # Theme toggle
    st.markdown(
        "<div style='font-size:0.8rem; color:#64748b; text-transform:uppercase; letter-spacing:0.05em; margin-bottom:6px;'>⚙️ Appearance</div>",
        unsafe_allow_html=True,
    )
    st.toggle("Dark Mode", key="dark")

    st.divider()

    # Agent status
    st.markdown(
        "<div style='font-size:0.8rem; color:#64748b; text-transform:uppercase; letter-spacing:0.05em; margin-bottom:10px;'>🤖 Active Agents</div>",
        unsafe_allow_html=True,
    )

    agents_info = [
        ("👑", "Supervisor", "Orchestrates workflow"),
        ("🔎", "Researcher", "Gathers sources"),
        ("🧠", "Critic", "Validates facts"),
        ("✍️", "Writer", "Drafts report"),
    ]

    for icon, name, role in agents_info:
        st.markdown(
            f"""
            <div class="agent-pill">
                <div class="agent-dot"></div>
                <div>
                    <div style="font-weight:600;">{icon} {name}</div>
                    <div style="font-size:0.75rem; color:#64748b;">{role}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # Logout
    if st.button("🚪 Sign Out", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

    st.markdown(
        "<div style='text-align:center; color:#334155; font-size:0.72rem; margin-top:16px;'>Powered by LangGraph + OpenAI</div>",
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────
with open("assets/animations.html", encoding="utf-8") as f:
    st.markdown(f.read(), unsafe_allow_html=True)


# ─────────────────────────────────────────
# INPUT AREA
# ─────────────────────────────────────────
st.markdown(
    """
    <div class="section-header">
        <h3>Research Topic</h3>
        <div class="section-line"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container():
    col1, col2 = st.columns([4, 1], gap="medium")

    with col1:
        topic = st.text_input(
            "Research Topic",
            placeholder="e.g.  AI adoption in Indian insurance sector 2026",
            label_visibility="collapsed",
        )

    with col2:
        st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
        generate = st.button("🚀  Generate Report", use_container_width=True)


# ─────────────────────────────────────────
# SUGGESTED TOPICS
# ─────────────────────────────────────────
st.markdown(
    """
    <div class="section-header" style="margin-top:28px;">
        <h3>💡 Suggested Topics</h3>
        <div class="section-line"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

suggested_topics = [
    "AI adoption in Indian healthcare 2026",
    "Future of renewable energy",
    "Cybersecurity trends 2026",
    "AI impact on education",
]

chip_cols = st.columns(4, gap="small")

for i, t in enumerate(suggested_topics):
    with chip_cols[i]:
        st.markdown('<div class="suggestion-chip">', unsafe_allow_html=True)
        if st.button(t, key=f"chip_{i}", use_container_width=True):
            topic = t
        st.markdown("</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────
# RUN GRAPH
# ─────────────────────────────────────────
if generate and topic:

    st.markdown("<br>", unsafe_allow_html=True)

    # Progress section
    progress_container = st.container()
    with progress_container:
        st.markdown(
            """
            <div class="section-header">
                <h3>⚡ Agent Pipeline</h3>
                <div class="section-line"></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        progress = st.progress(0)
        status = st.empty()

    pipeline_steps = [
        ("👑", "Supervisor", "Planning research workflow..."),
        ("🔎", "Researcher", "Collecting sources & data..."),
        ("🧠", "Critic", "Validating facts & accuracy..."),
        ("✍️", "Writer", "Drafting the final report..."),
        ("📄", "PDF Engine", "Rendering your document..."),
    ]

    for i, (icon, agent, action) in enumerate(pipeline_steps):
        pct = int((i + 1) / len(pipeline_steps) * 100)
        status.markdown(
            f"""
            <div class="agent-card">
                <span style="font-size:1.3rem;">{icon}</span>
                <strong style="color:#60a5fa; margin-left:8px;">{agent}</strong>
                <span style="color:#94a3b8; margin-left:6px;">— {action}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        progress.progress(pct)
        time.sleep(0.5)

    # Invoke the graph — logic unchanged
    state = {
        "topic": topic,
        "research_notes": "",
        "critique": "",
        "final_report": "",
        "next_agent": "researcher",
    }

    with st.spinner("Agents collaborating on your report…"):
        result = app.invoke(state)

    report = result["final_report"]

    # ─────── REPORT OUTPUT ───────
    st.markdown("<br>", unsafe_allow_html=True)

    st.success("✅  Report generated successfully!")

    st.markdown(
        """
        <div class="section-header">
            <h3>📑 Final Report</h3>
            <div class="section-line"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="report-box">{report}</div>',
        unsafe_allow_html=True,
    )

    # ─────── PDF DOWNLOAD ───────
    pdf_path = "reports/AI_Report.pdf"
    create_pdf(report, pdf_path)

    st.markdown("<br>", unsafe_allow_html=True)

    with open(pdf_path, "rb") as f:
        st.download_button(
            label="⬇️  Download PDF Report",
            data=f,
            file_name="AI_Research_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

elif generate:
    st.warning("⚠️  Please enter a research topic before generating.")
