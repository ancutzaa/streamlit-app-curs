"""
Page 4 — Scalarea (Feature Scaling)
Covers: Min-Max Scaling, Standard Scaling, Robust Scaling.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import numpy as np

from auth import require_auth
from styles import inject_css, page_header, info_card

inject_css()
require_auth()

# ─── Sample data ────────────────────────────────────────────────────────────

@st.cache_data
def create_sample_data():
    np.random.seed(42)
    n = 50
    df = pd.DataFrame({
        "Vârstă": np.random.randint(18, 70, n).astype(float),
        "Salariu": np.random.randint(1500, 25000, n).astype(float),
        "Experiență_ani": np.random.randint(0, 40, n).astype(float),
        "Scor_evaluare": np.random.uniform(1, 100, n).round(2),
    })
    return df


df_original = create_sample_data()

# ─── Header ─────────────────────────────────────────────────────────────────

page_header(
    "⚖️ Scalarea Datelor",
    "Normalizarea și standardizarea feature-urilor pentru pregătirea datelor de ML.",
)

info_card(
    "De ce este importantă scalarea?",
    """
    <p>Algoritmii bazați pe <strong>distanțe</strong> (KNN, SVM, rețele neuronale)
    sunt afectați atunci când feature-urile au scale foarte diferite.
    De exemplu, Salariul (1500–25000) domină față de Vârstă (18–70).</p>
    """,
)

st.markdown("**Date originale (observe diferențele de scală):**")
st.dataframe(df_original.describe().round(2), width="stretch")

st.divider()

# ─── Scaling methods ───────────────────────────────────────────────────────

st.markdown("### Alege metoda de scalare")

cols_to_scale = st.multiselect(
    "Coloane de scalat:",
    df_original.columns.tolist(),
    default=df_original.columns.tolist(),
)

if not cols_to_scale:
    st.warning("Selectează cel puțin o coloană.")
    st.stop()

tab1, tab2, tab3 = st.tabs([
    "📏 Min-Max Scaling",
    "📊 Standard Scaling",
    "🛡️ Robust Scaling",
])

from sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler

# ─── Min-Max ────────────────────────────────────────────────────────────────

with tab1:
    st.markdown("#### Min-Max Scaling (Normalizare)")
    st.markdown("Transformă valorile în intervalul **[0, 1]**:")
    st.latex(r"X_{scaled} = \frac{X - X_{min}}{X_{max} - X_{min}}")

    scaler = MinMaxScaler()
    df_minmax = df_original.copy()
    df_minmax[cols_to_scale] = scaler.fit_transform(df_original[cols_to_scale])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Statistici originale**")
        st.dataframe(df_original[cols_to_scale].describe().round(2), width="stretch")
    with col2:
        st.markdown("**Statistici după Min-Max**")
        st.dataframe(df_minmax[cols_to_scale].describe().round(2), width="stretch")

    st.markdown("**Vizualizare comparativă:**")
    chart_data = pd.DataFrame({
        f"{c} (original)": df_original[c].values for c in cols_to_scale
    } | {
        f"{c} (scalat)": df_minmax[c].values for c in cols_to_scale
    })
    st.line_chart(chart_data[[f"{c} (scalat)" for c in cols_to_scale]], height=300)

    st.code(
        "from sklearn.preprocessing import MinMaxScaler\n"
        "scaler = MinMaxScaler()\n"
        "df[cols] = scaler.fit_transform(df[cols])",
        language="python",
    )

# ─── Standard Scaling ──────────────────────────────────────────────────────

with tab2:
    st.markdown("#### Standard Scaling (Standardizare)")
    st.markdown("Transformă datele să aibă **μ = 0** și **σ = 1**:")
    st.latex(r"X_{scaled} = \frac{X - \mu}{\sigma}")

    scaler_std = StandardScaler()
    df_standard = df_original.copy()
    df_standard[cols_to_scale] = scaler_std.fit_transform(df_original[cols_to_scale])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Statistici originale**")
        st.dataframe(df_original[cols_to_scale].describe().round(2), width="stretch")
    with col2:
        st.markdown("**Statistici după Standard Scaling**")
        st.dataframe(df_standard[cols_to_scale].describe().round(2), width="stretch")

    st.markdown("**Vizualizare comparativă:**")
    st.line_chart(df_standard[cols_to_scale], height=300)

    st.code(
        "from sklearn.preprocessing import StandardScaler\n"
        "scaler = StandardScaler()\n"
        "df[cols] = scaler.fit_transform(df[cols])",
        language="python",
    )

# ─── Robust Scaling ────────────────────────────────────────────────────────

with tab3:
    st.markdown("#### Robust Scaling")
    st.markdown("Folosește **mediana** și **IQR** — rezistent la outlieri:")
    st.latex(r"X_{scaled} = \frac{X - \text{median}}{IQR}")

    scaler_rob = RobustScaler()
    df_robust = df_original.copy()
    df_robust[cols_to_scale] = scaler_rob.fit_transform(df_original[cols_to_scale])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Statistici originale**")
        st.dataframe(df_original[cols_to_scale].describe().round(2), width="stretch")
    with col2:
        st.markdown("**Statistici după Robust Scaling**")
        st.dataframe(df_robust[cols_to_scale].describe().round(2), width="stretch")

    st.markdown("**Vizualizare comparativă:**")
    st.line_chart(df_robust[cols_to_scale], height=300)

    st.code(
        "from sklearn.preprocessing import RobustScaler\n"
        "scaler = RobustScaler()\n"
        "df[cols] = scaler.fit_transform(df[cols])",
        language="python",
    )

# ─── Summary ────────────────────────────────────────────────────────────────

st.divider()
info_card(
    "📌 Când să folosești fiecare metodă?",
    """
    <ul>
        <li><strong>Min-Max</strong> — când ai nevoie de valori în [0, 1], de ex. rețele neuronale</li>
        <li><strong>Standard</strong> — când presupui distribuție normală (regresie, SVM)</li>
        <li><strong>Robust</strong> — când datele conțin outlieri semnificativi</li>
    </ul>
    """,
)
