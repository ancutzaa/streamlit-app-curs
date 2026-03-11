"""
Shared CSS styles for the Streamlit application.
Call inject_css() at the top of every page.
"""

import streamlit as st

CUSTOM_CSS = """
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Global ── */
html, body, .stMarkdown, .stText, .stDataFrame, .stMetric {
    font-family: 'Inter', sans-serif;
}

/* ── Gradient page header ── */
.page-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem 2.5rem;
    border-radius: 16px;
    margin-bottom: 2rem;
    color: white;
}
.page-header h1 {
    margin: 0;
    font-size: 2rem;
    font-weight: 700;
}
.page-header p {
    margin: 0.5rem 0 0 0;
    opacity: 0.9;
    font-size: 1.05rem;
}

/* ── Info cards ── */
.info-card {
    background: linear-gradient(135deg, #1e1e2f 0%, #2d2d44 100%);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.info-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
}
.info-card h3 {
    color: #a78bfa;
    margin-top: 0;
    font-size: 1.15rem;
}
.info-card p, .info-card li {
    color: #d1d5db;
    line-height: 1.65;
}

/* ── Metric cards row ── */
.metric-row {
    display: flex;
    gap: 1rem;
    margin: 1rem 0;
}
.metric-card {
    flex: 1;
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    border: 1px solid rgba(102, 126, 234, 0.25);
    border-radius: 12px;
    padding: 1.25rem;
    text-align: center;
}
.metric-card .value {
    font-size: 1.8rem;
    font-weight: 700;
    color: #667eea;
}
.metric-card .label {
    font-size: 0.85rem;
    color: #9ca3af;
    margin-top: 0.25rem;
}

/* ── Sidebar styling ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
}
section[data-testid="stSidebar"] .stMarkdown {
    color: #e2e8f0;
}

/* ── Auth forms ── */
.auth-container {
    max-width: 420px;
    margin: 2rem auto;
    background: linear-gradient(135deg, #1e1e2f 0%, #2d2d44 100%);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 2.5rem;
}
.auth-container h2 {
    text-align: center;
    color: #a78bfa;
    margin-bottom: 1.5rem;
}

/* ── Code blocks ── */
.stCodeBlock {
    border-radius: 10px !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px 8px 0 0;
    padding: 10px 24px;
    font-weight: 600;
}

/* ── Buttons ── */
.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.2s ease;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}
</style>
"""


def inject_css():
    """Inject the shared CSS into the current page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def page_header(title: str, subtitle: str = ""):
    """Render a gradient page header."""
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(
        f'<div class="page-header"><h1>{title}</h1>{sub}</div>',
        unsafe_allow_html=True,
    )


def info_card(title: str, body: str):
    """Render a styled info card (body can contain HTML)."""
    st.markdown(
        f'<div class="info-card"><h3>{title}</h3>{body}</div>',
        unsafe_allow_html=True,
    )
