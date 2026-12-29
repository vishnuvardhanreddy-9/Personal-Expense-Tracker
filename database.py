import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "expenses.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()

    try:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL CHECK(length(trim(title)) > 0),
                amount_paise INTEGER NOT NULL CHECK(amount_paise > 0),
                category TEXT NOT NULL CHECK(category IN (
                    'Food', 'Travel', 'Shopping',
                    'Bills', 'Entertainment', 'Others'
                )),
                expense_date TEXT NOT NULL,
                description TEXT
            );

            CREATE TABLE IF NOT EXISTS monthly_budgets (
                month TEXT PRIMARY KEY,
                budget_paise INTEGER NOT NULL CHECK(budget_paise >= 0)
            );
        """)

        conn.commit()

    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")