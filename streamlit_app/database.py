"""
Database module — SQLite storage for user authentication.
Uses sqlite3 directly for simple CRUD operations.
"""

import sqlite3
import hashlib
import os
from datetime import datetime

import streamlit as st

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")


@st.cache_resource
def get_connection():
    """Return a shared SQLite connection (cached across reruns)."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create users table if it does not exist."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT    UNIQUE NOT NULL,
            password_hash TEXT  NOT NULL,
            created_at  TEXT    NOT NULL
        )
        """
    )
    conn.commit()


def _hash_password(password: str) -> str:
    """Return SHA-256 hex digest of the password."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def register_user(username: str, password: str) -> tuple[bool, str]:
    """
    Register a new user.
    Returns (success: bool, message: str).
    """
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
            (username, _hash_password(password), datetime.now().isoformat()),
        )
        conn.commit()
        return True, "Cont creat cu succes! Acum te poți autentifica."
    except sqlite3.IntegrityError:
        return False, "Utilizatorul există deja. Alege alt nume."


def authenticate_user(username: str, password: str) -> bool:
    """Return True if username + password match a stored record."""
    conn = get_connection()
    row = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    if row is None:
        return False
    return row["password_hash"] == _hash_password(password)
