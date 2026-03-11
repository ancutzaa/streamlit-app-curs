"""
app.py — Main entry point for the Streamlit multi-page application.
Handles auth gating and the home/landing page.
"""

import streamlit as st
from styles import inject_css, page_header, info_card
from auth import is_authenticated, show_auth_page, logout
from database import init_db

# ─── Page config (must be first Streamlit call) ─────────────────────────────
st.set_page_config(
    page_title="Procesarea Avansată a Datelor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
init_db()

# ─── Not authenticated → show login / register ─────────────────────────────
if not is_authenticated():
    st.markdown(
        """
        <div style="text-align:center; margin: 2rem 0 1rem 0;">
            <span style="font-size:3rem;">📊</span>
            <h1 style="background: linear-gradient(135deg, #667eea, #764ba2);
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                        font-size: 2.2rem; margin: 0.5rem 0;">
                Procesarea Avansată a Datelor
            </h1>
            <p style="color: #9ca3af; font-size: 1.1rem;">
                Pachete Python pentru procesarea avansată a datelor
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    show_auth_page()
    st.stop()

# ─── Authenticated → sidebar + home ────────────────────────────────────────
with st.sidebar:
    st.markdown(
        f"""
        <div style="text-align:center; padding: 1rem 0;">
            <div style="width:56px; height:56px; border-radius:50%;
                        background: linear-gradient(135deg, #667eea, #764ba2);
                        display:flex; align-items:center; justify-content:center;
                        margin: 0 auto 0.5rem auto; font-size:1.5rem; color:white;">
                👤
            </div>
            <p style="color:#e2e8f0; font-weight:600; margin:0;">
                {st.session_state.get('username', 'User')}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🚪 Deconectare", width="stretch"):
        logout()

    st.divider()
    st.caption("📂 Navighează prin paginile din meniul de mai sus.")

# ─── Home content ───────────────────────────────────────────────────────────
page_header(
    "🏠  Bine ai venit!",
    "Explorează pipeline-ul de procesare a datelor — de la valori lipsă la scalare.",
)

st.markdown("### 📋 Fluxul de procesare (Pipeline)")

cols = st.columns(4)

cards = [
    ("1️⃣", "Valori Lipsă", "Identificare, eliminare, imputare, interpolare, modele predictive (KNN)."),
    ("2️⃣", "Codificare", "Label Encoding, One-Hot Encoding, Target Encoding pentru date categoriale."),
    ("3️⃣", "Valori Extreme", "Detecție prin IQR & Z-Score, Winsorization, transformări logaritmice."),
    ("4️⃣", "Scalare", "Min-Max, Standard, Robust Scaling — pregătire finală pentru ML."),
]

for col, (icon, title, desc) in zip(cols, cards):
    with col:
        info_card(f"{icon} {title}", f"<p>{desc}</p>")

st.divider()

info_card(
    "ℹ️ Despre această aplicație",
    """
    <p>Această aplicație interactivă acoperă conceptele din cursul
    <strong>Pachete Python pentru Procesarea Avansată a Datelor</strong>
    </p>
    <p>Navighează folosind meniul din stânga pentru a explora fiecare etapă
    a pipeline-ului de procesare.</p>
    """,
)
