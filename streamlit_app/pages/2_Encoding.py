"""
Page 2 — Codificarea Valorilor Non-Numerice (Encoding)
Covers: Label Encoding, One-Hot Encoding, Target Encoding.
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
    n = 20
    df = pd.DataFrame({
        "Oraș": np.random.choice(["București", "Cluj", "Iași", "Timișoara", "Constanța"], n),
        "Nivel_Studii": np.random.choice(["Liceu", "Licență", "Master", "Doctorat"], n),
        "Departament": np.random.choice(["IT", "HR", "Vânzări", "Marketing", "Finanțe"], n),
        "Salariu": np.random.randint(3000, 15000, n),
    })
    return df


df_original = create_sample_data()

# ─── Header ─────────────────────────────────────────────────────────────────

page_header(
    "🏷️ Codificarea Valorilor Non-Numerice",
    "Transformarea datelor categoriale în format numeric pentru algoritmii de ML.",
)

info_card(
    "De ce este necesară codificarea?",
    """
    <p>Algoritmii de învățare automată (regresie logistică, KNN, SVM, rețele neuronale)
    nu pot procesa <strong>șiruri de caractere</strong>. Datele categoriale trebuie
    convertite în valori numerice înainte de antrenare.</p>
    """,
)

st.markdown("**Date originale:**")
st.dataframe(df_original, width="stretch")

st.divider()

# ─── Encoding method selector ──────────────────────────────────────────────

st.markdown("### Alege metoda de codificare")

cat_cols = df_original.select_dtypes(include=["object"]).columns.tolist()
selected_col = st.selectbox("Coloana categorială:", cat_cols)

tab1, tab2, tab3 = st.tabs([
    "🔢 Label Encoding",
    "📊 One-Hot Encoding",
    "🎯 Target Encoding",
])

# ─── Label Encoding ────────────────────────────────────────────────────────

with tab1:
    st.markdown("#### Label Encoding")
    st.markdown("Atribuie un număr unic fiecărei categorii. **Potrivit pentru categorii ordinale** (ex: Liceu < Licență < Master).")

    from sklearn.preprocessing import LabelEncoder
    le = LabelEncoder()
    df_label = df_original.copy()
    df_label[f"{selected_col}_encoded"] = le.fit_transform(df_label[selected_col])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Mapping:**")
        mapping = pd.DataFrame({
            "Categorie": le.classes_,
            "Cod": range(len(le.classes_)),
        })
        st.dataframe(mapping, width="stretch", hide_index=True)

    with col2:
        st.markdown("**Rezultat:**")
        st.dataframe(
            df_label[[selected_col, f"{selected_col}_encoded"]].drop_duplicates().sort_values(f"{selected_col}_encoded"),
            width="stretch",
            hide_index=True,
        )

    st.code(
        "from sklearn.preprocessing import LabelEncoder\n"
        "le = LabelEncoder()\n"
        f"df['{selected_col}_encoded'] = le.fit_transform(df['{selected_col}'])",
        language="python",
    )

# ─── One-Hot Encoding ──────────────────────────────────────────────────────

with tab2:
    st.markdown("#### One-Hot Encoding")
    st.markdown("Creează o coloană binară pentru fiecare categorie. **Potrivit pentru categorii non-ordonate.**")

    df_onehot = pd.get_dummies(df_original, columns=[selected_col], prefix=selected_col)

    st.markdown("**Rezultat (coloane noi binare):**")
    st.dataframe(df_onehot, width="stretch")

    new_cols = [c for c in df_onehot.columns if c.startswith(f"{selected_col}_")]
    st.info(f"✅ S-au creat **{len(new_cols)}** coloane noi: {', '.join(new_cols)}")

    st.code(
        f"df_encoded = pd.get_dummies(df, columns=['{selected_col}'], prefix='{selected_col}')",
        language="python",
    )

# ─── Target Encoding ───────────────────────────────────────────────────────

with tab3:
    st.markdown("#### Target Encoding")
    st.markdown("Înlocuiește fiecare categorie cu **media variabilei țintă** corespunzătoare. Potrivit pentru modele predictive.")

    target_col = "Salariu"
    st.markdown(f"Variabila țintă: **{target_col}**")

    df_target = df_original.copy()
    means = df_target.groupby(selected_col)[target_col].mean()
    df_target[f"{selected_col}_target_enc"] = df_target[selected_col].map(means).round(2)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Medii per categorie:**")
        means_df = means.reset_index()
        means_df.columns = [selected_col, f"Media {target_col}"]
        means_df[f"Media {target_col}"] = means_df[f"Media {target_col}"].round(2)
        st.dataframe(means_df, width="stretch", hide_index=True)

    with col2:
        st.markdown("**Rezultat:**")
        st.dataframe(
            df_target[[selected_col, f"{selected_col}_target_enc"]].head(10),
            width="stretch",
            hide_index=True,
        )

    st.code(
        f"means = df.groupby('{selected_col}')['{target_col}'].mean()\n"
        f"df['{selected_col}_target_enc'] = df['{selected_col}'].map(means)",
        language="python",
    )

# ─── Comparison ─────────────────────────────────────────────────────────────

st.divider()
info_card(
    "📌 Când să folosești fiecare metodă?",
    """
    <ul>
        <li><strong>Label Encoding</strong> — categorii ordinale (Liceu → Licență → Master → Doctorat)</li>
        <li><strong>One-Hot Encoding</strong> — categorii nominale fără ordine (București, Cluj, Iași…)</li>
        <li><strong>Target Encoding</strong> — seturi de date cu multe categorii (evită explozia dimensională)</li>
    </ul>
    """,
)
