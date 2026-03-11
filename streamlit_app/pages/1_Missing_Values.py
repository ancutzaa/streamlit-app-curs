"""
Page 1 — Tratarea Valorilor Lipsă (Missing Values)
Covers: identification, elimination, imputation, interpolation, propagation, predictive models.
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
    n = 30
    df = pd.DataFrame({
        "Vârstă": np.random.randint(18, 65, n).astype(float),
        "Salariu": np.random.randint(2000, 12000, n).astype(float),
        "Experiență": np.random.randint(0, 30, n).astype(float),
        "Scor": np.random.uniform(1, 10, n).round(2),
    })
    # Introduce missing values
    for col in df.columns:
        mask = np.random.choice(n, size=int(n * 0.2), replace=False)
        df.loc[mask, col] = np.nan
    return df


df_original = create_sample_data()

# ─── Header ─────────────────────────────────────────────────────────────────

page_header(
    "🔍 Tratarea Valorilor Lipsă",
    "Identificarea, eliminarea și imputarea valorilor lipsă din seturi de date.",
)

# ─── 1. Identification ─────────────────────────────────────────────────────

st.markdown("### 1️⃣ Identificarea valorilor lipsă")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Date originale (cu valori lipsă)**")
    st.dataframe(df_original, width="stretch", height=300)

with col2:
    st.markdown("**Rezumat valori lipsă per coloană**")
    missing_info = pd.DataFrame({
        "Valori lipsă": df_original.isnull().sum(),
        "Procent (%)": (df_original.isnull().mean() * 100).round(1),
    })
    st.dataframe(missing_info, width="stretch")

    st.code(
        "df.isnull().sum()          # Numără valorile lipsă per coloană\n"
        "df.isnull().mean() * 100   # Procent valori lipsă",
        language="python",
    )

st.divider()

# ─── 2. Treatment methods ──────────────────────────────────────────────────

st.markdown("### 2️⃣ Metode de tratare")

method = st.selectbox(
    "Alege o metodă de tratare:",
    [
        "Eliminare rânduri (dropna)",
        "Eliminare coloane (dropna axis=1)",
        "Înlocuire cu valoare fixă (0)",
        "Înlocuire cu media (mean)",
        "Înlocuire cu mediana (median)",
        "Înlocuire cu modul (mode)",
        "Interpolare liniară",
        "Interpolare polinomială (ordin 2)",
        "Forward Fill (ffill)",
        "Backward Fill (bfill)",
        "KNN Imputation",
    ],
)

df_treated = df_original.copy()

if method == "Eliminare rânduri (dropna)":
    df_treated = df_treated.dropna()
    code = "df_clean = df.dropna()  # Elimină rândurile cu cel puțin o valoare lipsă"

elif method == "Eliminare coloane (dropna axis=1)":
    df_treated = df_treated.dropna(axis=1)
    code = "df_clean = df.dropna(axis=1)  # Elimină coloanele cu valori lipsă"

elif method == "Înlocuire cu valoare fixă (0)":
    df_treated = df_treated.fillna(0)
    code = "df_filled = df.fillna(0)  # Înlocuiește valorile lipsă cu 0"

elif method == "Înlocuire cu media (mean)":
    for col in df_treated.select_dtypes(include=[np.number]).columns:
        df_treated[col] = df_treated[col].fillna(df_treated[col].mean())
    code = "df['col'] = df['col'].fillna(df['col'].mean())"

elif method == "Înlocuire cu mediana (median)":
    for col in df_treated.select_dtypes(include=[np.number]).columns:
        df_treated[col] = df_treated[col].fillna(df_treated[col].median())
    code = "df['col'] = df['col'].fillna(df['col'].median())"

elif method == "Înlocuire cu modul (mode)":
    for col in df_treated.columns:
        df_treated[col] = df_treated[col].fillna(df_treated[col].mode()[0])
    code = "df['col'] = df['col'].fillna(df['col'].mode()[0])"

elif method == "Interpolare liniară":
    df_treated = df_treated.interpolate(method="linear")
    code = "df_interp = df.interpolate(method='linear')"

elif method == "Interpolare polinomială (ordin 2)":
    df_treated = df_treated.interpolate(method="polynomial", order=2)
    code = "df_interp = df.interpolate(method='polynomial', order=2)"

elif method == "Forward Fill (ffill)":
    df_treated = df_treated.ffill()
    code = "df_ffill = df.ffill()  # Propagă valoarea anterioară"

elif method == "Backward Fill (bfill)":
    df_treated = df_treated.bfill()
    code = "df_bfill = df.bfill()  # Propagă următoarea valoare"

elif method == "KNN Imputation":
    from sklearn.impute import KNNImputer
    k = st.slider("Număr de vecini (k)", 1, 10, 3)
    imputer = KNNImputer(n_neighbors=k)
    numeric_cols = df_treated.select_dtypes(include=[np.number]).columns
    df_treated[numeric_cols] = pd.DataFrame(
        imputer.fit_transform(df_treated[numeric_cols]),
        columns=numeric_cols,
        index=df_treated.index,
    )
    code = (
        "from sklearn.impute import KNNImputer\n"
        f"imputer = KNNImputer(n_neighbors={k})\n"
        "df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)"
    )

st.code(code, language="python")

col_a, col_b = st.columns(2)
with col_a:
    st.markdown("**Înainte (original)**")
    st.dataframe(df_original, width="stretch", height=280)
    st.caption(f"Dimensiune: {df_original.shape[0]} rânduri × {df_original.shape[1]} coloane")

with col_b:
    st.markdown("**După tratare**")
    st.dataframe(df_treated, width="stretch", height=280)
    st.caption(f"Dimensiune: {df_treated.shape[0]} rânduri × {df_treated.shape[1]} coloane")

# ─── Summary cards ──────────────────────────────────────────────────────────

st.divider()
st.markdown("### 📊 Comparație rapidă")

m1, m2, m3 = st.columns(3)
m1.metric("Valori lipsă (înainte)", int(df_original.isnull().sum().sum()))
m2.metric("Valori lipsă (după)", int(df_treated.isnull().sum().sum()))
m3.metric("Rânduri eliminate", df_original.shape[0] - df_treated.shape[0])
