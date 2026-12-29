
import re
import sqlite3

from contextlib import closing
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection


def register_user(username, password, confirm_password):
    username = username.strip()

    if not re.fullmatch(r"[a-zA-Z0-9_]{3,30}", username):
        raise ValueError(
            "Username must contain 3 to 30 letters, numbers or underscores."
        )

    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    if len(password) > 128:
        raise ValueError("Password cannot exceed 128 characters.")

    if password != confirm_password:
        raise ValueError("Passwords do not match.")

    password_hash = generate_password_hash(password)

    with closing(get_connection()) as conn:
        try:
            cursor = conn.execute("""
                INSERT INTO users (username, password_hash)
                VALUES (?, ?)
            """, (username, password_hash))

            conn.commit()
            return cursor.lastrowid

        except sqlite3.IntegrityError:
            raise ValueError("Username already exists.")


def authenticate_user(username, password):
    username = username.strip()

    if not username or not password or len(password) > 128:
        raise ValueError("Invalid username or password.")

    with closing(get_connection()) as conn:
        user = conn.execute("""
            SELECT id, username, password_hash
            FROM users
            WHERE username = ?
        """, (username,)).fetchone()

    if user is None or not check_password_hash(
        user["password_hash"], password
    ):
        raise ValueError("Invalid username or password.")

    return {
        "id": user["id"],
        "username": user["username"]
    }


def get_user(user_id):
    with closing(get_connection()) as conn:
        user = conn.execute("""
            SELECT id, username
            FROM users
            WHERE id = ?
        """, (user_id,)).fetchone()

        return dict(user) if user else None
