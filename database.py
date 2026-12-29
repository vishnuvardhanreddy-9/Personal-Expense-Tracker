
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "expenses_auth.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()

    try:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL CHECK(length(trim(title)) > 0),
                amount_paise INTEGER NOT NULL CHECK(amount_paise > 0),
                category TEXT NOT NULL CHECK(category IN (
                    'Food', 'Travel', 'Shopping',
                    'Bills', 'Entertainment', 'Others'
                )),
                expense_date TEXT NOT NULL,
                description TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id)
                    ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS monthly_budgets (
                user_id INTEGER NOT NULL,
                month TEXT NOT NULL,
                budget_paise INTEGER NOT NULL CHECK(budget_paise >= 0),
                PRIMARY KEY (user_id, month),
                FOREIGN KEY (user_id) REFERENCES users(id)
                    ON DELETE CASCADE
            );
        """)

        conn.commit()

    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully")
