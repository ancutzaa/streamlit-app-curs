"""
Page 3 — Tratarea Valorilor Extreme (Outliers)
Covers: IQR method, Z-Score, Winsorization, Log transform.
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
    n = 100
    normal = np.random.normal(50, 10, n)
    # Inject outliers
    outliers = np.array([120, 130, -20, 150, -30, 140, 160])
    data = np.concatenate([normal, outliers])
    np.random.shuffle(data)
    df = pd.DataFrame({
        "Valoare": data.round(2),
        "Categorie": np.random.choice(["A", "B", "C"], len(data)),
    })
    return df


df_original = create_sample_data()

# ─── Header ─────────────────────────────────────────────────────────────────

page_header(
    "📈 Tratarea Valorilor Extreme (Outliers)",
    "Detectarea și tratarea outlierilor care pot distorsiona modelele de ML.",
)

info_card(
    "De ce sunt problematice valorile extreme?",
    """
    <ul>
        <li>Distorsionează <strong>media</strong> și <strong>abaterea standard</strong></li>
        <li>Influențează semnificativ <strong>coeficienții de regresie</strong></li>
        <li>Afectează algoritmii sensibili: regresie liniară, KNN, rețele neuronale</li>
    </ul>
    """,
)

st.divider()

# ─── Method selector ───────────────────────────────────────────────────────

st.markdown("### Alege metoda de detecție / tratare")
col_name = "Valoare"

tab1, tab2, tab3, tab4 = st.tabs([
    "📦 IQR",
    "📐 Z-Score",
    "✂️ Winsorization",
    "📉 Transformare Log",
])

# ─── IQR Method ─────────────────────────────────────────────────────────────

with tab1:
    st.markdown("#### Metoda IQR (Interquartile Range)")
    st.markdown("Outliers = valori în afara intervalului **[Q1 − 1.5×IQR, Q3 + 1.5×IQR]**.")

    multiplier = st.slider("Multiplicator IQR:", 1.0, 3.0, 1.5, 0.1, key="iqr_mult")

    q1 = df_original[col_name].quantile(0.25)
    q3 = df_original[col_name].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - multiplier * iqr
    upper = q3 + multiplier * iqr

    mask = (df_original[col_name] >= lower) & (df_original[col_name] <= upper)
    df_iqr = df_original[mask].copy()
    outliers_iqr = df_original[~mask]

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Q1", f"{q1:.2f}")
    m2.metric("Q3", f"{q3:.2f}")
    m3.metric("IQR", f"{iqr:.2f}")
    m4.metric("Outlieri detectați", len(outliers_iqr))

    st.markdown(f"**Limite:** [{lower:.2f}, {upper:.2f}]")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Boxplot original**")
        st.bar_chart(df_original[col_name].value_counts().sort_index(), height=250)
    with col_b:
        st.markdown("**După eliminare outlieri**")
        st.bar_chart(df_iqr[col_name].value_counts().sort_index(), height=250)

    st.code(
        f"Q1 = df['{col_name}'].quantile(0.25)\n"
        f"Q3 = df['{col_name}'].quantile(0.75)\n"
        "IQR = Q3 - Q1\n"
        f"lower = Q1 - {multiplier} * IQR\n"
        f"upper = Q3 + {multiplier} * IQR\n"
        f"df_clean = df[(df['{col_name}'] >= lower) & (df['{col_name}'] <= upper)]",
        language="python",
    )

# ─── Z-Score ────────────────────────────────────────────────────────────────

with tab2:
    st.markdown("#### Metoda Z-Score")
    st.markdown("Z-Score = (x − μ) / σ. Valorile cu |Z| > prag sunt considerate outlieri.")

    threshold = st.slider("Prag Z-Score:", 1.0, 4.0, 3.0, 0.1, key="zscore_thresh")

    from scipy import stats
    z_scores = np.abs(stats.zscore(df_original[col_name]))
    mask_z = z_scores < threshold
    df_zscore = df_original[mask_z].copy()

    m1, m2, m3 = st.columns(3)
    m1.metric("Media (μ)", f"{df_original[col_name].mean():.2f}")
    m2.metric("Std (σ)", f"{df_original[col_name].std():.2f}")
    m3.metric("Outlieri detectați", int((~mask_z).sum()))

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Distribuție originală**")
        st.bar_chart(df_original[col_name].value_counts().sort_index(), height=250)
    with col_b:
        st.markdown("**După eliminare (Z-Score)**")
        st.bar_chart(df_zscore[col_name].value_counts().sort_index(), height=250)

    st.code(
        "from scipy import stats\n"
        f"z_scores = np.abs(stats.zscore(df['{col_name}']))\n"
        f"df_clean = df[z_scores < {threshold}]",
        language="python",
    )

# ─── Winsorization ──────────────────────────────────────────────────────────

with tab3:
    st.markdown("#### Winsorization")
    st.markdown("Trunchiază valorile extreme la percentilele specificate (nu le elimină, le *limitează*).")

    lower_pct = st.slider("Percentila inferioară (%):", 0, 20, 5, key="wins_low")
    upper_pct = st.slider("Percentila superioară (%):", 80, 100, 95, key="wins_high")

    from scipy.stats.mstats import winsorize
    lower_limit = lower_pct / 100
    upper_limit = (100 - upper_pct) / 100
    winsorized = winsorize(df_original[col_name], limits=[lower_limit, upper_limit])
    df_wins = df_original.copy()
    df_wins[col_name] = winsorized

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Înainte**")
        st.line_chart(df_original[col_name].reset_index(drop=True), height=250)
    with col_b:
        st.markdown("**După Winsorization**")
        st.line_chart(df_wins[col_name].reset_index(drop=True), height=250)

    m1, m2 = st.columns(2)
    m1.metric("Min → Max (înainte)", f"{df_original[col_name].min():.1f}  →  {df_original[col_name].max():.1f}")
    m2.metric("Min → Max (după)", f"{df_wins[col_name].min():.1f}  →  {df_wins[col_name].max():.1f}")

    st.code(
        "from scipy.stats.mstats import winsorize\n"
        f"df['{col_name}'] = winsorize(df['{col_name}'], limits=[{lower_limit}, {upper_limit}])",
        language="python",
    )

# ─── Log Transform ──────────────────────────────────────────────────────────

with tab4:
    st.markdown("#### Transformare Logaritmică")
    st.markdown("Reduce impactul valorilor extreme prin comprimare. Se folosește `np.log1p(x)` = ln(1+x).")

    df_log = df_original.copy()
    # Shift values so all positive before log
    shift = 0
    if df_log[col_name].min() <= 0:
        shift = abs(df_log[col_name].min()) + 1
        st.info(f"Valorile au fost deplasate cu +{shift:.1f} pentru a permite transformarea log.")
    df_log[f"{col_name}_log"] = np.log1p(df_log[col_name] + shift)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Distribuție originală**")
        st.bar_chart(df_original[col_name].value_counts().sort_index(), height=250)
    with col_b:
        st.markdown("**După transformare log**")
        st.bar_chart(df_log[f"{col_name}_log"].value_counts().sort_index(), height=250)

    st.code(
        f"df['{col_name}_log'] = np.log1p(df['{col_name}'])\n"
        "# np.log1p(x) = ln(1 + x) — evită log(0)",
        language="python",
    )
