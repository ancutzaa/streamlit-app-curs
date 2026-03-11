"""
Authentication module — login / register forms + session-state helpers.
"""

import streamlit as st
from database import init_db, register_user, authenticate_user


# ─── Session helpers ────────────────────────────────────────────────────────

def is_authenticated() -> bool:
    """Check if the current session is authenticated."""
    return st.session_state.get("authenticated", False)


def require_auth():
    """
    Guard function — call at the top of every page.
    If the user is not authenticated, show a warning and stop execution.
    """
    if not is_authenticated():
        st.warning("⚠️ Trebuie să te autentifici pentru a accesa această pagină.")
        st.info("Navighează la pagina principală pentru autentificare.")
        st.stop()


def logout():
    """Clear authentication state."""
    for key in ["authenticated", "username"]:
        st.session_state.pop(key, None)
    st.rerun()


# ─── UI Components ──────────────────────────────────────────────────────────

def show_login_form():
    """Render the login form."""
    st.markdown('<div class="auth-container">', unsafe_allow_html=True)
    st.markdown("## 🔑 Autentificare")

    with st.form("login_form", clear_on_submit=False):
        username = st.text_input("Utilizator", placeholder="Introdu numele de utilizator")
        password = st.text_input("Parolă", type="password", placeholder="Introdu parola")
        submitted = st.form_submit_button("Intră în cont", width="stretch")

        if submitted:
            if not username or not password:
                st.error("Completează toate câmpurile.")
            elif authenticate_user(username, password):
                st.session_state["authenticated"] = True
                st.session_state["username"] = username
                st.rerun()
            else:
                st.error("Utilizator sau parolă incorectă.")

    st.markdown("</div>", unsafe_allow_html=True)


def show_register_form():
    """Render the registration form."""
    st.markdown('<div class="auth-container">', unsafe_allow_html=True)
    st.markdown("## 📝 Înregistrare")

    with st.form("register_form", clear_on_submit=True):
        username = st.text_input("Utilizator", placeholder="Alege un nume de utilizator")
        password = st.text_input("Parolă", type="password", placeholder="Alege o parolă")
        password2 = st.text_input("Confirmă parola", type="password", placeholder="Repetă parola")
        submitted = st.form_submit_button("Creează cont", width="stretch")

        if submitted:
            if not username or not password or not password2:
                st.error("Completează toate câmpurile.")
            elif len(password) < 4:
                st.error("Parola trebuie să aibă cel puțin 4 caractere.")
            elif password != password2:
                st.error("Parolele nu coincid.")
            else:
                success, msg = register_user(username, password)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)

    st.markdown("</div>", unsafe_allow_html=True)


def show_auth_page():
    """Show login / register tabs (called from app.py when not authenticated)."""
    init_db()

    tab_login, tab_register = st.tabs(["🔑 Autentificare", "📝 Înregistrare"])
    with tab_login:
        show_login_form()
    with tab_register:
        show_register_form()
